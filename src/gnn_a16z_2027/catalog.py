"""Deterministic catalog and README generation for gnn-a16z-2027.

Reads the frozen corpus (``corpus/ideas.yaml``), each idea's structured section
(``ideas/Mxx_<slug>/section.yaml``), and the committed v2 Active Inference
analysis under ``evidence/`` and renders two kinds of generated files:

- ``ideas/Mxx_<slug>/README.md`` for every complete idea section;
- ``ideas/README.md``, the catalog/index of all 46 planned ideas plus the
  baseline-versus-refined Active Inference diagnostics.

Rendering is deterministic and byte-stable: no timestamps, no environment
paths, rows ordered by frozen idea number, and table cells with collapsed
whitespace and escaped pipes. ``check_repo`` compares expected output with the
files on disk without writing. Only files carrying ``GENERATED_MARKER`` are
ever overwritten.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .paths import ROOT, load_yaml

GENERATED_MARKER = (
    "<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml "
    "and ideas/*/section.yaml. Do not edit by hand. -->"
)
EXPECTED_IDEA_COUNT = 46

REQUIRED_SECTION_KEYS = (
    "schema_version",
    "code",
    "number",
    "slug",
    "part",
    "part_title",
    "section",
    "title",
    "contributors",
    "contributor_team",
    "source",
    "idea_kind",
    "call_to_builders",
    "thesis",
    "request_or_prediction",
    "mechanism",
    "bottleneck",
    "gnn_model",
    "interoperability",
    "evaluation",
    "assumptions_and_limits",
)

REQUIRED_SOURCE_KEYS = ("url", "anchor", "published", "heading", "excerpt")
REQUIRED_GNN_KEYS = (
    "name",
    "model_class",
    "decision_maker",
    "hidden_states",
    "observations",
    "actions",
    "preference",
    "dynamics",
    "prior",
    "key_tradeoff",
    "horizon",
)
REQUIRED_PORT_KEYS = ("port", "semantic_type", "description")
REQUIRED_TRIPLE_FIELDS = ("index", "name", "meaning")
# Minimum prose lengths and order come from schema/section.schema.json.
ACTIVE_INFERENCE_FIELDS = (
    ("inference_problem", 60),
    ("epistemic_value", 50),
    ("pragmatic_value", 50),
    ("policy_reading", 50),
)
REFINED_LABEL = "v2_refined"
BASELINE_LABEL = "v1_baseline"
SUMMARY_COUNT_KEYS = (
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
    "max_efe_recomputation_error",
)


class CatalogError(RuntimeError):
    """Raised when the corpus cannot be loaded or a section cannot be rendered."""


@dataclass(frozen=True)
class CatalogState:
    """Corpus metadata plus the complete sections available under a root."""

    ideas: list[dict[str, Any]]
    sections: dict[str, dict[str, Any]]
    skipped: dict[str, str]


@dataclass(frozen=True)
class ActiveInferenceEvidence:
    """Committed v2 Active Inference analysis found under a repository root.

    Every part is optional: development fixtures may ship only some of the
    files. Renderers omit what is missing instead of inventing values.
    """

    refined: dict[str, Any] | None = None
    baseline: dict[str, Any] | None = None
    models: Mapping[str, dict[str, Any]] = field(default_factory=dict)
    warnings: tuple[str, ...] = ()

    def baseline_model(self, code: str) -> dict[str, Any] | None:
        """Return the compact baseline-summary entry for ``code``, if any."""
        models = (self.baseline or {}).get("models")
        entry = models.get(code) if isinstance(models, Mapping) else None
        return entry if isinstance(entry, dict) else None


@dataclass
class BuildResult:
    """Outcome of a build or check run."""

    mode: str
    ok: bool = True
    written: list[str] = field(default_factory=list)
    unchanged: list[str] = field(default_factory=list)
    stale: list[str] = field(default_factory=list)
    missing: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    considered: list[str] = field(default_factory=list)


# ---------------------------------------------------------------------------
# Loading and completeness


def _contains_placeholder(value: Any) -> bool:
    if isinstance(value, str):
        return "TODO" in value or value.strip() in {"", "TBD", "pending"}
    if isinstance(value, list):
        return not value or any(_contains_placeholder(item) for item in value)
    if isinstance(value, dict):
        return not value or any(_contains_placeholder(item) for item in value.values())
    return False


def section_incompleteness(section: Any) -> str | None:
    """Return a short reason if a section is not renderable, else ``None``.

    This is a lightweight shape/placeholder check for catalog generation; full
    JSON Schema and metadata validation live in ``gnn_a16z_2027.validate``.
    """
    if not isinstance(section, dict):
        return "not a mapping"
    missing = [key for key in REQUIRED_SECTION_KEYS if key not in section]
    if missing:
        return f"missing keys: {', '.join(missing)}"

    source = section.get("source")
    if not isinstance(source, dict) or any(key not in source for key in REQUIRED_SOURCE_KEYS):
        return "source block incomplete"

    model = section.get("gnn_model")
    if not isinstance(model, dict) or any(key not in model for key in REQUIRED_GNN_KEYS):
        return "gnn_model block incomplete"
    for key in ("hidden_states", "observations", "actions"):
        items = model.get(key)
        if not isinstance(items, list) or len(items) != 3:
            return f"gnn_model.{key} must contain exactly 3 entries"
        for item in items:
            if not isinstance(item, dict) or any(field_name not in item for field_name in REQUIRED_TRIPLE_FIELDS):
                return f"gnn_model.{key} entries need {', '.join(REQUIRED_TRIPLE_FIELDS)}"

    interop = section.get("interoperability")
    if not isinstance(interop, dict):
        return "interoperability block incomplete"
    for key in ("consumes", "exposes"):
        ports = interop.get(key)
        if not isinstance(ports, list) or not ports:
            return f"interoperability.{key} must be a non-empty list"
        for port in ports:
            if not isinstance(port, dict) or any(field_name not in port for field_name in REQUIRED_PORT_KEYS):
                return f"interoperability.{key} entries need {', '.join(REQUIRED_PORT_KEYS)}"

    evaluation = section.get("evaluation")
    if not isinstance(evaluation, dict) or any(
        key not in evaluation for key in ("success_signal", "failure_signal", "observable_metrics")
    ):
        return "evaluation block incomplete"
    metrics = evaluation.get("observable_metrics")
    if not isinstance(metrics, list) or not metrics:
        return "evaluation.observable_metrics must be a non-empty list"

    for key in ("contributors", "mechanism", "assumptions_and_limits"):
        items = section.get(key)
        if not isinstance(items, list) or not items:
            return f"{key} must be a non-empty list"

    active = section.get("active_inference")
    if not isinstance(active, dict):
        return "active_inference block incomplete"
    unexpected = sorted(set(active) - {key for key, _ in ACTIVE_INFERENCE_FIELDS})
    if unexpected:
        return f"active_inference has unexpected keys: {', '.join(unexpected)}"
    for key, minimum in ACTIVE_INFERENCE_FIELDS:
        value = active.get(key)
        if not isinstance(value, str) or not value.strip():
            return f"active_inference.{key} must be a non-empty string"
        if "TODO" in value or "TBD" in value:
            return "active_inference contains TODO/placeholder values"
        if len(value.strip()) < minimum:
            return f"active_inference.{key} must be at least {minimum} characters"

    if _contains_placeholder(section):
        return "contains TODO/placeholder values"
    return None


def load_corpus_ideas(root: Path = ROOT) -> list[dict[str, Any]]:
    """Load the frozen 46-idea corpus, sorted by frozen number."""
    path = root / "corpus" / "ideas.yaml"
    try:
        data = load_yaml(path)
    except FileNotFoundError as exc:
        raise CatalogError(f"missing corpus file: {path}") from exc
    except Exception as exc:  # noqa: BLE001 - surface any YAML error as a catalog error
        raise CatalogError(f"cannot parse corpus file {path}: {exc}") from exc
    ideas = data.get("ideas") if isinstance(data, dict) else None
    if not isinstance(ideas, list):
        raise CatalogError(f"{path} has no 'ideas' list")
    if len(ideas) != EXPECTED_IDEA_COUNT:
        raise CatalogError(f"corpus has {len(ideas)} ideas, expected {EXPECTED_IDEA_COUNT}")
    try:
        ordered = sorted(ideas, key=lambda item: int(item["number"]))
        actual = [(int(item["number"]), str(item["code"])) for item in ordered]
    except (KeyError, TypeError, ValueError) as exc:
        raise CatalogError(f"corpus idea entry is missing number/code: {exc}") from exc
    expected = [(number, f"M{number:02d}") for number in range(1, EXPECTED_IDEA_COUNT + 1)]
    if actual != expected:
        raise CatalogError("corpus numbering/codes must be M01..M46 in order 1..46")
    return ordered


def load_state(root: Path = ROOT) -> CatalogState:
    """Load corpus metadata and every complete section found under ``root``."""
    ideas = load_corpus_ideas(root)
    sections: dict[str, dict[str, Any]] = {}
    skipped: dict[str, str] = {}
    for idea in ideas:
        code = str(idea["code"])
        dir_name = f"{code}_{idea['slug']}"
        path = root / "ideas" / dir_name / "section.yaml"
        if not path.exists():
            skipped[code] = "missing section.yaml"
            continue
        try:
            section = load_yaml(path)
        except Exception as exc:  # noqa: BLE001 - any YAML error makes the section unusable
            skipped[code] = f"section.yaml parse error: {exc}"
            continue
        reason = section_incompleteness(section)
        if reason is not None:
            skipped[code] = reason
            continue
        sections[code] = section
    return CatalogState(ideas=ideas, sections=sections, skipped=skipped)


def _read_summary(path: Path, role: str, warnings: list[str]) -> dict[str, Any] | None:
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        warnings.append(f"missing {role} summary: {path.as_posix()}")
        return None
    except OSError as exc:
        warnings.append(f"cannot read {role} summary {path.as_posix()}: {exc}")
        return None
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        warnings.append(f"cannot parse {role} summary {path.as_posix()}: {exc}")
        return None
    if not isinstance(data, dict):
        warnings.append(f"{role} summary {path.as_posix()} is not a JSON object")
        return None
    return data


def _validate_summary(
    data: dict[str, Any],
    *,
    role: str,
    expected_label: str,
    path: Path,
    warnings: list[str],
) -> None:
    """Warn (but keep rendering) when a summary is mislabeled or thin."""
    label = data.get("label")
    if not isinstance(label, str) or not label:
        warnings.append(f"{role} summary {path.as_posix()} has no label")
    elif label != expected_label:
        warnings.append(
            f"{role} summary {path.as_posix()} is labeled {label!r}, expected {expected_label!r}"
        )
    models = data.get("models")
    if not isinstance(models, dict) or not models:
        warnings.append(f"{role} summary {path.as_posix()} has no models block")
    counts = data.get("counts")
    if not isinstance(counts, dict):
        warnings.append(f"{role} summary {path.as_posix()} has no counts block")
        return
    missing = [key for key in SUMMARY_COUNT_KEYS if key not in counts]
    if missing:
        warnings.append(
            f"{role} summary {path.as_posix()} counts missing: {', '.join(missing)}"
        )


def load_active_inference_evidence(root: Path = ROOT) -> ActiveInferenceEvidence:
    """Load the committed v2 Active Inference analysis under ``root``.

    The refined summary, the frozen v1 baseline, and per-model files are each
    optional. Missing inputs produce a warning and are omitted from rendering;
    no diagnostic value is ever synthesized.
    """
    root = Path(root).resolve()
    evidence_dir = root / "evidence"
    refined_path = evidence_dir / "active_inference_summary.json"
    baseline_path = evidence_dir / "baseline_v1_active_inference.json"
    per_model_dir = evidence_dir / "active_inference"
    per_model_paths = sorted(per_model_dir.glob("M??.json")) if per_model_dir.is_dir() else []

    if not refined_path.exists() and not baseline_path.exists() and not per_model_paths:
        return ActiveInferenceEvidence(
            warnings=(
                "no active-inference evidence under evidence/: per-idea metrics and "
                "baseline/refined index diagnostics omitted",
            )
        )

    warnings: list[str] = []
    refined = _read_summary(refined_path, "refined active-inference", warnings)
    if refined is not None:
        _validate_summary(
            refined,
            role="refined active-inference",
            expected_label=REFINED_LABEL,
            path=refined_path,
            warnings=warnings,
        )
    baseline = _read_summary(baseline_path, "v1 baseline active-inference", warnings)
    if baseline is not None:
        _validate_summary(
            baseline,
            role="v1 baseline active-inference",
            expected_label=BASELINE_LABEL,
            path=baseline_path,
            warnings=warnings,
        )

    models: dict[str, dict[str, Any]] = {}
    for path in per_model_paths:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            warnings.append(f"cannot read per-model active-inference evidence {path.as_posix()}: {exc}")
            continue
        code = data.get("code") if isinstance(data, dict) else None
        metrics = data.get("metrics") if isinstance(data, dict) else None
        if not isinstance(code, str) or not code or not isinstance(metrics, dict):
            warnings.append(f"per-model active-inference evidence {path.as_posix()} is malformed")
            continue
        models[code] = data

    if refined is not None:
        summary_models = refined.get("models")
        if isinstance(summary_models, Mapping):
            missing_models = [str(code) for code in summary_models if str(code) not in models]
            if missing_models:
                warnings.append(
                    "per-model active-inference evidence missing for: "
                    + ", ".join(missing_models)
                )

    return ActiveInferenceEvidence(
        refined=refined,
        baseline=baseline,
        models=models,
        warnings=tuple(warnings),
    )


# ---------------------------------------------------------------------------
# Markdown helpers


def _text(value: Any) -> str:
    return re.sub(r"\s+", " ", str(value)).strip()


def _cell(value: Any) -> str:
    """Normalize a table cell and escape backslashes and pipe characters."""
    return _text(value).replace("\\", "\\\\").replace("|", "\\|")


def _table(headers: list[str], rows: list[list[Any]], align: list[str] | None = None) -> list[str]:
    aligns = align or ["---"] * len(headers)
    lines = ["| " + " | ".join(_cell(cell) for cell in headers) + " |"]
    lines.append("| " + " | ".join(aligns) + " |")
    for row in rows:
        lines.append("| " + " | ".join(_cell(cell) for cell in row) + " |")
    return lines


def _prose(value: Any) -> list[str]:
    text = str(value).strip()
    return text.splitlines() if text else [""]


def _blockquote(value: Any) -> list[str]:
    return [f"> {line}".rstrip() for line in _prose(value)]


def _yes_no(value: Any) -> str:
    return "yes" if bool(value) else "no"


def _code_range(codes: list[str]) -> str:
    if not codes:
        return ""
    if len(codes) == 1:
        return codes[0]
    first, last = codes[0], codes[-1]
    if int(first[1:]) + len(codes) - 1 == int(last[1:]):
        return f"{first}\u2013{last}"
    return ", ".join(codes)


def _source_links(section: Mapping[str, Any]) -> str:
    source = section["source"]
    pieces: list[str] = []
    anchor = _text(source.get("anchor", ""))
    url = _text(source.get("url", ""))
    published = _text(source.get("published", ""))
    if anchor:
        pieces.append(f"[source anchor]({anchor})")
    if url:
        pieces.append(f"[article]({url})")
    if published:
        pieces.append(f"published {published}")
    return " \u2014 ".join(pieces)


def _plain(value: Any) -> str:
    """Render a scalar compactly (``46``, ``0.8``) or ``n/a`` when missing."""
    if value is None:
        return "n/a"
    if isinstance(value, bool):
        return _yes_no(value)
    if isinstance(value, (int, float)):
        return f"{value:.6g}"
    return _text(value)


def _num(value: Any, digits: int = 3) -> str:
    try:
        return f"{float(value):.{digits}f}"
    except (TypeError, ValueError):
        return "n/a"


def _signed(value: Any, digits: int = 3) -> str:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return "n/a"
    text = f"{abs(number):.{digits}f}"
    if number < 0:
        return f"-{text}"
    if number > 0:
        return f"+{text}"
    return text


def _sci(value: Any, digits: int = 2) -> str:
    try:
        return f"{float(value):.{digits}e}"
    except (TypeError, ValueError):
        return "n/a"


def _threshold_gates(thresholds: Mapping[str, Any] | None) -> tuple[tuple[str, str], ...]:
    values = thresholds if isinstance(thresholds, Mapping) else {}
    return (
        ("distinct_actions", f"distinct actions >= {_plain(values.get('min_distinct_actions', 2))}"),
        ("max_action_share", f"max action share <= {_plain(values.get('max_single_action_share', 0.8))}"),
        (
            "preference_gain",
            f"preference gain > {_plain(values.get('min_preference_gain_exclusive', 0.0))}",
        ),
        (
            "efe_recomputed",
            f"EFE recomputation <= {_plain(values.get('max_efe_recomputation_error', 0.01))}",
        ),
    )


def _distinct_text(value: Any) -> str:
    try:
        count = int(value)
    except (TypeError, ValueError):
        return "n/a distinct actions"
    return f"{count} distinct action" + ("" if count == 1 else "s")


def _active_inference_evidence_lines(
    *,
    code: str,
    active_inference: Mapping[str, Any] | None,
    baseline_model: Mapping[str, Any] | None,
    thresholds: Mapping[str, Any] | None,
) -> list[str]:
    """Render the per-idea v2 diagnostics from committed analysis files."""
    lines = ["## Active inference evidence (v2)", ""]
    metrics = active_inference.get("metrics") if isinstance(active_inference, Mapping) else None
    if not isinstance(metrics, Mapping):
        lines += [
            f"No per-model active-inference analysis file (`evidence/active_inference/{code}.json`)",
            "is present in this checkout, so this page reports no diagnostics rather than",
            "inventing numbers. The full repository includes the file; definitions live in",
            "[`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md).",
            "",
        ]
        return lines

    checks = metrics.get("checks") if isinstance(metrics.get("checks"), Mapping) else {}
    gates = _threshold_gates(thresholds)
    reported = [(key, label) for key, label in gates if key in checks]
    passed_count = sum(1 for key, _ in reported if checks.get(key))
    passed = active_inference.get("thresholds_passed")
    if passed is None:
        passed = metrics.get("thresholds_passed")
    if reported:
        verdict = "**PASS**" if passed else "**FAIL**"
        thresholds_text = f"{verdict} ({passed_count} of {len(reported)} checks)"
        gates_text = "; ".join(
            f"{label}: {'pass' if checks.get(key) else 'fail'}" for key, label in reported
        )
    else:
        thresholds_text = ("**PASS**" if passed else "**FAIL**") if passed is not None else "not reported"
        gates_text = "not reported"

    counts = metrics.get("action_counts")
    if isinstance(counts, list) and counts:
        try:
            counts_text = " / ".join(str(int(count)) for count in counts)
        except (TypeError, ValueError):
            counts_text = " / ".join(_plain(count) for count in counts)
    else:
        counts_text = "n/a"

    belief_text = "n/a"
    initial = metrics.get("belief_entropy_initial")
    final = metrics.get("belief_entropy_final")
    if initial is not None and final is not None:
        belief_text = f"{_num(initial)} \u2192 {_num(final)}"
        reduction = metrics.get("belief_entropy_reduction")
        if reduction is not None:
            belief_text += f" (reduction {_signed(reduction)})"

    distinct = metrics.get("distinct_actions")
    rows = [
        ["Distinct actions (of 3)", f"{_plain(distinct)} of 3" if distinct is not None else "n/a"],
        ["Action counts (u0 / u1 / u2)", counts_text],
        ["Normalized action entropy", _num(metrics.get("action_entropy_normalized"))],
        ["Max single-action share", _num(metrics.get("max_action_share"))],
        ["Preference gain", _signed(metrics.get("preference_gain"))],
        ["Mean chosen expected utility (EU)", _num(metrics.get("mean_chosen_expected_utility"))],
        ["Mean chosen information gain (IG)", _num(metrics.get("mean_chosen_info_gain"))],
        ["Policy entropy (normalized mean)", _num(metrics.get("policy_entropy_normalized_mean"))],
        ["Belief entropy, initial \u2192 final", belief_text],
        ["EFE recomputation max abs error", _sci(metrics.get("efe_recomputation_max_abs_error"))],
        ["Thresholds", thresholds_text],
        ["Gates", gates_text],
    ]
    lines += _table(["Diagnostic", "Value"], rows)
    lines += [
        "",
        "Diagnostics are consequences of the illustrative matrices under the seeded PyMDP",
        "rollout: model mechanics, not an empirical forecast. Definitions and sign",
        "conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);",
        "the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).",
        "",
    ]

    if isinstance(baseline_model, Mapping) and baseline_model:
        baseline_passed = baseline_model.get("thresholds_passed")
        v2_passed = passed
        lines += [
            "Baseline contrast: v1 baseline: "
            f"{_distinct_text(baseline_model.get('distinct_actions'))}, "
            f"gates {'PASS' if baseline_passed else 'FAIL'} \u2192 "
            f"v2: {_distinct_text(distinct)}, gates {'PASS' if v2_passed else 'FAIL'}.",
            "",
        ]

    source = active_inference.get("source") if isinstance(active_inference, Mapping) else None
    source_bits: list[str] = []
    if isinstance(source, Mapping):
        for key in ("extracted", "simulation"):
            if source.get(key):
                source_bits.append(f"`evidence/{_text(source[key])}`")
    source_suffix = f" Recomputed from {', '.join(source_bits)}." if source_bits else ""
    lines += [
        f"Per-model analysis: [`evidence/active_inference/{code}.json`](../../evidence/active_inference/{code}.json)."
        + source_suffix,
        "",
    ]
    return lines


def _summary_count(summary: Mapping[str, Any] | None, key: str) -> Any:
    counts = (summary or {}).get("counts")
    return counts.get(key) if isinstance(counts, Mapping) else None


def _summary_histogram(summary: Mapping[str, Any] | None) -> str:
    values = [_summary_count(summary, f"distinct_actions_{count}") for count in (1, 2, 3)]
    return " / ".join("\u2014" if value is None else _plain(value) for value in values)


def _active_inference_glance_lines(
    refined: Mapping[str, Any] | None,
    baseline: Mapping[str, Any] | None,
) -> list[str]:
    """Render the baseline-versus-refined diagnostics block for the index."""
    if refined is None and baseline is None:
        return []
    specs = (
        ("Models evaluated", lambda summary: _plain(_summary_count(summary, "models"))),
        ("Gates passed", lambda summary: _plain(_summary_count(summary, "thresholds_passed"))),
        ("Distinct actions 1 / 2 / 3", _summary_histogram),
        ("Mean distinct actions", lambda summary: _num(_summary_count(summary, "mean_distinct_actions"))),
        (
            "Mean normalized action entropy",
            lambda summary: _num(_summary_count(summary, "mean_action_entropy_normalized")),
        ),
        ("Mean max single-action share", lambda summary: _num(_summary_count(summary, "mean_max_action_share"))),
        ("Mean preference gain", lambda summary: _num(_summary_count(summary, "mean_preference_gain"))),
        (
            "Mean chosen expected utility (EU)",
            lambda summary: _num(_summary_count(summary, "mean_chosen_expected_utility")),
        ),
        (
            "Mean chosen information gain (IG)",
            lambda summary: _num(_summary_count(summary, "mean_chosen_info_gain")),
        ),
        (
            "Mean belief entropy reduction (initial - final)",
            lambda summary: _num(_summary_count(summary, "mean_belief_entropy_reduction")),
        ),
        (
            "Max EFE recomputation error",
            lambda summary: _sci(_summary_count(summary, "max_efe_recomputation_error")),
        ),
    )
    rows = [[label, format_value(baseline), format_value(refined)] for label, format_value in specs]
    return [
        "## Active inference at a glance",
        "",
        *_table(["Diagnostic", "v1 baseline", "v2 refined"], rows, align=["---", "---:", "---:"]),
        "",
        "Caveat: these are diagnostics of illustrative 3x3x3 models under seed-0 PyMDP",
        "rollouts, not empirical validation, forecasts, or tests of any Big Idea. Threshold-guided",
        "refinement is model design: it shows the illustrative policy uses more than one action",
        "and steers observations toward its stated preferences, and nothing about real-world",
        "validity. Definitions: [`docs/active_inference_metrics.md`](../docs/active_inference_metrics.md).",
        "",
    ]


# ---------------------------------------------------------------------------
# Per-idea README


def render_idea_readme(
    section: dict[str, Any],
    *,
    active_inference: Mapping[str, Any] | None = None,
    baseline_model: Mapping[str, Any] | None = None,
    thresholds: Mapping[str, Any] | None = None,
    figure_available: bool = True,
) -> str:
    """Render the human-readable README for one complete idea section.

    ``active_inference`` is the committed per-model analysis file
    (``evidence/active_inference/Mxx.json``); ``baseline_model`` is that model's
    entry in ``evidence/baseline_v1_active_inference.json``. Both are optional so
    a partial development checkout renders an explicit note instead of numbers.
    """
    reason = section_incompleteness(section)
    if reason is not None:
        raise CatalogError(f"cannot render incomplete section: {reason}")

    model = section["gnn_model"]
    interop = section["interoperability"]
    evaluation = section["evaluation"]
    source = section["source"]
    active_reading = section["active_inference"]
    contributors = ", ".join(_text(name) for name in section["contributors"])
    code = _text(section["code"])
    number = int(section["number"])
    model_name = _text(model["name"])

    lines: list[str] = [
        GENERATED_MARKER,
        "",
        f"# {code} \u2014 {_text(section['title'])}",
        "",
        "> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)",
        "> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by",
        "> `scripts/build_repo.py`, including the v2 Active Inference reading and committed",
        "> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN",
        "> matrices), then rerun the builder.",
        "",
        "[Ideas catalog](../README.md) \u00b7 [Active inference metrics](../../docs/active_inference_metrics.md) \u00b7 "
        "[Visualization](../../docs/visualization.md) \u00b7 "
        "[Authoring guide](../../docs/model_authoring.md) \u00b7 "
        "[Claims and limits](../../docs/claims_and_limits.md)",
        "",
        "## Metadata",
        "",
    ]

    meta_rows = [
        ["Code", f"`{code}`"],
        ["Number", str(int(section["number"]))],
        ["GNN model name", _text(model["name"])],
        ["Part", f"{int(section['part'])} \u2014 {_text(section['part_title'])}"],
        ["Section", _text(section["section"])],
        ["Title", _text(section["title"])],
        ["Contributors", contributors],
        ["Contributor team", _text(section["contributor_team"])],
        ["Source heading", _text(source["heading"])],
        ["Source", _source_links(section)],
        ["Idea kind", f"`{_text(section['idea_kind'])}`"],
        ["Call to builders", _yes_no(section["call_to_builders"])],
    ]
    lines += _table(["Field", "Value"], meta_rows)
    lines += ["", "## Figure", ""]
    if figure_available:
        lines += [
            f"![Model {number} ({code}) \u2014 {model_name}]"
            f"(../../manuscript/figures/models/{code}.png)",
            "",
            f"[Figure file](../../manuscript/figures/models/{code}.png) \u00b7 Six-panel evidence-grounded",
            "visualization of the GNN generative model, closed-loop belief updating, and",
            "active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.",
            "",
        ]
    else:
        lines += [
            f"The per-model figure (`manuscript/figures/models/{code}.png`) is not built in this",
            "checkout. Run `scripts/build_visualizations.py` to render it; the committed",
            "repository includes the figure. See [`docs/visualization.md`](../../docs/visualization.md).",
            "",
        ]

    lines += [
        "## Active inference reading",
        "",
        "This reading is the model author's explanation of how the illustrative model performs",
        "Active Inference; it is design intent, not a result.",
        "",
        "### Inference problem",
        "",
        *_prose(active_reading["inference_problem"]),
        "",
        "### Epistemic value",
        "",
        *_prose(active_reading["epistemic_value"]),
        "",
        "### Pragmatic value",
        "",
        *_prose(active_reading["pragmatic_value"]),
        "",
        "### Policy reading",
        "",
        *_prose(active_reading["policy_reading"]),
        "",
        "## Idea and request",
        "",
        "### Thesis",
        "",
        *_prose(section["thesis"]),
        "",
        "### Request or prediction",
        "",
        *_prose(section["request_or_prediction"]),
        "",
        "### Source excerpt",
        "",
        *_blockquote(source["excerpt"]),
        "",
        f"Source: [{_text(source['heading'])}]({_text(source['anchor'])}) from the "
        f"[article]({_text(source['url'])}) (published {_text(source['published'])}).",
        "",
        "### Mechanism",
        "",
    ]
    for index, step in enumerate(section["mechanism"], start=1):
        lines.append(f"{index}. {_text(step)}")
    lines += [
        "",
        "### Bottleneck",
        "",
        *_prose(section["bottleneck"]),
        "",
        "## GNN model",
        "",
        "Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and",
        "concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this",
        "model card is the structured summary from `section.yaml`.",
        "",
        f"- **Model class:** `{_text(model['model_class'])}`",
        f"- **Decision maker:** {_text(model['decision_maker'])}",
        f"- **Preference (`C`):** {_text(model['preference'])}",
        f"- **Dynamics (`B`):** {_text(model['dynamics'])}",
        f"- **Prior (`D`):** {_text(model['prior'])}",
        f"- **Key tradeoff:** {_text(model['key_tradeoff'])}",
        f"- **Horizon:** {int(model['horizon'])} steps",
        "",
    ]

    for heading, key in (
        ("Hidden states (`s`)", "hidden_states"),
        ("Observations (`o`)", "observations"),
        ("Actions (`u`)", "actions"),
    ):
        lines += [f"### {heading}", ""]
        rows = [
            [str(int(item["index"])), _text(item["name"]), _text(item["meaning"])]
            for item in model[key]
        ]
        lines += _table(["Index", "Name", "Meaning"], rows, align=["---:", "---", "---"])
        lines.append("")

    lines += [
        "## Interoperability",
        "",
        "Ports are the typed inputs and outputs used to compose models into cross-model",
        "chains.",
        "",
        "### Consumes",
        "",
    ]
    consumes = [
        [f"`{_text(port['port'])}`", f"`{_text(port['semantic_type'])}`", _text(port["description"])]
        for port in interop["consumes"]
    ]
    lines += _table(["Port", "Semantic type", "Description"], consumes)
    lines += ["", "### Exposes", ""]
    exposes = [
        [f"`{_text(port['port'])}`", f"`{_text(port['semantic_type'])}`", _text(port["description"])]
        for port in interop["exposes"]
    ]
    lines += _table(["Port", "Semantic type", "Description"], exposes)
    lines.append("")

    lines += [
        "## Evaluation signals",
        "",
        "These signals are conditional: what evidence would support or count against the",
        "thesis if someone tested it. They are not results observed by this project.",
        "",
        f"- **Success signal:** {_text(evaluation['success_signal'])}",
        f"- **Failure signal:** {_text(evaluation['failure_signal'])}",
        "- **Observable metrics:**",
    ]
    for metric in evaluation["observable_metrics"]:
        lines.append(f"  - {_text(metric)}")
    lines += ["", "## Assumptions and limits", ""]
    for limit in section["assumptions_and_limits"]:
        lines.append(f"- {_text(limit)}")
    lines.append("")
    lines += _active_inference_evidence_lines(
        code=code,
        active_inference=active_inference,
        baseline_model=baseline_model,
        thresholds=thresholds,
    )
    lines += [
        "## Evidence",
        "",
        "Repository-relative paths for the raw records behind the diagnostics above:",
        "",
        "- Evidence guide: `evidence/README.md`",
        f"- Extracted GNN matrices: `evidence/models/{code}/extracted.json`",
        f"- Seeded PyMDP rollout: `evidence/models/{code}/simulation.json`",
        f"- Model evidence summary: `evidence/models/{code}/summary.json`",
        f"- Active-inference analysis: `evidence/active_inference/{code}.json`",
        "",
        "Diagnostics are copied from the committed analysis files rather than recomputed by",
        "the catalog builder. Read the files for full records, see",
        "[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and",
        "[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.",
    ]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# Ideas catalog


def render_ideas_index(
    ideas: list[dict[str, Any]],
    sections: Mapping[str, dict[str, Any]],
    *,
    refined: Mapping[str, Any] | None = None,
    baseline: Mapping[str, Any] | None = None,
) -> str:
    """Render ``ideas/README.md`` for all 46 planned ideas.

    ``sections`` holds the complete sections available for this build; ideas
    without one are still listed from frozen corpus metadata and marked pending.
    ``refined`` and ``baseline`` are the optional v2/refined and v1/baseline
    Active Inference summaries; missing inputs are rendered as ``n/a`` rather
    than guessed.
    """
    ordered = sorted(ideas, key=lambda item: int(item["number"]))
    complete_codes = set(sections)
    pending = [str(item["code"]) for item in ordered if str(item["code"]) not in complete_codes]

    lines: list[str] = [
        GENERATED_MARKER,
        "",
        "# Ideas \u2014 a16z Big Ideas 2027 as GNN models",
        "",
        "> **Generated catalog (v2).** This file is generated from [`corpus/ideas.yaml`](../corpus/ideas.yaml),",
        "> each idea's `section.yaml`, and the committed Active Inference summaries under",
        "> `evidence/` by `scripts/build_repo.py`. Do not edit it by hand. Regenerate with",
        "> `python scripts/build_repo.py`; check drift with `python scripts/build_repo.py --check`.",
        "",
        "All 46 contributions in a16z's *Big Ideas 2027* (Part 1: 21, Part 2: 25) have one",
        "directory each: a standalone 3x3x3 categorical POMDP (`model.gnn.md`), a structured",
        "section (`section.yaml`), and a generated overview (`README.md`) with the v2 Active",
        "Inference reading and diagnostics. Each model is an illustrative formalization of the",
        "contribution's decision structure, not an empirical forecast or a test of the thesis",
        "(see [`docs/claims_and_limits.md`](../docs/claims_and_limits.md)).",
        "",
        "## Counts",
        "",
        "### By part",
        "",
    ]

    part_titles: dict[int, str] = {}
    part_counts: Counter[int] = Counter()
    for idea in ordered:
        part = int(idea["part"])
        part_titles.setdefault(part, _text(idea["part_title"]))
        part_counts[part] += 1
    part_rows = [
        [str(part), part_titles[part], str(part_counts[part])]
        for part in sorted(part_counts)
    ]
    part_rows.append(["**Total**", "", f"**{sum(part_counts.values())}**"])
    lines += _table(["Part", "Part title", "Ideas"], part_rows, align=["---:", "---", "---:"])
    lines += ["", "### By section group", ""]

    group_order: list[tuple[int, str]] = []
    group_codes: dict[tuple[int, str], list[str]] = {}
    for idea in ordered:
        key = (int(idea["part"]), _text(idea["section"]))
        if key not in group_codes:
            group_order.append(key)
            group_codes[key] = []
        group_codes[key].append(str(idea["code"]))
    group_rows = [
        [str(part), section_name, str(len(group_codes[(part, section_name)])), _code_range(group_codes[(part, section_name)])]
        for part, section_name in group_order
    ]
    group_rows.append(
        [
            "**Total**",
            "",
            f"**{sum(len(codes) for codes in group_codes.values())}**",
            f"**{_code_range([str(item['code']) for item in ordered])}**",
        ]
    )
    lines += _table(["Part", "Section group", "Ideas", "Codes"], group_rows, align=["---:", "---", "---:", "---"])
    lines.append("")

    glance = _active_inference_glance_lines(refined, baseline)
    if glance:
        lines += glance
    else:
        lines += [
            "## Active inference at a glance",
            "",
            "The baseline and refined Active Inference summaries are not present in this",
            "checkout, so no diagnostics are reported here.",
            "",
        ]
    lines += [
        "## Summary figures",
        "",
        "### Corpus map",
        "",
        "[![Corpus map: all 46 models grouped by section](../manuscript/figures/fig_corpus_map.png)]"
        "(../manuscript/figures/fig_corpus_map.png)",
        "",
        "One card row per model with distinct actions, normalized action entropy, and preference",
        "gain ([figure file](../manuscript/figures/fig_corpus_map.png);",
        "[`docs/visualization.md`](../docs/visualization.md)).",
        "",
        "### Active inference dashboard",
        "",
        "[![Active inference dashboard: thresholds and pragmatic/epistemic value]"
        "(../manuscript/figures/fig_active_inference_dashboard.png)]"
        "(../manuscript/figures/fig_active_inference_dashboard.png)",
        "",
        "Distinct actions, max single-action share, preference gain, and chosen EU versus IG for",
        "all 46 models ([figure file](../manuscript/figures/fig_active_inference_dashboard.png);",
        "[`docs/active_inference_metrics.md`](../docs/active_inference_metrics.md)).",
        "",
        "### Interoperability chains",
        "",
        "[![Interoperability chains and coverage matrix]"
        "(../manuscript/figures/fig_interop_chains.png)]"
        "(../manuscript/figures/fig_interop_chains.png)",
        "",
        "Chain response rates and which models each cross-model chain covers",
        "([figure file](../manuscript/figures/fig_interop_chains.png)).",
        "",
    ]

    lines += ["## Catalog", ""]
    lines.append("Rows follow frozen publication order (`M01`\u2013`M46`). Each code links to the")
    lines.append("idea README; the last column links to the model specification and the structured")
    lines.append("section source. `Distinct / 3` and `Gates` come from the v2 refined")
    lines.append("active-inference summary (`\u2014` means no summary entry in this checkout).")
    if pending:
        lines.append(
            f"Rows marked *pending* ({len(pending)} of {len(ordered)}) have a missing or incomplete"
        )
        lines.append("section in this checkout; run the full builder once all 46 sections are complete.")
    lines.append("")

    refined_models = (refined or {}).get("models")
    refined_models = refined_models if isinstance(refined_models, Mapping) else {}
    rows: list[list[Any]] = []
    for idea in ordered:
        code = str(idea["code"])
        number = int(idea["number"])
        dir_name = f"{code}_{idea['slug']}"
        if code in complete_codes:
            code_cell = f"[{code}]({dir_name}/README.md)"
        else:
            code_cell = f"{code} *(pending)*"
        files_cell = (
            f"[model.gnn.md]({dir_name}/model.gnn.md) \u00b7 "
            f"[section.yaml]({dir_name}/section.yaml)"
        )
        entry = refined_models.get(code)
        entry = entry if isinstance(entry, Mapping) else {}
        distinct = entry.get("distinct_actions")
        distinct_cell = f"{int(distinct)} / 3" if distinct is not None else "\u2014"
        passed = entry.get("thresholds_passed")
        gates_cell = "PASS" if passed else "FAIL" if passed is not None else "\u2014"
        rows.append(
            [
                str(number),
                code_cell,
                _text(idea["planned_model_name"]),
                _text(idea["title"]),
                ", ".join(_text(name) for name in idea["contributors"]),
                _text(idea["contributor_team"]),
                _text(idea["section"]),
                distinct_cell,
                gates_cell,
                files_cell,
            ]
        )
    lines += _table(
        [
            "#",
            "Code",
            "GNN model name",
            "Big Idea title",
            "Contributors",
            "Team",
            "Section",
            "Distinct / 3",
            "Gates",
            "Files",
        ],
        rows,
        align=["---:", "---", "---", "---", "---", "---", "---", "---:", "---", "---"],
    )
    lines += [
        "",
        "## How to read an idea section",
        "",
        "Each idea directory `ideas/Mxx_<slug>/` contains:",
        "",
        "- `README.md` \u2014 generated overview of the contribution and its model (metadata,",
        "  six-panel figure, Active Inference reading, idea and request, GNN model card,",
        "  interoperability ports, evaluation signals, assumptions and limits, and the v2",
        "  diagnostics). Generated from `section.yaml` plus `evidence/`; never hand-edit.",
        "- `section.yaml` \u2014 structured source of truth for the idea and its model card,",
        "  conforming to [`schema/section.schema.json`](../schema/section.schema.json) when",
        "  complete, with frozen metadata from `corpus/ideas.yaml`.",
        "- `model.gnn.md` \u2014 standalone GNN v1 categorical POMDP in canonical GNN sections.",
        "  The numeric matrices and vectors (`A`, `B`, `C`, `D`, `E`) live only in this",
        "  file; the README summarizes them qualitatively.",
        "- Evidence \u2014 per-model matrices and rollouts live under `evidence/models/<code>/`,",
        "  diagnostics under `evidence/active_inference/<code>.json`, and the baseline/refined",
        "  corpus summaries at `evidence/baseline_v1_active_inference.json` and",
        "  `evidence/active_inference_summary.json`. Generated READMEs copy diagnostic values",
        "  from those files and describe them as illustrative model mechanics, not empirical",
        "  results.",
        "",
        "Reading order for a section: metadata (attribution and frozen identifiers) \u2192",
        "figure (six-panel generative model, belief updating, and diagnostics) \u2192",
        "\"active inference reading\" (inference problem, epistemic value, pragmatic value,",
        "policy reading) \u2192 \"idea and request\" (thesis, request or prediction, verbatim",
        "source excerpt, mechanism, bottleneck) \u2192 \"GNN model\" (decision maker, three hidden",
        "states, three observations, three actions, preference/dynamics/prior, key tradeoff,",
        "horizon) \u2192 \"interoperability\" (consumed and exposed signal ports) \u2192",
        "\"evaluation signals\" (what would support or count against the thesis if tested)",
        "\u2192 \"assumptions and limits\" \u2192 \"active inference evidence (v2)\" \u2192 evidence",
        "paths.",
        "",
        "See [`docs/architecture.md`](../docs/architecture.md) for the repository workflow,",
        "[`docs/verification.md`](../docs/verification.md) for how artifacts are checked,",
        "[`docs/active_inference_metrics.md`](../docs/active_inference_metrics.md) for the",
        "diagnostics, [`docs/visualization.md`](../docs/visualization.md) for the figures,",
        "[`docs/claims_and_limits.md`](../docs/claims_and_limits.md) for scope, and",
        "[`docs/model_authoring.md`](../docs/model_authoring.md) for authoring guidance.",
    ]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# Build / check orchestration


def _has_generated_marker(text: str) -> bool:
    return GENERATED_MARKER in text[:500]


def _read_existing(path: Path) -> str | None:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return None


def expected_files(
    root: Path = ROOT,
    *,
    only_existing: bool = False,
) -> tuple[dict[Path, str], list[str], list[str]]:
    """Compute expected generated files.

    Returns ``(outputs, warnings, errors)``. In default mode any missing or
    incomplete section is an error and no outputs are produced. With
    ``only_existing=True`` such ideas are skipped with a warning, and the index
    marks them pending.
    """
    root = Path(root).resolve()
    state = load_state(root)
    evidence = load_active_inference_evidence(root)
    warnings: list[str] = list(evidence.warnings)
    errors: list[str] = []
    skipped_codes = [str(idea["code"]) for idea in state.ideas if str(idea["code"]) in state.skipped]
    if skipped_codes:
        if only_existing:
            warnings.append(
                f"--only-existing: skipping {len(skipped_codes)} idea(s) with missing or incomplete "
                f"sections: {', '.join(skipped_codes)}"
            )
        else:
            details = "; ".join(f"{code}: {state.skipped[code]}" for code in skipped_codes)
            errors.append(
                f"{len(skipped_codes)} of {len(state.ideas)} idea sections are missing or incomplete "
                f"({details}); run scripts/build_repo.py --only-existing for a partial dev build"
            )
            return {}, warnings, errors

    refined = evidence.refined
    thresholds = refined.get("thresholds") if isinstance(refined, Mapping) else None
    outputs: dict[Path, str] = {}
    outputs[root / "ideas" / "README.md"] = render_ideas_index(
        state.ideas,
        state.sections,
        refined=refined,
        baseline=evidence.baseline,
    )
    figure_dir = root / "manuscript" / "figures" / "models"
    for idea in state.ideas:
        code = str(idea["code"])
        if code not in state.sections:
            continue
        dir_name = f"{code}_{idea['slug']}"
        outputs[root / "ideas" / dir_name / "README.md"] = render_idea_readme(
            state.sections[code],
            active_inference=evidence.models.get(code),
            baseline_model=evidence.baseline_model(code),
            thresholds=thresholds,
            figure_available=(figure_dir / f"{code}.png").is_file(),
        )
    return outputs, warnings, errors


def _run(root: Path, *, only_existing: bool, check: bool) -> BuildResult:
    root = Path(root).resolve()
    outputs, warnings, errors = expected_files(root, only_existing=only_existing)
    result = BuildResult(mode="check" if check else "build", warnings=list(warnings), errors=list(errors))
    if errors:
        result.ok = False
        return result

    existing = {path: _read_existing(path) for path in outputs}
    unsafe = [path for path, text in existing.items() if text is not None and not _has_generated_marker(text)]
    if unsafe:
        for path in unsafe:
            result.errors.append(f"refusing to overwrite non-generated file: {path.relative_to(root).as_posix()}")
        result.ok = False
        return result

    if check:
        for path, content in outputs.items():
            relative = path.relative_to(root).as_posix()
            result.considered.append(relative)
            current = existing[path]
            if current is None:
                result.missing.append(relative)
            elif current == content:
                result.unchanged.append(relative)
            else:
                result.stale.append(relative)
        result.ok = not result.stale and not result.missing
        return result

    for path, content in outputs.items():
        relative = path.relative_to(root).as_posix()
        result.considered.append(relative)
        current = existing[path]
        if current == content:
            result.unchanged.append(relative)
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        result.written.append(relative)
    result.ok = True
    return result


def build_repo(root: Path = ROOT, *, only_existing: bool = False) -> BuildResult:
    """Write all expected generated READMEs under ``root``."""
    return _run(root, only_existing=only_existing, check=False)


def check_repo(root: Path = ROOT, *, only_existing: bool = False) -> BuildResult:
    """Check generated READMEs under ``root`` without writing anything."""
    return _run(root, only_existing=only_existing, check=True)


def format_build_result(result: BuildResult, verbose: bool = False) -> str:
    """Format a human-readable summary for the CLI and logs."""
    lines: list[str] = []
    for warning in result.warnings:
        lines.append(f"WARNING: {warning}")
    for error in result.errors:
        lines.append(f"ERROR: {error}")
    for relative in result.stale:
        lines.append(f"  STALE {relative}")
    for relative in result.missing:
        lines.append(f"  MISSING {relative}")
    if verbose:
        for relative in result.unchanged:
            lines.append(f"  OK {relative}" if result.mode == "check" else f"  UNCHANGED {relative}")
        for relative in result.written:
            lines.append(f"  WROTE {relative}")
    if result.mode == "check":
        if result.ok:
            lines.append(f"OK  {len(result.unchanged)} generated file(s) up to date")
        elif result.stale or result.missing:
            lines.append(
                f"FAIL  {len(result.stale)} stale, {len(result.missing)} missing "
                "(run scripts/build_repo.py to regenerate)"
            )
        else:
            lines.append("FAIL  catalog check could not run")
    elif result.ok:
        lines.append(f"OK  wrote {len(result.written)}, unchanged {len(result.unchanged)} generated file(s)")
    else:
        lines.append("FAIL  no files written")
    return "\n".join(lines)
