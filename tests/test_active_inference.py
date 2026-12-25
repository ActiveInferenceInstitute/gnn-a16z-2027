"""Tests for the Active Inference diagnostics and scorer."""

from __future__ import annotations

import math

import pytest

from gnn_a16z_2027.active_inference import (
    compute_metrics,
    decompose_efe,
    score_model,
    validate_matrices,
)
from gnn_a16z_2027.paths import model_path

A = [[0.8, 0.1, 0.1], [0.1, 0.8, 0.1], [0.1, 0.1, 0.8]]
B = [
    # Action 0 collapses to hidden state 0.
    [[1.0, 1.0, 1.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]],
    # Action 1 collapses to hidden state 1.
    [[0.0, 0.0, 0.0], [1.0, 1.0, 1.0], [0.0, 0.0, 0.0]],
    # Action 2 preserves the current belief (identity transition), so the
    # observation is informative about the still-uncertain hidden state.
    [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]],
]
C = [-1.0, 0.0, 1.0]
D = [1 / 3, 1 / 3, 1 / 3]
E = [1 / 3, 1 / 3, 1 / 3]


def test_validate_matrices_accepts_canonical_and_rejects_bad_columns():
    validate_matrices(A, B, C, D, E)
    bad_a = [[0.8, 0.1, 0.1], [0.1, 0.8, 0.1], [0.1, 0.1, 0.8]]
    bad_a[0][0] = 0.9
    with pytest.raises(ValueError, match="A column 0"):
        validate_matrices(bad_a, B, C, D, E)
    bad_b = [[row[:] for row in block] for block in B]
    bad_b[1][0][0] = 0.2
    with pytest.raises(ValueError, match="B\\[1\\] column 0"):
        validate_matrices(A, bad_b, C, D, E)


def test_decompose_efe_matches_hand_computed_values():
    q = [0.2, 0.3, 0.5]
    rows = decompose_efe(A, B, C, q, gamma=16.0, E=E)
    assert len(rows) == 3
    assert math.isclose(sum(r["policy_prob"] for r in rows), 1.0)
    # Action 2 preserves q = [0.2, 0.3, 0.5]; it is both the most preferred and
    # the only action that resolves uncertainty (identity transition).
    r2 = rows[2]
    q_obs = [sum(A[o][s] * q[s] for s in range(3)) for o in range(3)]
    assert math.isclose(sum(q_obs), 1.0)
    eu = sum(q_obs[o] * C[o] for o in range(3))
    ig = sum(
        q[s] * A[o][s] * math.log(A[o][s] / q_obs[o])
        for s in range(3)
        for o in range(3)
    )
    assert math.isclose(r2["expected_utility"], eu, abs_tol=1e-12)
    assert math.isclose(r2["info_gain"], ig, abs_tol=1e-12)
    assert ig > 0
    assert math.isclose(r2["neg_efe"], eu + ig, abs_tol=1e-12)
    assert r2["info_gain"] > rows[0]["info_gain"]
    assert r2["info_gain"] > rows[1]["info_gain"]
    assert r2["policy_prob"] > rows[0]["policy_prob"]
    assert r2["policy_prob"] > rows[1]["policy_prob"]


def _synthetic_simulation(actions: list[int], observations: list[int], beliefs: list[list[float]]):
    efe_rows = []
    policy_rows = []
    for q in beliefs:
        rows = decompose_efe(A, B, C, q, gamma=16.0, E=E)
        efe_rows.append([r["neg_efe"] for r in rows])
        policy_rows.append([r["policy_prob"] for r in rows])
    return {
        "actions": actions,
        "observations": observations,
        "beliefs": beliefs,
        "expected_free_energy": efe_rows,
        "policy_posterior": policy_rows,
    }


def test_compute_metrics_detects_degenerate_single_action_policy():
    T = 6
    beliefs = [[0.2, 0.3, 0.5]] * T
    sim = _synthetic_simulation([2] * T, [2] * T, beliefs)
    m = compute_metrics(A, B, C, D, E, sim)
    assert m["action_counts"] == [0, 0, T]
    assert m["distinct_actions"] == 1
    assert m["max_action_share"] == 1.0
    assert m["action_entropy_normalized"] == 0.0
    assert m["efe_recomputation_max_abs_error"] < 1e-12
    assert m["preference_gain"] > 0
    assert m["thresholds_passed"] is False


def test_compute_metrics_rewards_action_diversity_and_tracks_epistemic_value():
    actions = [0, 1, 2, 0, 1, 2]
    observations = [0, 1, 2, 0, 1, 2]
    beliefs = [[0.7, 0.2, 0.1], [0.2, 0.6, 0.2], [0.1, 0.2, 0.7]] * 2
    sim = _synthetic_simulation(actions, observations, beliefs)
    m = compute_metrics(A, B, C, D, E, sim)
    assert m["action_counts"] == [2, 2, 2]
    assert m["distinct_actions"] == 3
    assert math.isclose(m["max_action_share"], 2 / 6)
    assert math.isclose(m["action_entropy_normalized"], 1.0)
    assert m["efe_recomputation_max_abs_error"] < 1e-12
    assert m["mean_chosen_info_gain"] > 0
    # Chosen actions include epistemic/pragmatic tradeoffs rather than one fixed action.
    assert m["action_switch_rate"] > 0


def test_compute_metrics_requires_matching_lengths():
    sim = _synthetic_simulation([2, 2], [2, 2], [[0.2, 0.3, 0.5]])
    with pytest.raises(ValueError, match="equal length"):
        compute_metrics(A, B, C, D, E, sim)


def test_m01_passes_active_inference_thresholds_with_real_gnn_when_available():
    try:
        import gnn  # noqa: F401
    except Exception:
        pytest.skip("GNN Python/PyMDP environment not the active interpreter")
    score = score_model(model_path("M01"))
    assert score.get("ok"), score
    assert score["metrics"]["efe_recomputation_max_abs_error"] <= 1e-2
    assert score["thresholds_passed"], score["metrics"]
