"""Tests for gate-independent state-contingency and normalized payoff metrics."""

from __future__ import annotations

import json
import math
import os
import statistics
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from gnn_a16z_2027 import state_contingency as sc  # noqa: E402

EVIDENCE = ROOT / "evidence"
STATE_SUMMARY = EVIDENCE / "state_contingency_summary.json"
NORMALIZED_SUMMARY = EVIDENCE / "normalized_metrics_summary.json"

# Synthetic 3x3x3 model with a known grid pattern.
# A = identity so IG(S';O) = H(S'). B0 = identity -> EU = C2 - C0;
# B1 = reverse permutation -> EU = C0 - C2 with the same IG as B0;
# B2 = reset to s0 -> EU = C[0] = -1 and IG = 0. With C = (-1, 0, 1) and
# uniform E: action 0 wins when q2 > q0, action 1 when q0 > q2 (ties at q0 = q2
# go to action 0), and action 2 never wins.
A_SYNTH = [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]]
B_SYNTH = [
    [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]],
    [[0.0, 0.0, 1.0], [0.0, 1.0, 0.0], [1.0, 0.0, 0.0]],
    [[1.0, 1.0, 1.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]],
]
C_SYNTH = [-1.0, 0.0, 1.0]
D_SYNTH = [1.0 / 3.0] * 3
E_SYNTH = [1.0 / 3.0] * 3

MODEL_FIXTURE = """# GNN Model: Fixture
## InitialParameterization
A={ (0.80, 0.15, 0.05), (0.15, 0.70, 0.15), (0.05, 0.15, 0.80) }
B={
  ( (0.70, 0.20, 0.10), (0.20, 0.60, 0.20), (0.10, 0.20, 0.70) ),
  ( (0.60, 0.25, 0.15), (0.25, 0.50, 0.25), (0.15, 0.25, 0.60) ),
  ( (0.50, 0.30, 0.20), (0.30, 0.40, 0.30), (0.20, 0.30, 0.50) )
}
C={(-2.0, 0.0, 3.0)}
D={(0.50, 0.30, 0.20)}
E={(0.34, 0.33, 0.33)}
## ModelParameters
b_tensor_order: action_next_state_previous_state
num_hidden_states: 3
num_obs: 3
num_actions: 3
"""


# ---------------------------------------------------------------------------
# Simplex grid and synthetic state contingency
# ---------------------------------------------------------------------------


def test_simplex_grid_default_has_231_unique_valid_points() -> None:
    points = sc.simplex_grid(0.05)
    assert len(points) == 231
    assert len({tuple(round(x, 12) for x in p) for p in points}) == 231
    for p in points:
        assert len(p) == 3
        assert all(x >= 0.0 for x in p)
        assert sum(p) == pytest.approx(1.0)
    assert sc.simplex_grid(0.1).__len__() == 66


def test_simplex_grid_rejects_invalid_step() -> None:
    with pytest.raises(ValueError):
        sc.simplex_grid(0.0)
    with pytest.raises(ValueError):
        sc.simplex_grid(0.03)


def test_synthetic_simplex_pattern_and_tie_handling() -> None:
    result = sc.analyze_simplex(
        A_SYNTH, B_SYNTH, C_SYNTH, D_SYNTH, E_SYNTH, gamma=16.0, step=0.05, tie_tolerance=1e-9
    )
    # 231 points: 11 have q0 == q2 (ties), leaving 110 with q2 > q0 and 110 with q0 > q2.
    assert result["grid_points"] == 231
    assert result["optimal_action_counts"] == [121, 110, 0]
    assert result["optimal_action_fractions"] == pytest.approx([121 / 231, 110 / 231, 0.0])
    assert result["n_optimal_actions"] == 2
    assert result["tie_points"] == 11
    assert result["all_actions_ever_optimal"] is False
    expected_entropy = -(
        (121 / 231) * math.log(121 / 231) + (110 / 231) * math.log(110 / 231)
    ) / math.log(3)
    assert result["simplex_action_entropy_normalized"] == pytest.approx(expected_entropy)
    # B0 and B1 have identical IG; B2 has zero IG. At mixed beliefs action 0/1
    # tie for best IG and at pure beliefs all three tie, so every point is an IG tie.
    assert result["best_ig_action_counts"] == [231, 0, 0]
    assert result["best_ig_action_fractions"] == pytest.approx([1.0, 0.0, 0.0])
    assert result["n_best_ig_actions"] == 1
    assert result["best_ig_tie_points"] == 231


def test_select_with_tie_uses_lowest_index_within_tolerance() -> None:
    assert sc._select_with_tie([0.4, 0.4, 0.2], 1e-9) == (0, True)
    assert sc._select_with_tie([0.4, 0.4 + 1e-10, 0.2], 1e-9) == (0, True)
    assert sc._select_with_tie([0.4, 0.41, 0.2], 1e-9) == (1, False)
    with pytest.raises(ValueError):
        sc._select_with_tie([], 1e-9)


def test_observed_rollout_facts_flags_unexercised_and_unexpected_actions() -> None:
    grid = sc.analyze_simplex(A_SYNTH, B_SYNTH, C_SYNTH, D_SYNTH, E_SYNTH)
    facts = sc.observed_rollout_facts(grid, [0, 1, 1, 1])
    assert facts["observed_action_counts"] == [1, 3, 0]
    assert facts["observed_distinct_actions"] == 2
    assert facts["observed_actions"] == [0, 1]
    assert facts["unused_actions"] == [2]
    assert facts["grid_optimal_actions"] == [0, 1]
    assert facts["grid_never_optimal_actions"] == [2]
    assert facts["never_observed_but_optimal_on_grid"] == []
    assert facts["never_optimal_on_grid_but_observed"] == []
    assert facts["observed_and_grid_optimal_actions"] == [0, 1]
    assert facts["grid_optimal_observed_fraction"] == pytest.approx(1.0)
    assert facts["observed_actions_grid_optimal_fraction"] == pytest.approx(1.0)

    unexercised = sc.observed_rollout_facts(grid, [0, 0, 0])
    assert unexercised["never_observed_but_optimal_on_grid"] == [1]
    assert unexercised["grid_optimal_observed_fraction"] == pytest.approx(0.5)

    surprising = sc.observed_rollout_facts(grid, [0, 2, 2])
    assert surprising["never_optimal_on_grid_but_observed"] == [2]
    assert surprising["observed_actions_grid_optimal_fraction"] == pytest.approx(0.5)


# ---------------------------------------------------------------------------
# Scale-free metric formulas, pairing, and v1 parsing
# ---------------------------------------------------------------------------


def test_normalize_entry_formulas_and_validation() -> None:
    entry = sc.normalize_entry(
        code="SYN",
        c_vector=[-2.0, 0.0, 3.0],
        preference_gain_raw=1.5,
        chosen_eu_raw=0.5,
    )
    assert entry["c_min"] == pytest.approx(-2.0)
    assert entry["c_max"] == pytest.approx(3.0)
    assert entry["c_range"] == pytest.approx(5.0)
    assert entry["c_mean"] == pytest.approx(1.0 / 3.0)
    assert entry["preference_gain_raw"] == pytest.approx(1.5)
    assert entry["preference_gain_normalized"] == pytest.approx(0.3)
    assert entry["chosen_eu_raw"] == pytest.approx(0.5)
    assert entry["chosen_eu_quantile"] == pytest.approx(0.5)

    with pytest.raises(sc.StateContingencyError):
        sc.normalize_entry(
            code="FLAT",
            c_vector=[1.0, 1.0, 1.0],
            preference_gain_raw=0.1,
            chosen_eu_raw=1.0,
        )


def test_paired_metric_block_deterministic_and_known() -> None:
    baseline = [1.0, 2.0, 3.0, 4.0]
    refined = [2.0, 4.0, 3.0, 8.0]
    first = sc.paired_metric_block(baseline, refined, resamples=500, rng_seed=11)
    second = sc.paired_metric_block(baseline, refined, resamples=500, rng_seed=11)
    diffs = [1.0, 2.0, 0.0, 4.0]
    assert first["n"] == 4
    assert first["baseline_mean"] == pytest.approx(2.5)
    assert first["refined_mean"] == pytest.approx(4.25)
    assert first["mean_diff"] == pytest.approx(1.75)
    assert first["sd_diff"] == pytest.approx(statistics.stdev(diffs))
    assert first["standardized_paired_effect"] == pytest.approx(
        1.75 / statistics.stdev(diffs)
    )
    assert first["hedges_g"] == pytest.approx(
        (1.75 / statistics.stdev(diffs)) * (1.0 - 3.0 / (4.0 * 3.0 - 1.0))
    )
    assert (first["n_up"], first["n_tie"], first["n_down"]) == (3, 1, 0)
    assert (first["n_positive"], first["n_zero"], first["n_negative"]) == (3, 1, 0)
    assert first["bootstrap_ci_95"] == second["bootstrap_ci_95"]
    assert first["bootstrap_ci_95"][0] <= first["mean_diff"] <= first["bootstrap_ci_95"][1]


def test_parse_model_c_vector_from_fixture() -> None:
    assert sc.parse_model_c_vector(MODEL_FIXTURE, code="FIX") == pytest.approx([-2.0, 0.0, 3.0])
    with pytest.raises(sc.StateContingencyError):
        sc.parse_model_c_vector("# not a GNN model", code="BAD")


def test_load_v1_fallback_mapping_from_committed_schema(tmp_path: Path) -> None:
    fixture = {
        "schema_version": "1.0",
        "source": {"v1_models_git_ref": "abc123"},
        "v1_c_ranges_fallback": {
            "M01": {"c_min": -2.0, "c_max": 2.0, "c_range": 4.0, "c_mean": 0.0}
        },
    }
    path = tmp_path / "normalized.json"
    path.write_text(json.dumps(fixture), encoding="utf-8")
    mapping, ref = sc.load_v1_fallback_mapping(path)
    assert ref == "abc123"
    assert mapping["M01"]["c_range"] == pytest.approx(4.0)
    assert mapping["M01"]["c_min"] == pytest.approx(-2.0)

    bad = {
        "v1_c_ranges_fallback": {
            "M01": {"c_min": -2.0, "c_max": 2.0, "c_range": 9.0}
        }
    }
    path.write_text(json.dumps(bad), encoding="utf-8")
    with pytest.raises(sc.StateContingencyError):
        sc.load_v1_fallback_mapping(path)


def test_compare_documents_ignores_volatile_fields() -> None:
    actual = {"generated_at": "later", "a": 1.0, "b": {"c": [1, 2]}}
    expected = {"generated_at": "earlier", "a": 1.0, "b": {"c": [1, 2]}}
    assert sc.compare_documents(actual, expected) == []
    actual["a"] = 1.000001
    mismatches = sc.compare_documents(actual, expected)
    assert len(mismatches) == 1
    assert "$.a" in mismatches[0]


def test_fallback_normalized_build_matches_committed_with_invalid_git_ref(
    tmp_path: Path,
) -> None:
    committed = json.loads(NORMALIZED_SUMMARY.read_text(encoding="utf-8"))
    fresh = sc.build_normalized_metrics(
        EVIDENCE,
        git_ref="refs/that/do/not/exist",
        v1_fallback_path=NORMALIZED_SUMMARY,
    )
    assert fresh["source"]["v1_c_fallback_used"] is True
    assert fresh["source"]["v1_c_source"] == "fallback_committed_mapping"
    assert fresh["models"]["M01"]["v1"]["c_range"] == pytest.approx(
        committed["models"]["M01"]["v1"]["c_range"]
    )
    assert fresh["models"]["M01"]["v1"]["chosen_eu_quantile"] == pytest.approx(
        committed["models"]["M01"]["v1"]["chosen_eu_quantile"]
    )
    # Only generated_at and the fallback provenance fields should differ.
    mismatches = sc.compare_documents(
        fresh,
        committed,
        ignore_keys=frozenset(
            {
                "generated_at",
                "v1_c_source",
                "v1_c_fallback_used",
                "v1_c_fallback_reason",
                "v1_models_git_ref",
                "v1_models_git_ref_requested",
            }
        ),
    )
    assert mismatches == []


# ---------------------------------------------------------------------------
# Real repository evidence checks
# ---------------------------------------------------------------------------


def test_real_state_contingency_summary_structure_and_expected_counts() -> None:
    data = json.loads(STATE_SUMMARY.read_text(encoding="utf-8"))
    assert data["schema_version"] == "1.0"
    assert data["source"]["gamma_default"] == 16.0
    assert data["source"]["simplex_step"] == pytest.approx(0.05)
    assert data["source"]["grid_points"] == 231
    assert len(data["models"]) == 46
    expected_codes = {f"M{i:02d}" for i in range(1, 47)}
    assert set(data["models"]) == expected_codes

    for code, entry in data["models"].items():
        assert entry["grid_points"] == 231, code
        counts = entry["optimal_action_counts"]
        fractions = entry["optimal_action_fractions"]
        assert 2 <= len(counts) <= 4 and sum(counts) == 231, code
        assert sum(fractions) == pytest.approx(1.0), code
        assert fractions == pytest.approx([c / 231 for c in counts]), code
        assert entry["n_optimal_actions"] == sum(1 for c in counts if c > 0), code
        assert 0.0 <= entry["simplex_action_entropy_normalized"] <= 1.0 + 1e-12, code
        assert entry["all_actions_ever_optimal"] == (entry["n_optimal_actions"] == len(counts)), code
        best_ig = entry["best_ig_action_counts"]
        assert sum(best_ig) == 231, code
        assert sum(entry["best_ig_action_fractions"]) == pytest.approx(1.0), code
        assert entry["n_best_ig_actions"] == sum(1 for c in best_ig if c > 0), code
        assert sum(entry["observed_action_counts"]) == entry["timesteps"], code
        assert entry["observed_distinct_actions"] == sum(
            1 for c in entry["observed_action_counts"] if c > 0
        ), code
        grid_opt = {u for u, c in enumerate(counts) if c > 0}
        observed = {u for u, c in enumerate(entry["observed_action_counts"]) if c > 0}
        assert entry["grid_optimal_actions"] == sorted(grid_opt), code
        assert entry["observed_actions"] == sorted(observed), code
        assert entry["unused_actions"] == sorted(set(range(len(counts))) - observed), code
        assert entry["never_observed_but_optimal_on_grid"] == sorted(grid_opt - observed), code
        assert entry["never_optimal_on_grid_but_observed"] == sorted(observed - grid_opt), code
        assert entry["tie_points"] >= 0 and entry["best_ig_tie_points"] >= 0, code

    agg = data["aggregates"]
    assert agg["models"] == 46
    assert agg["optimal_action_count_histogram"] == {"1": 0, "2": 15, "3": 24, "4": 7}
    assert agg["best_ig_action_count_histogram"] == {"1": 0, "2": 4, "3": 30, "4": 12}
    assert sum(agg["optimal_action_count_histogram"].values()) == 46
    assert sum(agg["best_ig_action_count_histogram"].values()) == 46
    assert agg["mean_n_optimal_actions"] == pytest.approx(2.8260869565217392)
    assert agg["mean_simplex_action_entropy_normalized"] == pytest.approx(
        0.5158553423906802
    )
    assert agg["models_with_effectively_single_optimal_action"] == []
    assert agg["models_with_never_optimal_on_grid_but_observed"] == []
    assert agg["models_with_zero_grid_optimal_but_observed"] == []
    assert agg["models_unexercised_grid_optimal_actions"] == [
        "M01", "M03", "M04", "M05", "M08", "M26", "M29", "M41", "M43", "M46"
    ]
    assert agg["unexercised_grid_optimal_actions_by_model"] == {
        "M01": [0],
        "M03": [3],
        "M04": [0],
        "M05": [3],
        "M08": [2],
        "M26": [0],
        "M29": [0],
        "M41": [1],
        "M43": [1],
        "M46": [1],
    }
    assert agg["observed_distinct_actions_histogram"] == {"1": 0, "2": 19, "3": 26, "4": 1}
    assert agg["mean_observed_distinct_actions"] == pytest.approx(2.608695652173913)
    assert agg["mean_grid_optimal_observed_fraction"] == pytest.approx(0.9384057971014492)

    assert len(data["groups"]) == 6
    assert sum(group["models"] for group in data["groups"].values()) == 46
    founder_hist = data["groups"]["The New Founder Class"]["optimal_action_count_histogram"]
    assert set(founder_hist) == {"1", "2", "3", "4"}
    assert sum(founder_hist.values()) == 8


def test_real_m01_and_m20_selected_values() -> None:
    data = json.loads(STATE_SUMMARY.read_text(encoding="utf-8"))
    m01 = data["models"]["M01"]
    assert m01["optimal_action_counts"] == [2, 187, 39, 3]
    assert m01["optimal_action_fractions"] == pytest.approx(
        [2 / 231, 187 / 231, 39 / 231, 3 / 231]
    )
    assert m01["n_optimal_actions"] == 4
    assert m01["simplex_action_entropy_normalized"] == pytest.approx(0.41038785829075775)
    assert m01["best_ig_action_counts"] == [26, 110, 3, 92]
    assert m01["observed_action_counts"] == [0, 9, 2, 1]
    assert m01["unused_actions"] == [0]
    assert m01["never_observed_but_optimal_on_grid"] == [0]

    # Recompute M01 directly from committed matrices and check it matches the summary.
    A, B, C, D, E, gamma, actions = sc.load_model_matrices("M01", EVIDENCE)
    recomputed = sc.analyze_simplex(A, B, C, D, E, gamma=gamma, step=0.05)
    assert recomputed["optimal_action_counts"] == m01["optimal_action_counts"]
    assert recomputed["best_ig_action_counts"] == m01["best_ig_action_counts"]
    assert recomputed["simplex_action_entropy_normalized"] == pytest.approx(
        m01["simplex_action_entropy_normalized"]
    )
    assert actions[:3] == [2, 1, 1]

    m20 = data["models"]["M20"]
    assert m20["optimal_action_counts"] == [26, 74, 131]
    assert m20["n_optimal_actions"] == 3
    assert m20["actions"] if "actions" in m20 else True
    assert m20["all_actions_ever_optimal"] is True
    assert m20["observed_action_counts"] == [4, 3, 3]
    assert m20["unused_actions"] == []
    assert m20["never_observed_but_optimal_on_grid"] == []
    assert m20["never_optimal_on_grid_but_observed"] == []


def test_real_normalized_metrics_summary_and_paired_values() -> None:
    data = json.loads(NORMALIZED_SUMMARY.read_text(encoding="utf-8"))
    assert data["schema_version"] == "1.0"
    source = data["source"]
    assert source["baseline_label"] == "v1_baseline"
    assert source["refined_label"] == "v2_refined"
    assert source["v1_models_git_ref"] == "00354ecda639ccd8873ba7b4b6b8a4f9ab0db164"
    assert source["v1_c_source"] == "git_show_idea_model_C_vector"
    assert source["bootstrap_resamples"] == 10_000
    assert source["bootstrap_rng_seed"] == 20261224
    assert len(data["models"]) == 46
    assert len(data["v1_c_ranges_fallback"]) == 46

    m01 = data["models"]["M01"]
    assert m01["v1"]["c_min"] == pytest.approx(-2.0)
    assert m01["v1"]["c_max"] == pytest.approx(2.0)
    assert m01["v1"]["c_range"] == pytest.approx(4.0)
    assert m01["v1"]["preference_gain_raw"] == pytest.approx(1.0766666666666667)
    assert m01["v1"]["preference_gain_normalized"] == pytest.approx(1.0766666666666667 / 4.0)
    assert m01["v1"]["chosen_eu_quantile"] == pytest.approx((1.0376543110976792 + 2.0) / 4.0)
    assert m01["v2"]["c_min"] == pytest.approx(-2.75)
    assert m01["v2"]["c_max"] == pytest.approx(3.1)
    assert m01["v2"]["c_range"] == pytest.approx(5.85)
    assert m01["v2"]["preference_gain_raw"] == pytest.approx(1.037262654166667)
    assert m01["v2"]["preference_gain_normalized"] == pytest.approx(1.037262654166667 / 5.85)
    assert m01["v2"]["chosen_eu_quantile"] == pytest.approx(
        (0.9767425349564486 + 2.75) / 5.85
    )

    paired = data["paired"]
    pg_norm = paired["preference_gain_normalized"]
    assert pg_norm["n"] == 46
    assert pg_norm["baseline_mean"] == pytest.approx(0.25271277918378093)
    assert pg_norm["refined_mean"] == pytest.approx(0.18162635010452685)
    assert pg_norm["mean_diff"] == pytest.approx(-0.07108642907925407)
    assert (pg_norm["n_up"], pg_norm["n_down"], pg_norm["n_tie"]) == (6, 40, 0)
    assert pg_norm["bootstrap_ci_95"][0] < pg_norm["mean_diff"] < pg_norm["bootstrap_ci_95"][1]
    assert pg_norm["standardized_paired_effect"] == pytest.approx(-1.0684284172651433)

    eu_q = paired["chosen_eu_quantile"]
    assert eu_q["baseline_mean"] == pytest.approx(0.7412483734228231)
    assert eu_q["refined_mean"] == pytest.approx(0.6033406704788772)
    assert (eu_q["n_up"], eu_q["n_down"], eu_q["n_tie"]) == (1, 45, 0)
    assert eu_q["mean_diff"] == pytest.approx(-0.13790770294394597)

    raw_pg = paired["preference_gain_raw"]
    assert raw_pg["baseline_mean"] == pytest.approx(1.1282153692201518)
    assert raw_pg["refined_mean"] == pytest.approx(1.025566873563085)
    assert (raw_pg["n_up"], raw_pg["n_down"], raw_pg["n_tie"]) == (18, 28, 0)

    raw_eu = paired["chosen_eu_raw"]
    assert raw_eu["baseline_mean"] == pytest.approx(1.0971067308465976)
    assert raw_eu["refined_mean"] == pytest.approx(0.7122764644718904)
    assert (raw_eu["n_up"], raw_eu["n_down"], raw_eu["n_tie"]) == (9, 37, 0)

    c_range = paired["c_range"]
    assert c_range["baseline_mean"] == pytest.approx(4.39891304347826)
    assert c_range["refined_mean"] == pytest.approx(5.642391304347826)
    assert (c_range["n_up"], c_range["n_down"], c_range["n_tie"]) == (36, 8, 2)

    decomposition = data["decomposition"]
    assert decomposition["raw_preference_gain_drop"] == pytest.approx(
        -0.10264849565706698
    )
    assert decomposition["counterfactual_v2_pg_norm_at_v1_c_range"] == pytest.approx(
        0.8069256867180642
    )
    assert decomposition["within_model_normalized_contribution_at_v1_scale"] == pytest.approx(
        -0.32128968250208767
    )
    assert decomposition["c_scale_contribution_at_v2_normalized_pg"] == pytest.approx(
        0.21864118684502068
    )
    assert (
        decomposition["within_model_normalized_contribution_at_v1_scale"]
        + decomposition["c_scale_contribution_at_v2_normalized_pg"]
    ) == pytest.approx(decomposition["raw_preference_gain_drop"])
    assert decomposition["alternative_c_scale_contribution_at_v1_normalized_pg"] == pytest.approx(
        0.28753355923014384
    )
    assert decomposition["shapley_c_scale_contribution"] == pytest.approx(
        0.2530873730375823
    )
    assert decomposition["correlation_delta_pg_raw_vs_delta_c_range"] == pytest.approx(
        0.6582782450470986
    )


def test_module_imports_without_gnn_or_numpy() -> None:
    code = (
        "import sys; sys.modules['gnn'] = None; sys.modules['numpy'] = None; "
        "import gnn_a16z_2027.state_contingency as sc; "
        "assert len(sc.simplex_grid(0.05)) == 231"
    )
    env = dict(os.environ)
    env["PYTHONPATH"] = str(SRC) + os.pathsep + env.get("PYTHONPATH", "")
    subprocess.run([sys.executable, "-c", code], check=True, env=env)
