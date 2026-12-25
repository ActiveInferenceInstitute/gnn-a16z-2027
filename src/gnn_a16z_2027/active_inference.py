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


def _vector(value: Any, name: str) -> list[float]:
    arr = [float(x) for x in value]
    if not arr:
        raise ValueError(f"{name} must be non-empty")
    if any(x < -1e-12 for x in arr):
        raise ValueError(f"{name} contains negative entries")
    return arr


def validate_matrices(
    A: list[list[float]],
    B: list[list[list[float]]],
    C: list[float],
    D: list[float],
    E: list[float],
    *,
    tol: float = 1e-6,
) -> None:
    """Validate the canonical 3x3x3 matrices (B is ``[action][next][previous]``)."""
    if len(A) != 3 or any(len(row) != 3 for row in A):
        raise ValueError("A must be 3x3 (rows observations, columns hidden states)")
    for s in range(3):
        col = sum(float(A[o][s]) for o in range(3))
        if abs(col - 1.0) > tol:
            raise ValueError(f"A column {s} sums to {col}, expected 1")
    if len(B) != 3:
        raise ValueError("B must have 3 action slices")
    for u in range(3):
        if len(B[u]) != 3 or any(len(row) != 3 for row in B[u]):
            raise ValueError(f"B[{u}] must be 3x3")
        for prev in range(3):
            col = sum(float(B[u][nxt][prev]) for nxt in range(3))
            if abs(col - 1.0) > tol:
                raise ValueError(f"B[{u}] column {prev} sums to {col}, expected 1")
    for name, vec in (("C", C), ("D", D), ("E", E)):
        if len(vec) != 3:
            raise ValueError(f"{name} must have length 3")
    for name, vec in (("D", D), ("E", E)):
        if any(float(x) < -tol for x in vec):
            raise ValueError(f"{name} must be nonnegative")
        s = sum(float(x) for x in vec)
        if abs(s - 1.0) > tol:
            raise ValueError(f"{name} sums to {s}, expected 1")
    if any(float(x) < -tol for x in C):
        # C entries are log preferences and may be negative; this branch only
        # exists to document that C is not normalized. Non-numeric values fail
        # during conversion above.
        pass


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
    if E is None:
        E = [1.0 / 3.0, 1.0 / 3.0, 1.0 / 3.0]
    rows: list[dict[str, float]] = []
    scores: list[float] = []
    for u in range(3):
        q_next = [0.0, 0.0, 0.0]
        for nxt in range(3):
            q_next[nxt] = sum(float(B[u][nxt][prev]) * float(q[prev]) for prev in range(3))
        q_obs = [sum(float(A[o][s]) * q_next[s] for s in range(3)) for o in range(3)]
        expected_utility = sum(q_obs[o] * float(C[o]) for o in range(3))
        info_gain = 0.0
        for s in range(3):
            for o in range(3):
                joint = float(A[o][s]) * q_next[s]
                if joint > 1e-15 and q_obs[o] > 1e-15:
                    info_gain += joint * math.log(float(A[o][s]) / q_obs[o])
        neg_efe = expected_utility + info_gain
        rows.append(
            {
                "action": float(u),
                "expected_utility": expected_utility,
                "info_gain": info_gain,
                "neg_efe": neg_efe,
            }
        )
        scores.append(gamma * neg_efe + math.log(max(float(E[u]), 1e-15)))
    probs = _softmax(scores)
    for u, row in enumerate(rows):
        row["policy_prob"] = probs[u]
    return rows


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
    """Compute active-inference diagnostics from matrices and a PyMDP simulation."""
    A = [[float(x) for x in row] for row in A]
    B = [[[float(x) for x in row] for row in block] for block in B]
    C = [float(x) for x in C]
    D = [float(x) for x in D]
    E = [float(x) for x in E]
    validate_matrices(A, B, C, D, E)

    actions = [int(a) for a in simulation.get("actions", [])]
    observations = [int(o) for o in simulation.get("observations", [])]
    beliefs = [[float(x) for x in q] for q in simulation.get("beliefs", [])]
    if not actions or not observations or not beliefs:
        raise ValueError("simulation must provide non-empty actions, observations and beliefs")
    T = len(actions)
    if len(observations) != T or len(beliefs) != T:
        raise ValueError("actions, observations and beliefs must have equal length")
    if any(a not in (0, 1, 2) for a in actions) or any(o not in (0, 1, 2) for o in observations):
        raise ValueError("actions and observations must be in {0,1,2}")

    pymdp_neg_efe = simulation.get("expected_free_energy") or []
    pymdp_policy = simulation.get("policy_posterior") or []

    chosen_eu: list[float] = []
    chosen_ig: list[float] = []
    chosen_neg_efe: list[float] = []
    efe_errors: list[float] = []
    policy_entropies: list[float] = []
    max_policy_probs: list[float] = []
    for t in range(T):
        rows = decompose_efe(A, B, C, beliefs[t], gamma=gamma, E=E)
        a = actions[t]
        chosen_eu.append(rows[a]["expected_utility"])
        chosen_ig.append(rows[a]["info_gain"])
        chosen_neg_efe.append(rows[a]["neg_efe"])
        if t < len(pymdp_neg_efe) and isinstance(pymdp_neg_efe[t], (list, tuple)):
            efe_errors.append(
                max(abs(float(pymdp_neg_efe[t][u]) - rows[u]["neg_efe"]) for u in range(3))
            )
        if t < len(pymdp_policy) and isinstance(pymdp_policy[t], (list, tuple)):
            pol = [float(x) for x in pymdp_policy[t]]
            policy_entropies.append(_normalized_entropy(pol))
            max_policy_probs.append(max(pol) if pol else 0.0)
        else:
            pol = [rows[u]["policy_prob"] for u in range(3)]
            policy_entropies.append(_normalized_entropy(pol))
            max_policy_probs.append(max(pol))

    action_counts = [actions.count(u) for u in range(3)]
    observation_counts = [observations.count(o) for o in range(3)]
    distinct_actions = sum(1 for c in action_counts if c > 0)
    max_action_share = max(action_counts) / T
    switch_rate = (
        sum(1 for t in range(1, T) if actions[t] != actions[t - 1]) / (T - 1) if T > 1 else 0.0
    )

    prior_obs = [sum(A[o][s] * D[s] for s in range(3)) for o in range(3)]
    prior_expected_preference = sum(prior_obs[o] * C[o] for o in range(3))
    mean_observed_preference = sum(C[o] for o in observations) / T
    preference_gain = mean_observed_preference - prior_expected_preference

    belief_entropies = [_normalized_entropy(q) for q in beliefs]
    belief_entropy_initial = belief_entropies[0]
    belief_entropy_final = belief_entropies[-1]
    belief_entropy_mean = sum(belief_entropies) / T
    belief_entropy_reduction = belief_entropy_initial - belief_entropy_final

    max_efe_error = max(efe_errors) if efe_errors else None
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
        "gamma": gamma,
    }
    checks = {
        "distinct_actions": distinct_actions >= MIN_DISTINCT_ACTIONS,
        "max_action_share": max_action_share <= MAX_SINGLE_ACTION_SHARE,
        "preference_gain": preference_gain > MIN_PREFERENCE_GAIN,
        "efe_recomputed": max_efe_error is not None and max_efe_error <= MAX_EFE_RECOMPUTATION_ERROR,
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
    return json.dumps(scores, ensure_ascii=False, indent=2) + "\n"
