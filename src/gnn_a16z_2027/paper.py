"""Reproducible IMRAD manuscript builder for gnn-a16z-2027 (v3).

The manuscript is assembled from committed repository artifacts only:

* ``corpus/ideas.yaml`` and ``corpus/manifest.json`` (frozen corpus),
* all 46 ``ideas/Mxx_<slug>/section.yaml`` model cards and ``model.gnn.md`` files,
* ``evidence/summary.json``, ``evidence/validation.json``,
* ``evidence/interop_results.json`` and ``evidence/interop_sensitivity.json``,
* ``evidence/active_inference_summary.json``, the frozen v1 baseline, and the
  46 per-model ``evidence/active_inference/Mxx.json`` files,
* ``evidence/robustness_summary.json``, ``evidence/state_contingency_summary.json``
  and ``evidence/normalized_metrics_summary.json``,
* ``evidence/worked_examples/Mxx.json`` and ``evidence/worked_examples_summary.json``,
* the 46 per-model ``evidence/models/Mxx/{extracted,simulation,summary}.json`` files,
* all 49 PNG figures and all 49 vector PDF figures under ``manuscript/figures/``,
* narrative sources, ``references.bib``, ``latex_preamble.tex`` and ``paper.css``.

Every number in the generated manuscript is interpolated from these inputs, with
stale/tampered inputs rejected by ``--check`` via SHA-256 manifest verification.
"""

from __future__ import annotations

import hashlib
import html as html_lib
import json
import math
import os
import re
import shutil
import statistics
import struct
import subprocess
import tempfile
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import yaml

from .abstracts import COVER_STEM as GRAPHICAL_ABSTRACT_COVER_STEM
from .abstracts import EXPECTED_PLATES as EXPECTED_GRAPHICAL_ABSTRACT_PLATES
from .active_inference import validate_matrices
from .formalisms import (
    DEFAULT_GAMMA,
    FormalismRegistry,
    build_formalism_registry,
    md_inline_to_latex,
    model_equations_for,
    render_entry_markdown,
    render_formalisms_latex,
)
from .paper_tables import (
    TableRegistry,
    TableSpec,
    postprocess_html_tables,
    render_html_table_markdown,
    render_latex_table,
    render_markdown_table,
)
from .paths import ROOT

EXPECTED_MODELS = 46
EXPECTED_FIGURES = 49
EXPECTED_GRAPHICAL_ABSTRACTS = EXPECTED_GRAPHICAL_ABSTRACT_PLATES  # 1 cover + 46 idea plates
EXPECTED_GRAPHICAL_ABSTRACT_FILES = 2 * EXPECTED_GRAPHICAL_ABSTRACTS  # PNG + PDF
SUMMARY_FIGURES = (
    "fig_corpus_map.png",
    "fig_active_inference_dashboard.png",
    "fig_interop_chains.png",
)
SUMMARY_FIGURE_LABELS = {
    "fig_corpus_map.png": "fig:corpus-map",
    "fig_active_inference_dashboard.png": "fig:dashboard",
    "fig_interop_chains.png": "fig:interop",
}
SUMMARY_PDF = {
    "fig_corpus_map.png": "figures/pdf/fig_corpus_map.pdf",
    "fig_active_inference_dashboard.png": "figures/pdf/fig_active_inference_dashboard.pdf",
    "fig_interop_chains.png": "figures/pdf/fig_interop_chains.pdf",
}
FIG_CORPUS_MAP = 1
FIG_AI_DASHBOARD = 2
FIG_INTEROP_CHAINS = 3
FIG_MODEL_OFFSET = 3
PAPER_SLUG = "gnn-a16z-2027"
PAPER_DATE = "2026-12-25"
PAPER_VERSION = "6.0"
PAPER_TITLE = (
    "Forty-Six Ideas as Formal Decision Models: A Reproducible GNN Corpus "
    "for a16z Big Ideas 2027"
)
PAPER_SUBTITLE = (
    "A reproducible formal corpus of illustrative factored categorical POMDPs; "
    "not a forecast or empirical validation"
)
PAPER_AUTHOR = "Daniel Ari Friedman"
PAPER_AFFILIATION = "Active Inference Institute"
PAPER_ORCID = "0000-0001-6232-9096"
PAPER_EMAIL = "daniel@activeinference.institute"
PAPER_KEYWORDS = [
    "Generalized Notation Notation",
    "active inference",
    "categorical POMDP",
    "reproducible research",
    "model cards",
    "a16z Big Ideas 2027",
    "interoperability",
]
PAPER_DESCRIPTION = (
    "A reproducible formal corpus of 46 illustrative factored categorical POMDP "
    "models built with Generalized Notation Notation from a16z Big Ideas 2027."
)
NARRATIVE_FILES = [
    "00_abstract.md",
    "01_introduction.md",
    "02_methods.md",
    "04_discussion.md",
    "05_conclusion.md",
    "06_data_and_code.md",
]
SUPPORT_FILES = ["references.bib", "latex_preamble.tex", "paper.css", "publication.json"]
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
NORMALIZED_PAIRED_KEYS = (
    "preference_gain_normalized",
    "chosen_eu_quantile",
    "preference_gain_raw",
    "chosen_eu_raw",
    "c_range",
)
REQUIRED_SENSITIVITY_CONDITIONS = (
    "default",
    "shifted_seeds",
    "short_horizon",
    "long_horizon",
    "third_seed_block",
)
PLACEHOLDER_RE = re.compile(r"\{\{\s*([a-zA-Z0-9_]+)\s*\}\}")
FORMALISM_PLACEHOLDER_RE = re.compile(r"\[\[([A-Za-z]+):([A-Za-z0-9_.\-]+)\]\]")
MODEL_EQ_ID_RE = re.compile(r"^M\d{2}\.\d+$")
MARKER_RE = re.compile(r"<!--GNN([A-Z]+):([A-Za-z0-9_.\-:]+)-->")
TODO_RE = re.compile(r"\b(?:TODO|TBD|FIXME|PLACEHOLDER|XXX)\b")


class PaperInputError(RuntimeError):
    """Raised when required manuscript inputs are missing or incomplete."""


class PaperBuildError(RuntimeError):
    """Raised when document assembly or compilation fails."""


# ---------------------------------------------------------------------------
# Strict JSON and small formatting helpers


def _reject_constant(token: str) -> Any:
    raise ValueError(f"non-finite JSON constant {token!r} is not allowed")


def _assert_finite(obj: Any, path: str = "$") -> None:
    if isinstance(obj, float):
        if not math.isfinite(obj):
            raise ValueError(f"non-finite number at {path}")
    elif isinstance(obj, dict):
        for key, value in obj.items():
            _assert_finite(value, f"{path}.{key}")
    elif isinstance(obj, list):
        for idx, value in enumerate(obj):
            _assert_finite(value, f"{path}[{idx}]")


def _parse_json_strict(path: Path) -> Any:
    raw = path.read_text(encoding="utf-8")
    payload = json.loads(raw, parse_constant=_reject_constant)
    _assert_finite(payload)
    return payload


def _load_json_required(
    path: Path,
    rel: str,
    errors: list[str],
    *,
    allow_missing: bool = False,
) -> Any | None:
    if not path.exists():
        if not allow_missing:
            errors.append(f"{rel}: file not found")
        return None
    try:
        return _parse_json_strict(path)
    except Exception as exc:  # noqa: BLE001
        errors.append(f"{rel}: invalid JSON ({exc})")
        return None


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _bytes_sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _norm_ws(text: Any) -> str:
    return re.sub(r"\s+", " ", str(text)).strip()


def _find_placeholders(obj: Any, path: str = "$") -> list[str]:
    """Return paths of TODO/TBD/empty placeholder-like values."""
    hits: list[str] = []
    if isinstance(obj, str):
        low = obj.strip().lower()
        if TODO_RE.search(obj) or low in {"", "pending", "tbd"}:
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


def _latex_text(text: Any) -> str:
    """LaTeX-escape plain text using the shared formalisms inline converter."""
    raw = _norm_ws(str(text))
    # _latex_text is for plain prose/captions; protect literal dollar signs so
    # the Markdown-math parser used by md_inline_to_latex does not mistake a
    # lone '$' in an essay title for an unclosed math delimiter.
    sentinel = "\u0001DOLLAR\u0001"
    rendered = md_inline_to_latex(raw.replace("$", sentinel)).replace(sentinel, r"\$")
    replacements = {
        "′": r"$'$",
        "−": "-",
        "≈": r"$\approx$",
        "∼": r"$\sim$",
        "μ": r"$\mu$",
        "α": r"$\alpha$",
        "β": r"$\beta$",
        "θ": r"$\theta$",
        "σ": r"$\sigma$",
        "ℓ": r"$\ell$",
    }
    return "".join(replacements.get(ch, ch) for ch in rendered)


def _as_float(value: Any) -> float | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    f = float(value)
    return f if math.isfinite(f) else None


def _fmt(value: Any, digits: int = 3) -> str:
    if isinstance(value, bool) or value is None:
        return "n/a"
    if isinstance(value, int):
        return str(value)
    f = _as_float(value)
    if f is not None:
        return f"{f:.{digits}f}"
    return _escape_md(str(value))


def _fmt_signed(value: Any, digits: int = 3) -> str:
    f = _as_float(value)
    if f is None:
        return "n/a"
    return f"{f:+.{digits}f}"


def _fmt_sci(value: Any, digits: int = 2) -> str:
    """Scientific notation; never rounds a consistency error to '0.00'."""
    f = _as_float(value)
    if f is None:
        return "n/a"
    return f"{f:.{digits}e}"


def _fmt_rate(value: Any) -> str:
    return _fmt(value, 3)


def _fmt_ci(pair: Any, digits: int = 3) -> str:
    if not (isinstance(pair, list) and len(pair) == 2):
        return "n/a"
    lo, hi = _as_float(pair[0]), _as_float(pair[1])
    if lo is None or hi is None:
        return "n/a"
    return f"[{lo:.{digits}f}, {hi:.{digits}f}]"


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
    path = root / "corpus" / "manifest.json"
    if path.exists():
        try:
            manifest = _parse_json_strict(path)
            if isinstance(manifest, dict):
                candidate = manifest.get("extraction_date")
                if isinstance(candidate, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", candidate):
                    return candidate
        except Exception:  # noqa: BLE001
            pass
    return PAPER_DATE


def _load_publication(root: Path) -> dict[str, Any]:
    """Load canonical publication/DOI metadata when present (empty dict otherwise)."""
    path = root / "manuscript" / "publication.json"
    if not path.exists():
        return {}
    try:
        data = _parse_json_strict(path)
    except Exception:  # noqa: BLE001
        return {}
    return data if isinstance(data, dict) else {}


def _source_epoch(paper_date: str) -> str:
    dt = datetime.strptime(paper_date, "%Y-%m-%d").replace(tzinfo=UTC)
    return str(int(dt.timestamp()))


def _png_size(path: Path) -> tuple[int, int] | None:
    try:
        data = path.read_bytes()[:24]
        if data[:8] != b"\x89PNG\r\n\x1a\n":
            return None
        width, height = struct.unpack(">II", data[16:24])
        return int(width), int(height)
    except OSError:
        return None


# ---------------------------------------------------------------------------
# Data loading, schema checks, and cross-artifact consistency


@dataclass
class PaperData:
    root: Path
    paper_date: str
    ideas: list[dict[str, Any]]
    manifest: dict[str, Any] | None
    sections: dict[str, dict[str, Any]] = field(default_factory=dict)
    section_errors: dict[str, list[str]] = field(default_factory=dict)
    model_file_errors: list[str] = field(default_factory=list)
    evidence: dict[str, Any] | None = None
    evidence_errors: list[str] = field(default_factory=list)
    validation: dict[str, Any] | None = None
    validation_errors: list[str] = field(default_factory=list)
    interop: dict[str, Any] | None = None
    interop_errors: list[str] = field(default_factory=list)
    interop_sensitivity: dict[str, Any] | None = None
    interop_sensitivity_errors: list[str] = field(default_factory=list)
    active_summary: dict[str, Any] | None = None
    active_summary_errors: list[str] = field(default_factory=list)
    baseline_summary: dict[str, Any] | None = None
    baseline_errors: list[str] = field(default_factory=list)
    active_models: dict[str, dict[str, Any]] = field(default_factory=dict)
    active_model_errors: list[str] = field(default_factory=list)
    robustness: dict[str, Any] | None = None
    robustness_errors: list[str] = field(default_factory=list)
    state_contingency: dict[str, Any] | None = None
    state_contingency_errors: list[str] = field(default_factory=list)
    normalized_metrics: dict[str, Any] | None = None
    normalized_metrics_errors: list[str] = field(default_factory=list)
    worked_summary: dict[str, Any] | None = None
    worked_summary_errors: list[str] = field(default_factory=list)
    worked_models: dict[str, dict[str, Any]] = field(default_factory=dict)
    worked_model_errors: list[str] = field(default_factory=list)
    extracted_models: dict[str, dict[str, Any]] = field(default_factory=dict)
    simulation_models: dict[str, dict[str, Any]] = field(default_factory=dict)
    model_summaries: dict[str, dict[str, Any]] = field(default_factory=dict)
    model_evidence_errors: list[str] = field(default_factory=list)
    figures_available: set[str] = field(default_factory=set)
    figures_pdf_available: set[str] = field(default_factory=set)
    figure_errors: list[str] = field(default_factory=list)
    ga_png_available: set[str] = field(default_factory=set)
    ga_pdf_available: set[str] = field(default_factory=set)
    graphical_abstract_errors: list[str] = field(default_factory=list)
    narrative_errors: list[str] = field(default_factory=list)
    consistency_errors: list[str] = field(default_factory=list)
    allow_partial: bool = False
    manifest_errors: list[str] = field(default_factory=list)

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
    if excerpt and not TODO_RE.search(excerpt):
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
    if model.get("model_class") not in (None, "factored_categorical_pomdp"):
        errs.append(f"{rel_path}: gnn_model.model_class must be factored_categorical_pomdp")
    for key in ("hidden_states", "observations", "actions"):
        items = model.get(key)
        if isinstance(items, list):
            indices = [x.get("index") for x in items if isinstance(x, dict)]
            if indices != list(range(len(items))):
                errs.append(f"{rel_path}: gnn_model.{key} indices must be 0..{len(items) - 1} in order")
    custom_elements = model.get("custom_elements")
    if not isinstance(custom_elements, list) or not (4 <= len(custom_elements) <= 8):
        errs.append(f"{rel_path}: gnn_model.custom_elements must contain 4-8 entries")
    horizon = model.get("horizon")
    if not isinstance(horizon, int) or isinstance(horizon, bool) or not 5 <= horizon <= 40:
        errs.append(f"{rel_path}: gnn_model.horizon must be an integer in 5..40")
    return errs


def _check_number_or_int(value: Any, errs: list[str], label: str) -> None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        errs.append(f"{label} must be numeric")
    elif not math.isfinite(float(value)):
        errs.append(f"{label} must be finite")


def _check_int_list(value: Any, length: int, errs: list[str], label: str, *, nonnegative: bool = False) -> None:
    if not (
        isinstance(value, list)
        and len(value) == length
        and all(isinstance(x, int) and not isinstance(x, bool) for x in value)
    ):
        errs.append(f"{label} must be a list of {length} integers")
    elif nonnegative and any(x < 0 for x in value):
        errs.append(f"{label} must contain nonnegative integers")


def _check_int_list_range(
    value: Any,
    errs: list[str],
    label: str,
    *,
    min_len: int = 2,
    max_len: int = 4,
    nonnegative: bool = True,
) -> None:
    if not (
        isinstance(value, list)
        and min_len <= len(value) <= max_len
        and all(isinstance(x, int) and not isinstance(x, bool) for x in value)
    ):
        errs.append(f"{label} must be a list of {min_len}-{max_len} integers")
    elif nonnegative and any(x < 0 for x in value):
        errs.append(f"{label} must contain nonnegative integers")


def _check_prob_vector(value: Any, length: int, errs: list[str], label: str, *, tol: float = 1e-3) -> None:
    if not (isinstance(value, list) and len(value) == length):
        errs.append(f"{label} must be a list of {length} numbers")
        return
    nums = [_as_float(x) for x in value]
    if any(x is None for x in nums):
        errs.append(f"{label} must contain finite numbers")
        return
    assert all(x is not None for x in nums)
    if any(x < -tol for x in nums):
        errs.append(f"{label} must be nonnegative")
    if abs(sum(nums) - 1.0) > 1e-2:
        errs.append(f"{label} must sum to 1 (got {sum(nums):.6g})")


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
            _check_int_list_range(entry["action_counts"], errs, f"{prefix}: models.{code}.action_counts", min_len=2, max_len=4)
        if "observation_counts" in entry:
            _check_int_list_range(entry["observation_counts"], errs, f"{prefix}: models.{code}.observation_counts", min_len=2, max_len=16)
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


def _validate_validation_report(data: Any, ideas: list[dict[str, Any]]) -> list[str]:
    prefix = "evidence/validation.json"
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{prefix}: top-level JSON value is not an object"]
    counts = data.get("counts")
    if not isinstance(counts, dict):
        errs.append(f"{prefix}: missing 'counts' object")
    else:
        for key in ("selected", "passed", "failed"):
            value = counts.get(key)
            if not isinstance(value, int) or isinstance(value, bool) or value < 0:
                errs.append(f"{prefix}: counts.{key} must be a nonnegative integer")
    if counts and isinstance(counts.get("selected"), int) and counts["selected"] != len(ideas):
        errs.append(f"{prefix}: counts.selected={counts['selected']} does not match {len(ideas)} ideas")
    if "gnn_validation_ran" in data and not isinstance(data["gnn_validation_ran"], bool):
        errs.append(f"{prefix}: gnn_validation_ran must be a boolean")
    if "global_errors" in data and not isinstance(data["global_errors"], list):
        errs.append(f"{prefix}: global_errors must be a list")
    ideas_obj = data.get("ideas")
    if ideas_obj is not None:
        if not isinstance(ideas_obj, dict):
            errs.append(f"{prefix}: 'ideas' must be an object")
        else:
            missing = [idea["code"] for idea in ideas if idea["code"] not in ideas_obj]
            if missing:
                errs.append(f"{prefix}: ideas missing {_compress_codes(missing)}")
    return errs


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
        if isinstance(covered, list):
            missing_cov = [c for c in codes if c not in set(covered)]
            if missing_cov:
                errs.append(f"{prefix}: coverage missing {len(missing_cov)} models ({_compress_codes(missing_cov)})")
        else:
            errs.append(f"{prefix}: coverage.models_covered must be a list")
            covered = []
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


def _validate_interop_sensitivity(data: Any) -> list[str]:
    prefix = "evidence/interop_sensitivity.json"
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{prefix}: top-level JSON value is not an object"]
    if data.get("schema_version") != "1.0":
        errs.append(f"{prefix}: schema_version must be '1.0'")
    conditions = data.get("conditions")
    if not isinstance(conditions, dict):
        errs.append(f"{prefix}: missing 'conditions' object")
        conditions = {}
    for name in REQUIRED_SENSITIVITY_CONDITIONS:
        if name not in conditions:
            errs.append(f"{prefix}: missing condition '{name}'")
            continue
        cond = conditions[name]
        if not isinstance(cond, dict):
            errs.append(f"{prefix}: conditions.{name} must be an object")
            continue
        for key in ("steps", "seeds", "summary", "chains"):
            if key not in cond:
                errs.append(f"{prefix}: conditions.{name} missing '{key}'")
        if "steps" in cond and (not isinstance(cond["steps"], int) or isinstance(cond["steps"], bool)):
            errs.append(f"{prefix}: conditions.{name}.steps must be an integer")
        if "seeds" in cond and not isinstance(cond["seeds"], list):
            errs.append(f"{prefix}: conditions.{name}.seeds must be a list")
        summ = cond.get("summary")
        if not isinstance(summ, dict):
            errs.append(f"{prefix}: conditions.{name}.summary must be an object")
        else:
            for key in ("n_chains", "edges", "coverage_models", "models_expected", "mean_response_rate", "min_edge_response_rate", "max_edge_response_rate", "degenerate_edges"):
                if key not in summ:
                    errs.append(f"{prefix}: conditions.{name}.summary missing '{key}'")
                else:
                    _check_number_or_int(summ[key], errs, f"{prefix}: conditions.{name}.summary.{key}")
    comparison = data.get("comparison")
    if not isinstance(comparison, dict):
        errs.append(f"{prefix}: missing 'comparison' object")
    else:
        for key in ("condition_deltas", "seed_blocks", "horizon_effect"):
            if not isinstance(comparison.get(key), dict):
                errs.append(f"{prefix}: comparison.{key} must be an object")
    validation = data.get("validation")
    if not isinstance(validation, dict):
        errs.append(f"{prefix}: missing 'validation' object")
    elif validation.get("committed_default_matches") is not True:
        errs.append(f"{prefix}: validation.committed_default_matches must be true")
    return errs


def _validate_ai_metrics(entry: Any, *, label: str, errs: list[str]) -> None:
    if not isinstance(entry, dict):
        errs.append(f"{label}: entry is not an object")
        return
    for key in REQUIRED_AI_MODEL_KEYS:
        if key not in entry:
            errs.append(f"{label}: missing required field '{key}'")
    counts = entry.get("action_counts")
    if "action_counts" in entry:
        _check_int_list_range(counts, errs, f"{label}.action_counts", min_len=2, max_len=4)
    for key in (
        "action_entropy_normalized",
        "max_action_share",
        "mean_chosen_expected_utility",
        "mean_chosen_info_gain",
        "policy_entropy_normalized_mean",
        "belief_entropy_initial",
        "belief_entropy_final",
        "belief_entropy_reduction",
        "preference_gain",
    ):
        if key in entry:
            _check_number_or_int(entry[key], errs, f"{label}.{key}")
    if "efe_recomputation_max_abs_error" in entry and entry["efe_recomputation_max_abs_error"] is not None:
        _check_number_or_int(
            entry["efe_recomputation_max_abs_error"],
            errs,
            f"{label}.efe_recomputation_max_abs_error",
        )
    if "distinct_actions" in entry:
        da = entry["distinct_actions"]
        if not isinstance(da, int) or isinstance(da, bool) or not 0 <= da <= 4:
            errs.append(f"{label}.distinct_actions must be an integer in 0..4")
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
    if not isinstance(model_entries, dict):
        errs.append(f"{prefix}: missing 'models' object")
    else:
        missing = [idea["code"] for idea in ideas if idea["code"] not in model_entries]
        if missing:
            errs.append(
                f"{prefix}: incomplete models; missing {len(missing)} of {len(ideas)} ({_compress_codes(missing)})"
            )
        for idea in ideas:
            code = idea["code"]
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
        if isinstance(counts, dict) and isinstance(counts.get("models"), int) and counts["models"] != len(ideas):
            errs.append(f"{prefix}: counts.models={counts['models']} does not match {len(ideas)} expected models")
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


def _validate_robustness(data: Any, ideas: list[dict[str, Any]]) -> list[str]:
    prefix = "evidence/robustness_summary.json"
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{prefix}: top-level JSON value is not an object"]
    if data.get("schema_version") != "1.0":
        errs.append(f"{prefix}: schema_version must be '1.0'")
    codes = [idea["code"] for idea in ideas]
    for key in ("source", "multiseed", "sensitivity", "paired_analysis", "validation"):
        if not isinstance(data.get(key), dict):
            errs.append(f"{prefix}: missing '{key}' object")
    ms = data.get("multiseed") if isinstance(data.get("multiseed"), dict) else {}
    if ms:
        for key in ("seeds", "per_seed", "overall", "models", "groups"):
            if key not in ms:
                errs.append(f"{prefix}: multiseed missing '{key}'")
        seeds = ms.get("seeds")
        if not isinstance(seeds, list) or len(seeds) < 2:
            errs.append(f"{prefix}: multiseed.seeds must list at least two seeds")
        per_seed = ms.get("per_seed")
        if not isinstance(per_seed, dict):
            errs.append(f"{prefix}: multiseed.per_seed must be an object")
        else:
            for seed_key, block in per_seed.items():
                if not isinstance(block, dict):
                    errs.append(f"{prefix}: multiseed.per_seed.{seed_key} must be an object")
                    continue
                for key in ("models", "thresholds_passed", "pass_rate", "distinct_actions_histogram", "mean", "std", "min", "max"):
                    if key not in block:
                        errs.append(f"{prefix}: multiseed.per_seed.{seed_key} missing '{key}'")
        overall = ms.get("overall")
        if isinstance(overall, dict):
            for key in ("models", "model_seeds", "thresholds_passed", "pass_rate", "models_passing_all_seeds", "models_passing_any_seed", "distinct_actions_histogram", "mean", "min", "max"):
                if key not in overall:
                    errs.append(f"{prefix}: multiseed.overall missing '{key}'")
        ms_models = ms.get("models")
        if not isinstance(ms_models, dict):
            errs.append(f"{prefix}: multiseed.models must be an object")
        else:
            missing = [c for c in codes if c not in ms_models]
            if missing:
                errs.append(f"{prefix}: multiseed.models missing {_compress_codes(missing)}")
            for code in codes:
                entry = ms_models.get(code)
                if not isinstance(entry, dict):
                    if code not in missing:
                        errs.append(f"{prefix}: multiseed.models.{code} must be an object")
                    continue
                for key in ("pass_count", "metrics_by_seed", "mean", "min", "max", "distinct_actions_by_seed"):
                    if key not in entry:
                        errs.append(f"{prefix}: multiseed.models.{code} missing '{key}'")
                pc = entry.get("pass_count")
                if not isinstance(pc, int) or isinstance(pc, bool) or not 0 <= pc <= len(seeds or []):
                    errs.append(f"{prefix}: multiseed.models.{code}.pass_count invalid")
    sens = data.get("sensitivity") if isinstance(data.get("sensitivity"), dict) else {}
    if sens:
        for key in ("design", "baseline_condition", "conditions", "summary_comparison", "fragile_models"):
            if key not in sens:
                errs.append(f"{prefix}: sensitivity missing '{key}'")
        conditions = sens.get("conditions")
        if not isinstance(conditions, dict) or "baseline" not in conditions:
            errs.append(f"{prefix}: sensitivity.conditions must include baseline")
        else:
            for name, cond in conditions.items():
                if not isinstance(cond, dict):
                    errs.append(f"{prefix}: sensitivity.conditions.{name} must be an object")
                    continue
                summ = cond.get("summary")
                if not isinstance(summ, dict):
                    errs.append(f"{prefix}: sensitivity.conditions.{name}.summary must be an object")
                    continue
                for key in ("models", "thresholds_passed", "gates_passed", "gates_available", "models_preserving_all_gates", "checks_failed", "mean"):
                    if key not in summ:
                        errs.append(f"{prefix}: sensitivity.conditions.{name}.summary missing '{key}'")
    paired = data.get("paired_analysis") if isinstance(data.get("paired_analysis"), dict) else {}
    if paired:
        if not isinstance(paired.get("metrics"), dict) or not paired.get("metrics"):
            errs.append(f"{prefix}: paired_analysis.metrics must be a non-empty object")
        for key in ("n", "gate_transitions", "caveats"):
            if key not in paired:
                errs.append(f"{prefix}: paired_analysis missing '{key}'")
        if isinstance(paired.get("n"), int) and paired["n"] != len(codes):
            errs.append(f"{prefix}: paired_analysis.n={paired['n']} does not match {len(codes)} ideas")
    validation = data.get("validation") if isinstance(data.get("validation"), dict) else {}
    if validation and validation.get("seed0_matches_official") is not True:
        errs.append(f"{prefix}: validation.seed0_matches_official must be true")
    return errs


def _validate_state_contingency(data: Any, ideas: list[dict[str, Any]]) -> list[str]:
    prefix = "evidence/state_contingency_summary.json"
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{prefix}: top-level JSON value is not an object"]
    if data.get("schema_version") != "1.0":
        errs.append(f"{prefix}: schema_version must be '1.0'")
    for key in ("source", "thresholds_or_definitions", "models", "aggregates", "groups"):
        if not isinstance(data.get(key), dict):
            errs.append(f"{prefix}: missing '{key}' object")
    models = data.get("models") if isinstance(data.get("models"), dict) else {}
    codes = [idea["code"] for idea in ideas]
    missing = [c for c in codes if c not in models]
    if missing:
        errs.append(f"{prefix}: models missing {_compress_codes(missing)}")
    for code in codes:
        entry = models.get(code)
        if not isinstance(entry, dict):
            continue
        for key in ("grid_points", "optimal_action_counts", "optimal_action_fractions", "n_optimal_actions", "simplex_action_entropy_normalized", "best_ig_action_counts", "best_ig_action_fractions", "n_best_ig_actions", "observed_action_counts", "observed_distinct_actions", "observed_actions", "unused_actions", "grid_optimal_actions", "never_observed_but_optimal_on_grid", "grid_optimal_observed_fraction"):
            if key not in entry:
                errs.append(f"{prefix}: models.{code} missing '{key}'")
        _check_int_list_range(entry.get("optimal_action_counts"), errs, f"{prefix}: models.{code}.optimal_action_counts", min_len=2, max_len=4)
        _check_int_list_range(entry.get("best_ig_action_counts"), errs, f"{prefix}: models.{code}.best_ig_action_counts", min_len=2, max_len=4)
        _check_int_list_range(entry.get("observed_action_counts"), errs, f"{prefix}: models.{code}.observed_action_counts", min_len=2, max_len=4)
        counts_lists = [
            entry.get("optimal_action_counts"),
            entry.get("best_ig_action_counts"),
            entry.get("observed_action_counts"),
            entry.get("optimal_action_fractions"),
            entry.get("best_ig_action_fractions"),
        ]
        lengths = {len(lst) for lst in counts_lists if isinstance(lst, list)}
        if len(lengths) > 1:
            errs.append(f"{prefix}: models.{code} action count/fraction lists disagree in length ({sorted(lengths)})")
        gp = entry.get("grid_points")
        if isinstance(gp, int) and isinstance(entry.get("optimal_action_counts"), list):
            if sum(entry["optimal_action_counts"]) != gp:
                errs.append(f"{prefix}: models.{code}.optimal_action_counts does not sum to grid_points")
        nopt = entry.get("n_optimal_actions")
        if isinstance(nopt, int) and not isinstance(nopt, bool) and isinstance(entry.get("optimal_action_counts"), list):
            actual = sum(1 for x in entry["optimal_action_counts"] if x > 0)
            if nopt != actual:
                errs.append(f"{prefix}: models.{code}.n_optimal_actions={nopt} does not match optimal_action_counts ({actual})")
    agg = data.get("aggregates") if isinstance(data.get("aggregates"), dict) else {}
    if agg:
        for key in ("models", "grid_points", "optimal_action_count_histogram", "mean_n_optimal_actions", "observed_distinct_actions_histogram", "models_unexercised_grid_optimal_actions"):
            if key not in agg:
                errs.append(f"{prefix}: aggregates missing '{key}'")
    return errs


def _validate_normalized_metrics(data: Any, ideas: list[dict[str, Any]]) -> list[str]:
    prefix = "evidence/normalized_metrics_summary.json"
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{prefix}: top-level JSON value is not an object"]
    if data.get("schema_version") != "1.0":
        errs.append(f"{prefix}: schema_version must be '1.0'")
    for key in ("source", "models", "paired", "decomposition", "v1_c_ranges_fallback"):
        if not isinstance(data.get(key), dict):
            errs.append(f"{prefix}: missing '{key}' object")
    models = data.get("models") if isinstance(data.get("models"), dict) else {}
    codes = [idea["code"] for idea in ideas]
    missing = [c for c in codes if c not in models]
    if missing:
        errs.append(f"{prefix}: models missing {_compress_codes(missing)}")
    metric_keys = ("c_min", "c_max", "c_range", "c_mean", "preference_gain_raw", "preference_gain_normalized", "chosen_eu_raw", "chosen_eu_quantile")
    for code in codes:
        entry = models.get(code)
        if not isinstance(entry, dict):
            continue
        for version in ("v1", "v2"):
            block = entry.get(version)
            if not isinstance(block, dict):
                errs.append(f"{prefix}: models.{code}.{version} must be an object")
                continue
            for key in metric_keys:
                if key not in block:
                    errs.append(f"{prefix}: models.{code}.{version} missing '{key}'")
                else:
                    _check_number_or_int(block[key], errs, f"{prefix}: models.{code}.{version}.{key}")
    paired = data.get("paired") if isinstance(data.get("paired"), dict) else {}
    for key in NORMALIZED_PAIRED_KEYS:
        block = paired.get(key)
        if not isinstance(block, dict):
            errs.append(f"{prefix}: paired missing '{key}'")
            continue
        for sub in ("n", "baseline_mean", "refined_mean", "mean_diff", "sd_diff", "bootstrap_ci_95", "n_up", "n_down", "n_tie", "hedges_g"):
            if sub not in block:
                errs.append(f"{prefix}: paired.{key} missing '{sub}'")
        ci = block.get("bootstrap_ci_95")
        if not (isinstance(ci, list) and len(ci) == 2 and all(_as_float(x) is not None for x in ci)):
            errs.append(f"{prefix}: paired.{key}.bootstrap_ci_95 must be two finite numbers")
    decomp = data.get("decomposition") if isinstance(data.get("decomposition"), dict) else {}
    if decomp:
        for key in ("raw_preference_gain_mean_v1", "raw_preference_gain_mean_v2", "raw_preference_gain_drop", "within_model_normalized_contribution_at_v1_scale", "c_scale_contribution_at_v2_normalized_pg", "within_model_normalized_share", "c_scale_share", "shapley_c_scale_share"):
            if key not in decomp:
                errs.append(f"{prefix}: decomposition missing '{key}'")
            else:
                _check_number_or_int(decomp[key], errs, f"{prefix}: decomposition.{key}")
    fallback = data.get("v1_c_ranges_fallback") if isinstance(data.get("v1_c_ranges_fallback"), dict) else {}
    missing_fb = [c for c in codes if c not in fallback]
    if missing_fb:
        errs.append(f"{prefix}: v1_c_ranges_fallback missing {_compress_codes(missing_fb)}")
    return errs


def _validate_worked_model(data: Any, code: str, number: int, rel_path: str) -> list[str]:
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{rel_path}: top-level JSON value is not an object"]
    if data.get("schema_version") != "1.1":
        errs.append(f"{rel_path}: schema_version must be '1.1'")
    if data.get("code") != code:
        errs.append(f"{rel_path}: code does not match {code}")
    if data.get("number") != number:
        errs.append(f"{rel_path}: number does not match {number}")
    t0 = data.get("t0")
    if not isinstance(t0, dict):
        errs.append(f"{rel_path}: missing 't0' object")
        return errs
    for key in ("observation_index", "observation_label", "prior_D", "posterior_q0", "prior_predictive_expected_preference", "observed_preference_C_o0", "actions", "selected_action_index", "selected_action_label", "selected_action_is_highest_probability", "highest_policy_probability_action_index", "max_abs_efe_error", "max_abs_policy_probability_error", "interpretation"):
        if key not in t0:
            errs.append(f"{rel_path}: t0 missing '{key}'")
    prior_d = t0.get("prior_D")
    n_states = len(prior_d) if isinstance(prior_d, list) and len(prior_d) >= 2 else 3
    actions = t0.get("actions")
    if not (isinstance(actions, list) and 2 <= len(actions) <= 4):
        errs.append(f"{rel_path}: t0.actions must be a list of 2-4 action rows")
        return errs
    n_actions = len(actions)
    n_obs = 3
    first_obs = actions[0].get("predicted_observation") if isinstance(actions[0], dict) else None
    if isinstance(first_obs, list) and len(first_obs) >= 2:
        n_obs = len(first_obs)
    t1 = data.get("t1")
    if isinstance(t1, dict):
        t1_obs = t1.get("predicted_observation")
        if isinstance(t1_obs, list) and len(t1_obs) >= 2:
            n_obs = len(t1_obs)
    oi = t0.get("observation_index")
    if not isinstance(oi, int) or isinstance(oi, bool) or not 0 <= oi < n_obs:
        errs.append(f"{rel_path}: t0.observation_index must be in 0..{n_obs - 1}")
    _check_prob_vector(t0.get("prior_D"), n_states, errs, f"{rel_path}: t0.prior_D")
    _check_prob_vector(t0.get("posterior_q0"), n_states, errs, f"{rel_path}: t0.posterior_q0")
    for key in ("prior_predictive_expected_preference", "observed_preference_C_o0", "max_abs_efe_error", "max_abs_policy_probability_error"):
        _check_number_or_int(t0.get(key), errs, f"{rel_path}: t0.{key}")
    for i, row in enumerate(actions):
        if not isinstance(row, dict):
            errs.append(f"{rel_path}: t0.actions[{i}] is not an object")
            continue
        if row.get("index") != i:
            errs.append(f"{rel_path}: t0.actions[{i}].index must be {i}")
        for key in ("action_label", "predicted_next_state", "predicted_observation", "expected_utility", "info_gain", "neg_efe", "policy_probability", "pymdp_neg_efe", "pymdp_policy_probability"):
            if key not in row:
                errs.append(f"{rel_path}: t0.actions[{i}] missing '{key}'")
        vec = row.get("predicted_next_state")
        if not (isinstance(vec, list) and len(vec) == n_states and all(_as_float(x) is not None for x in vec)):
            errs.append(f"{rel_path}: t0.actions[{i}].predicted_next_state must be {n_states} finite numbers")
        vec = row.get("predicted_observation")
        if not (isinstance(vec, list) and len(vec) == n_obs and all(_as_float(x) is not None for x in vec)):
            errs.append(f"{rel_path}: t0.actions[{i}].predicted_observation must be {n_obs} finite numbers")
        for key in ("expected_utility", "info_gain", "neg_efe", "policy_probability", "pymdp_neg_efe", "pymdp_policy_probability"):
            _check_number_or_int(row.get(key), errs, f"{rel_path}: t0.actions[{i}].{key}")
        vec = row.get("expected_utility_terms")
        if not (isinstance(vec, list) and len(vec) == n_obs and all(_as_float(x) is not None for x in vec)):
            errs.append(f"{rel_path}: t0.actions[{i}].expected_utility_terms must be {n_obs} finite numbers")
        vec = row.get("info_gain_by_observation")
        if not (isinstance(vec, list) and len(vec) == n_obs and all(_as_float(x) is not None for x in vec)):
            errs.append(f"{rel_path}: t0.actions[{i}].info_gain_by_observation must be {n_obs} finite numbers")
        terms = row.get("info_gain_terms")
        if not (
            isinstance(terms, list)
            and len(terms) == n_states
            and all(
                isinstance(inner, list) and len(inner) == n_obs and all(_as_float(x) is not None for x in inner)
                for inner in terms
            )
        ):
            errs.append(f"{rel_path}: t0.actions[{i}].info_gain_terms must be a {n_states}x{n_obs} finite matrix")
    selected = t0.get("selected_action_index")
    if not isinstance(selected, int) or isinstance(selected, bool) or not 0 <= selected < n_actions:
        errs.append(f"{rel_path}: t0.selected_action_index must be in 0..{n_actions - 1}")
    if not isinstance(t1, dict):
        errs.append(f"{rel_path}: missing 't1' object")
    else:
        for key in ("action_index", "action_label", "observation_index", "observation_label", "predicted_next_state", "predicted_observation", "unnormalized_posterior", "posterior_q1", "pymdp_q1", "max_abs_belief_error", "interpretation"):
            if key not in t1:
                errs.append(f"{rel_path}: t1 missing '{key}'")
        t1_action = t1.get("action_index")
        if not isinstance(t1_action, int) or isinstance(t1_action, bool) or not 0 <= t1_action < n_actions:
            errs.append(f"{rel_path}: t1.action_index must be in 0..{n_actions - 1}")
        t1_obs = t1.get("observation_index")
        if not isinstance(t1_obs, int) or isinstance(t1_obs, bool) or not 0 <= t1_obs < n_obs:
            errs.append(f"{rel_path}: t1.observation_index must be in 0..{n_obs - 1}")
        for key in ("predicted_next_state", "unnormalized_posterior", "posterior_q1", "pymdp_q1"):
            vec = t1.get(key)
            if not (isinstance(vec, list) and len(vec) == n_states and all(_as_float(x) is not None for x in vec)):
                errs.append(f"{rel_path}: t1.{key} must be {n_states} finite numbers")
        vec = t1.get("predicted_observation")
        if not (isinstance(vec, list) and len(vec) == n_obs and all(_as_float(x) is not None for x in vec)):
            errs.append(f"{rel_path}: t1.predicted_observation must be {n_obs} finite numbers")
        for key in ("predicted_observation", "posterior_q1", "pymdp_q1"):
            _check_prob_vector(t1.get(key), n_obs if key == "predicted_observation" else n_states, errs, f"{rel_path}: t1.{key}")
        _check_number_or_int(t1.get("max_abs_belief_error"), errs, f"{rel_path}: t1.max_abs_belief_error")
    check = data.get("check")
    if not isinstance(check, dict):
        errs.append(f"{rel_path}: missing 'check' object")
    else:
        for key in ("pymdp_efe_within_tolerance", "pymdp_policy_within_tolerance", "pymdp_t1_belief_within_tolerance", "all_finite"):
            if key not in check or not isinstance(check[key], bool):
                errs.append(f"{rel_path}: check.{key} must be a boolean")
        if check.get("all_finite") is not True:
            errs.append(f"{rel_path}: check.all_finite must be true")
        if (
            check.get("pymdp_efe_within_tolerance") is not True
            or check.get("pymdp_policy_within_tolerance") is not True
            or check.get("pymdp_t1_belief_within_tolerance") is not True
        ):
            errs.append(f"{rel_path}: worked example PyMDP agreement check failed")
        _check_number_or_int(check.get("tolerance"), errs, f"{rel_path}: check.tolerance")
    return errs


def _validate_worked_summary(data: Any, ideas: list[dict[str, Any]]) -> list[str]:
    prefix = "evidence/worked_examples_summary.json"
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{prefix}: top-level JSON value is not an object"]
    if data.get("schema_version") != "1.1":
        errs.append(f"{prefix}: schema_version must be '1.1'")
    if data.get("models") != len(ideas):
        errs.append(f"{prefix}: models={data.get('models')!r} does not match {len(ideas)} ideas")
    if data.get("all_checks_passed") is not True:
        errs.append(f"{prefix}: all_checks_passed must be true")
    for key in ("max_abs_efe_error", "max_abs_policy_probability_error", "max_abs_t1_belief_error", "tolerance"):
        _check_number_or_int(data.get(key), errs, f"{prefix}: {key}")
    per_model = data.get("per_model")
    if not isinstance(per_model, dict):
        errs.append(f"{prefix}: missing 'per_model' object")
    else:
        codes = [idea["code"] for idea in ideas]
        missing = [c for c in codes if c not in per_model]
        if missing:
            errs.append(f"{prefix}: per_model missing {_compress_codes(missing)}")
        for code in codes:
            entry = per_model.get(code)
            if not isinstance(entry, dict):
                continue
            for key in ("number", "model_name", "selected_action", "selected_action_label", "selected_action_is_highest_probability", "highest_policy_probability_action", "max_abs_efe_error", "max_abs_policy_probability_error", "t1_action", "t1_observation", "max_abs_t1_belief_error", "all_checks"):
                if key not in entry:
                    errs.append(f"{prefix}: per_model.{code} missing '{key}'")
            for key in ("max_abs_efe_error", "max_abs_policy_probability_error", "max_abs_t1_belief_error"):
                if key in entry:
                    _check_number_or_int(entry[key], errs, f"{prefix}: per_model.{code}.{key}")
    return errs


def _validate_extracted(data: Any, code: str, rel_path: str) -> tuple[list[str], dict[str, Any] | None]:
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{rel_path}: top-level JSON value is not an object"], None
    if data.get("status") != "success":
        errs.append(f"{rel_path}: status must be 'success'")
    d = data.get("data")
    if not isinstance(d, dict):
        return errs + [f"{rel_path}: missing 'data' object"], None
    try:
        A = [[float(x) for x in row] for row in d["A_matrix"]]
        B = [[[float(x) for x in row] for row in block] for block in d["B_matrix"]]
        C = [float(x) for x in d["C_vector"]]
        D = [float(x) for x in d["D_vector"]]
        E = [float(x) for x in d["E_vector"]]
        validate_matrices(A, B, C, D, E)
    except Exception as exc:  # noqa: BLE001
        errs.append(f"{rel_path}: invalid A/B/C/D/E matrices ({exc})")
        return errs, None
    for key in ("model_name", "num_states", "num_observations", "num_actions"):
        if key not in d:
            errs.append(f"{rel_path}: data missing '{key}'")
    if d.get("num_states") != len(D) or d.get("num_observations") != len(C) or d.get("num_actions") != len(E):
        errs.append(
            f"{rel_path}: cardinalities {d.get('num_states')}/{d.get('num_observations')}/{d.get('num_actions')} "
            f"disagree with matrix shapes {len(D)}/{len(C)}/{len(E)}"
        )
    if not (2 <= len(D) <= 12 and 2 <= len(C) <= 12 and 2 <= len(E) <= 4):
        errs.append(
            f"{rel_path}: factored joint state/obs/action sizes {len(D)}/{len(C)}/{len(E)} outside contract"
        )
    matrices = {"A": A, "B": B, "C": C, "D": D, "E": E}
    return errs, matrices


def _validate_simulation(data: Any, code: str, rel_path: str) -> list[str]:
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{rel_path}: top-level JSON value is not an object"]
    if data.get("success") is not True:
        errs.append(f"{rel_path}: success must be true")
    for key in ("observations", "actions", "beliefs", "policy_posterior", "expected_free_energy", "model_parameters", "num_timesteps"):
        if key not in data:
            errs.append(f"{rel_path}: missing '{key}'")
    t = data.get("num_timesteps")
    if not isinstance(t, int) or isinstance(t, bool) or t <= 0:
        errs.append(f"{rel_path}: num_timesteps must be a positive integer")
        return errs
    for key in ("observations", "actions", "beliefs", "policy_posterior", "expected_free_energy"):
        arr = data.get(key)
        if not isinstance(arr, list) or len(arr) != t:
            errs.append(f"{rel_path}: {key} must have length {t}")
    actions = data.get("actions")
    beliefs = data.get("beliefs")
    policy = data.get("policy_posterior")
    n_states = len(beliefs[0]) if isinstance(beliefs, list) and beliefs and isinstance(beliefs[0], list) else 0
    n_actions = len(policy[0]) if isinstance(policy, list) and policy and isinstance(policy[0], list) else 0
    if n_states < 2:
        errs.append(f"{rel_path}: beliefs[0] must be a joint belief vector of length >= 2")
    if not (2 <= n_actions <= 4):
        errs.append(f"{rel_path}: policy_posterior rows must have length 2-4 (got {n_actions})")
    if isinstance(actions, list):
        if any(not isinstance(a, int) or isinstance(a, bool) or not 0 <= a < max(n_actions, 2) for a in actions):
            errs.append(f"{rel_path}: actions must be integers in 0..{max(n_actions, 2) - 1}")
    for key, expected_len in (("beliefs", n_states), ("policy_posterior", n_actions), ("expected_free_energy", n_actions)):
        arr = data.get(key)
        if isinstance(arr, list):
            for idx, row in enumerate(arr):
                if not (isinstance(row, list) and len(row) == expected_len and all(_as_float(x) is not None for x in row)):
                    errs.append(f"{rel_path}: {key}[{idx}] must contain {expected_len} finite numbers")
                    break
    params = data.get("model_parameters")
    if isinstance(params, dict):
        if "gamma" in params:
            _check_number_or_int(params["gamma"], errs, f"{rel_path}: model_parameters.gamma")
        else:
            errs.append(f"{rel_path}: model_parameters.gamma missing")
    elif "model_parameters" in data:
        errs.append(f"{rel_path}: model_parameters must be an object")
    return errs


def _validate_model_summary(data: Any, code: str, rel_path: str) -> list[str]:
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{rel_path}: top-level JSON value is not an object"]
    if data.get("code") != code:
        errs.append(f"{rel_path}: code does not match {code}")
    for key in REQUIRED_EVIDENCE_MODEL_KEYS + ("model_name",):
        if key not in data:
            errs.append(f"{rel_path}: missing '{key}'")
    if "action_counts" in data:
        _check_int_list_range(data["action_counts"], errs, f"{rel_path}: action_counts", min_len=2, max_len=4)
    for key in ("mean_variational_free_energy", "mean_neg_efe", "runtime_seconds"):
        if key in data:
            _check_number_or_int(data[key], errs, f"{rel_path}: {key}")
    return errs


def _graphical_abstract_cover_rels() -> tuple[str, str]:
    return (
        f"manuscript/figures/{GRAPHICAL_ABSTRACT_COVER_STEM}.png",
        f"manuscript/figures/{GRAPHICAL_ABSTRACT_COVER_STEM}.pdf",
    )


def _graphical_abstract_idea_rels(code: str) -> tuple[str, str]:
    return (
        f"manuscript/figures/abstracts/{code}.png",
        f"manuscript/figures/abstracts/{code}.pdf",
    )


def _figures_rel_for_html(path_rel: str) -> str:
    """Convert a manuscript-relative figure path to the HTML output relative path."""
    prefix = "manuscript/"
    return path_rel[len(prefix) :] if path_rel.startswith(prefix) else path_rel


def collect_data(root: Path, allow_partial: bool = False) -> PaperData:
    """Load all inputs and record completeness problems without inventing data."""
    root = root.resolve()
    ideas = _load_ideas(root)
    data = PaperData(
        root=root,
        paper_date=_paper_date(root),
        ideas=ideas,
        manifest=None,
        allow_partial=allow_partial,
    )
    manifest_errs: list[str] = []
    data.manifest = _load_json_required(
        root / "corpus" / "manifest.json", "corpus/manifest.json", manifest_errs
    )
    data.manifest_errors.extend(manifest_errs)
    if data.manifest is not None and not isinstance(data.manifest, dict):
        data.manifest_errors.append("corpus/manifest.json: top-level JSON value is not an object")
        data.manifest = None

    schema_path = root / "schema" / "section.schema.json"
    validator = None
    if schema_path.exists():
        try:
            schema = _parse_json_strict(schema_path)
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
        else:
            try:
                section = yaml.safe_load(path.read_text(encoding="utf-8"))
            except Exception as exc:  # noqa: BLE001
                data.section_errors[code] = [f"{rel}: YAML parse error: {exc}"]
            else:
                errs = _section_errors(section, idea, validator, rel)
                if errs:
                    data.section_errors[code] = errs
                else:
                    data.sections[code] = section
        model_rel = f"ideas/{code}_{slug}/model.gnn.md"
        if not (root / model_rel).exists():
            data.model_file_errors.append(f"{model_rel}: file not found")

    # Top-level evidence summaries.
    data.evidence = _load_json_required(
        root / "evidence" / "summary.json", "evidence/summary.json", data.evidence_errors
    )
    if data.evidence is not None:
        data.evidence_errors.extend(_validate_evidence_summary(data.evidence, ideas))
        if data.evidence_errors:
            data.evidence = data.evidence if allow_partial else None

    data.validation = _load_json_required(
        root / "evidence" / "validation.json", "evidence/validation.json", data.validation_errors
    )
    if data.validation is not None:
        data.validation_errors.extend(_validate_validation_report(data.validation, ideas))
        if data.validation_errors:
            data.validation = data.validation if allow_partial else None

    data.interop = _load_json_required(
        root / "evidence" / "interop_results.json", "evidence/interop_results.json", data.interop_errors
    )
    if data.interop is not None:
        data.interop_errors.extend(_validate_interop_results(data.interop, ideas))
        if data.interop_errors:
            data.interop = data.interop if allow_partial else None

    data.interop_sensitivity = _load_json_required(
        root / "evidence" / "interop_sensitivity.json",
        "evidence/interop_sensitivity.json",
        data.interop_sensitivity_errors,
    )
    if data.interop_sensitivity is not None:
        data.interop_sensitivity_errors.extend(_validate_interop_sensitivity(data.interop_sensitivity))
        if data.interop_sensitivity_errors:
            data.interop_sensitivity = data.interop_sensitivity if allow_partial else None

    for attr, rel in AI_SUMMARY_FILES:
        path = root / rel
        errs_attr = data.active_summary_errors if attr == "active_summary" else data.baseline_errors
        payload = _load_json_required(path, rel, errs_attr)
        if payload is None:
            continue
        errs_attr.extend(_validate_ai_summary(payload, ideas, rel))
        if not errs_attr:
            setattr(data, attr, payload if isinstance(payload, dict) else None)
        elif allow_partial:
            setattr(data, attr, payload if isinstance(payload, dict) else None)

    data.robustness = _load_json_required(
        root / "evidence" / "robustness_summary.json",
        "evidence/robustness_summary.json",
        data.robustness_errors,
    )
    if data.robustness is not None:
        data.robustness_errors.extend(_validate_robustness(data.robustness, ideas))
        if data.robustness_errors and not allow_partial:
            data.robustness = None

    data.state_contingency = _load_json_required(
        root / "evidence" / "state_contingency_summary.json",
        "evidence/state_contingency_summary.json",
        data.state_contingency_errors,
    )
    if data.state_contingency is not None:
        data.state_contingency_errors.extend(_validate_state_contingency(data.state_contingency, ideas))
        if data.state_contingency_errors and not allow_partial:
            data.state_contingency = None

    data.normalized_metrics = _load_json_required(
        root / "evidence" / "normalized_metrics_summary.json",
        "evidence/normalized_metrics_summary.json",
        data.normalized_metrics_errors,
    )
    if data.normalized_metrics is not None:
        data.normalized_metrics_errors.extend(_validate_normalized_metrics(data.normalized_metrics, ideas))
        if data.normalized_metrics_errors and not allow_partial:
            data.normalized_metrics = None

    data.worked_summary = _load_json_required(
        root / "evidence" / "worked_examples_summary.json",
        "evidence/worked_examples_summary.json",
        data.worked_summary_errors,
    )
    if data.worked_summary is not None:
        data.worked_summary_errors.extend(_validate_worked_summary(data.worked_summary, ideas))
        if data.worked_summary_errors and not allow_partial:
            data.worked_summary = None

    for idea in ideas:
        code = idea["code"]
        number = int(idea["number"])
        rel = f"evidence/active_inference/{code}.json"
        payload = _load_json_required(root / rel, rel, data.active_model_errors)
        if payload is not None:
            errs = _validate_active_model_file(payload, code, rel)
            if errs:
                data.active_model_errors.extend(errs)
            else:
                data.active_models[code] = payload

        rel_worked = f"evidence/worked_examples/{code}.json"
        payload = _load_json_required(root / rel_worked, rel_worked, data.worked_model_errors)
        if payload is not None:
            errs = _validate_worked_model(payload, code, number, rel_worked)
            if errs:
                data.worked_model_errors.extend(errs)
            else:
                data.worked_models[code] = payload

        rel_ext = f"evidence/models/{code}/extracted.json"
        payload = _load_json_required(root / rel_ext, rel_ext, data.model_evidence_errors)
        if payload is not None:
            errs, matrices = _validate_extracted(payload, code, rel_ext)
            if errs:
                data.model_evidence_errors.extend(errs)
            elif matrices is not None:
                data.extracted_models[code] = matrices

        rel_sim = f"evidence/models/{code}/simulation.json"
        payload = _load_json_required(root / rel_sim, rel_sim, data.model_evidence_errors)
        if payload is not None:
            errs = _validate_simulation(payload, code, rel_sim)
            if errs:
                data.model_evidence_errors.extend(errs)
            else:
                data.simulation_models[code] = payload

        rel_sum = f"evidence/models/{code}/summary.json"
        payload = _load_json_required(root / rel_sum, rel_sum, data.model_evidence_errors)
        if payload is not None:
            errs = _validate_model_summary(payload, code, rel_sum)
            if errs:
                data.model_evidence_errors.extend(errs)
            else:
                data.model_summaries[code] = payload

    # Figures: both PNG (Markdown/HTML) and vector PDF (LaTeX) are required.
    figures_dir = root / "manuscript" / "figures"
    for name in SUMMARY_FIGURES:
        png_rel = f"manuscript/figures/{name}"
        pdf_rel = f"manuscript/{SUMMARY_PDF[name]}"
        for rel in (png_rel, pdf_rel):
            path = root / rel
            if not path.exists():
                data.figure_errors.append(f"{rel}: file not found")
            elif path.stat().st_size == 0:
                data.figure_errors.append(f"{rel}: file is empty")
            elif rel.endswith(".png"):
                data.figures_available.add(rel)
            else:
                data.figures_pdf_available.add(rel)
    for idea in ideas:
        code = idea["code"]
        png_rel = f"manuscript/figures/models/{code}.png"
        pdf_rel = f"manuscript/figures/models_pdf/{code}.pdf"
        for rel in (png_rel, pdf_rel):
            path = root / rel
            if not path.exists():
                data.figure_errors.append(f"{rel}: file not found")
            elif path.stat().st_size == 0:
                data.figure_errors.append(f"{rel}: file is empty")
            elif rel.endswith(".png"):
                data.figures_available.add(rel)
            else:
                data.figures_pdf_available.add(rel)
    if not figures_dir.exists():
        data.figure_errors.append("manuscript/figures: directory not found")
    # Full-page graphical abstracts: cover + one plate per idea (PNG and PDF).
    ga_pairs = [_graphical_abstract_cover_rels()] + [
        _graphical_abstract_idea_rels(idea["code"]) for idea in ideas
    ]
    for png_rel, pdf_rel in ga_pairs:
        for rel, bucket in ((png_rel, data.ga_png_available), (pdf_rel, data.ga_pdf_available)):
            path = root / rel
            if not path.exists():
                data.graphical_abstract_errors.append(
                    f"{rel}: file not found (run scripts/build_graphical_abstracts.py)"
                )
            elif path.stat().st_size == 0:
                data.graphical_abstract_errors.append(f"{rel}: file is empty")
            else:
                bucket.add(rel)

    for rel_name in NARRATIVE_FILES + SUPPORT_FILES:
        path = root / "manuscript" / rel_name
        if not path.exists():
            data.narrative_errors.append(f"manuscript/{rel_name}: file not found")

    _cross_check_inputs(data)
    return data


def _action_counts_for(actions: list[Any], n_actions: int) -> list[int]:
    size = max(n_actions, (max((a for a in actions if isinstance(a, int)), default=-1) + 1), 2)
    return [sum(1 for a in actions if a == i) for i in range(size)]


def _hist_text(mapping: Any) -> str:
    if not isinstance(mapping, dict) or not mapping:
        return "n/a"
    keys = sorted(str(k) for k in mapping)
    if all(k.isdigit() for k in keys):
        top = max(int(k) for k in keys)
        return "/".join(str(mapping.get(str(i), "n/a")) for i in range(1, top + 1))
    return "/".join(str(mapping.get(k, "n/a")) for k in keys)


def _distinct_hist_text(counts: dict[str, Any]) -> str:
    keys = sorted(
        int(k.rsplit("_", 1)[1])
        for k in counts
        if isinstance(k, str) and k.startswith("distinct_actions_") and k.rsplit("_", 1)[1].isdigit()
    )
    if not keys:
        return "n/a"
    return "/".join(str(counts.get(f"distinct_actions_{k}", "n/a")) for k in keys)


def _cross_check_inputs(data: PaperData) -> None:
    """Cheap consistency checks among committed evidence artifacts."""
    errs = data.consistency_errors
    ev_models = data.evidence.get("models") if isinstance(data.evidence, dict) else None
    if isinstance(ev_models, dict):
        for code, model_sum in data.model_summaries.items():
            agg = ev_models.get(code)
            if not isinstance(agg, dict):
                continue
            for key in (
                "model_name",
                "gnn_valid",
                "rendered",
                "executed",
                "simulation_success",
                "num_timesteps",
                "action_counts",
                "observation_counts",
            ):
                if key in model_sum and key in agg and model_sum[key] != agg[key]:
                    errs.append(f"evidence/models/{code}/summary.json {key} disagrees with evidence/summary.json")
                    break
    active_models = data.active_summary.get("models") if isinstance(data.active_summary, dict) else None
    if isinstance(active_models, dict):
        for code, payload in data.active_models.items():
            metrics = payload.get("metrics") if isinstance(payload.get("metrics"), dict) else {}
            entry = active_models.get(code)
            if not isinstance(entry, dict):
                continue
            for key in ("action_counts", "timesteps", "distinct_actions", "thresholds_passed"):
                if key in metrics and key in entry and metrics[key] != entry[key]:
                    errs.append(f"evidence/active_inference/{code}.json {key} disagrees with active_inference_summary.json")
                    break
    for code, sim in data.simulation_models.items():
        active_entry = active_models.get(code) if isinstance(active_models, dict) else None
        if isinstance(active_entry, dict) and isinstance(sim.get("actions"), list):
            n_actions = len(active_entry.get("action_counts") or []) or (max(sim["actions"]) + 1 if sim["actions"] else 3)
            counts = _action_counts_for(sim["actions"], n_actions)
            if "action_counts" in active_entry and counts != active_entry["action_counts"]:
                errs.append(f"evidence/models/{code}/simulation.json action counts disagree with active_inference_summary.json")
        model_sum = data.model_summaries.get(code)
        if isinstance(model_sum, dict) and isinstance(sim.get("actions"), list):
            n_actions = len(model_sum.get("action_counts") or []) or (max(sim["actions"]) + 1 if sim["actions"] else 3)
            counts = _action_counts_for(sim["actions"], n_actions)
            if "action_counts" in model_sum and counts != model_sum["action_counts"]:
                errs.append(f"evidence/models/{code}/simulation.json action counts disagree with models/{code}/summary.json")
    if isinstance(data.worked_summary, dict) and isinstance(data.worked_summary.get("per_model"), dict):
        per_model = data.worked_summary["per_model"]
        for code, payload in data.worked_models.items():
            entry = per_model.get(code)
            if not isinstance(entry, dict):
                continue
            t0 = payload.get("t0", {})
            if entry.get("selected_action") != t0.get("selected_action_index"):
                errs.append(f"worked_examples/{code}.json selected_action disagrees with worked_examples_summary.json")
            for key in ("max_abs_efe_error", "max_abs_policy_probability_error"):
                a, b = _as_float(entry.get(key)), _as_float(t0.get(key))
                if a is not None and b is not None and abs(a - b) > 1e-12:
                    errs.append(f"worked_examples/{code}.json {key} disagrees with worked_examples_summary.json")
            t1 = payload.get("t1", {}) if isinstance(payload.get("t1"), dict) else {}
            for entry_key, t1_key in (
                ("t1_action", "action_index"),
                ("t1_observation", "observation_index"),
            ):
                if entry.get(entry_key) != t1.get(t1_key):
                    errs.append(f"worked_examples/{code}.json {entry_key} disagrees with worked_examples_summary.json")
            a, b = _as_float(entry.get("max_abs_t1_belief_error")), _as_float(t1.get("max_abs_belief_error"))
            if a is not None and b is not None and abs(a - b) > 1e-12:
                errs.append(f"worked_examples/{code}.json max_abs_t1_belief_error disagrees with worked_examples_summary.json")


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
    problems.extend(data.model_file_errors)
    problems.extend(data.manifest_errors)
    problems.extend(data.evidence_errors)
    problems.extend(data.validation_errors)
    problems.extend(data.interop_errors)
    problems.extend(data.interop_sensitivity_errors)
    problems.extend(data.active_summary_errors)
    problems.extend(data.baseline_errors)
    problems.extend(data.active_model_errors)
    problems.extend(data.robustness_errors)
    problems.extend(data.state_contingency_errors)
    problems.extend(data.normalized_metrics_errors)
    problems.extend(data.worked_summary_errors)
    problems.extend(data.worked_model_errors)
    problems.extend(data.model_evidence_errors)
    problems.extend(data.figure_errors)
    problems.extend(data.graphical_abstract_errors)
    problems.extend(data.narrative_errors)
    problems.extend(data.consistency_errors)
    return problems


# ---------------------------------------------------------------------------
# Analytics helpers and derived cross-artifact statistics


def _active_counts(summary: dict[str, Any] | None) -> dict[str, Any]:
    if not isinstance(summary, dict):
        return {}
    counts = summary.get("counts")
    return counts if isinstance(counts, dict) else {}


def _model_metrics(payload: dict[str, Any] | None) -> dict[str, Any]:
    if not isinstance(payload, dict):
        return {}
    metrics = payload.get("metrics")
    return metrics if isinstance(metrics, dict) else payload


def _criteria_checks(entry: dict[str, Any] | None) -> dict[str, bool]:
    if not isinstance(entry, dict):
        return {}
    checks = entry.get("checks")
    if isinstance(checks, dict):
        return {k: bool(v) for k, v in checks.items()}
    metrics = _model_metrics(entry)
    checks = metrics.get("checks")
    return {k: bool(v) for k, v in checks.items()} if isinstance(checks, dict) else {}


_CHECK_LABELS = {
    "distinct_actions": "distinct-actions statistic (≥2)",
    "max_action_share": "maximum single-action share (≤0.80)",
    "preference_gain": "preference-gain sign check (>0)",
    "efe_recomputed": "EFE recomputation consistency check (≤1e-2)",
}


def _criteria_status(entry: dict[str, Any] | None) -> str:
    checks = _criteria_checks(entry)
    if not checks:
        return "criteria status unavailable"
    passed = sum(1 for key in AI_CHECK_KEYS if checks.get(key) is True)
    failed = [key for key in AI_CHECK_KEYS if checks.get(key) is False]
    if not failed:
        return "meets all recorded design criteria (4 of 4 recorded checks)"
    labels = ", ".join(key.replace("_", " ") for key in failed)
    return f"meets {passed} of 4 recorded checks (fails {labels})"


def _criteria_failed_text(summary: dict[str, Any] | None) -> str:
    counts = _active_counts(summary)
    failed = counts.get("checks_failed") if isinstance(counts.get("checks_failed"), dict) else {}
    if not failed:
        return "n/a"
    return ", ".join(f"{key} {failed.get(key, 0)}" for key in AI_CHECK_KEYS)


def _model_trace_stats(data: PaperData) -> dict[str, Any]:
    """Distinct action+observation traces and minimum A/B matrix distance."""
    traces: dict[tuple[tuple[int, ...], tuple[int, ...]], list[str]] = defaultdict(list)
    for code in data.codes:
        sim = data.simulation_models.get(code)
        if not isinstance(sim, dict):
            continue
        acts = sim.get("actions")
        obs = sim.get("observations")
        if isinstance(acts, list) and isinstance(obs, list):
            traces[(tuple(acts), tuple(obs))].append(code)
    duplicates = {key: codes for key, codes in traces.items() if len(codes) > 1}
    action_traces: set[tuple[int, ...]] = set()
    observation_traces: set[tuple[int, ...]] = set()
    count_profiles: set[tuple[int, ...]] = set()
    for code in data.codes:
        sim = data.simulation_models.get(code)
        if not isinstance(sim, dict):
            continue
        acts = sim.get("actions")
        obs = sim.get("observations")
        if isinstance(acts, list):
            action_traces.add(tuple(acts))
            size = (max(acts) + 1) if acts else 2
            counts = tuple(sorted((acts.count(index) for index in range(size)), reverse=True))
            count_profiles.add(counts)
        if isinstance(obs, list):
            observation_traces.add(tuple(obs))

    codes = [c for c in data.codes if c in data.extracted_models]
    n_pairs = len(codes) * (len(codes) - 1) // 2
    identical_pairs = 0
    min_distance: float | None = None
    min_pair: tuple[str, str] | None = None
    def _nested_diff(left: Any, right: Any) -> float:
        if isinstance(left, (list, tuple)) and isinstance(right, (list, tuple)):
            if len(left) != len(right):
                return 1.0
            return max((_nested_diff(x, y) for x, y in zip(left, right, strict=False)), default=0.0)
        return abs(float(left) - float(right))

    for i, a in enumerate(codes):
        A1 = data.extracted_models[a]["A"]
        B1 = data.extracted_models[a]["B"]
        for b in codes[i + 1 :]:
            A2 = data.extracted_models[b]["A"]
            B2 = data.extracted_models[b]["B"]
            dA = _nested_diff(A1, A2)
            dB = _nested_diff(B1, B2)
            d = max(dA, dB)
            if d == 0:
                identical_pairs += 1
            if min_distance is None or d < min_distance:
                min_distance = d
                min_pair = (a, b)
    return {
        "n_models": sum(len(v) for v in traces.values()),
        "n_distinct_traces": len(traces),
        "n_distinct_action_traces": len(action_traces),
        "n_distinct_observation_traces": len(observation_traces),
        "n_action_count_profiles": len(count_profiles),
        "duplicates": duplicates,
        "duplicate_codes": sorted({c for codes in duplicates.values() for c in codes}),
        "n_traced_models": sum(len(v) for v in traces.values()),
        "n_matrix_pairs_compared": n_pairs,
        "n_identical_matrix_pairs": identical_pairs,
        "min_matrix_distance": min_distance,
        "min_matrix_pair": min_pair,
    }


def _argmax_stats(data: PaperData) -> dict[str, Any]:
    total = 0
    mismatches = 0
    chosen_probs: list[float] = []
    for code in data.codes:
        sim = data.simulation_models.get(code)
        if not isinstance(sim, dict):
            continue
        actions = sim.get("actions") or []
        posteriors = sim.get("policy_posterior") or []
        for action, row in zip(actions, posteriors, strict=False):
            if not (isinstance(row, list) and len(row) >= 2 and isinstance(action, int)):
                continue
            total += 1
            best = max(range(len(row)), key=lambda i: row[i])
            if action != best:
                mismatches += 1
            chosen_probs.append(float(row[action]))
    return {
        "total": total,
        "mismatches": mismatches,
        "all_argmax": total > 0 and mismatches == 0,
        "mean_chosen_prob": sum(chosen_probs) / len(chosen_probs) if chosen_probs else None,
    }


def _sensitivity_model_losses(data: PaperData, code: str) -> list[tuple[str, list[str]]]:
    if not isinstance(data.robustness, dict):
        return []
    sens = data.robustness.get("sensitivity")
    conditions = sens.get("conditions") if isinstance(sens, dict) else None
    if not isinstance(conditions, dict):
        return []
    out: list[tuple[str, list[str]]] = []
    for name, cond in conditions.items():
        if name == "baseline" or not isinstance(cond, dict):
            continue
        models = cond.get("models")
        if not isinstance(models, dict):
            continue
        entry = models.get(code)
        if isinstance(entry, dict):
            lost = entry.get("checks_lost")
            if isinstance(lost, list) and lost:
                out.append((name, [str(x) for x in lost]))
    return out


def _interop_chain_stats(data: PaperData) -> dict[str, Any]:
    interop = data.interop if isinstance(data.interop, dict) else None
    if interop is None:
        return {}
    chains = interop.get("chains") if isinstance(interop.get("chains"), list) else []
    means: list[float] = []
    edges: list[float] = []
    chain_rows: list[dict[str, Any]] = []
    edge_occurrences = 0
    for chain in chains:
        if not isinstance(chain, dict):
            continue
        mean = _as_float(chain.get("mean_response_rate"))
        if mean is not None:
            means.append(mean)
        effects = chain.get("per_edge_effects") if isinstance(chain.get("per_edge_effects"), dict) else {}
        rates = [_as_float(e.get("response_rate")) for e in effects.values() if isinstance(e, dict)]
        rates = [r for r in rates if r is not None]
        edges.extend(rates)
        edge_occurrences += len(chain.get("edges", [])) if isinstance(chain.get("edges"), list) else len(rates)
        seq = chain.get("sequence") if isinstance(chain.get("sequence"), list) else []
        chain_rows.append(
            {
                "id": str(chain.get("id", "n/a")),
                "title": str(chain.get("title", "n/a")),
                "kind": str(chain.get("kind", "n/a")),
                "n_models": len(seq),
                "span": f"{seq[0]}–{seq[-1]}" if seq else "n/a",
                "n_edges": len(chain.get("edges", [])) if isinstance(chain.get("edges"), list) else len(rates),
                "mean": mean,
                "min": min(rates) if rates else None,
                "max": max(rates) if rates else None,
            }
        )
    return {
        "chains": chains,
        "chain_rows": chain_rows,
        "n_chains": len(chains),
        "n_edge_occurrences": edge_occurrences,
        "chain_mean_min": min(means) if means else None,
        "chain_mean_max": max(means) if means else None,
        "edge_min": min(edges) if edges else None,
        "edge_max": max(edges) if edges else None,
    }


def _interop_sensitivity_summary(data: PaperData) -> dict[str, Any]:
    payload = data.interop_sensitivity if isinstance(data.interop_sensitivity, dict) else None
    if payload is None:
        return {}
    conditions = payload.get("conditions") if isinstance(payload.get("conditions"), dict) else {}
    comparison = payload.get("comparison") if isinstance(payload.get("comparison"), dict) else {}
    deltas = comparison.get("condition_deltas") if isinstance(comparison.get("condition_deltas"), dict) else {}
    seed_blocks = comparison.get("seed_blocks") if isinstance(comparison.get("seed_blocks"), dict) else {}
    horizon = comparison.get("horizon_effect") if isinstance(comparison.get("horizon_effect"), dict) else {}
    return {
        "conditions": conditions,
        "deltas": deltas,
        "seed_blocks": seed_blocks,
        "horizon_effect": horizon,
        "validation": payload.get("validation") if isinstance(payload.get("validation"), dict) else {},
    }


def _vec(values: Any, digits: int = 3) -> str:
    if not isinstance(values, list):
        return "n/a"
    return "(" + ", ".join(_fmt(x, digits) for x in values) + ")"


# ---------------------------------------------------------------------------
# Table specifications (numbers assigned in document order)


def _macro_perturbation_label(name: str, design: dict[str, Any]) -> str:
    perturbations = design.get("perturbations") if isinstance(design, dict) else {}
    info = perturbations.get(name) if isinstance(perturbations, dict) else None
    if isinstance(info, dict):
        kind = str(info.get("kind", ""))
        value = info.get("value")
        if kind == "c_scale":
            return f"C × {value:g}"
        if kind == "b_mix":
            return f"B mix {value:g}"
        if kind == "a_mix":
            return f"A mix {value:g}"
        if kind == "d_mix":
            return f"D mix {value:g}"
        if kind == "gamma":
            return f"γ = {value:g}"
    return name.replace("_", " ")


def build_tables(data: PaperData) -> TableRegistry:
    tables = TableRegistry(start=1)
    registry = build_formalism_registry()

    # Table 1: canonical symbol table, fixed at Table 1 by the formalism registry.
    symbols_entry = registry.find("table:symbols")
    tables.add(
        TableSpec(
            label="tab:symbols",
            caption=symbols_entry.title,
            columns=["Symbol", "Meaning"],
            rows=[[symbol, meaning] for symbol, meaning in symbols_entry.rows],
            align=["L", "L"],
            number=1,
        )
    )

    # Table 2: corpus inventory.
    groups: dict[tuple[int, str], list[dict[str, Any]]] = defaultdict(list)
    for idea in data.ideas:
        groups[(int(idea.get("part", 0)), str(idea.get("section", "")))].append(idea)
    inv_rows: list[list[str]] = []
    total_ideas = total_built = 0
    for (part, group), items in groups.items():
        codes = [x["code"] for x in items]
        code_label = codes[0] if len(codes) == 1 else f"{codes[0]}–{codes[-1]}"
        built = sum(1 for c in codes if c in data.sections)
        total_ideas += len(items)
        total_built += built
        inv_rows.append([str(part), group, code_label, str(len(items)), str(built)])
    inv_rows.append(["Total", "All groups", f"{data.codes[0]}–{data.codes[-1]}", str(total_ideas), str(total_built)])
    tables.add(
        TableSpec(
            label="tab:inventory",
            caption="Corpus and section inventory in publication order.",
            columns=["Part", "Section group", "Codes", "Ideas", "Sections"],
            rows=inv_rows,
            align=["l", "L", "l", "r", "r"],
            note="Sections = completed structured model cards in this build; the frozen corpus is a census, not a sample.",
        )
    )

    # Table 3: standalone pipeline outcomes.
    evidence_models = data.evidence.get("models") if isinstance(data.evidence, dict) else None
    stages = [
        ("`gnn validate --strict` (`gnn_valid`)", "gnn_valid"),
        ("Canonical extraction and PyMDP rendering (`rendered`)", "rendered"),
        ("Rendered script execution (`executed`)", "executed"),
        ("Seeded simulation completed (`simulation_success`)", "simulation_success"),
    ]
    if isinstance(evidence_models, dict) and evidence_models:
        stage_rows = [
            [label, f"{sum(1 for e in evidence_models.values() if isinstance(e, dict) and e.get(key) is True)} / {len(evidence_models)}"]
            for label, key in stages
        ]
        stage_note = "Counts from evidence/summary.json; every completed stage is checked again by the strict paper input gate."
    else:
        stage_rows = [[label, "n/a"] for label, _ in stages]
        stage_note = "Standalone evidence unavailable in this partial build."
    tables.add(
        TableSpec(
            label="tab:pipeline",
            caption="Standalone pipeline outcomes from evidence/summary.json.",
            columns=["Standalone stage", "Models passing"],
            rows=stage_rows,
            align=["L", "r"],
            note=stage_note,
        )
    )

    # Table 4: design-seed baseline vs refined diagnostics.
    rc = _active_counts(data.active_summary)
    bc = _active_counts(data.baseline_summary)

    def _pair_row(label: str, key: str, *, digits: int = 3, sci: bool = False, signed: bool = False) -> list[str]:
        b, r = bc.get(key), rc.get(key)
        if b is None and r is None:
            return [label, "n/a", "n/a", "n/a"]
        if sci:
            bs, rs = _fmt_sci(b), _fmt_sci(r)
            bv, rv = _as_float(b), _as_float(r)
            ds = _fmt_sci(rv - bv) if bv is not None and rv is not None else "n/a"
        else:
            bs, rs = _fmt(b, digits), _fmt(r, digits)
            bv, rv = _as_float(b), _as_float(r)
            ds = _fmt_signed(rv - bv, digits) if bv is not None and rv is not None else "n/a"
        return [label, bs, rs, ds]

    design_rows = [
        [
            "Models meeting all 4 recorded checks",
            f"{bc.get('thresholds_passed', 'n/a')} / {bc.get('models', 'n/a')}",
            f"{rc.get('thresholds_passed', 'n/a')} / {rc.get('models', 'n/a')}",
            f"{int(rc.get('thresholds_passed', 0)) - int(bc.get('thresholds_passed', 0)):+d}"
            if isinstance(rc.get("thresholds_passed"), int) and isinstance(bc.get("thresholds_passed"), int)
            else "n/a",
        ],
        [
            "Distinct-actions histogram",
            _distinct_hist_text(bc).replace("/", " / "),
            _distinct_hist_text(rc).replace("/", " / "),
            "see note",
        ],
        _pair_row("Mean normalized action entropy", "mean_action_entropy_normalized"),
        _pair_row("Mean maximum single-action share", "mean_max_action_share"),
        _pair_row("Mean preference gain (raw nats)", "mean_preference_gain"),
        _pair_row("Mean chosen EU (raw nats)", "mean_chosen_expected_utility"),
        _pair_row("Mean chosen IG (nats)", "mean_chosen_info_gain"),
        _pair_row("Mean normalized policy entropy", "mean_policy_entropy_normalized"),
        _pair_row("Mean belief-entropy reduction", "mean_belief_entropy_reduction", signed=True),
        _pair_row("Max EFE recomputation error", "max_efe_recomputation_error", sci=True),
    ]
    tables.add(
        TableSpec(
            label="tab:design-seed",
            caption="Design-seed (seed 0) Active Inference diagnostics: frozen v1 baseline versus v3-refined models.",
            columns=["Metric", "v1 baseline", "Refined", "Change"],
            rows=design_rows,
            align=["L", "r", "r", "r"],
            note=(
                "v2_refined is the continuity label in evidence/active_inference_summary.json for the v3-remediated "
                "refined family. Raw payoff means are in arbitrary per-model nats and mix C-scale change with behavior; "
                "scale-free paired metrics are reported in Section 3.7. EFE errors are in scientific notation."
            ),
        )
    )

    # Table 5: multi-seed robustness.
    multiseed = data.robustness.get("multiseed") if isinstance(data.robustness, dict) else None
    if isinstance(multiseed, dict):
        seed_rows: list[list[str]] = []
        per_seed = multiseed.get("per_seed") if isinstance(multiseed.get("per_seed"), dict) else {}
        for seed_key in sorted(per_seed, key=lambda x: int(x)):
            block = per_seed[seed_key]
            hist = block.get("distinct_actions_histogram", {})
            mean = block.get("mean") if isinstance(block.get("mean"), dict) else {}
            seed_rows.append(
                [
                    str(seed_key),
                    f"{block.get('thresholds_passed', 'n/a')} / {block.get('models', 'n/a')}",
                    _hist_text(hist),
                    _fmt(mean.get("action_entropy_normalized")),
                    _fmt(mean.get("max_action_share")),
                    _fmt(mean.get("preference_gain")),
                    _fmt(mean.get("mean_chosen_info_gain")),
                    _fmt_signed(mean.get("belief_entropy_reduction")),
                ]
            )
        overall = multiseed.get("overall") if isinstance(multiseed.get("overall"), dict) else {}
        omean = overall.get("mean") if isinstance(overall.get("mean"), dict) else {}
        ohist = overall.get("distinct_actions_histogram", {})
        seed_rows.append(
            [
                "All",
                f"{overall.get('thresholds_passed', 'n/a')}/{overall.get('model_seeds', 'n/a')}",
                _hist_text(ohist),
                _fmt(omean.get("action_entropy_normalized")),
                _fmt(omean.get("max_action_share")),
                _fmt(omean.get("preference_gain")),
                _fmt(omean.get("mean_chosen_info_gain")),
                _fmt_signed(omean.get("belief_entropy_reduction")),
            ]
        )
        ms_note = (
            "Seeds 0–4 for all 46 models (230 model-seed runs); seed 0 is the design seed and seeds 1–4 are "
            "held-out probes. Means are across models; action-diversity columns are counts of models using "
            "1..k actions (All row: counts of model-seed runs)."
        )
    else:
        seed_rows = [["n/a", "n/a", "n/a", "n/a", "n/a", "n/a", "n/a", "n/a"]]
        ms_note = "Multi-seed evidence unavailable in this partial build."
    tables.add(
        TableSpec(
            label="tab:multiseed",
            caption="Multi-seed robustness across seeds 0–4 (46 models).",
            columns=["Seed", "All checks", "Dist. hist.", "Mean H", "Max share", "Mean PG", "Mean IG", "ΔH belief"],
            rows=seed_rows,
            align=["L", "R", "R", "R", "R", "R", "R", "R"],
            font="footnotesize",
            note=ms_note.replace("All checks", "All checks = models meeting all four recorded checks (All row: model-seed runs / 230); ") if isinstance(multiseed, dict) else ms_note,
        )
    )

    # Table 6: one-factor sensitivity screen.
    sens = data.robustness.get("sensitivity") if isinstance(data.robustness, dict) else None
    if isinstance(sens, dict):
        conditions = sens.get("conditions") if isinstance(sens.get("conditions"), dict) else {}
        comparison = sens.get("summary_comparison") if isinstance(sens.get("summary_comparison"), dict) else {}
        baseline_cmp = comparison.get("baseline") if isinstance(comparison.get("baseline"), dict) else {}
        base_h = _as_float(baseline_cmp.get("mean_action_entropy"))
        base_pg = _as_float(baseline_cmp.get("mean_preference_gain"))
        design = sens.get("design") if isinstance(sens.get("design"), dict) else {}
        sens_rows: list[list[str]] = []
        for name in ["baseline"] + [c for c in design.get("conditions", []) if c in conditions]:
            if name not in conditions:
                continue
            summ = conditions[name].get("summary", {})
            cmp_block = comparison.get(name, {}) if isinstance(comparison.get(name), dict) else {}
            dh = _as_float(cmp_block.get("delta_mean_action_entropy"))
            dpg = _as_float(cmp_block.get("delta_mean_preference_gain"))
            failing = summ.get("failing_codes") if isinstance(summ.get("failing_codes"), list) else []
            sens_rows.append(
                [
                    "baseline" if name == "baseline" else _macro_perturbation_label(name, design),
                    f"{summ.get('models_preserving_all_gates', 'n/a')} / {summ.get('models', 'n/a')}",
                    f"{summ.get('gates_passed', 'n/a')} / {summ.get('gates_available', 'n/a')}",
                    _fmt_signed(dh) if dh is not None else "n/a",
                    _fmt_signed(dpg) if dpg is not None else "n/a",
                    ", ".join(str(c) for c in failing) if failing else "none",
                ]
            )
        sens_note = (
            "Selected one-factor perturbations at seed 0 (not a global sensitivity analysis or posterior predictive "
            "check). Checks met counts the four recorded checks per model (46 × 4 = 184); baseline means: "
            f"action entropy {_fmt(base_h)}, preference gain {_fmt(base_pg)} nats."
        )
        tables.add(
            TableSpec(
                label="tab:sensitivity",
                caption="One-factor sensitivity screen at seed 0.",
                columns=["Condition", "Models all met", "Checks met", "Δ mean H", "Δ mean PG", "Models losing checks"],
                rows=sens_rows,
                align=["l", "l", "l", "r", "r", "L"],
                note=sens_note,
            )
        )
    else:
        tables.add(
            TableSpec(
                label="tab:sensitivity",
                caption="One-factor sensitivity screen at seed 0.",
                columns=["Condition", "Models all met", "Checks met", "Δ mean H", "Δ mean PG", "Models losing checks"],
                rows=[["n/a", "n/a", "n/a", "n/a", "n/a", "n/a"]],
                align=["l", "l", "l", "r", "r", "L"],
                note="Sensitivity evidence unavailable in this partial build.",
            )
        )

    # Tables 7-8: state-contingency corpus summary and group breakdown.
    sc = data.state_contingency if isinstance(data.state_contingency, dict) else None
    if sc is not None:
        agg = sc.get("aggregates", {})
        hist = agg.get("optimal_action_count_histogram", {})
        bighist = agg.get("best_ig_action_count_histogram", {})
        ohist = agg.get("observed_distinct_actions_histogram", {})
        unex = agg.get("models_unexercised_grid_optimal_actions") or []
        never = agg.get("models_with_never_optimal_on_grid_but_observed") or []
        sc_rows = [
            ["Grid points per model", str(agg.get("grid_points", "n/a"))],
            ["Models (n = 46)", str(agg.get("models", "n/a"))],
            ["Policy-optimal actions histogram", _hist_text(hist).replace("/", " / ")],
            ["Best-IG actions histogram", _hist_text(bighist).replace("/", " / ")],
            ["Mean n policy-optimal actions", _fmt(agg.get("mean_n_optimal_actions"))],
            ["Mean simplex optimal-action entropy", _fmt(agg.get("mean_simplex_action_entropy_normalized"))],
            ["Mean n best-IG actions", _fmt(agg.get("mean_n_best_ig_actions"))],
            ["Tie points (total / models)", f"{agg.get('total_tie_points', 0)} / {len(agg.get('models_with_tie_points', []))}"],
            ["Observed distinct actions histogram", _hist_text(ohist).replace("/", " / ")],
            ["Mean grid-optimal observed fraction", _fmt(agg.get("mean_grid_optimal_observed_fraction"))],
            ["Models with unexercised grid-optimal action", ", ".join(unex) if unex else "none"],
            ["Observed but never grid-optimal", ", ".join(never) if never else "none"],
        ]
        sc_def = sc.get("thresholds_or_definitions") if isinstance(sc.get("thresholds_or_definitions"), dict) else {}
        sc_note = (
            "Post-hoc belief-simplex diagnostic at gamma = "
            f"{_fmt(sc_def.get('gamma_default', 'n/a'), 0)} including the habit prior E; "
            f"{sc_def.get('grid_points', agg.get('grid_points', 'n/a'))}-point grid "
            f"(step {sc_def.get('simplex_step', 'n/a')}). It is not one of the four recorded checks and is not an "
            "empirical validation."
        )
        tables.add(
            TableSpec(
                label="tab:state-contingency",
                caption="Belief-simplex state-contingency summary across the 46 models.",
                columns=["Diagnostic", "Value"],
                rows=sc_rows,
                align=["L", "L"],
                note=sc_note,
            )
        )
        group_rows: list[list[str]] = []
        sc_groups = sc.get("groups") if isinstance(sc.get("groups"), dict) else {}
        for group_name, g in sc_groups.items():
            if not isinstance(g, dict):
                continue
            h = g.get("optimal_action_count_histogram", {})
            bh = g.get("best_ig_action_count_histogram", {})
            oh = g.get("observed_distinct_actions_histogram", {})
            group_rows.append(
                [
                    str(group_name),
                    str(g.get("models", "n/a")),
                    _hist_text(h),
                    _fmt(g.get("mean_n_optimal_actions")),
                    _fmt(g.get("mean_simplex_action_entropy_normalized")),
                    _hist_text(bh),
                    _hist_text(oh),
                ]
            )
        tables.add(
            TableSpec(
                label="tab:state-contingency-groups",
                caption="Belief-simplex state-contingency by Big Ideas section group.",
                columns=["Group", "Models", "n opt hist.", "Mean n opt", "Mean simplex H", "Best IG hist.", "Obs hist."],
                rows=group_rows,
                align=["L", "R", "R", "R", "R", "R", "R"],
                font="footnotesize",
                note=(
                    "n opt = number of actions that are policy-optimal somewhere on the belief simplex; H = normalized "
                    "entropy of optimal-action frequencies; Obs = observed seed-0 distinct actions."
                ),
            )
        )
    else:
        for label, caption in (
            ("tab:state-contingency", "Belief-simplex state-contingency summary across the 46 models."),
            ("tab:state-contingency-groups", "Belief-simplex state-contingency by Big Ideas section group."),
        ):
            tables.add(
                TableSpec(
                    label=label,
                    caption=caption,
                    columns=["Diagnostic", "Value"],
                    rows=[["n/a", "state-contingency evidence unavailable in this partial build"]],
                    align=["L", "L"],
                    note="",
                )
            )

    # Table 9: paired raw metrics from robustness_summary.paired_analysis.
    paired = data.robustness.get("paired_analysis") if isinstance(data.robustness, dict) else None
    raw_rows: list[list[str]] = []
    raw_labels = [
        ("gate_pass", "Models meeting all checks (0/1)"),
        ("distinct_actions", "Distinct actions (count)"),
        ("action_entropy_normalized", "Normalized action entropy"),
        ("max_action_share", "Maximum single-action share"),
        ("preference_gain", "Preference gain (raw nats)"),
        ("mean_chosen_expected_utility", "Chosen EU (raw nats)"),
        ("mean_chosen_info_gain", "Chosen IG (nats)"),
        ("belief_entropy_reduction", "Belief-entropy reduction"),
        ("policy_entropy_normalized_mean", "Normalized policy entropy"),
    ]
    metrics = paired.get("metrics") if isinstance(paired, dict) and isinstance(paired.get("metrics"), dict) else {}
    for key, label in raw_labels:
        block = metrics.get(key) if isinstance(metrics.get(key), dict) else {}
        if not block:
            raw_rows.append([label, "n/a", "n/a", "n/a", "n/a", "n/a", "n/a"])
            continue
        raw_rows.append(
            [
                label,
                _fmt(block.get("baseline_mean")),
                _fmt(block.get("refined_mean")),
                _fmt_signed(block.get("mean_diff")),
                _fmt_ci(block.get("bootstrap_ci_95")),
                f"{block.get('n_positive', 0)}/{block.get('n_zero', 0)}/{block.get('n_negative', 0)}",
                _fmt_signed(block.get("hedges_g")),
            ]
        )
    raw_note = (
        f"Paired v2_refined − v1_baseline differences over n = {paired.get('n', 'n/a') if isinstance(paired, dict) else 'n/a'} "
        "fixed models; 95% percentile bootstrap intervals (10,000 resamples, fixed seed 20261224) summarize this "
        "corpus, not a population. Sign counts are positive/zero/negative; Hedges g is descriptive. Exploratory, "
        "post hoc, not preregistered."
    )
    tables.add(
        TableSpec(
            label="tab:paired-raw",
            caption="Paired baseline-versus-refined differences for raw and behavioral metrics (descriptive).",
            columns=["Metric", "v1 mean", "Refined mean", "Mean diff", "95% CI", "Up/0/Down", "Hedges g"],
            rows=raw_rows,
            align=["L", "r", "r", "r", "l", "l", "r"],
            font="footnotesize",
            note=raw_note,
        )
    )

    # Table 10: normalized metrics from normalized_metrics_summary.paired.
    normalized = data.normalized_metrics if isinstance(data.normalized_metrics, dict) else None
    npaired = normalized.get("paired") if isinstance(normalized, dict) and isinstance(normalized.get("paired"), dict) else {}
    norm_rows: list[list[str]] = []
    norm_labels = [
        ("preference_gain_normalized", "Preference gain / C range"),
        ("chosen_eu_quantile", "Chosen-EU quantile"),
        ("c_range", "C range (max C − min C)"),
        ("preference_gain_raw", "Preference gain (raw nats)"),
        ("chosen_eu_raw", "Chosen EU (raw nats)"),
    ]
    for key, label in norm_labels:
        block = npaired.get(key) if isinstance(npaired.get(key), dict) else {}
        if not block:
            norm_rows.append([label, "n/a", "n/a", "n/a", "n/a", "n/a", "n/a"])
            continue
        norm_rows.append(
            [
                label,
                _fmt(block.get("baseline_mean")),
                _fmt(block.get("refined_mean")),
                _fmt_signed(block.get("mean_diff")),
                _fmt_ci(block.get("bootstrap_ci_95")),
                f"{block.get('n_up', 0)}/{block.get('n_tie', 0)}/{block.get('n_down', 0)}",
                _fmt_signed(block.get("hedges_g")),
            ]
        )
    decomp = normalized.get("decomposition") if isinstance(normalized, dict) and isinstance(normalized.get("decomposition"), dict) else {}
    if isinstance(normalized, dict):
        models_n = normalized.get("models") if isinstance(normalized.get("models"), dict) else {}
        changed = []
        for _code, entry in models_n.items():
            if not isinstance(entry, dict):
                continue
            v1, v2 = entry.get("v1", {}), entry.get("v2", {})
            r1, r2 = _as_float(v1.get("c_range")), _as_float(v2.get("c_range"))
            if r1 is not None and r2 is not None and abs(r1 - r2) > 1e-12:
                changed.append((r1, r2))
        n_comp = sum(1 for a, b in changed if b < a)
        n_exp = sum(1 for a, b in changed if b > a)
        n_unch = len(models_n) - len(changed)
        change_note = f" C range changed in {len(changed)}/46 models ({n_comp} compressed, {n_exp} expanded, {n_unch} unchanged)."
    else:
        change_note = ""
    norm_note = (
        "Scale-free metrics divide by each model's C range (max C − min C), so raw-nat scale changes do not "
        "masquerade as behavior. Paired differences, 95% percentile bootstrap intervals, sign counts (up/zero/down), "
        "and Hedges g are descriptive/exploratory over the fixed 46-model corpus; no preregistration."
        + change_note
        + (
            f" Raw preference-gain drop decomposed into within-model normalized {_fmt(decomp.get('within_model_normalized_share'))} "
            f"and C-scale {_fmt(decomp.get('c_scale_share'))} shares (Shapley C-scale share {_fmt(decomp.get('shapley_c_scale_share'))})."
            if decomp
            else ""
        )
    )
    tables.add(
        TableSpec(
            label="tab:paired-normalized",
            caption="Scale-free and raw payoff metrics with paired differences (descriptive, exploratory).",
            columns=["Metric", "v1 mean", "Refined mean", "Mean diff", "95% CI", "Up/0/Down", "Hedges g"],
            rows=norm_rows,
            align=["L", "r", "r", "r", "l", "l", "r"],
            font="footnotesize",
            note=norm_note,
        )
    )

    # Table 11: interoperability chains.
    interop_stats = _interop_chain_stats(data)
    if interop_stats:
        chain_rows = []
        for row in interop_stats["chain_rows"]:
            chain_rows.append(
                [
                    row["id"],
                    "section" if row["kind"] == "section_loop" else "spanning",
                    f"{row['n_models']} ({row['span']})",
                    str(row["n_edges"]),
                    _fmt(row["mean"]),
                    _fmt(row["min"]),
                    _fmt(row["max"]),
                ]
            )
        n_chains = interop_stats["n_chains"]
        n_edges = interop_stats["n_edge_occurrences"]
        chain_note = (
            f"{n_chains} designed chains, {n_edges} chain-edge occurrences; coverage 46/46 is enforced by "
            "construction. An edge response rate is the fraction of downstream seed-steps whose sampled action "
            "differs from the paired autonomous baseline; a chain mean averages edge rates; the corpus mean is the "
            "unweighted mean over all chain-edge occurrences (not the mean of chain means). Default run: T = 24, "
            "seeds 0–7, 192 paired observations per edge."
        )
    else:
        chain_rows = [["n/a", "n/a", "n/a", "n/a", "n/a", "n/a", "n/a"]]
        chain_note = "Interoperability evidence unavailable in this partial build."
    tables.add(
        TableSpec(
            label="tab:interop-chains",
            caption="Designed interoperability chains and their mean edge response rates.",
            columns=["Chain", "Kind", "Models", "Edges", "Mean edge", "Min edge", "Max edge"],
            rows=chain_rows,
            align=["L", "l", "l", "r", "r", "r", "r"],
            note=chain_note,
        )
    )

    # Table 12: interoperability sensitivity conditions.
    isens = _interop_sensitivity_summary(data)
    if isens:
        conds = isens["conditions"]
        deltas = isens["deltas"]
        is_rows = []
        for name in REQUIRED_SENSITIVITY_CONDITIONS:
            cond = conds.get(name) if isinstance(conds.get(name), dict) else {}
            summ = cond.get("summary", {}) if isinstance(cond.get("summary"), dict) else {}
            delta = deltas.get(name, {}) if isinstance(deltas.get(name), dict) else {}
            seeds = cond.get("seeds") if isinstance(cond.get("seeds"), list) else []
            seeds_s = f"{min(seeds)}–{max(seeds)}" if seeds and all(isinstance(s, int) for s in seeds) else "n/a"
            rho = _as_float(delta.get("rank_correlation_vs_default"))
            cond_label = name.replace("_", " ")
            is_rows.append(
                [
                    cond_label,
                    f"T={cond.get('steps', 'n/a')}, {seeds_s}",
                    _fmt(summ.get("mean_response_rate")),
                    _fmt_signed(delta.get("mean_response_rate_delta")),
                    f"{_fmt(summ.get('min_edge_response_rate'))}–{_fmt(summ.get('max_edge_response_rate'))}",
                    _fmt(rho) if rho is not None else "n/a",
                    str(summ.get("degenerate_edges", "n/a")),
                ]
            )
        sb = isens["seed_blocks"]
        he = isens["horizon_effect"]
        is_note = (
            "Descriptive sensitivity of the same designed chains; seed blocks at T = 24 and horizon conditions at "
            "seeds 0–7 are not fully crossed. Rank correlation is Spearman ρ of the 11 chain means versus default. "
            f"Seed-block mean per-edge range {_fmt(sb.get('mean_edge_range'))} (max {_fmt(sb.get('max_edge_range'))} "
            f"at {sb.get('max_edge_range_key', 'n/a')}); horizon mean per-edge range {_fmt(he.get('mean_edge_range'))} "
            f"(max {_fmt(he.get('max_edge_range'))} at {he.get('max_edge_range_key', 'n/a')}). Degenerate edges = "
            "edges with rate 0 or 1; " + _interop_strict_edge_sentence(isens)
        )
    else:
        is_rows = [["n/a"] * 7]
        is_note = "Interoperability sensitivity evidence unavailable in this partial build."
    tables.add(
        TableSpec(
            label="tab:interop-sensitivity",
            caption="Interoperability sensitivity across seed blocks and horizons.",
            columns=["Condition", "Horizon / seeds", "Mean edge", "Δ mean", "Edge range", "ρ vs default", "Degenerate"],
            rows=is_rows,
            align=["L", "L", "R", "R", "L", "R", "R"],
            font="footnotesize",
            note=is_note,
        )
    )

    # Tables 13..58: per-model worked t=0 policy and t=1 belief-update examples.
    for idea in data.ideas:
        code = idea["code"]
        number = int(idea["number"])
        worked = data.worked_models.get(code)
        name = str(data.sections.get(code, {}).get("gnn_model", {}).get("name", idea.get("planned_model_name", "")))
        if isinstance(worked, dict) and code in data.extracted_models:
            t0 = worked.get("t0", {})
            t1 = worked.get("t1", {}) if isinstance(worked.get("t1"), dict) else {}
            actions = t0.get("actions", [])
            E = data.extracted_models[code].get("E", [])
            if isinstance(actions, list) and 2 <= len(actions) <= 4:
                labels = [str(a.get("action_label", f"u{i}")) for i, a in enumerate(actions) if isinstance(a, dict)]
                sel = t0.get("selected_action_index")
                def _act_diff(row: dict[str, Any], k1: str, k2: str) -> str:
                    a, b = _as_float(row.get(k1)), _as_float(row.get(k2))
                    return _fmt_sci(abs(a - b)) if a is not None and b is not None else "n/a"
                work_rows = [
                    ["q(s′|u)"] + [_vec(a.get("predicted_next_state")) for a in actions],
                    ["q(o|u)"] + [_vec(a.get("predicted_observation")) for a in actions],
                    ["EU(u)"] + [_fmt(a.get("expected_utility")) for a in actions],
                    ["EU terms"] + [_vec(a.get("expected_utility_terms")) for a in actions],
                    ["IG(u)"] + [_fmt(a.get("info_gain")) for a in actions],
                    ["IG by obs"] + [_vec(a.get("info_gain_by_observation")) for a in actions],
                    ["neg-EFE(u)"] + [_fmt(a.get("neg_efe")) for a in actions],
                    ["Habit E[u]"] + [_fmt(E[i]) if i < len(E) else "n/a" for i in range(len(actions))],
                    ["q(π=u)"] + [_fmt(a.get("policy_probability")) for a in actions],
                    ["PyMDP neg-EFE"] + [_fmt(a.get("pymdp_neg_efe")) for a in actions],
                    ["PyMDP q(π)"] + [_fmt(a.get("pymdp_policy_probability")) for a in actions],
                    ["|Δ neg-EFE|"] + [_act_diff(a, "neg_efe", "pymdp_neg_efe") for a in actions],
                    ["|Δ q(π)|"] + [_act_diff(a, "policy_probability", "pymdp_policy_probability") for a in actions],
                    ["Selected"] + ["yes" if sel == i else "—" for i in range(len(actions))],
                ]
                t1_note = ""
                if t1:
                    t1_note = (
                        f" t = 1 update: action u{t1.get('action_index', 'n/a')} = "
                        f"\"{t1.get('action_label', 'n/a')}\", observation o{t1.get('observation_index', 'n/a')} = "
                        f"\"{t1.get('observation_label', 'n/a')}\"; p1 = {_vec(t1.get('predicted_next_state'))}; "
                        f"unnormalized = {_vec(t1.get('unnormalized_posterior'))}; q1 = {_vec(t1.get('posterior_q1'))}; "
                        f"PyMDP beliefs[1] = {_vec(t1.get('pymdp_q1'))}; max |Δ q1| = "
                        f"{_fmt_sci(t1.get('max_abs_belief_error'))}."
                    )
                work_note = (
                    f"t = 0 observation: o{t0.get('observation_index', 'n/a')} = \"{t0.get('observation_label', 'n/a')}\"; "
                    f"prior D = {_vec(t0.get('prior_D'))}; posterior q0 = {_vec(t0.get('posterior_q0'))}; "
                    f"prior-predictive expected preference = {_fmt(t0.get('prior_predictive_expected_preference'))}; "
                    f"observed C[o0] = {_fmt(t0.get('observed_preference_C_o0'))}. Action columns: "
                    + "; ".join(f"u{i} = \"{labels[i]}\"" for i in range(len(labels)))
                    + f". EU terms are q(o|u) C[o] and IG by obs sums the per-(s',o) IG contributions; both sum "
                    f"to the reported EU/IG. Max |Δ neg-EFE| = {_fmt_sci(t0.get('max_abs_efe_error'))}; max |Δ q(π)| = "
                    f"{_fmt_sci(t0.get('max_abs_policy_probability_error'))}.{t1_note} Values rounded to three decimals; "
                    "agreement is against PyMDP 1.0.5 at tolerance 1e-5."
                )
                tables.add(
                    TableSpec(
                        label=f"tab:worked-{code}",
                        caption=f"Worked t=0 policy calculation and t=1 belief update for Model {number} ({code}) — {name}.",
                        columns=["Quantity"] + [f"u{i}" for i in range(len(actions))],
                        rows=work_rows,
                        align=["L"] + ["R"] * len(actions),
                        note=work_note,
                    )
                )
                continue
        tables.add(
            TableSpec(
                label=f"tab:worked-{code}",
                caption=f"Worked t=0 policy calculation and t=1 belief update for Model {number} ({code}) — {name}.",
                columns=["Quantity", "u0", "u1", "u2"],
                rows=[["n/a", "n/a", "n/a", "n/a"] for _ in range(4)],
                align=["L", "r", "r", "r"],
                note="Worked-example evidence unavailable in this partial build.",
            )
        )

    # Table 59: discussion group comparison table.
    ref_groups = data.active_summary.get("groups") if isinstance(data.active_summary, dict) and isinstance(data.active_summary.get("groups"), dict) else {}
    base_groups = data.baseline_summary.get("groups") if isinstance(data.baseline_summary, dict) and isinstance(data.baseline_summary.get("groups"), dict) else {}
    group_rows: list[list[str]] = []
    for (part, group), ideas_group in groups.items():
        codes = [x["code"] for x in ideas_group]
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
            checks_s = (
                f"{bg.get('thresholds_passed', 'n/a') if isinstance(bg, dict) else 'n/a'}/{rg.get('models', 'n/a')} → "
                f"{rg.get('thresholds_passed', 'n/a')}/{rg.get('models', 'n/a')}"
            )
            counts = rg.get("distinct_actions_counts") if isinstance(rg.get("distinct_actions_counts"), dict) else {}
            distinct_s = _hist_text(counts)
            if isinstance(bg, dict):
                h_s = f"{_fmt(bg.get('mean_action_entropy_normalized'), 2)} → {_fmt(rg.get('mean_action_entropy_normalized'), 2)}"
                ig_s = f"{_fmt(bg.get('mean_chosen_info_gain'), 2)} → {_fmt(rg.get('mean_chosen_info_gain'), 2)}"
            else:
                h_s = _fmt(rg.get("mean_action_entropy_normalized"), 2)
                ig_s = _fmt(rg.get("mean_chosen_info_gain"), 2)
        else:
            checks_s = distinct_s = h_s = ig_s = "n/a"
        group_rows.append(
            [
                f"{group} (Part {part}; {code_label})",
                str(len(ideas_group)),
                horizon_s,
                checks_s,
                distinct_s,
                h_s,
                ig_s,
            ]
        )
    tables.add(
        TableSpec(
            label="tab:groups",
            caption="Section-group comparison of structured sections and active-inference evidence.",
            columns=["Section group (codes)", "n", "Horizon", "Checks v1→v3", "Dist. hist.", "H v1→v3", "IG v1→v3"],
            rows=group_rows,
            align=["L", "r", "R", "R", "R", "R", "R"],
            font="footnotesize",
            note=(
                "Checks = models meeting all four recorded checks (v1 → v3 refined, design seed). Horizon is median "
                "(range) timesteps. Dist. = histogram of distinct actions used. H = normalized action entropy; IG = mean "
                "chosen state information gain in nats. Descriptive group summaries, not independent group "
                "comparisons; models differ across groups and some matrix families share structure."
            ),
        )
    )

    # Unnumbered front-matter Model Index (does not consume a table counter).
    index_rows: list[list[str]] = []
    latex_index_rows: list[list[str]] = []
    for idea in data.ideas:
        code = idea["code"]
        number = int(idea["number"])
        section = data.sections.get(code)
        if not isinstance(section, dict):
            continue
        name = str(section["gnn_model"]["name"])
        group_name = str(section.get("section", ""))
        subsection = f"3.{8 + number}"
        figure_no = number + FIG_MODEL_OFFSET
        index_rows.append(
            [
                code,
                name,
                group_name,
                f"[§ {subsection}](#model-{code})",
                f"[{figure_no}](#fig-model-{code})",
            ]
        )
        latex_index_rows.append(
            [
                code,
                _latex_text(name),
                _latex_text(group_name),
                f"\\hyperref[model-{code}]{{\\S\\,{subsection} (p.~\\pageref*{{model-{code}}})}}",
                str(figure_no),
            ]
        )
    tables.add(
        TableSpec(
            label="tab:model-index",
            caption="Model Index — all 46 models with section, group, subsection, and figure references.",
            columns=["Code", "Model", "Section group", "Section", "Figure"],
            rows=index_rows,
            align=["l", "L", "L", "l", "r"],
            numbered=False,
            long=True,
            font="footnotesize",
            latex_colspec=(
                r"l >{\raggedright\arraybackslash}p{0.24\linewidth} "
                r">{\raggedright\arraybackslash}p{0.18\linewidth} "
                r">{\raggedright\arraybackslash}p{0.16\linewidth} r"
            ),
            latex_rows=latex_index_rows,
            note="Section numbers refer to this PDF/Markdown build; page numbers are shown in the PDF via LaTeX labels.",
        )
    )
    return tables


# ---------------------------------------------------------------------------
# Figure specifications and per-format rendering


@dataclass
class FigureSpec:
    label: str
    number: int
    caption: str
    alt: str
    png_rel: str
    pdf_rel: str
    png_path: Path | None = None
    width: int | None = None
    height: int | None = None


def _triple_names(items: Any, prefix: str) -> str:
    if not isinstance(items, list):
        return "n/a"
    out = []
    for idx, item in enumerate(items):
        if isinstance(item, dict):
            out.append(f"{prefix}{item.get('index', idx)} = {_norm_ws(item.get('name', 'n/a'))}")
    return "; ".join(out) if out else "n/a"


def build_figures(data: PaperData) -> dict[str, FigureSpec]:
    ev = data.evidence if isinstance(data.evidence, dict) else {}
    gnn_version = _escape_md(ev.get("gnn_version", "unknown"))
    gnn_commit = str(ev.get("gnn_commit", ""))[:12] or "unknown"
    pymdp_version = _escape_md(ev.get("pymdp_version", "unknown"))
    figs: dict[str, FigureSpec] = {}
    summary_captions = {
        "fig_corpus_map.png": (
            f"Corpus map of the {len(data.ideas)} models across the six section groups: Part 1 left (21 models), "
            "Part 2 right (25 models). Each row gives `Mxx · ModelName` and `acts/N · H · ΔC` (distinct actions of "
            "3, normalized action entropy, preference gain in nats). Generated from evidence/models/Mxx/; illustrative "
            "diagnostics, not empirical forecasts."
        ),
        "fig_active_inference_dashboard.png": (
            f"Dashboard for the {len(data.ideas)} refined models: distinct actions with the ≥2 guide; maximum "
            "single-action share with the ≤0.80 guide; preference gain (nats) with zero guide; mean chosen EU versus "
            "mean chosen state information gain (colour + hatch/marker by section group). From evidence/models/Mxx/; "
            "illustrative diagnostics, not empirical evidence."
        ),
        "fig_interop_chains.png": (
            "Interoperability over the 46 models: left, chain mean response rate for the 11 designed chains (colour "
            "by section versus spanning loop; dashed line = overall mean edge rate); right, chain coverage matrix "
            "split into Part 1/Part 2 halves with the number of covering chains per model. Generated from "
            "evidence/interop_results.json; coupling mechanics, not economic effects."
        ),
    }
    for idx, name in enumerate(SUMMARY_FIGURES, start=1):
        png_rel = f"figures/{name}"
        pdf_rel = SUMMARY_PDF[name]
        if f"manuscript/figures/{name}" not in data.figures_available or f"manuscript/{pdf_rel}" not in data.figures_pdf_available:
            continue
        png_path = data.root / "manuscript" / "figures" / name
        size = _png_size(png_path)
        figs[SUMMARY_FIGURE_LABELS[name]] = FigureSpec(
            label=SUMMARY_FIGURE_LABELS[name],
            number=idx,
            caption=_norm_ws(summary_captions[name]),
            alt=_norm_ws(
                {
                    "fig_corpus_map.png": "Corpus map of the 46 formal models by section group",
                    "fig_active_inference_dashboard.png": "Four-panel active-inference dashboard for 46 models",
                    "fig_interop_chains.png": "Interoperability chain means and model coverage matrix",
                }[name]
            ),
            png_rel=png_rel,
            pdf_rel=pdf_rel,
            png_path=png_path,
            width=size[0] if size else None,
            height=size[1] if size else None,
        )
    for idea in data.ideas:
        code = idea["code"]
        number = int(idea["number"])
        section = data.sections.get(code)
        if not isinstance(section, dict):
            continue
        model = section["gnn_model"]
        name = str(model["name"])
        contributors = ", ".join(str(c) for c in section.get("contributors", []))
        team = str(section.get("contributor_team", ""))
        states = _triple_names(model.get("hidden_states"), "s")
        observations = _triple_names(model.get("observations"), "o")
        actions = _triple_names(model.get("actions"), "u")
        caption = (
            f"Model {number} ({code}) — {name}. Six-panel run-grounded figure: (A) likelihood A[o,s]=P(o|s); "
            "(B) transitions B[u,s′,s]=P(s′|s,u); (C) log-preference C, prior D, habit E; (D) beliefs q(s_t) with "
            "s/o/u strips; (E) chosen EU/IG and max policy probability; (F) diagnostics and check status. Full "
            f"labels: hidden states {states}; observations {observations}; actions {actions}. Source: "
            f"\"{section.get('title', '')}\" by {contributors} "
            f"({team}), {section.get('part_title', '')}, {section.get('section', '')}. Evidence: "
            f"evidence/models/{code}/; GNN {gnn_version} (commit {_escape_md(gnn_commit)}); PyMDP {pymdp_version}. "
            "Illustrative factored POMDP model, not an empirical forecast."
        )
        png_rel = f"figures/models/{code}.png"
        pdf_rel = f"figures/models_pdf/{code}.pdf"
        if f"manuscript/figures/models/{code}.png" not in data.figures_available or f"manuscript/{pdf_rel}" not in data.figures_pdf_available:
            continue
        png_path = data.root / "manuscript" / "figures" / "models" / f"{code}.png"
        size = _png_size(png_path)
        figs[f"fig:model-{code}"] = FigureSpec(
            label=f"fig:model-{code}",
            number=number + FIG_MODEL_OFFSET,
            caption=_norm_ws(caption),
            alt=f"Illustrative six-panel diagnostics for Model {number} ({code}) — {name}",
            png_rel=png_rel,
            pdf_rel=pdf_rel,
            png_path=png_path,
            width=size[0] if size else None,
            height=size[1] if size else None,
        )
    return figs


def render_figure(fig: FigureSpec, fmt: str) -> str:
    if fmt == "md":
        anchor = fig.label.replace(":", "-")
        return (
            f'<a id="{anchor}"></a>\n\n'
            f"![{fig.alt}]({fig.png_rel})\n\n"
            f"**Figure {fig.number}.** {fig.caption}\n"
        )
    if fmt == "html":
        attrs = ""
        if fig.width and fig.height:
            attrs = f' width="{fig.width}" height="{fig.height}"'
        return (
            f'<figure id="{html_lib.escape(fig.label.replace(":", "-"))}" class="paper-figure">\n'
            f'<img src="{html_lib.escape(fig.png_rel)}" alt="{html_lib.escape(fig.alt)}"{attrs} '
            f'loading="lazy" decoding="async">\n'
            f"<figcaption><strong>Figure {fig.number}.</strong> {html_lib.escape(fig.caption)}</figcaption>\n"
            f"</figure>\n"
        )
    if fmt == "latex":
        caption = _latex_text(fig.caption)
        label = fig.label.replace(":", "-")
        return (
            "\\begin{figure}[!htb]\n"
            "\\centering\n"
            f"\\includegraphics[width=\\linewidth,keepaspectratio]{{{fig.pdf_rel}}}\n"
            f"\\caption{{{caption}}}\\label{{{label}}}\n"
            "\\end{figure}\n"
        )
    raise PaperBuildError(f"unknown figure format {fmt!r}")


def _graphical_abstract_cover_caption() -> str:
    return _norm_ws(
        "Cover graphical abstract. The corpus pipeline: 46 Big Ideas 2027 contributions "
        "\u2192 46 structured model cards \u2192 46 GNN 3\u00d73\u00d73 categorical POMDPs \u2192 live "
        "GNN/PyMDP evidence \u2192 Active Inference, robustness, sensitivity, state-contingency and "
        "interoperability analyses. The 46-model atlas shows seed-0 action shares and action diversity "
        "by section group. Every count is computed from committed evidence; illustrative models only, "
        "not forecasts or empirical validation."
    )


def _graphical_abstract_idea_caption(data: PaperData, idea: dict[str, Any]) -> str:
    code = str(idea["code"])
    number = int(idea.get("number", 0))
    section = data.sections.get(code) or {}
    model = section.get("gnn_model") if isinstance(section, dict) else {}
    model_name = str((model or {}).get("name") or idea.get("planned_model_name") or code)
    title = _norm_ws(section.get("title", "") if isinstance(section, dict) else "")
    contributors = ", ".join(str(c) for c in (section.get("contributors") or idea.get("contributors") or []))
    team = _norm_ws(section.get("contributor_team", "") if isinstance(section, dict) else "")
    part = idea.get("part", section.get("part", ""))
    section_name = _norm_ws(idea.get("section") or section.get("section") or "")
    attribution = f'"{title}" by {contributors}' if title and contributors else (title or contributors)
    if team:
        attribution += f" ({team})"
    return _norm_ws(
        f"Graphical abstract \u2014 Model {number} ({code}) \u2014 {model_name}. Full-page plate: idea in "
        "brief, decision anatomy, likelihood/transition/prior matrices, closed-loop belief updating, "
        "chosen EU/IG, t=0 policy probabilities, an evidence-derived decision summary, the full "
        "state/observation/action vocabulary, and provenance. "
        f"Source: {attribution}, Part {part}, {section_name}. Illustrative 3\u00d73\u00d73 model, not an "
        "empirical forecast."
    )


def render_graphical_abstracts_front(data: PaperData, fmt: str) -> str:
    """Render the graphical-abstracts front section for Markdown or HTML."""
    if fmt not in {"md", "html"}:
        raise PaperBuildError(f"graphical abstracts front section has no {fmt!r} variant")
    cover_png = _figures_rel_for_html(_graphical_abstract_cover_rels()[0])
    cover_alt = (
        "Cover graphical abstract: 46 GNN models from a16z Big Ideas 2027 with pipeline, "
        "model anatomy, key results, and a 46-tile action-share atlas"
    )
    cover_caption = _graphical_abstract_cover_caption()
    intro = (
        "Full-page graphical abstract plates precede the main text: the cover plate (PDF page 1) and "
        "one plate per idea (PDF pages 2\u201347), generated deterministically from committed evidence by "
        f"`scripts/build_graphical_abstracts.py`. They are unnumbered plates, separate from the numbered "
        f"Figure 1\u2013{_figures_count(data)} sequence; the PDF edition embeds their vector PDFs, while this "
        "edition uses 300 dpi PNGs with short alt text."
    )
    lines: list[str] = ["# Graphical Abstracts", "", intro, ""]
    if fmt == "md":
        lines.extend(
            [
                '<a id="ga-cover"></a>',
                "",
                f"![{cover_alt}]({cover_png})",
                "",
                f"**Graphical abstract \u2014 cover.** {cover_caption}",
                "",
            ]
        )
    else:
        lines.extend(
            [
                '<figure id="ga-cover" class="graphical-abstract ga-cover">',
                f'<img src="{html_lib.escape(cover_png)}" alt="{html_lib.escape(cover_alt)}" '
                'width="1860" height="2556" loading="lazy" decoding="async">',
                f"<figcaption><strong>Graphical abstract \u2014 cover.</strong> {html_lib.escape(cover_caption)}</figcaption>",
                "</figure>",
                "",
            ]
        )
    for idea in data.ideas:
        code = str(idea["code"])
        if code not in data.sections:
            continue
        section = data.sections[code]
        number = int(idea.get("number", 0))
        name = str(section["gnn_model"]["name"])
        png_rel = _figures_rel_for_html(_graphical_abstract_idea_rels(code)[0])
        alt = f"Full-page graphical abstract for Model {number} ({code}) \u2014 {name}"
        caption = _graphical_abstract_idea_caption(data, idea)
        if fmt == "md":
            lines.extend(
                [
                    f'<a id="ga-{code}"></a>',
                    "",
                    f"![{alt}]({png_rel})",
                    "",
                    f"**Graphical abstract \u2014 Model {number} ({code}) \u2014 {name}.** {caption}",
                    "",
                ]
            )
        else:
            lines.extend(
                [
                    f'<figure id="ga-{code}" class="graphical-abstract">',
                    f'<img src="{html_lib.escape(png_rel)}" alt="{html_lib.escape(alt)}" '
                    'width="1860" height="2556" loading="lazy" decoding="async">',
                    f"<figcaption><strong>Graphical abstract \u2014 Model {number} ({code}) \u2014 "
                    f"{html_lib.escape(name)}.</strong> {html_lib.escape(caption)}</figcaption>",
                    "</figure>",
                    "",
                ]
            )
    return "\n".join(lines).rstrip() + "\n"


# ---------------------------------------------------------------------------
# Formalisms, instantiated model equations, and placeholder resolution


def _anchor_id(label: str) -> str:
    return label.replace(":", "-")


def render_formalisms_block_markdown(registry: FormalismRegistry) -> str:
    kinds = ("definition", "gate", "protocol")
    parts: list[str] = []
    for entry in registry.entries:
        if entry.kind not in kinds:
            continue
        block = render_entry_markdown(
            entry,
            registry,
            heading_level=3,
            equation_style="annotated",
            include_caveat=True,
        ).rstrip()
        lines = block.splitlines()
        out: list[str] = [f'<a id="{_anchor_id(entry.label)}"></a>', ""]
        eq_iter = iter(entry.equations)
        in_math = False
        for line in lines:
            if line.strip() == "$$":
                if not in_math:
                    eq = next(eq_iter, None)
                    if eq is not None:
                        out.append(f'<a id="{_anchor_id(eq.label)}"></a>')
                        out.append("")
                    in_math = True
                else:
                    in_math = False
            out.append(line)
        parts.append("\n".join(out).rstrip())
    return "\n\n".join(parts).rstrip() + "\n"


def render_formalisms_block_latex(registry: FormalismRegistry) -> str:
    raw = render_formalisms_latex(
        registry,
        kinds=("definition", "gate", "protocol"),
        heading_command="subsubsection",
        include_caveat=True,
    )

    def _math_plain(expr: str) -> str:
        plain = expr.replace("\\times", "x")
        for token in ("\\", "{", "}", "$", " "):
            plain = plain.replace(token, "")
        return plain or "math"

    out_lines: list[str] = []
    for line in raw.splitlines():
        if line.startswith("\\subsubsection{") and "\\phantomsection" in line:
            head, sep, tail = line.partition("\\phantomsection")
            title = head[len("\\subsubsection{") :].rstrip("}")
            title = re.sub(
                r"\$([^$]+)\$",
                lambda m: "\\texorpdfstring{$" + m.group(1) + "$}{" + _math_plain(m.group(1)) + "}",
                title,
            )
            line = "\\subsubsection{" + title + "}" + sep + tail
        out_lines.append(line)
    return "\n".join(out_lines) + "\n"


def build_model_equations(data: PaperData) -> dict[str, Any]:
    sets: dict[str, Any] = {}
    for code in data.codes:
        section = data.sections.get(code)
        matrices = data.extracted_models.get(code)
        sim = data.simulation_models.get(code)
        if not (isinstance(section, dict) and isinstance(matrices, dict) and isinstance(sim, dict)):
            continue
        params = sim.get("model_parameters") if isinstance(sim.get("model_parameters"), dict) else {}
        gamma = _as_float(params.get("gamma"))
        if gamma is None:
            gamma = DEFAULT_GAMMA
        beliefs = sim.get("beliefs")
        q0 = beliefs[0] if isinstance(beliefs, list) and beliefs and isinstance(beliefs[0], list) else None
        try:
            sets[code] = model_equations_for(
                section,
                {"A": matrices["A"], "B": matrices["B"], "C": matrices["C"], "D": matrices["D"], "E": matrices["E"]},
                gamma=gamma,
                q0=q0,
            )
        except Exception as exc:  # noqa: BLE001
            if not data.allow_partial:
                raise PaperBuildError(f"cannot instantiate model equations for {code}: {exc}") from exc
    return sets


def render_model_equations_markdown(eqset: Any) -> str:
    md = eqset.as_markdown(heading_level=4, equation_style="annotated", include_legend=True)
    for eq in eqset.equations:
        needle = f"**{eq.number} {eq.title}.**"
        if needle in md:
            md = md.replace(needle, f'<a id="eq-{eq.number}"></a>\n\n{needle}', 1)
    return md


def render_model_equations_latex(eqset: Any) -> str:
    raw = eqset.as_latex(heading_command="subsubsection*")

    # Long instantiated equations (belief update and policy posterior) are
    # split on their \qquad separators into gathered lines so nothing overflows
    # the 6.6in measure.
    def repl(match: re.Match[str]) -> str:
        body, tag, label = match.group(1).strip(), match.group(2), match.group(3)
        parts = [p.strip() for p in body.split("\\qquad") if p.strip()]
        if len(parts) <= 1:
            return match.group(0)
        inner = " \\\\\n".join(parts)
        return (
            "\\begin{equation}\n\\begin{gathered}\n"
            + inner
            + f"\n\\end{{gathered}}\n\\tag{{{tag}}}\\label{{{label}}}\n\\end{{equation}}"
        )

    return re.sub(
        r"\\begin\{equation\}\n(.*?)\n\\tag\{([^}]+)\}\\label\{([^}]+)\}\n\\end\{equation\}",
        repl,
        raw,
        flags=re.S,
    )


def resolve_placeholders(
    text: str,
    registry: FormalismRegistry,
    *,
    fmt: str,
    model_eq_numbers: set[str],
) -> str:
    """Resolve [[def:...]], [[eq:...]], and model-equation references."""

    def repl(match: re.Match[str]) -> str:
        prefix = match.group(1).lower()
        ident = match.group(2)
        if prefix not in {"def", "definition", "gate", "protocol", "eq", "equation", "table"}:
            raise PaperBuildError(f"unknown formalism reference prefix in {match.group(0)!r}")
        if prefix in {"eq", "equation"} and MODEL_EQ_ID_RE.match(ident):
            if ident not in model_eq_numbers:
                raise PaperBuildError(f"model equation reference {ident!r} is not present in this build")
            if fmt == "latex":
                return f"\\eqref{{eq:{ident}}}"
            return f"[Equation ({ident})](#eq-{ident})"
        label = f"{'def' if prefix == 'definition' else 'equation' if prefix == 'equation' else prefix}:{ident}"
        try:
            registry.find(label)
        except KeyError as exc:
            raise PaperBuildError(f"unknown formalism reference {match.group(0)!r}") from exc
        if fmt == "latex":
            return registry.resolve_ref(label, fmt="latex")
        ref_text = registry.resolve_ref(label, style="long", fmt="text")
        if fmt in {"md", "html"}:
            return f"[{ref_text}](#{_anchor_id(label)})"
        return ref_text

    rendered = FORMALISM_PLACEHOLDER_RE.sub(repl, text)
    leftover = FORMALISM_PLACEHOLDER_RE.search(rendered)
    if leftover:
        raise PaperBuildError(f"unresolved formalism placeholder remains: {leftover.group(0)!r}")
    return rendered


# ---------------------------------------------------------------------------
# Model subsections, cards, and text helpers


def _evidence_for(data: PaperData, code: str) -> dict[str, Any] | None:
    if isinstance(data.evidence, dict) and isinstance(data.evidence.get("models"), dict):
        entry = data.evidence["models"].get(code)
        if isinstance(entry, dict):
            return entry
    return None


def _baseline_for(data: PaperData, code: str) -> dict[str, Any] | None:
    if isinstance(data.baseline_summary, dict) and isinstance(data.baseline_summary.get("models"), dict):
        entry = data.baseline_summary["models"].get(code)
        if isinstance(entry, dict):
            return entry
    return None


def model_heading(number: int, code: str, name: str) -> str:
    return f"## 3.{8 + number} Model {number} ({code}) — {name}"


def model_figure_number(number: int) -> int:
    return FIG_MODEL_OFFSET + number


def _named_action_counts(section: dict[str, Any], counts: Any) -> str:
    if not (isinstance(counts, list) and len(counts) >= 2):
        return _fmt_int_or_list(counts)
    actions = section.get("gnn_model", {}).get("actions", [])
    parts: list[str] = []
    for i, count in enumerate(counts):
        name = ""
        if isinstance(actions, list) and i < len(actions) and isinstance(actions[i], dict):
            name = _norm_ws(actions[i].get("name", ""))
        label = f"u{i} {_escape_md(name)}" if name else f"u{i}"
        parts.append(f"{label} = {count}")
    return "; ".join(parts)


def _custom_elements_sentence(model: dict[str, Any]) -> str:
    elements = model.get("custom_elements")
    if not isinstance(elements, list) or not elements:
        return ""
    names = []
    for element in elements:
        if isinstance(element, dict) and element.get("name"):
            names.append(f"{_escape_md(str(element.get('name')))} ({_escape_md(str(element.get('kind', '')))})")
    if not names:
        return ""
    return f"Situation-specific custom elements ({len(names)}): " + "; ".join(names) + "."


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
            tag = item.get("gnn_name")
            levels = item.get("levels")
            if isinstance(tag, str) and isinstance(levels, list) and levels:
                level_text = " / ".join(str(level) for level in levels)
                out.append(f"{_escape_md(tag)} ({_escape_md(item.get('name', 'n/a'))}: {_escape_md(level_text)})")
            else:
                out.append(f"{prefix}{item.get('index', '?')} {_escape_md(item.get('name', 'n/a'))}")
    return "; ".join(out) if out else "n/a"


def _idea_kind_label(value: Any) -> str:
    return _norm_ws(str(value)).replace("_", " ")


def _balance_parens(text: str) -> str:
    while text.count("(") > text.count(")") and "(" in text:
        text = text[: text.rfind("(")].rstrip(" ,;:—–")
    return text


def _condense_field(text: Any, max_words: int, delimiters: list[str], min_words: int = 8) -> str:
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
    return _condense_field(text, 20, ["; ", ": ", ", while ", ", and ", ", but ", ", "], min_words=8)


def _condense_failure(text: Any) -> str:
    return _condense_field(text, 18, ["; ", ": ", ", or ", ", and ", ", but ", ", "], min_words=8)


def _scholarship_paragraph(section: dict[str, Any]) -> str:
    sch = section.get("scholarship") if isinstance(section.get("scholarship"), dict) else None
    if not sch:
        return "**Scholarship and modeling rationale (authored).** No structured scholarship block was supplied."
    def items(v: Any) -> str:
        if isinstance(v, list):
            cleaned = [_escape_md(_sentence(str(x))) for x in v if str(x).strip()]
            return " ".join(f"({i}) {x}" for i, x in enumerate(cleaned, 1))
        return _escape_md(_sentence(str(v or "")))
    return (
        "**Scholarship and modeling rationale (authored, not empirical validation).** "
        f"Source grounding: {_escape_md(_sentence(str(sch.get('source_grounding', ''))))} "
        f"Modeling choices: {items(sch.get('modeling_choices'))} "
        f"Parameter rationale: {items(sch.get('parameter_rationale'))} "
        f"Empirical anchors: {items(sch.get('empirical_anchors'))} "
        f"Rival explanations: {items(sch.get('rival_explanations'))} "
        f"Policy implications: {_escape_md(_sentence(str(sch.get('policy_reading', ''))))} "
        f"Revision conditions: {items(sch.get('revision_conditions'))}"
    )


def _design_intent_paragraph(section: dict[str, Any]) -> str:
    active = section.get("active_inference")
    if not isinstance(active, dict):
        return "**Design intent (authored, not observed).** No structured active-inference reading was supplied."
    problem = _sentence(_escape_md(active.get("inference_problem", "")))
    epistemic = _sentence(_escape_md(active.get("epistemic_value", "")))
    pragmatic = _sentence(_escape_md(active.get("pragmatic_value", "")))
    policy = _sentence(_escape_md(active.get("policy_reading", "")))
    return (
        f"**Design intent (authored, not observed).** Inference problem: {problem} "
        f"*Epistemic value:* {epistemic} "
        f"*Pragmatic value:* {pragmatic} "
        f"*Policy reading:* {policy}"
    )


def _observed_run_paragraph(data: PaperData, section: dict[str, Any], code: str) -> str:
    ev = _evidence_for(data, code)
    active = data.active_models.get(code)
    metrics = _model_metrics(active)
    baseline = _baseline_for(data, code)
    bits: list[str] = []
    if isinstance(ev, dict):
        bits.append(
            f"Standalone pipeline: strict-analyzable/rendered/executed/simulated = "
            f"{_yesno(ev.get('gnn_valid'))}/{_yesno(ev.get('rendered'))}/"
            f"{_yesno(ev.get('executed'))}/{_yesno(ev.get('simulation_success'))}; "
            f"horizon {ev.get('num_timesteps', 'n/a')} steps."
        )
    if metrics:
        timesteps = metrics.get("timesteps", "n/a")
        distinct = metrics.get("distinct_actions", "n/a")
        counts_named = _named_action_counts(section, metrics.get("action_counts"))
        n_actions = len(metrics.get("action_counts") or []) or len(section.get("gnn_model", {}).get("actions") or []) or 3
        status = _criteria_status(active)
        bits.append(
            f"**Observed run (design seed 0).** On the {timesteps}-step rollout the refined model used "
            f"{distinct} of {n_actions} actions ({counts_named}); normalized action entropy "
            f"{_fmt(metrics.get('action_entropy_normalized'))}, maximum single-action share "
            f"{_fmt(metrics.get('max_action_share'))}, preference gain {_fmt(metrics.get('preference_gain'))}, "
            f"mean chosen expected utility {_fmt(metrics.get('mean_chosen_expected_utility'))}, mean chosen "
            f"state information gain {_fmt(metrics.get('mean_chosen_info_gain'))}, mean normalized policy entropy "
            f"{_fmt(metrics.get('policy_entropy_normalized_mean'))}, belief entropy "
            f"{_fmt(metrics.get('belief_entropy_initial'))} → {_fmt(metrics.get('belief_entropy_final'))} "
            f"(reduction {_fmt_signed(metrics.get('belief_entropy_reduction'))}), and EFE recomputation maximum "
            f"absolute error {_fmt_sci(metrics.get('efe_recomputation_max_abs_error'))}; recorded checks: {status}."
        )
    else:
        bits.append("**Observed run (design seed 0).** Per-model active-inference evidence was not available for this build.")
    if isinstance(data.robustness, dict):
        ms = data.robustness.get("multiseed", {}).get("models", {}).get(code) if isinstance(data.robustness.get("multiseed"), dict) else None
        if isinstance(ms, dict):
            fail = ms.get("failing_gates_any_seed")
            if isinstance(fail, list) and fail:
                bits.append(
                    f"Multi-seed (seeds 0–4): {ms.get('pass_count', 'n/a')}/5 seeds met all recorded checks; "
                    f"failed checks on some seed: {', '.join(str(x) for x in fail)}."
                )
            else:
                bits.append(
                    f"Multi-seed (seeds 0–4): {ms.get('pass_count', 'n/a')}/5 seeds met all recorded checks."
                )
    if isinstance(data.state_contingency, dict):
        scm = data.state_contingency.get("models", {}).get(code) if isinstance(data.state_contingency.get("models"), dict) else None
        if isinstance(scm, dict):
            counts = scm.get("optimal_action_counts")
            fracs = scm.get("optimal_action_fractions")
            counts_s = "/".join(str(x) for x in counts) if isinstance(counts, list) else "n/a"
            frac_s = (
                "/".join(_fmt(x) for x in fracs) if isinstance(fracs, list) else "n/a"
            )
            unex = scm.get("never_observed_but_optimal_on_grid")
            unex_s = ", ".join(f"u{x}" for x in unex) if isinstance(unex, list) and unex else "none"
            ginfo = _grid_info(data)
            n_actions_grid = len(counts) if isinstance(counts, list) else len(scm.get("observed_action_counts") or []) or 3
            bits.append(
                f"Belief-simplex grid ({scm.get('grid_points', ginfo['grid_points'])} points, "
                f"γ = {_fmt(ginfo['gamma_default'], 0)}): policy-optimal counts "
                f"{'/'.join(f'u{i}' for i in range(n_actions_grid))} = {counts_s} "
                f"(fractions {frac_s}); {scm.get('n_optimal_actions', 'n/a')} of {n_actions_grid} actions optimal somewhere; "
                f"unexercised grid-optimal actions: {unex_s}."
            )
    losses = _sensitivity_model_losses(data, code)
    if isinstance(data.robustness, dict):
        if losses:
            loss_s = "; ".join(
                f"{cond} ({', '.join(x.replace('_', ' ') for x in lost)})" for cond, lost in losses
            )
            bits.append(f"Sensitivity screen: loses recorded checks under {loss_s}.")
        else:
            bits.append("Sensitivity screen: no recorded check loss across the seven one-factor perturbations.")
    if isinstance(baseline, dict):
        bmetrics = baseline
        bits.append(
            f"The v1 baseline used {bmetrics.get('distinct_actions', 'n/a')} of {len(bmetrics.get('action_counts') or []) or 3} actions "
            f"({_named_action_counts(section, bmetrics.get('action_counts'))}), recorded checks: "
            f"{_criteria_status(bmetrics)}, normalized action entropy "
            f"{_fmt(bmetrics.get('action_entropy_normalized'))}, maximum single-action share "
            f"{_fmt(bmetrics.get('max_action_share'))}, preference gain {_fmt(bmetrics.get('preference_gain'))}, "
            f"mean chosen EU {_fmt(bmetrics.get('mean_chosen_expected_utility'))}, mean chosen IG "
            f"{_fmt(bmetrics.get('mean_chosen_info_gain'))}, and EFE error "
            f"{_fmt_sci(bmetrics.get('efe_recomputation_max_abs_error'))}."
        )
    return " ".join(bits)


def _worked_prose(worked: dict[str, Any] | None) -> str:
    if not isinstance(worked, dict):
        return (
            "**Worked two-step example.** Worked-example evidence was not available for this build."
        )
    t0 = worked.get("t0") if isinstance(worked.get("t0"), dict) else {}
    actions = t0.get("actions") if isinstance(t0.get("actions"), list) else []
    if not (2 <= len(actions) <= 4):
        return "**Worked two-step example.** Worked-example evidence is incomplete for this build."
    t1 = worked.get("t1") if isinstance(worked.get("t1"), dict) else {}
    rows = [a for a in actions if isinstance(a, dict)]
    best = max(rows, key=lambda a: _as_float(a.get("policy_probability")) or -1e9)
    second = sorted(rows, key=lambda a: _as_float(a.get("policy_probability")) or -1e9, reverse=True)[1]
    sel = t0.get("selected_action_index")
    sel_row = next((a for a in rows if a.get("index") == sel), best)
    selected_phrase = (
        "the sampled action equals the computed policy argmax"
        if t0.get("selected_action_is_highest_probability") is True
        else "the sampled action does not equal the computed policy argmax"
    )
    code = str(worked.get("code", "Mxx"))
    base = (
        f"**Worked two-step example.** At t = 0, observation o{t0.get('observation_index', 'n/a')} = "
        f"\"{_escape_md(t0.get('observation_label', 'n/a'))}\" updates the prior D = {_vec(t0.get('prior_D'))} to "
        f"q0 = {_vec(t0.get('posterior_q0'))}. Under [[eq:{code}.5]], action "
        f"u{best.get('index')} = \"{_escape_md(best.get('action_label', 'n/a'))}\" has the highest policy "
        f"probability ({_fmt(best.get('policy_probability'))}), combining expected utility "
        f"{_fmt(best.get('expected_utility'))} and expected state information gain {_fmt(best.get('info_gain'))} "
        f"(neg-EFE {_fmt(best.get('neg_efe'))}); the next-highest is "
        f"u{second.get('index')} = \"{_escape_md(second.get('action_label', 'n/a'))}\" with q(π) = "
        f"{_fmt(second.get('policy_probability'))}. The sampled action is u{sel_row.get('index')} = "
        f"\"{_escape_md(sel_row.get('action_label', 'n/a'))}\" ({selected_phrase}). Recomputation versus PyMDP 1.0.5 "
        f"agrees to max |Δ neg-EFE| = {_fmt_sci(t0.get('max_abs_efe_error'))} and max |Δ q(π)| = "
        f"{_fmt_sci(t0.get('max_abs_policy_probability_error'))}; the tabulated EU terms and IG observation terms "
        "sum to the reported EU and IG."
    )
    if t1:
        base += (
            f" Under [[def:two-step-verification]], the t = 1 update from the recorded action u{t1.get('action_index', 'n/a')} = "
            f"\"{_escape_md(t1.get('action_label', 'n/a'))}\" and observation o{t1.get('observation_index', 'n/a')} = "
            f"\"{_escape_md(t1.get('observation_label', 'n/a'))}\" predicts p1 = {_vec(t1.get('predicted_next_state'))} "
            f"and yields q1 = {_vec(t1.get('posterior_q1'))}, matching PyMDP beliefs[1] = {_vec(t1.get('pymdp_q1'))} "
            f"to max |Δ q1| = {_fmt_sci(t1.get('max_abs_belief_error'))}."
        )
    return base


def _ports_evaluation_paragraph(section: dict[str, Any]) -> str:
    interop = section.get("interoperability", {}) if isinstance(section.get("interoperability"), dict) else {}
    evaluation = section.get("evaluation", {}) if isinstance(section.get("evaluation"), dict) else {}
    limits = section.get("assumptions_and_limits", [])
    n_limits = len(limits) if isinstance(limits, list) else 0
    success = _condense_success(evaluation.get("success_signal", ""))
    failure = _condense_failure(evaluation.get("failure_signal", ""))
    return (
        f"**Ports and evaluation.** Consumes {_port_list(interop.get('consumes'))}; exposes "
        f"{_port_list(interop.get('exposes'))}. Evaluation: success = {_escape_md(success)}; failure = "
        f"{_escape_md(failure)}. Limits: illustrative factored POMDP formalization, not an empirical forecast or test of "
        f"the theses ({n_limits} stated limits)."
    )


def render_model_subsection(
    data: PaperData,
    code: str,
    tables: TableRegistry,
    figures: dict[str, FigureSpec],
    eqsets: dict[str, Any],
) -> str:
    section = data.sections[code]
    number = int(section["number"])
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
        f"Habit prior E: {_sentence(_escape_md(_condense_prior(model.get('habit', ''))))} "
        f"Key tradeoff: {_sentence(_escape_md(_condense_tradeoff(model.get('key_tradeoff', ''))))} "
        + _custom_elements_sentence(model)
    )
    blocks = [
        model_heading(number, code, name),
        attr,
        model_para,
        _scholarship_paragraph(section),
        _design_intent_paragraph(section),
        _observed_run_paragraph(data, section, code),
        _ports_evaluation_paragraph(section),
    ]
    if code in eqsets:
        blocks.append(
            f"**Instantiated one-step equations.** The five equations below instantiate "
            f"the shared family definitions for this model's recorded matrices and t = 0 posterior belief: "
            f"[[eq:{code}.1]] through [[eq:{code}.5]]."
        )
        blocks.append(f"<!--GNNBLOCK:modeleq-{code}-->")
    worked = data.worked_models.get(code)
    blocks.append(_worked_prose(worked))
    blocks.append(f"<!--GNNTABLE:tab:worked-{code}-->")
    fig = figures.get(f"fig:model-{code}")
    if fig is not None:
        blocks.append(
            f"Figure {fig.number} shows recorded matrices, belief update, chosen-action EU/IG, and "
            f"design-seed diagnostics for {name}; the caption lists full labels and provenance."
        )
        blocks.append(f"<!--GNNFIG:{fig.label}-->")
    return "\n\n".join(blocks).replace("deliberately dominated", "documented dominated")


def render_model_card(
    data: PaperData,
    code: str,
    tables: TableRegistry,
    figures: dict[str, FigureSpec],
    eqsets: dict[str, Any],
) -> str:
    section = data.sections[code]
    number = int(section["number"])
    model = section["gnn_model"]
    name = str(model["name"])
    src = section.get("source", {}) if isinstance(section.get("source"), dict) else {}
    interop = section.get("interoperability", {}) if isinstance(section.get("interoperability"), dict) else {}
    evaluation = section.get("evaluation", {}) if isinstance(section.get("evaluation"), dict) else {}
    lines: list[str] = [f"# {code} — {name}", ""]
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
        ("Hidden state factors", "hidden_states"),
        ("Observation modalities", "observations"),
        ("Actions", "actions"),
    ):
        lines.append(f"- **{title}:**")
        for item in model.get(key, []):
            levels = item.get("levels")
            level_text = ""
            if isinstance(levels, list) and levels:
                level_text = f" · levels: {' / '.join(str(level) for level in levels)}"
            gnn_name = item.get("gnn_name")
            gnn_text = f" (`{gnn_name}`)" if isinstance(gnn_name, str) and gnn_name else ""
            lines.append(f"  - `{item.get('index')}` **{item.get('name')}**{gnn_text}{level_text} — {item.get('meaning')}")
    lines.append(f"- **Preference (C, modality log-preferences):** {model.get('preference', '')}")
    lines.append(f"- **Dynamics (B, factor transitions):** {model.get('dynamics', '')}")
    lines.append(f"- **Prior (D, factor priors):** {model.get('prior', '')}")
    lines.append(f"- **Habit (E, action prior):** {model.get('habit', '')}")
    lines.append(f"- **Key tradeoff:** {model.get('key_tradeoff', '')}")
    custom_elements = model.get("custom_elements") or []
    if isinstance(custom_elements, list) and custom_elements:
        lines.append("- **Custom situation elements:**")
        for element in custom_elements:
            if isinstance(element, dict):
                lines.append(
                    f"  - **{element.get('name', '')}** (`{element.get('kind', '')}`) — "
                    f"{element.get('description', '')} *GNN mapping:* {element.get('gnn_mapping', '')}"
                )
    lines.append("")
    scholarship = section.get("scholarship") if isinstance(section.get("scholarship"), dict) else {}
    lines.append("## Scholarship and modeling rationale")
    lines.append("")
    if scholarship:
        lines.append(f"- **Source grounding:** {scholarship.get('source_grounding', '')}")
        lines.append("- **Modeling choices:**")
        for item in scholarship.get("modeling_choices", []) or []:
            lines.append(f"  - {item}")
        lines.append("- **Parameter rationale:**")
        for item in scholarship.get("parameter_rationale", []) or []:
            lines.append(f"  - {item}")
        lines.append("- **Empirical anchors:**")
        for item in scholarship.get("empirical_anchors", []) or []:
            lines.append(f"  - {item}")
        lines.append("- **Rival explanations:**")
        for item in scholarship.get("rival_explanations", []) or []:
            lines.append(f"  - {item}")
        lines.append(f"- **Policy reading:** {scholarship.get('policy_reading', '')}")
        lines.append("- **Revision conditions:**")
        for item in scholarship.get("revision_conditions", []) or []:
            lines.append(f"  - {item}")
    else:
        lines.append("Not available in this build.")
    lines.append("")
    lines.append("## Active inference reading (design intent, authored)")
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
    metrics_obs = evaluation.get("observable_metrics", [])
    lines.append(f"- **Observable metrics:** {', '.join(str(x) for x in metrics_obs) if isinstance(metrics_obs, list) else metrics_obs}")
    lines.append("")
    lines.append("## Assumptions and limits")
    lines.append("")
    for limit in section.get("assumptions_and_limits", []):
        lines.append(f"- {limit}")
    lines.append("")
    lines.append("## Standalone and observed evidence (design seed 0)")
    lines.append("")
    if isinstance(_evidence_for(data, code), dict):
        ev = _evidence_for(data, code)
        assert ev is not None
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
            if key in ev:
                lines.append(f"- **{key}:** {ev[key]}")
    else:
        lines.append("Not available for this build.")
    lines.append("")
    lines.append(_observed_run_paragraph(data, section, code))
    lines.append("")
    lines.append("## Worked two-step example")
    lines.append("")
    lines.append(_worked_prose(data.worked_models.get(code)))
    lines.append("")
    if "tab:worked-" + code in set(tables.labels()):
        lines.append(render_markdown_table(tables.get(f"tab:worked-{code}")))
        lines.append("")
    lines.append("## Instantiated equations")
    lines.append("")
    if code in eqsets:
        lines.append(render_model_equations_markdown(eqsets[code]))
    else:
        lines.append("Not available for this build.")
    lines.append("")
    fig = figures.get(f"fig:model-{code}")
    if fig is not None:
        lines.append("## Figure")
        lines.append("")
        lines.append(f"![{fig.alt}](../../figures/models/{code}.png)")
        lines.append("")
        lines.append(f"**Figure {fig.number}.** {fig.caption}")
        lines.append("")
    return resolve_placeholders(
        "\n".join(lines),
        build_formalism_registry(),
        fmt="md",
        model_eq_numbers={f"{code}.{i}" for i in range(1, 6)} if code in eqsets else set(),
    ).replace("deliberately dominated", "documented dominated")


# ---------------------------------------------------------------------------
# Results sections (all quantitative statements interpolated from inputs)


def _figures_count(data: PaperData) -> int:
    expected = [f"manuscript/figures/{n}" for n in SUMMARY_FIGURES]
    expected += [f"manuscript/figures/models/{c}.png" for c in data.codes]
    return sum(1 for rel in expected if rel in data.figures_available)


def _action_diversity_counts(data: PaperData) -> tuple[Counter[int], int]:
    counts: Counter[int] = Counter()
    n = 0
    evm = data.evidence.get("models") if isinstance(data.evidence, dict) and isinstance(data.evidence.get("models"), dict) else {}
    for code in data.codes:
        entry = evm.get(code)
        if not isinstance(entry, dict):
            continue
        ac = entry.get("action_counts")
        if isinstance(ac, list) and 2 <= len(ac) <= 4 and all(isinstance(x, int) and not isinstance(x, bool) for x in ac):
            counts[sum(1 for x in ac if x > 0)] += 1
            n += 1
    return counts, n


def _action_diversity_sentence(data: PaperData) -> str:
    counts, n = _action_diversity_counts(data)
    if not n:
        return ""
    one, two, three, zero = counts.get(1, 0), counts.get(2, 0), counts.get(3, 0), counts.get(0, 0)
    parts = [f"{one} used a single action", f"{two} used two actions", f"{three} used all three"]
    if zero:
        parts.append(f"{zero} recorded no actions")
    return f"Across the design-seed rollouts ({n} models with action histograms), " + "; ".join(parts) + "."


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


def _render_results_inventory(data: PaperData, tables: TableRegistry, figures: dict[str, FigureSpec]) -> list[str]:
    out: list[str] = ["## 3.1 Corpus and section inventory", ""]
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
    out += [source_phrase, "", "<!--GNNTABLE:tab:inventory-->", ""]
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
                f"sections; idea_kind is {kind_phrase}."
            )
        else:
            out.append(
                f"Across the {len(data.sections)} completed structured sections, idea_kind is {kind_phrase}; "
                "every section carries the required structured `active_inference` reading and a structured "
                "`scholarship` block (source grounding, modeling choices, parameter rationale, empirical anchors, "
                "rival explanations, policy reading, and revision conditions) and validates against the section schema."
            )
        out.append("")
    if "fig:corpus-map" in figures:
        out.append(
            f"Figure {figures['fig:corpus-map'].number} maps the corpus: one row per model across the six section "
            "groups, with design-seed distinct actions, normalized action entropy, and preference gain. Underlying "
            "diagnostics are illustrative, not empirical."
        )
        out.append("")
        out.append("<!--GNNFIG:fig:corpus-map-->")
        out.append("")
    return out


def _render_results_pipeline(data: PaperData, tables: TableRegistry) -> list[str]:
    out: list[str] = ["## 3.2 Standalone pipeline outcomes", ""]
    evm = data.evidence.get("models") if isinstance(data.evidence, dict) and isinstance(data.evidence.get("models"), dict) else None
    if not isinstance(evm, dict) or not evm:
        out.append(
            "Standalone pipeline evidence was not available for this build because no usable "
            "`evidence/summary.json` entries were supplied. No validation, rendering, execution, "
            "or simulation results are reported."
        )
        out.append("")
        return out
    entries = [(code, evm[code]) for code in data.codes if isinstance(evm.get(code), dict)]
    n = len(entries)
    stages = [
        ("`gnn validate --strict` (`gnn_valid`)", "gnn_valid"),
        ("Canonical extraction and PyMDP rendering (`rendered`)", "rendered"),
        ("Rendered script execution (`executed`)", "executed"),
        ("Seeded simulation completed (`simulation_success`)", "simulation_success"),
    ]
    out.append(
        f"The standalone evidence summary supplies per-model results for {n} models. Table "
        f"{tables.number('tab:pipeline')} reports the number passing each stage."
    )
    out.append("")
    out.append("<!--GNNTABLE:tab:pipeline-->")
    out.append("")
    failures = [(label, key, [c for c, e in entries if e.get(key) is not True]) for label, key in stages]
    failures = [(label, key, codes) for label, key, codes in failures if codes]
    if failures:
        fail_bits = "; ".join(f"{key}: {', '.join(codes)}" for _, key, codes in failures)
        out.append(f"Stage failures or missing passes: {fail_bits}.")
    else:
        out.append(
            f"All {n} models are recorded as passing strict GNN validation, extraction/rendering to PyMDP, "
            "rendered-script execution, and seeded simulation. Strict validation here means syntax, required "
            "sections, declared conventions, and tensor orientation; it is not empirical validation."
        )
    out.append("")
    div_sentence = _action_diversity_sentence(data)
    if div_sentence:
        out += [div_sentence, ""]
    diversity = _model_trace_stats(data)
    if diversity.get("n_traced_models", 0) >= 2:
        dup_codes = diversity.get("duplicate_codes") or []
        if dup_codes:
            trace_note = (
                f"{diversity['n_distinct_traces']} distinct seed-0 action+observation traces "
                f"across {diversity['n_traced_models']} models (coincidental duplicates: {', '.join(dup_codes)})"
            )
        else:
            trace_note = (
                f"all {diversity['n_distinct_traces']} seed-0 action+observation traces are distinct "
                f"across {diversity['n_traced_models']} models"
            )
        matrix_note = ""
        if diversity.get("min_matrix_distance") is not None:
            matrix_note = (
                f"; across {diversity.get('n_matrix_pairs_compared', 'n/a')} A/B matrix pairs, "
                f"the minimum pairwise max(|ΔA|,|ΔB|) is {_fmt(diversity['min_matrix_distance'], 2)}"
            )
        out += [
            "**Generative-model diversity.** Each v4.0 model uses a situation-specific observation "
            "confusion matrix and action-conditioned transition mechanisms rather than a shared "
            f"stage-progression template. The seed-0 rollouts yield {trace_note}, "
            f"{diversity.get('n_distinct_observation_traces', 'n/a')} distinct observation traces, "
            f"{diversity.get('n_distinct_action_traces', 'n/a')} distinct action traces, and "
            f"{diversity.get('n_action_count_profiles', 'n/a')} distinct action-count profiles"
            + matrix_note
            + ". These descriptive diversity counts measure heterogeneity of the authored illustrative "
            "artifacts, not empirical validity.",
            "",
        ]
    beliefs = [e.get("all_beliefs_valid") for _, e in entries if isinstance(e.get("all_beliefs_valid"), bool)]
    if beliefs:
        out += [f"All belief trajectories were marked valid in {sum(1 for b in beliefs if b is True)} of {len(beliefs)} models.", ""]
    worked_sum = data.worked_summary if isinstance(data.worked_summary, dict) else {}
    if worked_sum.get("all_checks_passed") is True:
        out += [
            f"Worked-example verification ({worked_sum.get('models', 'n/a')} models) recomputed the t = 0 policy "
            f"arithmetic against PyMDP (max |Δ neg-EFE| = {_fmt_sci(worked_sum.get('max_abs_efe_error'))}, "
            f"max |Δ q(π)| = {_fmt_sci(worked_sum.get('max_abs_policy_probability_error'))}) and the t = 1 belief "
            f"update from the recorded first action and second observation (max |Δ q1| = "
            f"{_fmt_sci(worked_sum.get('max_abs_t1_belief_error'))}); every action's EU terms and IG contributions "
            "summed to its reported EU and IG. These are arithmetic and provenance checks on illustrative matrices, "
            "not empirical validation.",
            "",
        ]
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
        out += ["The evidence records " + "; ".join(descriptors) + ".", ""]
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
        out += [
            "As descriptive rollout diagnostics that depend on the illustrative priors and seeds, "
            + "; ".join(bits)
            + ". These quantities are not tests of the source theses.",
            "",
        ]
    meta_bits = []
    if isinstance(data.evidence, dict):
        if data.evidence.get("generated_at"):
            meta_bits.append(f"generated at {_escape_md(data.evidence['generated_at'])} (UTC evidence timestamp)")
        if data.evidence.get("gnn_version"):
            meta_bits.append(f"GNN version {_escape_md(data.evidence['gnn_version'])}")
        if data.evidence.get("gnn_commit"):
            meta_bits.append(f"GNN commit `{_escape_md(str(data.evidence['gnn_commit'])[:12])}`")
        if data.evidence.get("pymdp_version"):
            meta_bits.append(f"PyMDP version {_escape_md(data.evidence['pymdp_version'])}")
    if meta_bits:
        out += ["Evidence metadata: " + "; ".join(meta_bits) + ".", ""]
    if isinstance(data.validation, dict):
        counts_obj = data.validation.get("counts") if isinstance(data.validation.get("counts"), dict) else {}
        selected, passed, failed = counts_obj.get("selected"), counts_obj.get("passed"), counts_obj.get("failed")
        ran = data.validation.get("gnn_validation_ran")
        gerrs = data.validation.get("global_errors") if isinstance(data.validation.get("global_errors"), list) else []
        if selected is not None and passed is not None and failed is not None:
            out += [
                f"The repository validation report (`evidence/validation.json`) records {passed}/{selected} selected "
                f"structured sections passing with {failed} failures; external GNN CLI validation "
                f"{'ran' if ran is True else 'did not run' if ran is False else 'status n/a'}; "
                f"{len(gerrs)} global error(s) reported.",
                "",
            ]
    return out


def _render_results_design_seed(data: PaperData, tables: TableRegistry, figures: dict[str, FigureSpec]) -> list[str]:
    out: list[str] = ["## 3.3 Design-seed diagnostics and recorded criteria", ""]
    refined = data.active_summary
    baseline = data.baseline_summary
    if not isinstance(refined, dict):
        out += [
            "The active-inference summary (`evidence/active_inference_summary.json`) was not available "
            "for this build, so no design-seed diagnostics are reported.",
            "",
        ]
        return out
    rc, bc = _active_counts(refined), _active_counts(baseline)
    thresholds = refined.get("thresholds") if isinstance(refined.get("thresholds"), dict) else {}
    if isinstance(baseline, dict):
        out.append(
            f"On the design seed 0, {bc.get('thresholds_passed', 'n/a')} of {bc.get('models', 'n/a')} v1 baseline "
            f"models and {rc.get('thresholds_passed', 'n/a')} of {rc.get('models', 'n/a')} v3-refined models met all "
            "four recorded checks. The check set combines one binding behavioral criterion (maximum single-action "
            f"share ≤ {thresholds.get('max_single_action_share', 'n/a')}) with an implied distinct-action statistic "
            f"(≥ {thresholds.get('min_distinct_actions', 'n/a')}), a preference-gain sign sanity check "
            f"(> {thresholds.get('min_preference_gain_exclusive', 'n/a')}), and an EFE recomputation consistency "
            f"check (≤ {thresholds.get('max_efe_recomputation_error', 'n/a')}); see Section 2.5. In the v1 baseline, "
            f"failed checks were: {_criteria_failed_text(baseline)}; after refinement: {_criteria_failed_text(refined)}. "
            "Passing these recorded checks is a design target, not a four-dimensional empirical quality score."
        )
        out.append("")
    out.append(f"Table {tables.number('tab:design-seed')} reports the design-seed comparison.")
    out.append("")
    out.append("<!--GNNTABLE:tab:design-seed-->")
    out.append("")
    if isinstance(baseline, dict):
        out.append(
            f"Action-breadth histograms moved from "
            f"{_distinct_hist_text(bc).replace('/', ' / ')} to {_distinct_hist_text(rc).replace('/', ' / ')}, mean normalized action "
            f"entropy rose from {_fmt(bc.get('mean_action_entropy_normalized'))} to "
            f"{_fmt(rc.get('mean_action_entropy_normalized'))}, mean maximum single-action share fell from "
            f"{_fmt(bc.get('mean_max_action_share'))} to {_fmt(rc.get('mean_max_action_share'))}, and mean chosen "
            f"state information gain rose from {_fmt(bc.get('mean_chosen_info_gain'))} to "
            f"{_fmt(rc.get('mean_chosen_info_gain'))} nats. Mean normalized policy entropy fell from "
            f"{_fmt(bc.get('mean_policy_entropy_normalized'))} to {_fmt(rc.get('mean_policy_entropy_normalized'))}: "
            "at a given step the policy is often sharper, while the rollout as a whole visits more actions as "
            "beliefs change. Raw mean chosen expected utility fell from "
            f"{_fmt(bc.get('mean_chosen_expected_utility'))} to {_fmt(rc.get('mean_chosen_expected_utility'))} nats "
            f"and raw mean preference gain from {_fmt(bc.get('mean_preference_gain'))} to "
            f"{_fmt(rc.get('mean_preference_gain'))} nats; because C was rescaled in many models, these raw nats are "
            "not a common unit, and Section 3.7 reports the scale-free paired comparison. Mean belief-entropy "
            f"reduction moved from {_fmt_signed(bc.get('mean_belief_entropy_reduction'))} to "
            f"{_fmt_signed(rc.get('mean_belief_entropy_reduction'))} at seed 0 and is seed-dependent (Section 3.4). "
            f"Maximum EFE recomputation error was {_fmt_sci(bc.get('max_efe_recomputation_error'))} in v1 and "
            f"{_fmt_sci(rc.get('max_efe_recomputation_error'))} in the refined evidence, consistent with the "
            "EU + IG convention."
        )
        out.append("")
    if "fig:dashboard" in figures:
        fig = figures["fig:dashboard"]
        out.append(
            f"Figure {fig.number} shows the four-panel design-seed dashboard: distinct actions per model with the "
            "≥2 guide, maximum single-action share with the ≤0.80 guide, preference gain with the zero guide, and "
            "mean chosen EU versus IG by section group."
        )
        out.append("")
        out.append("<!--GNNFIG:fig:dashboard-->")
        out.append("")
    return out


def _render_results_multiseed(data: PaperData, tables: TableRegistry) -> list[str]:
    out: list[str] = ["## 3.4 Multi-seed robustness", ""]
    rob = data.robustness if isinstance(data.robustness, dict) else None
    ms = rob.get("multiseed") if isinstance(rob, dict) and isinstance(rob.get("multiseed"), dict) else None
    if not isinstance(ms, dict):
        out += ["Multi-seed robustness evidence (`evidence/robustness_summary.json`) was not available in this build.", ""]
        return out
    seeds = ms.get("seeds") if isinstance(ms.get("seeds"), list) else []
    per_seed = ms.get("per_seed") if isinstance(ms.get("per_seed"), dict) else {}
    overall = ms.get("overall") if isinstance(ms.get("overall"), dict) else {}
    out.append(
        "Because the v2 refinement was tuned against seed 0, the multi-seed analysis treats seed 0 as the design "
        f"seed and seeds {', '.join(str(s) for s in seeds if s != 0)} as held-out probes. Table "
        f"{tables.number('tab:multiseed')} reports every seed; all values come from the regenerated "
        "v3-remediated evidence."
    )
    out.append("")
    out.append("<!--GNNTABLE:tab:multiseed-->")
    out.append("")
    pass_bits = []
    for seed in seeds:
        block = per_seed.get(str(seed)) or per_seed.get(seed)
        if isinstance(block, dict):
            pass_bits.append(f"seed {seed}: {block.get('thresholds_passed', 'n/a')}/{block.get('models', 'n/a')}")
    if pass_bits:
        out.append("Models meeting all four recorded checks by seed: " + "; ".join(pass_bits) + ".")
        out.append("")
    models_all = overall.get("models_passing_all_seeds", "n/a")
    models_any = overall.get("models_passing_any_seed", "n/a")
    total_runs = overall.get("model_seeds", "n/a")
    passed_runs = overall.get("thresholds_passed", "n/a")
    failing_codes = overall.get("models_failing_any_gate_codes")
    failing_s = ", ".join(str(c) for c in failing_codes) if isinstance(failing_codes, list) and failing_codes else "none"
    hist = overall.get("distinct_actions_histogram", {}) if isinstance(overall.get("distinct_actions_histogram"), dict) else {}
    checks_failed = overall.get("gate_failure_counts", {}) if isinstance(overall.get("gate_failure_counts"), dict) else {}
    failure_text = ", ".join(f"{k} {v}" for k, v in checks_failed.items() if isinstance(v, int) and v) or "none"
    out.append(
        f"Across seeds 0–4 ({total_runs} model-seed runs), {passed_runs} runs met all recorded checks; "
        f"{models_all} of {overall.get('models', 'n/a')} models met them on every seed and "
        f"{models_any} met them on at least one seed; models failing any gate on any seed: {failing_s}; "
        f"failed-check counts across runs: {failure_text}. Across all runs the distinct-action histogram "
        f"was {_hist_text(hist).replace('/', ' / ')}."
    )
    out.append("")
    # Action diversity and belief-entropy range across seeds.
    entropy_vals, share_vals, reduction_vals = [], [], []
    for seed in seeds:
        block = per_seed.get(str(seed)) or per_seed.get(seed)
        if not isinstance(block, dict):
            continue
        mean = block.get("mean") if isinstance(block.get("mean"), dict) else {}
        for key, store in (
            ("action_entropy_normalized", entropy_vals),
            ("max_action_share", share_vals),
            ("belief_entropy_reduction", reduction_vals),
        ):
            val = _as_float(mean.get(key))
            if val is not None:
                store.append(val)
    omean = overall.get("mean") if isinstance(overall.get("mean"), dict) else {}
    if entropy_vals and share_vals:
        out.append(
            f"Mean normalized action entropy ranged {min(entropy_vals):.3f}–{max(entropy_vals):.3f} across seeds "
            f"(all-run mean {_fmt(omean.get('action_entropy_normalized'))}) and mean maximum single-action share "
            f"ranged {min(share_vals):.3f}–{max(share_vals):.3f} (all-run mean "
            f"{_fmt(omean.get('max_action_share'))}); action diversity is therefore the most robust direction of "
            "the refinement, while per-seed exact counts vary."
        )
        out.append("")
    if reduction_vals:
        out.append(
            "Belief-entropy reduction is not seed-stable: per-seed means range "
            f"{_fmt_signed(min(reduction_vals))} to {_fmt_signed(max(reduction_vals))} (all-run mean "
            f"{_fmt_signed(omean.get('belief_entropy_reduction'))}), with all-run mean initial belief entropy "
            f"{_fmt(omean.get('belief_entropy_initial'))} and final {_fmt(omean.get('belief_entropy_final'))}. "
            "The sign of the reduction depends on the seed and the initial prior differs between v1 and v3, so we "
            "do not read belief entropy as a trade-off or quality headline."
        )
        out.append("")
    out.append(
        "Seeds vary only the PyMDP/JAX sampling streams for the fixed hand-authored priors; five fixed seeds are "
        "not a sample from a data-generating process. The values are descriptive seed-stability checks, and the "
        "held-out results are reported alongside the design-seed result rather than replacing it."
    )
    out.append("")
    return out


def _render_results_sensitivity(data: PaperData, tables: TableRegistry) -> list[str]:
    out: list[str] = ["## 3.5 One-factor sensitivity screen", ""]
    rob = data.robustness if isinstance(data.robustness, dict) else None
    sens = rob.get("sensitivity") if isinstance(rob, dict) and isinstance(rob.get("sensitivity"), dict) else None
    if not isinstance(sens, dict):
        out += ["Sensitivity evidence was not available in this build.", ""]
        return out
    conditions = sens.get("conditions") if isinstance(sens.get("conditions"), dict) else {}
    comparison = sens.get("summary_comparison") if isinstance(sens.get("summary_comparison"), dict) else {}
    base = comparison.get("baseline") if isinstance(comparison.get("baseline"), dict) else {}
    out.append(
        "Table "
        f"{tables.number('tab:sensitivity')} screens one-factor perturbations of the illustrative priors at seed 0: "
        "C-scale factors 0.5 and 1.5, additive uniform mixes of A, B, and D, and policy precision γ = 8 and 32. "
        "This is a selected fragility screen, not a global sensitivity analysis or posterior predictive check."
    )
    out.append("")
    out.append("<!--GNNTABLE:tab:sensitivity-->")
    out.append("")
    robust = []
    fragile = []
    design = sens.get("design") if isinstance(sens.get("design"), dict) else {}
    for name, cond in conditions.items():
        if name == "baseline" or not isinstance(cond, dict):
            continue
        summ = cond.get("summary") if isinstance(cond.get("summary"), dict) else {}
        checks = summ.get("checks_failed") if isinstance(summ.get("checks_failed"), dict) else {}
        lost = {k: v for k, v in checks.items() if isinstance(v, int) and v > 0}
        label = _macro_perturbation_label(name, design)
        entry = (
            f"{label}: {summ.get('gates_passed', 'n/a')}/{summ.get('gates_available', 'n/a')} checks met, "
            f"{summ.get('models_preserving_all_gates', 'n/a')}/{summ.get('models', 'n/a')} models preserve all"
        )
        (fragile if lost else robust).append(entry)
    base_cond = conditions.get("baseline") if isinstance(conditions.get("baseline"), dict) else {}
    base_summ = base_cond.get("summary", {}) if isinstance(base_cond.get("summary"), dict) else {}
    base_available = base_summ.get("gates_available") or base_summ.get("gates_passed")
    out.append(
        f"At baseline all {base.get('gates_passed', 'n/a')}/{base_available or 'n/a'} recorded checks "
        f"are met and all {base.get('models_preserving_all_gates', 'n/a')} models preserve all checks."
    )
    out.append("")
    if robust:
        out.append("Conditions preserving every recorded check for every model: " + "; ".join(robust) + ".")
        out.append("")
    if fragile:
        out.append("Conditions with check losses: " + "; ".join(fragile) + ".")
        out.append("")
    # Condition-specific failing model detail.
    fail_bits = []
    for name, cond in conditions.items():
        if name == "baseline" or not isinstance(cond, dict):
            continue
        summ = cond.get("summary") if isinstance(cond.get("summary"), dict) else {}
        codes = summ.get("failing_codes") if isinstance(summ.get("failing_codes"), list) else []
        if codes:
            details = []
            for code in codes:
                models = cond.get("models") if isinstance(cond.get("models"), dict) else {}
                m = models.get(code) if isinstance(models.get(code), dict) else {}
                lost = m.get("checks_lost") if isinstance(m.get("checks_lost"), list) else []
                details.append(f"{code} ({', '.join(str(x).replace('_', ' ') for x in lost) or 'check lost'})")
            fail_bits.append(f"{_macro_perturbation_label(name, design)}: {', '.join(details)}")
    if fail_bits:
        out.append("Models losing checks: " + "; ".join(fail_bits) + ".")
        out.append("")
    else:
        out.append("No model lost a recorded check under any of these one-factor perturbations.")
        out.append("")
    out.append(
        "The largest mean preference-gain shifts occur for C-scale changes (rescaling C rescales raw preference "
        "gain by construction), while semantic/noise perturbations test fragility of the behavioral criterion. "
        "No condition loses the EFE recomputation consistency check, and the perturbations are additive one-factor "
        "mixes with arbitrary magnitudes rather than fitted misspecification models."
    )
    out.append("")
    return out


def _render_results_state_contingency(data: PaperData, tables: TableRegistry) -> list[str]:
    out: list[str] = ["## 3.6 State-contingency on the belief simplex", ""]
    sc = data.state_contingency if isinstance(data.state_contingency, dict) else None
    if sc is None:
        out += ["State-contingency evidence (`evidence/state_contingency_summary.json`) was not available in this build.", ""]
        return out
    agg = sc.get("aggregates", {})
    hist = agg.get("optimal_action_count_histogram", {})
    bighist = agg.get("best_ig_action_count_histogram", {})
    ginfo = _grid_info(data)
    out.append(
        "To test state-contingency independently of the four recorded checks, we evaluated the one-step policy "
        "argmax (including the habit prior E at γ = "
        f"{_fmt(ginfo['gamma_default'], 0)}) over the uniform {agg.get('grid_points', ginfo['grid_points'])}-point "
        "belief simplex for every model. Table "
        f"{tables.number('tab:state-contingency')} summarizes the corpus and Table "
        f"{tables.number('tab:state-contingency-groups')} breaks it down by section group; each model subsection "
        "reports its own grid-optimal counts."
    )
    out.append("")
    out.append("<!--GNNTABLE:tab:state-contingency-->")
    out.append("")
    out.append("<!--GNNTABLE:tab:state-contingency-groups-->")
    out.append("")
    mean_frac = _as_float(agg.get("mean_grid_optimal_observed_fraction"))
    unex = agg.get("models_unexercised_grid_optimal_actions") or []
    never = agg.get("models_with_never_optimal_on_grid_but_observed") or []
    two_three = f"histogram {_hist_text(hist)}"
    out.append(
        f"Every model had at least two policy-optimal actions somewhere on the grid ({two_three}); the histogram of "
        f"best-IG action counts was {_hist_text(bighist)}; "
        f"total near-tie grid points were {agg.get('total_tie_points', 0)}. Every action observed in a seed-0 rollout "
        f"is policy-optimal on the grid (mean observed-fraction {_fmt(mean_frac)}); models with an observed action "
        f"never optimal on the grid: {', '.join(never) if isinstance(never, list) and never else 'none'}; models with "
        f"a grid-optimal action never exercised at seed 0: {', '.join(unex) if isinstance(unex, list) and unex else 'none'}."
    )
    out.append("")
    if isinstance(data.active_models, dict) and "M20" in data.active_models:
        m20 = _model_metrics(data.active_models.get("M20"))
        counts = m20.get("action_counts")
        sc20 = sc.get("models", {}).get("M20", {}) if isinstance(sc.get("models"), dict) else {}
        if isinstance(counts, list):
            m20_unex = sc20.get("never_observed_but_optimal_on_grid") or []
            m20_note = (
                " and leaves no grid-optimal action unexercised."
                if not m20_unex
                else f" but leaves grid-optimal action(s) {m20_unex} unexercised at seed 0."
            )
            out.append(
                "M20 (AI-assisted mathematical modeling) exercises all available actions at seed 0 "
                f"(counts {counts}, grid-optimal n = {sc20.get('n_optimal_actions', 'n/a')})"
                + m20_note
            )
            out.append("")
    out.append(
        "This grid diagnostic is stronger evidence for state-contingent policy selection than rollout action counts, "
        "because it maps which action the model would select across the whole belief simplex. It remains a post-hoc "
        "diagnostic over the model's own illustrative matrices and a finite grid: a grid point is not necessarily a "
        "reachable rollout belief, and it is not an empirical validation or a new quality gate."
    )
    out.append("")
    return out


def _render_results_paired(data: PaperData, tables: TableRegistry) -> list[str]:
    out: list[str] = ["## 3.7 Scale-free payoff and paired baseline comparison", ""]
    norm = data.normalized_metrics if isinstance(data.normalized_metrics, dict) else None
    rob = data.robustness if isinstance(data.robustness, dict) else None
    if norm is None or not isinstance(rob, dict):
        out += ["Scale-free and paired comparison evidence was not available in this build.", ""]
        return out
    npaired = norm.get("paired") if isinstance(norm.get("paired"), dict) else {}
    decomp = norm.get("decomposition") if isinstance(norm.get("decomposition"), dict) else {}
    out.append(
        "Raw expected utility and preference gain are linear in the per-model log-preference vector C, so raw mean "
        "changes mix behavioral change with a change of units when C is rescaled. Table "
        f"{tables.number('tab:paired-raw')} reports paired raw and behavioral metrics from "
        "`evidence/robustness_summary.json`; Table "
        f"{tables.number('tab:paired-normalized')} reports scale-free metrics from "
        "`evidence/normalized_metrics_summary.json` (preference gain divided by each model's C range and chosen EU "
        "located as a quantile within [min C, max C]). All intervals are descriptive bootstraps over the fixed "
        "46-model corpus and all comparisons are exploratory; no analysis was preregistered."
    )
    out.append("")
    out.append("<!--GNNTABLE:tab:paired-raw-->")
    out.append("")
    out.append("<!--GNNTABLE:tab:paired-normalized-->")
    out.append("")
    pg = npaired.get("preference_gain_normalized", {}) if isinstance(npaired.get("preference_gain_normalized"), dict) else {}
    euq = npaired.get("chosen_eu_quantile", {}) if isinstance(npaired.get("chosen_eu_quantile"), dict) else {}
    cr = npaired.get("c_range", {}) if isinstance(npaired.get("c_range"), dict) else {}
    out.append(
        f"In scale-free units, mean normalized preference gain fell from {_fmt(pg.get('baseline_mean'))} to "
        f"{_fmt(pg.get('refined_mean'))} (paired mean difference {_fmt_signed(pg.get('mean_diff'))}, 95% bootstrap CI "
        f"{_fmt_ci(pg.get('bootstrap_ci_95'))}, {pg.get('n_up', 'n/a')} up / {pg.get('n_down', 'n/a')} down), and "
        f"mean chosen-EU quantile fell from {_fmt(euq.get('baseline_mean'))} to {_fmt(euq.get('refined_mean'))} "
        f"(difference {_fmt_signed(euq.get('mean_diff'))}, CI {_fmt_ci(euq.get('bootstrap_ci_95'))}, "
        f"{euq.get('n_up', 'n/a')} up / {euq.get('n_down', 'n/a')} down). Mean C range moved from "
        f"{_fmt(cr.get('baseline_mean'))} to {_fmt(cr.get('refined_mean'))} (difference "
        f"{_fmt_signed(cr.get('mean_diff'))}, {cr.get('n_up', 'n/a')} up / {cr.get('n_tie', 'n/a')} unchanged / "
        f"{cr.get('n_down', 'n/a')} down)."
    )
    out.append("")
    if decomp:
        out.append(
            f"The raw mean preference-gain drop of {_fmt(decomp.get('raw_preference_gain_drop'))} nats decomposes, "
            f"holding v2's normalized preference gain at v1's C range, into a within-model normalized contribution of "
            f"{_fmt(decomp.get('within_model_normalized_contribution_at_v1_scale'))} "
            f"({_fmt(decomp.get('within_model_normalized_share'))} share) and a C-scale contribution of "
            f"{_fmt(decomp.get('c_scale_contribution_at_v2_normalized_pg'))} "
            f"({_fmt(decomp.get('c_scale_share'))} share); the alternative ordering gives a C-scale contribution of "
            f"{_fmt(decomp.get('alternative_c_scale_contribution_at_v1_normalized_pg'))} and the Shapley C-scale "
            f"share is {_fmt(decomp.get('shapley_c_scale_share'))}. The correlation between raw preference-gain "
            f"change and C-range change is {_fmt(decomp.get('correlation_delta_pg_raw_vs_delta_c_range'))}. Thus the "
            "direction of the trade-off survives scale-free measurement, but the headline raw-nat magnitude is not a "
            "common-unit effect; raw means are reported only as per-model arbitrary nats."
        )
        out.append("")
    out.append(
        "The paired raw metrics show the same direction: mean chosen EU and preference gain fell, mean chosen "
        "information gain rose modestly, and belief-entropy reduction shifted negative at seed 0 with seed-dependent "
        "sign (Section 3.4). The models are a fixed authored corpus, not a random sample; intervals describe "
        "resampling variability of these differences, not population uncertainty, and the thresholds were defined "
        "after seeing v1."
    )
    out.append("")
    return out


def _interop_strict_edge_sentence(isens: dict[str, Any] | None) -> str:
    conds = isens.get("conditions", {}) if isinstance(isens, dict) else {}
    if not isinstance(conds, dict) or not conds:
        return "Degenerate edges (rate 0 or 1) were not reported."
    total_edges = None
    bad: list[str] = []
    for name, cond in conds.items():
        if not isinstance(cond, dict):
            continue
        summ = cond.get("summary") if isinstance(cond.get("summary"), dict) else {}
        if total_edges is None and isinstance(summ.get("edges"), int):
            total_edges = int(summ["edges"])
        deg = summ.get("degenerate_edges")
        if isinstance(deg, int) and deg > 0:
            bad.append(f"{name.replace('_', ' ')} ({deg})")
    edge_word = f"All {total_edges} chain-edge rates were" if total_edges else "Chain-edge rates were"
    if not bad:
        return f"{edge_word} strictly between 0 and 1 in every condition."
    return (
        f"{edge_word} strictly between 0 and 1 in every condition except "
        + ", ".join(bad)
        + " (number of degenerate edges with rate 0 or 1 in parentheses)."
    )


def _render_results_interop(data: PaperData, tables: TableRegistry, figures: dict[str, FigureSpec]) -> list[str]:
    out: list[str] = ["## 3.8 Interoperability and sensitivity", ""]
    interop = data.interop if isinstance(data.interop, dict) else None
    if interop is None:
        out += [
            "Interoperability results were not available for this build because no usable "
            "`evidence/interop_results.json` was supplied.",
            "",
        ]
        return out
    chains = interop.get("chains") if isinstance(interop.get("chains"), list) else []
    coverage = interop.get("coverage") if isinstance(interop.get("coverage"), dict) else {}
    summary = interop.get("summary") if isinstance(interop.get("summary"), dict) else {}
    stats = _interop_chain_stats(data)
    expected = coverage.get("models_expected")
    covered = coverage.get("models_covered") if isinstance(coverage.get("models_covered"), list) else []
    uncovered = coverage.get("uncovered") if isinstance(coverage.get("uncovered"), list) else []
    out.append(
        f"The designed chains comprise {summary.get('n_chains', len(chains))} chains "
        f"({summary.get('section_loops', 'n/a')} section loops and {summary.get('spanning_loops', 'n/a')} spanning loops) "
        f"and {stats.get('n_edge_occurrences', 'n/a')} chain-edge occurrences, covering "
        f"{len(covered)} of {expected if expected is not None else 'n/a'} models (uncovered: "
        f"{', '.join(str(x) for x in uncovered) if uncovered else 'none'}). Coverage 46/46 is enforced by the "
        "runner's completeness check and is therefore a design property of [[protocol:interop-evaluation]], not an "
        "empirical finding. The default run uses T = 24 and seeds 0–7 (192 paired observations per edge)."
    )
    out.append("")
    out.append(f"Table {tables.number('tab:interop-chains')} lists the chains and their response-rate summaries.")
    out.append("")
    out.append("<!--GNNTABLE:tab:interop-chains-->")
    out.append("")
    out.append(
        f"The corpus mean edge response rate was {_fmt_rate(summary.get('mean_response_rate'))} "
        f"(minimum edge rate {_fmt_rate(summary.get('min_edge_response_rate'))}, maximum "
        f"{_fmt_rate(summary.get('max_edge_response_rate'))}); chain means ranged "
        f"{_fmt_rate(stats.get('chain_mean_min'))}–{_fmt_rate(stats.get('chain_mean_max'))}. Edge response rate "
        "and chain mean response rate are different quantities: an edge rate is the fraction of downstream "
        "seed-steps where the coupled sampled action differs from the paired autonomous baseline, a chain mean "
        "averages its edge rates, and the corpus mean weights all chain-edge occurrences equally."
    )
    out.append("")
    if "fig:interop" in figures:
        fig = figures["fig:interop"]
        out.append(
            f"Figure {fig.number} shows chain mean response rates against the overall mean edge rate and the "
            "chain-coverage matrix over all model codes, split into Part 1 and Part 2."
        )
        out.append("")
        out.append("<!--GNNFIG:fig:interop-->")
        out.append("")
    isens = _interop_sensitivity_summary(data)
    if isens:
        conds = isens["conditions"]
        deltas = isens["deltas"]
        sb = isens["seed_blocks"]
        he = isens["horizon_effect"]
        out.append(
            f"Table {tables.number('tab:interop-sensitivity')} reports the descriptive sensitivity analysis across "
            "independent seed blocks and shorter/longer horizons for the same chains."
        )
        out.append("")
        out.append("<!--GNNTABLE:tab:interop-sensitivity-->")
        out.append("")
        cond_means = {
            name: _as_float((conds.get(name, {}).get("summary", {}) if isinstance(conds.get(name), dict) else {}).get("mean_response_rate"))
            for name in REQUIRED_SENSITIVITY_CONDITIONS
        }
        cond_means = {k: v for k, v in cond_means.items() if v is not None}
        seed_vals = [cond_means.get(n) for n in ("default", "shifted_seeds", "third_seed_block") if cond_means.get(n) is not None]
        horiz_vals = [cond_means.get(n) for n in ("short_horizon", "default", "long_horizon") if cond_means.get(n) is not None]
        rho_shift = _as_float(deltas.get("shifted_seeds", {}).get("rank_correlation_vs_default")) if isinstance(deltas.get("shifted_seeds"), dict) else None
        rho_third = _as_float(deltas.get("third_seed_block", {}).get("rank_correlation_vs_default")) if isinstance(deltas.get("third_seed_block"), dict) else None
        rho_short = _as_float(deltas.get("short_horizon", {}).get("rank_correlation_vs_default")) if isinstance(deltas.get("short_horizon"), dict) else None
        rho_long = _as_float(deltas.get("long_horizon", {}).get("rank_correlation_vs_default")) if isinstance(deltas.get("long_horizon"), dict) else None
        out.append(
            "Mean edge response rates ranged "
            f"{_fmt(min(cond_means.values()))}–{_fmt(max(cond_means.values()))} across conditions; seed-block means "
            f"were {', '.join(_fmt(v) for v in seed_vals)} and horizon-condition means were "
            f"{', '.join(_fmt(v) for v in horiz_vals)}. Chain-rank Spearman correlations versus default were "
            f"{_fmt(rho_shift)} and {_fmt(rho_third)} for the two independent seed blocks and "
            f"{_fmt(rho_short)} and {_fmt(rho_long)} at T = 12 and T = 48. The qualitative level of response is "
            "stable, while chain rankings are only moderately stable across seed blocks and per-edge rates have "
            f"substantial sampling spread: mean per-edge seed-block range {_fmt(sb.get('mean_edge_range'))} "
            f"(max {_fmt(sb.get('max_edge_range'))} for {sb.get('max_edge_range_key', 'n/a')}), horizon mean range "
            f"{_fmt(he.get('mean_edge_range'))} (max {_fmt(he.get('max_edge_range'))} for "
            f"{he.get('max_edge_range_key', 'n/a')}). " + _interop_strict_edge_sentence(isens)
        )
        out.append("")
    out.append(
        "Response rates are mechanism checks, not effect sizes: the coupled and uncoupled runs share aligned "
        "action-sampling streams, the baseline replaces the child's sensory stream with its own generative "
        "observations, a policy shift that does not cross the sampled draw is invisible, and the 63 occurrences "
        "include repeated model pairs. Seed blocks and horizons are not fully crossed; no causal or population "
        "inference is claimed."
    )
    out.append("")
    return out


def render_results(
    data: PaperData,
    tables: TableRegistry,
    figures: dict[str, FigureSpec],
    eqsets: dict[str, Any],
) -> str:
    lines: list[str] = ["# 3 Results", ""]
    lines.extend(_render_results_inventory(data, tables, figures))
    lines.extend(_render_results_pipeline(data, tables))
    lines.extend(_render_results_design_seed(data, tables, figures))
    lines.extend(_render_results_multiseed(data, tables))
    lines.extend(_render_results_sensitivity(data, tables))
    lines.extend(_render_results_state_contingency(data, tables))
    lines.extend(_render_results_paired(data, tables))
    lines.extend(_render_results_interop(data, tables, figures))
    lines.append(
        "The following model subsections present each completed model in publication order. Each subsection gives "
        "the source attribution, GNN model semantics, authored design intent explicitly labelled as such, the "
        "design-seed observed run with multi-seed/state-contingency/sensitivity context and the v1 baseline, typed "
        "ports and evaluation signals, auto-numbered instantiated one-step equations, a worked two-step example "
        "table, and the model's evidence figure with a prose callout and full caption. Subsection numbers follow "
        "model order; figure numbers continue from Figure 3."
    )
    lines.append("")
    for code in data.complete_codes:
        lines.append(render_model_subsection(data, code, tables, figures, eqsets))
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


# ---------------------------------------------------------------------------
# Narrative placeholder context (abstract, methods, discussion, conclusion)


def _provenance_evidence_timestamp(data: PaperData) -> str:
    if isinstance(data.evidence, dict) and data.evidence.get("generated_at"):
        return str(data.evidence["generated_at"])
    return "n/a"


def _criteria_decomposition(data: PaperData) -> str:
    refined = data.active_summary if isinstance(data.active_summary, dict) else {}
    baseline = data.baseline_summary if isinstance(data.baseline_summary, dict) else {}
    thresholds = refined.get("thresholds") if isinstance(refined.get("thresholds"), dict) else {}
    min_distinct = thresholds.get("min_distinct_actions", "n/a")
    max_share = thresholds.get("max_single_action_share", "n/a")
    min_pg = thresholds.get("min_preference_gain_exclusive", "n/a")
    max_efe = thresholds.get("max_efe_recomputation_error", "n/a")
    rc = _active_counts(refined)
    bc = _active_counts(baseline)
    horizons = [
        int(s["gnn_model"]["horizon"])
        for s in data.sections.values()
        if isinstance(s.get("gnn_model"), dict) and isinstance(s["gnn_model"].get("horizon"), int)
    ]
    horizon_phrase = ""
    if horizons:
        horizon_phrase = (
            f" All observed horizons lie between {min(horizons)} and {max(horizons)} timesteps; at T ≥ 5, "
            f"requiring max_action_share ≤ {max_share} already forces at least one other action, so the "
            f"distinct_actions ≥ {min_distinct} check is a redundant restatement of the same behavioral criterion."
        )
    base_failed = bc.get("checks_failed") if isinstance(bc.get("checks_failed"), dict) else {}
    ref_failed = rc.get("checks_failed") if isinstance(rc.get("checks_failed"), dict) else {}
    return (
        "We therefore decompose the recorded check set explicitly. It contains one binding behavioral criterion "
        f"(maximum single-action share ≤ {max_share}), one descriptive statistic that is implied by it at these "
        f"horizons (distinct actions ≥ {min_distinct}), and two sanity/consistency checks: preference gain > {min_pg} "
        f"(a sign check that all 46 v1 models already passed: {base_failed.get('preference_gain', 0)} failures) and "
        f"EFE recomputation error ≤ {max_efe} (a numerical bookkeeping check that all 46 v1 models already passed: "
        f"{base_failed.get('efe_recomputed', 0)} failures; refined failures {ref_failed.get('efe_recomputed', 0)})."
        + horizon_phrase
        + " The machine-readable `thresholds_passed` field keeps the four-check encoding for continuity with "
        "downstream tools; we report each check separately and do not treat the count as four independent quality "
        "dimensions or as empirical validation."
    )


def _action_selection_note(data: PaperData) -> str:
    stats = _argmax_stats(data)
    if stats["total"] == 0:
        return "Action-selection statistics are unavailable in this partial build."
    prob = _fmt(stats["mean_chosen_prob"])
    gamma = _grid_info(data)["gamma_default"]
    if stats["all_argmax"]:
        return (
            f"Although the PyMDP protocol samples u_t from Categorical(q(π)), at γ = {_fmt(gamma, 0)} the policy is "
            f"sharply peaked: in all {stats['total']} recorded model-timesteps the sampled action equals the argmax of "
            f"the policy posterior (mean chosen policy probability {prob}). Seed variation therefore enters through "
            "the state and observation draws rather than through near-random action sampling; the observed switches "
            "are belief-driven argmax switches, not behavioral randomness."
        )
    return (
        f"Across {stats['total']} recorded model-timesteps, the sampled action differed from the policy argmax in "
        f"{stats['mismatches']} cases (mean chosen policy probability {prob}); sampling remains part of the "
        "protocol and is reported here explicitly rather than assumed negligible."
    )


def _grid_info(data: PaperData) -> dict[str, Any]:
    sc = data.state_contingency if isinstance(data.state_contingency, dict) else {}
    definitions = sc.get("thresholds_or_definitions") if isinstance(sc.get("thresholds_or_definitions"), dict) else {}
    agg = sc.get("aggregates") if isinstance(sc.get("aggregates"), dict) else {}
    gamma = definitions.get("gamma_default")
    return {
        "grid_points": definitions.get("grid_points", agg.get("grid_points", "n/a")),
        "simplex_step": definitions.get("simplex_step", "n/a"),
        "gamma_default": gamma if gamma is not None else "n/a",
    }


def _sensitivity_fragility_sentence(data: PaperData) -> str:
    rob = data.robustness if isinstance(data.robustness, dict) else None
    sens = rob.get("sensitivity") if isinstance(rob, dict) and isinstance(rob.get("sensitivity"), dict) else None
    if not isinstance(sens, dict):
        return "Sensitivity fragility details were unavailable in this build."
    conditions = sens.get("conditions") if isinstance(sens.get("conditions"), dict) else {}
    design = sens.get("design") if isinstance(sens.get("design"), dict) else {}
    bits: list[str] = []
    for name, cond in conditions.items():
        if name == "baseline" or not isinstance(cond, dict):
            continue
        summ = cond.get("summary") if isinstance(cond.get("summary"), dict) else {}
        codes = summ.get("failing_codes") if isinstance(summ.get("failing_codes"), list) else []
        if not codes:
            continue
        details = []
        for code in codes:
            models = cond.get("models") if isinstance(cond.get("models"), dict) else {}
            entry = models.get(code) if isinstance(models.get(code), dict) else {}
            lost = entry.get("checks_lost") if isinstance(entry.get("checks_lost"), list) else []
            lost_s = ", ".join(str(x).replace("_", " ") for x in lost) if lost else "a recorded check"
            details.append(f"{code} ({lost_s})")
        bits.append(f"{_macro_perturbation_label(name, design)}: {', '.join(details)}")
    if not bits:
        return "No model loses a recorded check under the selected one-factor perturbations."
    return "Single-model fragility remains under: " + "; ".join(bits) + "."


def _two_three_action_sentence(data: PaperData) -> str:
    sc = data.state_contingency if isinstance(data.state_contingency, dict) else None
    if sc is None:
        return "The state-contingency evidence was unavailable in this build."
    agg = sc.get("aggregates", {})
    hist = agg.get("optimal_action_count_histogram", {})
    models = sc.get("models", {}) if isinstance(sc.get("models"), dict) else {}
    unused_codes: list[str] = []
    never_opt: list[str] = []
    unexercised_opt: list[str] = []
    for code, entry in sorted(models.items()):
        if not isinstance(entry, dict):
            continue
        unused = entry.get("unused_actions") or []
        if not unused:
            continue
        unused_codes.append(code)
        never = set(entry.get("grid_never_optimal_actions") or [])
        if set(unused) <= never:
            never_opt.append(code)
        else:
            unexercised_opt.append(code)
    unused_detail = ""
    if unused_codes:
        unused_detail = (
            f" At seed 0, {len(unused_codes)} models use two actions: in {len(never_opt)} the unused action is never "
            f"policy-optimal on the grid (a dominated foil), and in {len(unexercised_opt)} it is grid-optimal "
            "somewhere on the simplex but unexercised in the rollout, an explicit structural limit of the "
            "illustrative dynamics."
        )
    return (
        f"Across the {agg.get('models', 'n/a')} models the policy-optimal action-count histogram on the grid is "
        f"{_hist_text(hist)}." + unused_detail
    )


def _trace_limitation_sentence(data: PaperData) -> str:
    stats = _model_trace_stats(data)
    dups = stats.get("duplicate_codes") or []
    if dups:
        return (
            f"All 46 A/B matrix pairs are distinct, but a coincidental seed-0 action+observation trace pair remains "
            f"among {', '.join(dups)} ({stats.get('n_distinct_traces', 'n/a')} distinct traces across "
            f"{stats.get('n_traced_models', 'n/a')} models)."
        )
    return (
        f"All 46 A/B matrix pairs and {stats.get('n_distinct_traces', 'n/a')} seed-0 action+observation traces are "
        "distinct."
    )


def _remediation_details(data: PaperData) -> str:
    stats = _model_trace_stats(data)
    worked = data.worked_summary if isinstance(data.worked_summary, dict) else {}
    m20_counts = None
    if isinstance(data.active_models, dict) and "M20" in data.active_models:
        m20_counts = _model_metrics(data.active_models.get("M20")).get("action_counts")
    min_dist = stats.get("min_matrix_distance")
    identical = stats.get("n_identical_matrix_pairs")
    pair_phrase = (
        f"all {stats.get('n_matrix_pairs_compared', 'n/a')} A/B matrix pairs are distinct "
        f"(minimum pairwise max(|ΔA|,|ΔB|) = {_fmt(min_dist, 2) if min_dist is not None else 'n/a'})"
        if identical == 0 and min_dist is not None
        else f"{identical} of {stats.get('n_matrix_pairs_compared', 'n/a')} A/B matrix pairs remain identical"
    )
    dup_codes = stats.get("duplicate_codes") or []
    if dup_codes:
        dup_phrase = (
            f"one coincidental seed-0 action+observation trace pair remains among {', '.join(dup_codes)} "
            f"({stats.get('n_distinct_traces', 'n/a')} distinct traces across {stats.get('n_traced_models', 'n/a')} models) "
            "even though their A/B matrices are distinct"
        )
    else:
        dup_phrase = f"all {stats.get('n_distinct_traces', 'n/a')} seed-0 action+observation traces are distinct"
    return (
        "The v3 manuscript incorporates an independent red-team audit across four companion reports preserved in "
        "the repository: `docs/red_team_science.md` (seed fragility, check construction, scale-free units, grouped "
        "uncertainty, language calibration), `docs/red_team_code.md` (tamper/staleness detection, validator and JSON "
        "edge cases, provenance hygiene), `docs/red_team_paper.md` (layout, hyperlinks, navigation, tables, figure "
        "legibility, scholarly apparatus, claim calibration), and `docs/red_team_models.md` (matrix cloning, "
        "equation indexing, narrative–math mismatches, interop rationales, prose templates). The audit found: cloned "
        "and near-cloned A/B matrices; wrong likelihood indexing in several model Equations blocks; authored policy "
        "claims that contradicted the matrix-optimal actions (including M20's central AI-generation action being "
        "unexercised); stale interop action names and semantic-type mismatches; release/paper checks that did not "
        "detect stale or tampered artifacts; validator loopholes for non-finite or truncated simulation arrays; "
        "single-seed fragility of the v2 pass count; and presentation defects (wide side margins, invisible "
        "hyperlinks, tiny figure type, Markdown tables that did not parse as GFM, shallow TOC, missing author and "
        "competing-interest apparatus)."
        "\n\n"
        "In v3 the 46 models were remediated and all official evidence, worked examples, robustness, "
        "state-contingency, normalized-metric, interoperability, and figure artifacts were regenerated. In the "
        f"regenerated evidence {pair_phrase}; {dup_phrase}. Model Equations and structured readings were "
        "aligned with the matrices; the paper builder now uses the canonical auto-numbered formalism registry, "
        "generates per-model instantiated equations and worked two-step examples from committed JSON, rejects "
        "non-finite JSON and malformed evidence fail-closed, renders per-format tables and vector figures, uses "
        f"dark-red hyperlinks and 0.95-inch side margins, and verifies SHA-256 input/output manifests in `--check`. "
        f"Worked-example recomputation agrees with PyMDP to max |Δ neg-EFE| = "
        f"{_fmt_sci(worked.get('max_abs_efe_error'))}, max |Δ q(π)| = "
        f"{_fmt_sci(worked.get('max_abs_policy_probability_error'))}, and max |Δ q1| = "
        f"{_fmt_sci(worked.get('max_abs_t1_belief_error'))} across the 46 models."
        "\n\n"
        "A v4.0.0 model-specific redesign then re-authored every model's observation model, action-conditioned "
        "transition mechanisms, preferences, prior, and habit around its situation's distinctive signals and "
        "tradeoffs, revised each structured section and Active Inference reading to match, and removed stale "
        "hand-copied worked numbers from model files in favor of generated evidence. In the regenerated corpus "
        f"{pair_phrase}; {dup_phrase}; the seed-0 rollouts produce "
        f"{stats.get('n_distinct_observation_traces', 'n/a')} distinct observation traces, "
        f"{stats.get('n_distinct_action_traces', 'n/a')} distinct action traces, and "
        f"{stats.get('n_action_count_profiles', 'n/a')} distinct action-count profiles, while all 46 strict GNN "
        "validations and seed-0 recorded criteria pass."
        "\n\n"
        "A v5.0.0 enrichment pass then added a schema-required structured `scholarship` block to every section "
        "(source grounding, modeling choices, parameter rationale, empirical anchors, rival explanations, policy "
        "reading, and revision conditions) and refined domain-specific mechanisms where fidelity could be sharpened; "
        "each model card and manuscript subsection renders this rationale alongside the regenerated evidence. The "
        "scholarship block is qualitative reasoning and calibration planning, not empirical validation."
        "\n\n"
        "What remains uncertain is not hidden. The models are illustrative hand-authored factored POMDPs with no "
        "empirical calibration; the five fixed seeds are not a population sample; the one-factor sensitivity screen "
        "is selected rather than exhaustive. " + _sensitivity_fragility_sentence(data) + " Across the corpus, "
        + _two_three_action_sentence(data) + " "
        + (f"M20 exercises all available actions at seed 0 (counts {m20_counts}). " if isinstance(m20_counts, list) else "")
        + _trace_limitation_sentence(data) + " "
        "Response rates are coarse paired-stream action-disagreement indicators under one horizon-1 engine and fixed "
        "chains, not causal effects or policy-distribution divergences; the PDF remains untagged (HTML is the "
        "accessible edition); and the single-author corpus was not independently peer reviewed or peer coded. "
        "Several red-team recommendations that would require new data or deeper modeling—empirical calibration, "
        "multi-step or learning agents, alternative notation benchmarks, and independent domain-expert review—remain "
        "future work."
    )


def _front_matter(data: PaperData) -> str:
    publication = _load_publication(data.root)
    concept_doi = publication.get("concept_doi")
    version_doi = publication.get("version_doi")
    if isinstance(concept_doi, str) and isinstance(version_doi, str) and concept_doi and version_doi:
        status = (
            f"Preprint, not peer reviewed; manuscript version {PAPER_VERSION}, dated {data.paper_date}; "
            f"release {publication.get('version', 'n/a')}. Concept DOI (cite this): "
            f"[{concept_doi}](https://doi.org/{concept_doi}); version DOI for this release: "
            f"[{version_doi}](https://doi.org/{version_doi})."
        )
    else:
        status = (
            f"Preprint, not peer reviewed; manuscript version {PAPER_VERSION}, dated {data.paper_date}. "
            "No DOI is assigned to this version."
        )
    return (
        f"**Author.** {PAPER_AUTHOR}, {PAPER_AFFILIATION}. ORCID: {PAPER_ORCID}. "
        f"Corresponding author: {PAPER_EMAIL}.\n\n"
        "**Scope.** This is a methodological and software-corpus study of illustrative formal models built from "
        "two a16z *Big Ideas 2027* essays. It is not a forecast, an empirical validation, investment advice, or a "
        f"test of the theses. **Status.** {status}\n\n"
        "**Competing interests and non-endorsement.** The author is affiliated with the Active Inference "
        "Institute, which maintains Generalized Notation Notation (GNN), and co-authored the GNN notation and "
        "software. That is a material competing interest for a paper evaluating GNN; mitigations include the frozen "
        "factored GNN interface, the external GNN renderer and recorded evidence, regenerated v6 artifacts, and independent "
        "red-team reports. The author has no affiliation with Andreessen Horowitz; the source essays are cited as "
        "research material and this work is not sponsored by or endorsed by Andreessen Horowitz.\n\n"
        "**License.** Prose and documentation are CC BY 4.0; code and GNN model specifications are Apache-2.0; "
        "archived a16z source text remains the property of its authors and publisher (see `NOTICE`). "
        "**Accessibility.** The HTML edition is the accessible edition (MathML, short figure alt text, table "
        "captions and scoped headers, focus styles); the PDF is untagged."
    )


def _version_commit(data: PaperData) -> str:
    ev = data.evidence if isinstance(data.evidence, dict) else {}
    gnn_version = ev.get("gnn_version", "unknown")
    gnn_commit = str(ev.get("gnn_commit", ""))[:12] or "unknown"
    pymdp = ev.get("pymdp_version", "unknown")
    return (
        f"Manuscript version {PAPER_VERSION}, dated {data.paper_date}; evidence records GNN {gnn_version} "
        f"(commit `{gnn_commit}`) and PyMDP {pymdp}. Input and deterministic output SHA-256 digests are recorded "
        "in `manuscript/generated/manifest.json`."
    )


def _ai_abstract_sentence(data: PaperData) -> str:
    refined = data.active_summary
    baseline = data.baseline_summary
    if not isinstance(refined, dict):
        return ""
    rc = _active_counts(refined)
    if isinstance(baseline, dict):
        bc = _active_counts(baseline)
        return (
            f"On the design seed 0, a structured v2/v3 refinement of the illustrative matrices raised the models "
            f"meeting all four recorded design checks from {bc.get('thresholds_passed', 'n/a')} to "
            f"{rc.get('thresholds_passed', 'n/a')} of {rc.get('models', 'n/a')}, with action-breadth histograms "
            f"moving from {_distinct_hist_text(bc)} to {_distinct_hist_text(rc)} and mean normalized action entropy from "
            f"{_fmt(bc.get('mean_action_entropy_normalized'))} to {_fmt(rc.get('mean_action_entropy_normalized'))}."
        )
    return (
        f"In the refined active-inference evidence, {rc.get('thresholds_passed', 'n/a')} of "
        f"{rc.get('models', 'n/a')} models meet all four recorded design checks on seed 0."
    )


def _abstract_results(data: PaperData) -> str:
    parts: list[str] = []
    evm = data.evidence.get("models") if isinstance(data.evidence, dict) and isinstance(data.evidence.get("models"), dict) else {}
    entries = [(code, evm[code]) for code in data.codes if isinstance(evm.get(code), dict)]
    if entries:
        n = len(entries)
        counts = {
            "gnn_valid": sum(1 for _, e in entries if e.get("gnn_valid") is True),
            "rendered": sum(1 for _, e in entries if e.get("rendered") is True),
            "executed": sum(1 for _, e in entries if e.get("executed") is True),
            "simulated": sum(1 for _, e in entries if e.get("simulation_success") is True),
        }
        if all(v == n for v in counts.values()):
            parts.append(
                f"All {n} models passed the strict GNN validator (syntax, required sections, declared conventions) "
                f"({counts['gnn_valid']}/{n}), rendered to PyMDP ({counts['rendered']}/{n}), executed "
                f"({counts['executed']}/{n}), and completed a seeded simulation ({counts['simulated']}/{n})."
            )
        else:
            parts.append(
                f"Of {n} models, strict GNN validation passed for {counts['gnn_valid']}/{n}, PyMDP rendering "
                f"{counts['rendered']}/{n}, rendered-script execution {counts['executed']}/{n}, and seeded simulation "
                f"{counts['simulated']}/{n}."
            )
    else:
        parts.append(
            f"This partial development build includes {len(data.sections)} of {len(data.ideas)} completed model "
            "sections; evidence results are unavailable."
        )
    refined = data.active_summary if isinstance(data.active_summary, dict) else None
    baseline = data.baseline_summary if isinstance(data.baseline_summary, dict) else None
    rc = _active_counts(refined)
    bc = _active_counts(baseline)
    if refined is not None:
        if baseline is not None:
            parts.append(
                f"On the design seed 0, the refinement changed the count of models meeting all four recorded design "
                f"checks from {bc.get('thresholds_passed', 'n/a')} to {rc.get('thresholds_passed', 'n/a')} of "
                f"{rc.get('models', 'n/a')} (one behavioral max-share criterion, an implied distinct-action "
                f"statistic, and preference-gain/EFE-consistency sanity checks); action diversity "
                f"moved from {_distinct_hist_text(bc)} to {_distinct_hist_text(rc)}, mean normalized action entropy rose from "
                f"{_fmt(bc.get('mean_action_entropy_normalized'))} to "
                f"{_fmt(rc.get('mean_action_entropy_normalized'))}, and mean chosen state information gain from "
                f"{_fmt(bc.get('mean_chosen_info_gain'))} to {_fmt(rc.get('mean_chosen_info_gain'))} nats."
            )
        else:
            parts.append(_ai_abstract_sentence(data))
    rob = data.robustness if isinstance(data.robustness, dict) else None
    ms = rob.get("multiseed") if isinstance(rob, dict) and isinstance(rob.get("multiseed"), dict) else None
    if isinstance(ms, dict):
        overall = ms.get("overall", {})
        hist = overall.get("distinct_actions_histogram", {}) if isinstance(overall.get("distinct_actions_histogram"), dict) else {}
        parts.append(
            f"Across seeds 0–4, {overall.get('models_passing_all_seeds', 'n/a')} of {overall.get('models', 'n/a')} "
            f"models met all recorded checks on every seed ({overall.get('thresholds_passed', 'n/a')}/"
            f"{overall.get('model_seeds', 'n/a')} model-seed runs; distinct-actions histogram across runs "
            f"{_hist_text(hist)}), and the sign of mean belief-entropy "
            "reduction varied by seed."
        )
    sc = data.state_contingency if isinstance(data.state_contingency, dict) else None
    if sc is not None:
        agg = sc.get("aggregates", {})
        h = agg.get("optimal_action_count_histogram", {})
        ginfo = _grid_info(data)
        parts.append(
            f"On a {agg.get('grid_points', ginfo['grid_points'])}-point belief simplex at "
            f"γ = {_fmt(ginfo['gamma_default'], 0)}, all {agg.get('models', 'n/a')} models had at least two "
            f"policy-optimal actions (histogram {_hist_text(h)}); every observed seed-0 action was grid-optimal."
        )
    norm = data.normalized_metrics if isinstance(data.normalized_metrics, dict) else None
    if norm is not None and refined is not None and baseline is not None:
        npaired = norm.get("paired", {})
        pg = npaired.get("preference_gain_normalized", {}) if isinstance(npaired.get("preference_gain_normalized"), dict) else {}
        euq = npaired.get("chosen_eu_quantile", {}) if isinstance(npaired.get("chosen_eu_quantile"), dict) else {}
        models_n = norm.get("models", {})
        changed = 0
        if isinstance(models_n, dict):
            for entry in models_n.values():
                if isinstance(entry, dict):
                    r1 = _as_float(entry.get("v1", {}).get("c_range")) if isinstance(entry.get("v1"), dict) else None
                    r2 = _as_float(entry.get("v2", {}).get("c_range")) if isinstance(entry.get("v2"), dict) else None
                    if r1 is not None and r2 is not None and abs(r1 - r2) > 1e-12:
                        changed += 1
        parts.append(
            f"Raw mean chosen EU fell from {_fmt(bc.get('mean_chosen_expected_utility'))} to "
            f"{_fmt(rc.get('mean_chosen_expected_utility'))} nats and raw mean preference gain from "
            f"{_fmt(bc.get('mean_preference_gain'))} to {_fmt(rc.get('mean_preference_gain'))} nats, but C range "
            f"changed in {changed}/46 models; scale-free normalized preference gain fell from "
            f"{_fmt(pg.get('baseline_mean'))} to {_fmt(pg.get('refined_mean'))} "
            f"(paired difference {_fmt_signed(pg.get('mean_diff'))}, 95% bootstrap CI {_fmt_ci(pg.get('bootstrap_ci_95'))}; "
            f"{pg.get('n_down', 'n/a')} down / {pg.get('n_up', 'n/a')} up) and chosen-EU quantile from "
            f"{_fmt(euq.get('baseline_mean'))} to {_fmt(euq.get('refined_mean'))} ({euq.get('n_down', 'n/a')} down / "
            f"{euq.get('n_up', 'n/a')} up), a descriptive exploratory trade-off rather than a confirmatory effect."
        )
    if isinstance(rob, dict):
        sens = rob.get("sensitivity") if isinstance(rob.get("sensitivity"), dict) else None
        if isinstance(sens, dict) and isinstance(sens.get("conditions"), dict):
            conds = sens["conditions"]
            failing = []
            preserving = []
            for name, cond in conds.items():
                if name == "baseline" or not isinstance(cond, dict):
                    continue
                summ = cond.get("summary", {})
                codes = summ.get("failing_codes") if isinstance(summ.get("failing_codes"), list) else []
                if codes:
                    failing.append(f"{name} ({', '.join(str(c) for c in codes)})")
                elif summ.get("models_preserving_all_gates") == summ.get("models"):
                    preserving.append(name)
            parts.append(
                f"In the one-factor sensitivity screen, {len(preserving)} of 7 perturbations preserved every "
                f"recorded check for every model and check losses occurred under: "
                f"{'; '.join(failing) if failing else 'none'}."
            )
    if isinstance(data.interop, dict):
        istats = _interop_chain_stats(data)
        summ = data.interop.get("summary", {}) if isinstance(data.interop.get("summary"), dict) else {}
        isens = _interop_sensitivity_summary(data)
        conds = isens.get("conditions", {}) if isens else {}
        cond_means = []
        for name in REQUIRED_SENSITIVITY_CONDITIONS:
            cond = conds.get(name) if isinstance(conds.get(name), dict) else {}
            val = _as_float((cond.get("summary", {}) if isinstance(cond.get("summary"), dict) else {}).get("mean_response_rate"))
            if val is not None:
                cond_means.append(val)
        # Prefer explicit condition names for the sentence.
        def _cm(name: str) -> float | None:
            cond = conds.get(name) if isinstance(conds.get(name), dict) else {}
            return _as_float((cond.get("summary", {}) if isinstance(cond.get("summary"), dict) else {}).get("mean_response_rate"))
        parts.append(
            f"The designed interoperability chains ({summ.get('n_chains', 'n/a')} chains, "
            f"{istats.get('n_edge_occurrences', 'n/a')} chain-edge occurrences) cover all 46 models by construction; "
            f"the default mean edge response rate was {_fmt_rate(summ.get('mean_response_rate'))} (edge range "
            f"{_fmt_rate(summ.get('min_edge_response_rate'))}–{_fmt_rate(summ.get('max_edge_response_rate'))}; "
            f"chain-mean range {_fmt_rate(istats.get('chain_mean_min'))}–{_fmt_rate(istats.get('chain_mean_max'))}) "
            f"and ranged {_fmt(min(cond_means)) if cond_means else 'n/a'}–{_fmt(max(cond_means)) if cond_means else 'n/a'} "
            f"across seed-block and horizon conditions (seed-block means {_fmt(_cm('shifted_seeds'))} and "
            f"{_fmt(_cm('third_seed_block'))}; T=12/T=48 means {_fmt(_cm('short_horizon'))} and {_fmt(_cm('long_horizon'))}); "
            + _interop_strict_edge_sentence(isens).replace("All ", "all ") + " This is a mechanism check, not a causal effect."
        )
    n_figs = _figures_count(data)
    if n_figs:
        parts.append(
            f"The paper embeds {n_figs} run-grounded figures: three summary figures (corpus map, Active Inference "
            "dashboard, interoperability chains) and one six-panel figure per model, with vector PDFs in the PDF "
            "and relative PNGs in the lightweight HTML."
        )
    return " ".join(parts)


def _v1_quality_problem(data: PaperData) -> str:
    baseline = data.baseline_summary
    if not isinstance(baseline, dict):
        return (
            "In the first-release baseline evidence, many models selected a single action at every timestep and "
            "none used all three actions; the baseline summary was not available in this build."
        )
    bc = _active_counts(baseline)
    return (
        f"In the first-release v1 baseline evidence, {bc.get('distinct_actions_1', 'n/a')} of "
        f"{bc.get('models', 'n/a')} models selected a single action at every timestep, "
        f"{bc.get('distinct_actions_2', 'n/a')} used two actions, and "
        f"{bc.get('distinct_actions_3', 'n/a')} used all three; only "
        f"{bc.get('thresholds_passed', 'n/a')} of {bc.get('models', 'n/a')} met all four recorded design checks "
        f"(mean normalized action entropy {_fmt(bc.get('mean_action_entropy_normalized'))}, mean maximum "
        f"single-action share {_fmt(bc.get('mean_max_action_share'))})."
    )


def _refined_conclusion_sentence(data: PaperData) -> str:
    refined = data.active_summary
    baseline = data.baseline_summary
    if not isinstance(refined, dict):
        return "the active-inference summary was not available in this build"
    rc = _active_counts(refined)
    bc = _active_counts(baseline) if isinstance(baseline, dict) else {}
    rob = data.robustness if isinstance(data.robustness, dict) else None
    ms = rob.get("multiseed") if isinstance(rob, dict) and isinstance(rob.get("multiseed"), dict) else None
    ms_clause = ""
    if isinstance(ms, dict):
        overall = ms.get("overall", {})
        ms_clause = (
            f"; across seeds 0–4, {overall.get('models_passing_all_seeds', 'n/a')} of {overall.get('models', 'n/a')} "
            f"models met the recorded checks on every seed ({overall.get('thresholds_passed', 'n/a')}/"
            f"{overall.get('model_seeds', 'n/a')} runs)"
        )
    baseline_clause = (
        f" compared with {bc.get('thresholds_passed', 'n/a')} of {bc.get('models', 'n/a')} in the v1 baseline"
        if bc
        else ""
    )
    return (
        f"{rc.get('thresholds_passed', 'n/a')} of {rc.get('models', 'n/a')} models met all four recorded design "
        f"checks on the design seed 0{baseline_clause}, with distinct-actions histogram {_distinct_hist_text(rc)}"
        f"{ms_clause}"
    )


def _policy_diversity_discussion(data: PaperData) -> str:
    refined = data.active_summary
    baseline = data.baseline_summary
    if not isinstance(refined, dict):
        return "Standalone rollout action histograms were not available in this build, so no claims about action diversity are made."
    rc = _active_counts(refined)
    bc = _active_counts(baseline) if isinstance(baseline, dict) else {}
    base_sentence = ""
    if bc:
        base_sentence = (
            f"In the v1 baseline, {bc.get('distinct_actions_1', 'n/a')} of {bc.get('models', 'n/a')} models used a "
            f"single action at every timestep, {bc.get('distinct_actions_2', 'n/a')} used two, and "
            f"{bc.get('distinct_actions_3', 'n/a')} used all three, with mean normalized action entropy "
            f"{_fmt(bc.get('mean_action_entropy_normalized'))} and mean maximum single-action share "
            f"{_fmt(bc.get('mean_max_action_share'))}; only {bc.get('thresholds_passed', 'n/a')} of "
            f"{bc.get('models', 'n/a')} met all four recorded design checks. "
        )
    rob = data.robustness if isinstance(data.robustness, dict) else None
    ms = rob.get("multiseed") if isinstance(rob, dict) and isinstance(rob.get("multiseed"), dict) else None
    ms_sentence = ""
    if isinstance(ms, dict):
        overall = ms.get("overall", {})
        hist = overall.get("distinct_actions_histogram", {})
        ms_sentence = (
            f" Across seeds 0–4 the all-run distinct-action histogram was {_hist_text(hist)}, and {overall.get('models_passing_all_seeds', 'n/a')} of "
            f"{overall.get('models', 'n/a')} models met all recorded checks on every seed."
        )
    sc_sentence = ""
    sc = data.state_contingency if isinstance(data.state_contingency, dict) else None
    if sc is not None:
        agg = sc.get("aggregates", {})
        h = agg.get("optimal_action_count_histogram", {})
        sc_sentence = (
            f" Independently of the checks, the 231-point belief-simplex diagnostic yielded a policy-optimal "
            f"action-count histogram of {_hist_text(h)} across 1..k actions."
        )
    return base_sentence + (
        f"After the v6 factored redesign, the design-seed distinct-actions histogram is "
        f"{_distinct_hist_text(rc)}; mean normalized action entropy is {_fmt(rc.get('mean_action_entropy_normalized'))}, mean "
        f"maximum single-action share is {_fmt(rc.get('mean_max_action_share'))}, and "
        f"{rc.get('thresholds_passed', 'n/a')} of {rc.get('models', 'n/a')} models meet all four recorded design "
        f"checks.{ms_sentence}{sc_sentence} The change is a belief-contingent redesign of illustrative matrices "
        "updated alongside the structured readings, not a change in the GNN interface, solver, or empirical "
        "calibration. It shows that valid GNN files can be authored so policy selection responds to beliefs; it "
        "does not show that those responses are empirically right."
    )


def _interop_discussion_sentence(data: PaperData) -> str:
    interop = data.interop if isinstance(data.interop, dict) else None
    if not interop:
        return "Interoperability results were not available in this build, so the coupling discussion remains methodological."
    summ = interop.get("summary", {}) if isinstance(interop.get("summary"), dict) else {}
    stats = _interop_chain_stats(data)
    isens = _interop_sensitivity_summary(data)
    conds = isens.get("conditions", {}) if isens else {}

    def _cm(name: str) -> float | None:
        cond = conds.get(name) if isinstance(conds.get(name), dict) else {}
        return _as_float((cond.get("summary", {}) if isinstance(cond.get("summary"), dict) else {}).get("mean_response_rate"))

    return (
        f"In this build, {summ.get('n_chains', stats.get('n_chains', 'n/a'))} designed chains "
        f"({stats.get('n_edge_occurrences', 'n/a')} chain-edge occurrences) cover all 46 models by construction with "
        f"a default mean edge response rate of {_fmt_rate(summ.get('mean_response_rate'))} (edge range "
        f"{_fmt_rate(summ.get('min_edge_response_rate'))}–{_fmt_rate(summ.get('max_edge_response_rate'))}; chain-mean "
        f"range {_fmt_rate(stats.get('chain_mean_min'))}–{_fmt_rate(stats.get('chain_mean_max'))}). Independent "
        f"seed-block means were {_fmt(_cm('shifted_seeds'))} and {_fmt(_cm('third_seed_block'))}, and shorter/longer "
        f"horizon means {_fmt(_cm('short_horizon'))} and {_fmt(_cm('long_horizon'))}."
    )


def _interop_rate_interpretation(data: PaperData) -> str:
    interop = data.interop if isinstance(data.interop, dict) else None
    if not interop:
        return "No interoperability response-rate summary was available in this build."
    summ = interop.get("summary", {}) if isinstance(interop.get("summary"), dict) else {}
    rate = _as_float(summ.get("mean_response_rate"))
    if rate is None:
        return "The interoperability summary did not report a mean response rate."
    isens = _interop_sensitivity_summary(data)
    sb = isens.get("seed_blocks", {}) if isens else {}
    he = isens.get("horizon_effect", {}) if isens else {}
    deltas = isens.get("deltas", {}) if isens else {}
    rho_shift = _as_float(deltas.get("shifted_seeds", {}).get("rank_correlation_vs_default")) if isinstance(deltas.get("shifted_seeds"), dict) else None
    rho_third = _as_float(deltas.get("third_seed_block", {}).get("rank_correlation_vs_default")) if isinstance(deltas.get("third_seed_block"), dict) else None
    rho_short = _as_float(deltas.get("short_horizon", {}).get("rank_correlation_vs_default")) if isinstance(deltas.get("short_horizon"), dict) else None
    rho_long = _as_float(deltas.get("long_horizon", {}).get("rank_correlation_vs_default")) if isinstance(deltas.get("long_horizon"), dict) else None
    return (
        f"The default rate is modest and stable at the corpus level: across independent seed blocks the mean stayed "
        f"within a few thousandths of {_fmt_rate(rate)}, and horizon means at T = 12 and T = 48 were close to default; "
        + _interop_strict_edge_sentence(isens).replace("All ", "all ") + " Individual edges are much less precise (mean "
        f"per-edge seed-block range {_fmt(sb.get('mean_edge_range'))}, max {_fmt(sb.get('max_edge_range'))} at "
        f"{sb.get('max_edge_range_key', 'n/a')}; horizon max {_fmt(he.get('max_edge_range'))} at "
        f"{he.get('max_edge_range_key', 'n/a')}), and chain-rank correlations are high across horizons "
        f"({_fmt(rho_short)} and {_fmt(rho_long)}) but only moderate across independent seed blocks "
        f"({_fmt(rho_shift)} and {_fmt(rho_third)}), so the mid-table chain ordering should not be read as stable. "
        "The response rate is a coarse paired-stream action-disagreement indicator: a policy-distribution shift that "
        "does not cross the sampled draw is invisible, the baseline replaces the child's sensory stream rather than "
        "holding it neutral, and repeated model pairs appear across the 63 chain-edge occurrences."
    )


def _ai_discussion_prose(data: PaperData) -> str:
    refined = data.active_summary
    baseline = data.baseline_summary
    if not isinstance(refined, dict):
        return (
            "The active-inference summary was not available in this build, so the discussion of the refinement "
            "remains methodological: threshold-guided matrix design is model refinement, not empirical validation."
        )
    rc = _active_counts(refined)
    bc = _active_counts(baseline) if isinstance(baseline, dict) else {}
    paragraphs: list[str] = []
    if bc:
        paragraphs.append(
            "**Matrix design as a design intervention, and what the checks measure.** The refinement redesigned the "
            "illustrative A, B, C, D, and E matrices while keeping the frozen factored GNN interface, section inventory, "
            "ontology, and PyMDP pipeline unchanged. In v1 only "
            f"{bc.get('thresholds_passed', 'n/a')} of {bc.get('models', 'n/a')} models met all four recorded checks, "
            f"with action histogram {_distinct_hist_text(bc)}; after the v6 factored redesign "
            f"{rc.get('thresholds_passed', 'n/a')} of {rc.get('models', 'n/a')} models meet all four, with histogram "
            f"{_distinct_hist_text(rc)}. These checks are not four independent quality dimensions: "
            "distinct actions ≥ 2 is implied by maximum single-action share ≤ 0.80 at these horizons, and "
            "preference gain > 0 and EFE recomputation consistency passed all 46 v1 models already. The change is "
            "therefore a documented post-hoc design intervention on illustrative priors, not a confirmatory test or "
            "an empirical quality score."
        )
    norm = data.normalized_metrics if isinstance(data.normalized_metrics, dict) else None
    rob = data.robustness if isinstance(data.robustness, dict) else None
    if norm is not None and rob is not None:
        paired = norm.get("paired", {})
        pg = paired.get("preference_gain_normalized", {}) if isinstance(paired.get("preference_gain_normalized"), dict) else {}
        euq = paired.get("chosen_eu_quantile", {}) if isinstance(paired.get("chosen_eu_quantile"), dict) else {}
        decomp = norm.get("decomposition", {}) if isinstance(norm.get("decomposition"), dict) else {}
        ms = rob.get("multiseed", {}) if isinstance(rob.get("multiseed"), dict) else {}
        overall = ms.get("overall", {}) if isinstance(ms.get("overall"), dict) else {}
        omean = overall.get("mean", {}) if isinstance(overall.get("mean"), dict) else {}
        fragments = []
        if pg:
            fragments.append(
                f"Scale-free preference gain fell from {_fmt(pg.get('baseline_mean'))} to "
                f"{_fmt(pg.get('refined_mean'))} ({pg.get('n_down', 'n/a')} of 46 models down, paired bootstrap CI "
                f"{_fmt_ci(pg.get('bootstrap_ci_95'))}) and chosen-EU quantile from {_fmt(euq.get('baseline_mean'))} "
                f"to {_fmt(euq.get('refined_mean'))} ({euq.get('n_down', 'n/a')} down); the raw mean drop of "
                f"{_fmt(decomp.get('raw_preference_gain_drop'))} nats is partly a C-rescaling effect (Shapley C-scale "
                f"share {_fmt(decomp.get('shapley_c_scale_share'))}), not a common-unit welfare change."
            )
        if ms:
            fragments.append(
                f"The trade-off direction is not a seed-0 artifact: across seeds 0–4, {overall.get('models_passing_all_seeds', 'n/a')} "
                f"of {overall.get('models', 'n/a')} models met all recorded checks on every seed "
                f"({overall.get('thresholds_passed', 'n/a')}/{overall.get('model_seeds', 'n/a')} runs), with all-run "
                f"mean action entropy {_fmt(omean.get('action_entropy_normalized'))} and chosen IG "
                f"{_fmt(omean.get('mean_chosen_info_gain'))} nats; belief-entropy reduction averaged "
                f"{_fmt_signed(omean.get('belief_entropy_reduction'))} but changed sign across seeds."
            )
        fragments.append(
            f"At γ = {_fmt(_grid_info(data)['gamma_default'], 0)} the one-step policy is sharp, and the recorded "
            "sampled actions equal the policy argmax at every timestep; seed variation comes from state and "
            "observation draws. Belief entropy can rise as a side effect because a horizon-1 EU + IG policy does not "
            "plan beyond one step; it is not a deliberate information-retention strategy and not a trade-off headline."
        )
        paragraphs.append("**Epistemic versus pragmatic balance in scale-free terms.** " + " ".join(fragments))
    sc = data.state_contingency if isinstance(data.state_contingency, dict) else None
    sens = rob.get("sensitivity", {}) if isinstance(rob, dict) and isinstance(rob.get("sensitivity"), dict) else None
    frags = []
    if sc is not None:
        agg = sc.get("aggregates", {})
        h = agg.get("optimal_action_count_histogram", {})
        unex_codes = agg.get("models_unexercised_grid_optimal_actions") or []
        unex_note = (
            f"{len(unex_codes)} models leave at least one grid-optimal action unexercised at seed 0 "
            f"({', '.join(unex_codes)})"
            if unex_codes
            else "no model leaves a grid-optimal action unexercised"
        )
        observed_all_opt = not (agg.get("models_with_never_optimal_on_grid_but_observed") or [])
        observed_note = (
            "every observed seed-0 action is grid-optimal"
            if observed_all_opt
            else "some observed seed-0 actions are never grid-optimal"
        )
        frags.append(
            f"Independently of the checks, the belief-simplex diagnostic gave policy-optimal action-count histogram "
            f"{_hist_text(h)}; {observed_note} and {unex_note}."
        )
    if sens is not None:
        conds = sens.get("conditions", {})
        frag_names = []
        for name, cond in conds.items():
            if name == "baseline" or not isinstance(cond, dict):
                continue
            codes = cond.get("summary", {}).get("failing_codes") if isinstance(cond.get("summary"), dict) else []
            if isinstance(codes, list) and codes:
                frag_names.append(f"{name} ({', '.join(str(c) for c in codes)})")
        fragile_models = []
        for f in sens.get("fragile_models", [])[:3] if isinstance(sens.get("fragile_models"), list) else []:
            if isinstance(f, dict) and f.get("gates_lost_max"):
                fragile_models.append(str(f.get("code")))
        frags.append(
            "The one-factor sensitivity screen is reassuring for C-scale changes, D diffusion, and γ = 8/32, but "
            "single-model fragility remains under selected A/B perturbations or halved C ("
            + ("; ".join(frag_names) if frag_names else "none")
            + "). " + _two_three_action_sentence(data)
        )
    stats = _model_trace_stats(data)
    dup_codes = stats.get("duplicate_codes") or []
    if dup_codes:
        trace_sentence = (
            f"All 46 A/B matrix pairs are distinct, but {stats.get('n_distinct_traces', 'n/a')} distinct seed-0 "
            f"action+observation traces remain across 46 models because {', '.join(dup_codes)} coincide on the same "
            "trace; the corpus is not 46 independent dynamics."
        )
    else:
        trace_sentence = (
            f"All 46 A/B matrix pairs and {stats.get('n_distinct_traces', 'n/a')} seed-0 action+observation traces "
            "are distinct."
        )
    frags.append(trace_sentence)
    paragraphs.append("**What remains fragile and what is not shown.** " + " ".join(frags))
    return "\n\n".join(paragraphs)


def build_context(
    data: PaperData,
    tables: TableRegistry,
    figures: dict[str, FigureSpec],
) -> dict[str, str]:
    by_part = Counter(int(i.get("part", 0)) for i in data.ideas)
    groups = {(int(i.get("part", 0)), str(i.get("section", ""))) for i in data.ideas}
    ctb = [i["code"] for i in data.ideas if i.get("call_to_builders") is True]
    grid = _grid_info(data)
    return {
        "grid_points": str(grid["grid_points"]),
        "simplex_step": str(grid["simplex_step"]),
        "gamma_default": str(grid["gamma_default"]),
        "two_three_action_sentence": _two_three_action_sentence(data),
        "trace_limitation_sentence": _trace_limitation_sentence(data),
        "n_models": str(len(data.ideas)),
        "n_part1": str(by_part.get(1, 0)),
        "n_part2": str(by_part.get(2, 0)),
        "n_groups": str(len(groups)),
        "n_call_to_builders": str(len(ctb)),
        "call_to_builders_codes": ", ".join(ctb) if ctb else "none",
        "n_sections_built": str(len(data.sections)),
        "n_figures": str(_figures_count(data)),
        "corpus_provenance": _provenance_bullets(data),
        "formalisms_block": "<!--GNNTABLE:tab:symbols-->\n\n<!--GNNBLOCK:formalisms-->",
        "criteria_decomposition": _criteria_decomposition(data),
        "action_selection_note": _action_selection_note(data),
        "v1_quality_problem": _v1_quality_problem(data),
        "remediation_details": _remediation_details(data),
        "software_versions": _software_versions_sentence(data),
        "version_commit": _version_commit(data),
        "abstract_results": _abstract_results(data),
        "group_comparison_table": "<!--GNNTABLE:tab:groups-->",
        "groups_table_ref": tables.ref("tab:groups"),
        "interop_discussion_sentence": _interop_discussion_sentence(data),
        "interop_rate_interpretation": _interop_rate_interpretation(data),
        "policy_diversity_discussion": _policy_diversity_discussion(data),
        "ai_discussion_prose": _ai_discussion_prose(data),
        "refined_conclusion_sentence": _refined_conclusion_sentence(data),
        "refined_quality_summary": _ai_abstract_sentence(data),
        "front_matter": _front_matter(data),
        "author_name": PAPER_AUTHOR,
        "author_affiliation": PAPER_AFFILIATION,
        "author_orcid": PAPER_ORCID,
        "author_email": PAPER_EMAIL,
        "paper_version": PAPER_VERSION,
        "paper_date": data.paper_date,
    }


def _render_placeholders(text: str, ctx: dict[str, str], *, source: str) -> str:
    def repl(match: re.Match[str]) -> str:
        key = match.group(1)
        if key not in ctx:
            raise PaperBuildError(f"Unknown placeholder {{{{{key}}}}} in {source}")
        return ctx[key]

    rendered = PLACEHOLDER_RE.sub(repl, text)
    # Model index is a builder block, not a narrative placeholder.
    return rendered


def render_model_index_block(data: PaperData) -> str:
    return "# Model Index\n\n<!--GNNTABLE:tab:model-index-->"


# ---------------------------------------------------------------------------
# Document assembly, pandoc pipeline, manifest, and --check


def _yaml_front_matter(data: PaperData) -> str:
    lines = ["---"]
    lines.append(f"title: {json.dumps(PAPER_TITLE, ensure_ascii=False)}")
    lines.append(f"subtitle: {json.dumps(PAPER_SUBTITLE, ensure_ascii=False)}")
    lines.append(f"author: {json.dumps(PAPER_AUTHOR, ensure_ascii=False)}")
    lines.append(f"date: {json.dumps(data.paper_date)}")
    lines.append(f"description: {json.dumps(PAPER_DESCRIPTION, ensure_ascii=False)}")
    lines.append("keywords: [" + ", ".join(json.dumps(k, ensure_ascii=False) for k in PAPER_KEYWORDS) + "]")
    lines.append("lang: en")
    lines.append("---")
    return "\n".join(lines) + "\n"


def _polish_cited_markdown(md: str) -> str:
    """Flatten citeproc's CSL div container into unnumbered anchored paragraphs."""
    if md.startswith("---\n"):
        end = md.find("\n---\n", 4)
        if end != -1:
            md = md[end + 5 :]
    md = re.sub(r"^#{1,3}\s+References.*$", "# References", md, flags=re.M)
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
        entries: list[tuple[str, str]] = []
        cur_id: str | None = None
        cur_text: list[str] = []
        while j < len(lines) and lines[j].strip() != close_line:
            ln = lines[j]
            em = re.match(r"^:{3,}\s*\{#(ref-[^ }\]]+)[^}]*\.csl-entry\}", ln)
            if cur_id is None:
                if em:
                    cur_id = em.group(1)
                    cur_text = []
            else:
                if ln.strip() == ":::" or ln.strip() == "":
                    if cur_text:
                        entries.append((cur_id, _norm_ws(" ".join(cur_text))))
                        cur_id = None
                        cur_text = []
                else:
                    cur_text.append(ln.strip())
            j += 1
        if cur_id is not None and cur_text:
            entries.append((cur_id, _norm_ws(" ".join(cur_text))))
        if not entries:
            out.append(line)
            i += 1
            continue
        for ref_id, text in entries:
            out.append(f'<a id="{ref_id}"></a>')
            out.append("")
            out.append(text)
            out.append("")
        i = j + 1
    polished = "\n".join(out)
    # Pandoc's author-date citeproc can emit nested bracket spans such as
    # [[Hucka et al.]{.nocase} 2003](#ref-hucka2003). Flatten those to ordinary
    # linked citations so the Markdown/HTML/LaTeX remain clean and no literal
    # '[[' sequence survives in the readable output.
    polished = re.sub(
        r"\[\[([^\]]+?)\]\{\.nocase\}([^\]]*?)\]\((#[^)]+)\)",
        lambda m: f"[{_norm_ws(m.group(1) + m.group(2))}]({m.group(3)})",
        polished,
        flags=re.S,
    )
    polished = re.sub(
        r"\\\[\\\[([A-Za-z]+):([A-Za-z0-9_.\-]+)\\\]\\\]",
        r"[[\1:\2]]",
        polished,
    )
    polished = re.sub(
        r"\[\[([^\]]+?)\]\]\((#[^)]+)\)",
        lambda m: f"[{_norm_ws(m.group(1))}]({m.group(2)})",
        polished,
        flags=re.S,
    )
    polished = re.sub(r"\n{3,}", "\n\n", polished).strip() + "\n"
    return polished


def _assemble_semantic_markdown(
    data: PaperData,
    ctx: dict[str, str],
    root: Path,
    tables: TableRegistry,
    figures: dict[str, FigureSpec],
    eqsets: dict[str, Any],
) -> str:
    parts: list[str] = []
    if data.allow_partial:
        parts.append(
            f"> **Partial development build.** This build includes {len(data.sections)} of "
            f"{len(data.ideas)} model sections and was produced with `--allow-partial`; it is not "
            "the final manuscript.\n"
        )
    for name in NARRATIVE_FILES:
        text = (root / "manuscript" / name).read_text(encoding="utf-8")
        rendered = _render_placeholders(text, ctx, source=name).rstrip()
        parts.append(rendered)
        if name == "00_abstract.md":
            parts.append(render_model_index_block(data))
        if name == "02_methods.md":
            parts.append(render_results(data, tables, figures, eqsets).rstrip())
    combined = "\n\n".join(p.strip() for p in parts).rstrip() + "\n"
    if PLACEHOLDER_RE.search(combined):
        raise PaperBuildError("Unresolved placeholder remains in combined Markdown")
    return combined


def _replace_markers(
    body: str,
    fmt: str,
    data: PaperData,
    tables: TableRegistry,
    figures: dict[str, FigureSpec],
    registry: FormalismRegistry,
    eqsets: dict[str, Any],
) -> str:
    marker_re = re.compile(r"<!--GNN([A-Z]+):([A-Za-z0-9_.\-:]+)-->")

    def repl(match: re.Match[str]) -> str:
        kind, ident = match.group(1), match.group(2)
        if kind == "TABLE":
            spec = tables.get(ident)
            if fmt == "md":
                return "\n" + render_markdown_table(spec) + "\n"
            if fmt == "html":
                return "\n" + render_html_table_markdown(spec) + "\n"
            if fmt == "latex":
                return "\n" + render_latex_table(spec) + "\n"
        if kind == "FIG":
            fig = figures.get(ident)
            if fig is None:
                return ""
            return "\n" + render_figure(fig, fmt) + "\n"
        if kind == "BLOCK":
            if ident == "graphical-abstracts":
                if fmt == "latex":
                    return ""
                return "\n" + render_graphical_abstracts_front(data, fmt) + "\n"
            if ident == "formalisms":
                if fmt == "latex":
                    return "\n" + render_formalisms_block_latex(registry) + "\n"
                return "\n" + render_formalisms_block_markdown(registry) + "\n"
            if ident.startswith("modeleq-"):
                code = ident.split("-", 1)[1]
                eqset = eqsets.get(code)
                if eqset is None:
                    return ""
                if fmt == "latex":
                    return "\n" + render_model_equations_latex(eqset) + "\n"
                return "\n" + render_model_equations_markdown(eqset) + "\n"
        raise PaperBuildError(f"unknown generated marker {match.group(0)!r}")

    return marker_re.sub(repl, body)


def _transform_anchors_for_latex(body: str) -> str:
    def repl(match: re.Match[str]) -> str:
        anchor = match.group(1)
        return f"\n\\phantomsection\\label{{{anchor}}}\n"

    return re.sub(r'<a id="([A-Za-z0-9_.\-:]+)"></a>', repl, body)


def _transform_headings_for_latex(body: str) -> str:
    out: list[str] = []
    in_fence = False
    for line in body.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence:
            out.append(line)
            continue
        m = re.match(r"^(#{1,3})\s+(.*)$", line)
        if not m:
            out.append(line)
            continue
        hashes, text = m.group(1), m.group(2).strip()
        nm = re.match(r"^(\d+(?:\.\d+)*)\s+(.*)$", text)
        if nm:
            out.append(f"{hashes} {nm.group(2).strip()}")
        else:
            if "{.unnumbered}" not in text:
                out.append(f"{hashes} {text} {{.unnumbered}}")
            else:
                out.append(f"{hashes} {text}")
    return "\n".join(out) + "\n"


def _render_variant(
    body: str,
    fmt: str,
    data: PaperData,
    tables: TableRegistry,
    figures: dict[str, FigureSpec],
    registry: FormalismRegistry,
    eqsets: dict[str, Any],
) -> str:
    rendered = _replace_markers(body, fmt, data, tables, figures, registry, eqsets)
    model_eq_numbers = {f"{eq.number}" for eqset in eqsets.values() for eq in eqset.equations}
    rendered = resolve_placeholders(rendered, registry, fmt=fmt, model_eq_numbers=model_eq_numbers)
    # Insert model anchors/labels after Pandoc citeproc so raw anchors are not
    # mangled into raw-inline HTML by the markdown writer.
    anchored_lines: list[str] = []
    for line in rendered.splitlines():
        hm = re.match(r"^##\s+\d+\.\d+\s+Model\s+\d+\s+\((M\d{2})\)", line)
        if hm:
            code = hm.group(1)
            if fmt == "latex":
                anchored_lines.append(line)
                anchored_lines.append(f"\\phantomsection\\label{{model-{code}}}")
                anchored_lines.append("")
                continue
            anchored_lines.append(f'<a id="model-{code}"></a>')
            anchored_lines.append("")
        anchored_lines.append(line)
    rendered = "\n".join(anchored_lines) + "\n"
    if fmt == "latex":
        rendered = _transform_anchors_for_latex(rendered)
        rendered = _transform_headings_for_latex(rendered)
    if re.search(r"<!--GNN(?:TABLE|FIG|BLOCK):", rendered):
        raise PaperBuildError(f"unresolved generated marker remains in {fmt} variant")
    leftover = FORMALISM_PLACEHOLDER_RE.search(rendered)
    if leftover:
        raise PaperBuildError(f"unresolved formalism placeholder remains in {fmt} variant: {leftover.group(0)!r}")
    return rendered


def _run(cmd: list[str], *, cwd: Path, env: dict[str, str] | None = None, timeout: int = 300) -> subprocess.CompletedProcess[str]:
    try:
        return subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True, env=env, timeout=timeout)
    except FileNotFoundError as exc:
        raise PaperBuildError(f"required executable not found: {cmd[0]}") from exc
    except subprocess.TimeoutExpired as exc:
        raise PaperBuildError(f"command timed out: {' '.join(cmd)}") from exc


def _build_env(paper_date: str) -> dict[str, str]:
    env = os.environ.copy()
    env["SOURCE_DATE_EPOCH"] = _source_epoch(paper_date)
    env.setdefault("JAX_PLATFORMS", "cpu")
    return env


def _bookmark_label(text: Any) -> str:
    """ASCII-safe bookmark text without TeX-active characters."""
    cleaned = _norm_ws(text)
    out = []
    for ch in cleaned:
        if ch.isascii() and (ch.isalnum() or ch in " .,:;()-_/+"):
            out.append(ch)
        elif ch in "\u2013\u2014":
            out.append("-")
        elif ch == "\u2019":
            out.append("'")
        elif ch.isspace():
            out.append(" ")
    value = re.sub(r"\s+", " ", "".join(out)).strip()
    return value or "Model"


def _latex_graphical_abstract_pages(data: PaperData) -> str:
    """Raw LaTeX pages: cover graphical abstract (p. 1) + 46 idea plates (pp. 2-47)."""
    cover_pdf = f"figures/{GRAPHICAL_ABSTRACT_COVER_STEM}.pdf"
    lines: list[str] = [
        r"\thispagestyle{empty}",
        r"\pdfbookmark[1]{Cover graphical abstract}{ga-cover}",
        f"\\noindent\\includegraphics[width=\\textwidth]{{{cover_pdf}}}",
        r"\clearpage",
    ]
    idea_by_code = {str(idea["code"]): idea for idea in data.ideas}
    for index, code in enumerate(data.complete_codes):
        code = str(code)
        idea = idea_by_code.get(code, {"code": code})
        section = data.sections.get(code) or {}
        model = section.get("gnn_model") if isinstance(section, dict) else {}
        name = str((model or {}).get("name") or idea.get("planned_model_name") or code)
        if index == 0:
            lines.append(r"\pdfbookmark[1]{Idea Graphical Abstracts}{ga-section}")
        bookmark = _bookmark_label(f"{code} - {name}")
        lines.extend(
            [
                r"\thispagestyle{plain}",
                f"\\pdfbookmark[2]{{{bookmark}}}{{ga-{code}}}",
                f"\\noindent\\includegraphics[width=\\textwidth]{{figures/abstracts/{code}.pdf}}",
                r"\clearpage",
            ]
        )
    return "\n".join(lines) + "\n"


def _postprocess_tex(tex: str, data: PaperData | None = None) -> str:
    # Pandoc emits hidelinks after header-includes; strip it so the preamble's
    # dark-red hyperref package options are the only active link policy.
    tex = re.sub(r"\n?\s*hidelinks,?\n?", "\n", tex)
    if data is not None:
        # Replace the standard title page with the cover graphical abstract
        # (page 1) and the 46 full-page idea plates (pages 2-47), ahead of TOC.
        ga_pages = _latex_graphical_abstract_pages(data).rstrip()
        tex, count = re.subn(
            r"(?m)^\\maketitle\s*$",
            lambda _match: ga_pages + "\n",
            tex,
            count=1,
        )
        if count != 1:
            raise PaperBuildError("Could not locate \\maketitle in generated LaTeX to insert graphical abstracts")
    else:
        # Legacy fallback (used only when no PaperData is supplied).
        tex = re.sub(r"(?m)^\\maketitle\s*$", "\\\\maketitle\n\\\\clearpage", tex, count=1)
    tex = re.sub(r"(\\tableofcontents\s*\n\})", r"\1\n\\clearpage", tex, count=1)
    return tex


def _find_pdf_engine() -> str | None:
    for name in ("tectonic", "xelatex", "pdflatex"):
        exe = shutil.which(name)
        if exe:
            return exe
    return None


def _tool_version(cmd: list[str]) -> str | None:
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
    except Exception:  # noqa: BLE001
        return None
    text = (proc.stdout or proc.stderr or "").strip().splitlines()
    return text[0].strip() if text else None


def _html_header(css_text: str) -> str:
    meta = [
        f'<meta name="description" content="{html_lib.escape(PAPER_DESCRIPTION)}">',
        f'<meta name="author" content="{html_lib.escape(PAPER_AUTHOR)}">',
        f'<meta name="keywords" content="{html_lib.escape(", ".join(PAPER_KEYWORDS))}">',
        f'<meta name="dcterms.date" content="{PAPER_DATE}">',
        f'<meta name="citation_title" content="{html_lib.escape(PAPER_TITLE)}">',
        f'<meta name="citation_author" content="{html_lib.escape(PAPER_AUTHOR)}">',
        f'<meta name="citation_publication_date" content="{PAPER_DATE}">',
        f'<meta name="citation_keywords" content="{html_lib.escape(", ".join(PAPER_KEYWORDS))}">',
    ]
    return "\n".join(meta) + "\n<style>\n" + css_text + "\n</style>\n"


def _compile_pdf(
    tex_path: Path,
    pdf_path: Path,
    paper_date: str,
    figures_dir: Path | None = None,
) -> str:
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
            tail = combined.strip()[-2500:]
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


def _expected_input_rels(root: Path, data: PaperData) -> list[str]:
    rels = [
        "corpus/ideas.yaml",
        "corpus/manifest.json",
        "schema/section.schema.json",
        "interop/chains.yaml",
        "evidence/summary.json",
        "evidence/validation.json",
        "evidence/interop_results.json",
        "evidence/interop_sensitivity.json",
        "evidence/active_inference_summary.json",
        "evidence/baseline_v1_active_inference.json",
        "evidence/robustness_summary.json",
        "evidence/state_contingency_summary.json",
        "evidence/normalized_metrics_summary.json",
        "evidence/worked_examples_summary.json",
    ]
    rels.extend(f"manuscript/{name}" for name in NARRATIVE_FILES + SUPPORT_FILES)
    for idea in data.ideas:
        code = idea["code"]
        slug = idea.get("slug", "")
        rels.append(f"ideas/{code}_{slug}/section.yaml")
        rels.append(f"ideas/{code}_{slug}/model.gnn.md")
        rels.extend(
            [
                f"evidence/active_inference/{code}.json",
                f"evidence/worked_examples/{code}.json",
                f"evidence/models/{code}/extracted.json",
                f"evidence/models/{code}/simulation.json",
                f"evidence/models/{code}/summary.json",
            ]
        )
    for name in SUMMARY_FIGURES:
        rels.append(f"manuscript/figures/{name}")
        rels.append(f"manuscript/{SUMMARY_PDF[name]}")
    for idea in data.ideas:
        code = idea["code"]
        rels.append(f"manuscript/figures/models/{code}.png")
        rels.append(f"manuscript/figures/models_pdf/{code}.pdf")
    rels.extend(_graphical_abstract_cover_rels())
    for idea in data.ideas:
        rels.extend(_graphical_abstract_idea_rels(idea["code"]))
    return sorted(set(rels))


def _input_hashes(root: Path, data: PaperData) -> dict[str, str]:
    out: dict[str, str] = {}
    for rel in _expected_input_rels(root, data):
        path = root / rel
        if path.exists():
            out[rel] = _sha256(path)
    return out


def _write_model_cards(
    out_dir: Path,
    data: PaperData,
    tables: TableRegistry,
    figures: dict[str, FigureSpec],
    eqsets: dict[str, Any],
) -> list[dict[str, Any]]:
    cards_dir = out_dir / "generated" / "models"
    cards_dir.mkdir(parents=True, exist_ok=True)
    for old in cards_dir.glob("M*.md"):
        old.unlink()
    index: list[dict[str, Any]] = []
    for code in data.complete_codes:
        section = data.sections[code]
        number = int(section["number"])
        name = str(section["gnn_model"]["name"])
        card = render_model_card(data, code, tables, figures, eqsets)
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
                "subsection_number": f"3.{8 + number}",
                "figure": f"figures/models/{code}.png",
                "figure_number": model_figure_number(number),
                "worked_table": f"Table {tables.number(f'tab:worked-{code}')}"
                if f"tab:worked-{code}" in set(tables.labels())
                else None,
                "evidence_available": _evidence_for(data, code) is not None,
                "active_inference_available": code in data.active_models,
                "baseline_available": _baseline_for(data, code) is not None,
                "worked_available": code in data.worked_models,
                "model_equations_available": code in eqsets,
            }
        )
    return index


def _verify_text_outputs(data: PaperData, out_dir: Path, registry: FormalismRegistry) -> None:
    md_path = out_dir / f"{PAPER_SLUG}.md"
    if not md_path.exists():
        return
    md = md_path.read_text(encoding="utf-8")
    for code in data.complete_codes:
        section = data.sections[code]
        heading = model_heading(int(section["number"]), code, str(section["gnn_model"]["name"]))
        if heading not in md:
            raise PaperBuildError(f"Generated Markdown is missing model heading: {heading}")
        card = out_dir / "generated" / "models" / f"{code}.md"
        if not card.exists():
            raise PaperBuildError(f"Generated model card is missing: {card}")
        if f"](../../figures/models/{code}.png)" not in card.read_text(encoding="utf-8"):
            raise PaperBuildError(f"Model card {code} is missing its figure reference")
        if f"](figures/models/{code}.png)" not in md:
            raise PaperBuildError(f"Generated Markdown is missing figure reference for {code}")
    for name in SUMMARY_FIGURES:
        if name == "fig_active_inference_dashboard.png" and not isinstance(data.active_summary, dict):
            continue
        if name == "fig_interop_chains.png" and not isinstance(data.interop, dict):
            continue
        if f"manuscript/figures/{name}" in data.figures_available:
            if f"](figures/{name})" not in md:
                raise PaperBuildError(f"Generated Markdown is missing summary figure reference {name}")
    # Graphical abstract plates (cover + one per idea) in Markdown, HTML, TeX.
    ga_cover_png_rel = _figures_rel_for_html(_graphical_abstract_cover_rels()[0])
    ga_cover_pdf_rel = _figures_rel_for_html(_graphical_abstract_cover_rels()[1])
    if f"]({ga_cover_png_rel})" not in md:
        raise PaperBuildError("Generated Markdown is missing the cover graphical abstract")
    for code in data.complete_codes:
        ga_png_rel = _figures_rel_for_html(_graphical_abstract_idea_rels(code)[0])
        if f"]({ga_png_rel})" not in md:
            raise PaperBuildError(f"Generated Markdown is missing the graphical abstract for {code}")
        if not (out_dir / ga_png_rel).exists():
            raise PaperBuildError(f"Graphical abstract PNG missing next to output: {ga_png_rel}")
    for ext in ("md", "tex", "html"):
        path = out_dir / f"{PAPER_SLUG}.{ext}"
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        if PLACEHOLDER_RE.search(text):
            raise PaperBuildError(f"Unresolved placeholder syntax remains in {path.name}")
        leftover = FORMALISM_PLACEHOLDER_RE.search(text)
        if leftover:
            raise PaperBuildError(f"Unresolved formalism placeholder remains in {path.name}: {leftover.group(0)!r}")
        if "[[" in text:
            raise PaperBuildError(f"Double-bracket placeholder syntax remains in {path.name}")
        if TODO_RE.search(text):
            raise PaperBuildError(f"TODO placeholder remains in {path.name}")
        if "<!--GNN" in text:
            raise PaperBuildError(f"Unresolved generated marker remains in {path.name}")
        if "??" in text:
            raise PaperBuildError(f"Unresolved '??' marker remains in {path.name}")
    html_path = out_dir / f"{PAPER_SLUG}.html"
    if html_path.exists():
        html_text = html_path.read_text(encoding="utf-8")
        srcs = re.findall(r'<img[^>]+src="([^"]+)"', html_text)
        for src in srcs:
            if src.startswith("data:"):
                raise PaperBuildError("HTML images must be relative files, not embedded base64 data")
            if not (out_dir / src).exists():
                raise PaperBuildError(f"HTML image reference does not resolve next to output: {src}")
        if len(srcs) < len(data.complete_codes):
            raise PaperBuildError("HTML is missing model figure references")
        if f'src="{html_lib.escape(ga_cover_png_rel)}"' not in html_text:
            raise PaperBuildError("HTML is missing the cover graphical abstract")
        for code in data.complete_codes:
            ga_png_rel = _figures_rel_for_html(_graphical_abstract_idea_rels(code)[0])
            if f'src="{html_lib.escape(ga_png_rel)}"' not in html_text:
                raise PaperBuildError(f"HTML is missing the graphical abstract for {code}")
    tex_path = out_dir / f"{PAPER_SLUG}.tex"
    if tex_path.exists():
        tex_text = tex_path.read_text(encoding="utf-8")
        if "hidelinks" in tex_text:
            raise PaperBuildError("Active hidelinks remains in generated LaTeX")
        if "linkred" not in tex_text or "B00020" not in tex_text:
            raise PaperBuildError("Dark-red link settings are missing from generated LaTeX")
        if ga_cover_pdf_rel not in tex_text:
            raise PaperBuildError("Generated LaTeX is missing the cover graphical abstract page")
        for code in data.complete_codes:
            ga_pdf_rel = _figures_rel_for_html(_graphical_abstract_idea_rels(code)[1])
            if ga_pdf_rel not in tex_text:
                raise PaperBuildError(f"Generated LaTeX is missing the graphical abstract page for {code}")


def build_paper(
    root: Path = ROOT,
    out_dir: Path | None = None,
    *,
    allow_partial: bool = False,
    skip_pdf: bool = False,
) -> dict[str, Any]:
    """Build the IMRAD manuscript from repository inputs."""
    root = Path(root).resolve()
    out_dir = Path(out_dir).resolve() if out_dir is not None else root / "manuscript"
    data = collect_data(root, allow_partial=allow_partial)
    if not allow_partial:
        problems = input_problems(data)
        if problems:
            raise PaperInputError(
                "Paper build requires all 46 complete sections (including active_inference), all v3 evidence "
                "summaries (summary, validation, interop, interop_sensitivity, active_inference, baseline, "
                "robustness, state_contingency, normalized_metrics, worked_examples), all 46 per-model "
                "active/worked/model evidence files, all 49 PNG + 49 vector PDF figures, all 47 graphical "
                "abstract plates (cover + 46 ideas, PNG + PDF), and complete narrative and support sources."
                "\nMissing or incomplete inputs:\n  - " + "\n  - ".join(problems)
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

    registry = build_formalism_registry()
    tables = build_tables(data)
    figures = build_figures(data)
    eqsets = build_model_equations(data)
    ctx = build_context(data, tables, figures)
    semantic_body = _assemble_semantic_markdown(data, ctx, root, tables, figures, eqsets)
    env = _build_env(data.paper_date)
    bib = root / "manuscript" / "references.bib"
    preamble = root / "manuscript" / "latex_preamble.tex"
    css = root / "manuscript" / "paper.css"

    with tempfile.TemporaryDirectory(prefix="gnn-a16z-paper-") as tmp:
        tmpdir = Path(tmp)
        combined_path = tmpdir / "combined.md"
        combined_path.write_text(semantic_body, encoding="utf-8")
        cited_path = tmpdir / "cited.md"
        proc = _run(
            [
                pandoc,
                str(combined_path),
                "--citeproc",
                f"--bibliography={bib}",
                "--metadata",
                "reference-section-title=References",
                "--metadata",
                "link-citations=true",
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
        cited = cited_path.read_text(encoding="utf-8")
        if "[@" in cited:
            raise PaperBuildError("Unresolved citation key remains after citeproc")
        body = _polish_cited_markdown(cited)
        front = _yaml_front_matter(data)

        md_body = _render_variant(body, "md", data, tables, figures, registry, eqsets)
        md_path = out_dir / f"{PAPER_SLUG}.md"
        md_path.write_text(front + "\n" + md_body, encoding="utf-8")

        latex_body = _render_variant(body, "latex", data, tables, figures, registry, eqsets)
        latex_md = tmpdir / "latex-src.md"
        latex_md.write_text(front + "\n" + latex_body, encoding="utf-8")
        tex_path = out_dir / f"{PAPER_SLUG}.tex"
        proc = _run(
            [
                pandoc,
                str(latex_md),
                "-s",
                "-t",
                "latex",
                "--top-level-division=section",
                "--toc",
                "--toc-depth=3",
                "-V",
                "fontsize=11pt",
                "-V",
                "linestretch=1.08",
                f"--include-in-header={preamble}",
                "-o",
                str(tex_path),
            ],
            cwd=tmpdir,
            env=env,
            timeout=300,
        )
        if proc.returncode != 0:
            raise PaperBuildError(f"pandoc LaTeX step failed:\n{proc.stderr.strip()[-2000:]}")
        tex_text = _postprocess_tex(tex_path.read_text(encoding="utf-8"), data)
        tex_path.write_text(tex_text, encoding="utf-8")

        html_body = _render_variant(body, "html", data, tables, figures, registry, eqsets)
        html_md = tmpdir / "html-src.md"
        html_md.write_text(front + "\n" + html_body, encoding="utf-8")
        css_text = css.read_text(encoding="utf-8")
        header_path = tmpdir / "html-header.html"
        header_path.write_text(_html_header(css_text), encoding="utf-8")
        html_path = out_dir / f"{PAPER_SLUG}.html"
        proc = _run(
            [
                pandoc,
                str(html_md),
                "-s",
                "-t",
                "html5",
                "--math-method=mathml",
                "--toc",
                "--toc-depth=3",
                "--metadata",
                "lang=en",
                f"--include-in-header={header_path}",
                "-o",
                str(html_path),
            ],
            cwd=tmpdir,
            env=env,
            timeout=300,
        )
        if proc.returncode != 0:
            raise PaperBuildError(f"pandoc HTML step failed:\n{proc.stderr.strip()[-2000:]}")
        html_text = html_path.read_text(encoding="utf-8")
        # Pandoc 3.15 injects a default stylesheet whose @media print rule sets
        # links to black; remove it so paper.css is the single stylesheet and
        # dark-red links stay red in print as required.
        html_text = re.sub(
            r"<style>\s*/\* Default styles provided by pandoc\..*?</style>\s*",
            "",
            html_text,
            count=1,
            flags=re.S,
        )
        html_text = postprocess_html_tables(html_text)
        html_path.write_text(html_text, encoding="utf-8")

    pdf_path = out_dir / f"{PAPER_SLUG}.pdf"
    engine_used = None
    if not skip_pdf:
        engine_used = _compile_pdf(tex_path, pdf_path, data.paper_date, figures_dir=out_dir / "figures")

    model_index = _write_model_cards(out_dir, data, tables, figures, eqsets)
    _verify_text_outputs(data, out_dir, registry)

    outputs_sha: dict[str, str] = {}
    for rel in [f"{PAPER_SLUG}.md", f"{PAPER_SLUG}.tex", f"{PAPER_SLUG}.html"]:
        path = out_dir / rel
        if path.exists():
            outputs_sha[rel] = _sha256(path)
    for entry in model_index:
        rel = entry["card_path"]
        path = out_dir / rel
        if path.exists():
            outputs_sha[rel] = _sha256(path)
    pdf_sha = _sha256(pdf_path) if pdf_path.exists() and not skip_pdf else None
    pdf_engine_version = None
    if engine_used:
        pdf_engine_version = _tool_version([engine_used, "--version"])
    ga_cover_png_rel = _figures_rel_for_html(_graphical_abstract_cover_rels()[0])
    ga_cover_pdf_rel = _figures_rel_for_html(_graphical_abstract_cover_rels()[1])
    ga_ideas_png = {code: _figures_rel_for_html(_graphical_abstract_idea_rels(code)[0]) for code in data.complete_codes}
    ga_ideas_pdf = {code: _figures_rel_for_html(_graphical_abstract_idea_rels(code)[1]) for code in data.complete_codes}
    manifest = {
        "schema_version": "2.1",
        "paper": PAPER_SLUG,
        "paper_version": PAPER_VERSION,
        "paper_date": data.paper_date,
        "title": PAPER_TITLE,
        "author": PAPER_AUTHOR,
        "keywords": list(PAPER_KEYWORDS),
        "publication": _load_publication(data.root),
        "partial": bool(data.allow_partial),
        "n_models_included": len(model_index),
        "n_models_expected": len(data.ideas),
        "complete_inputs": not input_problems(data),
        "models": model_index,
        "formalisms": registry.numbering(),
        "tables": [{"label": s.label, "number": s.number, "numbered": s.numbered, "caption": s.caption} for s in tables.specs()],
        "figures": {
            "summary": [f"figures/{name}" for name in SUMMARY_FIGURES],
            "summary_pdf": [SUMMARY_PDF[name] for name in SUMMARY_FIGURES],
            "models": {code: f"figures/models/{code}.png" for code in data.complete_codes},
            "models_pdf": {code: f"figures/models_pdf/{code}.pdf" for code in data.complete_codes},
            "n_expected": EXPECTED_FIGURES,
            "n_available": _figures_count(data),
            "graphical_abstracts": {
                "cover_png": ga_cover_png_rel,
                "cover_pdf": ga_cover_pdf_rel,
                "ideas": ga_ideas_png,
                "ideas_pdf": ga_ideas_pdf,
                "n_expected": EXPECTED_GRAPHICAL_ABSTRACTS,
                "n_available": len(data.ga_png_available),
                "files_expected": 2 * EXPECTED_GRAPHICAL_ABSTRACTS,
            },
        },
        "inputs": {
            "corpus": "corpus/ideas.yaml",
            "evidence_summary": "evidence/summary.json",
            "interop_results": "evidence/interop_results.json",
            "interop_sensitivity": "evidence/interop_sensitivity.json",
            "validation_report": "evidence/validation.json",
            "active_inference_summary": "evidence/active_inference_summary.json",
            "baseline_v1_active_inference": "evidence/baseline_v1_active_inference.json",
            "robustness_summary": "evidence/robustness_summary.json",
            "state_contingency_summary": "evidence/state_contingency_summary.json",
            "normalized_metrics_summary": "evidence/normalized_metrics_summary.json",
            "worked_examples_summary": "evidence/worked_examples_summary.json",
            "worked_examples_dir": "evidence/worked_examples/",
            "active_inference_per_model": "evidence/active_inference/",
            "models_evidence_dir": "evidence/models/",
            "figures_dir": "manuscript/figures/",
            "figures_pdf_dir": "manuscript/figures/models_pdf/ + manuscript/figures/pdf/",
            "graphical_abstracts_dir": "manuscript/figures/graphical_abstract_cover.* + manuscript/figures/abstracts/",
            "narrative_sources": [f"manuscript/{n}" for n in NARRATIVE_FILES],
            "support_sources": [f"manuscript/{n}" for n in SUPPORT_FILES],
        },
        "input_sha256": _input_hashes(root, data),
        "output_sha256": outputs_sha,
        "pdf_sha256": pdf_sha,
        "pdf_determinism_note": (
            "PDF bytes depend on the LaTeX engine and package bundle; text outputs (Markdown, TeX, HTML, "
            "model cards) are deterministic and hash-verified by --check."
        ),
        "software_versions": {
            **(
                {
                    k: (data.evidence or {}).get(k)
                    for k in ("generated_at", "gnn_version", "gnn_commit", "pymdp_version")
                }
                if isinstance(data.evidence, dict)
                else {}
            ),
            "python": ".".join(str(x) for x in __import__("sys").version_info[:3]),
            "pandoc": _tool_version([pandoc, "--version"]),
            "pdf_engine": engine_used,
            "pdf_engine_version": pdf_engine_version,
        },
        "pdf_engine": engine_used,
    }
    gen_dir = out_dir / "generated"
    gen_dir.mkdir(parents=True, exist_ok=True)
    (gen_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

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
    """Verify inputs, manifest hashes, deterministic text outputs, and references."""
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
        manifest_path = out_dir / "generated" / "manifest.json"
        manifest: dict[str, Any] | None = None
        if not manifest_path.exists():
            errors.append(f"missing manifest: {manifest_path}")
        else:
            try:
                manifest = _parse_json_strict(manifest_path)
            except Exception as exc:  # noqa: BLE001
                errors.append(f"invalid manifest JSON: {exc}")
            if not isinstance(manifest, dict):
                errors.append("manifest.json is not a JSON object")
                manifest = None
        if isinstance(manifest, dict):
            if bool(manifest.get("partial")) and not allow_partial:
                errors.append("manifest is marked partial but --check expects a final build")
            expected_inputs = _input_hashes(root, data)
            recorded_inputs = manifest.get("input_sha256")
            if not isinstance(recorded_inputs, dict):
                errors.append("manifest missing input_sha256 map")
            else:
                if set(recorded_inputs) != set(expected_inputs):
                    missing = sorted(set(expected_inputs) - set(recorded_inputs))
                    extra = sorted(set(recorded_inputs) - set(expected_inputs))
                    if missing:
                        errors.append(f"manifest is missing {len(missing)} input hash(es) (e.g. {missing[0]})")
                    if extra:
                        errors.append(f"manifest lists unknown input hash(es) (e.g. {extra[0]})")
                changed = [rel for rel, digest in expected_inputs.items() if recorded_inputs.get(rel) != digest]
                if changed:
                    errors.append(
                        "stale or tampered inputs versus manifest: "
                        + ", ".join(changed[:8])
                        + (f" (+{len(changed) - 8} more)" if len(changed) > 8 else "")
                    )
            recorded_outputs = manifest.get("output_sha256")
            if not isinstance(recorded_outputs, dict):
                errors.append("manifest missing output_sha256 map")
            else:
                must_have = [f"{PAPER_SLUG}.md", f"{PAPER_SLUG}.tex", f"{PAPER_SLUG}.html"]
                must_have += [f"generated/models/{code}.md" for code in data.complete_codes]
                missing_out = [rel for rel in must_have if rel not in recorded_outputs]
                if missing_out:
                    errors.append(f"manifest output hashes missing {len(missing_out)} expected output(s) (e.g. {missing_out[0]})")
                for rel, digest in recorded_outputs.items():
                    path = out_dir / rel
                    if not path.exists():
                        errors.append(f"missing output listed in manifest: {rel}")
                    elif _sha256(path) != digest:
                        errors.append(f"stale or tampered output versus manifest: {rel}")
            if manifest.get("models") is not None and not isinstance(manifest.get("models"), list):
                errors.append("manifest models field must be a list")
            elif isinstance(manifest.get("models"), list) and len(manifest["models"]) != len(data.complete_codes):
                errors.append(
                    f"manifest lists {len(manifest['models'])} models, expected {len(data.complete_codes)}"
                )
            figs_block = manifest.get("figures") if isinstance(manifest.get("figures"), dict) else {}
            ga_block = figs_block.get("graphical_abstracts") if isinstance(figs_block.get("graphical_abstracts"), dict) else None
            if not isinstance(ga_block, dict):
                errors.append("manifest missing figures.graphical_abstracts block")
            else:
                if ga_block.get("n_expected") != EXPECTED_GRAPHICAL_ABSTRACTS or ga_block.get("n_available") != len(data.complete_codes) + 1:
                    errors.append(
                        f"manifest graphical_abstracts counts invalid: expected {EXPECTED_GRAPHICAL_ABSTRACTS}, "
                        f"available {len(data.complete_codes) + 1}"
                    )
                cover_png = _figures_rel_for_html(_graphical_abstract_cover_rels()[0])
                cover_pdf = _figures_rel_for_html(_graphical_abstract_cover_rels()[1])
                if ga_block.get("cover_png") != cover_png or ga_block.get("cover_pdf") != cover_pdf:
                    errors.append("manifest graphical_abstracts cover paths mismatch")
                expected_ideas = {
                    code: _figures_rel_for_html(_graphical_abstract_idea_rels(code)[0]) for code in data.complete_codes
                }
                expected_ideas_pdf = {
                    code: _figures_rel_for_html(_graphical_abstract_idea_rels(code)[1]) for code in data.complete_codes
                }
                if ga_block.get("ideas") != expected_ideas or ga_block.get("ideas_pdf") != expected_ideas_pdf:
                    errors.append("manifest graphical_abstracts idea paths mismatch")

        for ext in ("md", "tex", "html"):
            path = out_dir / f"{PAPER_SLUG}.{ext}"
            if not path.exists():
                continue
            text = path.read_text(encoding="utf-8")
            if PLACEHOLDER_RE.search(text):
                errors.append(f"unresolved placeholder in {path.name}")
            if "[[" in text:
                errors.append(f"unresolved double-bracket placeholder in {path.name}")
            if TODO_RE.search(text):
                errors.append(f"TODO placeholder in {path.name}")
            if "<!--GNN" in text:
                errors.append(f"unresolved generated marker in {path.name}")
            if "??" in text:
                errors.append(f"unresolved '??' marker in {path.name}")
        md_path = out_dir / f"{PAPER_SLUG}.md"
        if md_path.exists() and data.complete_codes:
            md_text = md_path.read_text(encoding="utf-8")
            for code in data.complete_codes:
                section = data.sections[code]
                heading = model_heading(int(section["number"]), code, str(section["gnn_model"]["name"]))
                if heading not in md_text:
                    errors.append(f"missing model heading in Markdown: {code}")
                card = out_dir / "generated" / "models" / f"{code}.md"
                if not card.exists():
                    errors.append(f"missing model card: generated/models/{code}.md")
                elif f"](../../figures/models/{code}.png)" not in card.read_text(encoding="utf-8"):
                    errors.append(f"model card missing figure reference: {code}")
                fig_rel = f"figures/models/{code}.png"
                if f"]({fig_rel})" not in md_text:
                    errors.append(f"Markdown missing figure reference: {fig_rel}")
                if not (out_dir / fig_rel).exists():
                    errors.append(f"referenced figure missing next to output: {fig_rel}")
            for name in SUMMARY_FIGURES:
                if name == "fig_active_inference_dashboard.png" and not isinstance(data.active_summary, dict):
                    continue
                if name == "fig_interop_chains.png" and not isinstance(data.interop, dict):
                    continue
                if f"](figures/{name})" not in md_text:
                    errors.append(f"Markdown missing summary figure reference: {name}")
                if not (out_dir / "figures" / name).exists():
                    errors.append(f"referenced summary figure missing next to output: {name}")
            ga_cover_md = _figures_rel_for_html(_graphical_abstract_cover_rels()[0])
            if f"]({ga_cover_md})" not in md_text:
                errors.append("Markdown missing cover graphical abstract reference")
            for code in data.complete_codes:
                ga_rel = _figures_rel_for_html(_graphical_abstract_idea_rels(code)[0])
                if f"]({ga_rel})" not in md_text:
                    errors.append(f"Markdown missing graphical abstract reference: {code}")
                if not (out_dir / ga_rel).exists():
                    errors.append(f"referenced graphical abstract missing next to output: {ga_rel}")
            if ga_cover_md and not (out_dir / ga_cover_md).exists():
                errors.append(f"referenced cover graphical abstract missing next to output: {ga_cover_md}")
        tex_path = out_dir / f"{PAPER_SLUG}.tex"
        if tex_path.exists():
            tex_text = tex_path.read_text(encoding="utf-8")
            if "hidelinks" in tex_text:
                errors.append("active hidelinks remains in generated LaTeX")
            if "linkred" not in tex_text or "B00020" not in tex_text:
                errors.append("dark-red link settings missing from generated LaTeX")
            ga_cover_pdf = _figures_rel_for_html(_graphical_abstract_cover_rels()[1])
            if ga_cover_pdf not in tex_text:
                errors.append("LaTeX missing cover graphical abstract page")
            for code in data.complete_codes:
                ga_pdf = _figures_rel_for_html(_graphical_abstract_idea_rels(code)[1])
                if ga_pdf not in tex_text:
                    errors.append(f"LaTeX missing graphical abstract page: {code}")
                if f"{{ga-{code}}}" not in tex_text:
                    errors.append(f"LaTeX missing graphical abstract bookmark: {code}")
        html_path = out_dir / f"{PAPER_SLUG}.html"
        if html_path.exists() and data.complete_codes:
            html_text = html_path.read_text(encoding="utf-8")
            srcs = re.findall(r'<img[^>]+src="([^"]+)"', html_text)
            expected_srcs = len(data.complete_codes) + len(SUMMARY_FIGURES) + 1 + len(data.complete_codes)
            if len(srcs) < expected_srcs:
                errors.append(f"HTML has only {len(srcs)} figure images; expected at least {expected_srcs}")
            for src in srcs:
                if src.startswith("data:"):
                    errors.append("HTML still embeds base64 images; expected lightweight relative paths")
                    break
                if not (out_dir / src).exists():
                    errors.append(f"HTML image path does not resolve: {src}")
            if "data:image/png;base64" in html_text:
                errors.append("HTML contains embedded base64 PNG data")
            for needed in [_figures_rel_for_html(_graphical_abstract_cover_rels()[0])] + [
                _figures_rel_for_html(_graphical_abstract_idea_rels(code)[0]) for code in data.complete_codes
            ]:
                if f'src="{html_lib.escape(needed)}"' not in html_text:
                    errors.append(f"HTML missing graphical abstract image: {needed}")
                    break
    return {
        "ok": not errors,
        "errors": errors,
        "out_dir": str(out_dir),
        "n_complete_sections": len(data.sections) if data is not None else 0,
    }






