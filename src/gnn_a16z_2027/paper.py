"""Reproducible IMRAD manuscript builder for gnn-a16z-2027.

The paper is assembled from the repository's structured artifacts:

* ``corpus/ideas.yaml`` (frozen plan and attribution),
* ``ideas/Mxx_<slug>/section.yaml`` (structured model cards),
* ``evidence/summary.json``, ``evidence/interop_results.json`` and optionally
  ``evidence/validation.json``,
* ``evidence/active_inference_summary.json``,
  ``evidence/baseline_v1_active_inference.json`` and
  ``evidence/active_inference/Mxx.json``,
* the 49 evidence-grounded figures under ``manuscript/figures/``,
* narrative sources and ``references.bib`` under ``manuscript/``.

All quantitative claims in the manuscript come from those inputs.  The final
(default) build requires all 46 complete sections (including each section's
``active_inference`` reading), the evidence summaries, all 46 per-model
active-inference files, and all 49 figures; ``--allow-partial`` exists only for
development and tests.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import statistics
import subprocess
import tempfile
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import yaml

from .paths import ROOT

EXPECTED_MODELS = 46
EXPECTED_FIGURES = 49
SUMMARY_FIGURES = (
    "fig_corpus_map.png",
    "fig_active_inference_dashboard.png",
    "fig_interop_chains.png",
)
FIG_CORPUS_MAP = 1
FIG_AI_DASHBOARD = 2
FIG_INTEROP_CHAINS = 3
FIG_MODEL_OFFSET = 3
PAPER_SLUG = "gnn-a16z-2027"
PAPER_DATE = "2026-12-24"
PAPER_TITLE = (
    "Forty-Six Ideas as Formal Decision Models: A Reproducible GNN Corpus "
    "for a16z Big Ideas 2027"
)
PAPER_AUTHOR = "Active Inference Institute"
PAPER_KEYWORDS = [
    "Generalized Notation Notation",
    "active inference",
    "categorical POMDP",
    "reproducible research",
    "a16z Big Ideas 2027",
]
NARRATIVE_FILES = [
    "00_abstract.md",
    "01_introduction.md",
    "02_methods.md",
    "04_discussion.md",
    "05_conclusion.md",
    "06_data_and_code.md",
]
SUPPORT_FILES = ["references.bib", "latex_preamble.tex", "paper.css"]
REQUIRED_EVIDENCE_MODEL_KEYS = (
    "gnn_valid",
    "rendered",
    "executed",
    "simulation_success",
    "num_timesteps",
    "action_counts",
)
REQUIRED_INTEROP_SUMMARY_KEYS = (
    "n_chains",
    "section_loops",
    "spanning_loops",
    "mean_response_rate",
    "min_edge_response_rate",
    "max_edge_response_rate",
)
REQUIRED_AI_COUNT_KEYS = (
    "models",
    "complete",
    "thresholds_passed",
    "distinct_actions_1",
    "distinct_actions_2",
    "distinct_actions_3",
    "mean_distinct_actions",
    "mean_action_entropy_normalized",
    "mean_max_action_share",
    "mean_preference_gain",
    "mean_chosen_expected_utility",
    "mean_chosen_info_gain",
    "mean_belief_entropy_reduction",
    "mean_belief_entropy_final",
    "mean_policy_entropy_normalized",
    "max_efe_recomputation_error",
)
REQUIRED_AI_MODEL_KEYS = (
    "code",
    "number",
    "model_name",
    "timesteps",
    "action_counts",
    "distinct_actions",
    "action_entropy_normalized",
    "max_action_share",
    "preference_gain",
    "mean_chosen_expected_utility",
    "mean_chosen_info_gain",
    "policy_entropy_normalized_mean",
    "belief_entropy_initial",
    "belief_entropy_final",
    "belief_entropy_reduction",
    "efe_recomputation_max_abs_error",
    "thresholds_passed",
    "checks",
)
AI_CHECK_KEYS = ("distinct_actions", "max_action_share", "preference_gain", "efe_recomputed")
AI_THRESHOLD_KEYS = (
    "min_distinct_actions",
    "max_single_action_share",
    "min_preference_gain_exclusive",
    "max_efe_recomputation_error",
)
AI_SUMMARY_FILES = (
    ("active_summary", "evidence/active_inference_summary.json"),
    ("baseline_summary", "evidence/baseline_v1_active_inference.json"),
)
PLACEHOLDER_RE = re.compile(r"\{\{\s*([a-zA-Z0-9_]+)\s*\}\}")


class PaperInputError(RuntimeError):
    """Raised when required manuscript inputs are missing or incomplete."""


class PaperBuildError(RuntimeError):
    """Raised when document assembly or compilation fails."""


# ---------------------------------------------------------------------------
# Small helpers


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _norm_ws(text: str) -> str:
    return re.sub(r"\s+", " ", str(text)).strip()


def _find_placeholders(obj: Any, path: str = "$") -> list[str]:
    """Return paths of TODO/TBD/empty placeholders in a structured section."""
    hits: list[str] = []
    if isinstance(obj, str):
        if "TODO" in obj or obj.strip().lower() in {"", "pending", "tbd"}:
            hits.append(f"{path}={obj[:48]!r}")
    elif isinstance(obj, list):
        if not obj:
            hits.append(f"{path}=[]")
        for i, value in enumerate(obj):
            hits.extend(_find_placeholders(value, f"{path}[{i}]"))
    elif isinstance(obj, dict):
        for key, value in obj.items():
            hits.extend(_find_placeholders(value, f"{path}.{key}"))
    return hits


def _compress_codes(codes: list[str]) -> str:
    """Compress M01, M02, M03, M07 into 'M01–M03, M07' preserving order."""
    if not codes:
        return ""
    nums = sorted({int(c[1:]) for c in codes if re.fullmatch(r"M\d{2}", c)})
    extra = [c for c in codes if not re.fullmatch(r"M\d{2}", c)]
    ranges: list[str] = []
    start = prev = None
    for n in nums:
        if start is None:
            start = prev = n
            continue
        if n == prev + 1:
            prev = n
            continue
        ranges.append(f"M{start:02d}" if start == prev else f"M{start:02d}–M{prev:02d}")
        start = prev = n
    if start is not None:
        ranges.append(f"M{start:02d}" if start == prev else f"M{start:02d}–M{prev:02d}")
    return ", ".join(ranges + extra)


def _escape_md(text: Any) -> str:
    """Escape inline Markdown/LaTeX-active characters in generated prose."""
    s = _norm_ws(str(text))
    out: list[str] = []
    for ch in s:
        if ch in "\\`*_[]<>$|^~":
            out.append("\\" + ch)
        else:
            out.append(ch)
    return "".join(out)


def _cell(text: Any) -> str:
    return _escape_md(str(text).replace("|", "/"))


def _as_float(value: Any) -> float | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    return float(value)


def _fmt(value: Any, digits: int = 3) -> str:
    if isinstance(value, bool) or value is None:
        return "n/a"
    if isinstance(value, int):
        return str(value)
    f = _as_float(value)
    if f is not None:
        return f"{f:.{digits}f}"
    return _escape_md(str(value))


def _fmt_rate(value: Any) -> str:
    return _fmt(value, 3)


def _fmt_int_or_list(value: Any, *, list_as_count: bool = False) -> str:
    if isinstance(value, bool) or value is None:
        return "n/a"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, float):
        return _fmt(value, 3)
    if isinstance(value, list):
        if list_as_count:
            return str(len(value))
        return ", ".join(str(x) for x in value) if value else "none"
    return _escape_md(value)


def _yesno(value: Any) -> str:
    if value is True:
        return "yes"
    if value is False:
        return "no"
    return "n/a"


def _range_phrase(values: list[Any], unit: str) -> str:
    nums = [v for v in values if isinstance(v, (int, float)) and not isinstance(v, bool)]
    if not nums:
        return "n/a"
    lo, hi = min(nums), max(nums)
    if lo == hi:
        lo_s = str(int(lo)) if float(lo).is_integer() else f"{lo:g}"
        return f"{lo_s} {unit}" + ("" if lo_s == "1" else "s")
    med = statistics.median(nums)
    med_s = str(int(med)) if float(med).is_integer() else f"{med:g}"
    return f"{lo:g}–{hi:g} {unit}s (median {med_s})"


def _paper_date(root: Path) -> str:
    """Prefer the frozen corpus extraction date; fall back to the static date."""
    manifest = _load_json(root / "corpus" / "manifest.json")
    if isinstance(manifest, dict):
        candidate = manifest.get("extraction_date")
        if isinstance(candidate, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", candidate):
            return candidate
    return PAPER_DATE


def _source_epoch(paper_date: str) -> str:
    dt = datetime.strptime(paper_date, "%Y-%m-%d").replace(tzinfo=UTC)
    return str(int(dt.timestamp()))


def _load_json(path: Path) -> Any | None:
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


# ---------------------------------------------------------------------------
# Data loading and completeness checking


@dataclass
class PaperData:
    root: Path
    paper_date: str
    ideas: list[dict[str, Any]]
    manifest: dict[str, Any] | None
    sections: dict[str, dict[str, Any]] = field(default_factory=dict)
    section_errors: dict[str, list[str]] = field(default_factory=dict)
    evidence: dict[str, Any] | None = None
    evidence_errors: list[str] = field(default_factory=list)
    interop: dict[str, Any] | None = None
    interop_errors: list[str] = field(default_factory=list)
    validation: dict[str, Any] | None = None
    active_summary: dict[str, Any] | None = None
    active_summary_errors: list[str] = field(default_factory=list)
    baseline_summary: dict[str, Any] | None = None
    baseline_errors: list[str] = field(default_factory=list)
    active_models: dict[str, dict[str, Any]] = field(default_factory=dict)
    active_model_errors: list[str] = field(default_factory=list)
    figure_errors: list[str] = field(default_factory=list)
    figures_available: set[str] = field(default_factory=set)
    narrative_errors: list[str] = field(default_factory=list)
    allow_partial: bool = False

    @property
    def codes(self) -> list[str]:
        return [idea["code"] for idea in self.ideas]

    @property
    def complete_codes(self) -> list[str]:
        return [code for code in self.codes if code in self.sections]

    @property
    def incomplete_codes(self) -> list[str]:
        return [code for code in self.codes if code not in self.sections]


def _load_ideas(root: Path) -> list[dict[str, Any]]:
    path = root / "corpus" / "ideas.yaml"
    if not path.exists():
        raise PaperInputError(f"corpus/ideas.yaml: file not found under {root}")
    try:
        corpus = yaml.safe_load(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        raise PaperInputError(f"corpus/ideas.yaml: parse error: {exc}") from exc
    ideas = corpus.get("ideas") if isinstance(corpus, dict) else None
    if not isinstance(ideas, list) or not ideas:
        raise PaperInputError("corpus/ideas.yaml: missing non-empty 'ideas' list")
    return sorted(ideas, key=lambda x: int(x.get("number", 0)))


def _section_errors(
    section: Any,
    idea: dict[str, Any],
    validator: Any | None,
    rel_path: str,
) -> list[str]:
    errs: list[str] = []
    if not isinstance(section, dict):
        return [f"{rel_path}: section.yaml is not a mapping"]
    if validator is not None:
        schema_errors = sorted(validator.iter_errors(section), key=lambda e: list(e.path))
        for err in schema_errors[:12]:
            loc = ".".join(str(x) for x in err.path) or "$"
            errs.append(f"{rel_path}: schema {loc}: {err.message}")
        if len(schema_errors) > 12:
            errs.append(f"{rel_path}: ... and {len(schema_errors) - 12} more schema errors")
    todo_hits = _find_placeholders(section)
    if todo_hits:
        errs.append(f"{rel_path}: {len(todo_hits)} placeholder(s) remain (e.g. {todo_hits[0]})")

    pairs = [
        ("code", "code"),
        ("number", "number"),
        ("slug", "slug"),
        ("part", "part"),
        ("part_title", "part_title"),
        ("section", "section"),
        ("title", "title"),
        ("contributors", "contributors"),
        ("contributor_team", "contributor_team"),
    ]
    for sk, ck in pairs:
        if section.get(sk) != idea.get(ck):
            errs.append(f"{rel_path}: section.{sk} does not match corpus {ck}")
    # call_to_builders is optional in some legacy inputs, compare when both exist.
    if "call_to_builders" in section and section.get("call_to_builders") != idea.get("call_to_builders"):
        errs.append(f"{rel_path}: section.call_to_builders does not match corpus")

    src = section.get("source") if isinstance(section.get("source"), dict) else {}
    if src.get("url") != idea.get("source_url"):
        errs.append(f"{rel_path}: source.url does not match corpus")
    if src.get("anchor") != idea.get("source_anchor"):
        errs.append(f"{rel_path}: source.anchor does not match corpus")
    if src.get("heading") != idea.get("source_heading"):
        errs.append(f"{rel_path}: source.heading does not match corpus")
    excerpt = _norm_ws(src.get("excerpt", "")) if isinstance(src, dict) else ""
    if excerpt and "TODO" not in excerpt:
        paras = [_norm_ws(p) for p in idea.get("paragraphs", [])]
        if not any(excerpt in p for p in paras):
            errs.append(f"{rel_path}: source.excerpt is not a verbatim substring of a source paragraph")

    active = section.get("active_inference")
    if not isinstance(active, dict):
        errs.append(f"{rel_path}: required 'active_inference' reading is missing")
    else:
        for key in ("inference_problem", "epistemic_value", "pragmatic_value", "policy_reading"):
            value = active.get(key)
            if not isinstance(value, str) or not value.strip():
                errs.append(f"{rel_path}: active_inference.{key} must be a non-empty string")

    model = section.get("gnn_model") if isinstance(section.get("gnn_model"), dict) else {}
    if model.get("name") != idea.get("planned_model_name"):
        errs.append(f"{rel_path}: gnn_model.name does not match frozen planned_model_name")
    if model.get("model_class") not in (None, "categorical_pomdp_3x3x3"):
        errs.append(f"{rel_path}: gnn_model.model_class must be categorical_pomdp_3x3x3")
    for key in ("hidden_states", "observations", "actions"):
        items = model.get(key)
        if isinstance(items, list) and [x.get("index") for x in items if isinstance(x, dict)] != [0, 1, 2]:
            errs.append(f"{rel_path}: gnn_model.{key} indices must be [0, 1, 2] in order")
    horizon = model.get("horizon")
    if not isinstance(horizon, int) or isinstance(horizon, bool) or not 5 <= horizon <= 40:
        errs.append(f"{rel_path}: gnn_model.horizon must be an integer in 5..40")
    return errs


def _validate_evidence_summary(data: Any, ideas: list[dict[str, Any]]) -> list[str]:
    prefix = "evidence/summary.json"
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{prefix}: top-level JSON value is not an object"]
    if data.get("schema_version") != "1.0":
        errs.append(f"{prefix}: schema_version must be '1.0' (got {data.get('schema_version')!r})")
    models = data.get("models")
    if not isinstance(models, dict):
        errs.append(f"{prefix}: missing 'models' object")
        return errs
    codes = [idea["code"] for idea in ideas]
    planned = {idea["code"]: idea.get("planned_model_name") for idea in ideas}
    missing = [c for c in codes if c not in models]
    if missing:
        errs.append(f"{prefix}: incomplete models; missing {len(missing)} of {len(codes)} ({_compress_codes(missing)})")
    computed = {"models": len([c for c in codes if c in models]), "gnn_valid": 0, "rendered": 0, "executed": 0, "simulated": 0}
    for code in codes:
        entry = models.get(code)
        if not isinstance(entry, dict):
            if code not in missing:
                errs.append(f"{prefix}: models.{code} is not an object")
            continue
        for key in REQUIRED_EVIDENCE_MODEL_KEYS:
            if key not in entry:
                errs.append(f"{prefix}: models.{code} missing required field '{key}'")
        for key in ("gnn_valid", "rendered", "executed", "simulation_success"):
            if key in entry and not isinstance(entry[key], bool):
                errs.append(f"{prefix}: models.{code}.{key} must be a boolean")
        if "num_timesteps" in entry:
            nt = entry["num_timesteps"]
            if not isinstance(nt, int) or isinstance(nt, bool) or nt <= 0:
                errs.append(f"{prefix}: models.{code}.num_timesteps must be a positive integer")
        if "action_counts" in entry:
            counts = entry["action_counts"]
            if not (isinstance(counts, list) and len(counts) == 3 and all(isinstance(x, int) and not isinstance(x, bool) for x in counts)):
                errs.append(f"{prefix}: models.{code}.action_counts must be a list of 3 integers")
        if "observation_counts" in entry:
            counts = entry["observation_counts"]
            if not (isinstance(counts, list) and len(counts) == 3 and all(isinstance(x, int) and not isinstance(x, bool) for x in counts)):
                errs.append(f"{prefix}: models.{code}.observation_counts must be a list of 3 integers")
        for key in ("mean_variational_free_energy", "mean_neg_efe", "runtime_seconds", "variables", "connections", "parsed_num_states", "parsed_num_observations", "parsed_num_actions"):
            if key in entry:
                _check_number_or_int(entry[key], errs, f"{prefix}: models.{code}.{key}")
        if "model_name" in entry and entry["model_name"] != planned.get(code):
            errs.append(f"{prefix}: models.{code}.model_name does not match frozen planned_model_name")
        computed["gnn_valid"] += int(entry.get("gnn_valid") is True)
        computed["rendered"] += int(entry.get("rendered") is True)
        computed["executed"] += int(entry.get("executed") is True)
        computed["simulated"] += int(entry.get("simulation_success") is True)
    counts = data.get("counts")
    if not isinstance(counts, dict):
        errs.append(f"{prefix}: missing 'counts' object")
    else:
        for key in ("models", "gnn_valid", "rendered", "executed", "simulated"):
            value = counts.get(key)
            if not isinstance(value, int) or isinstance(value, bool):
                errs.append(f"{prefix}: counts.{key} must be an integer")
            elif not missing and value != computed[key]:
                errs.append(f"{prefix}: counts.{key}={value} does not match per-model evidence ({computed[key]})")
    return errs


def _check_number_or_int(value: Any, errs: list[str], label: str) -> None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        errs.append(f"{label} must be numeric")


def _validate_interop_results(data: Any, ideas: list[dict[str, Any]]) -> list[str]:
    prefix = "evidence/interop_results.json"
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{prefix}: top-level JSON value is not an object"]
    if data.get("schema_version") != "1.0":
        errs.append(f"{prefix}: schema_version must be '1.0' (got {data.get('schema_version')!r})")
    codes = [idea["code"] for idea in ideas]
    chains = data.get("chains")
    if not isinstance(chains, list) or not chains:
        errs.append(f"{prefix}: 'chains' must be a non-empty list")
        chains = []
    for i, chain in enumerate(chains):
        if not isinstance(chain, dict):
            errs.append(f"{prefix}: chains[{i}] is not an object")
            continue
        cid = chain.get("id", f"index {i}")
        for key in ("id", "title", "kind", "sequence", "mean_response_rate"):
            if key not in chain:
                errs.append(f"{prefix}: chain {cid} missing required field '{key}'")
        if "sequence" in chain and not isinstance(chain["sequence"], list):
            errs.append(f"{prefix}: chain {cid}.sequence must be a list")
        if "mean_response_rate" in chain:
            _check_number_or_int(chain["mean_response_rate"], errs, f"{prefix}: chain {cid}.mean_response_rate")
        if "edges" in chain and not isinstance(chain["edges"], list):
            errs.append(f"{prefix}: chain {cid}.edges must be a list")
    coverage = data.get("coverage")
    if not isinstance(coverage, dict):
        errs.append(f"{prefix}: missing 'coverage' object")
    else:
        expected = coverage.get("models_expected")
        if expected != len(codes):
            errs.append(f"{prefix}: coverage.models_expected={expected!r}, expected {len(codes)}")
        covered = coverage.get("models_covered")
        if not isinstance(covered, list):
            errs.append(f"{prefix}: coverage.models_covered must be a list")
            covered = []
        missing_cov = [c for c in codes if c not in set(covered)]
        if missing_cov:
            errs.append(f"{prefix}: coverage missing {len(missing_cov)} models ({_compress_codes(missing_cov)})")
        uncovered = coverage.get("uncovered")
        if not isinstance(uncovered, list) or uncovered:
            errs.append(f"{prefix}: coverage.uncovered must be an empty list (got {uncovered!r})")
        if coverage.get("chains_covering_all") is not True:
            errs.append(f"{prefix}: coverage.chains_covering_all must be true")
    summary = data.get("summary")
    if not isinstance(summary, dict):
        errs.append(f"{prefix}: missing 'summary' object")
    else:
        for key in REQUIRED_INTEROP_SUMMARY_KEYS:
            if key not in summary:
                errs.append(f"{prefix}: summary missing required field '{key}'")
            elif key == "n_chains":
                if not isinstance(summary[key], int) or isinstance(summary[key], bool):
                    errs.append(f"{prefix}: summary.n_chains must be an integer")
                elif chains and summary[key] != len(chains):
                    errs.append(f"{prefix}: summary.n_chains={summary[key]} does not match {len(chains)} chains")
            elif key in ("section_loops", "spanning_loops"):
                if not isinstance(summary[key], int) or isinstance(summary[key], bool):
                    errs.append(f"{prefix}: summary.{key} must be an integer")
            elif key in summary:
                _check_number_or_int(summary[key], errs, f"{prefix}: summary.{key}")
    return errs


def _validate_ai_metrics(
    entry: Any,
    *,
    label: str,
    errs: list[str],
) -> None:
    if not isinstance(entry, dict):
        errs.append(f"{label}: entry is not an object")
        return
    for key in REQUIRED_AI_MODEL_KEYS:
        if key not in entry:
            errs.append(f"{label}: missing required field '{key}'")
    counts = entry.get("action_counts")
    if "action_counts" in entry and not (
        isinstance(counts, list)
        and len(counts) == 3
        and all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in counts)
    ):
        errs.append(f"{label}.action_counts must be a list of 3 nonnegative integers")
    for key in (
        "action_entropy_normalized",
        "max_action_share",
        "mean_chosen_expected_utility",
        "mean_chosen_info_gain",
        "policy_entropy_normalized_mean",
        "belief_entropy_initial",
        "belief_entropy_final",
        "belief_entropy_reduction",
    ):
        if key in entry:
            _check_number_or_int(entry[key], errs, f"{label}.{key}")
    if "preference_gain" in entry:
        _check_number_or_int(entry["preference_gain"], errs, f"{label}.preference_gain")
    if "efe_recomputation_max_abs_error" in entry and entry["efe_recomputation_max_abs_error"] is not None:
        _check_number_or_int(
            entry["efe_recomputation_max_abs_error"],
            errs,
            f"{label}.efe_recomputation_max_abs_error",
        )
    if "distinct_actions" in entry:
        da = entry["distinct_actions"]
        if not isinstance(da, int) or isinstance(da, bool) or not 0 <= da <= 3:
            errs.append(f"{label}.distinct_actions must be an integer in 0..3")
    if "thresholds_passed" in entry and not isinstance(entry["thresholds_passed"], bool):
        errs.append(f"{label}.thresholds_passed must be a boolean")
    checks = entry.get("checks")
    if "checks" in entry:
        if not isinstance(checks, dict):
            errs.append(f"{label}.checks must be an object")
        else:
            for key in AI_CHECK_KEYS:
                if key not in checks:
                    errs.append(f"{label}.checks missing '{key}'")
                elif not isinstance(checks[key], bool):
                    errs.append(f"{label}.checks.{key} must be a boolean")


def _validate_ai_summary(data: Any, ideas: list[dict[str, Any]], rel_path: str) -> list[str]:
    prefix = rel_path
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{prefix}: top-level JSON value is not an object"]
    if data.get("schema_version") != "1.0":
        errs.append(f"{prefix}: schema_version must be '1.0' (got {data.get('schema_version')!r})")
    thresholds = data.get("thresholds")
    if not isinstance(thresholds, dict):
        errs.append(f"{prefix}: missing 'thresholds' object")
    else:
        for key in AI_THRESHOLD_KEYS:
            if key not in thresholds:
                errs.append(f"{prefix}: thresholds missing '{key}'")
            else:
                _check_number_or_int(thresholds[key], errs, f"{prefix}: thresholds.{key}")
    counts = data.get("counts")
    if not isinstance(counts, dict):
        errs.append(f"{prefix}: missing 'counts' object")
    else:
        for key in REQUIRED_AI_COUNT_KEYS:
            if key not in counts:
                errs.append(f"{prefix}: counts missing '{key}'")
            else:
                _check_number_or_int(counts[key], errs, f"{prefix}: counts.{key}")
        if "checks_failed" in counts:
            failed = counts["checks_failed"]
            if not isinstance(failed, dict):
                errs.append(f"{prefix}: counts.checks_failed must be an object")
            else:
                for key in AI_CHECK_KEYS:
                    if key in failed:
                        _check_number_or_int(failed[key], errs, f"{prefix}: counts.checks_failed.{key}")
    model_entries = data.get("models")
    codes = [idea["code"] for idea in ideas]
    if not isinstance(model_entries, dict):
        errs.append(f"{prefix}: missing 'models' object")
    else:
        missing = [c for c in codes if c not in model_entries]
        if missing:
            errs.append(
                f"{prefix}: incomplete models; missing {len(missing)} of {len(codes)} ({_compress_codes(missing)})"
            )
        for code in codes:
            if code not in model_entries:
                continue
            entry = model_entries[code]
            _validate_ai_metrics(entry, label=f"{prefix}: models.{code}", errs=errs)
            if isinstance(entry, dict):
                if entry.get("code") != code:
                    errs.append(f"{prefix}: models.{code}.code does not match key")
                if "action_counts" in entry and isinstance(entry["action_counts"], list):
                    da = entry.get("distinct_actions")
                    if isinstance(da, int) and not isinstance(da, bool):
                        actual = sum(1 for x in entry["action_counts"] if isinstance(x, int) and x > 0)
                        if da != actual:
                            errs.append(
                                f"{prefix}: models.{code}.distinct_actions={da} does not match action_counts ({actual})"
                            )
        if isinstance(counts, dict) and isinstance(counts.get("models"), int) and counts["models"] != len(codes):
            errs.append(f"{prefix}: counts.models={counts['models']} does not match {len(codes)} expected models")
    groups = data.get("groups")
    if not isinstance(groups, dict) or not groups:
        errs.append(f"{prefix}: missing non-empty 'groups' object")
    return errs


def _validate_active_model_file(data: Any, code: str, rel_path: str) -> list[str]:
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{rel_path}: top-level JSON value is not an object"]
    if data.get("schema_version") != "1.0":
        errs.append(f"{rel_path}: schema_version must be '1.0'")
    if data.get("code") != code:
        errs.append(f"{rel_path}: code does not match {code}")
    metrics = data.get("metrics")
    if not isinstance(metrics, dict):
        errs.append(f"{rel_path}: missing 'metrics' object")
        return errs
    if "thresholds_passed" not in data:
        errs.append(f"{rel_path}: missing top-level 'thresholds_passed'")
    elif not isinstance(data["thresholds_passed"], bool):
        errs.append(f"{rel_path}: thresholds_passed must be a boolean")
    # build a pseudo-entry with code so shared metric validation applies
    entry = dict(metrics)
    entry.setdefault("code", data.get("code"))
    entry.setdefault("number", 0)
    entry.setdefault("model_name", "")
    _validate_ai_metrics(entry, label=f"{rel_path}: metrics", errs=errs)
    if "timesteps" in metrics:
        ts = metrics["timesteps"]
        if not isinstance(ts, int) or isinstance(ts, bool) or ts <= 0:
            errs.append(f"{rel_path}: metrics.timesteps must be a positive integer")
    return errs


def collect_data(root: Path, allow_partial: bool = False) -> PaperData:
    """Load all inputs and record completeness problems without inventing data."""
    root = root.resolve()
    ideas = _load_ideas(root)
    data = PaperData(
        root=root,
        paper_date=_paper_date(root),
        ideas=ideas,
        manifest=_load_json(root / "corpus" / "manifest.json"),
        allow_partial=allow_partial,
    )

    schema_path = root / "schema" / "section.schema.json"
    validator = None
    if schema_path.exists():
        try:
            schema = json.loads(schema_path.read_text(encoding="utf-8"))
            from jsonschema import Draft202012Validator

            validator = Draft202012Validator(schema)
        except Exception:  # noqa: BLE001
            validator = None

    for idea in ideas:
        code = idea["code"]
        slug = idea.get("slug", "")
        rel = f"ideas/{code}_{slug}/section.yaml"
        path = root / rel
        if not path.exists():
            data.section_errors[code] = [f"{rel}: file not found"]
            continue
        try:
            section = yaml.safe_load(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            data.section_errors[code] = [f"{rel}: YAML parse error: {exc}"]
            continue
        errs = _section_errors(section, idea, validator, rel)
        if errs:
            data.section_errors[code] = errs
        else:
            data.sections[code] = section

    summary_path = root / "evidence" / "summary.json"
    if not summary_path.exists():
        data.evidence_errors.append("evidence/summary.json: file not found")
    else:
        try:
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            data.evidence_errors.append(f"evidence/summary.json: JSON parse error: {exc}")
        else:
            data.evidence = summary if isinstance(summary, dict) else None
            data.evidence_errors.extend(_validate_evidence_summary(summary, ideas))

    interop_path = root / "evidence" / "interop_results.json"
    if not interop_path.exists():
        data.interop_errors.append("evidence/interop_results.json: file not found")
    else:
        try:
            interop = json.loads(interop_path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            data.interop_errors.append(f"evidence/interop_results.json: JSON parse error: {exc}")
        else:
            data.interop = interop if isinstance(interop, dict) else None
            data.interop_errors.extend(_validate_interop_results(interop, ideas))

    validation = _load_json(root / "evidence" / "validation.json")
    if isinstance(validation, dict):
        data.validation = validation

    for attr, rel in AI_SUMMARY_FILES:
        path = root / rel
        errs_attr = data.active_summary_errors if attr == "active_summary" else data.baseline_errors
        if not path.exists():
            errs_attr.append(f"{rel}: file not found")
            continue
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            errs_attr.append(f"{rel}: JSON parse error: {exc}")
            continue
        errs_attr.extend(_validate_ai_summary(payload, ideas, rel))
        if not errs_attr:
            setattr(data, attr, payload if isinstance(payload, dict) else None)

    for code in data.codes:
        rel = f"evidence/active_inference/{code}.json"
        path = root / rel
        if not path.exists():
            data.active_model_errors.append(f"{rel}: file not found")
            continue
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            data.active_model_errors.append(f"{rel}: JSON parse error: {exc}")
            continue
        errs = _validate_active_model_file(payload, code, rel)
        if errs:
            data.active_model_errors.extend(errs)
        else:
            data.active_models[code] = payload

    figures_dir = root / "manuscript" / "figures"
    expected_figures = [f"manuscript/figures/{name}" for name in SUMMARY_FIGURES]
    expected_figures.extend(f"manuscript/figures/models/{code}.png" for code in data.codes)
    for rel in expected_figures:
        path = root / rel
        if not path.exists():
            data.figure_errors.append(f"{rel}: file not found")
        elif path.stat().st_size == 0:
            data.figure_errors.append(f"{rel}: file is empty")
        else:
            data.figures_available.add(rel)
    if not figures_dir.exists():
        data.figure_errors.append("manuscript/figures: directory not found")

    for rel_name in NARRATIVE_FILES + SUPPORT_FILES:
        path = root / "manuscript" / rel_name
        if not path.exists():
            data.narrative_errors.append(f"manuscript/{rel_name}: file not found")

    return data


def input_problems(data: PaperData) -> list[str]:
    """Input problems that block a final (non-partial) build."""
    problems: list[str] = []
    if len(data.ideas) != EXPECTED_MODELS:
        problems.append(f"corpus/ideas.yaml: found {len(data.ideas)} ideas, expected {EXPECTED_MODELS}")
    if data.incomplete_codes:
        problems.append(
            f"sections: {len(data.incomplete_codes)} of {len(data.codes)} incomplete or missing "
            f"({_compress_codes(data.incomplete_codes)})"
        )
        for code in data.incomplete_codes[:6]:
            errs = data.section_errors.get(code, [])
            if errs:
                problems.append(f"  {errs[0]}")
        if len(data.incomplete_codes) > 6:
            problems.append(f"  ... and {len(data.incomplete_codes) - 6} more incomplete sections")
    problems.extend(data.evidence_errors)
    problems.extend(data.interop_errors)
    problems.extend(data.active_summary_errors)
    problems.extend(data.baseline_errors)
    problems.extend(data.active_model_errors)
    problems.extend(data.figure_errors)
    problems.extend(data.narrative_errors)
    return problems


# ---------------------------------------------------------------------------
# Markdown rendering of dynamic sections


def _port_list(ports: Any) -> str:
    if not isinstance(ports, list) or not ports:
        return "n/a"
    parts = []
    for port in ports:
        if not isinstance(port, dict):
            continue
        name = _norm_ws(port.get("port", "unknown"))
        sem = _norm_ws(port.get("semantic_type", "unknown"))
        parts.append(f"`{name}` ({_escape_md(sem)})")
    return "; ".join(parts) if parts else "n/a"


def _triple_list(items: Any, prefix: str) -> str:
    if not isinstance(items, list):
        return "n/a"
    out: list[str] = []
    for item in sorted(items, key=lambda x: x.get("index", 99) if isinstance(x, dict) else 99):
        if isinstance(item, dict):
            out.append(f"{prefix}{item.get('index', '?')} {_escape_md(item.get('name', 'n/a'))}")
    return "; ".join(out) if out else "n/a"


def _idea_kind_label(value: Any) -> str:
    return _norm_ws(str(value)).replace("_", " ")


def _balance_parens(text: str) -> str:
    while text.count("(") > text.count(")") and "(" in text:
        text = text[: text.rfind("(")].rstrip(" ,;:—–")
    return text


def _condense_field(text: Any, max_words: int, delimiters: list[str], min_words: int = 8) -> str:
    """Fit a structured field into prose by cutting at a clause boundary.

    The cut is only made at a natural punctuation/connective boundary; if no
    boundary is available the full field is kept rather than truncating mid-phrase.
    """
    s = _norm_ws(text).rstrip(" .")
    words = s.split()
    if len(words) <= max_words:
        return s
    parts = re.split(r"(?<=[.!?])\s+", s)
    if len(parts) > 1 and len(parts[0].split()) <= max_words:
        return parts[0].rstrip(" .")
    window = " ".join(words[:max_words])
    for delim in delimiters:
        idx = window.rfind(delim)
        if idx != -1 and len(window[:idx].split()) >= min_words:
            return _balance_parens(window[:idx].rstrip(" ,;:—–"))
    return s


def _sentence(text: Any) -> str:
    s = _norm_ws(text).rstrip(" .;:,")
    if not s:
        return "n/a."
    return s if s.endswith(("?", "!")) else s + "."


_CLAUSE_DELIMS = [
    "; ", " — ", " – ", ": ", " because ", " while ", " whereas ",
    ", reflecting ", ", while ", ", whereas ", ", and ", ", but ", ", which ", ", or ", ", ",
]


def _condense_request(text: Any) -> str:
    return _condense_field(text, 30, _CLAUSE_DELIMS, min_words=9)


def _condense_decision_maker(text: Any) -> str:
    return _condense_field(text, 24, _CLAUSE_DELIMS, min_words=10)


def _condense_preference(text: Any) -> str:
    return _condense_field(text, 26, _CLAUSE_DELIMS, min_words=10)


def _condense_prior(text: Any) -> str:
    return _condense_field(
        text, 20, [" because ", " since ", ", reflecting ", " reflecting ", "; ", ": ", ", "], min_words=8
    )


def _condense_dynamics(text: Any) -> str:
    return _condense_field(
        text, 24, ["; ", ": ", " — ", ", while ", ", whereas ", ", and ", ", "], min_words=10
    )


def _condense_tradeoff(text: Any) -> str:
    return _condense_field(text, 28, ["; ", ": ", ", while ", ", whereas ", ", and "], min_words=12)


def _condense_success(text: Any) -> str:
    return _condense_field(
        text, 20, ["; ", ": ", ", while ", ", and ", ", but ", ", "], min_words=8
    )


def _condense_failure(text: Any) -> str:
    return _condense_field(
        text, 18, ["; ", ": ", ", or ", ", and ", ", but ", ", "], min_words=8
    )


def _evidence_for(section_models: dict[str, Any] | None, code: str) -> dict[str, Any] | None:
    if isinstance(section_models, dict):
        entry = section_models.get(code)
        if isinstance(entry, dict):
            return entry
    return None


def model_heading(number: int, code: str, name: str) -> str:
    return f"### 3.{number + 3} Model {number} ({code}) — {name}"


def model_figure_number(number: int) -> int:
    return FIG_MODEL_OFFSET + number


def _fmt_signed(value: Any, digits: int = 3) -> str:
    f = _as_float(value)
    if f is None:
        return "n/a"
    return f"{f:+.{digits}f}"


def _named_action_counts(section: dict[str, Any], counts: Any) -> str:
    if not (isinstance(counts, list) and len(counts) == 3):
        return _fmt_int_or_list(counts)
    actions = section.get("gnn_model", {}).get("actions", [])
    parts: list[str] = []
    for i in range(3):
        name = ""
        if isinstance(actions, list) and i < len(actions) and isinstance(actions[i], dict):
            name = _norm_ws(actions[i].get("name", ""))
        label = f"u{i} {_escape_md(name)}" if name else f"u{i}"
        parts.append(f"{label} = {counts[i]}")
    return "; ".join(parts)


def _gates_summary(entry: dict[str, Any]) -> str:
    checks = entry.get("checks") if isinstance(entry.get("checks"), dict) else {}
    if not checks:
        return "gates " + ("PASS" if entry.get("thresholds_passed") is True else "FAIL")
    failed = [key for key in AI_CHECK_KEYS if checks.get(key) is False]
    failed += [key for key, value in checks.items() if key not in AI_CHECK_KEYS and value is False]
    n_pass = sum(1 for value in checks.values() if value is True)
    status = "PASS" if entry.get("thresholds_passed") is True else "FAIL"
    detail = f"{n_pass}/{len(checks)} criteria"
    if failed:
        detail += f"; failed: {', '.join(failed)}"
    return f"gates {status} ({detail})"


def _active_reading_paragraph(section: dict[str, Any]) -> str:
    active = section.get("active_inference")
    if not isinstance(active, dict):
        return "**Active inference reading.** No structured active-inference reading was supplied for this model."
    problem = _sentence(_escape_md(active.get("inference_problem", "")))
    epistemic = _sentence(_escape_md(active.get("epistemic_value", "")))
    pragmatic = _sentence(_escape_md(active.get("pragmatic_value", "")))
    policy = _sentence(_escape_md(active.get("policy_reading", "")))
    return (
        f"**Active inference reading.** {problem} "
        f"*Epistemic value:* {epistemic} "
        f"*Pragmatic value:* {pragmatic} "
        f"*Policy reading:* {policy}"
    )


def _active_evidence_paragraph(
    section: dict[str, Any],
    active_entry: dict[str, Any] | None,
    baseline_entry: dict[str, Any] | None,
) -> str:
    if not isinstance(active_entry, dict):
        text = (
            "**Active inference evidence (v2).** Per-model active-inference evidence was not available "
            "for this build."
        )
        if isinstance(baseline_entry, dict):
            text += (
                f" The v1 baseline used {baseline_entry.get('distinct_actions', 'n/a')} of 3 actions "
                f"(action counts {_fmt_int_or_list(baseline_entry.get('action_counts'))}) and "
                f"reported {_gates_summary(baseline_entry)}."
            )
        return text
    metrics = active_entry.get("metrics") if isinstance(active_entry.get("metrics"), dict) else active_entry
    gate_entry = dict(metrics)
    gate_entry["thresholds_passed"] = active_entry.get("thresholds_passed", metrics.get("thresholds_passed"))
    timesteps = metrics.get("timesteps", "n/a")
    distinct = metrics.get("distinct_actions", "n/a")
    counts = metrics.get("action_counts")
    counts_named = _named_action_counts(section, counts)
    parts = [
        f"**Active inference evidence (v2).** On the {timesteps}-step seeded rollout the refined model "
        f"used {distinct} of 3 actions ({counts_named}); normalized action entropy "
        f"{_fmt(metrics.get('action_entropy_normalized'))}, maximum single-action share "
        f"{_fmt(metrics.get('max_action_share'))}, preference gain {_fmt(metrics.get('preference_gain'))}, "
        f"mean chosen expected utility {_fmt(metrics.get('mean_chosen_expected_utility'))}, mean chosen "
        f"information gain {_fmt(metrics.get('mean_chosen_info_gain'))}, mean normalized policy entropy "
        f"{_fmt(metrics.get('policy_entropy_normalized_mean'))}, belief entropy "
        f"{_fmt(metrics.get('belief_entropy_initial'))} → {_fmt(metrics.get('belief_entropy_final'))} "
        f"(reduction {_fmt_signed(metrics.get('belief_entropy_reduction'))}), and EFE recomputation "
        f"maximum absolute error {_fmt(metrics.get('efe_recomputation_max_abs_error'), 2)}; "
        f"{_gates_summary(gate_entry)}."
    ]
    if isinstance(baseline_entry, dict):
        parts.append(
            f"The v1 baseline used {baseline_entry.get('distinct_actions', 'n/a')} of 3 actions "
            f"({_named_action_counts(section, baseline_entry.get('action_counts'))}), passed "
            f"{_gates_summary(baseline_entry)}, with normalized action entropy "
            f"{_fmt(baseline_entry.get('action_entropy_normalized'))}, maximum single-action share "
            f"{_fmt(baseline_entry.get('max_action_share'))}, preference gain "
            f"{_fmt(baseline_entry.get('preference_gain'))}, mean chosen EU "
            f"{_fmt(baseline_entry.get('mean_chosen_expected_utility'))}, mean chosen IG "
            f"{_fmt(baseline_entry.get('mean_chosen_info_gain'))}, belief entropy "
            f"{_fmt(baseline_entry.get('belief_entropy_initial'))} → "
            f"{_fmt(baseline_entry.get('belief_entropy_final'))} (reduction "
            f"{_fmt_signed(baseline_entry.get('belief_entropy_reduction'))}), and EFE error "
            f"{_fmt(baseline_entry.get('efe_recomputation_max_abs_error'), 2)}."
        )
    return " ".join(parts)


def model_figure_caption(number: int, code: str, name: str) -> str:
    caption = (
        f"Figure {model_figure_number(number)}. Model {number} ({code}) — {name}. "
        "Six-panel evidence figure from the recorded GNN matrices and seeded PyMDP rollout: "
        "(A) likelihood A(o|s); (B) action-conditioned dynamics B(u, s', s) for the three actions; "
        "(C) log-preference C, initial prior D, and habit prior E; (D) closed-loop posterior beliefs "
        "q(s) over timesteps with the true-state, observation, and chosen-action strips; "
        "(E) per-timestep chosen-action expected utility and state information gain with the maximum "
        "policy posterior probability; and (F) diagnostics and threshold status. "
        "Illustrative 3×3×3 model of the essay's decision structure, not an empirical forecast."
    )
    return _norm_ws(caption).replace("[", "(").replace("]", ")").replace("*", "")


def model_figure_markdown(number: int, code: str, name: str) -> str:
    alt = model_figure_caption(number, code, name)
    return f"![{alt}](figures/models/{code}.png)"


def render_model_subsection(
    section: dict[str, Any],
    evidence_entry: dict[str, Any] | None,
    *,
    active_entry: dict[str, Any] | None = None,
    baseline_entry: dict[str, Any] | None = None,
    figure_available: bool = False,
) -> str:
    """Generate one model subsection from section.yaml + evidence entries."""
    number = int(section["number"])
    code = str(section["code"])
    model = section["gnn_model"]
    name = str(model["name"])
    contributors = ", ".join(str(c) for c in section.get("contributors", []))
    team = str(section.get("contributor_team", ""))
    title = _escape_md(section.get("title", ""))
    part_title = _escape_md(section.get("part_title", ""))
    group = _escape_md(section.get("section", ""))
    kind = _idea_kind_label(section.get("idea_kind", ""))
    call_clause = "; explicit call to builders" if section.get("call_to_builders") is True else ""

    req = _condense_request(section.get("request_or_prediction", ""))
    attr = (
        f"**Idea and source.** {_escape_md(req)}. "
        f"{_escape_md(contributors)} ({_escape_md(team)}), \"{title},\" "
        f"*{part_title}*, {group}; {kind}{call_clause}."
    )

    model_para = (
        f"**GNN model.** Decision maker: {_sentence(_escape_md(_condense_decision_maker(model.get('decision_maker', ''))))} "
        f"Hidden states: {_triple_list(model.get('hidden_states'), 's')}. "
        f"Observations: {_triple_list(model.get('observations'), 'o')}. "
        f"Actions: {_triple_list(model.get('actions'), 'u')}. "
        f"{_sentence(_escape_md(_condense_preference(model.get('preference', ''))))} "
        f"{_sentence(_escape_md(_condense_prior(model.get('prior', ''))))} "
        f"{_sentence(_escape_md(_condense_dynamics(model.get('dynamics', ''))))} "
        f"Key tradeoff: {_sentence(_escape_md(_condense_tradeoff(model.get('key_tradeoff', ''))))}"
    )

    interop = section.get("interoperability", {}) if isinstance(section.get("interoperability"), dict) else {}
    evaluation = section.get("evaluation", {}) if isinstance(section.get("evaluation"), dict) else {}
    limits = section.get("assumptions_and_limits", [])
    n_limits = len(limits) if isinstance(limits, list) else 0
    success = _condense_success(evaluation.get("success_signal", ""))
    failure = _condense_failure(evaluation.get("failure_signal", ""))
    ports_para = (
        f"**Ports and evaluation.** Consumes {_port_list(interop.get('consumes'))}; "
        f"exposes {_port_list(interop.get('exposes'))}. "
        f"Evaluation: success = {_escape_md(success)}; failure = {_escape_md(failure)}. "
        f"Limits: illustrative 3×3×3, not an empirical forecast or test of theses "
        f"({n_limits} stated limits)."
    )

    if isinstance(evidence_entry, dict):
        ev = (
            f"**Standalone evidence.** valid/rendered/executed/simulated = "
            f"{_yesno(evidence_entry.get('gnn_valid'))}/{_yesno(evidence_entry.get('rendered'))}/"
            f"{_yesno(evidence_entry.get('executed'))}/{_yesno(evidence_entry.get('simulation_success'))}; "
            f"horizon {evidence_entry.get('num_timesteps', 'n/a')} steps; "
            f"action counts u0/u1/u2 = {_fmt_int_or_list(evidence_entry.get('action_counts'))}."
        )
    else:
        ev = "**Standalone evidence.** Not available for this build (no evidence summary entry supplied for this model)."

    reading = _active_reading_paragraph(section)
    ai_ev = _active_evidence_paragraph(section, active_entry, baseline_entry)
    blocks = [
        model_heading(number, code, name),
        attr,
        model_para,
        reading,
        ai_ev,
        ports_para,
        ev,
    ]
    if figure_available:
        blocks.append(model_figure_markdown(number, code, name))
    return "\n\n".join(blocks)


def _inventory_table(data: PaperData) -> str:
    groups: dict[tuple[int, str], list[dict[str, Any]]] = defaultdict(list)
    for idea in data.ideas:
        groups[(int(idea.get("part", 0)), str(idea.get("section", "")))].append(idea)
    lines = [
        "| Part | Section group | Codes | Corpus ideas | Sections in this build |",
        "| ---: | --- | --- | ---: | ---: |",
    ]
    total_ideas = 0
    total_built = 0
    for (part, group), items in groups.items():
        codes = [x["code"] for x in items]
        code_label = codes[0] if len(codes) == 1 else f"{codes[0]}–{codes[-1]}"
        built = sum(1 for c in codes if c in data.sections)
        total_ideas += len(items)
        total_built += built
        lines.append(
            f"| {part} | {_cell(group)} | {code_label} | {len(items)} | {built} |"
        )
    lines.append(f"| **Total** |  | {data.codes[0]}–{data.codes[-1]} | **{total_ideas}** | **{total_built}** |")
    return "\n".join(lines)


def _render_results_3_1(data: PaperData) -> list[str]:
    out: list[str] = []
    out.append("### 3.1 Corpus and section inventory")
    out.append("")
    by_part = Counter(int(i.get("part", 0)) for i in data.ideas)
    groups = {(int(i.get("part", 0)), str(i.get("section", ""))) for i in data.ideas}
    paragraphs = sum(len(i.get("paragraphs", [])) for i in data.ideas)
    words = sum(int(i.get("word_count", 0)) for i in data.ideas)
    source_phrase = (
        f"The frozen corpus contains {len(data.ideas)} contributions from the two a16z "
        f"Big Ideas 2027 posts: {by_part.get(1, 0)} in Part 1 and {by_part.get(2, 0)} in Part 2, "
        f"distributed across {len(groups)} section groups."
    )
    if paragraphs and words:
        source_phrase += f" The archived paragraphs total {paragraphs} paragraphs and {words:,} source words."
    out.append(source_phrase)
    out.append("")
    out.append("Table 1. Corpus and section inventory in publication order.")
    out.append("")
    out.append(_inventory_table(data))
    out.append("")
    ctb = [i["code"] for i in data.ideas if i.get("call_to_builders") is True]
    if ctb:
        out.append(
            f"The corpus metadata flags {len(ctb)} contributions as explicit calls to builders "
            f"({', '.join(ctb)}); the flag comes from the frozen extraction and is not a quality judgment."
        )
    else:
        out.append("The corpus metadata records no contributions flagged as explicit calls to builders.")
    out.append("")
    if data.sections:
        kinds = Counter(_idea_kind_label(s.get("idea_kind", "unknown")) for s in data.sections.values())
        kind_phrase = ", ".join(f"{k} ({v})" for k, v in sorted(kinds.items()))
        if data.incomplete_codes:
            out.append(
                f"This partial build includes {len(data.sections)} of {len(data.ideas)} completed structured "
                f"sections; among those, idea_kind is {kind_phrase}."
            )
        else:
            out.append(f"Across the {len(data.sections)} completed sections, idea_kind is {kind_phrase}.")
        out.append("")
    if not data.incomplete_codes:
        out.append(
            f"Every completed section also carries the required structured `active_inference` reading "
            f"(`inference_problem`, `epistemic_value`, `pragmatic_value`, and `policy_reading`), which is "
            f"rendered in each model subsection in Section 3 and summarized in Figure {FIG_CORPUS_MAP}."
        )
        out.append("")
    if "manuscript/figures/fig_corpus_map.png" in data.figures_available:
        caption = (
            f"Figure {FIG_CORPUS_MAP}. Corpus map of the {len(data.ideas)} models across the six section "
            "groups, one row per model, showing the model number, code, name, distinct actions used, "
            "normalized action entropy H, and preference gain from the seeded rollouts. The map displays "
            "illustrative model diagnostics, not empirical forecasts."
        )
        out.append(f"![{caption}](figures/fig_corpus_map.png)")
        out.append("")
    return out


def _evidence_entries(data: PaperData) -> list[tuple[str, dict[str, Any]]]:
    if not isinstance(data.evidence, dict):
        return []
    models = data.evidence.get("models")
    if not isinstance(models, dict):
        return []
    entries: list[tuple[str, dict[str, Any]]] = []
    allowed = set(data.codes if not data.allow_partial else data.complete_codes)
    for code in data.codes:
        if code not in allowed:
            continue
        entry = models.get(code)
        if isinstance(entry, dict):
            entries.append((code, entry))
    return entries


def _action_diversity_counts(data: PaperData) -> tuple[Counter[int], int]:
    """Count models by how many distinct actions appear in their action histogram."""
    counts: Counter[int] = Counter()
    n = 0
    for _, entry in _evidence_entries(data):
        ac = entry.get("action_counts")
        if isinstance(ac, list) and len(ac) == 3 and all(isinstance(x, int) and not isinstance(x, bool) for x in ac):
            counts[sum(1 for x in ac if x > 0)] += 1
            n += 1
    return counts, n


def _action_diversity_sentence(data: PaperData, *, include_implication: bool = False) -> str:
    counts, n = _action_diversity_counts(data)
    if not n:
        return ""
    one, two, three, zero = counts.get(1, 0), counts.get(2, 0), counts.get(3, 0), counts.get(0, 0)
    parts = [f"{one} used a single action at every timestep", f"{two} used two actions", f"{three} used all three"]
    if zero:
        parts.append(f"{zero} recorded no actions")
    sentence = f"Across the seeded rollouts ({n} models with action histograms), " + "; ".join(parts) + "."
    if include_implication:
        if three == 0 and one > 0:
            sentence += (
                " Action selection was therefore concentrated: the rollouts demonstrate valid, executable "
                "models and preference-consistent action bias under the illustrative priors, not rich policy exploration."
            )
        else:
            sentence += (
                " The rollouts document the action patterns induced by the illustrative priors; they are "
                "descriptive diagnostics, not a substantive finding about any domain."
            )
    return sentence


def _render_results_3_2(data: PaperData) -> list[str]:
    out: list[str] = []
    out.append("### 3.2 Standalone validation, rendering, execution, and active-inference refinement")
    out.append("")
    entries = _evidence_entries(data)
    if not entries:
        out.append(
            "Standalone pipeline evidence was not available for this build because no usable "
            "`evidence/summary.json` entries were supplied. No validation, rendering, execution, "
            "or simulation results are reported."
        )
        out.append("")
        return out

    n = len(entries)
    stages = [
        ("`gnn validate --strict` (`gnn_valid`)", "gnn_valid"),
        ("Canonical extraction and PyMDP rendering (`rendered`)", "rendered"),
        ("Rendered script execution (`executed`)", "executed"),
        ("Seeded simulation completed (`simulation_success`)", "simulation_success"),
    ]
    counts = {key: sum(1 for _, e in entries if e.get(key) is True) for _, key in stages}
    out.append(
        f"The standalone evidence summary supplies per-model results for {n} models. "
        f"Table 2 reports the number passing each stage of the pipeline."
    )
    out.append("")
    out.append("Table 2. Standalone pipeline outcomes from evidence/summary.json.")
    out.append("")
    out.append("| Standalone stage | Models passing |")
    out.append("| --- | ---: |")
    for label, key in stages:
        out.append(f"| {label} | {counts[key]} / {n} |")
    out.append("")

    failures = [(label, key, [c for c, e in entries if e.get(key) is not True]) for label, key in stages]
    failures = [(label, key, codes) for label, key, codes in failures if codes]
    if failures:
        fail_bits = "; ".join(f"{key}: {', '.join(codes)}" for _, key, codes in failures)
        out.append(f"Stage failures or missing passes: {fail_bits}.")
    else:
        out.append(f"All {n} models with evidence entries are marked as passing all four stages.")
    out.append("")

    diversity_sentence = _action_diversity_sentence(data)
    if diversity_sentence:
        out.append(diversity_sentence)
        out.append("")

    beliefs = [e.get("all_beliefs_valid") for _, e in entries if isinstance(e.get("all_beliefs_valid"), bool)]
    if beliefs:
        n_valid_beliefs = sum(1 for b in beliefs if b is True)
        out.append(
            f"All belief trajectories were marked valid in {n_valid_beliefs} of {len(beliefs)} models."
        )
        out.append("")

    variables = [e["variables"] for _, e in entries if isinstance(e.get("variables"), (int, float)) and not isinstance(e.get("variables"), bool)]
    connections = [e["connections"] for _, e in entries if isinstance(e.get("connections"), (int, float)) and not isinstance(e.get("connections"), bool)]
    horizons = [e["num_timesteps"] for _, e in entries if isinstance(e.get("num_timesteps"), (int, float)) and not isinstance(e.get("num_timesteps"), bool)]
    descriptors = []
    if variables:
        descriptors.append(f"{_range_phrase(variables, 'variable')} per model")
    if connections:
        descriptors.append(f"{_range_phrase(connections, 'connection')} per model")
    if horizons:
        descriptors.append(f"simulation horizons of {_range_phrase(horizons, 'timestep')}")
    if descriptors:
        out.append("The evidence records " + "; ".join(descriptors) + ".")
        out.append("")

    vfes = [_as_float(e.get("mean_variational_free_energy")) for _, e in entries]
    vfes = [v for v in vfes if v is not None]
    efes = [_as_float(e.get("mean_neg_efe")) for _, e in entries]
    efes = [v for v in efes if v is not None]
    if vfes or efes:
        bits = []
        if vfes:
            bits.append(f"mean variational free energy ranged from {min(vfes):.3f} to {max(vfes):.3f} across model means")
        if efes:
            bits.append(
                f"mean negative expected free energy (PyMDP neg-EFE, not EFE) ranged from {min(efes):.3f} to {max(efes):.3f}"
            )
        out.append(
            "As descriptive rollout diagnostics that depend on the illustrative priors and seeds, "
            + "; ".join(bits)
            + ". These quantities are not used as tests of the source theses."
        )
        out.append("")

    meta_bits = []
    if isinstance(data.evidence, dict):
        if data.evidence.get("generated_at"):
            meta_bits.append(f"generated at {_escape_md(data.evidence['generated_at'])}")
        if data.evidence.get("gnn_version"):
            meta_bits.append(f"GNN version {_escape_md(data.evidence['gnn_version'])}")
        if data.evidence.get("gnn_commit"):
            commit = str(data.evidence["gnn_commit"])
            meta_bits.append(f"GNN commit `{_escape_md(commit[:12])}`")
        if data.evidence.get("pymdp_version"):
            meta_bits.append(f"PyMDP version {_escape_md(data.evidence['pymdp_version'])}")
    if meta_bits:
        out.append("Evidence metadata: " + "; ".join(meta_bits) + ".")
        out.append("")

    if isinstance(data.validation, dict):
        counts_obj = data.validation.get("counts") if isinstance(data.validation.get("counts"), dict) else {}
        selected = counts_obj.get("selected")
        passed = counts_obj.get("passed")
        failed = counts_obj.get("failed")
        ran = data.validation.get("gnn_validation_ran")
        gerrs = data.validation.get("global_errors") if isinstance(data.validation.get("global_errors"), list) else []
        if selected is not None and passed is not None and failed is not None:
            out.append(
                f"The repository validation report (`evidence/validation.json`) records "
                f"{passed}/{selected} structured sections passing with {failed} failures; "
                f"external GNN CLI validation {'ran' if ran is True else 'did not run' if ran is False else 'status n/a'}; "
                f"{len(gerrs)} global error(s) reported."
            )
            out.append("")
    out.extend(_render_ai_refinement_results(data))
    return out


def _ai_summary_counts(summary: dict[str, Any] | None) -> dict[str, Any]:
    if not isinstance(summary, dict):
        return {}
    counts = summary.get("counts")
    return counts if isinstance(counts, dict) else {}


def _ai_checks_failed_text(summary: dict[str, Any] | None) -> str:
    counts = _ai_summary_counts(summary)
    failed = counts.get("checks_failed") if isinstance(counts.get("checks_failed"), dict) else {}
    if not failed:
        return "n/a"
    return ", ".join(f"{key} {failed.get(key, 0)}" for key in AI_CHECK_KEYS)


def _ai_group_sentence(refined: dict[str, Any], baseline: dict[str, Any] | None) -> str:
    groups = refined.get("groups") if isinstance(refined.get("groups"), dict) else {}
    base_groups = baseline.get("groups") if isinstance(baseline, dict) and isinstance(baseline.get("groups"), dict) else {}
    if not groups:
        return ""
    clauses: list[str] = []
    all_three: list[str] = []
    all_two: list[str] = []
    for name, group in groups.items():
        if not isinstance(group, dict):
            continue
        codes = group.get("codes") if isinstance(group.get("codes"), list) else []
        span = f"{codes[0]}–{codes[-1]}" if len(codes) > 1 else (codes[0] if codes else "n/a")
        counts = group.get("distinct_actions_counts") if isinstance(group.get("distinct_actions_counts"), dict) else {}
        if counts.get("3") == group.get("models") and group.get("models"):
            all_three.append(str(name))
        if counts.get("3") == 0 and counts.get("2") == group.get("models") and group.get("models"):
            all_two.append(str(name))
        base_group = base_groups.get(name) if isinstance(base_groups.get(name), dict) else None
        if base_group is not None:
            clauses.append(
                f"*{_escape_md(name)}* ({span}) passed {group.get('thresholds_passed', 'n/a')}/"
                f"{group.get('models', 'n/a')} gate sets (v1: {base_group.get('thresholds_passed', 'n/a')}/"
                f"{base_group.get('models', 'n/a')}), used 1/2/3 actions in "
                f"{counts.get('1', 0)}/{counts.get('2', 0)}/{counts.get('3', 0)} models, and averaged "
                f"chosen IG {_fmt(group.get('mean_chosen_info_gain'))} and preference gain "
                f"{_fmt(group.get('mean_preference_gain'))}"
            )
        else:
            clauses.append(
                f"*{_escape_md(name)}* ({span}) passed {group.get('thresholds_passed', 'n/a')}/"
                f"{group.get('models', 'n/a')} gate sets and averaged chosen IG "
                f"{_fmt(group.get('mean_chosen_info_gain'))}"
            )
    sentence = "At section-group level, " + "; ".join(clauses) + "."
    if all_three:
        sentence += " All three actions were used by every model in " + ", ".join(f"*{_escape_md(x)}*" for x in all_three) + "."
    if all_two:
        sentence += (
            " Every model in " + ", ".join(f"*{_escape_md(x)}*" for x in all_two)
            + " used exactly two actions, consistent with a deliberately dominated status-quo or shortcut option."
        )
    return sentence


def _ai_refinement_prose(data: PaperData) -> list[str]:
    refined = data.active_summary
    baseline = data.baseline_summary
    if not isinstance(refined, dict):
        return [
            "Per-model active-inference evidence (`evidence/active_inference_summary.json`) was not "
            "available for this build, so the v1-versus-v2 comparison is not reported."
        ]
    rc = _ai_summary_counts(refined)
    paragraphs: list[str] = []
    if isinstance(baseline, dict):
        bc = _ai_summary_counts(baseline)
        paragraphs.append(
            f"The v2 active-inference evidence evaluates every model with the same four quality gates used "
            f"for the v1 baseline: distinct actions ≥2, maximum single-action share ≤0.80, preference gain >0, "
            f"and EFE recomputation error ≤1e-2. In the recorded baseline, {bc.get('thresholds_passed', 'n/a')} "
            f"of {bc.get('models', 'n/a')} models passed all four gates (checks failed by criterion: "
            f"{_ai_checks_failed_text(baseline)}). After the v2 refinement, {rc.get('thresholds_passed', 'n/a')} "
            f"of {rc.get('models', 'n/a')} models pass all four gates (checks failed by criterion: "
            f"{_ai_checks_failed_text(refined)})."
        )
        paragraphs.append(
            f"What improved is policy breadth and epistemic engagement. The action-diversity distribution "
            f"(single / two / three actions) moved from "
            f"{bc.get('distinct_actions_1', 'n/a')} / {bc.get('distinct_actions_2', 'n/a')} / "
            f"{bc.get('distinct_actions_3', 'n/a')} to {rc.get('distinct_actions_1', 'n/a')} / "
            f"{rc.get('distinct_actions_2', 'n/a')} / {rc.get('distinct_actions_3', 'n/a')}; mean normalized "
            f"action entropy rose from {_fmt(bc.get('mean_action_entropy_normalized'))} to "
            f"{_fmt(rc.get('mean_action_entropy_normalized'))}; mean maximum single-action share fell from "
            f"{_fmt(bc.get('mean_max_action_share'))} to {_fmt(rc.get('mean_max_action_share'))}; and mean "
            f"chosen state information gain rose from {_fmt(bc.get('mean_chosen_info_gain'))} to "
            f"{_fmt(rc.get('mean_chosen_info_gain'))}."
        )
        paragraphs.append(
            f"Other metrics declined or did not improve, and the table reports them without spin. Mean "
            f"chosen expected utility fell from {_fmt(bc.get('mean_chosen_expected_utility'))} to "
            f"{_fmt(rc.get('mean_chosen_expected_utility'))}, mean preference gain fell from "
            f"{_fmt(bc.get('mean_preference_gain'))} to {_fmt(rc.get('mean_preference_gain'))}, and mean "
            f"normalized policy entropy fell from {_fmt(bc.get('mean_policy_entropy_normalized'))} to "
            f"{_fmt(rc.get('mean_policy_entropy_normalized'))}. Mean belief-entropy reduction moved from "
            f"{_fmt_signed(bc.get('mean_belief_entropy_reduction'))} to "
            f"{_fmt_signed(rc.get('mean_belief_entropy_reduction'))}, with mean final belief entropy "
            f"{_fmt(bc.get('mean_belief_entropy_final'))} → {_fmt(rc.get('mean_belief_entropy_final'))}. "
            "This is the expected shape of a design tradeoff rather than a free improvement: balanced, "
            "state-contingent policies give up some single-minded payoff to probe and adapt; epistemic "
            "actions and noisy observations can leave belief entropy high, and cyclic or ambiguous dynamics "
            "can keep it elevated at the horizon. A negative mean belief-entropy reduction was therefore "
            "not a success criterion. The maximum EFE recomputation error remained tiny "
            f"({_fmt(bc.get('max_efe_recomputation_error'), 2)} in v1, "
            f"{_fmt(rc.get('max_efe_recomputation_error'), 2)} in v2), confirming that the EU + IG "
            "decomposition still matches PyMDP's reported neg-EFE."
        )
    else:
        paragraphs.append(
            f"In the v2 active-inference evidence, {rc.get('thresholds_passed', 'n/a')} of "
            f"{rc.get('models', 'n/a')} models pass all four gates; action diversity (single / two / three) "
            f"is {rc.get('distinct_actions_1', 'n/a')} / {rc.get('distinct_actions_2', 'n/a')} / "
            f"{rc.get('distinct_actions_3', 'n/a')}, mean normalized action entropy is "
            f"{_fmt(rc.get('mean_action_entropy_normalized'))}, mean preference gain is "
            f"{_fmt(rc.get('mean_preference_gain'))}, mean chosen EU is "
            f"{_fmt(rc.get('mean_chosen_expected_utility'))}, mean chosen IG is "
            f"{_fmt(rc.get('mean_chosen_info_gain'))}, and mean belief-entropy reduction is "
            f"{_fmt_signed(rc.get('mean_belief_entropy_reduction'))}. The v1 baseline summary was not "
            "available in this build, so no before/after change is claimed."
        )
    d1, d2, d3 = rc.get("distinct_actions_1", 0), rc.get("distinct_actions_2", 0), rc.get("distinct_actions_3", 0)
    if isinstance(d1, int) and isinstance(d2, int) and isinstance(d3, int) and (d2 + d3):
        paragraphs.append(
            f"In the refined evidence, {d3} models use all three actions, while {d2} use two; in the "
            "two-action cases one option (typically a status-quo or shortcut action) is deliberately "
            "dominated in the designed dynamics so the remaining two encode the essay's real tradeoff."
        )
    group_sentence = _ai_group_sentence(refined, baseline if isinstance(baseline, dict) else None)
    if group_sentence:
        paragraphs.append(group_sentence)
    return paragraphs


def _render_ai_refinement_results(data: PaperData) -> list[str]:
    out: list[str] = []
    out.append("#### Active-inference refinement: v1 baseline versus v2 refined evidence")
    out.append("")
    refined = data.active_summary
    baseline = data.baseline_summary
    if not isinstance(refined, dict):
        out.append(
            "The active-inference summary (`evidence/active_inference_summary.json`) was not available "
            "for this build, so no baseline-versus-refined comparison is reported."
        )
        out.append("")
        return out
    rc = _ai_summary_counts(refined)
    if isinstance(baseline, dict):
        bc = _ai_summary_counts(baseline)
        rows: list[tuple[str, str, str, str]] = []

        def add_num(label: str, key: str, digits: int = 3, signed: bool = False) -> None:
            rv = _as_float(rc.get(key))
            bv = _as_float(bc.get(key))
            rs = _fmt(rc.get(key), digits)
            bs = _fmt(bc.get(key), digits)
            if rv is not None and bv is not None:
                delta = f"{rv - bv:+.{digits}f}"
            else:
                delta = "n/a"
            rows.append((label, bs, rs, delta))

        rows.append(
            (
                "Models passing all four gates",
                f"{bc.get('thresholds_passed', 'n/a')} / {bc.get('models', 'n/a')}",
                f"{rc.get('thresholds_passed', 'n/a')} / {rc.get('models', 'n/a')}",
                f"{int(rc.get('thresholds_passed', 0)) - int(bc.get('thresholds_passed', 0)):+d}"
                if isinstance(rc.get("thresholds_passed"), int) and isinstance(bc.get("thresholds_passed"), int)
                else "n/a",
            )
        )
        rows.append(
            (
                "Distinct actions 1 / 2 / 3",
                f"{bc.get('distinct_actions_1', 'n/a')} / {bc.get('distinct_actions_2', 'n/a')} / {bc.get('distinct_actions_3', 'n/a')}",
                f"{rc.get('distinct_actions_1', 'n/a')} / {rc.get('distinct_actions_2', 'n/a')} / {rc.get('distinct_actions_3', 'n/a')}",
                f"{int(rc.get('distinct_actions_1', 0)) - int(bc.get('distinct_actions_1', 0)):+d} / "
                f"{int(rc.get('distinct_actions_2', 0)) - int(bc.get('distinct_actions_2', 0)):+d} / "
                f"{int(rc.get('distinct_actions_3', 0)) - int(bc.get('distinct_actions_3', 0)):+d}",
            )
        )
        add_num("Mean distinct actions", "mean_distinct_actions")
        add_num("Mean normalized action entropy", "mean_action_entropy_normalized")
        add_num("Mean maximum single-action share", "mean_max_action_share")
        add_num("Mean preference gain", "mean_preference_gain")
        add_num("Mean chosen expected utility (EU)", "mean_chosen_expected_utility")
        add_num("Mean chosen state information gain (IG)", "mean_chosen_info_gain")
        add_num("Mean belief-entropy reduction (initial - final)", "mean_belief_entropy_reduction", signed=True)
        add_num("Mean final belief entropy", "mean_belief_entropy_final")
        add_num("Mean normalized policy entropy", "mean_policy_entropy_normalized")
        add_num("Max EFE recomputation error", "max_efe_recomputation_error", digits=2)
        rows.append(
            (
                "Checks failed by criterion",
                _ai_checks_failed_text(baseline),
                _ai_checks_failed_text(refined),
                "n/a",
            )
        )
        out.append("Table 3. Active-inference diagnostics: v1 baseline versus v2 refined evidence.")
        out.append("")
        out.append("| Metric | v1 baseline | v2 refined | Change (v2 - v1) |")
        out.append("| --- | --- | --- | --- |")
        for label, base_s, ref_s, delta in rows:
            out.append(f"| {_cell(label)} | {_cell(base_s)} | {_cell(ref_s)} | {_cell(delta)} |")
        out.append("")
    else:
        out.append(
            "Table 3 is omitted because the v1 baseline summary "
            "(`evidence/baseline_v1_active_inference.json`) was not available in this build."
        )
        out.append("")
    for para in _ai_refinement_prose(data):
        out.append(para)
        out.append("")
    if "manuscript/figures/fig_active_inference_dashboard.png" in data.figures_available:
        caption = (
            f"Figure {FIG_AI_DASHBOARD}. Active-inference dashboard for the {rc.get('models', 'n/a')} refined "
            "models: distinct actions used per model with the ≥2 threshold guide, maximum single-action share "
            "with the ≤0.80 guide, preference gain per model with the zero guide, and mean chosen expected "
            "utility versus mean chosen state information gain, colored by section group. Panels display "
            "illustrative rollout diagnostics, not empirical evidence."
        )
        out.append(f"![{caption}](figures/fig_active_inference_dashboard.png)")
        out.append("")
    return out


def _render_results_3_3(data: PaperData) -> list[str]:
    out: list[str] = []
    out.append("### 3.3 Interoperability results")
    out.append("")
    interop = data.interop if isinstance(data.interop, dict) else None
    if interop is None:
        out.append(
            "Interoperability results were not available for this build because no usable "
            "`evidence/interop_results.json` was supplied. No chain coverage or response-rate "
            "results are reported."
        )
        out.append("")
        return out

    chains = interop.get("chains") if isinstance(interop.get("chains"), list) else []
    coverage = interop.get("coverage") if isinstance(interop.get("coverage"), dict) else {}
    summary = interop.get("summary") if isinstance(interop.get("summary"), dict) else {}
    expected = coverage.get("models_expected")
    covered = coverage.get("models_covered") if isinstance(coverage.get("models_covered"), list) else []
    uncovered = coverage.get("uncovered") if isinstance(coverage.get("uncovered"), list) else []
    expected_s = str(expected) if expected is not None else "n/a"
    covered_s = str(len(covered))
    uncovered_s = ", ".join(str(x) for x in uncovered) if uncovered else "none"
    out.append(
        f"The interoperability evidence reports {len(chains)} chains. Coverage lists "
        f"{covered_s} of {expected_s} expected models as covered, with uncovered models: {uncovered_s}; "
        f"`chains_covering_all` is {str(coverage.get('chains_covering_all')).lower() if 'chains_covering_all' in coverage else 'n/a'}."
    )
    out.append("")
    if summary:
        out.append("Table 4. Interoperability summary from evidence/interop_results.json.")
        out.append("")
        out.append("| Summary metric | Value |")
        out.append("| --- | ---: |")
        rows = [
            ("Chains", "n_chains", False),
            ("Section loops", "section_loops", False),
            ("Spanning loops", "spanning_loops", False),
            ("Mean edge response rate", "mean_response_rate", True),
            ("Minimum edge response rate", "min_edge_response_rate", True),
            ("Maximum edge response rate", "max_edge_response_rate", True),
        ]
        for label, key, is_rate in rows:
            val = summary.get(key)
            val_s = _fmt_rate(val) if is_rate else _fmt(val, 0)
            out.append(f"| {label} | {val_s} |")
        out.append("")
    if chains:
        out.append("The chains and their mean response rates are listed below in evidence order.")
        out.append("")
        for chain in chains:
            if not isinstance(chain, dict):
                continue
            seq = chain.get("sequence")
            seq_s = " → ".join(str(x) for x in seq) if isinstance(seq, list) else "n/a"
            seeds = chain.get("seeds")
            if isinstance(seeds, list) and seeds and all(isinstance(s, int) for s in seeds):
                seeds_s = f"{min(seeds)}–{max(seeds)}" if seeds == list(range(min(seeds), max(seeds) + 1)) else ", ".join(str(s) for s in seeds)
            else:
                seeds_s = _fmt_int_or_list(seeds)
            steps_s = _fmt_int_or_list(chain.get("steps"))
            out.append(
                f"- `{chain.get('id', 'n/a')}` — *{_escape_md(chain.get('title', 'n/a'))}* "
                f"({_escape_md(chain.get('kind', 'n/a'))}; {len(seq) if isinstance(seq, list) else 'n/a'} models: {seq_s}; "
                f"{steps_s} steps; seeds {seeds_s}; mean response rate {_fmt_rate(chain.get('mean_response_rate'))})."
            )
        out.append("")
        edge_total = sum(len(c.get("edges", [])) for c in chains if isinstance(c, dict) and isinstance(c.get("edges"), list))
        if edge_total:
            out.append(
                f"The chains comprise {edge_total} edges in total; edge mappings, rationales, and per-edge effects "
                "are recorded in `evidence/interop_results.json`."
            )
            out.append("")
    if "manuscript/figures/fig_interop_chains.png" in data.figures_available:
        caption = (
            f"Figure {FIG_INTEROP_CHAINS}. Interoperability chains over the {len(data.ideas)} models: mean edge "
            "response rate per chain (left, colored by section loop versus spanning loop) and a chain-coverage "
            "matrix over all model codes in corpus order (right), with the Part 1 / Part 2 boundary marked. "
            "The figure is generated from evidence/interop_results.json and displays coupling mechanics for "
            "illustrative models, not economic effects."
        )
        out.append(f"![{caption}](figures/fig_interop_chains.png)")
        out.append("")
    out.append(
        "Response rates are descriptive comparisons between coupled runs and autonomous baselines for these "
        "illustrative models; they are not estimates of real-world effects."
    )
    out.append("")
    return out


def render_results(data: PaperData) -> str:
    lines: list[str] = ["## 3 Results", ""]
    lines.extend(_render_results_3_1(data))
    lines.extend(_render_results_3_2(data))
    lines.extend(_render_results_3_3(data))
    lines.append(
        "The following subsections present each completed model in publication order. Each subsection "
        "reports the source attribution, idea and request, GNN model semantics, the structured Active "
        "Inference reading, v2 active-inference evidence with the v1 baseline comparison, typed ports, "
        "evaluation signals and limits, standalone evidence, and the model's six-panel evidence figure. "
        "Subsection numbers follow model order; figure numbers continue from Figure 3."
    )
    lines.append("")
    models = data.evidence.get("models") if isinstance(data.evidence, dict) and isinstance(data.evidence.get("models"), dict) else {}
    baseline_models = (
        data.baseline_summary.get("models")
        if isinstance(data.baseline_summary, dict) and isinstance(data.baseline_summary.get("models"), dict)
        else {}
    )
    for code in data.complete_codes:
        section = data.sections[code]
        figure_available = f"manuscript/figures/models/{code}.png" in data.figures_available
        lines.append(
            render_model_subsection(
                section,
                _evidence_for(models, code),
                active_entry=data.active_models.get(code),
                baseline_entry=baseline_models.get(code) if isinstance(baseline_models, dict) else None,
                figure_available=figure_available,
            )
        )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


# ---------------------------------------------------------------------------
# Placeholder context for narrative sources


def _provenance_bullets(data: PaperData) -> str:
    bullets: list[str] = []
    manifest = data.manifest if isinstance(data.manifest, dict) else {}
    sources = manifest.get("sources") if isinstance(manifest.get("sources"), list) else []
    for src in sources:
        if not isinstance(src, dict):
            continue
        bits = [f"**{_escape_md(src.get('part_title', 'Source'))}**"]
        if src.get("url"):
            bits.append(f"<{src['url']}>")
        meta = []
        if src.get("published"):
            meta.append(f"published {src['published']}")
        if src.get("retrieved"):
            meta.append(f"retrieved {src['retrieved']}")
        if src.get("ideas") is not None:
            meta.append(f"{src['ideas']} ideas")
        if meta:
            bits.append("; ".join(meta))
        raw = []
        if src.get("raw_file"):
            raw.append(f"raw HTML `{src['raw_file']}`")
        if isinstance(src.get("raw_bytes"), int):
            raw.append(f"{src['raw_bytes']:,} bytes")
        if src.get("raw_sha256"):
            raw.append(f"SHA-256 `{str(src['raw_sha256'])[:16]}…` (full digest in `corpus/manifest.json`)")
        if raw:
            bits.append("; ".join(raw))
        bullets.append("- " + ". ".join(bits) + ".")
    if not bullets:
        by_part: dict[int, list[dict[str, Any]]] = defaultdict(list)
        for idea in data.ideas:
            by_part[int(idea.get("part", 0))].append(idea)
        for part in sorted(by_part):
            items = by_part[part]
            first = items[0]
            bullets.append(
                f"- **{_escape_md(first.get('part_title', f'Part {part}'))}** "
                f"({len(items)} ideas); raw manifest metadata was not available in this build."
            )
    return "\n".join(bullets)


def _group_comparison_table(data: PaperData) -> str:
    groups: dict[tuple[int, str], list[dict[str, Any]]] = defaultdict(list)
    for idea in data.ideas:
        groups[(int(idea.get("part", 0)), str(idea.get("section", "")))].append(idea)
    ref_groups = (
        data.active_summary.get("groups")
        if isinstance(data.active_summary, dict) and isinstance(data.active_summary.get("groups"), dict)
        else {}
    )
    base_groups = (
        data.baseline_summary.get("groups")
        if isinstance(data.baseline_summary, dict) and isinstance(data.baseline_summary.get("groups"), dict)
        else {}
    )
    lines = [
        "| Group (part) | Codes | Ideas | Horizon | AI gates v1→v2 | Distinct 1/2/3 (v2) | Mean action H v1→v2 | Mean IG v1→v2 |",
        "| --- | --- | ---: | --- | --- | --- | --- | --- |",
    ]
    for (part, group), ideas in groups.items():
        codes = [x["code"] for x in ideas]
        code_label = codes[0] if len(codes) == 1 else f"{codes[0]}–{codes[-1]}"
        sections = [data.sections[c] for c in codes if c in data.sections]
        horizons = [
            s["gnn_model"]["horizon"]
            for s in sections
            if isinstance(s.get("gnn_model", {}).get("horizon"), int)
            and not isinstance(s.get("gnn_model", {}).get("horizon"), bool)
        ]
        if horizons:
            med = statistics.median(horizons)
            med_s = str(int(med)) if float(med).is_integer() else f"{med:g}"
            horizon_s = f"{med_s} ({min(horizons)}–{max(horizons)})"
        else:
            horizon_s = "n/a"
        rg = ref_groups.get(group) if isinstance(ref_groups, dict) else None
        bg = base_groups.get(group) if isinstance(base_groups, dict) else None
        if isinstance(rg, dict):
            gates_s = (
                f"{bg.get('thresholds_passed', 'n/a') if isinstance(bg, dict) else 'n/a'}/"
                f"{rg.get('models', 'n/a')} → {rg.get('thresholds_passed', 'n/a')}/{rg.get('models', 'n/a')}"
            )
            counts = rg.get("distinct_actions_counts") if isinstance(rg.get("distinct_actions_counts"), dict) else {}
            distinct_s = f"{counts.get('1', 0)}/{counts.get('2', 0)}/{counts.get('3', 0)}"
            if isinstance(bg, dict):
                h_s = (
                    f"{_fmt(bg.get('mean_action_entropy_normalized'), 2)} → "
                    f"{_fmt(rg.get('mean_action_entropy_normalized'), 2)}"
                )
                ig_s = (
                    f"{_fmt(bg.get('mean_chosen_info_gain'), 2)} → "
                    f"{_fmt(rg.get('mean_chosen_info_gain'), 2)}"
                )
            else:
                h_s = _fmt(rg.get("mean_action_entropy_normalized"), 2)
                ig_s = _fmt(rg.get("mean_chosen_info_gain"), 2)
        else:
            gates_s = distinct_s = h_s = ig_s = "n/a"
        lines.append(
            f"| {_cell(group)} ({part}) | {code_label} | {len(ideas)} | {horizon_s} | "
            f"{_cell(gates_s)} | {distinct_s} | {_cell(h_s)} | {_cell(ig_s)} |"
        )
    return "\n".join(lines)


def _software_versions_sentence(data: PaperData) -> str:
    ev = data.evidence if isinstance(data.evidence, dict) else None
    if not ev:
        return "Standalone evidence and software version metadata were not available in this partial build."
    bits = []
    if ev.get("gnn_version"):
        bits.append(f"GNN version {_escape_md(ev['gnn_version'])}")
    if ev.get("gnn_commit"):
        commit = str(ev["gnn_commit"])
        bits.append(f"GNN commit `{_escape_md(commit[:12])}`")
    if ev.get("pymdp_version"):
        bits.append(f"PyMDP version {_escape_md(ev['pymdp_version'])}")
    if not bits:
        return "The evidence summary did not record software version metadata."
    return "The standalone evidence records " + ", ".join(bits) + "."


def _ai_abstract_sentence(data: PaperData) -> str:
    refined = data.active_summary
    baseline = data.baseline_summary
    if not isinstance(refined, dict):
        return ""
    rc = _ai_summary_counts(refined)
    if isinstance(baseline, dict):
        bc = _ai_summary_counts(baseline)
        return (
            f"A structured v2 Active Inference refinement of the illustrative matrices raised the models "
            f"passing all four quality gates from {bc.get('thresholds_passed', 'n/a')} to "
            f"{rc.get('thresholds_passed', 'n/a')} of {rc.get('models', 'n/a')} and action diversity "
            f"(single/two/three actions) from {bc.get('distinct_actions_1', 'n/a')}/"
            f"{bc.get('distinct_actions_2', 'n/a')}/{bc.get('distinct_actions_3', 'n/a')} to "
            f"{rc.get('distinct_actions_1', 'n/a')}/{rc.get('distinct_actions_2', 'n/a')}/"
            f"{rc.get('distinct_actions_3', 'n/a')}, with mean normalized action entropy rising from "
            f"{_fmt(bc.get('mean_action_entropy_normalized'))} to "
            f"{_fmt(rc.get('mean_action_entropy_normalized'))} and mean chosen state information gain from "
            f"{_fmt(bc.get('mean_chosen_info_gain'))} to {_fmt(rc.get('mean_chosen_info_gain'))}. "
            f"The refinement traded away single-minded payoff: mean chosen expected utility fell from "
            f"{_fmt(bc.get('mean_chosen_expected_utility'))} to "
            f"{_fmt(rc.get('mean_chosen_expected_utility'))}, mean preference gain from "
            f"{_fmt(bc.get('mean_preference_gain'))} to {_fmt(rc.get('mean_preference_gain'))}, and mean "
            f"belief-entropy reduction from {_fmt_signed(bc.get('mean_belief_entropy_reduction'))} to "
            f"{_fmt_signed(rc.get('mean_belief_entropy_reduction'))} (no mean belief-entropy reduction)."
        )
    return (
        f"In the v2 active-inference evidence, {rc.get('thresholds_passed', 'n/a')} of "
        f"{rc.get('models', 'n/a')} models pass all four quality gates, with action diversity "
        f"(single/two/three) {rc.get('distinct_actions_1', 'n/a')}/"
        f"{rc.get('distinct_actions_2', 'n/a')}/{rc.get('distinct_actions_3', 'n/a')}."
    )


def _v1_quality_problem(data: PaperData) -> str:
    baseline = data.baseline_summary
    if not isinstance(baseline, dict):
        return (
            "In the first-release baseline evidence, many models selected a single action at every timestep "
            "and none used all three actions; the baseline summary was not available in this build."
        )
    bc = _ai_summary_counts(baseline)
    return (
        f"In the first-release v1 baseline evidence, {bc.get('distinct_actions_1', 'n/a')} of "
        f"{bc.get('models', 'n/a')} models selected a single action at every timestep, "
        f"{bc.get('distinct_actions_2', 'n/a')} used two actions, and "
        f"{bc.get('distinct_actions_3', 'n/a')} used all three; only "
        f"{bc.get('thresholds_passed', 'n/a')} of {bc.get('models', 'n/a')} met all four quality gates "
        f"(mean normalized action entropy {_fmt(bc.get('mean_action_entropy_normalized'))}, mean maximum "
        f"single-action share {_fmt(bc.get('mean_max_action_share'))})."
    )


def _refined_conclusion_sentence(data: PaperData) -> str:
    refined = data.active_summary
    baseline = data.baseline_summary
    if not isinstance(refined, dict):
        return "the active-inference summary was not available in this build"
    rc = _ai_summary_counts(refined)
    if isinstance(baseline, dict):
        bc = _ai_summary_counts(baseline)
        return (
            f"{rc.get('thresholds_passed', 'n/a')} of {rc.get('models', 'n/a')} models met all four quality "
            f"gates, compared with {bc.get('thresholds_passed', 'n/a')} of {bc.get('models', 'n/a')} in the "
            f"v1 baseline, and {rc.get('distinct_actions_3', 'n/a')} models used all three actions"
        )
    return (
        f"{rc.get('thresholds_passed', 'n/a')} of {rc.get('models', 'n/a')} models met all four quality gates"
    )


def _figures_count(data: PaperData) -> int:
    return len(data.figures_available)


def _abstract_results(data: PaperData) -> str:
    entries = _evidence_entries(data)
    parts: list[str] = []
    if entries:
        n = len(entries)
        counts = {
            "gnn_valid": sum(1 for _, e in entries if e.get("gnn_valid") is True),
            "rendered": sum(1 for _, e in entries if e.get("rendered") is True),
            "executed": sum(1 for _, e in entries if e.get("executed") is True),
            "simulated": sum(1 for _, e in entries if e.get("simulation_success") is True),
        }
        parts.append(
            f"Of the {n} models with evidence entries, {counts['gnn_valid']} passed strict GNN validation, "
            f"{counts['rendered']} rendered to PyMDP, {counts['executed']} executed, and "
            f"{counts['simulated']} completed a seeded simulation."
        )
    else:
        parts.append(
            f"This partial development build includes {len(data.sections)} of {len(data.ideas)} completed "
            "model sections; standalone pipeline evidence was not available, so no validation, execution, "
            "or simulation results are reported."
        )
    ai_sentence = _ai_abstract_sentence(data)
    if ai_sentence:
        parts.append(ai_sentence)
    n_figs = _figures_count(data)
    if n_figs:
        parts.append(
            f"The paper embeds {n_figs} evidence-grounded figures: three summary figures (corpus map, "
            "active-inference dashboard, and interoperability chains) and one six-panel figure for each model."
        )
    interop = data.interop if isinstance(data.interop, dict) else None
    if interop:
        chains = interop.get("chains") if isinstance(interop.get("chains"), list) else []
        cov = interop.get("coverage") if isinstance(interop.get("coverage"), dict) else {}
        summ = interop.get("summary") if isinstance(interop.get("summary"), dict) else {}
        covered = cov.get("models_covered") if isinstance(cov.get("models_covered"), list) else []
        expected = cov.get("models_expected", "n/a")
        bits = [f"{len(chains)} interoperability chains covered {len(covered)} of {expected} models"]
        if _as_float(summ.get("mean_response_rate")) is not None:
            bits.append(
                f"mean edge response rate {_fmt_rate(summ.get('mean_response_rate'))} "
                f"(range {_fmt_rate(summ.get('min_edge_response_rate'))}–{_fmt_rate(summ.get('max_edge_response_rate'))})"
            )
        parts.append("In the interoperability evaluation, " + " with ".join(bits) + ".")
    else:
        parts.append("Interoperability results were not available in this build, so no chain coverage or response rates are reported.")
    return " ".join(parts)


def _interop_discussion_sentence(data: PaperData) -> str:
    interop = data.interop if isinstance(data.interop, dict) else None
    if not interop:
        return "Interoperability results were not available in this build, so the coupling discussion remains methodological."
    chains = interop.get("chains") if isinstance(interop.get("chains"), list) else []
    cov = interop.get("coverage") if isinstance(interop.get("coverage"), dict) else {}
    summ = interop.get("summary") if isinstance(interop.get("summary"), dict) else {}
    covered = cov.get("models_covered") if isinstance(cov.get("models_covered"), list) else []
    expected = cov.get("models_expected", "n/a")
    if _as_float(summ.get("mean_response_rate")) is not None:
        return (
            f"In this build, {len(chains)} chains covered {len(covered)} of {expected} models with a mean edge "
            f"response rate of {_fmt_rate(summ.get('mean_response_rate'))} "
            f"(range {_fmt_rate(summ.get('min_edge_response_rate'))}–{_fmt_rate(summ.get('max_edge_response_rate'))})."
        )
    return f"In this build, {len(chains)} chains covered {len(covered)} of {expected} models; response-rate summary values were not available."


def _interop_rate_interpretation(data: PaperData) -> str:
    interop = data.interop if isinstance(data.interop, dict) else None
    if not interop:
        return "No interoperability response-rate summary was available in this build."
    summ = interop.get("summary") if isinstance(interop.get("summary"), dict) else {}
    rate = _as_float(summ.get("mean_response_rate"))
    if rate is None:
        return "The interoperability summary did not report a mean response rate."
    pct = f"{rate * 100:.1f}%"
    lo = _fmt_rate(summ.get("min_edge_response_rate"))
    hi = _fmt_rate(summ.get("max_edge_response_rate"))
    if rate < 0.25:
        return (
            f"The rate is modest in absolute terms: averaged over edges, roughly {pct} of downstream seed-steps "
            f"chose a different action than in the matched autonomous baseline (edge rates span {lo}–{hi}). "
            "Even with complete model coverage, coupling changed downstream actions in a minority of steps "
            "under this protocol."
        )
    return (
        f"The corpus mean edge response rate is {rate:.3f} ({pct}; edge rates span {lo}–{hi}). "
        "This is a descriptive property of the protocol, not an effect size."
    )


def _policy_diversity_discussion(data: PaperData) -> str:
    refined = data.active_summary
    baseline = data.baseline_summary
    if not isinstance(refined, dict):
        return _action_diversity_sentence(data, include_implication=True) or (
            "Standalone rollout action histograms were not available in this build, so no claims about "
            "action diversity are made."
        )
    rc = _ai_summary_counts(refined)
    base_sentence = ""
    if isinstance(baseline, dict):
        bc = _ai_summary_counts(baseline)
        base_sentence = (
            f"In the v1 baseline, {bc.get('distinct_actions_1', 'n/a')} of {bc.get('models', 'n/a')} models "
            f"used a single action at every timestep, {bc.get('distinct_actions_2', 'n/a')} used two actions, "
            f"and {bc.get('distinct_actions_3', 'n/a')} used all three, with mean normalized action entropy "
            f"{_fmt(bc.get('mean_action_entropy_normalized'))} and maximum single-action share "
            f"{_fmt(bc.get('mean_max_action_share'))}; only {bc.get('thresholds_passed', 'n/a')} of "
            f"{bc.get('models', 'n/a')} met all four quality gates. "
        )
    return base_sentence + (
        f"After the v2 refinement, {rc.get('distinct_actions_1', 'n/a')} models use a single action, "
        f"{rc.get('distinct_actions_2', 'n/a')} use two, and {rc.get('distinct_actions_3', 'n/a')} use all "
        f"three; mean normalized action entropy is {_fmt(rc.get('mean_action_entropy_normalized'))}, mean "
        f"maximum single-action share is {_fmt(rc.get('mean_max_action_share'))}, and "
        f"{rc.get('thresholds_passed', 'n/a')} of {rc.get('models', 'n/a')} models pass all four gates. "
        "The change is a state- and belief-contingent redesign of illustrative matrices updated alongside "
        "the structured readings, not a change in the GNN interface, the solver, or empirical calibration. "
        "It shows that valid GNN files can also be made to exercise distinct policy responses; it does not "
        "show that those responses are empirically right."
    )


def _ai_discussion_prose(data: PaperData) -> str:
    refined = data.active_summary
    baseline = data.baseline_summary
    if not isinstance(refined, dict):
        return (
            "The active-inference summary was not available in this build, so the discussion of the v2 "
            "refinement remains methodological: threshold-guided matrix design is model refinement, not "
            "empirical validation."
        )
    rc = _ai_summary_counts(refined)
    paragraphs: list[str] = []
    if isinstance(baseline, dict):
        bc = _ai_summary_counts(baseline)
        paragraphs.append(
            "**Matrix design as a design intervention.** The v2 pass redesigned the illustrative `A`, `B`, "
            "`C`, `D`, and `E` matrices so that action appropriateness depends on the hidden state or the "
            "current belief, while keeping the frozen 3×3×3 GNN interface, section inventory, ontology, and "
            "PyMDP pipeline unchanged. In the v1 baseline only "
            f"{bc.get('thresholds_passed', 'n/a')} of {bc.get('models', 'n/a')} models met all four quality "
            f"gates, and the action histogram was {bc.get('distinct_actions_1', 'n/a')}/"
            f"{bc.get('distinct_actions_2', 'n/a')}/{bc.get('distinct_actions_3', 'n/a')} for one/two/three "
            f"actions; in v2, {rc.get('thresholds_passed', 'n/a')} of {rc.get('models', 'n/a')} models pass "
            f"all four gates and the histogram is {rc.get('distinct_actions_1', 'n/a')}/"
            f"{rc.get('distinct_actions_2', 'n/a')}/{rc.get('distinct_actions_3', 'n/a')}. The thresholds "
            "themselves (distinct actions ≥2, maximum single-action share ≤0.80, preference gain >0, EFE "
            "recomputation error ≤1e-2) were chosen after observing v1 and are design targets, so the "
            "before/after comparison is a design intervention on illustrative priors, not a hypothesis test."
        )
        paragraphs.append(
            "**Epistemic versus pragmatic balance.** The refinement deliberately shifted policy weight from "
            "single-minded payoff toward information-seeking adaptability. Mean normalized action entropy rose "
            f"from {_fmt(bc.get('mean_action_entropy_normalized'))} to "
            f"{_fmt(rc.get('mean_action_entropy_normalized'))} and mean chosen state information gain rose "
            f"from {_fmt(bc.get('mean_chosen_info_gain'))} to {_fmt(rc.get('mean_chosen_info_gain'))}, while "
            f"mean chosen expected utility fell from {_fmt(bc.get('mean_chosen_expected_utility'))} to "
            f"{_fmt(rc.get('mean_chosen_expected_utility'))} and mean preference gain fell from "
            f"{_fmt(bc.get('mean_preference_gain'))} to {_fmt(rc.get('mean_preference_gain'))}. At the same "
            f"time, mean normalized policy entropy fell from {_fmt(bc.get('mean_policy_entropy_normalized'))} "
            f"to {_fmt(rc.get('mean_policy_entropy_normalized'))}: at any single timestep the policy is often "
            "sharper, but because the belief state changes, the rollout as a whole uses more distinct actions. "
            "Mean belief-entropy reduction moved from "
            f"{_fmt_signed(bc.get('mean_belief_entropy_reduction'))} to "
            f"{_fmt_signed(rc.get('mean_belief_entropy_reduction'))}, and mean final belief entropy from "
            f"{_fmt(bc.get('mean_belief_entropy_final'))} to {_fmt(rc.get('mean_belief_entropy_final'))}. "
            "Belief-entropy reduction was a stretch goal, not a pass criterion: balanced probing, noisy "
            "likelihoods, and cyclic or ambiguous transitions can rationally leave beliefs comparatively "
            "uncertain, and an epistemic policy may deliberately move toward states that keep information "
            "available."
        )
        paragraphs.append(
            "**Deliberate shortcuts, Goodhart risk, and what remains untouched.** In v2, "
            f"{rc.get('distinct_actions_3', 'n/a')} models use all three actions while "
            f"{rc.get('distinct_actions_2', 'n/a')} use two; in the two-action cases one status-quo or "
            "shortcut action is deliberately dominated in the designed dynamics so that the remaining two "
            "express the essay's actual tradeoff rather than filling all three action slots. Because the "
            "thresholds were authored after seeing v1, a model can pass by satisfying the letter of the "
            "gates; the thresholds detect passivity, not empirical quality, and should not be read as a "
            f"quality score. The {_figures_count(data)} evidence-grounded figures make the workings auditable and communicable: "
            "each model figure exposes the likelihood, action-conditioned dynamics, preferences, closed-loop "
            "belief updating, chosen EU/IG, and diagnostics from the recorded evidence, so a reader can see "
            "why a policy switches or does not. None of this changes the epistemic status of the corpus: the "
            "priors are illustrative, the models are uncalibrated, and no result tests or forecasts any a16z "
            "Big Ideas 2027 prediction."
        )
    else:
        paragraphs.append(
            f"In v2, {rc.get('thresholds_passed', 'n/a')} of {rc.get('models', 'n/a')} models pass all four "
            f"quality gates and action diversity is {rc.get('distinct_actions_1', 'n/a')}/"
            f"{rc.get('distinct_actions_2', 'n/a')}/{rc.get('distinct_actions_3', 'n/a')} for one/two/three "
            "actions. Threshold-guided matrix design is model refinement, not empirical validation; the "
            "priors remain illustrative and the models remain uncalibrated."
        )
    return "\n\n".join(paragraphs)


def build_context(data: PaperData) -> dict[str, str]:
    by_part = Counter(int(i.get("part", 0)) for i in data.ideas)
    groups = {(int(i.get("part", 0)), str(i.get("section", ""))) for i in data.ideas}
    ctb = [i["code"] for i in data.ideas if i.get("call_to_builders") is True]
    return {
        "n_models": str(len(data.ideas)),
        "n_part1": str(by_part.get(1, 0)),
        "n_part2": str(by_part.get(2, 0)),
        "n_groups": str(len(groups)),
        "n_call_to_builders": str(len(ctb)),
        "call_to_builders_codes": ", ".join(ctb) if ctb else "none",
        "n_sections_built": str(len(data.sections)),
        "n_figures": str(_figures_count(data)),
        "corpus_provenance": _provenance_bullets(data),
        "abstract_results": _abstract_results(data),
        "group_comparison_table": _group_comparison_table(data),
        "interop_discussion_sentence": _interop_discussion_sentence(data),
        "interop_rate_interpretation": _interop_rate_interpretation(data),
        "software_versions": _software_versions_sentence(data),
        "v1_quality_problem": _v1_quality_problem(data),
        "refined_quality_summary": _ai_abstract_sentence(data)
        or "The active-inference summary was not available in this build.",
        "ai_discussion_prose": _ai_discussion_prose(data),
        "refined_conclusion_sentence": _refined_conclusion_sentence(data),
        "policy_diversity_summary": _action_diversity_sentence(data)
        or "Standalone rollout action histograms were not available in this build.",
        "policy_diversity_discussion": _policy_diversity_discussion(data),
    }


def _render_placeholders(text: str, ctx: dict[str, str], *, source: str) -> str:
    def repl(match: re.Match[str]) -> str:
        key = match.group(1)
        if key not in ctx:
            raise PaperBuildError(f"Unknown placeholder {{{{{key}}}}} in {source}")
        return ctx[key]

    rendered = PLACEHOLDER_RE.sub(repl, text)
    if "{{" in rendered or "}}" in rendered:
        raise PaperBuildError(f"Unresolved placeholder syntax remains in {source}")
    return rendered


# ---------------------------------------------------------------------------
# Per-model cards and manifest


def render_model_card(
    section: dict[str, Any],
    evidence_entry: dict[str, Any] | None,
    *,
    active_entry: dict[str, Any] | None = None,
    baseline_entry: dict[str, Any] | None = None,
    figure_available: bool = False,
) -> str:
    number = int(section["number"])
    code = str(section["code"])
    model = section["gnn_model"]
    src = section.get("source", {}) if isinstance(section.get("source"), dict) else {}
    interop = section.get("interoperability", {}) if isinstance(section.get("interoperability"), dict) else {}
    evaluation = section.get("evaluation", {}) if isinstance(section.get("evaluation"), dict) else {}
    lines: list[str] = [f"# {code} — {model['name']}", ""]
    lines.append(
        f"**Model number:** {number} · **Code:** {code} · **Part:** {section.get('part_title', '')} · "
        f"**Section group:** {section.get('section', '')}"
    )
    lines.append("")
    lines.append(
        f"**Contributors:** {', '.join(section.get('contributors', []))} ({section.get('contributor_team', '')})"
    )
    lines.append("")
    lines.append(
        f"**Source:** <{src.get('url', '')}> (anchor <{src.get('anchor', '')}>; published {src.get('published', '')}; "
        f"heading \"{src.get('heading', '')}\")"
    )
    lines.append("")
    lines.append(
        f"**Idea kind:** {_idea_kind_label(section.get('idea_kind', ''))} · "
        f"**Call to builders:** {str(section.get('call_to_builders')).lower()}"
    )
    lines.append("")
    lines.append("## Source excerpt")
    lines.append("")
    lines.append(f"> {src.get('excerpt', '')}")
    lines.append("")
    lines.append("## Thesis")
    lines.append("")
    lines.append(str(section.get("thesis", "")))
    lines.append("")
    lines.append("## Request or prediction")
    lines.append("")
    lines.append(str(section.get("request_or_prediction", "")))
    lines.append("")
    lines.append("## Mechanism")
    lines.append("")
    for step in section.get("mechanism", []):
        lines.append(f"1. {step}")
    lines.append("")
    lines.append("## Bottleneck")
    lines.append("")
    lines.append(str(section.get("bottleneck", "")))
    lines.append("")
    lines.append(f"## GNN model: {model.get('name', '')}")
    lines.append("")
    lines.append(f"- **Model class:** `{model.get('model_class', '')}`")
    lines.append(f"- **Decision maker:** {model.get('decision_maker', '')}")
    lines.append(f"- **Horizon:** {model.get('horizon', '')}")
    for title, key in (
        ("Hidden states", "hidden_states"),
        ("Observations", "observations"),
        ("Actions", "actions"),
    ):
        lines.append(f"- **{title}:**")
        for item in model.get(key, []):
            lines.append(f"  - `{item.get('index')}` **{item.get('name')}** — {item.get('meaning')}")
    lines.append(f"- **Preference:** {model.get('preference', '')}")
    lines.append(f"- **Dynamics:** {model.get('dynamics', '')}")
    lines.append(f"- **Prior:** {model.get('prior', '')}")
    lines.append(f"- **Key tradeoff:** {model.get('key_tradeoff', '')}")
    lines.append("")
    lines.append("## Active inference reading")
    lines.append("")
    active = section.get("active_inference") if isinstance(section.get("active_inference"), dict) else {}
    if active:
        lines.append(f"- **Inference problem:** {active.get('inference_problem', '')}")
        lines.append(f"- **Epistemic value:** {active.get('epistemic_value', '')}")
        lines.append(f"- **Pragmatic value:** {active.get('pragmatic_value', '')}")
        lines.append(f"- **Policy reading:** {active.get('policy_reading', '')}")
    else:
        lines.append("Not available in this build.")
    lines.append("")
    lines.append("## Interoperability")
    lines.append("")
    for label, key in (("Consumes", "consumes"), ("Exposes", "exposes")):
        lines.append(f"### {label}")
        lines.append("")
        for port in interop.get(key, []):
            lines.append(
                f"- `{port.get('port')}` ({port.get('semantic_type')}): {port.get('description')}"
            )
        lines.append("")
    lines.append("## Evaluation")
    lines.append("")
    lines.append(f"- **Success signal:** {evaluation.get('success_signal', '')}")
    lines.append(f"- **Failure signal:** {evaluation.get('failure_signal', '')}")
    metrics = evaluation.get("observable_metrics", [])
    lines.append(f"- **Observable metrics:** {', '.join(str(x) for x in metrics) if isinstance(metrics, list) else metrics}")
    lines.append("")
    lines.append("## Assumptions and limits")
    lines.append("")
    for limit in section.get("assumptions_and_limits", []):
        lines.append(f"- {limit}")
    lines.append("")
    lines.append("## Standalone evidence")
    lines.append("")
    if isinstance(evidence_entry, dict):
        for key in (
            "gnn_valid",
            "rendered",
            "executed",
            "simulation_success",
            "num_timesteps",
            "observation_counts",
            "action_counts",
            "mean_variational_free_energy",
            "mean_neg_efe",
            "all_beliefs_valid",
            "runtime_seconds",
        ):
            if key in evidence_entry:
                lines.append(f"- **{key}:** {evidence_entry[key]}")
        for key in sorted(k for k in evidence_entry if k not in {
            "code", "model_name", "gnn_valid", "rendered", "executed", "simulation_success",
            "num_timesteps", "observation_counts", "action_counts", "mean_variational_free_energy",
            "mean_neg_efe", "all_beliefs_valid", "runtime_seconds",
        }):
            lines.append(f"- **{key}:** {evidence_entry[key]}")
    else:
        lines.append("Not available for this build.")
    lines.append("")
    lines.append("## Active inference evidence (v2)")
    lines.append("")
    if isinstance(active_entry, dict):
        metrics = active_entry.get("metrics") if isinstance(active_entry.get("metrics"), dict) else {}
        gate_entry = dict(metrics)
        gate_entry["thresholds_passed"] = active_entry.get("thresholds_passed", metrics.get("thresholds_passed"))
        action_bits = ", ".join(
            f"u{i}: {name} = {metrics.get('action_counts', [0, 0, 0])[i]}"
            for i, name in enumerate(
                [
                    a.get("name", f"action {i}") if isinstance(a, dict) else f"action {i}"
                    for i, a in enumerate(section.get("gnn_model", {}).get("actions", []))
                ]
            )
            if isinstance(metrics.get("action_counts"), list) and len(metrics["action_counts"]) == 3
        )
        lines.append(
            f"- **Distinct actions:** {metrics.get('distinct_actions', 'n/a')} of 3"
            + (f" ({action_bits})" if action_bits else "")
        )
        lines.append(
            f"- **Normalized action entropy:** {_fmt(metrics.get('action_entropy_normalized'))} · "
            f"**maximum single-action share:** {_fmt(metrics.get('max_action_share'))}"
        )
        lines.append(
            f"- **Preference gain:** {_fmt(metrics.get('preference_gain'))} · "
            f"**mean chosen EU:** {_fmt(metrics.get('mean_chosen_expected_utility'))} · "
            f"**mean chosen IG:** {_fmt(metrics.get('mean_chosen_info_gain'))}"
        )
        lines.append(
            f"- **Mean normalized policy entropy:** {_fmt(metrics.get('policy_entropy_normalized_mean'))} · "
            f"**max policy probability (mean):** {_fmt(metrics.get('max_policy_prob_mean'))}"
        )
        lines.append(
            f"- **Belief entropy:** {_fmt(metrics.get('belief_entropy_initial'))} → "
            f"{_fmt(metrics.get('belief_entropy_final'))} "
            f"(reduction {_fmt_signed(metrics.get('belief_entropy_reduction'))})"
        )
        lines.append(
            f"- **EFE recomputation max absolute error:** "
            f"{_fmt(metrics.get('efe_recomputation_max_abs_error'), 2)}"
        )
        lines.append(f"- **Gates:** {_gates_summary(gate_entry)}")
        if isinstance(baseline_entry, dict):
            lines.append(
                f"- **v1 baseline:** {baseline_entry.get('distinct_actions', 'n/a')} of 3 actions "
                f"(counts {_fmt_int_or_list(baseline_entry.get('action_counts'))}), "
                f"{_gates_summary(baseline_entry)}; action entropy "
                f"{_fmt(baseline_entry.get('action_entropy_normalized'))}, preference gain "
                f"{_fmt(baseline_entry.get('preference_gain'))}, mean chosen EU "
                f"{_fmt(baseline_entry.get('mean_chosen_expected_utility'))}, mean chosen IG "
                f"{_fmt(baseline_entry.get('mean_chosen_info_gain'))}."
            )
    else:
        lines.append("Not available for this build.")
        if isinstance(baseline_entry, dict):
            lines.append(
                f"- **v1 baseline:** {baseline_entry.get('distinct_actions', 'n/a')} of 3 actions; "
                f"{_gates_summary(baseline_entry)}."
            )
    lines.append("")
    if figure_available:
        lines.append("## Figure")
        lines.append("")
        lines.append(f"![{model_figure_caption(number, code, str(model['name']))}](../../figures/models/{code}.png)")
        lines.append("")
    return "\n".join(lines)


def _write_model_cards(out_dir: Path, data: PaperData) -> list[dict[str, Any]]:
    cards_dir = out_dir / "generated" / "models"
    cards_dir.mkdir(parents=True, exist_ok=True)
    for old in cards_dir.glob("M*.md"):
        old.unlink()
    models_ev = data.evidence.get("models") if isinstance(data.evidence, dict) and isinstance(data.evidence.get("models"), dict) else {}
    baseline_models = (
        data.baseline_summary.get("models")
        if isinstance(data.baseline_summary, dict) and isinstance(data.baseline_summary.get("models"), dict)
        else {}
    )
    index: list[dict[str, Any]] = []
    for code in data.complete_codes:
        section = data.sections[code]
        number = int(section["number"])
        name = str(section["gnn_model"]["name"])
        figure_available = f"manuscript/figures/models/{code}.png" in data.figures_available
        card = render_model_card(
            section,
            _evidence_for(models_ev, code),
            active_entry=data.active_models.get(code),
            baseline_entry=baseline_models.get(code) if isinstance(baseline_models, dict) else None,
            figure_available=figure_available,
        )
        path = cards_dir / f"{code}.md"
        path.write_text(card, encoding="utf-8")
        index.append(
            {
                "number": number,
                "code": code,
                "model_name": name,
                "section_path": f"ideas/{code}_{section.get('slug')}/section.yaml",
                "card_path": f"generated/models/{code}.md",
                "subsection_heading": model_heading(number, code, name),
                "figure": f"figures/models/{code}.png",
                "figure_number": model_figure_number(number),
                "evidence_available": _evidence_for(models_ev, code) is not None,
                "active_inference_available": code in data.active_models,
                "baseline_available": isinstance(baseline_models, dict) and code in baseline_models,
            }
        )
    return index


def _input_hashes(root: Path) -> dict[str, str]:
    rels = [
        "corpus/ideas.yaml",
        "corpus/manifest.json",
        "evidence/summary.json",
        "evidence/interop_results.json",
        "evidence/validation.json",
        "evidence/active_inference_summary.json",
        "evidence/baseline_v1_active_inference.json",
    ] + [f"manuscript/{name}" for name in NARRATIVE_FILES + SUPPORT_FILES]
    for pattern in ("evidence/active_inference/M*.json", "manuscript/figures/*.png", "manuscript/figures/models/*.png"):
        for path in sorted(root.glob(pattern)):
            if path.is_file():
                rels.append(path.relative_to(root).as_posix())
    out: dict[str, str] = {}
    for rel in rels:
        path = root / rel
        if path.exists():
            out[rel] = _sha256(path)
    return out


# ---------------------------------------------------------------------------
# Pandoc / LaTeX pipeline


def _run(cmd: list[str], *, cwd: Path, env: dict[str, str] | None = None, timeout: int = 300) -> subprocess.CompletedProcess[str]:
    try:
        return subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True, env=env, timeout=timeout)
    except FileNotFoundError as exc:
        raise PaperBuildError(f"required executable not found: {cmd[0]}") from exc
    except subprocess.TimeoutExpired as exc:
        raise PaperBuildError(f"command timed out: {' '.join(cmd)}") from exc


def _build_env(paper_date: str) -> dict[str, str]:
    env = os.environ.copy()
    env.setdefault("SOURCE_DATE_EPOCH", _source_epoch(paper_date))
    env.setdefault("JAX_PLATFORMS", "cpu")
    return env


def _polish_cited_markdown(md: str) -> str:
    """Strip build-local metadata and convert the CSL refs div to a numbered list."""
    if md.startswith("---\n"):
        end = md.find("\n---\n", 4)
        if end != -1:
            fm_lines = md[4:end].splitlines()
            body = md[end + 5 :]
            new_fm: list[str] = []
            skip_list = False
            for line in fm_lines:
                key = line.split(":", 1)[0].strip()
                if key in {"bibliography", "reference-section-title", "csl", "link-citations"}:
                    skip_list = key == "bibliography"
                    continue
                if skip_list and line.lstrip().startswith("- "):
                    continue
                skip_list = False
                new_fm.append(line)
            md = "---\n" + "\n".join(new_fm) + "\n---\n" + body

    md = re.sub(r"^# References.*$", "## References", md, flags=re.M)

    lines = md.splitlines()
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^(:{3,})\s*\{#refs\b", line)
        if not m:
            out.append(line)
            i += 1
            continue
        open_colons = len(m.group(1))
        close_line = ":" * open_colons
        j = i + 1
        entries: list[str] = []
        current: list[str] | None = None
        while j < len(lines) and lines[j].strip() != close_line:
            ln = lines[j]
            if current is None:
                if re.match(r"^:{3,}\s*\{#ref-[^}]+\s+\.csl-entry\}", ln):
                    current = []
            else:
                if ln.strip() == ":::":
                    entries.append(_norm_ws(" ".join(current)))
                    current = None
                else:
                    current.append(ln.strip())
            j += 1
        if current is not None:
            entries.append(_norm_ws(" ".join(current)))
        if not entries:
            out.append(line)
            i += 1
            continue
        for idx, entry in enumerate(entries, start=1):
            out.append(f"{idx}. {entry}")
            out.append("")
        i = j + 1

    polished = "\n".join(out)
    polished = re.sub(r"\n{3,}", "\n\n", polished).strip() + "\n"
    return polished


def _assemble_markdown(data: PaperData, ctx: dict[str, str], root: Path) -> str:
    fm = [
        "---",
        f"title: {json.dumps(PAPER_TITLE, ensure_ascii=False)}",
        f"author: {json.dumps(PAPER_AUTHOR, ensure_ascii=False)}",
        f"date: {json.dumps(data.paper_date)}",
        "keywords: [" + ", ".join(json.dumps(k, ensure_ascii=False) for k in PAPER_KEYWORDS) + "]",
        "---",
        "",
    ]
    parts: list[str] = ["\n".join(fm)]
    if data.allow_partial:
        parts.append(
            f"> **Partial development build.** This build includes {len(data.sections)} of "
            f"{len(data.ideas)} model sections and was produced with `--allow-partial`; it is not "
            "the final manuscript.\n"
        )
    for name in NARRATIVE_FILES:
        text = (root / "manuscript" / name).read_text(encoding="utf-8")
        parts.append(_render_placeholders(text, ctx, source=name).rstrip())
        if name == "02_methods.md":
            parts.append(render_results(data).rstrip())
    combined = "\n\n".join(p.strip() for p in parts).rstrip() + "\n"
    if "{{" in combined or "}}" in combined:
        raise PaperBuildError("Unresolved placeholder remains in combined Markdown")
    return combined


def _find_pdf_engine() -> str | None:
    for name in ("tectonic", "xelatex", "pdflatex"):
        exe = shutil.which(name)
        if exe:
            return exe
    return None


def _compile_pdf(
    tex_path: Path,
    pdf_path: Path,
    paper_date: str,
    figures_dir: Path | None = None,
) -> str:
    """Compile the standalone .tex and return the engine name used."""
    engine = _find_pdf_engine()
    if engine is None:
        raise PaperBuildError(
            "No LaTeX PDF engine found (looked for tectonic, xelatex, pdflatex). "
            "Install one or pass --skip-pdf."
        )
    engine_name = Path(engine).name
    env = _build_env(paper_date)
    with tempfile.TemporaryDirectory(prefix="gnn-a16z-paper-") as tmp:
        tmpdir = Path(tmp)
        local_tex = tmpdir / tex_path.name
        shutil.copy2(tex_path, local_tex)
        if figures_dir is not None and figures_dir.exists():
            link = tmpdir / "figures"
            try:
                link.symlink_to(figures_dir.resolve(), target_is_directory=True)
            except OSError:
                shutil.copytree(figures_dir, link)
        if engine_name == "tectonic":
            cmd = [engine, local_tex.name]
            proc = _run(cmd, cwd=tmpdir, env=env, timeout=600)
            outputs = [proc.stdout, proc.stderr]
        elif engine_name in {"xelatex", "pdflatex"}:
            cmd = [engine, "-interaction=nonstopmode", "-halt-on-error", local_tex.name]
            proc = _run(cmd, cwd=tmpdir, env=env, timeout=600)
            outputs = [proc.stdout, proc.stderr]
            if proc.returncode == 0:
                proc2 = _run(cmd, cwd=tmpdir, env=env, timeout=600)
                outputs.extend([proc2.stdout, proc2.stderr])
                proc = proc2
        else:
            raise PaperBuildError(f"Unsupported PDF engine: {engine_name}")
        combined = "\n".join(outputs)
        if proc.returncode != 0:
            tail = combined.strip()[-2000:]
            raise PaperBuildError(f"{engine_name} failed to compile the LaTeX manuscript:\n{tail}")
        if "Missing character:" in combined and "There is no" in combined:
            bad_lines = [ln for ln in combined.splitlines() if "Missing character" in ln][:10]
            raise PaperBuildError(
                f"{engine_name} reported missing glyphs while compiling the manuscript:\n" + "\n".join(bad_lines)
            )
        produced = tmpdir / (local_tex.stem + ".pdf")
        if not produced.exists() or produced.stat().st_size == 0:
            raise PaperBuildError(f"{engine_name} did not produce a PDF file")
        pdf_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(produced, pdf_path)
    return engine_name


def _missing_figure_refs(data: PaperData, out_dir: Path) -> list[str]:
    errors: list[str] = []
    md_path = out_dir / f"{PAPER_SLUG}.md"
    if not md_path.exists():
        return errors
    md = md_path.read_text(encoding="utf-8")
    expected_summary = list(SUMMARY_FIGURES)
    for code in data.complete_codes:
        section = data.sections[code]
        number = int(section["number"])
        heading = model_heading(number, code, str(section["gnn_model"]["name"]))
        if heading not in md:
            errors.append(f"missing heading {heading!r}")
        fig_rel = f"figures/models/{code}.png"
        if f"manuscript/figures/models/{code}.png" in data.figures_available:
            if f"]({fig_rel})" not in md:
                errors.append(f"{md_path.name}: missing figure reference {fig_rel}")
            if not (out_dir / fig_rel).exists():
                errors.append(f"{md_path.name}: referenced figure {fig_rel} is not present in {out_dir}")
        card = out_dir / "generated" / "models" / f"{code}.md"
        if card.exists():
            card_text = card.read_text(encoding="utf-8")
            card_ref = f"](../../figures/models/{code}.png)"
            if f"manuscript/figures/models/{code}.png" in data.figures_available and card_ref not in card_text:
                errors.append(f"{card.name}: missing figure reference ../../figures/models/{code}.png")
    for name in expected_summary:
        if f"manuscript/figures/{name}" not in data.figures_available:
            continue
        if name == "fig_active_inference_dashboard.png" and not isinstance(data.active_summary, dict):
            continue
        if name == "fig_interop_chains.png" and not isinstance(data.interop, dict):
            continue
        fig_rel = f"figures/{name}"
        if f"]({fig_rel})" not in md:
            errors.append(f"{md_path.name}: missing summary figure reference {fig_rel}")
        if not (out_dir / fig_rel).exists():
            errors.append(f"{md_path.name}: referenced figure {fig_rel} is not present in {out_dir}")
    return errors


def _verify_text_outputs(out_dir: Path, data: PaperData) -> None:
    md_path = out_dir / f"{PAPER_SLUG}.md"
    if not md_path.exists():
        return
    md = md_path.read_text(encoding="utf-8")
    for code in data.complete_codes:
        section = data.sections[code]
        heading = model_heading(int(section["number"]), code, str(section["gnn_model"]["name"]))
        if heading not in md:
            raise PaperBuildError(f"Generated Markdown is missing model heading: {heading}")
    ref_errors = _missing_figure_refs(data, out_dir)
    if ref_errors:
        raise PaperBuildError("Generated outputs are missing expected figures: " + "; ".join(ref_errors[:6]))
    for path in [out_dir / f"{PAPER_SLUG}.md", out_dir / f"{PAPER_SLUG}.tex", out_dir / f"{PAPER_SLUG}.html"]:
        if path.exists():
            text = path.read_text(encoding="utf-8")
            if PLACEHOLDER_RE.search(text) or (path.suffix != ".tex" and ("{{" in text or "}}" in text)):
                raise PaperBuildError(f"Unresolved placeholder remains in {path.name}")
            if "TODO" in text:
                raise PaperBuildError(f"TODO placeholder remains in {path.name}")


def build_paper(
    root: Path = ROOT,
    out_dir: Path | None = None,
    *,
    allow_partial: bool = False,
    skip_pdf: bool = False,
) -> dict[str, Any]:
    """Build the IMRAD manuscript from repository inputs.

    Returns a report dictionary; raises PaperInputError when required inputs are
    missing/incomplete in a strict build, or PaperBuildError on toolchain errors.
    """
    root = Path(root).resolve()
    out_dir = Path(out_dir).resolve() if out_dir is not None else root / "manuscript"
    data = collect_data(root, allow_partial=allow_partial)
    if not allow_partial:
        problems = input_problems(data)
        if problems:
            raise PaperInputError(
                "Paper build requires all 46 complete sections (including active_inference), "
                "evidence/summary.json, evidence/interop_results.json, "
                "evidence/active_inference_summary.json, evidence/baseline_v1_active_inference.json, "
                "all 46 evidence/active_inference/Mxx.json files, and all 49 figures under "
                "manuscript/figures/.\nMissing or incomplete inputs:\n  - "
                + "\n  - ".join(problems)
            )
    for rel_name in NARRATIVE_FILES + SUPPORT_FILES:
        if not (root / "manuscript" / rel_name).exists():
            raise PaperInputError(f"Required manuscript source is missing: manuscript/{rel_name}")

    pandoc = shutil.which("pandoc")
    if not pandoc:
        raise PaperBuildError("pandoc is required to build Markdown/LaTeX/HTML outputs but was not found on PATH.")
    out_dir.mkdir(parents=True, exist_ok=True)
    figures_src = root / "manuscript" / "figures"
    if figures_src.exists() and out_dir.resolve() != (root / "manuscript").resolve():
        shutil.copytree(figures_src, out_dir / "figures", dirs_exist_ok=True)

    ctx = build_context(data)
    raw_md = _assemble_markdown(data, ctx, root)
    env = _build_env(data.paper_date)
    bib = root / "manuscript" / "references.bib"
    preamble = root / "manuscript" / "latex_preamble.tex"
    css = root / "manuscript" / "paper.css"

    with tempfile.TemporaryDirectory(prefix="gnn-a16z-paper-") as tmp:
        tmpdir = Path(tmp)
        combined_path = tmpdir / "combined.md"
        combined_path.write_text(raw_md, encoding="utf-8")
        cited_path = tmpdir / "cited.md"
        proc = _run(
            [
                pandoc,
                str(combined_path),
                "--citeproc",
                f"--bibliography={bib}",
                "--metadata",
                "reference-section-title=References",
                "-s",
                "-t",
                "markdown-smart",
                "-o",
                str(cited_path),
            ],
            cwd=tmpdir,
            env=env,
            timeout=300,
        )
        if proc.returncode != 0:
            raise PaperBuildError(f"pandoc citeproc step failed:\n{proc.stderr.strip()[-2000:]}")
        if not cited_path.exists():
            raise PaperBuildError("pandoc citeproc step produced no output")
        final_md = _polish_cited_markdown(cited_path.read_text(encoding="utf-8"))
        if "[@" in final_md:
            raise PaperBuildError("Unresolved citation key remains in generated Markdown")
        md_path = out_dir / f"{PAPER_SLUG}.md"
        md_path.write_text(final_md, encoding="utf-8")

        tex_path = out_dir / f"{PAPER_SLUG}.tex"
        proc = _run(
            [
                pandoc,
                str(md_path),
                "-s",
                "-t",
                "latex",
                f"--include-in-header={preamble}",
                "--toc",
                "--toc-depth=2",
                "-o",
                str(tex_path),
            ],
            cwd=tmpdir,
            env=env,
            timeout=300,
        )
        if proc.returncode != 0:
            raise PaperBuildError(f"pandoc LaTeX step failed:\n{proc.stderr.strip()[-2000:]}")

        html_path = out_dir / f"{PAPER_SLUG}.html"
        proc = _run(
            [
                pandoc,
                str(md_path),
                "-s",
                "-t",
                "html5",
                "--embed-resources",
                f"--resource-path={out_dir}",
                f"--css={css}",
                "--metadata",
                "lang=en",
                "--toc",
                "--toc-depth=2",
                "-o",
                str(html_path),
            ],
            cwd=tmpdir,
            env=env,
            timeout=300,
        )
        if proc.returncode != 0:
            raise PaperBuildError(f"pandoc HTML step failed:\n{proc.stderr.strip()[-2000:]}")

    pdf_path = out_dir / f"{PAPER_SLUG}.pdf"
    engine_used = None
    if not skip_pdf:
        engine_used = _compile_pdf(tex_path, pdf_path, data.paper_date, figures_dir=out_dir / "figures")
    elif pdf_path.exists():
        # A partial rebuild with --skip-pdf should not leave a stale PDF claiming to match the new text.
        pass

    model_index = _write_model_cards(out_dir, data)
    manifest = {
        "schema_version": "1.0",
        "paper": PAPER_SLUG,
        "paper_date": data.paper_date,
        "partial": bool(data.allow_partial),
        "n_models_included": len(model_index),
        "n_models_expected": len(data.ideas),
        "complete_inputs": not input_problems(data),
        "models": model_index,
        "figures": {
            "summary": [f"figures/{name}" for name in SUMMARY_FIGURES],
            "models": {code: f"figures/models/{code}.png" for code in data.complete_codes},
            "n_expected": EXPECTED_FIGURES,
            "n_available": len(data.figures_available),
        },
        "inputs": {
            "corpus": "corpus/ideas.yaml",
            "evidence_summary": "evidence/summary.json" if (root / "evidence" / "summary.json").exists() else None,
            "interop_results": "evidence/interop_results.json" if (root / "evidence" / "interop_results.json").exists() else None,
            "validation_report": "evidence/validation.json" if (root / "evidence" / "validation.json").exists() else None,
            "active_inference_summary": "evidence/active_inference_summary.json"
            if (root / "evidence" / "active_inference_summary.json").exists()
            else None,
            "baseline_v1_active_inference": "evidence/baseline_v1_active_inference.json"
            if (root / "evidence" / "baseline_v1_active_inference.json").exists()
            else None,
            "active_inference_per_model": "evidence/active_inference/"
            if (root / "evidence" / "active_inference").exists()
            else None,
            "figures_dir": "manuscript/figures/" if (root / "manuscript" / "figures").exists() else None,
            "narrative_sources": [f"manuscript/{n}" for n in NARRATIVE_FILES],
        },
        "software_versions": {
            k: (data.evidence or {}).get(k)
            for k in ("generated_at", "gnn_version", "gnn_commit", "pymdp_version")
        } if isinstance(data.evidence, dict) else {},
        "input_sha256": _input_hashes(root),
        "pdf_engine": engine_used,
    }
    gen_dir = out_dir / "generated"
    gen_dir.mkdir(parents=True, exist_ok=True)
    (gen_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    _verify_text_outputs(out_dir, data)
    outputs = {
        "md": str(md_path),
        "tex": str(tex_path),
        "html": str(html_path),
    }
    if not skip_pdf:
        outputs["pdf"] = str(pdf_path)
    return {
        "ok": True,
        "root": str(root),
        "out_dir": str(out_dir),
        "partial": bool(data.allow_partial),
        "n_models_included": len(data.sections),
        "incomplete_sections": data.incomplete_codes,
        "outputs": outputs,
        "pdf_engine": engine_used,
        "manifest": str(gen_dir / "manifest.json"),
    }


def check_paper(
    root: Path = ROOT,
    out_dir: Path | None = None,
    *,
    allow_partial: bool = False,
    skip_pdf: bool = False,
) -> dict[str, Any]:
    """Check input completeness and that existing outputs contain every model heading."""
    root = Path(root).resolve()
    out_dir = Path(out_dir).resolve() if out_dir is not None else root / "manuscript"
    errors: list[str] = []
    data: PaperData | None = None
    try:
        data = collect_data(root, allow_partial=allow_partial)
    except PaperInputError as exc:
        errors.append(str(exc))
    if data is not None and not allow_partial:
        errors.extend(input_problems(data))
    if data is not None:
        required = ["md", "tex", "html"] + ([] if skip_pdf else ["pdf"])
        for ext in required:
            path = out_dir / f"{PAPER_SLUG}.{ext}"
            if not path.exists() or path.stat().st_size == 0:
                errors.append(f"missing or empty output: {path}")
        md_path = out_dir / f"{PAPER_SLUG}.md"
        for ext in ("md", "tex", "html"):
            path = out_dir / f"{PAPER_SLUG}.{ext}"
            if not path.exists():
                continue
            text = path.read_text(encoding="utf-8")
            if PLACEHOLDER_RE.search(text) or (path.suffix != ".tex" and ("{{" in text or "}}" in text)):
                errors.append(f"unresolved placeholder in {path.name}")
            if "TODO" in text:
                errors.append(f"TODO placeholder in {path.name}")
        if md_path.exists() and data.complete_codes:
            for err in _missing_figure_refs(data, out_dir):
                errors.append(err)
    return {
        "ok": not errors,
        "errors": errors,
        "out_dir": str(out_dir),
        "n_complete_sections": len(data.sections) if data is not None else 0,
    }
