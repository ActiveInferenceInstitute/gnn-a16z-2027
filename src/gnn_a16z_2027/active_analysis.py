"""Aggregate Active Inference diagnostics for committed GNN evidence.

This module is the analysis layer for the v2 manuscript and audits. It reads the
committed JSON evidence produced by ``scripts/collect_evidence.py`` under
``evidence/models/<code>/`` (GNN ``extracted.json`` matrices and the PyMDP
``simulation.json`` rollout), computes the pure-Python metrics from
:mod:`gnn_a16z_2027.active_inference`, and assembles a stable summary schema.

It requires only the project virtual environment (PyYAML plus the standard
library); the live GNN package and PyMDP are not needed. All diagnostics
describe illustrative 3x3x3 models under their stated priors, not empirical
forecasts.
"""

from __future__ import annotations

import hashlib
import json
import math
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from .active_inference import (
    MAX_EFE_RECOMPUTATION_ERROR,
    MAX_SINGLE_ACTION_SHARE,
    MIN_DISTINCT_ACTIONS,
    MIN_PREFERENCE_GAIN,
    compute_metrics,
)
from .paths import ROOT, load_yaml

SCHEMA_VERSION = "1.0"

# Compact per-model metric fields copied into the aggregate summary. The raw
# per-timestep ``actions`` and ``observations`` traces and the bare ``source``
# tag stay in the per-model file only.
COMPACT_METRIC_KEYS = (
    "timesteps",
    "num_states",
    "num_obs",
    "num_actions",
    "action_counts",
    "observation_counts",
    "distinct_actions",
    "max_action_share",
    "action_entropy_normalized",
    "action_switch_rate",
    "mean_observed_preference",
    "prior_expected_preference",
    "preference_gain",
    "mean_chosen_expected_utility",
    "mean_chosen_info_gain",
    "mean_chosen_neg_efe",
    "policy_entropy_normalized_mean",
    "max_policy_prob_mean",
    "belief_entropy_initial",
    "belief_entropy_final",
    "belief_entropy_mean",
    "belief_entropy_reduction",
    "efe_recomputation_max_abs_error",
    "checks",
    "thresholds_passed",
    "gamma",
)

CHECK_KEYS = (
    "distinct_actions",
    "max_action_share",
    "preference_gain",
    "efe_recomputed",
)

METADATA_KEYS = (
    "code",
    "number",
    "model_name",
    "title",
    "section",
    "part",
    "contributors",
    "idea_kind",
)

SOURCE_KEYS = (
    "evidence_summary_sha256",
    "evidence_generated_at",
    "gnn_version",
    "gnn_commit",
    "pymdp_version",
)

THRESHOLDS = {
    "min_distinct_actions": MIN_DISTINCT_ACTIONS,
    "max_single_action_share": MAX_SINGLE_ACTION_SHARE,
    "min_preference_gain_exclusive": MIN_PREFERENCE_GAIN,
    "max_efe_recomputation_error": MAX_EFE_RECOMPUTATION_ERROR,
}


class AnalysisError(RuntimeError):
    """Raised when evidence cannot be analysed."""


class MissingEvidenceError(AnalysisError):
    """Raised when required committed evidence files are absent."""


def utc_now() -> str:
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_codes(values: list[str] | None) -> list[str]:
    if not values:
        return []
    out: list[str] = []
    for value in values:
        for part in value.split(","):
            part = part.strip().upper()
            if part:
                out.append(part)
    return out


def _corpus_ideas(repo_root: Path = ROOT) -> list[dict[str, Any]]:
    data = load_yaml(repo_root / "corpus" / "ideas.yaml")
    ideas = data.get("ideas") if isinstance(data, dict) else None
    if not isinstance(ideas, list):
        raise AnalysisError(f"{repo_root / 'corpus' / 'ideas.yaml'} has no 'ideas' list")
    return sorted(ideas, key=lambda item: int(item["number"]))


def select_ideas(
    codes: list[str] | None = None,
    *,
    repo_root: Path = ROOT,
) -> list[dict[str, Any]]:
    """Return corpus ideas in publication order, optionally restricted to codes."""
    ideas = _corpus_ideas(repo_root)
    if not codes:
        return ideas
    known = {str(item["code"]) for item in ideas}
    unknown = sorted(set(codes) - known)
    if unknown:
        raise AnalysisError(f"unknown code(s): {', '.join(unknown)}")
    wanted = set(codes)
    return [item for item in ideas if str(item["code"]) in wanted]


def compact_metrics(metrics: dict[str, Any]) -> dict[str, Any]:
    """Return the compact summary fields from a full metrics dict."""
    return {key: metrics[key] for key in COMPACT_METRIC_KEYS if key in metrics}


def _is_complete(metrics: Any) -> bool:
    if not isinstance(metrics, dict):
        return False
    for key in COMPACT_METRIC_KEYS:
        if key not in metrics or metrics[key] is None:
            return False
    return True


def _mean(values: list[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def _normalize_source(source: dict[str, Any] | None) -> dict[str, Any]:
    if not isinstance(source, dict):
        return {key: "" for key in SOURCE_KEYS}
    return {key: source.get(key, "") for key in SOURCE_KEYS}


def _json_load(path: Path, *, code: str) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise MissingEvidenceError(f"Missing evidence: {path}") from exc
    except json.JSONDecodeError as exc:
        raise AnalysisError(f"{code}: cannot parse {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise AnalysisError(f"{code}: {path} must contain a JSON object")
    return data


def _pick_matrix(data: dict[str, Any], key: str, alt: str, *, code: str) -> Any:
    if key in data:
        return data[key]
    matrices = data.get("matrices")
    if isinstance(matrices, dict) and alt in matrices:
        return matrices[alt]
    raise AnalysisError(f"{code}: extracted.json is missing {key}")


def _metadata(code: str, *, repo_root: Path = ROOT) -> dict[str, Any]:
    ideas = _corpus_ideas(repo_root)
    idea = next((item for item in ideas if str(item["code"]) == code), None)
    if idea is None:
        raise AnalysisError(f"unknown code: {code}")
    section_file = repo_root / "ideas" / f"{code}_{idea['slug']}" / "section.yaml"
    section_data: dict[str, Any] = {}
    if section_file.is_file():
        loaded = load_yaml(section_file)
        if isinstance(loaded, dict):
            section_data = loaded
    gnn_model = section_data.get("gnn_model")
    if not isinstance(gnn_model, dict):
        gnn_model = {}
    return {
        "code": code,
        "number": int(idea.get("number", int(code[1:]))),
        "model_name": str(gnn_model.get("name") or idea.get("planned_model_name") or ""),
        "title": str(idea.get("title") or section_data.get("title") or ""),
        "section": str(idea.get("section") or section_data.get("section") or ""),
        "part": int(idea.get("part") or section_data.get("part") or 0),
        "contributors": list(idea.get("contributors") or section_data.get("contributors") or []),
        "idea_kind": str(section_data.get("idea_kind") or ""),
    }


def missing_evidence(
    codes: list[str],
    evidence_dir: Path,
    *,
    require_summary: bool = True,
) -> list[str]:
    """Return human-readable missing-evidence descriptions for selected codes."""
    missing: list[str] = []
    if require_summary and not (evidence_dir / "summary.json").is_file():
        missing.append("summary.json")
    for code in codes:
        absent: list[str] = []
        for filename in ("extracted.json", "simulation.json"):
            path = evidence_dir / "models" / code / filename
            if not path.is_file():
                absent.append(f"models/{code}/{filename}")
        if absent:
            missing.append(f"{code}: " + ", ".join(absent))
    return missing


def load_model_record(
    code: str,
    evidence_dir: Path,
    *,
    repo_root: Path = ROOT,
) -> dict[str, Any]:
    """Load one model's evidence and return its full analysis record."""
    evidence_dir = Path(evidence_dir)
    extracted_path = evidence_dir / "models" / code / "extracted.json"
    simulation_path = evidence_dir / "models" / code / "simulation.json"
    missing = [p for p in (extracted_path, simulation_path) if not p.is_file()]
    if missing:
        names = ", ".join(f"models/{code}/{p.name}" for p in missing)
        raise MissingEvidenceError(f"Missing evidence for {code}: {names}")

    extracted = _json_load(extracted_path, code=code)
    if extracted.get("status") != "success":
        raise AnalysisError(f"{code}: gnn extract did not succeed: {extracted.get('error')}")
    data = extracted.get("data")
    if not isinstance(data, dict):
        raise AnalysisError(f"{code}: extracted.json has no data object")

    A = _pick_matrix(data, "A_matrix", "A", code=code)
    B = _pick_matrix(data, "B_matrix", "B", code=code)
    C = _pick_matrix(data, "C_vector", "C", code=code)
    D = _pick_matrix(data, "D_vector", "D", code=code)
    E = _pick_matrix(data, "E_vector", "E", code=code)

    simulation = _json_load(simulation_path, code=code)
    if "success" in simulation and simulation.get("success") is not True:
        raise AnalysisError(f"{code}: PyMDP simulation did not succeed")
    model_parameters = simulation.get("model_parameters")
    if not isinstance(model_parameters, dict):
        model_parameters = {}
    raw_gamma = model_parameters.get("gamma", 16.0)
    try:
        gamma = float(raw_gamma) if raw_gamma is not None else 16.0
    except (TypeError, ValueError) as exc:
        raise AnalysisError(f"{code}: invalid gamma {raw_gamma!r}") from exc

    try:
        metrics = compute_metrics(A, B, C, D, E, simulation, gamma=gamma)
    except (TypeError, ValueError, KeyError) as exc:
        raise AnalysisError(f"{code}: cannot compute active inference metrics: {exc}") from exc

    record = _metadata(code, repo_root=repo_root)
    record["metrics"] = metrics
    record["thresholds_passed"] = bool(metrics.get("thresholds_passed"))
    record["source"] = {
        "extracted": f"models/{code}/extracted.json",
        "simulation": f"models/{code}/simulation.json",
    }
    return record


def load_source_info(evidence_dir: Path) -> dict[str, Any]:
    """Read provenance fields and the evidence-summary hash from summary.json."""
    evidence_dir = Path(evidence_dir)
    summary_path = evidence_dir / "summary.json"
    if not summary_path.is_file():
        raise MissingEvidenceError(f"Missing evidence: {summary_path}")
    raw = summary_path.read_bytes()
    try:
        summary = json.loads(raw.decode("utf-8"))
    except json.JSONDecodeError as exc:
        raise AnalysisError(f"cannot parse {summary_path}: {exc}") from exc
    if not isinstance(summary, dict):
        raise AnalysisError(f"{summary_path} must contain a JSON object")
    return {
        "evidence_summary_sha256": hashlib.sha256(raw).hexdigest(),
        "evidence_generated_at": str(summary.get("generated_at") or ""),
        "gnn_version": str(summary.get("gnn_version") or ""),
        "gnn_commit": str(summary.get("gnn_commit") or ""),
        "pymdp_version": str(summary.get("pymdp_version") or ""),
    }


def per_model_document(record: dict[str, Any]) -> dict[str, Any]:
    """Build the per-model JSON document from a full analysis record."""
    return {
        "schema_version": SCHEMA_VERSION,
        "code": record["code"],
        "metadata": {key: record[key] for key in METADATA_KEYS if key in record},
        "metrics": record["metrics"],
        "thresholds_passed": bool(record["thresholds_passed"]),
        "source": dict(record["source"]),
    }


def _distinct_counts(entries: list[dict[str, Any]]) -> dict[str, int]:
    max_actions = 4
    for entry in entries:
        try:
            max_actions = max(max_actions, int(entry.get("num_actions", 3)))
        except (TypeError, ValueError):
            pass
    counts = {str(i): 0 for i in range(1, max(4, max_actions) + 1)}
    for entry in entries:
        value = int(entry.get("distinct_actions", 0))
        key = str(value)
        if key not in counts:
            counts[key] = 0
        counts[key] += 1
    return counts


def _group_order(entries: list[dict[str, Any]]) -> list[str]:
    ordered = sorted(entries, key=lambda e: (int(e.get("number", 0)), str(e.get("code", ""))))
    seen: list[str] = []
    for entry in ordered:
        name = str(entry.get("section", ""))
        if name not in seen:
            seen.append(name)
    return seen


def _group_stats(entries: list[dict[str, Any]]) -> dict[str, Any]:
    ordered = sorted(entries, key=lambda e: (int(e.get("number", 0)), str(e.get("code", ""))))
    return {
        "part": int(ordered[0].get("part", 0)),
        "codes": [str(entry["code"]) for entry in ordered],
        "models": len(ordered),
        "thresholds_passed": sum(1 for entry in ordered if entry.get("thresholds_passed")),
        "distinct_actions_counts": _distinct_counts(ordered),
        "mean_distinct_actions": _mean([float(entry["distinct_actions"]) for entry in ordered]),
        "mean_action_entropy_normalized": _mean(
            [float(entry["action_entropy_normalized"]) for entry in ordered]
        ),
        "mean_preference_gain": _mean([float(entry["preference_gain"]) for entry in ordered]),
        "mean_chosen_expected_utility": _mean(
            [float(entry["mean_chosen_expected_utility"]) for entry in ordered]
        ),
        "mean_chosen_info_gain": _mean([float(entry["mean_chosen_info_gain"]) for entry in ordered]),
        "mean_belief_entropy_reduction": _mean(
            [float(entry["belief_entropy_reduction"]) for entry in ordered]
        ),
    }


def _ranking(entries: list[dict[str, Any]], key: str) -> list[dict[str, Any]]:
    def sort_key(entry: dict[str, Any]) -> tuple[float, str]:
        value = entry.get(key)
        numeric = float(value) if value is not None else -math.inf
        return (-numeric, str(entry["code"]))

    return [
        {"code": str(entry["code"]), "value": entry.get(key)}
        for entry in sorted(entries, key=sort_key)
    ]


def aggregate_summary(
    records: list[dict[str, Any]],
    *,
    source: dict[str, Any] | None = None,
    label: str = "unlabeled",
    generated_at: str | None = None,
) -> dict[str, Any]:
    """Aggregate per-model analysis records into the summary schema 1.0."""
    entries: list[dict[str, Any]] = []
    for record in sorted(records, key=lambda r: str(r["code"])):
        metrics = record.get("metrics")
        if not isinstance(metrics, dict):
            raise AnalysisError(f"{record.get('code')}: record has no metrics object")
        entry = {key: record.get(key) for key in METADATA_KEYS}
        entry.update(compact_metrics(metrics))
        if "thresholds_passed" not in entry:
            entry["thresholds_passed"] = bool(record.get("thresholds_passed", False))
        entries.append(entry)

    models_count = len(entries)
    complete = sum(1 for record in records if _is_complete(record.get("metrics")))
    efe_errors = [
        float(record["metrics"]["efe_recomputation_max_abs_error"])
        for record in records
        if isinstance(record.get("metrics"), dict)
        and record["metrics"].get("efe_recomputation_max_abs_error") is not None
    ]
    checks_failed = {
        key: sum(
            1
            for record in records
            if isinstance(record.get("metrics"), dict)
            and not bool((record["metrics"].get("checks") or {}).get(key, False))
        )
        for key in CHECK_KEYS
    }
    distinct = _distinct_counts(entries)
    counts = {
        "models": models_count,
        "complete": complete,
        "thresholds_passed": sum(1 for entry in entries if entry.get("thresholds_passed")),
        **{f"distinct_actions_{key}": value for key, value in distinct.items()},
        "mean_distinct_actions": _mean([float(e["distinct_actions"]) for e in entries]),
        "mean_action_entropy_normalized": _mean(
            [float(e["action_entropy_normalized"]) for e in entries]
        ),
        "mean_max_action_share": _mean([float(e["max_action_share"]) for e in entries]),
        "mean_preference_gain": _mean([float(e["preference_gain"]) for e in entries]),
        "mean_chosen_expected_utility": _mean(
            [float(e["mean_chosen_expected_utility"]) for e in entries]
        ),
        "mean_chosen_info_gain": _mean([float(e["mean_chosen_info_gain"]) for e in entries]),
        "mean_belief_entropy_reduction": _mean(
            [float(e["belief_entropy_reduction"]) for e in entries]
        ),
        "mean_belief_entropy_final": _mean([float(e["belief_entropy_final"]) for e in entries]),
        "mean_policy_entropy_normalized": _mean(
            [float(e["policy_entropy_normalized_mean"]) for e in entries]
        ),
        "max_efe_recomputation_error": max(efe_errors) if efe_errors else 0.0,
        "checks_failed": checks_failed,
    }

    groups: dict[str, Any] = {}
    for section_name in _group_order(entries):
        groups[section_name] = _group_stats(
            [entry for entry in entries if str(entry.get("section", "")) == section_name]
        )

    models = {str(entry["code"]): entry for entry in entries}
    rankings = {
        "by_preference_gain": _ranking(entries, "preference_gain"),
        "by_chosen_info_gain": _ranking(entries, "mean_chosen_info_gain"),
        "by_action_entropy": _ranking(entries, "action_entropy_normalized"),
    }

    return {
        "schema_version": SCHEMA_VERSION,
        "generated_at": generated_at or utc_now(),
        "label": label,
        "source": _normalize_source(source),
        "thresholds": dict(THRESHOLDS),
        "counts": counts,
        "groups": groups,
        "models": models,
        "rankings": rankings,
    }


def analyze_evidence(
    evidence_dir: Path,
    *,
    codes: list[str] | None = None,
    label: str = "unlabeled",
    repo_root: Path = ROOT,
    generated_at: str | None = None,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Compute the summary and full per-model records for an evidence directory."""
    evidence_dir = Path(evidence_dir)
    ideas = select_ideas(codes, repo_root=repo_root)
    selected_codes = [str(item["code"]) for item in ideas]
    missing = missing_evidence(selected_codes, evidence_dir)
    if missing:
        raise MissingEvidenceError("Missing evidence:\n  " + "\n  ".join(missing))
    records = [load_model_record(code, evidence_dir, repo_root=repo_root) for code in selected_codes]
    summary = aggregate_summary(
        records,
        source=load_source_info(evidence_dir),
        label=label,
        generated_at=generated_at,
    )
    return summary, records


def write_json(data: Any, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
