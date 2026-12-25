"""Active Inference diagnostics for GNN-A16Z-2027 models.

This module provides two layers:

1. Pure-Python metrics (:func:`decompose_efe`, :func:`compute_metrics`) over the
   canonical 3x3x3 POMDP and a ``pymdp_simulation_v1`` result dict. For the
   one-step policies used by GNN's standalone PyMDP runner, the reported
   ``neg_efe`` equals expected utility plus expected Bayesian surprise (state
   information gain). We recompute that decomposition from the GNN matrices and
   the PyMDP posterior beliefs, and compare it with PyMDP's own neg-EFE values as
   a consistency check.
2. A fast in-process runner (:func:`run_gnn_simulation`, :func:`score_model`)
   that parses a ``model.gnn.md`` with the live GNN parser and executes the real
   PyMDP 1.0 simulation through ``gnn.execute.pymdp.simulation``. This is for
   iterative model design (the official evidence pipeline still uses the full
   ``gnn render`` + generated-script route).

No metrics here are empirical forecasts; they diagnose the behavior of the
illustrative model under its stated priors.
"""

from __future__ import annotations

import copy
import json
import math
import shutil
import tempfile
from collections.abc import Mapping
from numbers import Real
from pathlib import Path
from typing import Any

# Thresholds for a model to count as an "active inference demonstration" under
# its default seeded rollout. They are deliberately modest: the agent must use
# at least two of the three actions, must not collapse onto one action more than
# 80% of the time, and must obtain observations that are preferred relative to
# the prior predictive distribution. Models are encouraged, but not required, to
# use all three actions.
MIN_DISTINCT_ACTIONS = 2
MAX_SINGLE_ACTION_SHARE = 0.80
MIN_PREFERENCE_GAIN = 0.0
MAX_EFE_RECOMPUTATION_ERROR = 1e-2


def _entropy(probabilities: list[float]) -> float:
    total = 0.0
    for p in probabilities:
        if p > 1e-15:
            total -= p * math.log(p)
    return total


def _normalized_entropy(probabilities: list[float]) -> float:
    n = len(probabilities)
    if n <= 1:
        return 0.0
    cleaned = [max(0.0, float(p)) for p in probabilities]
    total = sum(cleaned)
    if total <= 0:
        return 0.0
    normalized = [p / total for p in cleaned]
    return _entropy(normalized) / math.log(n)


def _softmax(values: list[float]) -> list[float]:
    if not values:
        return []
    m = max(values)
    exps = [math.exp(v - m) for v in values]
    s = sum(exps)
    return [e / s for e in exps]


_PROB_EPS = 1e-9
_DEFAULT_TOL = 1e-6


def _is_number(value: Any) -> bool:
    return isinstance(value, Real) and not isinstance(value, bool)


def _finite_number(value: Any, context: str) -> float:
    if not _is_number(value):
        raise ValueError(f"{context} must be a finite number, got {type(value).__name__}")
    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"{context} must be finite, got {number}")
    return number


def _sequence(value: Any, context: str) -> list[Any] | tuple[Any, ...]:
    if not isinstance(value, (list, tuple)):
        raise ValueError(f"{context} must be a list or tuple, got {type(value).__name__}")
    return value


def _probability_vector(value: Any, name: str, *, tol: float = _DEFAULT_TOL) -> list[float]:
    seq = _sequence(value, name)
    if len(seq) != 3:
        raise ValueError(f"{name} must have length 3, got {len(seq)}")
    out: list[float] = []
    for i, item in enumerate(seq):
        x = _finite_number(item, f"{name}[{i}]")
        if x < 0.0 or x > 1.0 + _PROB_EPS:
            raise ValueError(f"{name}[{i}]={x} must be a probability in [0, 1]")
        out.append(x)
    total = sum(out)
    if abs(total - 1.0) > tol:
        raise ValueError(f"{name} sums to {total}, expected 1")
    return out


def _additive_finite_row(value: Any, name: str) -> list[float]:
    seq = _sequence(value, name)
    if len(seq) != 3:
        raise ValueError(f"{name} must have length 3, got {len(seq)}")
    return [_finite_number(item, f"{name}[{i}]") for i, item in enumerate(seq)]


def _validate_abc(
    A: Any, B: Any, C: Any, *, tol: float = _DEFAULT_TOL
) -> tuple[list[list[float]], list[list[list[float]]], list[float]]:
    if not isinstance(A, (list, tuple)) or len(A) != 3:
        raise ValueError("A must be 3x3 (rows observations, columns hidden states)")
    A_rows: list[list[float]] = []
    for o, row in enumerate(A):
        if not isinstance(row, (list, tuple)) or len(row) != 3:
            raise ValueError("A must be 3x3 (rows observations, columns hidden states)")
        vals: list[float] = []
        for s, item in enumerate(row):
            x = _finite_number(item, f"A[{o},{s}]")
            if x < 0.0 or x > 1.0 + _PROB_EPS:
                raise ValueError(f"A[{o},{s}]={x} must be a probability in [0, 1]")
            vals.append(x)
        A_rows.append(vals)
    for s in range(3):
        col = sum(A_rows[o][s] for o in range(3))
        if abs(col - 1.0) > tol:
            raise ValueError(f"A column {s} sums to {col}, expected 1")

    if not isinstance(B, (list, tuple)) or len(B) != 3:
        raise ValueError("B must have 3 action slices")
    B_rows: list[list[list[float]]] = []
    for u, block in enumerate(B):
        if not isinstance(block, (list, tuple)) or len(block) != 3:
            raise ValueError(f"B[{u}] must be 3x3")
        block_rows: list[list[float]] = []
        for nxt, row in enumerate(block):
            if not isinstance(row, (list, tuple)) or len(row) != 3:
                raise ValueError(f"B[{u}] must be 3x3")
            vals = []
            for prev, item in enumerate(row):
                x = _finite_number(item, f"B[{u}][{nxt}][{prev}]")
                if x < 0.0 or x > 1.0 + _PROB_EPS:
                    raise ValueError(f"B[{u}][{nxt}][{prev}]={x} must be a probability in [0, 1]")
                vals.append(x)
            block_rows.append(vals)
        B_rows.append(block_rows)
    for u in range(3):
        for prev in range(3):
            col = sum(B_rows[u][nxt][prev] for nxt in range(3))
            if abs(col - 1.0) > tol:
                raise ValueError(f"B[{u}] column {prev} sums to {col}, expected 1")

    C_seq = _sequence(C, "C")
    if len(C_seq) != 3:
        raise ValueError(f"C must have length 3, got {len(C_seq)}")
    C_vals = [_finite_number(item, f"C[{i}]") for i, item in enumerate(C_seq)]
    return A_rows, B_rows, C_vals


def _coerce_and_validate_matrices(
    A: Any, B: Any, C: Any, D: Any, E: Any, *, tol: float = _DEFAULT_TOL
) -> tuple[
    list[list[float]],
    list[list[list[float]]],
    list[float],
    list[float],
    list[float],
]:
    A_rows, B_rows, C_vals = _validate_abc(A, B, C, tol=tol)
    D_vals = _probability_vector(D, "D", tol=tol)
    E_vals = _probability_vector(E, "E", tol=tol)
    return A_rows, B_rows, C_vals, D_vals, E_vals


def validate_matrices(
    A: list[list[float]],
    B: list[list[list[float]]],
    C: list[float],
    D: list[float],
    E: list[float],
    *,
    tol: float = 1e-6,
) -> None:
    """Validate the canonical 3x3x3 matrices (B is ``[action][next][previous]``).

    Fails closed on wrong shapes, non-numeric or non-finite entries, negative or
    out-of-range probabilities, non-unit column sums, and normalized vectors
    that do not sum to one. ``C`` is a finite log-preference vector and is
    neither normalized nor sign-constrained.
    """
    _coerce_and_validate_matrices(A, B, C, D, E, tol=tol)


def decompose_efe(
    A: list[list[float]],
    B: list[list[list[float]]],
    C: list[float],
    q: list[float],
    *,
    gamma: float = 16.0,
    E: list[float] | None = None,
) -> list[dict[str, float]]:
    """Return per-action expected utility, state information gain, and neg-EFE.

    Parameters follow the GNN convention:
      A[o][s] = P(o | s); B[u][s_next][s_prev] = P(s_next | s_prev, u);
      q[s] is the current posterior belief over hidden states.

    For each action:
      q(s')     = sum_s B[u][s'][s] q(s)
      q(o)      = sum_s' A[o][s'] q(s')
      EU(u)     = sum_o q(o) C[o]
      IG(u)     = I(S'; O) = sum_{s',o} q(s') A[o][s'] log(A[o][s'] / q(o))
      neg_efe   = EU(u) + IG(u)          (PyMDP 1.0 sign convention)
      q(pi=u)   ∝ E[u] exp(gamma * neg_efe(u))
    """
    A_rows, B_rows, C_vals = _validate_abc(A, B, C)
    q_vals = _probability_vector(q, "q")
    if E is None:
        E_vals = [1.0 / 3.0, 1.0 / 3.0, 1.0 / 3.0]
    else:
        E_vals = _probability_vector(E, "E")
    gamma_val = _finite_number(gamma, "gamma")

    rows: list[dict[str, float]] = []
    scores: list[float] = []
    for u in range(3):
        q_next = [0.0, 0.0, 0.0]
        for nxt in range(3):
            q_next[nxt] = sum(B_rows[u][nxt][prev] * q_vals[prev] for prev in range(3))
        q_obs = [sum(A_rows[o][s] * q_next[s] for s in range(3)) for o in range(3)]
        expected_utility = sum(q_obs[o] * C_vals[o] for o in range(3))
        info_gain = 0.0
        for s in range(3):
            for o in range(3):
                joint = A_rows[o][s] * q_next[s]
                if joint > 1e-15 and q_obs[o] > 1e-15:
                    info_gain += joint * math.log(A_rows[o][s] / q_obs[o])
        neg_efe = expected_utility + info_gain
        if not all(math.isfinite(x) for x in (expected_utility, info_gain, neg_efe)):
            raise ValueError(f"non-finite expected-free-energy terms for action {u}")
        rows.append(
            {
                "action": float(u),
                "expected_utility": expected_utility,
                "info_gain": info_gain,
                "neg_efe": neg_efe,
            }
        )
        scores.append(gamma_val * neg_efe + math.log(max(E_vals[u], 1e-15)))
    if any(not math.isfinite(score) for score in scores):
        raise ValueError("non-finite policy score in decompose_efe")
    probs = _softmax(scores)
    if any(not math.isfinite(p) for p in probs):
        raise ValueError("non-finite policy probability in decompose_efe")
    for u, row in enumerate(rows):
        row["policy_prob"] = probs[u]
    return rows


def _parse_action_series(simulation: Mapping[str, Any], key: str) -> list[int]:
    raw = simulation.get(key)
    if raw is None:
        raise ValueError(f"simulation must provide non-empty actions, observations and beliefs (missing {key})")
    seq = _sequence(raw, f"simulation.{key}")
    if not seq:
        raise ValueError("simulation must provide non-empty actions, observations and beliefs")
    out: list[int] = []
    for i, item in enumerate(seq):
        if not _is_number(item):
            raise ValueError(f"{key}[{i}] must be an integer in {{0,1,2}}, got {type(item).__name__}")
        number = float(item)
        if not math.isfinite(number) or not number.is_integer() or int(number) not in (0, 1, 2):
            raise ValueError(f"{key}[{i}]={item!r} must be an integer in {{0,1,2}}")
        out.append(int(number))
    return out


def _parse_beliefs(simulation: Mapping[str, Any]) -> list[list[float]]:
    raw = simulation.get("beliefs")
    if raw is None:
        raise ValueError("simulation must provide non-empty actions, observations and beliefs (missing beliefs)")
    seq = _sequence(raw, "simulation.beliefs")
    if not seq:
        raise ValueError("simulation must provide non-empty actions, observations and beliefs")
    return [_probability_vector(row, f"beliefs[{t}]") for t, row in enumerate(seq)]


def _parse_efe(simulation: Mapping[str, Any], T: int) -> list[list[float]]:
    key = "expected_free_energy"
    if key not in simulation or simulation.get(key) is None:
        raise ValueError(f"simulation is missing required field {key!r}")
    raw = simulation.get(key)
    if not isinstance(raw, list):
        raise ValueError(f"simulation.{key} must be a list of {T} length-3 rows")
    if len(raw) != T:
        raise ValueError(f"simulation.{key} has {len(raw)} rows, expected {T}")
    out: list[list[float]] = []
    for t, row in enumerate(raw):
        if not isinstance(row, list):
            raise ValueError(f"expected_free_energy[{t}] must be a list of length 3")
        out.append(_additive_finite_row(row, f"expected_free_energy[{t}]"))
    return out


def _parse_policy(simulation: Mapping[str, Any], T: int) -> list[list[float]]:
    key = "policy_posterior"
    if key not in simulation or simulation.get(key) is None:
        raise ValueError(f"simulation is missing required field {key!r}")
    raw = simulation.get(key)
    if not isinstance(raw, list):
        raise ValueError(f"simulation.{key} must be a list of {T} length-3 rows")
    if len(raw) != T:
        raise ValueError(f"simulation.{key} has {len(raw)} rows, expected {T}")
    out: list[list[float]] = []
    for t, row in enumerate(raw):
        if not isinstance(row, list):
            raise ValueError(f"policy_posterior[{t}] must be a list of length 3")
        out.append(_probability_vector(row, f"policy_posterior[{t}]"))
    return out


def compute_metrics(
    A: list[list[float]],
    B: list[list[list[float]]],
    C: list[float],
    D: list[float],
    E: list[float],
    simulation: dict[str, Any],
    *,
    gamma: float = 16.0,
) -> dict[str, Any]:
    """Compute active-inference diagnostics from matrices and a PyMDP simulation.

    Fails closed with ``ValueError`` on malformed, truncated, missing, or
    non-finite matrices, beliefs, actions, observations, expected-free-energy
    rows, or policy posteriors. Never computes EFE error over a subset of
    timesteps.
    """
    A_rows, B_rows, C_vals, D_vals, E_vals = _coerce_and_validate_matrices(A, B, C, D, E)
    gamma_val = _finite_number(gamma, "gamma")
    if not isinstance(simulation, Mapping):
        raise ValueError("simulation must be a mapping")
    actions = _parse_action_series(simulation, "actions")
    observations = _parse_action_series(simulation, "observations")
    beliefs = _parse_beliefs(simulation)
    T = len(actions)
    if len(observations) != T or len(beliefs) != T:
        raise ValueError("actions, observations and beliefs must have equal length")

    pymdp_neg_efe = _parse_efe(simulation, T)
    pymdp_policy = _parse_policy(simulation, T)

    chosen_eu: list[float] = []
    chosen_ig: list[float] = []
    chosen_neg_efe: list[float] = []
    efe_errors: list[float] = []
    policy_entropies: list[float] = []
    max_policy_probs: list[float] = []
    for t in range(T):
        rows = decompose_efe(A_rows, B_rows, C_vals, beliefs[t], gamma=gamma_val, E=E_vals)
        a = actions[t]
        eu = rows[a]["expected_utility"]
        ig = rows[a]["info_gain"]
        nef = rows[a]["neg_efe"]
        if not all(math.isfinite(x) for x in (eu, ig, nef)):
            raise ValueError(f"non-finite chosen EU/IG at timestep {t}")
        chosen_eu.append(eu)
        chosen_ig.append(ig)
        chosen_neg_efe.append(nef)
        error = max(abs(pymdp_neg_efe[t][u] - rows[u]["neg_efe"]) for u in range(3))
        if not math.isfinite(error):
            raise ValueError(f"non-finite EFE recomputation error at timestep {t}")
        efe_errors.append(error)
        pol = pymdp_policy[t]
        policy_entropies.append(_normalized_entropy(pol))
        max_policy_probs.append(max(pol))

    action_counts = [actions.count(u) for u in range(3)]
    observation_counts = [observations.count(o) for o in range(3)]
    distinct_actions = sum(1 for c in action_counts if c > 0)
    max_action_share = max(action_counts) / T
    switch_rate = (
        sum(1 for t in range(1, T) if actions[t] != actions[t - 1]) / (T - 1) if T > 1 else 0.0
    )

    prior_obs = [sum(A_rows[o][s] * D_vals[s] for s in range(3)) for o in range(3)]
    prior_expected_preference = sum(prior_obs[o] * C_vals[o] for o in range(3))
    mean_observed_preference = sum(C_vals[o] for o in observations) / T
    preference_gain = mean_observed_preference - prior_expected_preference

    belief_entropies = [_normalized_entropy(q) for q in beliefs]
    belief_entropy_initial = belief_entropies[0]
    belief_entropy_final = belief_entropies[-1]
    belief_entropy_mean = sum(belief_entropies) / T
    belief_entropy_reduction = belief_entropy_initial - belief_entropy_final

    max_efe_error = max(efe_errors)
    metrics: dict[str, Any] = {
        "source": "gnn_pymdp_inprocess",
        "timesteps": T,
        "actions": actions,
        "observations": observations,
        "action_counts": action_counts,
        "observation_counts": observation_counts,
        "distinct_actions": distinct_actions,
        "max_action_share": max_action_share,
        "action_entropy_normalized": _normalized_entropy([float(c) for c in action_counts]),
        "action_switch_rate": switch_rate,
        "mean_observed_preference": mean_observed_preference,
        "prior_expected_preference": prior_expected_preference,
        "preference_gain": preference_gain,
        "mean_chosen_expected_utility": sum(chosen_eu) / T,
        "mean_chosen_info_gain": sum(chosen_ig) / T,
        "mean_chosen_neg_efe": sum(chosen_neg_efe) / T,
        "policy_entropy_normalized_mean": sum(policy_entropies) / T,
        "max_policy_prob_mean": sum(max_policy_probs) / T,
        "belief_entropy_initial": belief_entropy_initial,
        "belief_entropy_final": belief_entropy_final,
        "belief_entropy_mean": belief_entropy_mean,
        "belief_entropy_reduction": belief_entropy_reduction,
        "efe_recomputation_max_abs_error": max_efe_error,
        "gamma": gamma_val,
    }
    finite_keys = (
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
    for key in finite_keys:
        if not math.isfinite(float(metrics[key])):
            raise ValueError(f"non-finite metric {key}")
    checks = {
        "distinct_actions": distinct_actions >= MIN_DISTINCT_ACTIONS,
        "max_action_share": max_action_share <= MAX_SINGLE_ACTION_SHARE,
        "preference_gain": preference_gain > MIN_PREFERENCE_GAIN,
        "efe_recomputed": max_efe_error <= MAX_EFE_RECOMPUTATION_ERROR,
    }
    metrics["checks"] = checks
    metrics["thresholds_passed"] = all(checks.values())
    return metrics


def run_gnn_simulation(
    model_path: Path,
    *,
    timesteps: int | None = None,
    seed: int | None = None,
    gamma: float | None = None,
) -> tuple[bool, dict[str, Any], dict[str, Any]]:
    """Parse a GNN model with the live GNN parser and run the PyMDP simulator.

    Requires an interpreter that can import the ``gnn`` package (use the GNN
    checkout's ``.venv/bin/python``). Returns ``(ok, simulation, spec)``.
    """
    from gnn.execute.pymdp.simulation import run_pymdp_simulation
    from gnn.render.pymdp.pymdp_renderer import parse_gnn_markdown

    path = Path(model_path).resolve()
    spec = parse_gnn_markdown(path.read_text(encoding="utf-8"), path)
    if spec is None:
        raise RuntimeError(f"GNN parser returned no spec for {path}")
    spec = copy.deepcopy(spec)
    params = spec.setdefault("model_parameters", {})
    if timesteps is not None:
        params["num_timesteps"] = int(timesteps)
    if seed is not None:
        params["random_seed"] = int(seed)
    if gamma is not None:
        params["gamma"] = float(gamma)
    tmpdir = Path(tempfile.mkdtemp(prefix="gnn_ai_score_"))
    try:
        ok, results = run_pymdp_simulation(spec, tmpdir)
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)
    return bool(ok), results, spec


def score_model(
    model_path: Path,
    *,
    timesteps: int | None = None,
    seed: int = 0,
    gamma: float | None = None,
) -> dict[str, Any]:
    """Run the real GNN PyMDP simulation and return active-inference metrics."""
    path = Path(model_path).resolve()
    try:
        ok, simulation, spec = run_gnn_simulation(
            path, timesteps=timesteps, seed=seed, gamma=gamma
        )
    except Exception as exc:  # noqa: BLE001
        return {"model_path": str(path), "ok": False, "error": str(exc), "thresholds_passed": False}
    if not ok:
        return {
            "model_path": str(path),
            "ok": False,
            "error": str(simulation.get("error", "PyMDP simulation failed")),
            "thresholds_passed": False,
        }
    init = spec.get("initialparameterization", {})
    params = spec.get("model_parameters", {})
    g = float(params.get("gamma", 16.0)) if gamma is None else float(gamma)
    try:
        metrics = compute_metrics(
            init["A"], init["B"], init["C"], init["D"], init["E"], simulation, gamma=g
        )
    except Exception as exc:  # noqa: BLE001
        return {
            "model_path": str(path),
            "ok": False,
            "error": f"metric computation failed: {exc}",
            "thresholds_passed": False,
        }
    return {
        "model_path": str(path),
        "model_name": spec.get("model_name", path.parent.name),
        "ok": True,
        "simulation_schema": simulation.get("schema_version"),
        "simulation_success": bool(simulation.get("success")),
        "metrics": metrics,
        "thresholds_passed": bool(metrics.get("thresholds_passed")),
    }


def dumps_scores(scores: list[dict[str, Any]]) -> str:
    return json.dumps(scores, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
