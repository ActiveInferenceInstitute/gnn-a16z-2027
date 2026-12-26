"""Robustness, sensitivity, and paired-effect analysis for the v3 release.

This module answers three questions about the v2 Active Inference results
without changing any model, matrix, or committed evidence:

1. **Multi-seed robustness.** Re-run every refined model through the live GNN
   parser and the real PyMDP simulator for seeds ``0..4`` (the same in-process
   route and ``model_parameters.random_seed`` override used by
   :mod:`gnn_a16z_2027.active_inference`), then report per-model and corpus
   gate stability. Seed 0 is compared field-by-field against the committed
   official evidence.
2. **One-factor parameter sensitivity.** At seed 0, perturb one ingredient of
   the parsed spec at a time (``C`` salience, ``A``/``B``/``D`` uniform mixing,
   ``gamma``) and re-run the same rollout and diagnostics.
3. **Paired baseline-vs-refined effects.** Pair the frozen v1 baseline summary
   with the v2 refined summary by model code and report descriptive paired
   differences, bootstrap percentile intervals, sign counts, and gate
   transitions.

Everything here is diagnostic of illustrative categorical POMDPs (classic or factored) under
hand-authored priors. The perturbations are selected one-factor checks, not a
full uncertainty analysis, and the paired intervals are bootstrap summaries of
this fixed 46-model corpus, not population inference.

The pure layers (perturbations, aggregation, paired statistics) are importable
without the GNN package; only :func:`load_spec`, :func:`run_spec_simulation`,
and the orchestration entry point touch ``gnn``/``pymdp``.
"""

from __future__ import annotations

import copy
import hashlib
import importlib.metadata
import json
import math
import random
import shutil
import statistics
import subprocess
import tempfile
import time
from collections.abc import Callable, Sequence
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from .active_analysis import (
    CHECK_KEYS,
    COMPACT_METRIC_KEYS,
    THRESHOLDS,
    compact_metrics,
    select_ideas,
)
from .active_inference import compute_metrics, validate_matrices
from .paths import EVIDENCE_DIR, model_path, write_json

SCHEMA_VERSION = "1.0"

DEFAULT_SEEDS: tuple[int, ...] = (0, 1, 2, 3, 4)
DEFAULT_MODES: tuple[str, ...] = ("paired", "multiseed", "sensitivity")
DEFAULT_BOOTSTRAP_RESAMPLES = 10_000
DEFAULT_BOOTSTRAP_SEED = 20261224
SEED0_TOLERANCE = 1e-5
FRAGILE_MODELS_LIMIT = 12

BASELINE_CONDITION = "baseline"

#: Exact one-factor perturbation design. ``kind`` selects the transform and
#: ``value`` its scalar parameter.
CONDITION_SPECS: dict[str, dict[str, Any]] = {
    "c_scale_0.5": {"kind": "c_scale", "value": 0.5},
    "c_scale_1.5": {"kind": "c_scale", "value": 1.5},
    "b_mix_uniform_0.2": {"kind": "b_mix", "value": 0.2},
    "a_mix_uniform_0.2": {"kind": "a_mix", "value": 0.2},
    "d_mix_uniform_0.3": {"kind": "d_mix", "value": 0.3},
    "gamma_8": {"kind": "gamma", "value": 8.0},
    "gamma_32": {"kind": "gamma", "value": 32.0},
}

CONDITIONS: tuple[str, ...] = tuple(CONDITION_SPECS)
ALL_CONDITIONS: tuple[str, ...] = (BASELINE_CONDITION, *CONDITIONS)

#: Numeric compact metrics carried through aggregation (traces excluded).
NUMERIC_METRIC_KEYS: tuple[str, ...] = (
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
)

#: Metrics for which per-condition deltas against baseline are reported.
DELTA_METRIC_KEYS: tuple[str, ...] = (
    "distinct_actions",
    "action_entropy_normalized",
    "max_action_share",
    "preference_gain",
    "mean_chosen_expected_utility",
    "mean_chosen_info_gain",
    "mean_chosen_neg_efe",
    "policy_entropy_normalized_mean",
    "max_policy_prob_mean",
    "belief_entropy_reduction",
)

#: Paired baseline/refined metrics: (output name, summary field, kind).
PAIRED_METRICS: tuple[tuple[str, str, str], ...] = (
    ("gate_pass", "thresholds_passed", "binary"),
    ("distinct_actions", "distinct_actions", "count"),
    ("action_entropy_normalized", "action_entropy_normalized", "continuous"),
    ("max_action_share", "max_action_share", "continuous"),
    ("preference_gain", "preference_gain", "continuous"),
    ("mean_chosen_expected_utility", "mean_chosen_expected_utility", "continuous"),
    ("mean_chosen_info_gain", "mean_chosen_info_gain", "continuous"),
    ("mean_chosen_neg_efe", "mean_chosen_neg_efe", "continuous"),
    ("belief_entropy_reduction", "belief_entropy_reduction", "continuous"),
    ("policy_entropy_normalized_mean", "policy_entropy_normalized_mean", "continuous"),
)

PAIRED_CAVEATS: tuple[str, ...] = (
    "Exploratory and descriptive: no pre-registration and no confirmatory test.",
    "Quality thresholds were defined during the v2 refinement, after seeing v1 behaviour.",
    "n=46 is the fixed corpus, not a random sample of ideas; bootstrap intervals summarize "
    "resampling variability of this corpus only and are not population confidence intervals.",
    "Models are compared on outcomes that motivated the refinement, so effects are expected "
    "and should not be read as independent evidence about the source essays.",
    "McNemar/binomial p-values are included for completeness and labelled exploratory.",
)

SENSITIVITY_NOTE = (
    "Selected one-factor perturbations of illustrative prior matrices at seed 0: C salience "
    "scaled, A/B/D mixed with a uniform distribution, and gamma overridden. Each condition "
    "changes one ingredient only. This is a fragility screen, not a full uncertainty analysis, "
    "posterior predictive check, or empirical calibration."
)


class RobustnessError(RuntimeError):
    """Base error for the robustness analysis."""


class MissingEvidenceError(RobustnessError):
    """Raised when a required committed evidence file is absent or malformed."""


class MissingModelError(RobustnessError):
    """Raised when a selected model file is absent or fails to parse."""


class MatrixValidationError(RobustnessError):
    """Raised when a perturbation produces matrices that fail validation."""


class SimulationError(RobustnessError):
    """Raised when the PyMDP rollout or its diagnostics fail."""


class UnknownConditionError(ValueError):
    """Raised for an unknown perturbation condition name."""


# ---------------------------------------------------------------------------
# Small numeric helpers
# ---------------------------------------------------------------------------


def _mean(values: Sequence[float]) -> float:
    return math.fsum(values) / len(values) if values else 0.0


def _pstdev(values: Sequence[float]) -> float:
    return statistics.pstdev(values) if len(values) > 1 else 0.0


def _sample_sd(values: Sequence[float]) -> float:
    return statistics.stdev(values) if len(values) > 1 else 0.0


def _quantile(sorted_values: Sequence[float], q: float) -> float:
    if not sorted_values:
        raise ValueError("cannot take a quantile of an empty sequence")
    if len(sorted_values) == 1:
        return float(sorted_values[0])
    position = (len(sorted_values) - 1) * q
    lower = math.floor(position)
    upper = math.ceil(position)
    fraction = position - lower
    return float(sorted_values[lower]) * (1.0 - fraction) + float(sorted_values[upper]) * fraction


def _distinct_histogram(metrics: Sequence[dict[str, Any]]) -> dict[str, int]:
    max_actions = 4
    for metric in metrics:
        try:
            max_actions = max(max_actions, int(metric.get("num_actions", 3)))
        except (TypeError, ValueError):
            pass
    counts = {str(i): 0 for i in range(1, max_actions + 1)}
    for metric in metrics:
        value = int(metric.get("distinct_actions", 0))
        key = str(value)
        if key not in counts:
            counts[key] = 0
        counts[key] += 1
    return counts


def _checks_failed(metrics: Sequence[dict[str, Any]]) -> dict[str, int]:
    failed: dict[str, int] = {}
    for key in CHECK_KEYS:
        failed[key] = sum(
            1 for metric in metrics if not bool((metric.get("checks") or {}).get(key, False))
        )
    return failed


def _summary_from_metrics(metrics: Sequence[dict[str, Any]]) -> dict[str, Any]:
    """Aggregate a list of compact metric dicts into counts plus mean/std/min/max."""
    items = [
        metric
        for metric in metrics
        if isinstance(metric, dict) and "checks" in metric and "error" not in metric
    ]
    total = len(items)
    passed = sum(1 for metric in items if metric.get("thresholds_passed"))
    summary: dict[str, Any] = {
        "models": total,
        "thresholds_passed": passed,
        "pass_rate": (passed / total) if total else 0.0,
        "distinct_actions_histogram": _distinct_histogram(items),
        "checks_failed": _checks_failed(items),
        "failing_codes": sorted(
            str(metric.get("code"))
            for metric in items
            if not metric.get("thresholds_passed")
        ),
    }
    summary.update(summarize_metrics(items))
    return summary


def summarize_metrics(metrics: Sequence[dict[str, Any]]) -> dict[str, dict[str, float]]:
    """Mean, population SD, min, and max of each numeric compact metric."""
    out: dict[str, dict[str, float]] = {"mean": {}, "std": {}, "min": {}, "max": {}}
    for key in NUMERIC_METRIC_KEYS:
        values: list[float] = []
        for metric in metrics:
            value = metric.get(key)
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                continue
            values.append(float(value))
        if not values:
            continue
        out["mean"][key] = _mean(values)
        out["std"][key] = _pstdev(values)
        out["min"][key] = min(values)
        out["max"][key] = max(values)
    return out


# ---------------------------------------------------------------------------
# Perturbations
# ---------------------------------------------------------------------------


def _floats(values: Sequence[Any], name: str) -> list[float]:
    if not values:
        raise ValueError(f"{name} must be non-empty")
    return [float(value) for value in values]


def perturb_matrices(
    A: Sequence[Sequence[float]],
    B: Sequence[Sequence[Sequence[float]]],
    C: Sequence[float],
    D: Sequence[float],
    E: Sequence[float],
    condition: str,
    *,
    gamma: float = 16.0,
) -> tuple[list[list[float]], list[list[list[float]]], list[float], list[float], list[float], float]:
    """Apply one named perturbation and return ``(A, B, C, D, E, gamma)``.

    Formulas (``A[o][s]``, ``B[u][next][previous]``, ``C[o]`` log preference,
    ``D[s]`` prior, ``E[u]`` policy prior):

    - ``c_scale_x``: ``C'[o] = x * C[o]`` (ordering and sign preserved).
    - ``b_mix_uniform_w``: ``B'[u,n,p] = (1-w) B[u,n,p] + w/S`` for S states.
    - ``a_mix_uniform_w``: ``A'[o,s] = (1-w) A[o,s] + w/O`` for O observations.
    - ``d_mix_uniform_w``: ``D'[s] = (1-w) D[s] + w/S`` (sum stays 1).
    - ``gamma_x``: matrices unchanged, ``gamma = x``.

    Every returned matrix set is checked with
    :func:`gnn_a16z_2027.active_inference.validate_matrices`; invalid input or
    output raises :class:`MatrixValidationError`.
    """
    base_gamma = float(gamma)
    try:
        A2 = [[float(value) for value in row] for row in A]
        B2 = [[[float(value) for value in row] for row in block] for block in B]
        C2 = _floats(C, "C")
        D2 = _floats(D, "D")
        E2 = _floats(E, "E")
    except (TypeError, ValueError) as exc:
        raise MatrixValidationError(f"cannot coerce matrices for {condition!r}: {exc}") from exc

    if condition == BASELINE_CONDITION:
        try:
            validate_matrices(A2, B2, C2, D2, E2)
        except ValueError as exc:
            raise MatrixValidationError(f"baseline matrices invalid: {exc}") from exc
        return A2, B2, C2, D2, E2, base_gamma

    spec = CONDITION_SPECS.get(condition)
    if spec is None:
        raise UnknownConditionError(
            f"unknown condition {condition!r}; expected {BASELINE_CONDITION!r} or one of "
            f"{', '.join(CONDITIONS)}"
        )
    kind = spec["kind"]
    value = float(spec["value"])
    new_gamma = base_gamma

    if kind == "c_scale":
        C2 = [value * entry for entry in C2]
    elif kind == "b_mix":
        n_states = len(D2)
        B2 = [
            [
                [(1.0 - value) * B2[u][nxt][prev] + value / n_states for prev in range(len(B2[u][nxt]))]
                for nxt in range(len(B2[u]))
            ]
            for u in range(len(B2))
        ]
    elif kind == "a_mix":
        n_obs = len(A2)
        A2 = [
            [(1.0 - value) * A2[o][s] + value / n_obs for s in range(len(A2[o]))]
            for o in range(len(A2))
        ]
    elif kind == "d_mix":
        n_states = len(D2)
        D2 = [(1.0 - value) * entry + value / n_states for entry in D2]
    elif kind == "gamma":
        new_gamma = value
    else:  # pragma: no cover - guarded by CONDITION_SPECS
        raise UnknownConditionError(f"unsupported perturbation kind {kind!r}")

    try:
        validate_matrices(A2, B2, C2, D2, E2)
    except ValueError as exc:
        raise MatrixValidationError(f"perturbed matrices invalid for {condition!r}: {exc}") from exc
    return A2, B2, C2, D2, E2, new_gamma


def perturb_spec(spec: dict[str, Any], condition: str) -> tuple[dict[str, Any], float]:
    """Deep-copy a parsed GNN spec, apply ``condition``, and return ``(spec, gamma)``.

    Only ``initialparameterization`` matrices (the block the GNN PyMDP runner
    reads) are replaced. ``gamma_*`` conditions also set
    ``model_parameters.gamma``. The input spec is never mutated.
    """
    init = spec.get("initialparameterization")
    if not isinstance(init, dict):
        raise MatrixValidationError("parsed spec has no 'initialparameterization' block")
    missing = [key for key in ("A", "B", "C", "D", "E") if key not in init]
    if missing:
        raise MatrixValidationError(
            f"parsed spec is missing matrices: {', '.join(missing)}"
        )
    params = spec.get("model_parameters") or {}
    base_gamma = float(params.get("gamma", 16.0))
    A, B, C, D, E, gamma = perturb_matrices(
        init["A"], init["B"], init["C"], init["D"], init["E"], condition, gamma=base_gamma
    )
    out = copy.deepcopy(spec)
    out_init = out["initialparameterization"]
    out_init.update({"A": A, "B": B, "C": C, "D": D, "E": E})
    if condition in {"gamma_8", "gamma_32"}:
        out.setdefault("model_parameters", {})["gamma"] = gamma
    return out, gamma


# ---------------------------------------------------------------------------
# Real GNN + PyMDP execution
# ---------------------------------------------------------------------------


def load_spec(model_file: Path | str) -> dict[str, Any]:
    """Parse a ``model.gnn.md`` with the live GNN parser (lazy GNN import)."""
    path = Path(model_file).resolve()
    try:
        from gnn.render.pymdp.pymdp_renderer import parse_gnn_markdown
    except Exception as exc:  # pragma: no cover - environment dependent
        raise MissingModelError(
            "GNN Python package is not importable; use the GNN checkout's .venv/bin/python"
        ) from exc
    if not path.is_file():
        raise MissingModelError(f"missing model file: {path}")
    spec = parse_gnn_markdown(path.read_text(encoding="utf-8"), path)
    if spec is None:
        raise MissingModelError(f"GNN parser returned no spec for {path}")
    from .interop import apply_model_to_spec, parse_model_file
    model = parse_model_file(path)
    apply_model_to_spec(spec, model)
    return copy.deepcopy(spec)


def run_spec_simulation(
    spec: dict[str, Any],
    *,
    seed: int,
    gamma: float | None = None,
    timesteps: int | None = None,
) -> tuple[bool, dict[str, Any], dict[str, Any]]:
    """Run the real PyMDP simulation for an already-parsed spec.

    Mirrors :func:`gnn_a16z_2027.active_inference.run_gnn_simulation` but skips
    re-parsing, so a model is parsed once and reused across seeds/conditions.
    Returns ``(ok, simulation, used_spec)``.
    """
    try:
        from gnn.execute.pymdp.simulation import run_pymdp_simulation
    except Exception as exc:  # pragma: no cover - environment dependent
        raise SimulationError(
            "GNN PyMDP execution module is not importable; use the GNN checkout's .venv/bin/python"
        ) from exc

    used = copy.deepcopy(spec)
    params = used.setdefault("model_parameters", {})
    params["random_seed"] = int(seed)
    if timesteps is not None:
        params["num_timesteps"] = int(timesteps)
    if gamma is not None:
        params["gamma"] = float(gamma)
    tmpdir = Path(tempfile.mkdtemp(prefix="gnn_robust_"))
    try:
        ok, results = run_pymdp_simulation(used, tmpdir)
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)
    return bool(ok), results, used


def evaluate_spec(spec: dict[str, Any], *, seed: int) -> dict[str, Any]:
    """Simulate a parsed spec at ``seed`` and return full Active Inference metrics."""
    ok, simulation, used = run_spec_simulation(spec, seed=seed)
    if not ok:
        error = simulation.get("error", "PyMDP simulation failed") if isinstance(simulation, dict) else ""
        raise SimulationError(f"seed {seed}: {error}")
    init = used["initialparameterization"]
    params = used.get("model_parameters") or {}
    gamma = float(params.get("gamma", 16.0))
    try:
        return compute_metrics(
            init["A"], init["B"], init["C"], init["D"], init["E"], simulation, gamma=gamma
        )
    except Exception as exc:  # noqa: BLE001 - surfaced as a labelled robustness failure
        raise SimulationError(f"seed {seed}: metric computation failed: {exc}") from exc


class _Runner:
    """Cached, progress-reporting per-(model, condition, seed) evaluator."""

    def __init__(
        self,
        specs: dict[str, dict[str, Any]],
        *,
        progress: Callable[[str], None] | None = None,
    ) -> None:
        self.specs = specs
        self.progress = progress
        self.cache: dict[tuple[str, int, str], dict[str, Any]] = {}
        self.simulations = 0

    def metrics(self, code: str, condition: str, seed: int) -> dict[str, Any]:
        key = (code, int(seed), condition)
        if key in self.cache:
            return self.cache[key]
        perturbed, _ = perturb_spec(self.specs[code], condition)
        full = evaluate_spec(perturbed, seed=seed)
        compact = compact_metrics(full)
        compact["code"] = code
        self.cache[key] = compact
        self.simulations += 1
        return compact


# ---------------------------------------------------------------------------
# Multi-seed aggregation
# ---------------------------------------------------------------------------


def summarize_model_multiseed(
    metrics_by_seed: dict[int, dict[str, Any]],
    seeds: Sequence[int],
) -> dict[str, Any]:
    """Per-model stability summary across ``seeds``."""
    items = [metrics_by_seed[int(seed)] for seed in seeds]
    pass_count = sum(1 for metric in items if metric.get("thresholds_passed"))
    gate_failures_by_seed: dict[str, dict[str, bool]] = {}
    failing_gates_any_seed: list[str] = []
    for seed, metric in zip(seeds, items, strict=True):
        checks = metric.get("checks") or {}
        failed = {key: not bool(checks.get(key, False)) for key in CHECK_KEYS}
        gate_failures_by_seed[str(int(seed))] = failed
        for key, is_failed in failed.items():
            if is_failed and key not in failing_gates_any_seed:
                failing_gates_any_seed.append(key)

    def worst_key(seed: int) -> tuple[int, float, float, float]:
        metric = metrics_by_seed[int(seed)]
        checks = metric.get("checks") or {}
        failed = sum(1 for key in CHECK_KEYS if not bool(checks.get(key, False)))
        return (
            failed,
            -float(metric.get("distinct_actions", 0)),
            -float(metric.get("action_entropy_normalized", 0.0)),
            -float(metric.get("preference_gain", 0.0)),
        )

    worst_seed = max((int(seed) for seed in seeds), key=worst_key)
    aggregate = summarize_metrics(items)
    return {
        "pass_count": pass_count,
        "pass_rate": pass_count / len(seeds) if seeds else 0.0,
        "passes_all_seeds": pass_count == len(seeds),
        "metrics_by_seed": {
            str(int(seed)): metrics_by_seed[int(seed)] for seed in seeds
        },
        "mean": aggregate["mean"],
        "std": aggregate["std"],
        "min": aggregate["min"],
        "max": aggregate["max"],
        "distinct_action_histogram": _distinct_histogram(items),
        "distinct_actions_by_seed": {
            str(int(seed)): int(metrics_by_seed[int(seed)].get("distinct_actions", 0))
            for seed in seeds
        },
        "gate_failures_by_seed": gate_failures_by_seed,
        "failing_gates_any_seed": failing_gates_any_seed,
        "worst_seed": {
            "seed": worst_seed,
            "gates_failed": sum(
                1
                for key in CHECK_KEYS
                if not bool((metrics_by_seed[worst_seed].get("checks") or {}).get(key, False))
            ),
            "metrics": metrics_by_seed[worst_seed],
        },
    }


def _groups_from_ideas(
    codes: Sequence[str], ideas: Sequence[dict[str, Any]]
) -> list[tuple[str, dict[str, Any]]]:
    by_code = {str(idea["code"]): idea for idea in ideas}
    order: list[str] = []
    for code in codes:
        section = str(by_code.get(code, {}).get("section", ""))
        if section and section not in order:
            order.append(section)
    groups: list[tuple[str, dict[str, Any]]] = []
    for section in order:
        group_codes = [
            code for code in codes if str(by_code.get(code, {}).get("section", "")) == section
        ]
        first = by_code.get(group_codes[0], {})
        groups.append(
            (
                section,
                {"part": int(first.get("part", 0) or 0), "codes": group_codes},
            )
        )
    return groups


def assemble_multiseed(
    metrics_by_code_seed: dict[str, dict[int, dict[str, Any]]],
    codes: Sequence[str],
    seeds: Sequence[int],
    ideas: Sequence[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Assemble the ``multiseed`` block from per-code per-seed compact metrics."""
    seeds = tuple(int(seed) for seed in seeds)
    ideas = list(ideas or [])
    models: dict[str, Any] = {}
    for code in codes:
        models[code] = summarize_model_multiseed(metrics_by_code_seed[code], seeds)

    per_seed: dict[str, Any] = {}
    for seed in seeds:
        metrics = {
            code: metrics_by_code_seed[code][seed]
            for code in codes
            if seed in metrics_by_code_seed.get(code, {})
        }
        summary = _summary_from_metrics(list(metrics.values()))
        summary["seed"] = seed
        per_seed[str(seed)] = summary

    all_items = [
        metrics_by_code_seed[code][seed]
        for code in codes
        for seed in seeds
        if seed in metrics_by_code_seed.get(code, {})
    ]
    overall_summary = _summary_from_metrics(all_items)
    passing_all = [code for code in codes if models[code]["passes_all_seeds"]]
    passing_any = [code for code in codes if models[code]["pass_count"] > 0]
    failing_any = [code for code in codes if not models[code]["passes_all_seeds"]]
    models_failing_gate: dict[str, list[str]] = {}
    for key in CHECK_KEYS:
        offenders = [
            code
            for code in codes
            if any(
                not bool((metrics_by_code_seed[code][seed].get("checks") or {}).get(key, False))
                for seed in seeds
            )
        ]
        models_failing_gate[key] = offenders

    overall: dict[str, Any] = {
        "models": len(codes),
        "model_seeds": len(all_items),
        "thresholds_passed": overall_summary["thresholds_passed"],
        "pass_rate": overall_summary["pass_rate"],
        "models_passing_all_seeds": len(passing_all),
        "models_passing_all_seeds_codes": passing_all,
        "models_passing_any_seed": len(passing_any),
        "models_passing_any_seed_codes": passing_any,
        "models_failing_any_gate": len(failing_any),
        "models_failing_any_gate_codes": failing_any,
        "distinct_actions_histogram": overall_summary["distinct_actions_histogram"],
        "checks_failed": overall_summary["checks_failed"],
        "gate_failure_counts": overall_summary["checks_failed"],
        "models_failing_gate_any_seed": models_failing_gate,
        "pass_rate_by_seed": {
            str(seed): per_seed[str(seed)]["pass_rate"] for seed in seeds
        },
        "mean": overall_summary["mean"],
        "std": overall_summary["std"],
        "min": overall_summary["min"],
        "max": overall_summary["max"],
    }

    groups: dict[str, Any] = {}
    for section, group in _groups_from_ideas(codes, ideas):
        group_codes = group["codes"]
        items = [
            metrics_by_code_seed[code][seed]
            for code in group_codes
            for seed in seeds
            if seed in metrics_by_code_seed.get(code, {})
        ]
        summary = _summary_from_metrics(items)
        groups[section] = {
            "part": group["part"],
            "codes": group_codes,
            "models": len(group_codes),
            "model_seeds": len(items),
            "thresholds_passed": summary["thresholds_passed"],
            "pass_rate": summary["pass_rate"],
            "models_passing_all_seeds": sum(
                1 for code in group_codes if models[code]["passes_all_seeds"]
            ),
            "distinct_actions_histogram": summary["distinct_actions_histogram"],
            "checks_failed": summary["checks_failed"],
            "pass_by_seed": {
                str(seed): {
                    "thresholds_passed": sum(
                        1
                        for code in group_codes
                        if seed in metrics_by_code_seed.get(code, {})
                        and metrics_by_code_seed[code][seed].get("thresholds_passed")
                    ),
                    "models": sum(
                        1
                        for code in group_codes
                        if seed in metrics_by_code_seed.get(code, {})
                    ),
                }
                for seed in seeds
            },
            "mean": summary["mean"],
            "std": summary["std"],
        }

    return {
        "seeds": list(seeds),
        "seed_override": "model_parameters.random_seed",
        "horizon": "model_parameters.num_timesteps (unchanged per model)",
        "gamma": "model_parameters.gamma or 16.0 (unchanged per model)",
        "per_seed": per_seed,
        "overall": overall,
        "models": models,
        "groups": groups,
    }


# ---------------------------------------------------------------------------
# Sensitivity aggregation
# ---------------------------------------------------------------------------


def _condition_model_entry(
    code: str,
    metric: dict[str, Any] | None,
    baseline: dict[str, Any] | None,
) -> dict[str, Any]:
    if not isinstance(metric, dict) or "checks" not in metric:
        error = ""
        if isinstance(metric, dict):
            error = str(metric.get("error", ""))
        return {
            "code": code,
            "error": error or "missing metrics",
            "thresholds_passed": False,
            "checks": {key: False for key in CHECK_KEYS},
        }
    entry = dict(metric)
    entry["code"] = code
    base_checks = (baseline or {}).get("checks") or {}
    checks = metric.get("checks") or {}
    entry["checks_lost"] = [
        key
        for key in CHECK_KEYS
        if bool(base_checks.get(key, False)) and not bool(checks.get(key, False))
    ]
    entry["gates_passed"] = sum(1 for key in CHECK_KEYS if bool(checks.get(key, False)))
    delta: dict[str, float] = {}
    if isinstance(baseline, dict):
        for key in DELTA_METRIC_KEYS:
            value = metric.get(key)
            base_value = baseline.get(key)
            if isinstance(value, (int, float)) and not isinstance(value, bool) and isinstance(
                base_value, (int, float)
            ) and not isinstance(base_value, bool):
                delta[key] = float(value) - float(base_value)
    entry["delta_vs_baseline"] = delta
    return entry


def rank_fragile_models(
    conditions_block: dict[str, Any],
    codes: Sequence[str],
    *,
    limit: int = FRAGILE_MODELS_LIMIT,
) -> list[dict[str, Any]]:
    """Rank models by lost gates and mean absolute metric shift across conditions.

    ``fragility_score = 10 * gates_lost_max + mean_abs_delta_action_entropy +
    mean_abs_delta_preference_gain``. The score is a transparent screening
    heuristic, not a statistical quantity.
    """
    baseline_models = (conditions_block.get(BASELINE_CONDITION) or {}).get("models") or {}
    entries: list[dict[str, Any]] = []
    for code in codes:
        base = baseline_models.get(code)
        if not isinstance(base, dict) or "checks" not in base:
            continue
        base_checks = base.get("checks") or {}
        gates_lost_max = 0
        conditions_losing: list[dict[str, Any]] = []
        entropy_shifts: list[float] = []
        preference_shifts: list[float] = []
        for condition in CONDITIONS:
            model = ((conditions_block.get(condition) or {}).get("models") or {}).get(code)
            if not isinstance(model, dict) or "checks" not in model or "error" in model:
                continue
            checks = model.get("checks") or {}
            lost = [
                key
                for key in CHECK_KEYS
                if bool(base_checks.get(key, False)) and not bool(checks.get(key, False))
            ]
            if lost:
                gates_lost_max = max(gates_lost_max, len(lost))
                conditions_losing.append(
                    {"condition": condition, "gates_lost": len(lost), "checks_lost": lost}
                )
            delta = model.get("delta_vs_baseline") or {}
            if "action_entropy_normalized" in delta:
                entropy_shifts.append(abs(float(delta["action_entropy_normalized"])))
            if "preference_gain" in delta:
                preference_shifts.append(abs(float(delta["preference_gain"])))
        mean_entropy = _mean(entropy_shifts)
        mean_preference = _mean(preference_shifts)
        entries.append(
            {
                "code": code,
                "gates_lost_max": gates_lost_max,
                "conditions_losing_gates": conditions_losing,
                "mean_abs_delta_action_entropy": mean_entropy,
                "mean_abs_delta_preference_gain": mean_preference,
                "fragility_score": 10.0 * gates_lost_max + mean_entropy + mean_preference,
            }
        )
    entries.sort(key=lambda item: (-item["fragility_score"], item["code"]))
    return entries[:limit]


def assemble_sensitivity(
    condition_metrics: dict[str, dict[str, dict[str, Any]]],
    codes: Sequence[str],
    *,
    conditions: Sequence[str] = ALL_CONDITIONS,
    ideas: Sequence[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Assemble the ``sensitivity`` block from per-condition per-code metrics.

    ``condition_metrics[condition][code]`` is either a compact metrics dict or
    ``{"error": "..."}``. ``baseline`` is included as a condition so consumers
    can read the unperturbed reference without a second lookup.
    """
    ideas = list(ideas or [])
    baseline_metrics = condition_metrics.get(BASELINE_CONDITION, {})
    block: dict[str, Any] = {
        "design": {
            "baseline_condition": BASELINE_CONDITION,
            "conditions": list(CONDITIONS),
            "all_conditions": list(conditions),
            "seed": 0,
            "perturbations": copy.deepcopy(CONDITION_SPECS),
            "note": SENSITIVITY_NOTE,
        },
        "baseline_condition": BASELINE_CONDITION,
        "conditions": {},
        "summary_comparison": {},
    }
    all_entries: dict[str, list[dict[str, Any]]] = {}
    for condition in conditions:
        per_code = condition_metrics.get(condition, {})
        models_out: dict[str, Any] = {}
        valid: list[dict[str, Any]] = []
        for code in codes:
            entry = _condition_model_entry(
                code, per_code.get(code), baseline_metrics.get(code)
            )
            models_out[code] = entry
            if "checks" in entry and "error" not in entry:
                valid.append(entry)
        summary = _summary_from_metrics(valid)
        summary["attempted_models"] = len(codes)
        total_checks = len(valid) * len(CHECK_KEYS)
        passed_checks = sum(
            1
            for entry in valid
            for key in CHECK_KEYS
            if bool((entry.get("checks") or {}).get(key, False))
        )
        summary["gates_passed"] = passed_checks
        summary["gates_available"] = total_checks
        summary["gate_pass_rates"] = {
            key: (
                sum(1 for entry in valid if bool((entry.get("checks") or {}).get(key, False)))
                / len(valid)
                if valid
                else 0.0
            )
            for key in CHECK_KEYS
        }
        summary["models_preserving_all_gates"] = sum(
            1 for entry in valid if bool(entry.get("thresholds_passed"))
        )
        block["conditions"][condition] = {"summary": summary, "models": models_out}
        all_entries[condition] = valid

    baseline_summary = block["conditions"].get(BASELINE_CONDITION, {}).get("summary", {})
    baseline_mean = baseline_summary.get("mean", {})
    baseline_gates = int(baseline_summary.get("gates_passed", 0))
    for condition in conditions:
        summary = block["conditions"][condition]["summary"]
        mean = summary.get("mean", {})
        block["summary_comparison"][condition] = {
            "models": summary.get("models", 0),
            "gates_passed": summary.get("gates_passed", 0),
            "delta_gates_passed": summary.get("gates_passed", 0) - baseline_gates,
            "gate_pass_rates": summary.get("gate_pass_rates", {}),
            "models_preserving_all_gates": summary.get("models_preserving_all_gates", 0),
            "mean_distinct_actions": mean.get("distinct_actions", 0.0),
            "mean_action_entropy": mean.get("action_entropy_normalized", 0.0),
            "mean_preference_gain": mean.get("preference_gain", 0.0),
            "mean_chosen_eu": mean.get("mean_chosen_expected_utility", 0.0),
            "mean_chosen_ig": mean.get("mean_chosen_info_gain", 0.0),
            "delta_mean_action_entropy": mean.get("action_entropy_normalized", 0.0)
            - baseline_mean.get("action_entropy_normalized", 0.0),
            "delta_mean_preference_gain": mean.get("preference_gain", 0.0)
            - baseline_mean.get("preference_gain", 0.0),
        }

    block["fragile_models"] = rank_fragile_models(
        block["conditions"], codes, limit=FRAGILE_MODELS_LIMIT
    )

    groups: dict[str, Any] = {}
    for section, group in _groups_from_ideas(codes, ideas):
        group_codes = group["codes"]
        groups[section] = {
            "part": group["part"],
            "codes": group_codes,
            "models": len(group_codes),
            "conditions": {
                condition: {
                    "models_preserving_all_gates": sum(
                        1
                        for code in group_codes
                        if bool(
                            block["conditions"][condition]["models"]
                            .get(code, {})
                            .get("thresholds_passed", False)
                        )
                    ),
                    "mean_action_entropy": _mean(
                        [
                            float(
                                block["conditions"][condition]["models"][code].get(
                                    "action_entropy_normalized", 0.0
                                )
                            )
                            for code in group_codes
                            if "checks"
                            in block["conditions"][condition]["models"].get(code, {})
                            and "error"
                            not in block["conditions"][condition]["models"].get(code, {})
                        ]
                    ),
                    "mean_preference_gain": _mean(
                        [
                            float(
                                block["conditions"][condition]["models"][code].get(
                                    "preference_gain", 0.0
                                )
                            )
                            for code in group_codes
                            if "checks"
                            in block["conditions"][condition]["models"].get(code, {})
                            and "error"
                            not in block["conditions"][condition]["models"].get(code, {})
                        ]
                    ),
                }
                for condition in conditions
            },
        }
    block["groups"] = groups
    return block


# ---------------------------------------------------------------------------
# Paired baseline-vs-refined analysis
# ---------------------------------------------------------------------------


def bootstrap_mean_ci(
    values: Sequence[float],
    *,
    resamples: int = DEFAULT_BOOTSTRAP_RESAMPLES,
    rng_seed: int = DEFAULT_BOOTSTRAP_SEED,
    alpha: float = 0.05,
) -> list[float] | None:
    """Percentile bootstrap CI for the mean of ``values``.

    Each call starts a fresh ``random.Random(rng_seed)`` stream, so every metric
    uses the same resample indices; results are independent of metric order and
    reproducible. Percentiles use linear interpolation between order statistics.
    """
    if len(values) < 2 or resamples <= 0:
        return None
    rng = random.Random(rng_seed)
    n = len(values)
    means: list[float] = []
    for _ in range(resamples):
        sample = rng.choices(values, k=n)
        means.append(math.fsum(sample) / n)
    means.sort()
    return [_quantile(means, alpha / 2.0), _quantile(means, 1.0 - alpha / 2.0)]


def mcnemar_exact_p(fail_to_pass: int, pass_to_fail: int) -> float:
    """Exact two-sided McNemar/binomial p-value for discordant pair counts."""
    discordant = int(fail_to_pass) + int(pass_to_fail)
    if discordant == 0:
        return 1.0
    tail = min(int(fail_to_pass), int(pass_to_fail))
    numerator = sum(math.comb(discordant, k) for k in range(tail + 1))
    return min(1.0, 2.0 * numerator / (2**discordant))


def paired_statistics(
    baseline: Sequence[float],
    refined: Sequence[float],
    *,
    resamples: int = DEFAULT_BOOTSTRAP_RESAMPLES,
    rng_seed: int = DEFAULT_BOOTSTRAP_SEED,
) -> dict[str, Any]:
    """Descriptive paired statistics for one metric (refined − baseline).

    ``standardized_paired_effect = mean_diff / sd_diff`` (sample SD, ``ddof=1``),
    a Cohen's dz-style descriptive quantity. ``hedges_g`` applies the small-sample
    factor ``1 - 3 / (4 * (n - 1) - 1)`` to that value. Neither is a hypothesis
    test.
    """
    if len(baseline) != len(refined):
        raise ValueError("baseline and refined must have equal length")
    diffs = [float(refined[i]) - float(baseline[i]) for i in range(len(baseline))]
    n = len(diffs)
    mean_diff = _mean(diffs)
    sd_diff = _sample_sd(diffs)
    effect = mean_diff / sd_diff if sd_diff > 1e-15 else None
    hedges_g = None
    if effect is not None and n > 1:
        correction = 1.0 - 3.0 / (4.0 * (n - 1) - 1.0)
        hedges_g = effect * correction
    return {
        "n": n,
        "baseline_mean": _mean([float(value) for value in baseline]),
        "refined_mean": _mean([float(value) for value in refined]),
        "mean_diff": mean_diff,
        "sd_diff": sd_diff,
        "bootstrap_ci_95": bootstrap_mean_ci(
            diffs, resamples=resamples, rng_seed=rng_seed
        ),
        "n_positive": sum(1 for diff in diffs if diff > 1e-15),
        "n_zero": sum(1 for diff in diffs if abs(diff) <= 1e-15),
        "n_negative": sum(1 for diff in diffs if diff < -1e-15),
        "standardized_paired_effect": effect,
        "hedges_g": hedges_g,
        "effect_formula": "mean_diff / sample_sd_diff; hedges_g = effect * (1 - 3/(4*(n-1)-1))",
    }


def assemble_paired_analysis(
    baseline_models: dict[str, dict[str, Any]],
    refined_models: dict[str, dict[str, Any]],
    *,
    codes: Sequence[str] | None = None,
    resamples: int = DEFAULT_BOOTSTRAP_RESAMPLES,
    rng_seed: int = DEFAULT_BOOTSTRAP_SEED,
) -> dict[str, Any]:
    """Pair v1 baseline and v2 refined summaries by code and describe differences."""
    baseline_codes = set(baseline_models)
    refined_codes = set(refined_models)
    selected = set(codes) if codes else (baseline_codes | refined_codes)
    paired_codes = sorted((baseline_codes & refined_codes) & selected)
    metrics: dict[str, Any] = {}
    for name, field, kind in PAIRED_METRICS:
        base_values: list[float] = []
        refined_values: list[float] = []
        for code in paired_codes:
            base_entry = baseline_models.get(code) or {}
            refined_entry = refined_models.get(code) or {}
            if field == "thresholds_passed":
                base_values.append(1.0 if base_entry.get(field) else 0.0)
                refined_values.append(1.0 if refined_entry.get(field) else 0.0)
                continue
            base_value = base_entry.get(field)
            refined_value = refined_entry.get(field)
            if base_value is None or refined_value is None:
                continue
            base_values.append(float(base_value))
            refined_values.append(float(refined_value))
        stats = paired_statistics(
            base_values, refined_values, resamples=resamples, rng_seed=rng_seed
        )
        stats["metric"] = name
        stats["field"] = field
        stats["kind"] = kind
        if kind == "binary":
            stats["baseline_pass"] = int(round(stats["baseline_mean"] * stats["n"]))
            stats["refined_pass"] = int(round(stats["refined_mean"] * stats["n"]))
        metrics[name] = stats

    transitions = {"fail_to_pass": 0, "pass_to_fail": 0, "both_pass": 0, "both_fail": 0}
    for code in paired_codes:
        base_pass = bool((baseline_models.get(code) or {}).get("thresholds_passed"))
        refined_pass = bool((refined_models.get(code) or {}).get("thresholds_passed"))
        if base_pass and refined_pass:
            transitions["both_pass"] += 1
        elif base_pass and not refined_pass:
            transitions["pass_to_fail"] += 1
        elif not base_pass and refined_pass:
            transitions["fail_to_pass"] += 1
        else:
            transitions["both_fail"] += 1
    mcnemar = mcnemar_exact_p(transitions["fail_to_pass"], transitions["pass_to_fail"])

    return {
        "n": len(paired_codes),
        "analysis_type": "exploratory_descriptive_post_hoc",
        "codes": paired_codes,
        "missing_baseline_codes": sorted((selected & refined_codes) - baseline_codes),
        "missing_refined_codes": sorted((selected & baseline_codes) - refined_codes),
        "bootstrap": {"resamples": resamples, "rng_seed": rng_seed, "interval": "95% percentile"},
        "metrics": metrics,
        "gate_transitions": transitions,
        "mcnemar_or_binomial_p": mcnemar,
        "gate_pass_note": "Exact two-sided McNemar/binomial p from discordant pairs; exploratory.",
        "units": {
            "gate_pass": "1 if all four Active Inference checks pass, else 0",
            "distinct_actions": "count in {1,2,3}",
            "max_action_share": "fraction of rollout timesteps",
            "other": "native metric units (nats for entropies/information gain)",
        },
        "caveats": list(PAIRED_CAVEATS),
    }


# ---------------------------------------------------------------------------
# Seed-0 agreement with committed official evidence
# ---------------------------------------------------------------------------


def _compare_value(
    inprocess: Any, official: Any, tolerance: float
) -> tuple[bool, float]:
    if isinstance(inprocess, bool) or isinstance(official, bool):
        return bool(inprocess) == bool(official), 0.0
    if isinstance(inprocess, (int, float)) and isinstance(official, (int, float)):
        difference = abs(float(inprocess) - float(official))
        return difference <= tolerance, difference
    if isinstance(inprocess, list) and isinstance(official, list):
        if len(inprocess) != len(official):
            return False, math.inf
        worst = 0.0
        ok = True
        for left, right in zip(inprocess, official, strict=True):
            if isinstance(left, bool) or isinstance(right, bool):
                ok = ok and bool(left) == bool(right)
                continue
            if isinstance(left, (int, float)) and isinstance(right, (int, float)):
                difference = abs(float(left) - float(right))
                worst = max(worst, difference)
                ok = ok and difference <= tolerance
            else:
                ok = ok and left == right
        return ok, worst
    if isinstance(inprocess, dict) and isinstance(official, dict):
        worst = 0.0
        ok = True
        for key in set(inprocess) | set(official):
            sub_ok, sub_difference = _compare_value(
                inprocess.get(key), official.get(key), tolerance
            )
            ok = ok and sub_ok
            worst = max(worst, sub_difference)
        return ok, worst
    return inprocess == official, 0.0


def compare_seed0(
    inprocess_metrics: dict[str, dict[str, Any]],
    official_models: dict[str, dict[str, Any]],
    *,
    tolerance: float = SEED0_TOLERANCE,
) -> dict[str, Any]:
    """Field-by-field comparison of in-process seed 0 with official evidence."""
    mismatches: list[dict[str, Any]] = []
    max_difference = 0.0
    comparisons = 0
    for code in sorted(inprocess_metrics):
        inprocess = inprocess_metrics[code]
        official = official_models.get(code)
        if not isinstance(official, dict):
            mismatches.append({"code": code, "field": "<model>", "reason": "missing official entry"})
            continue
        for key in COMPACT_METRIC_KEYS:
            if key not in inprocess and key not in official:
                continue
            left = inprocess.get(key)
            right = official.get(key)
            ok, difference = _compare_value(left, right, tolerance)
            comparisons += 1
            if math.isfinite(difference):
                max_difference = max(max_difference, difference)
            if not ok:
                mismatches.append(
                    {
                        "code": code,
                        "field": key,
                        "inprocess": left,
                        "official": right,
                        "abs_difference": difference if math.isfinite(difference) else None,
                    }
                )
    return {
        "seed0_matches_official": not mismatches,
        "max_seed0_abs_difference": max_difference,
        "seed0_tolerance": tolerance,
        "seed0_comparisons": comparisons,
        "seed0_mismatch_count": len(mismatches),
        "seed0_mismatches": mismatches[:50],
        "seed0_models_compared": len(inprocess_metrics),
    }


# ---------------------------------------------------------------------------
# Provenance and orchestration
# ---------------------------------------------------------------------------


def _load_json(path: Path, label: str) -> dict[str, Any]:
    try:
        raw = path.read_bytes()
    except FileNotFoundError as exc:
        raise MissingEvidenceError(f"Missing evidence: {path} ({label})") from exc
    try:
        data = json.loads(raw.decode("utf-8"))
    except json.JSONDecodeError as exc:
        raise MissingEvidenceError(f"cannot parse {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise MissingEvidenceError(f"{path} must contain a JSON object")
    return data


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def runtime_provenance(fallback: dict[str, Any] | None = None) -> dict[str, str]:
    """Installed GNN/PyMDP provenance, falling back to committed evidence values."""
    fallback = fallback or {}
    info = {
        "gnn_version": str(fallback.get("gnn_version", "")),
        "gnn_commit": str(fallback.get("gnn_commit", "")),
        "pymdp_version": str(fallback.get("pymdp_version", "")),
    }
    try:
        import gnn

        info["gnn_version"] = str(getattr(gnn, "__version__", "") or info["gnn_version"])
        repo = Path(gnn.__file__).resolve().parents[2]
        result = subprocess.run(
            ["git", "-C", str(repo), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
        if result.returncode == 0 and result.stdout.strip():
            info["gnn_commit"] = result.stdout.strip()
    except Exception:  # noqa: BLE001 - provenance is best effort
        pass
    try:
        info["pymdp_version"] = importlib.metadata.version("inferactively-pymdp")
    except Exception:  # noqa: BLE001 - package metadata is best effort
        pass
    return info


def _model_ideas(
    codes: Sequence[str] | None,
) -> list[dict[str, Any]]:
    try:
        return select_ideas(list(codes) if codes else None)
    except Exception as exc:  # noqa: BLE001 - active_analysis raises AnalysisError
        raise RobustnessError(str(exc)) from exc


def _check_models(codes: Sequence[str]) -> None:
    missing = [code for code in codes if not model_path(code).is_file()]
    if missing:
        raise MissingModelError(
            "missing model file(s) for: "
            + ", ".join(f"{code} ({model_path(code)})" for code in missing)
        )


def _parse_modes(modes: Sequence[str] | None) -> tuple[str, ...]:
    if not modes:
        return DEFAULT_MODES
    selected: list[str] = []
    for raw in modes:
        for part in str(raw).split(","):
            mode = part.strip().lower()
            if not mode:
                continue
            if mode not in DEFAULT_MODES:
                raise RobustnessError(
                    f"unknown mode {mode!r}; choose from {', '.join(DEFAULT_MODES)}"
                )
            if mode not in selected:
                selected.append(mode)
    if not selected:
        raise RobustnessError("no modes selected")
    return tuple(selected)


def _parse_seeds(seeds: Sequence[int | str] | None) -> tuple[int, ...]:
    if not seeds:
        return DEFAULT_SEEDS
    parsed: list[int] = []
    for raw in seeds:
        for part in str(raw).split(","):
            part = part.strip()
            if not part:
                continue
            try:
                value = int(part)
            except ValueError as exc:
                raise RobustnessError(f"invalid seed {part!r}") from exc
            if value < 0:
                raise RobustnessError(f"seed must be nonnegative: {value}")
            if value not in parsed:
                parsed.append(value)
    if not parsed:
        raise RobustnessError("no seeds selected")
    return tuple(parsed)


def _emit(progress: Callable[[str], None] | None, message: str) -> None:
    if progress is not None:
        progress(message)


def _collect_multiseed(
    codes: Sequence[str],
    seeds: Sequence[int],
    runner: _Runner,
    progress: Callable[[str], None] | None,
) -> dict[str, dict[int, dict[str, Any]]]:
    collected: dict[str, dict[int, dict[str, Any]]] = {}
    started = time.monotonic()
    for index, code in enumerate(codes, start=1):
        model_started = time.monotonic()
        by_seed: dict[int, dict[str, Any]] = {}
        for seed in seeds:
            try:
                by_seed[int(seed)] = runner.metrics(code, BASELINE_CONDITION, int(seed))
            except Exception as exc:  # noqa: BLE001 - surface with model context
                raise SimulationError(f"multiseed {code} seed {seed}: {exc}") from exc
        collected[code] = by_seed
        _emit(
            progress,
            f"[multiseed] {code} ({index}/{len(codes)}) "
            f"seeds={','.join(str(seed) for seed in seeds)} "
            f"in {time.monotonic() - model_started:.1f}s",
        )
    _emit(progress, f"[multiseed] complete in {time.monotonic() - started:.1f}s")
    return collected


def _collect_sensitivity(
    codes: Sequence[str],
    runner: _Runner,
    progress: Callable[[str], None] | None,
) -> tuple[dict[str, dict[str, dict[str, Any]]], int, int]:
    collected: dict[str, dict[str, dict[str, Any]]] = {
        condition: {} for condition in ALL_CONDITIONS
    }
    matrix_errors = 0
    simulation_errors = 0
    started = time.monotonic()
    for condition in ALL_CONDITIONS:
        condition_started = time.monotonic()
        for index, code in enumerate(codes, start=1):
            try:
                collected[condition][code] = runner.metrics(code, condition, 0)
            except MatrixValidationError as exc:
                matrix_errors += 1
                collected[condition][code] = {"error": str(exc)}
            except SimulationError as exc:
                simulation_errors += 1
                collected[condition][code] = {"error": str(exc)}
            if index % 10 == 0 or index == len(codes):
                _emit(
                    progress,
                    f"[sensitivity] {condition}: {index}/{len(codes)} models",
                )
        _emit(
            progress,
            f"[sensitivity] {condition} complete in {time.monotonic() - condition_started:.1f}s",
        )
    _emit(progress, f"[sensitivity] complete in {time.monotonic() - started:.1f}s")
    return collected, matrix_errors, simulation_errors


def run_robustness(
    *,
    codes: Sequence[str] | None = None,
    modes: Sequence[str] | None = None,
    seeds: Sequence[int | str] | None = None,
    evidence_dir: Path | str = EVIDENCE_DIR,
    out_path: Path | str | None = None,
    progress: Callable[[str], None] | None = None,
    bootstrap_resamples: int = DEFAULT_BOOTSTRAP_RESAMPLES,
    bootstrap_seed: int = DEFAULT_BOOTSTRAP_SEED,
) -> dict[str, Any]:
    """Run the requested robustness modes and return (and optionally write) the summary."""
    started = time.monotonic()
    selected_modes = _parse_modes(modes)
    selected_seeds = _parse_seeds(seeds)
    ideas = _model_ideas(codes)
    selected_codes = [str(idea["code"]) for idea in ideas]
    evidence_dir = Path(evidence_dir)
    active_path = evidence_dir / "active_inference_summary.json"
    baseline_path = evidence_dir / "baseline_v1_active_inference.json"
    active = _load_json(active_path, "active inference summary")
    baseline_summary = _load_json(baseline_path, "v1 baseline summary")
    active_models = active.get("models") or {}
    baseline_models = baseline_summary.get("models") or {}
    if not isinstance(active_models, dict) or not isinstance(baseline_models, dict):
        raise MissingEvidenceError("evidence summaries must contain a 'models' object")

    needs_gnn = any(mode in selected_modes for mode in ("multiseed", "sensitivity"))
    if needs_gnn:
        _check_models(selected_codes)

    fallback = {
        "gnn_version": (active.get("source") or {}).get("gnn_version", ""),
        "gnn_commit": (active.get("source") or {}).get("gnn_commit", ""),
        "pymdp_version": (active.get("source") or {}).get("pymdp_version", ""),
    }
    provenance = runtime_provenance(fallback)

    runner: _Runner | None = None
    runtime_by_mode: dict[str, float] = {}
    results: dict[str, Any] = {}
    matrix_errors = 0
    simulation_errors = 0
    seed0_check: dict[str, Any] | None = None

    if needs_gnn:
        specs = {code: load_spec(model_path(code)) for code in selected_codes}
        runner = _Runner(specs, progress=progress)

    if "multiseed" in selected_modes:
        assert runner is not None
        mode_started = time.monotonic()
        collected = _collect_multiseed(selected_codes, selected_seeds, runner, progress)
        results["multiseed"] = assemble_multiseed(
            collected, selected_codes, selected_seeds, ideas
        )
        seed0_metrics = {
            code: collected[code][0] for code in selected_codes if 0 in collected[code]
        }
        if 0 in selected_seeds:
            seed0_check = compare_seed0(seed0_metrics, active_models)
        runtime_by_mode["multiseed"] = time.monotonic() - mode_started

    if "sensitivity" in selected_modes:
        assert runner is not None
        mode_started = time.monotonic()
        condition_metrics, matrix_errors, simulation_errors = _collect_sensitivity(
            selected_codes, runner, progress
        )
        results["sensitivity"] = assemble_sensitivity(
            condition_metrics, selected_codes, ideas=ideas
        )
        runtime_by_mode["sensitivity"] = time.monotonic() - mode_started
        if seed0_check is None and 0 in selected_seeds:
            baseline_condition = condition_metrics.get(BASELINE_CONDITION, {})
            seed0_metrics = {
                code: baseline_condition[code]
                for code in selected_codes
                if isinstance(baseline_condition.get(code), dict)
                and "checks" in baseline_condition[code]
            }
            if seed0_metrics:
                seed0_check = compare_seed0(seed0_metrics, active_models)

    if "paired" in selected_modes:
        mode_started = time.monotonic()
        results["paired_analysis"] = assemble_paired_analysis(
            baseline_models,
            active_models,
            codes=selected_codes,
            resamples=bootstrap_resamples,
            rng_seed=bootstrap_seed,
        )
        runtime_by_mode["paired"] = time.monotonic() - mode_started
    else:
        results["paired_analysis"] = {
            "n": 0,
            "analysis_type": "not_run",
            "metrics": {},
            "gate_transitions": {},
            "mcnemar_or_binomial_p": None,
            "caveats": list(PAIRED_CAVEATS),
        }

    if "multiseed" not in selected_modes:
        results["multiseed"] = {
            "seeds": list(selected_seeds),
            "per_seed": {},
            "overall": {"models": 0, "model_seeds": 0, "note": "multiseed not run"},
            "models": {},
            "groups": {},
        }
    if "sensitivity" not in selected_modes:
        results["sensitivity"] = {
            "baseline_condition": BASELINE_CONDITION,
            "conditions": {},
            "summary_comparison": {},
            "fragile_models": [],
            "design": {
                "conditions": list(CONDITIONS),
                "note": "sensitivity not run",
            },
        }

    validation: dict[str, Any] = {
        "seed0_matches_official": (
            bool(seed0_check["seed0_matches_official"]) if seed0_check is not None else None
        ),
        "max_seed0_abs_difference": (
            float(seed0_check["max_seed0_abs_difference"]) if seed0_check is not None else None
        ),
        "seed0_tolerance": SEED0_TOLERANCE,
        "seed0_mismatch_count": (
            int(seed0_check["seed0_mismatch_count"]) if seed0_check is not None else None
        ),
        "seed0_mismatches": (
            list(seed0_check["seed0_mismatches"]) if seed0_check is not None else []
        ),
        "seed0_models_compared": (
            int(seed0_check["seed0_models_compared"]) if seed0_check is not None else 0
        ),
        "matrix_validation_errors": matrix_errors,
        "simulation_errors": simulation_errors,
        "total_simulations": runner.simulations if runner is not None else 0,
        "runtime_seconds": 0.0,
        "runtime_by_mode": runtime_by_mode,
        "thresholds": copy.deepcopy(THRESHOLDS),
    }

    summary = {
        "schema_version": SCHEMA_VERSION,
        "generated_at": datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": {
            "active_summary_label": str(active.get("label", "")),
            "baseline_label": str(baseline_summary.get("label", "")),
            "active_summary_sha256": _sha256(active_path),
            "baseline_summary_sha256": _sha256(baseline_path),
            "gnn_commit": provenance["gnn_commit"],
            "gnn_version": provenance["gnn_version"],
            "pymdp_version": provenance["pymdp_version"],
            "evidence_gnn_version": str((active.get("source") or {}).get("gnn_version", "")),
            "evidence_gnn_commit": str((active.get("source") or {}).get("gnn_commit", "")),
            "seeds": list(selected_seeds),
            "conditions": list(ALL_CONDITIONS),
            "modes": list(selected_modes),
            "codes": selected_codes,
            "bootstrap": {
                "resamples": bootstrap_resamples,
                "rng_seed": bootstrap_seed,
                "interval": "95% percentile",
            },
        },
        "multiseed": results["multiseed"],
        "sensitivity": results["sensitivity"],
        "paired_analysis": results["paired_analysis"],
        "validation": validation,
    }
    validation["runtime_seconds"] = time.monotonic() - started

    if out_path is not None:
        write_json(summary, Path(out_path))
    return summary


__all__ = [
    "ALL_CONDITIONS",
    "BASELINE_CONDITION",
    "CONDITIONS",
    "CONDITION_SPECS",
    "DEFAULT_BOOTSTRAP_RESAMPLES",
    "DEFAULT_BOOTSTRAP_SEED",
    "DEFAULT_MODES",
    "DEFAULT_SEEDS",
    "FRAGILE_MODELS_LIMIT",
    "MatrixValidationError",
    "MissingEvidenceError",
    "MissingModelError",
    "NUMERIC_METRIC_KEYS",
    "PAIRED_METRICS",
    "RobustnessError",
    "SEED0_TOLERANCE",
    "SimulationError",
    "UnknownConditionError",
    "assemble_multiseed",
    "assemble_paired_analysis",
    "assemble_sensitivity",
    "bootstrap_mean_ci",
    "compact_metrics",
    "compare_seed0",
    "evaluate_spec",
    "load_spec",
    "mcnemar_exact_p",
    "paired_statistics",
    "perturb_matrices",
    "perturb_spec",
    "rank_fragile_models",
    "run_robustness",
    "run_spec_simulation",
    "runtime_provenance",
    "summarize_metrics",
    "summarize_model_multiseed",
]
