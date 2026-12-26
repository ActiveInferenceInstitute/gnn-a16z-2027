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


# ---------------------------------------------------------------------------
# Hardening regression tests (fail-closed metric integrity)
# ---------------------------------------------------------------------------


def test_validate_matrices_rejects_nonfinite_negative_and_bad_shapes():
    validate_matrices(A, B, C, D, E)

    for bad_value in (float("nan"), float("inf"), float("-inf"), "0.5", None):
        bad_a = [[0.78, 0.11, 0.11], [0.11, 0.78, 0.11], [bad_value, 0.11, 0.78]]
        with pytest.raises(ValueError):
            validate_matrices(bad_a, B, C, D, E)

    # Negative entry with column sum still 1 must fail.
    negative_a = [[-0.5, 0.11, 0.11], [1.0, 0.78, 0.11], [0.5, 0.11, 0.78]]
    with pytest.raises(ValueError, match="probability"):
        validate_matrices(negative_a, B, C, D, E)

    too_large = [[1.5, 0.11, 0.11], [-0.5, 0.78, 0.11], [0.0, 0.11, 0.78]]
    with pytest.raises(ValueError):
        validate_matrices(too_large, B, C, D, E)

    zero_col = [row[:] for row in A]
    for o in range(3):
        zero_col[o][0] = 0.0
    with pytest.raises(ValueError, match="A column 0"):
        validate_matrices(zero_col, B, C, D, E)

    zeros_b = [[row[:] for row in block] for block in B]
    for nxt in range(3):
        zeros_b[0][nxt][0] = 0.0
    with pytest.raises(ValueError, match="B\\[0\\] column 0"):
        validate_matrices(A, zeros_b, C, D, E)

    transposed_b = [[row[:] for row in block] for block in B]
    transposed_b[0] = [[transposed_b[0][prev][nxt] for prev in range(3)] for nxt in range(3)]
    with pytest.raises(ValueError, match="B\\[0\\] column"):
        validate_matrices(A, transposed_b, C, D, E)

    with pytest.raises(ValueError, match="A column"):
        validate_matrices([[1.0, 0.0]], B, C, D, E)
    with pytest.raises(ValueError, match="B\\[0\\] must have 3 next-state rows"):
        validate_matrices(A, [B[0][:2], B[1], B[2]], C, D, E)
    with pytest.raises(ValueError, match="C must have length 3"):
        validate_matrices(A, B, [0.0, 1.0], D, E)
    with pytest.raises(ValueError):
        validate_matrices(A, B, [float("nan"), 0.0, 1.0], D, E)
    with pytest.raises(ValueError, match="D"):
        validate_matrices(A, B, C, [0.5, 0.5, -0.1], E)
    with pytest.raises(ValueError, match="D"):
        validate_matrices(A, B, C, [0.5, 0.5, 0.5], E)
    with pytest.raises(ValueError, match="E"):
        validate_matrices(A, B, C, D, [0.5, 0.5, 0.2])


def test_decompose_efe_rejects_bad_belief_and_habit_inputs():
    for bad_q in (
        [0.5, 0.5],
        [0.5, 0.5, 0.5],
        [0.5, 0.5, -0.1],
        [float("nan"), 0.5, 0.5],
        [float("inf"), 0.0, 0.0],
        ["0.5", 0.25, 0.25],
    ):
        with pytest.raises(ValueError):
            decompose_efe(A, B, C, bad_q)
    for bad_e in ([0.5, 0.5, 0.5], [0.5, 0.5, -0.1], [1.0, float("nan"), 0.0]):
        with pytest.raises(ValueError):
            decompose_efe(A, B, C, [0.2, 0.3, 0.5], E=bad_e)
    with pytest.raises(ValueError, match="gamma"):
        decompose_efe(A, B, C, [0.2, 0.3, 0.5], gamma=float("nan"))


def test_compute_metrics_fails_on_truncated_or_overlong_efe():
    T = 4
    beliefs = [[0.2, 0.3, 0.5]] * T
    sim = _synthetic_simulation([2, 1, 0, 2], [2, 1, 0, 2], beliefs)
    compute_metrics(A, B, C, D, E, sim)

    truncated = dict(sim)
    truncated["expected_free_energy"] = [sim["expected_free_energy"][0]]
    with pytest.raises(ValueError, match="expected_free_energy"):
        compute_metrics(A, B, C, D, E, truncated)

    overlong = dict(sim)
    overlong["expected_free_energy"] = sim["expected_free_energy"] + [sim["expected_free_energy"][0]]
    with pytest.raises(ValueError, match="expected_free_energy"):
        compute_metrics(A, B, C, D, E, overlong)

    short_policy = dict(sim)
    short_policy["policy_posterior"] = sim["policy_posterior"][:-1]
    with pytest.raises(ValueError, match="policy_posterior"):
        compute_metrics(A, B, C, D, E, short_policy)

    bad_row = dict(sim)
    bad_row["expected_free_energy"] = [list(row) for row in sim["expected_free_energy"]]
    bad_row["expected_free_energy"][1] = bad_row["expected_free_energy"][1][:2]
    with pytest.raises(ValueError, match="length 3"):
        compute_metrics(A, B, C, D, E, bad_row)

    nonlist = dict(sim)
    nonlist["expected_free_energy"] = "not-a-list"
    with pytest.raises(ValueError, match="expected_free_energy"):
        compute_metrics(A, B, C, D, E, nonlist)


def test_compute_metrics_fails_on_missing_efe_or_policy():
    T = 3
    beliefs = [[0.2, 0.3, 0.5]] * T
    sim = _synthetic_simulation([2, 1, 0], [2, 1, 0], beliefs)
    missing_efe = dict(sim)
    del missing_efe["expected_free_energy"]
    with pytest.raises(ValueError, match="expected_free_energy"):
        compute_metrics(A, B, C, D, E, missing_efe)

    none_efe = dict(sim)
    none_efe["expected_free_energy"] = None
    with pytest.raises(ValueError, match="expected_free_energy"):
        compute_metrics(A, B, C, D, E, none_efe)

    missing_policy = dict(sim)
    del missing_policy["policy_posterior"]
    with pytest.raises(ValueError, match="policy_posterior"):
        compute_metrics(A, B, C, D, E, missing_policy)


@pytest.mark.parametrize("bad_value", [float("nan"), float("inf"), float("-inf")])
def test_compute_metrics_fails_on_nonfinite_efe_after_finite_row(bad_value):
    T = 4
    beliefs = [[0.2, 0.3, 0.5]] * T
    sim = _synthetic_simulation([2, 1, 0, 2], [2, 1, 0, 2], beliefs)
    sim["expected_free_energy"] = [list(row) for row in sim["expected_free_energy"]]
    sim["expected_free_energy"][1] = [bad_value, 0.0, 0.0]
    with pytest.raises(ValueError):
        compute_metrics(A, B, C, D, E, sim)


def test_compute_metrics_fails_on_nonfinite_or_unnormalized_beliefs_and_policy():
    T = 4
    beliefs = [[0.2, 0.3, 0.5]] * T
    base = _synthetic_simulation([2, 1, 0, 2], [2, 1, 0, 2], beliefs)

    for bad_belief in (
        [float("nan"), float("nan"), float("nan")],
        [0.5, 0.5, 0.5],
        [0.5, 0.5, -0.1],
        [0.2, 0.3],
    ):
        sim = {k: ([list(v) for v in val] if k == "beliefs" else val) for k, val in base.items()}
        sim["beliefs"][1] = bad_belief
        with pytest.raises(ValueError, match="beliefs"):
            compute_metrics(A, B, C, D, E, sim)

    for bad_policy in (
        [float("nan"), 0.0, 0.0],
        [float("inf"), 0.0, 0.0],
        [0.5, 0.5, 0.5],
        [0.5, 0.6, -0.1],
        [0.2, 0.3],
    ):
        sim = {k: ([list(v) for v in val] if k == "policy_posterior" else val) for k, val in base.items()}
        sim["policy_posterior"][0] = bad_policy
        with pytest.raises(ValueError, match="policy_posterior"):
            compute_metrics(A, B, C, D, E, sim)


def test_compute_metrics_rejects_bad_actions_observations_and_lengths():
    T = 3
    beliefs = [[0.2, 0.3, 0.5]] * T
    base = _synthetic_simulation([2, 1, 0], [2, 1, 0], beliefs)

    for key, bad in (
        ("actions", [2, 1, 3]),
        ("actions", [2, 1, -1]),
        ("actions", [2, 1, 1.5]),
        ("actions", [2, 1, "0"]),
        ("observations", [2, 1, 3]),
        ("observations", [2, 1, float("nan")]),
    ):
        sim = dict(base)
        sim[key] = bad
        with pytest.raises(ValueError):
            compute_metrics(A, B, C, D, E, sim)

    empty = dict(base, actions=[], observations=[], beliefs=[])
    with pytest.raises(ValueError, match="non-empty"):
        compute_metrics(A, B, C, D, E, empty)


def test_valid_official_m01_evidence_still_passes():
    import json

    from gnn_a16z_2027.paths import ROOT

    extracted_path = ROOT / "evidence" / "models" / "M01" / "extracted.json"
    simulation_path = ROOT / "evidence" / "models" / "M01" / "simulation.json"
    if not extracted_path.is_file() or not simulation_path.is_file():
        pytest.skip("committed M01 evidence not present")
    extracted = json.loads(extracted_path.read_text(encoding="utf-8"))
    simulation = json.loads(simulation_path.read_text(encoding="utf-8"))
    data = extracted["data"]
    params = simulation.get("model_parameters") or {}
    gamma = float(params.get("gamma", 16.0))
    metrics = compute_metrics(
        data["A_matrix"],
        data["B_matrix"],
        data["C_vector"],
        data["D_vector"],
        data["E_vector"],
        simulation,
        gamma=gamma,
    )
    assert metrics["thresholds_passed"] is True
    assert metrics["efe_recomputation_max_abs_error"] <= 1e-2
    assert metrics["timesteps"] == len(simulation["actions"])
