"""Deterministic catalog and README generation for gnn-a16z-2027.

Reads the frozen corpus (``corpus/ideas.yaml``), each idea's structured section
(``ideas/Mxx_<slug>/section.yaml``), and the committed v3 evidence under
``evidence/`` and renders two kinds of generated files:

- ``ideas/Mxx_<slug>/README.md`` for every complete idea section;
- ``ideas/README.md``, the catalog/index of all 46 planned ideas with the v2/v3
  Active Inference comparison, v3 robustness/state-contingency/scale-free/interop
  summaries, and caveats.

Rendering is deterministic and byte-stable: no timestamps, no environment
paths, rows ordered by frozen idea number, and table cells with collapsed
whitespace and escaped pipes. ``check_repo`` compares expected output with the
files on disk without writing. Only files carrying ``GENERATED_MARKER`` are
ever overwritten.
"""

from __future__ import annotations

import json
import math
import re
from collections import Counter
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .active_inference import validate_matrices
from .formalisms import FormalismError, model_equations_for
from .paths import ROOT, load_yaml

GENERATED_MARKER = (
    "<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml "
    "and ideas/*/section.yaml. Do not edit by hand. -->"
)
EXPECTED_IDEA_COUNT = 46
DEFAULT_GAMMA = 16.0
DEFAULT_WORKED_TOLERANCE = 1e-5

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
    "scholarship",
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
    "habit",
    "key_tradeoff",
    "horizon",
    "custom_elements",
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
SCHOLARSHIP_STRING_FIELDS = (
    ("source_grounding", 140),
    ("policy_reading", 120),
)
SCHOLARSHIP_LIST_FIELDS = (
    ("modeling_choices", 4, 6, 45),
    ("parameter_rationale", 3, 5, 60),
    ("empirical_anchors", 3, 5, 45),
    ("rival_explanations", 2, 4, 45),
    ("revision_conditions", 2, 4, 45),
)
SCHOLARSHIP_ALL_FIELDS = tuple(name for name, _ in SCHOLARSHIP_STRING_FIELDS) + tuple(
    name for name, _, _, _ in SCHOLARSHIP_LIST_FIELDS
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
V3_SUMMARY_FILES = (
    ("robustness", "robustness_summary.json"),
    ("state_contingency", "state_contingency_summary.json"),
    ("normalized_metrics", "normalized_metrics_summary.json"),
    ("worked_summary", "worked_examples_summary.json"),
    ("interop", "interop_results.json"),
    ("interop_sensitivity", "interop_sensitivity.json"),
)
SUMMARY_FIGURE_FILES = (
    ("fig_corpus_map.png", "fig_corpus_map.pdf", "Corpus map"),
    ("fig_active_inference_dashboard.png", "fig_active_inference_dashboard.pdf", "Active inference dashboard"),
    ("fig_interop_chains.png", "fig_interop_chains.pdf", "Interoperability chains"),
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
    """Committed Active Inference analysis found under a repository root.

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

    def refined_model(self, code: str) -> dict[str, Any] | None:
        """Return the compact refined-summary entry for ``code``, if any."""
        models = (self.refined or {}).get("models")
        entry = models.get(code) if isinstance(models, Mapping) else None
        return entry if isinstance(entry, dict) else None


@dataclass(frozen=True)
class ModelV3Evidence:
    """Per-model v3 evidence loaded from ``evidence/models`` and worked examples."""

    matrices: Mapping[str, Any] | None = None
    simulation: Mapping[str, Any] | None = None
    pipeline_summary: Mapping[str, Any] | None = None
    worked_example: Mapping[str, Any] | None = None


@dataclass(frozen=True)
class V3Evidence:
    """Committed v3 evidence files and per-model records under a repository root."""

    robustness: dict[str, Any] | None = None
    state_contingency: dict[str, Any] | None = None
    normalized_metrics: dict[str, Any] | None = None
    worked_summary: dict[str, Any] | None = None
    interop: dict[str, Any] | None = None
    interop_sensitivity: dict[str, Any] | None = None
    models: Mapping[str, ModelV3Evidence] = field(default_factory=dict)
    gnn_version: str = "unknown"
    pymdp_version: str = "unknown"
    warnings: tuple[str, ...] = ()
    errors: tuple[str, ...] = ()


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
    for key, min_items, max_items in (("hidden_states", 2, 2), ("observations", 2, 4), ("actions", 2, 4)):
        items = model.get(key)
        if not isinstance(items, list) or not (min_items <= len(items) <= max_items):
            return f"gnn_model.{key} must contain {min_items}-{max_items} entries"
        for item in items:
            if not isinstance(item, dict):
                return f"gnn_model.{key} entries must be mappings"
            if key in ("hidden_states", "observations"):
                needed = ("index", "gnn_name", "name", "size", "levels", "meaning")
            else:
                needed = REQUIRED_TRIPLE_FIELDS
            if any(field_name not in item for field_name in needed):
                return f"gnn_model.{key} entries need {', '.join(needed)}"
            if key in ("hidden_states", "observations"):
                levels = item.get("levels")
                size = item.get("size")
                if not isinstance(levels, list) or not isinstance(size, int) or len(levels) != size:
                    return f"gnn_model.{key} levels must match declared size"
    custom_elements = model.get("custom_elements")
    if not isinstance(custom_elements, list) or not (4 <= len(custom_elements) <= 8):
        return "gnn_model.custom_elements must contain 4-8 entries"
    for element in custom_elements:
        if not isinstance(element, dict) or any(
            field_name not in element for field_name in ("name", "kind", "description", "gnn_mapping")
        ):
            return "gnn_model.custom_elements entries need name, kind, description, gnn_mapping"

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

    scholarship = section.get("scholarship")
    if not isinstance(scholarship, dict):
        return "scholarship block incomplete"
    unexpected_ss = sorted(set(scholarship) - set(SCHOLARSHIP_ALL_FIELDS))
    if unexpected_ss:
        return f"scholarship has unexpected keys: {', '.join(unexpected_ss)}"
    for key, minimum in SCHOLARSHIP_STRING_FIELDS:
        value = scholarship.get(key)
        if not isinstance(value, str) or not value.strip():
            return f"scholarship.{key} must be a non-empty string"
        if len(value.strip()) < minimum:
            return f"scholarship.{key} must be at least {minimum} characters"
    for key, lo, hi, minimum in SCHOLARSHIP_LIST_FIELDS:
        items = scholarship.get(key)
        if not isinstance(items, list) or not (lo <= len(items) <= hi):
            return f"scholarship.{key} must be a list of {lo}-{hi} entries"
        for item in items:
            if not isinstance(item, str) or len(item.strip()) < minimum:
                return f"scholarship.{key} entries must be strings of at least {minimum} characters"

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
    """Load the committed Active Inference analysis under ``root``.

    The refined summary, the frozen v1 baseline, and per-model files are each
    optional here for development fixtures. Missing inputs produce a warning
    and are omitted from rendering; no diagnostic value is ever synthesized.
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


def _load_required_json(
    path: Path,
    role: str,
    errors: list[str],
) -> dict[str, Any] | None:
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        errors.append(f"missing required {role}: {path.as_posix()}")
        return None
    except OSError as exc:
        errors.append(f"cannot read required {role} {path.as_posix()}: {exc}")
        return None
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        errors.append(f"cannot parse required {role} {path.as_posix()}: {exc}")
        return None
    if not isinstance(data, dict):
        errors.append(f"required {role} {path.as_posix()} is not a JSON object")
        return None
    return data


def _load_model_v3_evidence(
    evidence_dir: Path,
    code: str,
    errors: list[str],
) -> ModelV3Evidence:
    base = f"evidence/models/{code}"
    extracted = _load_required_json(
        evidence_dir / "models" / code / "extracted.json",
        f"model evidence {base}/extracted.json",
        errors,
    )
    simulation = _load_required_json(
        evidence_dir / "models" / code / "simulation.json",
        f"model evidence {base}/simulation.json",
        errors,
    )
    summary = _load_required_json(
        evidence_dir / "models" / code / "summary.json",
        f"model evidence {base}/summary.json",
        errors,
    )
    worked = _load_required_json(
        evidence_dir / "worked_examples" / f"{code}.json",
        f"worked example evidence/worked_examples/{code}.json",
        errors,
    )

    matrices: Mapping[str, Any] | None = None
    if extracted is not None:
        data_block = extracted.get("data")
        raw_matrices = data_block.get("matrices") if isinstance(data_block, Mapping) else None
        if not isinstance(raw_matrices, Mapping):
            errors.append(f"malformed model evidence {base}/extracted.json: missing data.matrices")
        else:
            try:
                matrices = {
                    key: raw_matrices[key] for key in ("A", "B", "C", "D", "E")
                }
                validate_matrices(
                    matrices["A"], matrices["B"], matrices["C"], matrices["D"], matrices["E"]
                )
            except (KeyError, TypeError, ValueError) as exc:
                errors.append(f"malformed matrices in {base}/extracted.json: {exc}")
                matrices = None

    if simulation is not None:
        beliefs = simulation.get("beliefs")
        params = simulation.get("model_parameters")
        if not isinstance(beliefs, list) or not beliefs:
            errors.append(f"malformed model evidence {base}/simulation.json: missing beliefs")
        elif not isinstance(beliefs[0], list) or len(beliefs[0]) < 2:
            errors.append(f"malformed model evidence {base}/simulation.json: beliefs[0] is not a joint belief vector")
        elif matrices is not None and len(beliefs[0]) != len(matrices["D"]):
            errors.append(
                f"malformed model evidence {base}/simulation.json: beliefs[0] length "
                f"{len(beliefs[0])} != joint states {len(matrices['D'])}"
            )
        gamma_value = params.get("gamma", DEFAULT_GAMMA) if isinstance(params, Mapping) else DEFAULT_GAMMA
        try:
            gamma = float(gamma_value)
            if not math.isfinite(gamma) or gamma <= 0:
                raise ValueError("gamma must be positive and finite")
        except (TypeError, ValueError) as exc:
            errors.append(f"malformed model evidence {base}/simulation.json: {exc}")

    if worked is not None:
        t0 = worked.get("t0")
        if not isinstance(t0, Mapping) or not isinstance(t0.get("actions"), list):
            errors.append(f"malformed worked example evidence/worked_examples/{code}.json: missing t0.actions")
        elif not isinstance(t0.get("posterior_q0"), list):
            errors.append(f"malformed worked example evidence/worked_examples/{code}.json: missing t0.posterior_q0")

    if summary is not None:
        for key in ("gnn_valid", "rendered", "executed", "simulation_success"):
            if key in summary and not isinstance(summary[key], bool):
                errors.append(f"malformed model summary {base}/summary.json: {key} is not boolean")

    return ModelV3Evidence(
        matrices=matrices,
        simulation=simulation,
        pipeline_summary=summary,
        worked_example=worked,
    )


def load_v3_evidence(root: Path = ROOT) -> V3Evidence:
    """Load the committed v3 evidence under ``root`` with strict error reporting.

    Missing or malformed required files are recorded in ``errors`` rather than
    silently omitted; the builder decides whether they are fatal (default mode)
    or dev-mode warnings (``--only-existing``).
    """
    root = Path(root).resolve()
    evidence_dir = root / "evidence"
    errors: list[str] = []
    loaded: dict[str, dict[str, Any] | None] = {}
    for attr, filename in V3_SUMMARY_FILES:
        loaded[attr] = _load_required_json(evidence_dir / filename, f"v3 evidence file evidence/{filename}", errors)

    summary_all = _load_required_json(
        evidence_dir / "summary.json", "evidence file evidence/summary.json", errors
    )
    gnn_version = str((summary_all or {}).get("gnn_version") or "unknown")
    pymdp_version = str((summary_all or {}).get("pymdp_version") or "unknown")

    models: dict[str, ModelV3Evidence] = {}
    for number in range(1, EXPECTED_IDEA_COUNT + 1):
        code = f"M{number:02d}"
        models[code] = _load_model_v3_evidence(evidence_dir, code, errors)

    return V3Evidence(
        robustness=loaded["robustness"],
        state_contingency=loaded["state_contingency"],
        normalized_metrics=loaded["normalized_metrics"],
        worked_summary=loaded["worked_summary"],
        interop=loaded["interop"],
        interop_sensitivity=loaded["interop_sensitivity"],
        models=models,
        gnn_version=gnn_version,
        pymdp_version=pymdp_version,
        errors=tuple(errors),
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


def _met_not(value: Any) -> str:
    if value is None:
        return "n/a"
    return "met" if bool(value) else "not met"


def _code_range(codes: list[str]) -> str:
    if not codes:
        return ""
    if len(codes) == 1:
        return codes[0]
    first, last = codes[0], codes[-1]
    if int(first[1:]) + len(codes) - 1 == int(last[1:]):
        return f"{first}\u2013{last}"
    return ", ".join(codes)


def _code_list(codes: Sequence[str]) -> str:
    if not codes:
        return "none"
    ordered = sorted(codes)
    # Group consecutive runs for compactness while preserving explicit codes.
    runs: list[str] = []
    index = 0
    while index < len(ordered):
        start = index
        while index + 1 < len(ordered) and int(ordered[index + 1][1:]) == int(ordered[index][1:]) + 1:
            index += 1
        if index > start:
            runs.append(f"{ordered[start]}\u2013{ordered[index]}")
        else:
            runs.append(ordered[start])
        index += 1
    return ", ".join(runs)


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
        if isinstance(value, float) and not math.isfinite(value):
            return "n/a"
        return f"{value:.6g}"
    return _text(value)


def _number(value: Any) -> float | None:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(number):
        return None
    return number


def _num(value: Any, digits: int = 3) -> str:
    number = _number(value)
    if number is None:
        return "n/a"
    if abs(number) < 0.5 * 10 ** (-digits):
        number = 0.0
    return f"{number:.{digits}f}"


def _signed(value: Any, digits: int = 3) -> str:
    number = _number(value)
    if number is None:
        return "n/a"
    if abs(number) < 0.5 * 10 ** (-digits):
        number = 0.0
    text = f"{abs(number):.{digits}f}"
    if number < 0:
        return f"-{text}"
    if number > 0:
        return f"+{text}"
    return text


def _sci(value: Any, digits: int = 2) -> str:
    number = _number(value)
    if number is None:
        return "n/a"
    return f"{number:.{digits}e}"


def _prob(value: Any) -> str:
    number = _number(value)
    if number is None:
        return "n/a"
    if 0 < abs(number) < 1e-3:
        return _sci(number, 2)
    return _num(number, 4)


def _vec(values: Any, digits: int = 3) -> str:
    if not isinstance(values, Sequence) or isinstance(values, (str, bytes)):
        return "n/a"
    return "(" + ", ".join(_num(item, digits) for item in values) + ")"


def _pct(value: Any, digits: int = 1) -> str:
    number = _number(value)
    if number is None:
        return "n/a"
    return f"{100.0 * number:.{digits}f}%"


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


def _action_name(section: Mapping[str, Any], index: int) -> str:
    model = section.get("gnn_model") if isinstance(section, Mapping) else None
    actions = model.get("actions") if isinstance(model, Mapping) else None
    if isinstance(actions, list) and 0 <= index < len(actions):
        item = actions[index]
        if isinstance(item, Mapping) and item.get("name") is not None:
            return _text(item["name"])
    return f"u{index}"


def _action_label(section: Mapping[str, Any], index: int, *, with_index: bool = True) -> str:
    name = _action_name(section, index)
    return f"u{index} \u2014 {name}" if with_index else name


def _action_set_text(section: Mapping[str, Any], indices: Any) -> str:
    if not isinstance(indices, Sequence) or isinstance(indices, (str, bytes)):
        return "none"
    items = [int(item) for item in indices]
    if not items:
        return "none"
    return ", ".join(f"u{index} ({_action_name(section, index)})" for index in sorted(items))


def _action_counts_text(section: Mapping[str, Any], counts: Any) -> str:
    if not isinstance(counts, Sequence) or isinstance(counts, (str, bytes)):
        return "n/a"
    pieces = []
    for index, count in enumerate(counts):
        pieces.append(f"u{index} {_action_name(section, index)} = {_plain(count)}")
    return "; ".join(pieces)


def _action_counts_short(counts: Any) -> str:
    if not isinstance(counts, Sequence) or isinstance(counts, (str, bytes)):
        return "n/a"
    return " / ".join(_plain(count) for count in counts)


def _model_n_actions(section: Mapping[str, Any]) -> int:
    model = section.get("gnn_model") if isinstance(section, Mapping) else None
    actions = model.get("actions") if isinstance(model, Mapping) else None
    if isinstance(actions, Sequence) and not isinstance(actions, (str, bytes)) and actions:
        return len(actions)
    return 3


def _model_label_legend(section: Mapping[str, Any]) -> str:
    model = section["gnn_model"]
    states = model.get("hidden_states") or []
    observations = model.get("observations") or []
    actions = model.get("actions") or []
    pieces: list[str] = []
    if states and isinstance(states[0], Mapping) and "gnn_name" in states[0]:
        state_parts = []
        joint = 1
        for item in states:
            size = int(item.get("size", len(item.get("levels") or [])) or 1)
            joint *= size
            levels = "/".join(_text(level) for level in (item.get("levels") or []))
            state_parts.append(f"{_text(item.get('gnn_name'))}({size}: {levels})")
        pieces.append(f"s0\u2013s{joint - 1} = joint states over " + " \u00d7 ".join(state_parts))
    else:
        for position, item in enumerate(states):
            index = int(item.get("index", position))
            pieces.append(f"s{index} = {_text(item.get('name', ''))}")
    if observations and isinstance(observations[0], Mapping) and "gnn_name" in observations[0]:
        obs_parts = []
        joint = 1
        for item in observations:
            size = int(item.get("size", len(item.get("levels") or [])) or 1)
            joint *= size
            levels = "/".join(_text(level) for level in (item.get("levels") or []))
            obs_parts.append(f"{_text(item.get('gnn_name'))}({size}: {levels})")
        pieces.append(f"o0\u2013o{joint - 1} = joint observations over " + " \u00d7 ".join(obs_parts))
    else:
        for position, item in enumerate(observations):
            index = int(item.get("index", position))
            pieces.append(f"o{index} = {_text(item.get('name', ''))}")
    for position, item in enumerate(actions):
        index = int(item.get("index", position))
        pieces.append(f"u{index} = {_text(item.get('name', ''))}")
    return "; ".join(pieces)


def _criteria_sentence(metrics: Mapping[str, Any], thresholds: Mapping[str, Any] | None) -> str:
    checks = metrics.get("checks") if isinstance(metrics.get("checks"), Mapping) else {}
    values = thresholds if isinstance(thresholds, Mapping) else {}
    max_share_thr = values.get("max_single_action_share", 0.8)
    pg_thr = values.get("min_preference_gain_exclusive", 0.0)
    efe_thr = values.get("max_efe_recomputation_error", 0.01)
    min_distinct = values.get("min_distinct_actions", 2)
    n_actions = int(metrics.get("num_actions") or 3)
    parts = [
        f"behavioral criterion {_met_not(checks.get('max_action_share'))} "
        f"(max single-action share {_num(metrics.get('max_action_share'))} \u2264 "
        f"{_plain(max_share_thr)})",
        f"preference-gain check {_met_not(checks.get('preference_gain'))} "
        f"(PG {_signed(metrics.get('preference_gain'))} > {_plain(pg_thr)})",
        f"EFE-consistency check {_met_not(checks.get('efe_recomputed'))} "
        f"(max |\u0394neg-EFE| {_sci(metrics.get('efe_recomputation_max_abs_error'))} \u2264 "
        f"{_plain(efe_thr)})",
        f"distinct-actions descriptive = {_plain(metrics.get('distinct_actions'))}/{n_actions} "
        f"(recorded minimum threshold {_plain(min_distinct)})",
    ]
    return (
        "Recorded design criteria (seed 0): "
        + "; ".join(parts)
        + ". These are post-hoc design targets, not independent quality gates: distinct actions is "
        "implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies "
        "numerical bookkeeping."
    )


# ---------------------------------------------------------------------------
# Per-idea README


def _scholarship_lines(section: Mapping[str, Any]) -> list[str]:
    sch = section.get("scholarship") if isinstance(section.get("scholarship"), Mapping) else {}
    lines = [
        "## Scholarship and modeling rationale",
        "",
        "Structured scholarly context authored alongside this model: how the formalization maps to its",
        "source, why its state space and parameters were chosen, what empirical observables could",
        "calibrate it, which rival interpretations remain, and what would justify revision. Parameters",
        "remain hand-authored illustrative priors, not fitted estimates.",
        "",
        "### Source grounding",
        "",
        *_prose(sch.get("source_grounding", "")),
        "",
        "### Modeling choices",
        "",
    ]
    for item in sch.get("modeling_choices", []) or []:
        lines.append(f"- {_text(item)}")
    lines += ["", "### Parameter rationale", ""]
    for item in sch.get("parameter_rationale", []) or []:
        lines.append(f"- {_text(item)}")
    lines += ["", "### Empirical anchors", ""]
    for item in sch.get("empirical_anchors", []) or []:
        lines.append(f"- {_text(item)}")
    lines += ["", "### Rival explanations", ""]
    for item in sch.get("rival_explanations", []) or []:
        lines.append(f"- {_text(item)}")
    lines += ["", "### Policy reading", "", *_prose(sch.get("policy_reading", "")), "", "### Revision conditions", ""]
    for item in sch.get("revision_conditions", []) or []:
        lines.append(f"- {_text(item)}")
    lines.append("")
    return lines


def _figure_lines(
    *,
    section: Mapping[str, Any],
    number: int,
    code: str,
    model_name: str,
    figure_available: bool,
    figure_pdf_available: bool,
    gnn_version: str,
    pymdp_version: str,
) -> list[str]:
    png_rel = f"../../manuscript/figures/models/{code}.png"
    pdf_rel = f"../../manuscript/figures/models_pdf/{code}.pdf"
    lines = ["## Figure", ""]
    if not figure_available:
        lines += [
            f"The per-model figure (`manuscript/figures/models/{code}.png`) is not built in this",
            "checkout. Run `scripts/build_visualizations.py` to render it; the committed repository",
            "includes both the PNG and vector PDF. See",
            "[`docs/visualization.md`](../../docs/visualization.md).",
            "",
        ]
        if figure_pdf_available:
            lines += [f"[vector PDF]({pdf_rel})", ""]
        return lines

    contributors = ", ".join(_text(name) for name in section["contributors"])
    title = _text(section["title"])
    group = _text(section["section"])
    legend = _model_label_legend(section)
    model = section["gnn_model"]
    n_actions = _model_n_actions(section)
    n_factors = len(model.get("hidden_states") or [])
    n_modalities = len(model.get("observations") or [])
    action_slice_text = f"u0\u2013u{n_actions - 1}" if n_actions > 1 else "u0"
    alt = f"Model {number} ({code}) \u2014 {model_name}: six-panel evidence figure"
    caption = (
        f"**Model {number} ({code}) \u2014 {model_name}.** Six-panel evidence figure for the "
        f"Big Idea \u201c{title}\u201d ({contributors}; {group}), generated from the committed "
        f"illustrative matrices and seed-0 PyMDP rollout in `evidence/models/{code}/` "
        f"(GNN {gnn_version}; PyMDP {pymdp_version}). Panels: **A** \u2014 joint likelihood "
        f"`A[o,s]` composed from {n_modalities} observation modalities; **B** \u2014 joint dynamics "
        f"`B[u,s\u2032,s]` composed from {n_factors} state factors ({n_actions} action slices "
        f"{action_slice_text}; rows next state s\u2032, columns previous state s; each column sums to 1); **C** \u2014 "
        f"log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** \u2014 "
        f"closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and "
        f"chosen-action strips; **E** \u2014 chosen expected utility EU and expected state "
        f"information gain IG with maximum policy posterior probability max \u03c0; **F** \u2014 "
        f"diagnostics (action counts, distinct actions, normalized action entropy H, max "
        f"single-action share, preference gain \u0394C, mean chosen EU/IG, mean policy entropy and "
        f"max policy probability, belief entropy initial \u2192 final, EFE recomputation max abs "
        f"error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, "
        f"expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE "
        f"convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; \u0394C, preference gain "
        f"in nats; max \u03c0, maximum policy posterior probability. Short codes in the figure map "
        f"to the model-card labels: {legend}. The model is an illustrative factored categorical "
        f"POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, "
        f"or test of the a16z thesis."
    )
    links = [f"[PNG]({png_rel})"]
    if figure_pdf_available:
        links.append(f"[vector PDF]({pdf_rel})")
    else:
        links.append("vector PDF not built in this checkout")
    links.append("[Visualization format](../../docs/visualization.md)")
    lines += [
        f"![{alt}]({png_rel})",
        "",
        caption,
        "",
        " \u00b7 ".join(links),
        "",
    ]
    return lines


def _formal_model_lines(
    *,
    section: Mapping[str, Any],
    code: str,
    matrices: Mapping[str, Any] | None,
    simulation: Mapping[str, Any] | None,
) -> list[str]:
    lines = ["## Auto-numbered formal model", ""]
    if matrices is None or simulation is None:
        lines += [
            f"Instantiated equations are unavailable in this checkout because "
            f"`evidence/models/{code}/extracted.json` or `evidence/models/{code}/simulation.json` "
            "is missing or malformed. The shared definitions and global equations live in "
            "[`docs/formalisms.md`](../../docs/formalisms.md) and the paper. Rerun the evidence "
            "stage and then this builder.",
            "",
        ]
        return lines
    try:
        params = simulation.get("model_parameters")
        gamma_value = params.get("gamma", DEFAULT_GAMMA) if isinstance(params, Mapping) else DEFAULT_GAMMA
        gamma = float(gamma_value)
        beliefs = simulation.get("beliefs")
        if not isinstance(beliefs, list) or not beliefs:
            raise ValueError("simulation.beliefs is missing")
        q0 = beliefs[0]
        equations = model_equations_for(section, matrices, gamma=gamma, q0=q0)
    except (FormalismError, TypeError, ValueError, KeyError) as exc:
        lines += [
            f"Instantiated equations could not be generated for {code}: {exc}. The shared "
            "definitions and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) "
            "and the paper.",
            "",
        ]
        return lines

    first = equations.equations[0].display if equations.equations else "(n/a)"
    last = equations.equations[-1].display if equations.equations else "(n/a)"
    lines += [
        f"These equations instantiate the shared family definitions for this model from "
        f"`evidence/models/{code}/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded "
        f"precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in "
        f"`evidence/models/{code}/simulation.json`. Numbers {first}\u2013{last} are generated "
        f"automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, "
        f"the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) "
        f"and the paper.",
        "",
    ]
    lines.extend(equations.as_markdown(heading_level=3).rstrip().splitlines())
    lines.append("")
    return lines


def _worked_example_lines(
    *,
    section: Mapping[str, Any],
    code: str,
    worked_example: Mapping[str, Any] | None,
    matrices: Mapping[str, Any] | None,
) -> list[str]:
    lines = ["## Worked two-step example (t = 0 policy, t = 1 belief update)", ""]
    if not isinstance(worked_example, Mapping):
        lines += [
            f"No committed worked-example file (`evidence/worked_examples/{code}.json`) is present "
            "in this checkout, so no t=0 table is rendered rather than inventing numbers. Run "
            "`scripts/build_worked_examples.py` and rerun this builder.",
            "",
        ]
        return lines
    t0 = worked_example.get("t0")
    if not isinstance(t0, Mapping):
        lines += [
            f"The worked-example file `evidence/worked_examples/{code}.json` has no `t0` block in "
            "this checkout; no values are invented.",
            "",
        ]
        return lines

    actions = sorted(
        (item for item in t0.get("actions", []) if isinstance(item, Mapping)),
        key=lambda item: int(item.get("index", 0)),
    )
    observation_index = t0.get("observation_index")
    observation_label = _text(t0.get("observation_label", ""))
    posterior = _vec(t0.get("posterior_q0"), 4)
    prior = _vec(t0.get("prior_D"), 4)
    lines += [
        f"At `t = 0` the observation is `o{_plain(observation_index)}` \u2014 \u201c{observation_label}\u201d "
        f"(index {_plain(observation_index)}, C = {_signed(t0.get('observed_preference_C_o0'), 3)}); "
        f"the prior is `D = {prior}` and the posterior after that observation is "
        f"`q0 = {posterior}` (`simulation.beliefs[0]`). Prior-predictive expected preference = "
        f"{_num(t0.get('prior_predictive_expected_preference'), 3)}. Values are copied from "
        f"[`evidence/worked_examples/{code}.json`](../../evidence/worked_examples/{code}.json).",
        "",
    ]
    e_vector: Sequence[Any] | None = None
    if isinstance(matrices, Mapping) and isinstance(matrices.get("E"), Sequence):
        e_vector = matrices["E"]
    tolerance = DEFAULT_WORKED_TOLERANCE
    check = worked_example.get("check")
    if isinstance(check, Mapping) and _number(check.get("tolerance")) is not None:
        tolerance = float(check["tolerance"])

    selected_index = t0.get("selected_action_index")
    rows: list[list[Any]] = []
    for item in actions:
        index = int(item.get("index", 0))
        label = _action_label(section, index)
        if index == selected_index:
            action_cell = f"**{label}** (selected)"
        else:
            action_cell = label
        e_value = e_vector[index] if isinstance(e_vector, Sequence) and index < len(e_vector) else None
        pymdp_neg = _number(item.get("pymdp_neg_efe"))
        pymdp_prob = _number(item.get("pymdp_policy_probability"))
        local_neg = _number(item.get("neg_efe"))
        local_prob = _number(item.get("policy_probability"))
        diffs: list[float] = []
        if pymdp_neg is not None and local_neg is not None:
            diffs.append(abs(local_neg - pymdp_neg))
        if pymdp_prob is not None and local_prob is not None:
            diffs.append(abs(local_prob - pymdp_prob))
        if len(diffs) == 2:
            max_diff = max(diffs)
            agreement = f"yes (max |Δ| = {_sci(max_diff)})" if max_diff <= tolerance else f"no (max |Δ| = {_sci(max_diff)})"
        else:
            agreement = "n/a"
        rows.append(
            [
                action_cell,
                _vec(item.get("predicted_next_state"), 3),
                _vec(item.get("predicted_observation"), 3),
                _signed(item.get("expected_utility"), 3),
                _signed(item.get("info_gain"), 3),
                _signed(item.get("neg_efe"), 3),
                _num(e_value, 3),
                _prob(item.get("policy_probability")),
                agreement,
            ]
        )
    headers = [
        "Action (u index \u2014 label)",
        "q(s'|u)",
        "q(o|u)",
        "EU",
        "IG",
        "neg-EFE",
        "E[u]",
        "q(\u03c0=u)",
        "PyMDP agreement",
    ]
    lines += _table(headers, rows)
    lines.append("")

    highest_index = t0.get("highest_policy_probability_action_index")
    highest_item = next(
        (item for item in actions if int(item.get("index", -1)) == int(highest_index)),
        None,
    )
    if highest_item is not None:
        h_idx = int(highest_item.get("index", 0))
        h_label = _action_label(section, h_idx)
        lines.append(
            f"Highest policy probability at t = 0: {h_label}, "
            f"`q(\u03c0=u{h_idx}) = {_prob(highest_item.get('policy_probability'))}`, with "
            f"EU = {_signed(highest_item.get('expected_utility'), 3)}, "
            f"IG = {_signed(highest_item.get('info_gain'), 3)}, and "
            f"neg-EFE = {_signed(highest_item.get('neg_efe'), 3)} "
            f"(neg-EFE = EU + IG)."
        )
    else:
        lines.append("Highest policy probability action is not recorded in the worked-example JSON.")
    sampled_index = t0.get("selected_action_index")
    sampled_label = _text(t0.get("selected_action_label") or _action_label(section, int(sampled_index or 0)))
    if isinstance(check, Mapping):
        if "all_checks_passed" in check:
            all_checks_passed = bool(check["all_checks_passed"])
        else:
            boolean_checks = [value for value in check.values() if isinstance(value, bool)]
            all_checks_passed = all(boolean_checks) if boolean_checks else None
    else:
        all_checks_passed = None
    lines += [
        f"Sampled action at t = 0: u{_plain(sampled_index)} \u2014 {sampled_label} "
        f"(matches highest-probability action: {_yes_no(t0.get('selected_action_is_highest_probability'))}). "
        f"Max |Δneg-EFE| = {_sci(t0.get('max_abs_efe_error'))}; max |Δq(\u03c0)| = "
        f"{_sci(t0.get('max_abs_policy_probability_error'))} (tolerance = {_sci(tolerance)}; "
        f"all checks passed: {_yes_no(all_checks_passed) if all_checks_passed is not None else 'n/a'}). "
        f"These are numeric consequences of the illustrative matrices at timestep 0, not a new "
        f"simulation or an empirical forecast; formulas are in "
        f"[`docs/formalisms.md`](../../docs/formalisms.md).",
        "",
    ]
    t1 = worked_example.get("t1") if isinstance(worked_example.get("t1"), Mapping) else None
    if isinstance(t1, Mapping):
        t1_check = check.get("pymdp_t1_belief_within_tolerance") if isinstance(check, Mapping) else None
        lines += [
            f"At `t = 1`, under the recorded action `u{_plain(t1.get('action_index'))}` "
            f"(\u201c{_text(t1.get('action_label', ''))}\u201d) and observation "
            f"`o{_plain(t1.get('observation_index'))}` (\u201c{_text(t1.get('observation_label', ''))}\u201d), "
            f"the predicted next state is `p1 = {_vec(t1.get('predicted_next_state'), 4)}`, the "
            f"unnormalized update is `{_vec(t1.get('unnormalized_posterior'), 4)}`, and the "
            f"posterior is `q1 = {_vec(t1.get('posterior_q1'), 4)}`. PyMDP's committed "
            f"`simulation.beliefs[1]` is `{_vec(t1.get('pymdp_q1'), 4)}`, with maximum absolute "
            f"error {_sci(t1.get('max_abs_belief_error'))} (within tolerance: "
            f"{_yes_no(t1_check)}). The JSON also stores the per-observation EU terms and the joint "
            f"state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.",
            "",
        ]
    return lines


def _active_inference_reading_lines(section: Mapping[str, Any]) -> list[str]:
    active_reading = section["active_inference"]
    return [
        "## Active inference reading",
        "",
        "This reading is the model author's design intent for how the illustrative model is meant",
        "to perform Active Inference; it is authored prose, not an observed result or an empirical",
        "claim. Observed diagnostics follow in the evidence section.",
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
    ]


def _seed0_evidence_lines(
    *,
    section: Mapping[str, Any],
    code: str,
    active_inference: Mapping[str, Any] | None,
    baseline_model: Mapping[str, Any] | None,
    thresholds: Mapping[str, Any] | None,
    pipeline_summary: Mapping[str, Any] | None,
) -> list[str]:
    lines = ["### Seed-0 official rollout (v3)", ""]
    metrics = active_inference.get("metrics") if isinstance(active_inference, Mapping) else None
    if not isinstance(metrics, Mapping):
        lines += [
            f"No per-model active-inference analysis file (`evidence/active_inference/{code}.json`)",
            "is present in this checkout, so this page reports no rollout diagnostics rather than",
            "inventing numbers. The full repository includes the file; definitions live in",
            "[`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md).",
            "",
        ]
        if isinstance(baseline_model, Mapping) and baseline_model:
            lines += [
                f"Baseline contrast: v1 baseline: {_plain(baseline_model.get('distinct_actions'))} "
                f"distinct actions, max action share {_num(baseline_model.get('max_action_share'))} "
                f"({_met_not((baseline_model.get('checks') or {}).get('max_action_share'))}); "
                f"refined seed-0 metrics are missing in this checkout.",
                "",
            ]
        return lines

    checks = metrics.get("checks") if isinstance(metrics.get("checks"), Mapping) else {}
    counts_text = _action_counts_text(section, metrics.get("action_counts"))
    pipeline_bits: list[str] = []
    if isinstance(pipeline_summary, Mapping):
        pipeline_bits = [
            f"GNN valid {_yes_no(pipeline_summary.get('gnn_valid'))}",
            f"rendered {_yes_no(pipeline_summary.get('rendered'))}",
            f"executed {_yes_no(pipeline_summary.get('executed'))}",
            f"simulated {_yes_no(pipeline_summary.get('simulation_success'))}",
        ]
        pipeline_extra = (
            f"; {_plain(pipeline_summary.get('variables'))} variables, "
            f"{_plain(pipeline_summary.get('connections'))} connections; "
            f"horizon {_plain(metrics.get('timesteps') or pipeline_summary.get('num_timesteps'))} steps"
        )
        pipeline_text = " / ".join(pipeline_bits) + pipeline_extra
    else:
        pipeline_text = (
            f"pipeline summary unavailable in this checkout; horizon "
            f"{_plain(metrics.get('timesteps'))} steps"
        )

    belief_text = "n/a"
    initial = metrics.get("belief_entropy_initial")
    final = metrics.get("belief_entropy_final")
    if initial is not None and final is not None:
        belief_text = f"{_num(initial)} \u2192 {_num(final)}"
        reduction = metrics.get("belief_entropy_reduction")
        if reduction is not None:
            belief_text += f" (reduction {_signed(reduction)})"

    n_actions = _model_n_actions(section)
    rows = [
        ["Standalone pipeline and horizon", pipeline_text],
        ["Action counts (seed 0)", counts_text],
        [f"Distinct actions (of {n_actions}, descriptive)", _plain(metrics.get("distinct_actions"))],
        ["Normalized action entropy", _num(metrics.get("action_entropy_normalized"))],
        ["Max single-action share", _num(metrics.get("max_action_share"))],
        ["Preference gain", _signed(metrics.get("preference_gain"))],
        ["Mean chosen expected utility (EU)", _num(metrics.get("mean_chosen_expected_utility"))],
        ["Mean chosen information gain (IG)", _num(metrics.get("mean_chosen_info_gain"))],
        ["Mean chosen neg-EFE", _num(metrics.get("mean_chosen_neg_efe"))],
        ["Policy entropy (normalized mean)", _num(metrics.get("policy_entropy_normalized_mean"))],
        ["Belief entropy, initial \u2192 final", belief_text],
        ["EFE recomputation max abs error", _sci(metrics.get("efe_recomputation_max_abs_error"))],
    ]
    lines += _table(["Diagnostic", "Value"], rows)
    lines += [
        "",
        _criteria_sentence(metrics, thresholds),
        "",
        "Diagnostics are consequences of the illustrative matrices under the seeded PyMDP",
        "rollout: model mechanics, not an empirical forecast. Definitions and sign conventions",
        "are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);",
        "the corpus dashboard is [`fig_active_inference_dashboard.png`]"
        "(../../manuscript/figures/fig_active_inference_dashboard.png).",
        "",
    ]

    if isinstance(baseline_model, Mapping) and baseline_model:
        b_checks = baseline_model.get("checks") if isinstance(baseline_model.get("checks"), Mapping) else {}
        baseline_rows = [
            [
                f"Distinct actions (of {n_actions})",
                _plain(baseline_model.get("distinct_actions")),
                _plain(metrics.get("distinct_actions")),
            ],
            [
                "Max single-action share (behavioral criterion)",
                f"{_num(baseline_model.get('max_action_share'))} "
                f"({_met_not(b_checks.get('max_action_share'))})",
                f"{_num(metrics.get('max_action_share'))} ({_met_not(checks.get('max_action_share'))})",
            ],
            [
                "Normalized action entropy",
                _num(baseline_model.get("action_entropy_normalized")),
                _num(metrics.get("action_entropy_normalized")),
            ],
            [
                "Preference gain (raw nats)",
                _signed(baseline_model.get("preference_gain")),
                _signed(metrics.get("preference_gain")),
            ],
            [
                "Mean chosen EU (raw nats)",
                _num(baseline_model.get("mean_chosen_expected_utility")),
                _num(metrics.get("mean_chosen_expected_utility")),
            ],
            [
                "Mean chosen IG",
                _num(baseline_model.get("mean_chosen_info_gain")),
                _num(metrics.get("mean_chosen_info_gain")),
            ],
        ]
        lines += [
            "Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary",
            "per-model nats, so compare directions and scale-free values rather than raw magnitudes):",
            "",
            *_table(
                ["Metric", "v1 baseline (seed 0)", "v3 refined (seed 0)"],
                baseline_rows,
            ),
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


def _multiseed_lines(
    *,
    section: Mapping[str, Any],
    robustness_model: Mapping[str, Any] | None,
) -> list[str]:
    lines = ["### Multi-seed robustness (seeds 0\u20134)", ""]
    if not isinstance(robustness_model, Mapping):
        lines += [
            "No per-model multi-seed robustness entry is present in this checkout "
            "(`evidence/robustness_summary.json`); no seed-stability values are invented.",
            "",
        ]
        return lines
    metrics_by_seed = robustness_model.get("metrics_by_seed")
    if not isinstance(metrics_by_seed, Mapping) or not metrics_by_seed:
        lines += ["The multi-seed robustness entry has no `metrics_by_seed` block.", ""]
        return lines
    seeds = sorted(int(key) for key in metrics_by_seed)
    seed_span = f"{seeds[0]}\u2013{seeds[-1]}" if seeds else "n/a"
    pass_count = robustness_model.get("pass_count")
    total_seeds = len(seeds)
    passing = robustness_model.get("passes_all_seeds")
    failing = robustness_model.get("failing_gates_any_seed")
    failing_text = ", ".join(f"`{_text(item)}`" for item in failing) if isinstance(failing, list) and failing else "none"
    lines += [
        f"Meets recorded criteria on {_plain(pass_count)}/{total_seeds} seeds (seeds {seed_span}; "
        f"passes_all_seeds = {_yes_no(passing)}). Failing criteria across seeds: {failing_text}.",
        "",
    ]
    means = robustness_model.get("mean") if isinstance(robustness_model.get("mean"), Mapping) else {}
    mins = robustness_model.get("min") if isinstance(robustness_model.get("min"), Mapping) else {}
    maxs = robustness_model.get("max") if isinstance(robustness_model.get("max"), Mapping) else {}
    if means:
        lines += [
            f"Across seeds {seed_span}: distinct actions {_plain(mins.get('distinct_actions'))}"
            f"\u2013{_plain(maxs.get('distinct_actions'))} (mean {_num(means.get('distinct_actions'))}); "
            f"normalized action entropy {_num(mins.get('action_entropy_normalized'))}"
            f"\u2013{_num(maxs.get('action_entropy_normalized'))} "
            f"(mean {_num(means.get('action_entropy_normalized'))}); preference gain "
            f"{_signed(mins.get('preference_gain'))}\u2013{_signed(maxs.get('preference_gain'))} "
            f"(mean {_signed(means.get('preference_gain'))}); max action share "
            f"{_num(mins.get('max_action_share'))}\u2013{_num(maxs.get('max_action_share'))} "
            f"(mean {_num(means.get('max_action_share'))}).",
            "",
        ]
    gate_failures = robustness_model.get("gate_failures_by_seed")
    if isinstance(gate_failures, Mapping):
        failed_details = []
        for seed in seeds:
            block = gate_failures.get(str(seed))
            if isinstance(block, Mapping):
                failed = [key for key, value in block.items() if value]
                if failed:
                    failed_details.append(f"seed {seed}: {', '.join(failed)}")
        if failed_details:
            lines += ["Failing criterion/seed details: " + "; ".join(failed_details) + ".", ""]

    rows: list[list[Any]] = []
    for seed in seeds:
        block = metrics_by_seed.get(str(seed))
        if not isinstance(block, Mapping):
            continue
        checks = block.get("checks") if isinstance(block.get("checks"), Mapping) else {}
        failed = [key for key, value in checks.items() if not value]
        if failed:
            criteria_cell = "not met (" + ", ".join(failed) + ")"
        else:
            criteria_cell = "met"
        rows.append(
            [
                str(seed),
                _action_counts_short(block.get("action_counts")),
                _plain(block.get("distinct_actions")),
                _num(block.get("action_entropy_normalized")),
                _signed(block.get("preference_gain")),
                _num(block.get("max_action_share")),
                criteria_cell,
            ]
        )
    lines += _table(
        [
            "Seed",
            "Action counts",
            "Distinct",
            "Normalized action entropy",
            "Preference gain",
            "Max action share",
            "Recorded criteria",
        ],
        rows,
        align=["---:", "---", "---:", "---:", "---:", "---:", "---"],
    )
    lines += [
        "",
        "Seed variation comes from PyMDP/JAX observation and state sampling over the same "
        "hand-authored priors; seeds 0\u20134 are a small fixed evaluation set, not a population "
        "sample. Seed 0 is the design snapshot and should be read alongside this sweep.",
        "",
    ]
    return lines


def _state_contingency_lines(
    *,
    section: Mapping[str, Any],
    state_contingency_model: Mapping[str, Any] | None,
) -> list[str]:
    lines = ["### State contingency (belief-simplex grid)", ""]
    if not isinstance(state_contingency_model, Mapping):
        lines += [
            "No per-model state-contingency entry is present in this checkout "
            "(`evidence/state_contingency_summary.json`); no grid-diagnostic values are invented.",
            "",
        ]
        return lines
    grid_points = state_contingency_model.get("grid_points")
    opt_counts = state_contingency_model.get("optimal_action_counts") or []
    opt_fractions = state_contingency_model.get("optimal_action_fractions") or []
    best_ig_counts = state_contingency_model.get("best_ig_action_counts") or []
    observed_counts = state_contingency_model.get("observed_action_counts") or []
    rows = []
    opt_cells = []
    ig_cells = []
    obs_cells = []
    n_actions = len(opt_counts) if opt_counts else _model_n_actions(section)
    for index in range(n_actions):
        count = opt_counts[index] if index < len(opt_counts) else None
        fraction = opt_fractions[index] if index < len(opt_fractions) else None
        if fraction is None and _number(count) is not None and _number(grid_points):
            fraction = float(count) / float(grid_points)
        opt_cells.append(
            f"{_plain(count)} ({_pct(fraction)})" if count is not None else "n/a"
        )
        ig_count = best_ig_counts[index] if index < len(best_ig_counts) else None
        ig_cells.append(_plain(ig_count))
        obs_count = observed_counts[index] if index < len(observed_counts) else None
        obs_cells.append(_plain(obs_count))
    rows.append(["Policy-argmax grid points (of " + _plain(grid_points) + ")", *opt_cells])
    rows.append(["Best-IG grid points", *ig_cells])
    rows.append(["Observed seed-0 action counts", *obs_cells])
    lines += [
        f"Grid diagnostic over the uniform belief simplex ({_plain(grid_points)} points; "
        f"`gamma = {_plain(state_contingency_model.get('gamma'))}`), not a gate:",
        "",
        *_table(
            [
                "Grid diagnostic",
                *[_action_label(section, index) for index in range(n_actions)],
            ],
            rows,
            align=["---", *["---:"] * n_actions],
        ),
        "",
    ]
    unused = state_contingency_model.get("unused_actions") or []
    never_observed_optimal = state_contingency_model.get("never_observed_but_optimal_on_grid") or []
    observed_not_optimal = state_contingency_model.get("never_optimal_on_grid_but_observed") or []
    lines += [
        f"`n_optimal_actions = {_plain(state_contingency_model.get('n_optimal_actions'))}/{n_actions}` "
        f"(normalized simplex action entropy "
        f"{_num(state_contingency_model.get('simplex_action_entropy_normalized'))}); "
        f"grid-optimal actions: {_action_set_text(section, state_contingency_model.get('grid_optimal_actions'))}; "
        f"observed seed-0 actions: {_action_set_text(section, state_contingency_model.get('observed_actions'))}; "
        f"unused in seed 0: {_action_set_text(section, unused)}; "
        f"grid-optimal actions never observed (unexercised key actions): "
        f"{_action_set_text(section, never_observed_optimal)}; observed actions never optimal on grid: "
        f"{_action_set_text(section, observed_not_optimal)}.",
        "",
        "Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; "
        "best-IG means expected state information gain argmax. Ties use the deterministic "
        "lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability "
        "claim or a quality gate; see "
        "[`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).",
        "",
    ]
    if unused:
        grid_never_optimal = state_contingency_model.get("grid_never_optimal_actions") or []
        observed_count = len(state_contingency_model.get("observed_actions") or [])
        never_unused = [a for a in unused if a in grid_never_optimal]
        unexercised_unused = [a for a in unused if a not in grid_never_optimal]
        if never_unused and not unexercised_unused:
            lines += [
                f"This model uses {observed_count} of {n_actions} actions in its seed-0 rollout; the unused action is "
                "never policy-optimal on the grid (a documented dominated foil), while every observed "
                "action is grid-optimal somewhere.",
                "",
            ]
        elif unexercised_unused and not never_unused:
            lines += [
                f"This model uses {observed_count} of {n_actions} actions in its seed-0 rollout; the unused action is "
                "policy-optimal on part of the belief simplex but unexercised at seed 0, while every "
                "observed action is grid-optimal somewhere.",
                "",
            ]
        else:
            lines += [
                f"This model uses {observed_count} of {n_actions} actions in its seed-0 rollout; unused actions {unused}: "
                f"{never_unused} are never policy-optimal on the grid and {unexercised_unused} are "
                "grid-optimal somewhere but unexercised, while every observed action is grid-optimal somewhere.",
                "",
            ]
    return lines


def _scale_free_lines(
    *,
    normalized_model: Mapping[str, Any] | None,
) -> list[str]:
    lines = ["### Scale-free payoff", ""]
    if not isinstance(normalized_model, Mapping):
        lines += [
            "No per-model normalized-metrics entry is present in this checkout "
            "(`evidence/normalized_metrics_summary.json`); no scale-free values are invented.",
            "",
        ]
        return lines
    v1 = normalized_model.get("v1") if isinstance(normalized_model.get("v1"), Mapping) else {}
    v2 = normalized_model.get("v2") if isinstance(normalized_model.get("v2"), Mapping) else {}
    rows = []
    for label, key in (
        ("Normalized preference gain `PG / range(C)`", "preference_gain_normalized"),
        ("Chosen EU quantile `(EU - min C) / range(C)`", "chosen_eu_quantile"),
        ("Preference range `max C - min C` (raw nats)", "c_range"),
    ):
        first = _number(v1.get(key))
        second = _number(v2.get(key))
        change = second - first if first is not None and second is not None else None
        rows.append([label, _num(first, 3), _num(second, 3), _signed(change, 3)])
    lines += _table(
        ["Scale-free metric", "v1 baseline", "v3 refined", "Change (v3 \u2212 v1)"],
        rows,
        align=["---", "---:", "---:", "---:"],
    )
    lines += [
        "",
        "Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed "
        "between versions (compare this model's raw and normalized values in "
        "[`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). "
        "Normalized values divide by each model's own `range(C)` so units are comparable across the "
        "corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).",
        "",
    ]
    return lines


def _sensitivity_lines(
    *,
    section: Mapping[str, Any],
    sensitivity_models: Mapping[str, Mapping[str, Any]] | None,
) -> list[str]:
    lines = ["### Parameter sensitivity (seed 0)", ""]
    if not isinstance(sensitivity_models, Mapping) or not sensitivity_models:
        lines += [
            "No per-model sensitivity entries are present in this checkout "
            "(`evidence/robustness_summary.json`); no perturbation outcomes are invented.",
            "",
        ]
        return lines
    perturbations = sorted(key for key in sensitivity_models if key != "baseline")
    if not perturbations:
        lines += ["No perturbation conditions are recorded in this checkout.", ""]
        return lines
    failing: list[str] = []
    for condition in perturbations:
        entry = sensitivity_models.get(condition)
        if not isinstance(entry, Mapping):
            continue
        checks_lost = entry.get("checks_lost") or []
        if checks_lost or entry.get("thresholds_passed") is False:
            lost = ", ".join(f"`{_text(item)}`" for item in checks_lost) or "recorded criteria"
            failing.append(
                f"`{condition}`: lost {lost} (action counts "
                f"`{_action_counts_short(entry.get('action_counts'))}`, distinct actions "
                f"{_plain(entry.get('distinct_actions'))}, max share "
                f"{_num(entry.get('max_action_share'))}, preference gain "
                f"{_signed(entry.get('preference_gain'))})"
            )
    if not failing:
        condition_list = ", ".join(f"`{name}`" for name in perturbations)
        lines += [
            f"Met recorded criteria under all seed-0 parameter perturbations "
            f"({len(perturbations)} one-factor conditions: {condition_list}). Conditions: C salience "
            "scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a "
            "selected fragility screen, not a global sensitivity analysis or posterior predictive "
            "check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).",
            "",
        ]
    else:
        lines += [
            f"Recorded criteria were not met under {len(failing)} of {len(perturbations)} seed-0 "
            "one-factor perturbations:",
            "",
        ]
        lines += [f"- {item}." for item in failing]
        preserved = len(perturbations) - len(failing)
        lines += [
            "",
            f"The other {preserved} perturbation(s) preserved the recorded criteria. This is a "
            "selected one-factor fragility screen, not a global sensitivity analysis or posterior "
            "predictive check; see [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).",
            "",
        ]
    return lines


def _active_inference_evidence_lines(
    *,
    section: Mapping[str, Any],
    code: str,
    active_inference: Mapping[str, Any] | None,
    baseline_model: Mapping[str, Any] | None,
    thresholds: Mapping[str, Any] | None,
    pipeline_summary: Mapping[str, Any] | None,
    robustness_model: Mapping[str, Any] | None,
    state_contingency_model: Mapping[str, Any] | None,
    normalized_model: Mapping[str, Any] | None,
    sensitivity_models: Mapping[str, Mapping[str, Any]] | None,
) -> list[str]:
    lines = ["## Active inference evidence (v3)", ""]
    lines += _seed0_evidence_lines(
        section=section,
        code=code,
        active_inference=active_inference,
        baseline_model=baseline_model,
        thresholds=thresholds,
        pipeline_summary=pipeline_summary,
    )
    lines += _multiseed_lines(section=section, robustness_model=robustness_model)
    lines += _state_contingency_lines(
        section=section, state_contingency_model=state_contingency_model
    )
    lines += _scale_free_lines(normalized_model=normalized_model)
    lines += _sensitivity_lines(section=section, sensitivity_models=sensitivity_models)
    return lines


def render_idea_readme(
    section: dict[str, Any],
    *,
    active_inference: Mapping[str, Any] | None = None,
    baseline_model: Mapping[str, Any] | None = None,
    thresholds: Mapping[str, Any] | None = None,
    figure_available: bool = True,
    figure_pdf_available: bool = True,
    worked_example: Mapping[str, Any] | None = None,
    matrices: Mapping[str, Any] | None = None,
    simulation: Mapping[str, Any] | None = None,
    pipeline_summary: Mapping[str, Any] | None = None,
    robustness_model: Mapping[str, Any] | None = None,
    state_contingency_model: Mapping[str, Any] | None = None,
    normalized_model: Mapping[str, Any] | None = None,
    sensitivity_models: Mapping[str, Mapping[str, Any]] | None = None,
    gnn_version: str = "unknown",
    pymdp_version: str = "unknown",
) -> str:
    """Render the human-readable v3 README for one complete idea section.

    Evidence arguments are optional so a partial development checkout (or a
    hermetic unit test) renders explicit missing-data notes instead of
    inventing values; the repository builder enforces their presence in the
    default mode.
    """
    reason = section_incompleteness(section)
    if reason is not None:
        raise CatalogError(f"cannot render incomplete section: {reason}")

    model = section["gnn_model"]
    interop = section["interoperability"]
    evaluation = section["evaluation"]
    source = section["source"]
    contributors = ", ".join(_text(name) for name in section["contributors"])
    code = _text(section["code"])
    number = int(section["number"])
    model_name = _text(model["name"])

    lines: list[str] = [
        GENERATED_MARKER,
        "",
        f"# {code} \u2014 {_text(section['title'])}",
        "",
        "> **Generated file (v6 catalog).** This page is generated from [`section.yaml`](section.yaml),",
        "> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml), and committed",
        "> evidence under [`evidence/`](../../evidence/) by `scripts/build_repo.py`, including",
        "> auto-numbered instantiated equations, a worked two-step example, the Active Inference",
        "> reading, and v3 robustness/state-contingency/scale-free diagnostics. Do not edit it by hand:",
        "> edit `section.yaml` (and `model.gnn.md` for GNN matrices), regenerate evidence, then rerun",
        "> the builder.",
        "",
        "[Ideas catalog](../README.md) \u00b7 [Formalisms](../../docs/formalisms.md) \u00b7 "
        "[Active inference metrics](../../docs/active_inference_metrics.md) \u00b7 "
        "[Robustness](../../docs/robustness_analysis.md) \u00b7 "
        "[State contingency](../../docs/state_contingency_analysis.md) \u00b7 "
        "[Visualization](../../docs/visualization.md) \u00b7 "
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
    lines.append("")

    lines += _figure_lines(
        section=section,
        number=number,
        code=code,
        model_name=model_name,
        figure_available=figure_available,
        figure_pdf_available=figure_pdf_available,
        gnn_version=gnn_version,
        pymdp_version=pymdp_version,
    )
    lines += _formal_model_lines(
        section=section, code=code, matrices=matrices, simulation=simulation
    )
    lines += _worked_example_lines(
        section=section, code=code, worked_example=worked_example, matrices=matrices
    )
    lines += _active_inference_reading_lines(section)
    lines += _active_inference_evidence_lines(
        section=section,
        code=code,
        active_inference=active_inference,
        baseline_model=baseline_model,
        thresholds=thresholds,
        pipeline_summary=pipeline_summary,
        robustness_model=robustness_model,
        state_contingency_model=state_contingency_model,
        normalized_model=normalized_model,
        sensitivity_models=sensitivity_models,
    )

    lines += [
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
        f"- **Preference (`C`, modality log-preferences):** {_text(model['preference'])}",
        f"- **Dynamics (`B`, factor transitions):** {_text(model['dynamics'])}",
        f"- **Prior (`D`, factor priors):** {_text(model['prior'])}",
        f"- **Habit (`E`, action prior):** {_text(model.get('habit', ''))}",
        f"- **Key tradeoff:** {_text(model['key_tradeoff'])}",
        f"- **Horizon:** {int(model['horizon'])} steps",
        "",
    ]

    for heading, key in (
        ("Hidden state factors (`s`)", "hidden_states"),
        ("Observation modalities (`o`)", "observations"),
    ):
        lines += [f"### {heading}", ""]
        rows = [
            [
                str(int(item["index"])),
                f"`{_text(item.get('gnn_name', ''))}`",
                _text(item["name"]),
                _text(item.get("size", len(item.get("levels") or []))),
                " / ".join(_text(level) for level in (item.get("levels") or [])),
                _text(item["meaning"]),
            ]
            for item in model[key]
        ]
        lines += _table(
            ["Index", "GNN name", "Name", "Size", "Levels", "Meaning"],
            rows,
            align=["---:", "---", "---", "---:", "---", "---"],
        )
        lines.append("")
    lines += ["### Custom situation elements", ""]
    custom_rows = [
        [
            _text(item.get("name", "")),
            f"`{_text(item.get('kind', ''))}`",
            _text(item.get("description", "")),
            _text(item.get("gnn_mapping", "")),
        ]
        for item in (model.get("custom_elements") or [])
    ]
    lines += _table(
        ["Element", "Kind", "Description", "GNN mapping"],
        custom_rows,
        align=["---", "---", "---", "---"],
    )
    lines.append("")
    lines += ["### Actions (`u`)", ""]
    action_rows = [
        [str(int(item["index"])), _text(item["name"]), _text(item["meaning"])]
        for item in model["actions"]
    ]
    lines += _table(["Index", "Name", "Meaning"], action_rows, align=["---:", "---", "---"])
    lines.append("")

    lines += _scholarship_lines(section)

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

    lines += [
        "## Evidence",
        "",
        "Repository-relative paths for the raw records behind the diagnostics above:",
        "",
        "- Evidence guide: [`evidence/README.md`](../../evidence/README.md)",
        f"- Extracted GNN matrices: [`evidence/models/{code}/extracted.json`](../../evidence/models/{code}/extracted.json)",
        f"- Seeded PyMDP rollout: [`evidence/models/{code}/simulation.json`](../../evidence/models/{code}/simulation.json)",
        f"- Model evidence summary: [`evidence/models/{code}/summary.json`](../../evidence/models/{code}/summary.json)",
        f"- Active-inference analysis: [`evidence/active_inference/{code}.json`](../../evidence/active_inference/{code}.json)",
        f"- Worked two-step example: [`evidence/worked_examples/{code}.json`](../../evidence/worked_examples/{code}.json)",
        "- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)",
        "- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)",
        "- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)",
        "",
        "Diagnostics are copied from the committed analysis files rather than recomputed by",
        "the catalog builder. Read the files for full records, see",
        "[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and",
        "[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.",
    ]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# Ideas catalog


def _summary_count(summary: Mapping[str, Any] | None, key: str) -> Any:
    counts = (summary or {}).get("counts")
    return counts.get(key) if isinstance(counts, Mapping) else None


def _histogram_text(mapping: Any, *, max_key: int = 4) -> str:
    if not isinstance(mapping, Mapping):
        return " / ".join(["\u2014"] * max_key)
    keys = sorted(str(key) for key in mapping)
    if keys and all(key.isdigit() for key in keys):
        top = min(max_key, max(int(key) for key in keys))
        values = [mapping.get(str(count)) for count in range(1, top + 1)]
    else:
        values = [mapping.get(key) for key in keys]
    return " / ".join("\u2014" if value is None else _plain(value) for value in values)


def _summary_histogram(summary: Mapping[str, Any] | None) -> str:
    counts = (summary or {}).get("counts")
    mapping = {
        key.removeprefix("distinct_actions_"): value
        for key, value in (counts or {}).items()
        if isinstance(key, str) and key.startswith("distinct_actions_") and isinstance(value, (int, float))
    } if isinstance(counts, Mapping) else {}
    if not mapping:
        return "\u2014 / \u2014 / \u2014"
    top = max(int(key) for key in mapping if key.isdigit())
    return " / ".join(_plain(mapping.get(str(count))) if mapping.get(str(count)) is not None else "\u2014" for count in range(1, top + 1))


def _active_inference_glance_lines(
    refined: Mapping[str, Any] | None,
    baseline: Mapping[str, Any] | None,
) -> list[str]:
    """Render the baseline-versus-refined diagnostics block for the index."""
    if refined is None and baseline is None:
        return []
    specs = (
        ("Models evaluated", lambda summary: _plain(_summary_count(summary, "models"))),
        (
            "Models meeting recorded criteria (seed 0)",
            lambda summary: _plain(_summary_count(summary, "thresholds_passed")),
        ),
        ("Distinct actions per model", _summary_histogram),
        ("Mean distinct actions", lambda summary: _num(_summary_count(summary, "mean_distinct_actions"))),
        (
            "Mean normalized action entropy",
            lambda summary: _num(_summary_count(summary, "mean_action_entropy_normalized")),
        ),
        ("Mean max single-action share", lambda summary: _num(_summary_count(summary, "mean_max_action_share"))),
        ("Mean preference gain (raw nats)", lambda summary: _num(_summary_count(summary, "mean_preference_gain"))),
        (
            "Mean chosen expected utility (raw nats)",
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
        *_table(
            ["Diagnostic", "v1 baseline", "v3 refined (seed 0)"],
            rows,
            align=["---", "---:", "---:"],
        ),
        "",
        "Caveat: these are diagnostics of illustrative factored POMDP models under seed-0 PyMDP",
        "rollouts, not empirical validation, forecasts, or tests of any Big Idea. Threshold-guided",
        "refinement is model design: it shows the illustrative policy uses more than one action",
        "and steers observations toward its stated preferences, and nothing about real-world",
        "validity. The refined summary (`evidence/active_inference_summary.json`) retains the label",
        "`v2_refined` for continuity and describes the v3-remediated refined family. Recorded",
        "criteria are post-hoc design targets, not independent quality gates. Definitions:",
        "[`docs/active_inference_metrics.md`](../docs/active_inference_metrics.md).",
        "",
    ]


def _matrix_max_abs_diff(left: Any, right: Any) -> float:
    if isinstance(left, (list, tuple)) and isinstance(right, (list, tuple)):
        return max(
            (_matrix_max_abs_diff(a, b) for a, b in zip(left, right, strict=False)),
            default=0.0,
        )
    return abs(float(left) - float(right))


def _corpus_matrix_distance(
    matrices_by_code: Mapping[str, Mapping[str, Any]] | None,
) -> tuple[float, tuple[str, str]] | None:
    if not isinstance(matrices_by_code, Mapping) or len(matrices_by_code) < 2:
        return None
    codes = sorted(
        code
        for code, matrices in matrices_by_code.items()
        if isinstance(matrices, Mapping) and "A" in matrices and "B" in matrices
    )
    best: tuple[float, tuple[str, str]] | None = None
    for index, first in enumerate(codes):
        for second in codes[index + 1 :]:
            try:
                diff = max(
                    _matrix_max_abs_diff(matrices_by_code[first]["A"], matrices_by_code[second]["A"]),
                    _matrix_max_abs_diff(matrices_by_code[first]["B"], matrices_by_code[second]["B"]),
                )
            except (TypeError, ValueError, IndexError):
                continue
            if best is None or diff < best[0]:
                best = (diff, (first, second))
    return best


def _trace_summary(
    active_models: Mapping[str, Mapping[str, Any]] | None,
) -> tuple[int, int, list[list[str]]] | None:
    if not isinstance(active_models, Mapping) or not active_models:
        return None
    groups: dict[tuple[tuple[int, ...], tuple[int, ...]], list[str]] = {}
    for code in sorted(active_models):
        data = active_models[code]
        metrics = data.get("metrics") if isinstance(data, Mapping) else None
        if not isinstance(metrics, Mapping):
            continue
        actions = tuple(int(item) for item in metrics.get("actions", []))
        observations = tuple(int(item) for item in metrics.get("observations", []))
        groups.setdefault((actions, observations), []).append(code)
    duplicates = [codes for codes in groups.values() if len(codes) > 1]
    return len(groups), len(active_models), duplicates


def _normalized_lines(
    normalized: Mapping[str, Any] | None,
    robustness: Mapping[str, Any] | None,
) -> list[str]:
    lines = [
        "### Baseline v1 \u2192 v3 seed-0 tradeoffs and scale-free metrics",
        "",
    ]
    if not isinstance(normalized, Mapping):
        lines += [
            "The normalized-metrics summary is not present in this checkout, so scale-free",
            "comparisons are omitted rather than invented.",
            "",
        ]
    else:
        paired = normalized.get("paired") if isinstance(normalized.get("paired"), Mapping) else {}
        rows: list[list[Any]] = []
        for label, key in (
            ("Normalized preference gain `PG / range(C)`", "preference_gain_normalized"),
            ("Chosen EU quantile `(EU - min C) / range(C)`", "chosen_eu_quantile"),
            ("Preference range `max C - min C` (raw nats)", "c_range"),
        ):
            block = paired.get(key) if isinstance(paired.get(key), Mapping) else {}
            ci = block.get("bootstrap_ci_95")
            ci_text = f"[{_num(ci[0], 3)}, {_num(ci[1], 3)}]" if isinstance(ci, (list, tuple)) and len(ci) == 2 else "n/a"
            signs = (
                f"{_plain(block.get('n_up'))} / {_plain(block.get('n_down'))} / {_plain(block.get('n_tie'))}"
                if block
                else "n/a"
            )
            rows.append(
                [
                    label,
                    _num(block.get("baseline_mean"), 4),
                    _num(block.get("refined_mean"), 4),
                    _signed(block.get("mean_diff"), 4),
                    ci_text,
                    signs,
                    _num(block.get("hedges_g"), 3),
                ]
            )
        lines += _table(
            [
                "Metric",
                "v1 baseline mean",
                "v3 refined mean",
                "Mean diff (v3 \u2212 v1)",
                "Bootstrap 95% CI",
                "Up / Down / Tie",
                "Hedges g",
            ],
            rows,
            align=["---", "---:", "---:", "---:", "---", "---", "---:"],
        )
        lines += [""]

        c_block = paired.get("c_range") if isinstance(paired.get("c_range"), Mapping) else {}
        pg_raw = paired.get("preference_gain_raw") if isinstance(paired.get("preference_gain_raw"), Mapping) else {}
        eu_raw = paired.get("chosen_eu_raw") if isinstance(paired.get("chosen_eu_raw"), Mapping) else {}
        decomposition = normalized.get("decomposition") if isinstance(normalized.get("decomposition"), Mapping) else {}
        if pg_raw or eu_raw:
            lines += [
                "Raw preference gain (arbitrary per-model nats) moved from "
                f"{_num(pg_raw.get('baseline_mean'), 3)} to {_num(pg_raw.get('refined_mean'), 3)} "
                f"(mean diff {_signed(pg_raw.get('mean_diff'), 3)}); raw chosen EU moved from "
                f"{_num(eu_raw.get('baseline_mean'), 3)} to {_num(eu_raw.get('refined_mean'), 3)}. "
                f"`C` range changed in {_plain((_number(c_block.get('n_up')) or 0) + (_number(c_block.get('n_down')) or 0))}"
                f"/{_plain(c_block.get('n'))} models "
                f"({_plain(c_block.get('n_down'))} compressed, {_plain(c_block.get('n_up'))} expanded, "
                f"{_plain(c_block.get('n_tie'))} unchanged), so raw means mix behavioral change with "
                "payoff rescaling and are not a common-unit measure.",
                "",
            ]
        if decomposition:
            lines += [
                "Decomposing the raw mean preference-gain drop "
                f"({_signed(decomposition.get('raw_preference_gain_drop'), 3)}) on this regenerated "
                f"evidence: within-model normalized contribution "
                f"{_signed(decomposition.get('within_model_normalized_contribution_at_v1_scale'), 3)} "
                f"({_pct(decomposition.get('within_model_normalized_share'))}) and `C`-scale "
                f"contribution {_signed(decomposition.get('c_scale_contribution_at_v2_normalized_pg'), 3)} "
                f"({_pct(decomposition.get('c_scale_share'))}); Shapley `C`-scale share "
                f"{_pct(decomposition.get('shapley_c_scale_share'))} with correlation "
                f"`{_num(decomposition.get('correlation_delta_pg_raw_vs_delta_c_range'), 3)}` between "
                "`\u0394PG_raw` and `\u0394C_range`. The direction of the trade-off (lower raw payoff, "
                "higher action diversity/information gain) is real in these units, but the scale-free "
                "values above are the comparable quantities. See "
                "[`docs/state_contingency_analysis.md`](../docs/state_contingency_analysis.md) and "
                "[`evidence/normalized_metrics_summary.json`](../evidence/normalized_metrics_summary.json).",
                "",
            ]

    if isinstance(robustness, Mapping):
        paired_analysis = robustness.get("paired_analysis")
        if isinstance(paired_analysis, Mapping):
            transitions = paired_analysis.get("gate_transitions")
            if isinstance(transitions, Mapping):
                lines += [
                    "Paired seed-0 recorded-criteria transitions (`v1_baseline` \u2192 refined): "
                    f"fail\u2192pass {_plain(transitions.get('fail_to_pass'))}, "
                    f"pass\u2192fail {_plain(transitions.get('pass_to_fail'))}, "
                    f"both pass {_plain(transitions.get('both_pass'))}, "
                    f"both fail {_plain(transitions.get('both_fail'))}; exploratory exact "
                    f"McNemar/binomial p = {_sci(paired_analysis.get('mcnemar_or_binomial_p'))}. "
                    "This is a descriptive comparison of two committed snapshots, not a hypothesis test.",
                    "",
                ]
    return lines


def _multiseed_index_lines(robustness: Mapping[str, Any] | None) -> list[str]:
    lines = ["### Multi-seed robustness (seeds 0\u20134)", ""]
    if not isinstance(robustness, Mapping):
        lines += [
            "The robustness summary is not present in this checkout, so multi-seed results are",
            "omitted rather than invented.",
            "",
        ]
        return lines
    multiseed = robustness.get("multiseed") if isinstance(robustness.get("multiseed"), Mapping) else {}
    overall = multiseed.get("overall") if isinstance(multiseed.get("overall"), Mapping) else {}
    per_seed = multiseed.get("per_seed") if isinstance(multiseed.get("per_seed"), Mapping) else {}
    model_seeds = _number(overall.get("model_seeds"))
    passed = _number(overall.get("thresholds_passed"))
    overall_rate = _number(overall.get("pass_rate"))
    models_total = _number(overall.get("models"))
    all_seeds = _number(overall.get("models_passing_all_seeds"))
    failing = overall.get("models_failing_any_gate")
    checks_failed = overall.get("checks_failed") if isinstance(overall.get("checks_failed"), Mapping) else {}
    histogram = (
        overall.get("distinct_actions_histogram")
        if isinstance(overall.get("distinct_actions_histogram"), Mapping)
        else {}
    )
    means = overall.get("mean") if isinstance(overall.get("mean"), Mapping) else {}
    lines += [
        f"Meets recorded criteria on {_plain(all_seeds)}/{_plain(models_total)} models across every "
        f"seed (seeds {_list_seeds(multiseed.get('seeds'))}): {_plain(passed)}/{_plain(model_seeds)} "
        f"model-seeds passed ({_pct(overall_rate)}; failing models: {_plain(failing)}). "
        f"Gate-failure counts across all model-seeds: distinct actions {_plain(checks_failed.get('distinct_actions'))}, "
        f"max share {_plain(checks_failed.get('max_action_share'))}, preference gain "
        f"{_plain(checks_failed.get('preference_gain'))}, EFE consistency "
        f"{_plain(checks_failed.get('efe_recomputed'))}. Distinct-action histogram over "
        f"model-seeds: " + _histogram_text(histogram) + f" for 1..{max(3, len(histogram))} actions; means: distinct actions "
        f"{_num(means.get('distinct_actions'))}, normalized action entropy "
        f"{_num(means.get('action_entropy_normalized'))}, max share "
        f"{_num(means.get('max_action_share'))}, preference gain {_signed(means.get('preference_gain'))}, "
        f"chosen IG {_num(means.get('mean_chosen_info_gain'))}, chosen EU {_num(means.get('mean_chosen_expected_utility'))}.",
        "",
    ]
    rows: list[list[Any]] = []
    for seed in sorted(int(key) for key in per_seed):
        block = per_seed.get(str(seed))
        if not isinstance(block, Mapping):
            continue
        block_mean = block.get("mean") if isinstance(block.get("mean"), Mapping) else {}
        rows.append(
            [
                str(seed),
                f"{_plain(block.get('thresholds_passed'))}/{_plain(block.get('models'))}",
                _num(block_mean.get("distinct_actions")),
                _num(block_mean.get("action_entropy_normalized")),
                _num(block_mean.get("max_action_share")),
                _signed(block_mean.get("preference_gain")),
            ]
        )
    lines += _table(
        [
            "Seed",
            "Models meeting recorded criteria",
            "Mean distinct actions",
            "Mean normalized action entropy",
            "Mean max action share",
            "Mean preference gain",
        ],
        rows,
        align=["---:", "---", "---:", "---:", "---:", "---:"],
    )
    validation = robustness.get("validation") if isinstance(robustness.get("validation"), Mapping) else {}
    if validation:
        lines += [
            "",
            f"Seed-0 robustness validation against official evidence: matches = "
            f"{_yes_no(validation.get('seed0_matches_official'))} (max seed-0 abs difference "
            f"{_sci(validation.get('max_seed0_abs_difference'))}, tolerance "
            f"{_sci(validation.get('seed0_tolerance'))}, compared "
            f"{_plain(validation.get('seed0_models_compared'))} models); "
            f"{_plain(validation.get('total_simulations'))} simulations, "
            f"{_plain(validation.get('matrix_validation_errors'))} matrix validation errors, "
            f"{_plain(validation.get('simulation_errors'))} simulation errors.",
        ]
    lines += [
        "",
        "Seeds vary PyMDP/JAX sampling only, not the hand-authored priors. Five seeds are a small "
        "fixed set; seed 0 is the design snapshot and seeds 1\u20134 are evaluation seeds. This is "
        "not population inference. See "
        "[`docs/robustness_analysis.md`](../docs/robustness_analysis.md).",
        "",
    ]
    return lines


def _list_seeds(value: Any) -> str:
    if not isinstance(value, list) or not value:
        return "n/a"
    return f"{value[0]}\u2013{value[-1]}" if len(value) > 1 else str(value[0])


def _sensitivity_index_lines(robustness: Mapping[str, Any] | None) -> list[str]:
    lines = ["### One-factor sensitivity (seed 0)", ""]
    if not isinstance(robustness, Mapping):
        lines += [
            "The robustness summary is not present in this checkout, so sensitivity results are",
            "omitted rather than invented.",
            "",
        ]
        return lines
    sensitivity = robustness.get("sensitivity") if isinstance(robustness.get("sensitivity"), Mapping) else {}
    conditions = sensitivity.get("conditions") if isinstance(sensitivity.get("conditions"), Mapping) else {}
    design = sensitivity.get("design") if isinstance(sensitivity.get("design"), Mapping) else {}
    perturbations = design.get("conditions") if isinstance(design.get("conditions"), list) else []
    if not conditions:
        lines += ["The robustness summary has no sensitivity conditions block.", ""]
        return lines
    comparison = (
        sensitivity.get("summary_comparison")
        if isinstance(sensitivity.get("summary_comparison"), Mapping)
        else {}
    )
    ordered = ["baseline", *[str(name) for name in perturbations if str(name) in conditions]]
    for name in conditions:
        if name not in ordered:
            ordered.append(str(name))

    rows: list[list[Any]] = []
    failing_map: dict[str, list[str]] = {}
    for name in ordered:
        condition = conditions.get(name)
        if not isinstance(condition, Mapping):
            continue
        summary = condition.get("summary") if isinstance(condition.get("summary"), Mapping) else {}
        comparison_block = comparison.get(name) if isinstance(comparison.get(name), Mapping) else {}
        failing_parts: list[str] = []
        condition_models = condition.get("models") if isinstance(condition.get("models"), Mapping) else {}
        for code in sorted(condition_models):
            entry = condition_models[code]
            checks_lost = entry.get("checks_lost") if isinstance(entry, Mapping) else None
            if isinstance(checks_lost, list) and checks_lost:
                text = ", ".join(_text(item) for item in checks_lost)
                failing_parts.append(f"{code} ({text})")
                failing_map.setdefault(code, []).append(f"{name} ({text})")
        delta_pg = comparison_block.get("delta_mean_preference_gain")
        attempted = summary.get("attempted_models", summary.get("models"))
        rows.append(
            [
                f"`{name}`",
                f"{_plain(summary.get('gates_passed'))}/{_plain(summary.get('gates_available'))}",
                f"{_plain(summary.get('models_preserving_all_gates'))}/{_plain(attempted)}",
                "; ".join(failing_parts) if failing_parts else "\u2014",
                _num(summary.get("mean", {}).get("action_entropy_normalized"))
                if isinstance(summary.get("mean"), Mapping)
                else "n/a",
                _num(summary.get("mean", {}).get("preference_gain"))
                if isinstance(summary.get("mean"), Mapping)
                else "n/a",
                _signed(delta_pg, 3),
            ]
        )
    lines += _table(
        [
            "Condition",
            "Checks met",
            "Models preserving all criteria",
            "Failing model (criteria lost)",
            "Mean action entropy",
            "Mean preference gain",
            "\u0394 mean PG vs baseline",
        ],
        rows,
        align=["---", "---:", "---:", "---", "---:", "---:", "---:"],
    )
    lines += [""]
    if failing_map:
        parts = [f"`{code}` under {', '.join(details)}" for code, details in sorted(failing_map.items())]
        lines += [
            f"{len(failing_map)} of {_plain((comparison.get('baseline') or {}).get('models'))} models "
            "lose at least one recorded criterion under a perturbation: "
            + "; ".join(parts)
            + ".",
            "",
        ]
    else:
        lines += ["All models preserve recorded criteria under every perturbation in this checkout.", ""]
    fragile = sensitivity.get("fragile_models") if isinstance(sensitivity.get("fragile_models"), list) else []
    if fragile:
        top = []
        for item in fragile[:3]:
            if isinstance(item, Mapping):
                top.append(
                    f"{_text(item.get('code'))} (max criteria lost {_plain(item.get('gates_lost_max'))}, "
                    f"screen score {_num(item.get('fragility_score'))})"
                )
        if top:
            lines += [
                "Fragility-screen top entries (heuristic ordering score, not a statistic): "
                + "; ".join(top)
                + ".",
                "",
            ]
    lines += [
        "This is a selected one-factor fragility screen (C salience scaled, A/B/D mixed toward "
        "uniform, gamma overridden; seed 0), not a global sensitivity analysis, posterior "
        "predictive check, or robustness guarantee. See "
        "[`docs/robustness_analysis.md`](../docs/robustness_analysis.md).",
        "",
    ]
    return lines


def _state_contingency_index_lines(state_contingency: Mapping[str, Any] | None) -> list[str]:
    lines = ["### State contingency (belief-simplex grid)", ""]
    if not isinstance(state_contingency, Mapping):
        lines += [
            "The state-contingency summary is not present in this checkout, so grid diagnostics",
            "are omitted rather than invented.",
            "",
        ]
        return lines
    aggregates = state_contingency.get("aggregates")
    if not isinstance(aggregates, Mapping):
        lines += ["The state-contingency summary has no `aggregates` block.", ""]
        return lines
    opt_hist = aggregates.get("optimal_action_count_histogram") or {}
    ig_hist = aggregates.get("best_ig_action_count_histogram") or {}
    obs_hist = aggregates.get("observed_distinct_actions_histogram") or {}
    unused_codes = aggregates.get("models_with_unused_actions") or []
    unexercised_codes = aggregates.get("models_unexercised_grid_optimal_actions") or []
    model_entries = state_contingency.get("models") if isinstance(state_contingency.get("models"), Mapping) else {}
    unused_mismatch = []
    for code, entry in sorted(model_entries.items()):
        if not isinstance(entry, Mapping):
            continue
        if set(entry.get("unused_actions") or []) != set(entry.get("grid_never_optimal_actions") or []):
            unused_mismatch.append(code)
    grid_points = aggregates.get("grid_points")
    if grid_points is None and isinstance(state_contingency.get("thresholds_or_definitions"), Mapping):
        grid_points = state_contingency["thresholds_or_definitions"].get("grid_points")
    rows = [
        ["Models", _plain(aggregates.get("models"))],
        ["Grid points per model", _plain(grid_points)],
        ["Grid-optimal actions per model", _histogram_text(opt_hist)],
        ["Best-IG actions per model", _histogram_text(ig_hist)],
        ["Mean grid-optimal actions", _num(aggregates.get("mean_n_optimal_actions"))],
        [
            "Mean normalized simplex action entropy",
            _num(aggregates.get("mean_simplex_action_entropy_normalized")),
        ],
        ["Mean best-IG actions", _num(aggregates.get("mean_n_best_ig_actions"))],
        ["Observed distinct actions", _histogram_text(obs_hist)],
        [
            "Models with an unused action in seed 0",
            f"{len(unused_codes) if isinstance(unused_codes, list) else 'n/a'} "
            f"({_code_list(unused_codes) if isinstance(unused_codes, list) and unused_codes else 'none'})",
        ],
        [
            "Models with an unexercised grid-optimal action",
            f"{len(unexercised_codes) if isinstance(unexercised_codes, list) else 'n/a'} "
            f"({_code_list(unexercised_codes) if isinstance(unexercised_codes, list) and unexercised_codes else 'none'})",
        ],
        [
            "Mean fraction of observed actions that are grid-optimal",
            _num(aggregates.get("mean_observed_actions_grid_optimal_fraction")),
        ],
        [
            "Mean fraction of grid-optimal actions observed",
            _num(aggregates.get("mean_grid_optimal_observed_fraction")),
        ],
        ["Total tie points across corpus", _plain(aggregates.get("total_tie_points"))],
    ]
    lines += _table(["Statistic", "Value"], rows, align=["---", "---"])
    lines += [""]
    unused_never_opt: list[str] = []
    unused_unexercised: list[str] = []
    for code, entry in sorted(model_entries.items()):
        if not isinstance(entry, Mapping):
            continue
        unused = entry.get("unused_actions") or []
        if not unused:
            continue
        never = set(entry.get("grid_never_optimal_actions") or [])
        if set(unused) <= never:
            unused_never_opt.append(str(code))
        else:
            unused_unexercised.append(str(code))
    observed_fraction = _num(aggregates.get("mean_observed_actions_grid_optimal_fraction"))
    observed_all_opt = not (aggregates.get("models_with_never_optimal_on_grid_but_observed") or [])
    unused_sentence = (
        "In every model, each seed-0 observed action is policy-optimal somewhere on the grid; the mean "
        f"fraction of observed actions that are grid-optimal is {observed_fraction} and the mean fraction of "
        f"grid-optimal actions observed at seed 0 is {_num(aggregates.get('mean_grid_optimal_observed_fraction'))}. "
        if observed_all_opt
        else (
            "Some seed-0 observed actions are never grid-optimal; the mean fraction of observed actions "
            f"that are grid-optimal is {observed_fraction} and the mean fraction of grid-optimal actions "
            f"observed at seed 0 is {_num(aggregates.get('mean_grid_optimal_observed_fraction'))}. "
        )
    )
    if unused_mismatch:
        unused_sentence += (
            "Unused actions differ from grid-never-optimal actions in: "
            + _code_list(unused_mismatch)
            + ". "
        )
    if isinstance(unused_codes, list) and unused_codes:
        unused_sentence += (
            f"{len(unused_codes)} models leave at least one available action unused in seed 0: in {len(unused_never_opt)} an unused "
            "action is never policy-optimal on the grid (a documented dominated foil), and in "
            f"{len(unused_unexercised)} it is grid-optimal somewhere on the simplex but unexercised at seed 0"
            + (f" ({_code_list(unused_unexercised)})" if unused_unexercised else "")
            + f", while all actions remain grid-optimal in "
            f"{len(aggregates.get('models_with_all_actions_ever_optimal') or [])} models. "
        )
    if isinstance(unexercised_codes, list) and not unexercised_codes:
        m20_note = (
            " (M20 exercises all available actions)"
            if _state_model_exercises_all(state_contingency, "M20")
            else ""
        )
        unused_sentence += (
            "No model leaves a grid-optimal action unexercised in this regenerated evidence"
            + m20_note
            + "."
        )
    elif isinstance(unexercised_codes, list) and unexercised_codes:
        unused_sentence += (
            f"{len(unexercised_codes)} models leave at least one grid-optimal action unexercised at seed 0 "
            f"({_code_list(unexercised_codes)})."
        )
    lines += [
        unused_sentence,
        "",
        "Grid-optimal means policy-probability argmax over the uniform simplex grid "
        f"({_plain(grid_points)} points) at each model's gamma and habit prior `E`; best-IG means "
        "expected state information gain argmax. This is a post-hoc diagnostic over model "
        "primitives, not a gate, reachability claim, or empirical validation. See "
        "[`docs/state_contingency_analysis.md`](../docs/state_contingency_analysis.md).",
        "",
    ]
    return lines


def _interop_index_lines(
    interop: Mapping[str, Any] | None,
    interop_sensitivity: Mapping[str, Any] | None,
) -> list[str]:
    lines = ["### Interoperability refreshed results and sensitivity", ""]
    if not isinstance(interop, Mapping):
        lines += [
            "The interoperability results file is not present in this checkout, so interop",
            "numbers are omitted rather than invented.",
            "",
        ]
        return lines
    summary = interop.get("summary") if isinstance(interop.get("summary"), Mapping) else {}
    coverage = interop.get("coverage") if isinstance(interop.get("coverage"), Mapping) else {}
    chains = interop.get("chains") if isinstance(interop.get("chains"), list) else []
    chain_means = [
        float(chain["mean_response_rate"])
        for chain in chains
        if isinstance(chain, Mapping) and _number(chain.get("mean_response_rate")) is not None
    ]
    covered = coverage.get("models_covered") if isinstance(coverage.get("models_covered"), list) else []
    n_edges_default = None
    steps_default = None
    seeds_default = None
    if isinstance(interop_sensitivity, Mapping):
        conditions = (
            interop_sensitivity.get("conditions")
            if isinstance(interop_sensitivity.get("conditions"), Mapping)
            else {}
        )
        default = conditions.get("default") if isinstance(conditions.get("default"), Mapping) else {}
        default_summary = default.get("summary") if isinstance(default.get("summary"), Mapping) else {}
        n_edges_default = default_summary.get("edges")
        steps_default = default.get("steps")
        seeds_default = default.get("seeds")
    chain_range = (
        f"{_num(min(chain_means), 4)}\u2013{_num(max(chain_means), 4)}" if chain_means else "n/a"
    )
    lines += [
        f"Refreshed default run: {_plain(summary.get('n_chains'))} chains "
        f"({_plain(summary.get('section_loops'))} section loops + "
        f"{_plain(summary.get('spanning_loops'))} spanning loops), "
        f"{_plain(n_edges_default)} chain-edge occurrences, "
        f"coverage {len(covered)}/{_plain(coverage.get('models_expected'))} models "
        f"(`chains_covering_all = {_yes_no(coverage.get('chains_covering_all'))}`; coverage is "
        f"enforced by construction, not an empirical finding). Mean edge response rate "
        f"{_num(summary.get('mean_response_rate'), 4)} (min edge "
        f"{_num(summary.get('min_edge_response_rate'), 4)}, max edge "
        f"{_num(summary.get('max_edge_response_rate'), 4)}); chain-mean range {chain_range}; "
        f"default horizon T = {_plain(steps_default)}, seeds {_list_seeds(seeds_default) if isinstance(seeds_default, list) else 'n/a'} "
        f"({_plain(n_edges_default)} edge occurrences; {_plain(steps_default)} steps \u00d7 "
        f"{len(seeds_default) if isinstance(seeds_default, list) else 'n/a'} seeds paired per edge).",
        "",
    ]

    if isinstance(interop_sensitivity, Mapping):
        conditions = (
            interop_sensitivity.get("conditions")
            if isinstance(interop_sensitivity.get("conditions"), Mapping)
            else {}
        )
        validation = (
            interop_sensitivity.get("validation")
            if isinstance(interop_sensitivity.get("validation"), Mapping)
            else {}
        )
        comparison = (
            interop_sensitivity.get("comparison")
            if isinstance(interop_sensitivity.get("comparison"), Mapping)
            else {}
        )
        deltas = comparison.get("condition_deltas") if isinstance(comparison.get("condition_deltas"), Mapping) else {}
        condition_order = []
        if isinstance(validation.get("conditions_run"), list):
            condition_order = [str(name) for name in validation["conditions_run"]]
        for name in conditions:
            if str(name) not in condition_order:
                condition_order.append(str(name))
        rows: list[list[Any]] = []
        for name in condition_order:
            condition = conditions.get(name)
            if not isinstance(condition, Mapping):
                continue
            block = condition.get("summary") if isinstance(condition.get("summary"), Mapping) else {}
            delta = deltas.get(name) if isinstance(deltas.get(name), Mapping) else {}
            seeds = condition.get("seeds") if isinstance(condition.get("seeds"), list) else []
            rows.append(
                [
                    f"`{name}`",
                    _plain(condition.get("steps")),
                    _list_seeds(seeds) if seeds else "n/a",
                    _num(block.get("mean_response_rate"), 4),
                    _signed(delta.get("mean_response_rate_delta"), 4),
                    _num(block.get("min_edge_response_rate"), 4),
                    _num(block.get("max_edge_response_rate"), 4),
                    _num(delta.get("rank_correlation_vs_default"), 3),
                    f"{_plain(block.get('degenerate_edges'))}/{_plain(block.get('edges'))}",
                ]
            )
        lines += _table(
            [
                "Condition",
                "T",
                "Seeds",
                "Mean edge response rate",
                "\u0394 mean vs default",
                "Min edge",
                "Max edge",
                "Spearman \u03c1 vs default",
                "Degenerate edges",
            ],
            rows,
            align=["---", "---:", "---", "---:", "---:", "---:", "---:", "---:", "---:"],
        )
        lines += [""]
        seed_blocks = comparison.get("seed_blocks") if isinstance(comparison.get("seed_blocks"), Mapping) else {}
        horizon_effect = comparison.get("horizon_effect") if isinstance(comparison.get("horizon_effect"), Mapping) else {}
        default_condition = conditions.get("default") if isinstance(conditions.get("default"), Mapping) else {}
        default_summary = (
            default_condition.get("summary")
            if isinstance(default_condition.get("summary"), Mapping)
            else {}
        )
        strict_edges = default_summary.get("strict_between_0_and_1_edges")
        total_edges = default_summary.get("edges")
        non_degenerate = all(
            isinstance(block, Mapping)
            and isinstance(block.get("summary"), Mapping)
            and block["summary"].get("degenerate_edges") in (0, 0.0)
            for block in conditions.values()
        )
        lines += [
            f"Default confirmation matches committed evidence: "
            f"`committed_default_matches = {_yes_no(validation.get('committed_default_matches'))}`; "
            f"all conditions run: {_yes_no(validation.get('coverage_all_conditions'))} coverage / "
            f"{_yes_no(validation.get('chains_all_conditions'))} chains / "
            f"{_yes_no(validation.get('edges_all_conditions'))} edges; "
            f"{_plain(strict_edges)}/{_plain(total_edges)} edges remain strictly between 0 and 1 "
            f"in the default condition and degenerate-edge count is zero across all conditions: "
            f"{_yes_no(non_degenerate)}.",
            "",
        ]
        if seed_blocks:
            seed_means_parts = []
            for name in (seed_blocks.get("blocks") or []):
                condition = conditions.get(name)
                if isinstance(condition, Mapping) and isinstance(condition.get("summary"), Mapping):
                    seed_means_parts.append(
                        f"`{name}` {_num(condition['summary'].get('mean_response_rate'), 4)}"
                    )
            rank_parts = []
            for name in ("shifted_seeds", "third_seed_block"):
                delta = deltas.get(name) if isinstance(deltas.get(name), Mapping) else {}
                if delta:
                    rank_parts.append(f"`{name}` {_num(delta.get('rank_correlation_vs_default'), 3)}")
            lines += [
                "Seed-block stability at T = 24: seed-block condition means "
                + ", ".join(seed_means_parts)
                + "; chain-rank Spearman \u03c1 vs default "
                + ", ".join(rank_parts)
                + f"; mean per-edge range {_num(seed_blocks.get('mean_edge_range'), 4)}, widest edge "
                f"`{_text(seed_blocks.get('max_edge_range_key'))}` range "
                f"{_num(seed_blocks.get('max_edge_range'), 4)} (population SD "
                f"{_num(seed_blocks.get('max_edge_sd'), 4)}), max chain-mean range "
                f"{_num(seed_blocks.get('max_chain_mean_range'), 4)} "
                f"(`{_text(seed_blocks.get('max_chain_mean_range_chain'))}`); overall edge range "
                f"{_vec(seed_blocks.get('overall_range'), 4)}.",
                "",
            ]
        if horizon_effect:
            horizon_means = (
                horizon_effect.get("mean_response_rate_by_condition")
                if isinstance(horizon_effect.get("mean_response_rate_by_condition"), Mapping)
                else {}
            )
            rank_corr = (
                horizon_effect.get("rank_correlation_vs_default")
                if isinstance(horizon_effect.get("rank_correlation_vs_default"), Mapping)
                else {}
            )
            horizon_order = ["short_horizon", "default", "long_horizon"]
            horizon_parts = []
            for name in horizon_order:
                if name not in horizon_means:
                    continue
                condition = conditions.get(name) if isinstance(conditions.get(name), Mapping) else {}
                horizon_parts.append(
                    f"`{name}` (T={_plain(condition.get('steps'))}) "
                    f"{_num(horizon_means.get(name), 4)}"
                )
            lines += [
                "Horizon effect at seeds 0\u20137: means "
                + ", ".join(horizon_parts)
                + "; chain-rank Spearman \u03c1 vs default "
                + ", ".join(f"`{name}` {_num(rank_corr.get(name), 3)}" for name in ("short_horizon", "long_horizon") if name in rank_corr)
                + f"; mean per-edge range {_num(horizon_effect.get('mean_edge_range'), 4)}, widest edge "
                f"`{_text(horizon_effect.get('max_edge_range_key'))}` range "
                f"{_num(horizon_effect.get('max_edge_range'), 4)}, max chain-mean range "
                f"{_num(horizon_effect.get('max_chain_mean_range'), 4)} "
                f"(`{_text(horizon_effect.get('max_chain_mean_range_chain'))}`); overall edge range "
                f"{_vec(horizon_effect.get('overall_range'), 4)}.",
                "",
            ]
        lines += [
            "The overall level of response is stable across these perturbations, but individual "
            "edge rates have substantial seed-block variation and the full chain ranking is only "
            "moderately stable across independent seed blocks; do not treat mid-table chain order "
            "as stable. Response rates are paired action-disagreement indicators (a policy shift "
            "that does not cross the aligned RNG draw is invisible), the chain-edge occurrences "
            "include repeated model pairs, seeds and horizons are not fully crossed, and coverage "
            f"{len(covered)}/{_plain(coverage.get('models_expected'))} is structural. Not a causal "
            "effect or forecast. See "
            "[`docs/interop_sensitivity.md`](../docs/interop_sensitivity.md) and "
            "[`docs/interoperability.md`](../docs/interoperability.md).",
            "",
        ]
    return lines


def _worked_summary_lines(worked_summary: Mapping[str, Any] | None) -> list[str]:
    lines = ["### Worked-example verification (t = 0)", ""]
    if not isinstance(worked_summary, Mapping):
        lines += [
            "The worked-examples summary is not present in this checkout, so verification numbers",
            "are omitted rather than invented.",
            "",
        ]
        return lines
    total_models = _number(worked_summary.get("models"))
    all_checks = worked_summary.get("all_checks_passed")
    per_model = worked_summary.get("per_model") if isinstance(worked_summary.get("per_model"), Mapping) else {}
    if all_checks is True and total_models is not None:
        passed_count = int(total_models)
    elif per_model:
        passed_count = sum(
            1
            for entry in per_model.values()
            if isinstance(entry, Mapping) and entry.get("all_checks") is True
        )
    else:
        passed_count = int(all_checks is True)
    lines += [
        f"Worked two-step examples cover {_plain(worked_summary.get('models'))} models: "
        f"{passed_count}/{_plain(worked_summary.get('models'))} passed all checks "
        f"(all_checks_passed = {_yes_no(all_checks)}). Maximum absolute neg-EFE error against "
        f"PyMDP float32 output = {_sci(worked_summary.get('max_abs_efe_error'))}; maximum absolute "
        f"policy-posterior probability error = "
        f"{_sci(worked_summary.get('max_abs_policy_probability_error'))}; maximum absolute t=1 "
        f"belief-update error = {_sci(worked_summary.get('max_abs_t1_belief_error'))} "
        f"(tolerance = {_sci(worked_summary.get('tolerance'))}). Each per-model example recomputes "
        "`q(s'|u) = B[u] q0`, `q(o|u) = A q(s'|u)`, EU with per-observation terms, IG with "
        "per-(s',o) contributions, `neg-EFE = EU + IG`, `q(pi=u)`, and the t=1 update "
        "`p1 = B[u0] q0`, `q1 ∝ A[o1] p1` from the committed matrices and rollout; it is a numerical "
        "consistency check, not a new simulation. See "
        "[`docs/formalisms.md`](../docs/formalisms.md) and "
        "[`evidence/worked_examples_summary.json`](../evidence/worked_examples_summary.json).",
        "",
    ]
    return lines


def _audit_summary_lines(
    *,
    robustness: Mapping[str, Any] | None,
    state_contingency: Mapping[str, Any] | None,
    normalized: Mapping[str, Any] | None,
    worked_summary: Mapping[str, Any] | None,
    interop_sensitivity: Mapping[str, Any] | None,
    active_models: Mapping[str, Mapping[str, Any]] | None,
    matrices_by_code: Mapping[str, Mapping[str, Any]] | None,
) -> list[str]:
    lines = ["### V3 remediation and audit summary", ""]
    matrix_distance = _corpus_matrix_distance(matrices_by_code)
    trace_summary = _trace_summary(active_models)
    agg = (
        state_contingency.get("aggregates")
        if isinstance(state_contingency, Mapping) and isinstance(state_contingency.get("aggregates"), Mapping)
        else {}
    )
    unused_codes = agg.get("models_with_unused_actions") if isinstance(agg.get("models_with_unused_actions"), list) else []
    grid_points = agg.get("grid_points")
    if grid_points is None and isinstance(state_contingency, Mapping) and isinstance(
        state_contingency.get("thresholds_or_definitions"), Mapping
    ):
        grid_points = state_contingency["thresholds_or_definitions"].get("grid_points")
    matrix_clause = (
        f"All {len(matrices_by_code or {})} model pairs now have distinct `A`/`B` matrices "
        f"(minimum `max(|ΔA|,|ΔB|) = {_num(matrix_distance[0], 2)}` between "
        f"`{matrix_distance[1][0]}` and `{matrix_distance[1][1]}`)"
        if matrix_distance and matrix_distance[0] > 0
        else "Matrix distance is unavailable or some `A`/`B` pairs coincide in this checkout"
    )
    m20_clause = (
        " M20 exercises all available actions at seed 0 in this evidence."
        if _state_model_exercises_all(state_contingency, "M20")
        else ""
    )
    n_never_unused = 0
    n_unexercised_unused = 0
    if unused_codes:
        sc_entries = (
            state_contingency.get("models", {})
            if isinstance(state_contingency, Mapping) and isinstance(state_contingency.get("models"), Mapping)
            else {}
        )
        for code in unused_codes:
            entry = sc_entries.get(code) if isinstance(sc_entries.get(code), Mapping) else None
            if entry is None:
                continue
            unused = entry.get("unused_actions") or []
            never = set(entry.get("grid_never_optimal_actions") or [])
            if unused and set(unused) <= never:
                n_never_unused += 1
            else:
                n_unexercised_unused += 1
        unused_clause = (
            f"; {len(unused_codes)} models leave at least one available action unused at seed 0 ({n_never_unused} leave a never-policy-optimal "
            f"action unused and {n_unexercised_unused} leave a grid-optimal action unexercised), an explicit "
            "structural limit of the illustrative dynamics rather than evidence of all levers exercised in every model."
        )
    else:
        unused_clause = "."
    lines += [
        "The v3 release addressed four red-team audits: "
        "[`docs/red_team_models.md`](../docs/red_team_models.md) (H1\u2013H8, M1\u2013M4, S1\u2013S5, "
        "P1\u2013P5 model and prose findings), "
        "[`docs/red_team_science.md`](../docs/red_team_science.md) (R1\u2013R12 on seed selection, "
        "scale-free units, gate independence, paired reporting, and interpretation), "
        "[`docs/red_team_paper.md`](../docs/red_team_paper.md) (F01\u2013F33 on wording, captions, "
        "alt text, duplicate counts, tables, and figures), and "
        "[`docs/red_team_code.md`](../docs/red_team_code.md) (H-1\u2013H-3, M-1\u2013M-7, "
        "L-1\u2013L-3 on verification integrity, fail-closed validation, and reproducibility).",
        "",
        f"- **Models.** {matrix_clause}; instantiated equations and t=0 worked examples replace "
        "generic equation blocks and make policy claims auditable"
        + unused_clause
        + m20_clause,
        "",
        "- **Science.** Multi-seed evaluation (seeds 0\u20134), a "
        f"{_plain(grid_points)}-point state-contingency grid, "
        "scale-free `PG_norm`/chosen-EU-quantile metrics with paired bootstrap intervals, a "
        "one-factor sensitivity screen, and explicit design-vs-evaluation wording were added; "
        "EFE errors are reported in scientific notation. Recorded criteria are described as "
        "post-hoc design targets rather than four independent quality gates.",
        "",
        "- **Paper and catalog.** Each idea page now carries short alt text plus a full caption "
        "(panels A\u2013F, full state/observation/action labels, provenance, caveat), "
        "auto-numbered instantiated equations, a worked t=0 table, one merged seed-0 evidence "
        "block without duplicated action counts, calibrated criteria wording, literal GFM pipe "
        "tables, and PNG + vector PDF links. Manuscript-level typography and navigation changes "
        "are reported in the paper lane.",
        "",
        "- **Code and evidence loading.** This catalog fails clearly in default mode when required "
        "v3 evidence or figures are missing and only degrades with explicit warnings in the "
        "`--only-existing` development mode; output is deterministic and checked by "
        "`scripts/build_repo.py --check`.",
        "",
    ]
    if trace_summary is not None:
        distinct, total, duplicates = trace_summary
        if duplicates:
            duplicate_text = "; ".join(
                " and ".join(f"`{code}`" for code in codes) for codes in duplicates
            )
            lines += [
                f"- **Residual trace coincidence.** Seed-0 action+observation traces are not all "
                f"unique: {distinct} distinct traces across {total} models ({duplicate_text} share "
                "one trace). This is coincidental, not shared dynamics: all A/B matrix pairs are "
                "distinct in the committed corpus"
                + (
                    f" (minimum `max(|ΔA|,|ΔB|) = {_num(matrix_distance[0], 2)}`)."
                    if matrix_distance and matrix_distance[0] > 0
                    else "."
                ),
                "",
            ]
        else:
            lines += [
                f"- **Trace uniqueness.** Seed-0 action+observation traces number {distinct} distinct "
                f"across {total} models in this checkout; trace uniqueness is computed from the "
                "loaded per-model evidence, not assumed.",
                "",
            ]
    m20_residual = (
        " M20 exercises all available actions at seed 0;"
        if _state_model_exercises_all(state_contingency, "M20")
        else ""
    )
    lines += [
        "- **Honest residual limitations.** Thresholds and criteria are post-hoc; distinct actions "
        "is implied by the max-share bound at T >= 5 and the EFE check is numerical bookkeeping; "
        f"{_plain(len(unused_codes))} models leave at least one available action unused at seed 0 "
        f"({n_never_unused} with a never-policy-optimal unused action and {n_unexercised_unused} "
        f"leaving a grid-optimal action unexercised);{m20_residual} the one-factor sensitivity screen is "
        "selected, not a global uncertainty analysis; the bootstrap intervals are descriptive of "
        "this fixed authored corpus and exploratory; all models are illustrative hand-authored "
        "priors, not empirical forecasts or tests of any a16z thesis.",
        "",
    ]
    return lines


def _state_model_exercises_all(state_contingency: Mapping[str, Any] | None, code: str) -> bool:
    if not isinstance(state_contingency, Mapping):
        return False
    models = state_contingency.get("models")
    if not isinstance(models, Mapping):
        return False
    entry = models.get(code)
    if not isinstance(entry, Mapping):
        return False
    observed_counts = entry.get("observed_action_counts") or []
    return bool(observed_counts) and all(int(x) > 0 for x in observed_counts) and not entry.get("unused_actions")


def _caveats_lines() -> list[str]:
    return [
        "## Caveats",
        "",
        "- **Seed-0 design vs multi-seed evaluation.** Seed 0 is the design snapshot that guided "
        "v2/v3 refinement; seeds 0\u20134 are now reported as a small fixed evaluation set of the "
        "same hand-authored priors, not a random sample. Even when all seeds meet the recorded "
        "criteria, the design/evaluation distinction and post-hoc thresholds remain.",
        "- **Criteria independence and Goodhart risk.** The recorded design criteria are not four "
        "independent quality gates: `distinct_actions >= 2` is implied by `max_action_share <= 0.80` "
        "at these horizons, `preference_gain > 0` is a near-automatic consequence of maximizing "
        "EU + IG, and the EFE recomputation check verifies bookkeeping. Thresholds were chosen "
        "after seeing v1, so passing them is a design achievement vulnerable to Goodhart effects.",
        "- **Illustrative models, not empirical forecasts.** Every number describes an illustrative "
        "factored categorical POMDP with hand-authored illustrative priors. Nothing here is a fitted "
        "or calibrated model, an empirical forecast, investment advice, or a test of any a16z "
        "*Big Ideas 2027* thesis.",
        "- **Paired bootstrap is exploratory.** Bootstrap intervals and standardized paired "
        "effects resample the fixed authored corpus; they are descriptive and exploratory, not "
        "population confidence intervals or hypothesis tests.",
        "- **Diagnostics are not gates.** The belief-simplex grid measures policy argmax over "
        "model primitives (not reachability or empirical validity); the sensitivity screen is a "
        "selected one-factor fragility check (not global uncertainty analysis); and "
        "interoperability response rates are paired action-disagreement indicators under one "
        "mapping and RNG design, with coverage by construction, not causal effect sizes.",
        "",
    ]


def _summary_figure_lines(
    *,
    ideas: list[dict[str, Any]],
    refined: Mapping[str, Any] | None,
    interop: Mapping[str, Any] | None,
    png_available: Mapping[str, bool] | None,
    pdf_available: Mapping[str, bool] | None,
    gnn_version: str,
    pymdp_version: str,
) -> list[str]:
    png_flags = png_available or {}
    pdf_flags = pdf_available or {}

    part_counts = Counter(int(idea["part"]) for idea in ideas)
    total_models = len(ideas)
    part_summary = " and ".join(
        f"Part {part} ({count} models)" for part, count in sorted(part_counts.items())
    )
    thresholds = (
        refined.get("thresholds")
        if isinstance(refined, Mapping) and isinstance(refined.get("thresholds"), Mapping)
        else {}
    )
    max_share_guide = _plain(thresholds.get("max_single_action_share", 0.8))
    lines = ["## Summary figures", ""]

    def add_figure(
        filename: str,
        pdf_filename: str,
        title: str,
        alt: str,
        caption: str,
    ) -> None:
        png_rel = f"../manuscript/figures/{filename}"
        pdf_rel = f"../manuscript/figures/pdf/{pdf_filename}"
        png_ok = png_flags.get(filename, True)
        pdf_ok = pdf_flags.get(pdf_filename, True)
        lines.extend([f"### {title}", ""])
        if png_ok:
            lines.extend(
                [
                    f"[![{alt}]({png_rel})]({png_rel})",
                    "",
                    caption,
                    "",
                ]
            )
        else:
            lines.extend(
                [
                    f"The summary figure `manuscript/figures/{filename}` is not built in this",
                    "checkout. Run `scripts/build_visualizations.py` to render it; the committed",
                    "repository includes both PNG and vector PDF.",
                    "",
                    caption,
                    "",
                ]
            )
        links = [f"[PNG]({png_rel})" if png_ok else "PNG not built in this checkout"]
        links.append(f"[vector PDF]({pdf_rel})" if pdf_ok else "vector PDF not built in this checkout")
        links.append("[`docs/visualization.md`](../docs/visualization.md)")
        lines.extend([" \u00b7 ".join(links), ""])

    add_figure(
        "fig_corpus_map.png",
        "fig_corpus_map.pdf",
        "Corpus map",
        "Corpus map of all 46 models grouped by part and section",
        f"**Figure \u2014 Corpus map.** All {total_models} models arranged in two columns "
        f"({part_summary}) and "
        "three section-group panels per column. Each row prints the compact identity `Mxx \u00b7 "
        "ModelName` followed by `acts/N \u00b7 H \u00b7 \u0394C` (distinct actions of available N, normalized "
        f"action entropy, preference gain in nats). Generated from committed evidence under "
        f"`evidence/models/` and `corpus/ideas.yaml` (GNN {gnn_version}; PyMDP {pymdp_version}); "
        "illustrative model mechanics, not an empirical forecast.",
    )

    add_figure(
        "fig_active_inference_dashboard.png",
        "fig_active_inference_dashboard.pdf",
        "Active inference dashboard",
        "Active inference dashboard: action breadth, concentration, preference gain, and chosen EU vs IG",
        f"**Figure \u2014 Active inference dashboard.** Four panels over all {total_models} models: "
        "**(a)** distinct actions of available N with the threshold guide; **(b)** max single-action share with the "
        f"{max_share_guide} guide; **(c)** preference gain in nats with the zero guide; **(d)** mean chosen "
        "expected utility EU versus mean chosen state information gain IG, with marker shape and "
        f"colour encoding section group. Generated from seed-0 committed evidence (GNN {gnn_version}; "
        f"PyMDP {pymdp_version}); illustrative model mechanics, not an empirical forecast. See "
        "[`docs/active_inference_metrics.md`](../docs/active_inference_metrics.md).",
    )

    if isinstance(interop, Mapping):
        summary = interop.get("summary") if isinstance(interop.get("summary"), Mapping) else {}
        chains = interop.get("chains") if isinstance(interop.get("chains"), list) else []
        chain_means = [
            float(chain["mean_response_rate"])
            for chain in chains
            if isinstance(chain, Mapping) and _number(chain.get("mean_response_rate")) is not None
        ]
        chain_range = (
            f"{_num(min(chain_means), 4)}\u2013{_num(max(chain_means), 4)}" if chain_means else "n/a"
        )
        interop_sentence = (
            f"The default run has {_plain(summary.get('n_chains'))} chains "
            f"({_plain(summary.get('section_loops'))} section loops + "
            f"{_plain(summary.get('spanning_loops'))} spanning loops) and mean edge response rate "
            f"{_num(summary.get('mean_response_rate'), 4)} (edge-level range "
            f"{_num(summary.get('min_edge_response_rate'), 4)}\u2013"
            f"{_num(summary.get('max_edge_response_rate'), 4)}; chain-mean range {chain_range}). "
        )
    else:
        interop_sentence = "The interoperability results file is not present in this checkout. "
    add_figure(
        "fig_interop_chains.png",
        "fig_interop_chains.pdf",
        "Interoperability chains",
        "Interoperability chains: chain mean response rates and coverage matrix",
        "**Figure \u2014 Interoperability chains.** **(a)** Chain mean response rate for all chains "
        "(section loops solid blue; spanning loops hatched orange), sorted descending with the "
        "overall mean edge response rate as a dashed guide; **(b)** coverage matrix showing which "
        f"chains each of the {total_models} models appears in (split into Part 1 and Part 2 halves), with a "
        "`deg` column giving the number of covering chains. Edge response rate is edge-level and "
        "chain mean response rate is the unweighted mean of its edges; the two ranges are distinct. "
        + interop_sentence
        + f"Generated from `evidence/interop_results.json` (GNN {gnn_version}; PyMDP {pymdp_version}); "
        "a mechanism demonstration, not a causal effect or forecast.",
    )
    return lines


def render_ideas_index(
    ideas: list[dict[str, Any]],
    sections: Mapping[str, dict[str, Any]],
    *,
    refined: Mapping[str, Any] | None = None,
    baseline: Mapping[str, Any] | None = None,
    robustness: Mapping[str, Any] | None = None,
    state_contingency: Mapping[str, Any] | None = None,
    normalized: Mapping[str, Any] | None = None,
    worked_summary: Mapping[str, Any] | None = None,
    interop: Mapping[str, Any] | None = None,
    interop_sensitivity: Mapping[str, Any] | None = None,
    active_models: Mapping[str, Mapping[str, Any]] | None = None,
    matrices_by_code: Mapping[str, Mapping[str, Any]] | None = None,
    summary_png_available: Mapping[str, bool] | None = None,
    summary_pdf_available: Mapping[str, bool] | None = None,
    gnn_version: str = "unknown",
    pymdp_version: str = "unknown",
) -> str:
    """Render ``ideas/README.md`` for all 46 planned ideas.

    ``sections`` holds the complete sections available for this build; ideas
    without one are still listed from frozen corpus metadata and marked pending.
    All evidence arguments are optional for hermetic rendering; the repository
    builder enforces their presence in default mode.
    """
    ordered = sorted(ideas, key=lambda item: int(item["number"]))
    complete_codes = set(sections)
    pending = [str(item["code"]) for item in ordered if str(item["code"]) not in complete_codes]

    lines: list[str] = [
        GENERATED_MARKER,
        "",
        "# Ideas \u2014 a16z Big Ideas 2027 as GNN models",
        "",
        "> **Generated catalog (v6).** This file is generated from [`corpus/ideas.yaml`](../corpus/ideas.yaml),",
        "> each idea's `section.yaml`, and committed evidence under `evidence/` by",
        "> `scripts/build_repo.py`. Do not edit it by hand. Regenerate with",
        "> `python scripts/build_repo.py`; check drift with `python scripts/build_repo.py --check`.",
        "",
        "All 46 contributions in a16z's *Big Ideas 2027* (Part 1: 21, Part 2: 25) have one",
        "directory each: a standalone factored categorical POMDP (`model.gnn.md`), a structured",
        "section (`section.yaml`), and a generated overview (`README.md`) with the Active",
        "Inference reading, instantiated equations, worked t=0 example, and committed evidence. Each model",
        "is an illustrative formalization of the contribution's decision structure, not an",
        "empirical forecast or a test of the thesis (see",
        "[`docs/claims_and_limits.md`](../docs/claims_and_limits.md)).",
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
        if key not in group_order:
            group_order.append(key)
            group_codes[key] = []
        group_codes[key].append(str(idea["code"]))
    group_rows = [
        [
            str(part),
            section_name,
            str(len(group_codes[(part, section_name)])),
            _code_range(group_codes[(part, section_name)]),
        ]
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
    lines += _table(
        ["Part", "Section group", "Ideas", "Codes"],
        group_rows,
        align=["---:", "---", "---:", "---"],
    )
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

    lines += ["## V3 at a glance", ""]
    lines += _normalized_lines(normalized, robustness)
    lines += _multiseed_index_lines(robustness)
    lines += _sensitivity_index_lines(robustness)
    lines += _state_contingency_index_lines(state_contingency)
    lines += _interop_index_lines(interop, interop_sensitivity)
    lines += _worked_summary_lines(worked_summary)
    lines += _audit_summary_lines(
        robustness=robustness,
        state_contingency=state_contingency,
        normalized=normalized,
        worked_summary=worked_summary,
        interop_sensitivity=interop_sensitivity,
        active_models=active_models,
        matrices_by_code=matrices_by_code,
    )
    lines += _caveats_lines()

    lines += _summary_figure_lines(
        ideas=ordered,
        refined=refined,
        interop=interop,
        png_available=summary_png_available,
        pdf_available=summary_pdf_available,
        gnn_version=gnn_version,
        pymdp_version=pymdp_version,
    )

    lines += ["## Catalog", ""]
    lines.append("Rows follow frozen publication order (`M01`\u2013`M46`). Each code links to its")
    lines.append("idea README. The identity table lists attribution, section, and source files; the")
    lines.append("evidence table lists seed-0 action counts, distinct actions, multi-seed results,")
    lines.append("grid-optimal actions, and recorded-criteria status (`\u2014` means no evidence entry in")
    lines.append("this checkout). `Acts (seed 0)` gives action counts in action-index order;")
    lines.append("`Optimal actions (grid)` gives the number of policy-optimal actions over the")
    lines.append("uniform belief-simplex grid; `Criteria (seed 0)` uses the calibrated recorded-criteria")
    lines.append("wording (behavioral max-share criterion, preference-gain and EFE-consistency checks,")
    lines.append("and descriptive distinct-actions count; not four independent quality gates).")
    if pending:
        lines.append(
            f"Rows marked *pending* ({len(pending)} of {len(ordered)}) have a missing or incomplete"
        )
        lines.append("section in this checkout; run the full builder once all 46 sections are complete.")
    lines.append("")

    refined_models = (refined or {}).get("models")
    refined_models = refined_models if isinstance(refined_models, Mapping) else {}
    robustness_models = (
        ((robustness or {}).get("multiseed") or {}).get("models")
        if isinstance(robustness, Mapping)
        else None
    )
    robustness_models = robustness_models if isinstance(robustness_models, Mapping) else {}
    state_models = (
        (state_contingency or {}).get("models")
        if isinstance(state_contingency, Mapping)
        else None
    )
    state_models = state_models if isinstance(state_models, Mapping) else {}

    identity_rows: list[list[Any]] = []
    evidence_rows: list[list[Any]] = []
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
        identity_rows.append(
            [
                str(number),
                code_cell,
                _text(idea["planned_model_name"]),
                _text(idea["title"]),
                ", ".join(_text(name) for name in idea["contributors"]),
                _text(idea["contributor_team"]),
                _text(idea["section"]),
                files_cell,
            ]
        )
        entry = refined_models.get(code)
        entry = entry if isinstance(entry, Mapping) else {}
        counts = entry.get("action_counts")
        counts_cell = _action_counts_short(counts) if isinstance(counts, list) else "\u2014"
        distinct = entry.get("distinct_actions")
        n_actions_available = len(counts) if isinstance(counts, list) and counts else _model_n_actions(sections.get(code, {}))
        distinct_cell = f"{int(distinct)} / {n_actions_available}" if distinct is not None else "\u2014"
        passed = entry.get("thresholds_passed")
        criteria_cell = "met" if passed else "not met" if passed is not None else "\u2014"
        ms_entry = robustness_models.get(code)
        if isinstance(ms_entry, Mapping) and ms_entry.get("pass_count") is not None:
            seeds_met_cell = (
                f"{_plain(ms_entry.get('pass_count'))}/"
                f"{len(ms_entry.get('metrics_by_seed') or {}) or 5}"
            )
        else:
            seeds_met_cell = "\u2014"
        sc_entry = state_models.get(code)
        if isinstance(sc_entry, Mapping) and sc_entry.get("n_optimal_actions") is not None:
            optimal_cell = f"{_plain(sc_entry.get('n_optimal_actions'))} / {n_actions_available}"
        else:
            optimal_cell = "\u2014"
        evidence_rows.append(
            [
                str(number),
                code_cell,
                counts_cell,
                distinct_cell,
                seeds_met_cell,
                optimal_cell,
                criteria_cell,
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
            "Files",
        ],
        identity_rows,
        align=["---:", "---", "---", "---", "---", "---", "---", "---"],
    )
    lines += [""]
    lines += _table(
        [
            "#",
            "Code",
            "Acts (seed 0)",
            "Distinct / N",
            "Seeds 0\u20134 met",
            "Optimal actions (grid)",
            "Criteria (seed 0)",
        ],
        evidence_rows,
        align=["---:", "---", "---", "---:", "---:", "---:", "---"],
    )
    lines += [
        "",
        "## How to read an idea section",
        "",
        "Each idea directory `ideas/Mxx_<slug>/` contains:",
        "",
        "- `README.md` \u2014 generated overview of the contribution and its model: metadata,",
        "  six-panel figure with short alt text and full caption, auto-numbered instantiated",
        "  equations, worked two-step (t = 0 policy, t = 1 update) example, Active Inference reading, v3 evidence",
        "  (seed-0 official rollout, v1 baseline contrast, multi-seed robustness, state contingency,",
        "  scale-free payoff, sensitivity), idea and request, GNN model card, interoperability",
        "  ports, evaluation signals, assumptions and limits, and evidence paths. Generated from",
        "  `section.yaml` plus `evidence/`; never hand-edit.",
        "- `section.yaml` \u2014 structured source of truth for the idea and its model card,",
        "  conforming to [`schema/section.schema.json`](../schema/section.schema.json) when",
        "  complete, with frozen metadata from `corpus/ideas.yaml`.",
        "- `model.gnn.md` \u2014 standalone GNN v1 categorical POMDP in canonical GNN sections.",
        "  The numeric matrices and vectors (`A`, `B`, `C`, `D`, `E`) live only in this",
        "  file; the README summarizes them qualitatively and instantiates the shared equations.",
        "- Evidence \u2014 per-model matrices and rollouts live under `evidence/models/<code>/`,",
        "  diagnostics under `evidence/active_inference/<code>.json`, worked examples under",
        "  `evidence/worked_examples/<code>.json`, and corpus summaries at",
        "  `evidence/active_inference_summary.json` (label `v2_refined` retained for continuity; it",
        "  describes the v3-remediated refined family), `evidence/baseline_v1_active_inference.json`,",
        "  `evidence/robustness_summary.json`, `evidence/state_contingency_summary.json`,",
        "  `evidence/normalized_metrics_summary.json`, `evidence/worked_examples_summary.json`,",
        "  `evidence/interop_results.json`, and `evidence/interop_sensitivity.json`. Generated",
        "  READMEs copy values from those files and describe them as illustrative model mechanics,",
        "  not empirical results.",
        "",
        "Reading order for a section: metadata (attribution and frozen identifiers) \u2192 figure",
        "(six panels A\u2013F with full labels, provenance, and caveat) \u2192 auto-numbered formal model",
        "(instantiated equations) \u2192 worked two-step example (t = 0 policy table, t = 1 belief update, PyMDP agreement) \u2192",
        "\"active inference reading\" (design intent: inference problem, epistemic value, pragmatic",
        "value, policy reading) \u2192 \"active inference evidence (v3)\" (seed-0 rollout, baseline",
        "contrast, multi-seed robustness, state contingency, scale-free payoff, sensitivity) \u2192",
        "\"idea and request\" (thesis, request or prediction, verbatim source excerpt, mechanism,",
        "bottleneck) \u2192 \"GNN model\" (decision maker, factored state factors and observation",
        "modalities with levels, custom situation elements, actions, habit and preference/dynamics/prior,",
        "key tradeoff, horizon) \u2192",
        "\"interoperability\" (consumed and exposed signal ports) \u2192 \"evaluation signals\" (what",
        "would support or count against the thesis if tested) \u2192 \"assumptions and limits\" \u2192",
        "evidence paths.",
        "",
        "See [`docs/architecture.md`](../docs/architecture.md) for the repository workflow,",
        "[`docs/verification.md`](../docs/verification.md) for how artifacts are checked,",
        "[`docs/formalisms.md`](../docs/formalisms.md) for definitions, symbol table, global",
        "equations, and worked-example formulas, "
        "[`docs/active_inference_metrics.md`](../docs/active_inference_metrics.md) for the",
        "diagnostics, [`docs/robustness_analysis.md`](../docs/robustness_analysis.md) for",
        "multi-seed/sensitivity/paired analysis, "
        "[`docs/state_contingency_analysis.md`](../docs/state_contingency_analysis.md) for the",
        "belief-simplex grid and scale-free metrics, "
        "[`docs/interoperability.md`](../docs/interoperability.md) and",
        "[`docs/interop_sensitivity.md`](../docs/interop_sensitivity.md) for chains and their",
        "sensitivity, [`docs/visualization.md`](../docs/visualization.md) for the figures,",
        "[`docs/claims_and_limits.md`](../docs/claims_and_limits.md) for scope,",
        "[`docs/model_authoring.md`](../docs/model_authoring.md) for authoring guidance, and the",
        "four red-team audits: [`docs/red_team_models.md`](../docs/red_team_models.md),",
        "[`docs/red_team_science.md`](../docs/red_team_science.md),",
        "[`docs/red_team_paper.md`](../docs/red_team_paper.md), and",
        "[`docs/red_team_code.md`](../docs/red_team_code.md).",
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


def _figure_availability(
    root: Path,
    complete_codes: list[str],
) -> tuple[dict[str, bool], dict[str, bool], dict[str, bool], dict[str, bool], list[str]]:
    model_png: dict[str, bool] = {}
    model_pdf: dict[str, bool] = {}
    missing: list[str] = []
    png_dir = root / "manuscript" / "figures" / "models"
    pdf_dir = root / "manuscript" / "figures" / "models_pdf"
    for code in complete_codes:
        png_exists = (png_dir / f"{code}.png").is_file()
        pdf_exists = (pdf_dir / f"{code}.pdf").is_file()
        model_png[code] = png_exists
        model_pdf[code] = pdf_exists
        if not png_exists:
            missing.append(f"missing model figure: manuscript/figures/models/{code}.png")
        if not pdf_exists:
            missing.append(f"missing vector figure: manuscript/figures/models_pdf/{code}.pdf")
    summary_png: dict[str, bool] = {}
    summary_pdf: dict[str, bool] = {}
    summary_dir = root / "manuscript" / "figures"
    summary_pdf_dir = summary_dir / "pdf"
    for png_name, pdf_name, _ in SUMMARY_FIGURE_FILES:
        png_ok = (summary_dir / png_name).is_file()
        pdf_ok = (summary_pdf_dir / pdf_name).is_file()
        summary_png[png_name] = png_ok
        summary_pdf[pdf_name] = pdf_ok
        if not png_ok:
            missing.append(f"missing summary figure: manuscript/figures/{png_name}")
        if not pdf_ok:
            missing.append(f"missing summary vector figure: manuscript/figures/pdf/{pdf_name}")
    return model_png, model_pdf, summary_png, summary_pdf, missing


def expected_files(
    root: Path = ROOT,
    *,
    only_existing: bool = False,
) -> tuple[dict[Path, str], list[str], list[str]]:
    """Compute expected generated files.

    Returns ``(outputs, warnings, errors)``. In default mode any missing or
    incomplete section, missing required v3 evidence, or missing figure is an
    error and no outputs are produced. With ``only_existing=True`` dev mode,
    missing inputs are skipped with warnings and rendered as explicit notes.
    """
    root = Path(root).resolve()
    state = load_state(root)
    warnings: list[str] = []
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

    active = load_active_inference_evidence(root)
    warnings.extend(active.warnings)
    active_errors: list[str] = []
    if active.refined is None:
        active_errors.append("missing or unreadable required evidence file evidence/active_inference_summary.json")
    if active.baseline is None:
        active_errors.append("missing or unreadable required evidence file evidence/baseline_v1_active_inference.json")
    complete_codes = [str(idea["code"]) for idea in state.ideas if str(idea["code"]) in state.sections]
    missing_active_models = [code for code in complete_codes if code not in active.models]
    if missing_active_models:
        active_errors.append(
            "missing required per-model active-inference evidence for: "
            + ", ".join(missing_active_models)
        )
    missing_baseline_entries = [
        code for code in complete_codes if active.baseline_model(code) is None
    ]
    if missing_baseline_entries and active.baseline is not None:
        active_errors.append(
            "missing v1 baseline entries for: " + ", ".join(missing_baseline_entries)
        )

    v3 = load_v3_evidence(root)
    evidence_errors = list(v3.errors)
    evidence_errors.extend(active_errors)
    model_png, model_pdf, summary_png, summary_pdf, missing_figures = _figure_availability(
        root, complete_codes
    )
    if evidence_errors or missing_figures:
        if only_existing:
            for message in evidence_errors:
                warnings.append(f"--only-existing: {message}")
            for message in missing_figures:
                warnings.append(f"--only-existing: {message}")
        else:
            errors.extend(evidence_errors)
            errors.extend(missing_figures)
            return {}, warnings, errors

    refined = active.refined
    thresholds = refined.get("thresholds") if isinstance(refined, Mapping) else None
    matrices_by_code = {
        code: entry.matrices
        for code, entry in v3.models.items()
        if entry.matrices is not None
    }
    outputs: dict[Path, str] = {}
    outputs[root / "ideas" / "README.md"] = render_ideas_index(
        state.ideas,
        state.sections,
        refined=refined,
        baseline=active.baseline,
        robustness=v3.robustness,
        state_contingency=v3.state_contingency,
        normalized=v3.normalized_metrics,
        worked_summary=v3.worked_summary,
        interop=v3.interop,
        interop_sensitivity=v3.interop_sensitivity,
        active_models=active.models,
        matrices_by_code=matrices_by_code,
        summary_png_available=summary_png,
        summary_pdf_available=summary_pdf,
        gnn_version=v3.gnn_version,
        pymdp_version=v3.pymdp_version,
    )

    for idea in state.ideas:
        code = str(idea["code"])
        if code not in state.sections:
            continue
        dir_name = f"{code}_{idea['slug']}"
        model_evidence = v3.models.get(code)
        sensitivity_models: dict[str, Mapping[str, Any]] | None = None
        if isinstance(v3.robustness, Mapping):
            sensitivity = v3.robustness.get("sensitivity")
            conditions = sensitivity.get("conditions") if isinstance(sensitivity, Mapping) else None
            if isinstance(conditions, Mapping):
                collected: dict[str, Mapping[str, Any]] = {}
                design = sensitivity.get("design") if isinstance(sensitivity.get("design"), Mapping) else {}
                condition_names = design.get("conditions") if isinstance(design.get("conditions"), list) else list(conditions)
                for condition in ["baseline", *[str(name) for name in condition_names]]:
                    block = conditions.get(condition)
                    models = block.get("models") if isinstance(block, Mapping) else None
                    entry = models.get(code) if isinstance(models, Mapping) else None
                    if isinstance(entry, Mapping):
                        collected[str(condition)] = entry
                sensitivity_models = collected
        robustness_model: Mapping[str, Any] | None = None
        if isinstance(v3.robustness, Mapping):
            multiseed = v3.robustness.get("multiseed")
            models = multiseed.get("models") if isinstance(multiseed, Mapping) else None
            entry = models.get(code) if isinstance(models, Mapping) else None
            robustness_model = entry if isinstance(entry, Mapping) else None
        state_contingency_model: Mapping[str, Any] | None = None
        if isinstance(v3.state_contingency, Mapping):
            models = v3.state_contingency.get("models")
            entry = models.get(code) if isinstance(models, Mapping) else None
            state_contingency_model = entry if isinstance(entry, Mapping) else None
        normalized_model: Mapping[str, Any] | None = None
        if isinstance(v3.normalized_metrics, Mapping):
            models = v3.normalized_metrics.get("models")
            entry = models.get(code) if isinstance(models, Mapping) else None
            normalized_model = entry if isinstance(entry, Mapping) else None
        outputs[root / "ideas" / dir_name / "README.md"] = render_idea_readme(
            state.sections[code],
            active_inference=active.models.get(code),
            baseline_model=active.baseline_model(code),
            thresholds=thresholds,
            figure_available=model_png.get(code, True),
            figure_pdf_available=model_pdf.get(code, True),
            worked_example=model_evidence.worked_example if model_evidence else None,
            matrices=model_evidence.matrices if model_evidence else None,
            simulation=model_evidence.simulation if model_evidence else None,
            pipeline_summary=model_evidence.pipeline_summary if model_evidence else None,
            robustness_model=robustness_model,
            state_contingency_model=state_contingency_model,
            normalized_model=normalized_model,
            sensitivity_models=sensitivity_models,
            gnn_version=v3.gnn_version,
            pymdp_version=v3.pymdp_version,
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
