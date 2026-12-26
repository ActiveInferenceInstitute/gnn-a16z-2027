"""Gate-independent state-contingency and scale-free payoff analysis.

This module answers two red-team requests about the committed 3x3x3 categorical
POMDP corpus without changing any model, matrix, or existing evidence:

1. **Belief-simplex contingency.** For every model, evaluate the horizon-1
   ``EU + IG`` decomposition (:func:`gnn_a16z_2027.active_inference.decompose_efe`)
   on a uniform grid over the 3-state probability simplex (default step 0.05,
   21 x 21 = 231 grid points). Record which action is the policy argmax and
   which action has the largest information gain at each belief, then compare
   those grid-optimal action sets with the actions observed in the seed-0
   rollout. This diagnostic is independent of the four recorded gates and
   checks whether action choice is genuinely belief-contingent.
2. **Scale-free payoff metrics and paired comparison.** Raw expected utility
   and preference gain are linear in ``C``, whose scale changed between v1 and
   v2. For each model and version, normalize preference gain by
   ``range(C) = max(C) - min(C)`` and convert mean chosen EU to a quantile
   within that range. Pair v1 and v2 by model and report descriptive bootstrap
   intervals, sign counts, and standardized paired effects.

The v1 ``C`` vectors are extracted from the v1 model files at a recorded git
commit (default ``00354ec``) with the pure-Python GNN parser in
:mod:`gnn_a16z_2027.interop`. A committed fallback mapping of per-model v1
``C`` minima/maxima is stored in the normalized output so downstream rendering
does not require git.

Everything here requires only the standard library plus the project's existing
pure-Python modules (no GNN, PyMDP, or NumPy imports). All diagnostics describe
illustrative models under their stated priors, not empirical forecasts.
"""

from __future__ import annotations

import hashlib
import json
import math
import random
import subprocess
from collections.abc import Mapping, Sequence
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from .active_analysis import AnalysisError, load_source_info, select_ideas
from .active_inference import decompose_efe, validate_matrices
from .interop import ModelParseError, parse_model_text
from .paths import ROOT, write_json
from .robustness import paired_statistics

SCHEMA_VERSION = "1.0"

DEFAULT_SIMPLEX_STEP = 0.05
DEFAULT_GAMMA = 16.0
DEFAULT_TIE_TOLERANCE = 1e-9
DEFAULT_MODELS_GIT_REF = "00354ec"
DEFAULT_BOOTSTRAP_RESAMPLES = 10_000
DEFAULT_BOOTSTRAP_SEED = 20261224

BASELINE_LABEL = "v1_baseline"
REFINED_LABEL = "v2_refined"

PAIRED_METRICS: tuple[tuple[str, str], ...] = (
    ("preference_gain_normalized", "preference_gain_normalized"),
    ("chosen_eu_quantile", "chosen_eu_quantile"),
    ("preference_gain_raw", "preference_gain_raw"),
    ("chosen_eu_raw", "chosen_eu_raw"),
    ("c_range", "c_range"),
)

NORMALIZED_NOTES: tuple[str, ...] = (
    "Descriptive analysis of the fixed 46-model authored corpus, not population inference.",
    "Scale-free metrics use range(C) = max(C) - min(C) per model and version; C is a "
    "log-preference vector in arbitrary per-model nats.",
    "v1 C vectors were extracted from the v1 model.gnn.md files at the recorded git commit; "
    "v1 EU and preference gain come from evidence/baseline_v1_active_inference.json.",
    "v2 C vectors come from evidence/models/<code>/extracted.json and v2 EU and preference "
    "gain come from evidence/active_inference_summary.json.",
    "Paired differences are v2_refined minus v1_baseline; bootstrap intervals use 10,000 "
    "resamples with fixed RNG seed 20261224 and percentile interpolation.",
    "No metric here is an empirical forecast or an estimate of welfare for a real decision.",
)


class StateContingencyError(RuntimeError):
    """Base error for the state-contingency analysis."""


class MissingEvidenceError(StateContingencyError):
    """Raised when required committed evidence is absent or malformed."""


class GitExtractionError(StateContingencyError):
    """Raised when v1 models cannot be read from git history."""


class ModelEvidenceError(StateContingencyError):
    """Raised when a model's committed evidence violates the 3x3x3 contract."""


# ---------------------------------------------------------------------------
# Small pure-Python helpers
# ---------------------------------------------------------------------------


def utc_now() -> str:
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _mean(values: Sequence[float]) -> float:
    return math.fsum(float(v) for v in values) / len(values) if values else 0.0


def _normalized_entropy(probabilities: Sequence[float]) -> float:
    """Shannon entropy of a nonnegative vector divided by log(len)."""
    n = len(probabilities)
    if n <= 1:
        return 0.0
    cleaned = [max(0.0, float(p)) for p in probabilities]
    total = math.fsum(cleaned)
    if total <= 0.0:
        return 0.0
    entropy = 0.0
    for p in cleaned:
        if p > 0.0:
            normalized = p / total
            entropy -= normalized * math.log(normalized)
    return entropy / math.log(n)


def _json_load(path: Path) -> dict[str, Any]:
    try:
        raw = path.read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise MissingEvidenceError(f"Missing evidence: {path}") from exc
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise MissingEvidenceError(f"Cannot parse {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise MissingEvidenceError(f"{path} must contain a JSON object")
    return data


def _sha256_file(path: Path) -> str:
    try:
        return hashlib.sha256(path.read_bytes()).hexdigest()
    except FileNotFoundError as exc:
        raise MissingEvidenceError(f"Missing evidence: {path}") from exc


def _pick_matrix(data: Mapping[str, Any], key: str, alt: str, *, code: str) -> Any:
    if key in data:
        return data[key]
    matrices = data.get("matrices")
    if isinstance(matrices, dict) and alt in matrices:
        return matrices[alt]
    raise ModelEvidenceError(f"{code}: extracted.json is missing {key}")


def _select_with_tie(values: Sequence[float], tolerance: float) -> tuple[int, bool]:
    """Return ``(action, is_tie)`` with deterministic lowest-index tie-breaking.

    An action is eligible if it lies within ``tolerance`` of the maximum value.
    Among eligible actions the lowest index wins, so numerically indistinguishable
    ties are deterministic. ``is_tie`` is true when more than one action is
    eligible.
    """
    if not values:
        raise ValueError("cannot select from an empty sequence")
    best = max(float(v) for v in values)
    candidates = [i for i, v in enumerate(values) if best - float(v) <= tolerance]
    return candidates[0], len(candidates) > 1


def simplex_grid(step: float = DEFAULT_SIMPLEX_STEP) -> list[list[float]]:
    """Enumerate the uniform probability simplex grid with denominator ``1/step``.

    For ``step=0.05`` this returns the 231 points ``(q0, q1, q2)`` with
    ``q0, q1, q2 = i/n, j/n, k/n`` for nonnegative integers summing to
    ``n = 20``. Ordering is deterministic (increasing ``i``, then ``j``).
    """
    if step <= 0.0:
        raise ValueError(f"simplex step must be positive, got {step}")
    n = round(1.0 / step)
    if n < 1 or abs(n * step - 1.0) > 1e-9:
        raise ValueError(f"simplex step {step} must evenly divide 1")
    points: list[list[float]] = []
    for i in range(n + 1):
        for j in range(n + 1 - i):
            k = n - i - j
            q = [i / n, j / n, k / n]
            total = math.fsum(q)
            if total <= 0.0:
                continue
            q = [x / total for x in q]
            if any(x < -1e-12 for x in q):
                continue
            if any(x < 0.0 for x in q):
                q = [max(0.0, x) for x in q]
                total = math.fsum(q)
                q = [x / total for x in q]
            points.append(q)
    return points


def simplex_points(n_states: int, *, n_points: int = 231, seed: int = 20261224) -> list[list[float]]:
    """Deterministic belief points for arbitrary state dimension.

    Includes vertices, uniform belief, pairwise midpoints, and seeded Dirichlet
    interior points up to ``n_points``. For ``n_states == 3`` the legacy uniform
    step-0.05 grid (231 points) is returned elsewhere for backward compatibility.
    """
    if n_states < 2:
        raise ValueError("n_states must be at least 2")
    points: list[list[float]] = []
    def add(vec: list[float]) -> None:
        total = math.fsum(vec)
        if total <= 0:
            return
        q = [max(0.0, x) / total for x in vec]
        if not any(all(abs(a - b) < 1e-12 for a, b in zip(q, old, strict=False)) for old in points):
            points.append(q)
    for i in range(n_states):
        add([1.0 if j == i else 0.0 for j in range(n_states)])
    add([1.0 / n_states] * n_states)
    for i in range(n_states):
        for j in range(i + 1, n_states):
            add([0.5 if k in (i, j) else 0.0 for k in range(n_states)])
    rng = random.Random(seed)
    while len(points) < n_points:
        raw = [(-math.log(max(rng.random(), 1e-12))) for _ in range(n_states)]
        add(raw)
    return points[:n_points]


def _validate_simplex_inputs(
    A: Sequence[Sequence[float]],
    B: Sequence[Sequence[Sequence[float]]],
    C: Sequence[float],
    D: Sequence[float],
    E: Sequence[float],
) -> tuple[list[list[float]], list[list[list[float]]], list[float], list[float], list[float]]:
    try:
        A2 = [[float(x) for x in row] for row in A]
        B2 = [[[float(x) for x in row] for row in block] for block in B]
        C2 = [float(x) for x in C]
        D2 = [float(x) for x in D]
        E2 = [float(x) for x in E]
    except (TypeError, ValueError) as exc:
        raise ModelEvidenceError(f"cannot coerce matrices: {exc}") from exc
    try:
        validate_matrices(A2, B2, C2, D2, E2)
    except ValueError as exc:
        raise ModelEvidenceError(f"invalid matrices: {exc}") from exc
    return A2, B2, C2, D2, E2


def analyze_simplex(
    A: Sequence[Sequence[float]],
    B: Sequence[Sequence[Sequence[float]]],
    C: Sequence[float],
    D: Sequence[float],
    E: Sequence[float],
    *,
    gamma: float = DEFAULT_GAMMA,
    step: float = DEFAULT_SIMPLEX_STEP,
    tie_tolerance: float = DEFAULT_TIE_TOLERANCE,
) -> dict[str, Any]:
    """Evaluate the policy argmax and best-IG action over the belief simplex."""
    A2, B2, C2, D2, E2 = _validate_simplex_inputs(A, B, C, D, E)
    n_states = len(D2)
    n_actions = len(B2)
    if n_states == 3:
        points = simplex_grid(step)
        sampling_method = "uniform_simplex_grid_step_0.05"
    else:
        points = simplex_points(n_states, n_points=231)
        sampling_method = "deterministic_vertices_midpoints_uniform_dirichlet_231"
    optimal_counts = [0] * n_actions
    best_ig_counts = [0] * n_actions
    tie_points = 0
    best_ig_tie_points = 0
    for q in points:
        rows = decompose_efe(A2, B2, C2, q, gamma=float(gamma), E=E2)
        policy_probs = [float(row["policy_prob"]) for row in rows]
        optimal_action, is_policy_tie = _select_with_tie(policy_probs, tie_tolerance)
        optimal_counts[optimal_action] += 1
        if is_policy_tie:
            tie_points += 1
        info_gains = [float(row["info_gain"]) for row in rows]
        best_ig_action, is_ig_tie = _select_with_tie(info_gains, tie_tolerance)
        best_ig_counts[best_ig_action] += 1
        if is_ig_tie:
            best_ig_tie_points += 1
    grid_points = len(points)
    optimal_fractions = [count / grid_points for count in optimal_counts]
    best_ig_fractions = [count / grid_points for count in best_ig_counts]
    n_optimal_actions = sum(1 for count in optimal_counts if count > 0)
    n_best_ig_actions = sum(1 for count in best_ig_counts if count > 0)
    return {
        "grid_points": grid_points,
        "optimal_action_counts": optimal_counts,
        "optimal_action_fractions": optimal_fractions,
        "n_optimal_actions": n_optimal_actions,
        "simplex_action_entropy_normalized": _normalized_entropy(optimal_fractions),
        "best_ig_action_counts": best_ig_counts,
        "best_ig_action_fractions": best_ig_fractions,
        "n_best_ig_actions": n_best_ig_actions,
        "tie_points": tie_points,
        "best_ig_tie_points": best_ig_tie_points,
        "all_actions_ever_optimal": bool(n_optimal_actions == n_actions),
        "n_actions": n_actions,
        "n_states": n_states,
        "sampling_method": sampling_method,
        "tie_tolerance": float(tie_tolerance),
    }


def observed_rollout_facts(
    grid_stats: Mapping[str, Any],
    actions: Sequence[int],
) -> dict[str, Any]:
    """Compare seed-0 observed actions with grid-optimal and grid-best-IG sets."""
    action_list = [int(a) for a in actions]
    grid_counts = [int(x) for x in grid_stats["optimal_action_counts"]]
    n_actions = len(grid_counts)
    if any(a < 0 or a >= n_actions for a in action_list):
        raise ModelEvidenceError(f"observed actions must be in 0..{n_actions - 1}")
    observed_counts = [action_list.count(u) for u in range(n_actions)]
    observed_actions = [u for u in range(n_actions) if observed_counts[u] > 0]
    unused_actions = [u for u in range(n_actions) if observed_counts[u] == 0]
    grid_optimal_actions = [u for u in range(n_actions) if grid_counts[u] > 0]
    grid_never_optimal_actions = [u for u in range(n_actions) if grid_counts[u] == 0]
    never_optimal_on_grid_but_observed = [
        u for u in observed_actions if grid_counts[u] == 0
    ]
    never_observed_but_optimal_on_grid = [
        u for u in grid_optimal_actions if observed_counts[u] == 0
    ]
    observed_and_grid_optimal = [
        u for u in observed_actions if grid_counts[u] > 0
    ]
    grid_optimal_observed_fraction = (
        len(observed_and_grid_optimal) / len(grid_optimal_actions)
        if grid_optimal_actions
        else 0.0
    )
    observed_actions_grid_optimal_fraction = (
        len(observed_and_grid_optimal) / len(observed_actions) if observed_actions else 0.0
    )
    return {
        "observed_action_counts": observed_counts,
        "observed_distinct_actions": len(observed_actions),
        "observed_actions": observed_actions,
        "unused_actions": unused_actions,
        "grid_optimal_actions": grid_optimal_actions,
        "grid_never_optimal_actions": grid_never_optimal_actions,
        "never_optimal_on_grid_but_observed": never_optimal_on_grid_but_observed,
        "never_observed_but_optimal_on_grid": never_observed_but_optimal_on_grid,
        "observed_and_grid_optimal_actions": observed_and_grid_optimal,
        "observed_grid_optimal_count": len(observed_and_grid_optimal),
        "grid_optimal_observed_fraction": grid_optimal_observed_fraction,
        "observed_actions_grid_optimal_fraction": observed_actions_grid_optimal_fraction,
    }


# ---------------------------------------------------------------------------
# Evidence loading and state-contingency summary
# ---------------------------------------------------------------------------


def load_model_matrices(
    code: str,
    evidence_dir: Path,
) -> tuple[list[list[float]], list[list[list[float]]], list[float], list[float], list[float], float, list[int]]:
    """Load matrices, gamma, and observed actions for one model from evidence."""
    evidence_dir = Path(evidence_dir)
    extracted_path = evidence_dir / "models" / code / "extracted.json"
    simulation_path = evidence_dir / "models" / code / "simulation.json"
    extracted = _json_load(extracted_path)
    if extracted.get("status") != "success":
        raise ModelEvidenceError(f"{code}: extracted.json status is not success")
    data = extracted.get("data")
    if not isinstance(data, dict):
        raise ModelEvidenceError(f"{code}: extracted.json has no data object")
    A = _pick_matrix(data, "A_matrix", "A", code=code)
    B = _pick_matrix(data, "B_matrix", "B", code=code)
    C = _pick_matrix(data, "C_vector", "C", code=code)
    D = _pick_matrix(data, "D_vector", "D", code=code)
    E = _pick_matrix(data, "E_vector", "E", code=code)
    A2, B2, C2, D2, E2 = _validate_simplex_inputs(A, B, C, D, E)

    simulation = _json_load(simulation_path)
    if "success" in simulation and simulation.get("success") is not True:
        raise ModelEvidenceError(f"{code}: simulation.json success is not true")
    params = simulation.get("model_parameters")
    if not isinstance(params, dict):
        params = {}
    raw_gamma = params.get("gamma", DEFAULT_GAMMA)
    try:
        gamma = float(raw_gamma) if raw_gamma is not None else float(DEFAULT_GAMMA)
    except (TypeError, ValueError) as exc:
        raise ModelEvidenceError(f"{code}: invalid gamma {raw_gamma!r}") from exc
    raw_actions = simulation.get("actions")
    if not isinstance(raw_actions, list) or not raw_actions:
        raise ModelEvidenceError(f"{code}: simulation.json has no non-empty actions list")
    try:
        actions = [int(a) for a in raw_actions]
    except (TypeError, ValueError) as exc:
        raise ModelEvidenceError(f"{code}: invalid actions in simulation.json") from exc
    n_actions = len(B2)
    if any(a < 0 or a >= n_actions for a in actions):
        raise ModelEvidenceError(f"{code}: actions must be in 0..{n_actions - 1}")
    return A2, B2, C2, D2, E2, gamma, actions


def _histogram(values: Sequence[int], keys: Sequence[int]) -> dict[str, int]:
    out = {str(key): 0 for key in keys}
    for value in values:
        key = str(int(value))
        if key in out:
            out[key] += 1
    return out


def _action_keys(entries: Sequence[Mapping[str, Any]]) -> tuple[int, ...]:
    max_actions = 4
    for entry in entries:
        try:
            max_actions = max(max_actions, int(entry.get("n_actions", 3)))
        except (TypeError, ValueError):
            pass
    return tuple(range(1, max_actions + 1))


def _aggregate_models(models: Mapping[str, Mapping[str, Any]]) -> dict[str, Any]:
    entries = [models[code] for code in sorted(models)]
    akeys = _action_keys(entries)
    count_hist = _histogram([int(e["n_optimal_actions"]) for e in entries], akeys)
    best_ig_hist = _histogram([int(e["n_best_ig_actions"]) for e in entries], akeys)
    observed_distinct_hist = _histogram(
        [int(e["observed_distinct_actions"]) for e in entries], akeys
    )
    unused_hist = _histogram([len(e["unused_actions"]) for e in entries], (0,) + tuple(range(1, max(akeys) + 1)))
    models_single = sorted(
        code for code, e in models.items() if int(e["n_optimal_actions"]) < 2
    )
    unexercised: dict[str, list[int]] = {
        code: list(e["never_observed_but_optimal_on_grid"])
        for code, e in sorted(models.items())
        if e["never_observed_but_optimal_on_grid"]
    }
    grid_but_observed: dict[str, list[int]] = {
        code: list(e["never_optimal_on_grid_but_observed"])
        for code, e in sorted(models.items())
        if e["never_optimal_on_grid_but_observed"]
    }
    tie_models = sorted(code for code, e in models.items() if int(e["tie_points"]) > 0)
    return {
        "models": len(entries),
        "grid_points": int(entries[0]["grid_points"]) if entries else 0,
        "optimal_action_count_histogram": count_hist,
        "best_ig_action_count_histogram": best_ig_hist,
        "mean_n_optimal_actions": _mean([float(e["n_optimal_actions"]) for e in entries]),
        "mean_simplex_action_entropy_normalized": _mean(
            [float(e["simplex_action_entropy_normalized"]) for e in entries]
        ),
        "mean_n_best_ig_actions": _mean([float(e["n_best_ig_actions"]) for e in entries]),
        "mean_tie_points": _mean([float(e["tie_points"]) for e in entries]),
        "total_tie_points": sum(int(e["tie_points"]) for e in entries),
        "models_with_tie_points": tie_models,
        "models_with_effectively_single_optimal_action": models_single,
        "models_with_all_actions_ever_optimal": sorted(
            code for code, e in models.items() if e["all_actions_ever_optimal"]
        ),
        "models_unexercised_grid_optimal_actions": sorted(unexercised),
        "models_with_never_observed_grid_optimal_actions": sorted(unexercised),
        "unexercised_grid_optimal_actions_by_model": unexercised,
        "models_with_never_optimal_on_grid_but_observed": sorted(grid_but_observed),
        "never_optimal_on_grid_but_observed_by_model": grid_but_observed,
        "models_with_zero_grid_optimal_but_observed": sorted(grid_but_observed),
        "observed_distinct_actions_histogram": observed_distinct_hist,
        "observed_unused_actions_histogram": unused_hist,
        "mean_observed_distinct_actions": _mean(
            [float(e["observed_distinct_actions"]) for e in entries]
        ),
        "mean_observed_unused_actions": _mean(
            [float(len(e["unused_actions"])) for e in entries]
        ),
        "models_with_unused_actions": sorted(
            code for code, e in models.items() if e["unused_actions"]
        ),
        "models_with_all_observed_actions_grid_optimal": sorted(
            code
            for code, e in models.items()
            if not e["never_optimal_on_grid_but_observed"]
        ),
        "mean_grid_optimal_observed_fraction": _mean(
            [float(e["grid_optimal_observed_fraction"]) for e in entries]
        ),
        "mean_observed_actions_grid_optimal_fraction": _mean(
            [float(e["observed_actions_grid_optimal_fraction"]) for e in entries]
        ),
    }


def _group_summary(models: Mapping[str, Mapping[str, Any]], codes: Sequence[str]) -> dict[str, Any]:
    entries = [models[code] for code in codes]
    akeys = _action_keys(entries)
    return {
        "models": len(entries),
        "codes": list(codes),
        "optimal_action_count_histogram": _histogram(
            [int(e["n_optimal_actions"]) for e in entries], akeys
        ),
        "best_ig_action_count_histogram": _histogram(
            [int(e["n_best_ig_actions"]) for e in entries], akeys
        ),
        "mean_n_optimal_actions": _mean([float(e["n_optimal_actions"]) for e in entries]),
        "mean_simplex_action_entropy_normalized": _mean(
            [float(e["simplex_action_entropy_normalized"]) for e in entries]
        ),
        "mean_n_best_ig_actions": _mean([float(e["n_best_ig_actions"]) for e in entries]),
        "observed_distinct_actions_histogram": _histogram(
            [int(e["observed_distinct_actions"]) for e in entries], akeys
        ),
        "mean_observed_distinct_actions": _mean(
            [float(e["observed_distinct_actions"]) for e in entries]
        ),
        "mean_grid_optimal_observed_fraction": _mean(
            [float(e["grid_optimal_observed_fraction"]) for e in entries]
        ),
        "models_with_effectively_single_optimal_action": [
            e["code"] for e in entries if int(e["n_optimal_actions"]) < 2
        ],
        "models_unexercised_grid_optimal_actions": [
            e["code"] for e in entries if e["never_observed_but_optimal_on_grid"]
        ],
    }


def analyze_evidence(
    evidence_dir: Path | str,
    *,
    step: float = DEFAULT_SIMPLEX_STEP,
    codes: Sequence[str] | None = None,
    repo_root: Path = ROOT,
    generated_at: str | None = None,
) -> dict[str, Any]:
    """Compute the full state-contingency summary for the evidence directory."""
    evidence_dir = Path(evidence_dir)
    if not evidence_dir.is_absolute():
        evidence_dir = (repo_root / evidence_dir).resolve()
    ideas = select_ideas(list(codes) if codes else None, repo_root=repo_root)
    grid = simplex_grid(step)
    source_info = load_source_info(evidence_dir)
    active_summary_path = evidence_dir / "active_inference_summary.json"
    active_summary_sha = (
        _sha256_file(active_summary_path) if active_summary_path.is_file() else ""
    )
    active_summary = (
        _json_load(active_summary_path) if active_summary_path.is_file() else {}
    )
    active_models = active_summary.get("models") if isinstance(active_summary, dict) else None
    if not isinstance(active_models, dict):
        active_models = {}

    models: dict[str, Any] = {}
    section_order: list[str] = []
    section_codes: dict[str, list[str]] = {}
    section_parts: dict[str, int] = {}
    for idea in ideas:
        code = str(idea["code"])
        A, B, C, D, E, gamma, actions = load_model_matrices(code, evidence_dir)
        grid_stats = analyze_simplex(A, B, C, D, E, gamma=gamma, step=step)
        observed = observed_rollout_facts(grid_stats, actions)
        summary_entry = active_models.get(code)
        if isinstance(summary_entry, dict):
            summary_counts = summary_entry.get("action_counts")
            if isinstance(summary_counts, list) and [int(x) for x in summary_counts] != observed[
                "observed_action_counts"
            ]:
                raise ModelEvidenceError(
                    f"{code}: simulation.json actions disagree with "
                    "active_inference_summary.json action_counts"
                )
        section = str(idea.get("section") or "")
        part = int(idea.get("part") or 0)
        if section not in section_codes:
            section_order.append(section)
            section_codes[section] = []
            section_parts[section] = part
        section_codes[section].append(code)
        entry: dict[str, Any] = {
            "code": code,
            "section": section,
            "part": part,
            "gamma": float(gamma),
            "timesteps": len(actions),
        }
        entry.update(grid_stats)
        entry.update(observed)
        models[code] = entry

    aggregates = _aggregate_models(models)
    groups: dict[str, Any] = {}
    for section in section_order:
        group = _group_summary(models, section_codes[section])
        group["part"] = section_parts[section]
        # Keep deterministic key order with part first for readability.
        groups[section] = {
            "part": group.pop("part"),
            "codes": group.pop("codes"),
            **group,
        }

    try:
        evidence_label = str(evidence_dir.relative_to(repo_root))
    except ValueError:
        evidence_label = str(evidence_dir)

    return {
        "schema_version": SCHEMA_VERSION,
        "generated_at": generated_at or utc_now(),
        "source": {
            "gnn_version": source_info.get("gnn_version", ""),
            "gnn_commit": source_info.get("gnn_commit", ""),
            "pymdp_version": source_info.get("pymdp_version", ""),
            "evidence_summary_sha256": source_info.get("evidence_summary_sha256", ""),
            "evidence_generated_at": source_info.get("evidence_generated_at", ""),
            "active_inference_summary_sha256": active_summary_sha,
            "gamma_default": DEFAULT_GAMMA,
            "simplex_step": float(step),
            "grid_points": len(grid),
            "evidence_dir": evidence_label,
            "model_evidence": "models/{code}/extracted.json + models/{code}/simulation.json",
            "active_inference_summary": "active_inference_summary.json",
            "baseline_v1_summary": "baseline_v1_active_inference.json",
        },
        "thresholds_or_definitions": {
            "simplex_step": float(step),
            "grid_points": len(grid),
            "gamma_default": DEFAULT_GAMMA,
            "tie_tolerance": DEFAULT_TIE_TOLERANCE,
            "tie_rule": (
                "Actions within tie_tolerance of the maximum value are treated as tied; "
                "the lowest action index wins deterministically. tie_points counts grid "
                "beliefs where more than one action's policy probability is within "
                "tie_tolerance of the maximum."
            ),
            "best_ig_tie_rule": (
                "Same deterministic lowest-index rule applied to info_gain; "
                "best_ig_tie_points counts grid beliefs with more than one IG within "
                "tie_tolerance of the maximum."
            ),
            "optimal_action_rule": (
                "argmax policy_prob from decompose_efe with gamma from simulation.json "
                "(default 16) and E from extracted.json"
            ),
            "best_ig_action_rule": "argmax info_gain from decompose_efe at each grid belief",
            "entropy_definition": (
                "simplex_action_entropy_normalized = Shannon entropy of optimal-action "
                "frequencies divided by log(3); 0 for a single action, 1 for uniform"
            ),
            "faithful_observation_definition": (
                "observed_actions, unused_actions, never_optimal_on_grid_but_observed, and "
                "never_observed_but_optimal_on_grid compare seed-0 simulation actions with "
                "the set of actions optimal somewhere on the belief grid"
            ),
            "diagnostic_not_gate": (
                "Grid-optimal action counts are a post-hoc diagnostic of belief-contingent "
                "choice over the simplex; they are not part of the four recorded gates."
            ),
        },
        "models": models,
        "aggregates": aggregates,
        "groups": groups,
    }


# ---------------------------------------------------------------------------
# Scale-free payoff metrics and v1 baseline comparison
# ---------------------------------------------------------------------------


def parse_model_c_vector(text: str, *, code: str | None = None) -> list[float]:
    """Parse a GNN model file's C vector with the pure-Python interop parser."""
    try:
        model = parse_model_text(text, code=code)
    except ModelParseError as exc:
        raise StateContingencyError(f"cannot parse model file: {exc}") from exc
    return [float(x) for x in model.C]


def extract_v1_c_vectors_from_git(
    git_ref: str,
    *,
    repo_root: Path = ROOT,
    codes: Sequence[str] | None = None,
    git_bin: str = "git",
) -> dict[str, Any]:
    """Extract v1 C vectors from ``model.gnn.md`` files at ``git_ref``.

    Returns ``{"git_ref": full_sha, "c_vectors": {code: [c0, c1, c2]}}``.
    """
    repo_root = Path(repo_root)
    try:
        resolved = subprocess.run(
            [git_bin, "-C", str(repo_root), "rev-parse", "--verify", f"{git_ref}^{{commit}}"],
            check=True,
            capture_output=True,
            text=True,
        )
    except FileNotFoundError as exc:
        raise GitExtractionError(
            "git executable not found; cannot extract v1 C vectors from history. "
            "Provide --v1-c-fallback with a committed normalized_metrics_summary.json."
        ) from exc
    except subprocess.CalledProcessError as exc:
        raise GitExtractionError(
            f"cannot resolve v1 models git ref {git_ref!r}: {exc.stderr.strip()}. "
            "Provide --v1-c-fallback with a committed normalized_metrics_summary.json."
        ) from exc
    full_sha = resolved.stdout.strip()
    if not full_sha:
        raise GitExtractionError(f"git rev-parse returned no commit for {git_ref!r}")

    try:
        tree = subprocess.run(
            [git_bin, "-C", str(repo_root), "ls-tree", "-r", "--name-only", full_sha, "ideas"],
            check=True,
            capture_output=True,
            text=True,
        )
    except subprocess.CalledProcessError as exc:
        raise GitExtractionError(
            f"cannot list ideas tree at {full_sha}: {exc.stderr.strip()}"
        ) from exc
    paths_by_code: dict[str, str] = {}
    for line in tree.stdout.splitlines():
        parts = line.strip().split("/")
        if len(parts) == 3 and parts[0] == "ideas" and parts[2] == "model.gnn.md":
            code = parts[1].split("_", 1)[0]
            if len(code) == 3 and code.startswith("M") and code[1:].isdigit():
                paths_by_code[code] = line.strip()

    ideas = select_ideas(list(codes) if codes else None, repo_root=repo_root)
    c_vectors: dict[str, list[float]] = {}
    for idea in ideas:
        code = str(idea["code"])
        path = paths_by_code.get(code)
        if path is None:
            raise GitExtractionError(
                f"{code}: no ideas/{code}_*/model.gnn.md found at {full_sha}"
            )
        try:
            shown = subprocess.run(
                [git_bin, "-C", str(repo_root), "show", f"{full_sha}:{path}"],
                check=True,
                capture_output=True,
                text=True,
            )
        except subprocess.CalledProcessError as exc:
            raise GitExtractionError(
                f"{code}: git show {full_sha}:{path} failed: {exc.stderr.strip()}"
            ) from exc
        c_vectors[code] = parse_model_c_vector(shown.stdout, code=code)
    return {"git_ref": full_sha, "c_vectors": c_vectors}


def normalize_entry(
    *,
    code: str,
    preference_gain_raw: float,
    chosen_eu_raw: float,
    c_vector: Sequence[float] | None = None,
    c_min: float | None = None,
    c_max: float | None = None,
    c_mean: float | None = None,
) -> dict[str, Any]:
    """Compute scale-free preference-gain and chosen-EU quantile metrics."""
    if c_vector is not None:
        values = [float(x) for x in c_vector]
        if not values:
            raise StateContingencyError(f"{code}: empty C vector")
        lo = min(values)
        hi = max(values)
        mean = math.fsum(values) / len(values)
    else:
        if c_min is None or c_max is None:
            raise StateContingencyError(
                f"{code}: provide either c_vector or both c_min and c_max"
            )
        lo = float(c_min)
        hi = float(c_max)
        mean = float(c_mean) if c_mean is not None else None
    c_range = hi - lo
    if not math.isfinite(c_range) or c_range <= 0.0:
        raise StateContingencyError(
            f"{code}: C_range must be positive, got {c_range} (C_min={lo}, C_max={hi})"
        )
    pg_raw = float(preference_gain_raw)
    eu_raw = float(chosen_eu_raw)
    return {
        "c_min": lo,
        "c_max": hi,
        "c_range": c_range,
        "c_mean": mean,
        "preference_gain_raw": pg_raw,
        "preference_gain_normalized": pg_raw / c_range,
        "chosen_eu_raw": eu_raw,
        "chosen_eu_quantile": (eu_raw - lo) / c_range,
    }


def load_v1_fallback_mapping(
    path: Path | str,
) -> tuple[dict[str, dict[str, float | None]], str]:
    """Read the committed fallback v1 C-range mapping from a normalized summary."""
    data = _json_load(Path(path))
    mapping = data.get("v1_c_ranges_fallback")
    if not isinstance(mapping, dict):
        derived: dict[str, dict[str, float | None]] = {}
        models = data.get("models")
        if isinstance(models, dict):
            for code, entry in models.items():
                if not isinstance(entry, dict):
                    continue
                v1 = entry.get("v1")
                if isinstance(v1, dict) and isinstance(v1.get("c_range"), (int, float)):
                    derived[str(code)] = {
                        "c_min": v1.get("c_min"),
                        "c_max": v1.get("c_max"),
                        "c_range": v1.get("c_range"),
                        "c_mean": v1.get("c_mean"),
                    }
        mapping = derived
    if not isinstance(mapping, dict) or not mapping:
        raise StateContingencyError(
            f"{path}: no v1_c_ranges_fallback mapping or per-model v1 ranges found"
        )
    cleaned: dict[str, dict[str, float | None]] = {}
    for code, entry in mapping.items():
        if not isinstance(entry, dict):
            raise StateContingencyError(f"{path}: fallback entry for {code} is not an object")
        try:
            lo = float(entry["c_min"])
            hi = float(entry["c_max"])
            rng = float(entry.get("c_range", hi - lo))
        except (KeyError, TypeError, ValueError) as exc:
            raise StateContingencyError(
                f"{path}: invalid fallback C bounds for {code}: {exc}"
            ) from exc
        if rng <= 0.0 or abs(rng - (hi - lo)) > 1e-9:
            raise StateContingencyError(
                f"{path}: fallback C range for {code} is inconsistent with c_min/c_max"
            )
        mean_val = entry.get("c_mean")
        cleaned[str(code)] = {
            "c_min": lo,
            "c_max": hi,
            "c_range": rng,
            "c_mean": float(mean_val) if isinstance(mean_val, (int, float)) else None,
        }
    source = data.get("source")
    ref = ""
    if isinstance(source, dict):
        ref = str(source.get("v1_models_git_ref") or "")
    return cleaned, ref


def _pearson(xs: Sequence[float], ys: Sequence[float]) -> float | None:
    n = len(xs)
    if n < 2 or len(ys) != n:
        return None
    mx = _mean(xs)
    my = _mean(ys)
    cov = math.fsum((float(x) - mx) * (float(y) - my) for x, y in zip(xs, ys, strict=True))
    vx = math.fsum((float(x) - mx) ** 2 for x in xs)
    vy = math.fsum((float(y) - my) ** 2 for y in ys)
    if vx <= 1e-30 or vy <= 1e-30:
        return None
    return cov / math.sqrt(vx * vy)


def paired_metric_block(
    baseline: Sequence[float],
    refined: Sequence[float],
    *,
    resamples: int = DEFAULT_BOOTSTRAP_RESAMPLES,
    rng_seed: int = DEFAULT_BOOTSTRAP_SEED,
) -> dict[str, Any]:
    """Descriptive paired statistics (refined - baseline) with sign aliases."""
    stats = paired_statistics(
        [float(v) for v in baseline],
        [float(v) for v in refined],
        resamples=int(resamples),
        rng_seed=int(rng_seed),
    )
    stats["n_up"] = stats["n_positive"]
    stats["n_tie"] = stats["n_zero"]
    stats["n_down"] = stats["n_negative"]
    stats["resamples"] = int(resamples)
    stats["rng_seed"] = int(rng_seed)
    return stats


def _load_v2_metric_entry(
    evidence_dir: Path,
    code: str,
    summary_metrics: Mapping[str, Any],
) -> dict[str, Any]:
    extracted = _json_load(evidence_dir / "models" / code / "extracted.json")
    if extracted.get("status") != "success":
        raise ModelEvidenceError(f"{code}: extracted.json status is not success")
    data = extracted.get("data")
    if not isinstance(data, dict):
        raise ModelEvidenceError(f"{code}: extracted.json has no data object")
    c_vector = _pick_matrix(data, "C_vector", "C", code=code)
    entry = summary_metrics.get(code)
    if not isinstance(entry, dict):
        raise MissingEvidenceError(f"{code}: missing from active_inference_summary.json")
    pg_raw = entry.get("preference_gain")
    eu_raw = entry.get("mean_chosen_expected_utility")
    if pg_raw is None or eu_raw is None:
        raise MissingEvidenceError(
            f"{code}: active_inference_summary.json lacks preference_gain or "
            "mean_chosen_expected_utility"
        )
    return normalize_entry(
        code=code,
        c_vector=[float(x) for x in c_vector],
        preference_gain_raw=float(pg_raw),
        chosen_eu_raw=float(eu_raw),
    )


def build_normalized_metrics(
    evidence_dir: Path | str,
    *,
    git_ref: str = DEFAULT_MODELS_GIT_REF,
    repo_root: Path = ROOT,
    codes: Sequence[str] | None = None,
    generated_at: str | None = None,
    resamples: int = DEFAULT_BOOTSTRAP_RESAMPLES,
    rng_seed: int = DEFAULT_BOOTSTRAP_SEED,
    v1_fallback_path: Path | str | None = None,
    baseline_summary: Mapping[str, Any] | None = None,
    refined_summary: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Build the scale-free metrics summary and paired v2-v1 comparison."""
    evidence_dir = Path(evidence_dir)
    if not evidence_dir.is_absolute():
        evidence_dir = (repo_root / evidence_dir).resolve()
    ideas = select_ideas(list(codes) if codes else None, repo_root=repo_root)
    selected_codes = [str(idea["code"]) for idea in ideas]

    baseline_path = evidence_dir / "baseline_v1_active_inference.json"
    refined_path = evidence_dir / "active_inference_summary.json"
    baseline_data = dict(baseline_summary) if baseline_summary is not None else _json_load(baseline_path)
    refined_data = dict(refined_summary) if refined_summary is not None else _json_load(refined_path)
    baseline_models = baseline_data.get("models")
    refined_models = refined_data.get("models")
    if not isinstance(baseline_models, dict):
        raise MissingEvidenceError(f"{baseline_path}: no models object")
    if not isinstance(refined_models, dict):
        raise MissingEvidenceError(f"{refined_path}: no models object")

    v1_c_source = "git_show_idea_model_C_vector"
    fallback_used = False
    fallback_reason: str | None = None
    v1_vectors: dict[str, list[float]] = {}
    v1_fallback: dict[str, dict[str, float | None]] = {}
    resolved_git_ref = ""
    try:
        git_result = extract_v1_c_vectors_from_git(
            git_ref, repo_root=repo_root, codes=selected_codes
        )
        resolved_git_ref = str(git_result["git_ref"])
        v1_vectors = dict(git_result["c_vectors"])
    except GitExtractionError as exc:
        if v1_fallback_path is None:
            raise
        fallback_used = True
        fallback_reason = str(exc)
        v1_fallback, fallback_ref = load_v1_fallback_mapping(v1_fallback_path)
        resolved_git_ref = fallback_ref or git_ref
        v1_c_source = "fallback_committed_mapping"
        missing = [code for code in selected_codes if code not in v1_fallback]
        if missing:
            raise GitExtractionError(
                f"v1 fallback mapping {v1_fallback_path} is missing codes: {', '.join(missing)}"
            ) from exc

    models_out: dict[str, Any] = {}
    for code in selected_codes:
        v1_entry = baseline_models.get(code)
        v2_entry = refined_models.get(code)
        if not isinstance(v1_entry, dict):
            raise MissingEvidenceError(f"{code}: missing from baseline_v1_active_inference.json")
        if not isinstance(v2_entry, dict):
            raise MissingEvidenceError(f"{code}: missing from active_inference_summary.json")
        v1_pg = v1_entry.get("preference_gain")
        v1_eu = v1_entry.get("mean_chosen_expected_utility")
        if v1_pg is None or v1_eu is None:
            raise MissingEvidenceError(
                f"{code}: baseline_v1_active_inference.json lacks preference_gain or "
                "mean_chosen_expected_utility"
            )
        if fallback_used:
            bounds = v1_fallback[code]
            v1_norm = normalize_entry(
                code=code,
                preference_gain_raw=float(v1_pg),
                chosen_eu_raw=float(v1_eu),
                c_min=bounds["c_min"],
                c_max=bounds["c_max"],
                c_mean=bounds.get("c_mean"),
            )
        else:
            v1_norm = normalize_entry(
                code=code,
                c_vector=v1_vectors[code],
                preference_gain_raw=float(v1_pg),
                chosen_eu_raw=float(v1_eu),
            )
        v2_norm = _load_v2_metric_entry(evidence_dir, code, refined_models)
        models_out[code] = {"v1": v1_norm, "v2": v2_norm}

    paired: dict[str, Any] = {}
    for key, field in PAIRED_METRICS:
        baseline_values = [float(models_out[code]["v1"][field]) for code in selected_codes]
        refined_values = [float(models_out[code]["v2"][field]) for code in selected_codes]
        block = paired_metric_block(
            baseline_values, refined_values, resamples=resamples, rng_seed=rng_seed
        )
        block["field"] = field
        paired[key] = block

    v1_r = [float(models_out[code]["v1"]["c_range"]) for code in selected_codes]
    v2_r = [float(models_out[code]["v2"]["c_range"]) for code in selected_codes]
    v1_n = [float(models_out[code]["v1"]["preference_gain_normalized"]) for code in selected_codes]
    v2_n = [float(models_out[code]["v2"]["preference_gain_normalized"]) for code in selected_codes]
    v1_raw_pg = [float(models_out[code]["v1"]["preference_gain_raw"]) for code in selected_codes]
    v2_raw_pg = [float(models_out[code]["v2"]["preference_gain_raw"]) for code in selected_codes]
    raw_drop = _mean(v2_raw_pg) - _mean(v1_raw_pg)
    counterfactual = _mean([r1 * n2 for r1, n2 in zip(v1_r, v2_n, strict=True)])
    within_term = _mean(
        [r1 * (n2 - n1) for r1, n1, n2 in zip(v1_r, v1_n, v2_n, strict=True)]
    )
    scale_term = _mean(
        [(r2 - r1) * n2 for r1, r2, n2 in zip(v1_r, v2_r, v2_n, strict=True)]
    )
    alternative_scale_term = _mean(
        [(r2 - r1) * n1 for r1, r2, n1 in zip(v1_r, v2_r, v1_n, strict=True)]
    )
    alternative_within_term = _mean(
        [r2 * (n2 - n1) for r1, r2, n1, n2 in zip(v1_r, v2_r, v1_n, v2_n, strict=True)]
    )
    shapley_scale_term = 0.5 * (scale_term + alternative_scale_term)
    scale_compression_forgone = _mean(
        [(r1 - r2) * n2 for r1, r2, n2 in zip(v1_r, v2_r, v2_n, strict=True)]
    )
    delta_pg = [v2 - v1 for v1, v2 in zip(v1_raw_pg, v2_raw_pg, strict=True)]
    delta_r = [v2 - v1 for v1, v2 in zip(v1_r, v2_r, strict=True)]
    decomposition = {
        "definition": (
            "Let raw preference gain PG = C_range * PG_norm. raw_drop = mean(PG_v2 - PG_v1); "
            "counterfactual = mean(C_range_v1 * PG_norm_v2); "
            "within_model_normalized_contribution = mean(C_range_v1 * (PG_norm_v2 - PG_norm_v1)); "
            "c_scale_contribution = mean((C_range_v2 - C_range_v1) * PG_norm_v2). "
            "The two contributions sum to raw_drop. The alternative decomposition evaluates "
            "the same two terms at the other ordering: c_scale_alt = mean((C_range_v2 - "
            "C_range_v1) * PG_norm_v1), within_alt = mean(C_range_v2 * (PG_norm_v2 - "
            "PG_norm_v1)); the Shapley split averages the two orderings."
        ),
        "raw_preference_gain_mean_v1": _mean(v1_raw_pg),
        "raw_preference_gain_mean_v2": _mean(v2_raw_pg),
        "raw_preference_gain_drop": raw_drop,
        "counterfactual_v2_pg_norm_at_v1_c_range": counterfactual,
        "within_model_normalized_contribution_at_v1_scale": within_term,
        "c_scale_contribution_at_v2_normalized_pg": scale_term,
        "within_model_normalized_share": (within_term / raw_drop) if abs(raw_drop) > 1e-15 else None,
        "c_scale_share": (scale_term / raw_drop) if abs(raw_drop) > 1e-15 else None,
        "alternative_c_scale_contribution_at_v1_normalized_pg": alternative_scale_term,
        "alternative_within_model_normalized_contribution_at_v2_scale": alternative_within_term,
        "shapley_c_scale_contribution": shapley_scale_term,
        "shapley_c_scale_share": (shapley_scale_term / raw_drop)
        if abs(raw_drop) > 1e-15
        else None,
        "c_scale_compression_forgone_raw_pg": scale_compression_forgone,
        "formula_c_scale_magnitude_mean_r1_minus_r2_times_pg_norm_v2": _mean(
            [(r1 - r2) * n2 for r1, r2, n2 in zip(v1_r, v2_r, v2_n, strict=True)]
        ),
        "correlation_delta_pg_raw_vs_delta_c_range": _pearson(delta_pg, delta_r),
        "attribution_note": (
            "The counterfactual holds v2's normalized preference gain at v1's C range. "
            "The change from v1 raw mean to this counterfactual is the within-model "
            "normalized (behavioral) component; the change from counterfactual to v2 "
            "raw mean is the C-scale component. The two components sum to raw_drop; "
            "the alternative ordering and Shapley split bracket the attribution."
        ),
    }

    v1_fallback_out = {
        code: {
            "c_min": models_out[code]["v1"]["c_min"],
            "c_max": models_out[code]["v1"]["c_max"],
            "c_range": models_out[code]["v1"]["c_range"],
            "c_mean": models_out[code]["v1"]["c_mean"],
        }
        for code in selected_codes
    }

    try:
        evidence_label = str(evidence_dir.relative_to(repo_root))
    except ValueError:
        evidence_label = str(evidence_dir)

    source_block: dict[str, Any] = {
        "baseline_label": str(baseline_data.get("label") or BASELINE_LABEL),
        "refined_label": str(refined_data.get("label") or REFINED_LABEL),
        "v1_models_git_ref": resolved_git_ref,
        "v1_models_git_ref_requested": git_ref,
        "v1_c_source": v1_c_source,
        "v1_c_fallback_used": fallback_used,
        "v2_c_source": "evidence/models/{code}/extracted.json:data.C_vector",
        "c_range_source": "per-model max(C) - min(C) in each version",
        "metrics_source_v1": "evidence/baseline_v1_active_inference.json",
        "metrics_source_v2": "evidence/active_inference_summary.json",
        "evidence_dir": evidence_label,
        "baseline_summary_sha256": _sha256_file(baseline_path)
        if baseline_path.is_file()
        else "",
        "refined_summary_sha256": _sha256_file(refined_path)
        if refined_path.is_file()
        else "",
        "bootstrap_resamples": int(resamples),
        "bootstrap_rng_seed": int(rng_seed),
    }
    if fallback_reason is not None:
        source_block["v1_c_fallback_reason"] = fallback_reason

    return {
        "schema_version": SCHEMA_VERSION,
        "generated_at": generated_at or utc_now(),
        "source": source_block,
        "models": models_out,
        "paired": paired,
        "decomposition": decomposition,
        "v1_c_ranges_fallback": v1_fallback_out,
        "notes": list(NORMALIZED_NOTES),
    }


# ---------------------------------------------------------------------------
# JSON writing and deterministic comparison
# ---------------------------------------------------------------------------


def write_summary(data: Mapping[str, Any], path: Path | str) -> None:
    write_json(dict(data), Path(path))


def compare_documents(
    actual: Any,
    expected: Any,
    *,
    ignore_keys: frozenset[str] = frozenset({"generated_at"}),
    float_tol: float = 1e-12,
    path: str = "$",
) -> list[str]:
    """Return a list of human-readable mismatches between two JSON documents."""
    mismatches: list[str] = []
    if isinstance(actual, dict) and isinstance(expected, dict):
        keys = (set(actual) | set(expected)) - set(ignore_keys)
        for key in sorted(keys):
            sub = f"{path}.{key}"
            if key not in actual:
                mismatches.append(f"{sub}: missing in actual")
            elif key not in expected:
                mismatches.append(f"{sub}: missing in expected")
            else:
                mismatches.extend(
                    compare_documents(
                        actual[key],
                        expected[key],
                        ignore_keys=ignore_keys,
                        float_tol=float_tol,
                        path=sub,
                    )
                )
        return mismatches
    if isinstance(actual, list) and isinstance(expected, list):
        if len(actual) != len(expected):
            mismatches.append(f"{path}: list length {len(actual)} != {len(expected)}")
            return mismatches
        for idx, (a, e) in enumerate(zip(actual, expected, strict=True)):
            mismatches.extend(
                compare_documents(
                    a,
                    e,
                    ignore_keys=ignore_keys,
                    float_tol=float_tol,
                    path=f"{path}[{idx}]",
                )
            )
        return mismatches
    if isinstance(actual, bool) or isinstance(expected, bool):
        if actual is not expected:
            mismatches.append(f"{path}: {actual!r} != {expected!r}")
        return mismatches
    if isinstance(actual, (int, float)) and isinstance(expected, (int, float)):
        if not math.isclose(float(actual), float(expected), rel_tol=float_tol, abs_tol=float_tol):
            mismatches.append(f"{path}: {actual!r} != {expected!r}")
        return mismatches
    if actual != expected:
        mismatches.append(f"{path}: {actual!r} != {expected!r}")
    return mismatches


__all__ = [
    "AnalysisError",
    "BASELINE_LABEL",
    "DEFAULT_BOOTSTRAP_RESAMPLES",
    "DEFAULT_BOOTSTRAP_SEED",
    "DEFAULT_GAMMA",
    "DEFAULT_MODELS_GIT_REF",
    "DEFAULT_SIMPLEX_STEP",
    "DEFAULT_TIE_TOLERANCE",
    "GitExtractionError",
    "MissingEvidenceError",
    "ModelEvidenceError",
    "REFINED_LABEL",
    "SCHEMA_VERSION",
    "StateContingencyError",
    "analyze_evidence",
    "analyze_simplex",
    "build_normalized_metrics",
    "compare_documents",
    "extract_v1_c_vectors_from_git",
    "load_model_matrices",
    "load_v1_fallback_mapping",
    "normalize_entry",
    "observed_rollout_facts",
    "paired_metric_block",
    "parse_model_c_vector",
    "simplex_grid",
    "utc_now",
    "write_summary",
]
