"""Tests for the v3 robustness, sensitivity, and paired-effect layer.

The perturbation, aggregation, and paired-statistics tests are pure Python and
run without the GNN package. The seed-0 reproduction test is a small real GNN
integration check and skips cleanly when GNN/PyMDP is unavailable.
"""

from __future__ import annotations

import json
import statistics
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from gnn_a16z_2027 import robustness as rb  # noqa: E402
from gnn_a16z_2027.active_analysis import CHECK_KEYS  # noqa: E402
from gnn_a16z_2027.active_inference import validate_matrices  # noqa: E402
from gnn_a16z_2027.paths import model_path  # noqa: E402

EVIDENCE = ROOT / "evidence"
ACTIVE_SUMMARY = EVIDENCE / "active_inference_summary.json"
BASELINE_SUMMARY = EVIDENCE / "baseline_v1_active_inference.json"
ROBUSTNESS_SUMMARY = EVIDENCE / "robustness_summary.json"

A = [[0.8, 0.1, 0.1], [0.1, 0.8, 0.1], [0.1, 0.1, 0.8]]
B = [
    [[0.7, 0.2, 0.1], [0.2, 0.6, 0.2], [0.1, 0.2, 0.7]],
    [[0.6, 0.25, 0.15], [0.25, 0.5, 0.25], [0.15, 0.25, 0.6]],
    [[0.5, 0.3, 0.2], [0.3, 0.4, 0.3], [0.2, 0.3, 0.5]],
]
C = [-1.0, 0.0, 1.0]
D = [1 / 3, 1 / 3, 1 / 3]
E = [0.4, 0.3, 0.3]

IDEAS = [
    {"code": "M01", "number": 1, "section": "Group X", "part": 1},
    {"code": "M02", "number": 2, "section": "Group X", "part": 1},
    {"code": "M03", "number": 3, "section": "Group Y", "part": 2},
]


def make_metrics(
    code: str = "M01",
    *,
    distinct: int = 2,
    passed: bool = True,
    checks: dict[str, bool] | None = None,
    preference_gain: float = 1.0,
    entropy: float = 0.5,
    max_share: float = 0.5,
    info_gain: float = 0.2,
    switch_rate: float = 0.4,
) -> dict:
    metrics: dict[str, object] = {key: 0.0 for key in rb.NUMERIC_METRIC_KEYS}
    metrics.update(
        {
            "timesteps": 12,
            "action_counts": [4, 4, 4],
            "observation_counts": [4, 4, 4],
            "gamma": 16.0,
        }
    )
    metrics["distinct_actions"] = float(distinct)
    metrics["max_action_share"] = max_share
    metrics["action_entropy_normalized"] = entropy
    metrics["action_switch_rate"] = switch_rate
    metrics["preference_gain"] = preference_gain
    metrics["mean_chosen_info_gain"] = info_gain
    metrics["mean_chosen_expected_utility"] = 0.5
    metrics["mean_chosen_neg_efe"] = 0.7
    metrics["policy_entropy_normalized_mean"] = 0.4
    metrics["belief_entropy_reduction"] = 0.1
    if checks is None:
        checks = {key: passed for key in CHECK_KEYS}
    metrics["checks"] = dict(checks)
    metrics["thresholds_passed"] = all(checks.values())
    metrics["code"] = code
    return metrics


# ---------------------------------------------------------------------------
# Perturbation transforms
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("condition", list(rb.ALL_CONDITIONS))
def test_every_condition_preserves_matrix_contract(condition: str) -> None:
    A2, B2, C2, D2, E2, gamma = rb.perturb_matrices(A, B, C, D, E, condition, gamma=16.0)
    validate_matrices(A2, B2, C2, D2, E2)  # raises on any normalization violation
    assert gamma > 0
    if condition == rb.BASELINE_CONDITION:
        assert (A2, B2, C2, D2, E2) == (A, B, C, D, E)


@pytest.mark.parametrize(
    ("condition", "factor"),
    [("c_scale_0.5", 0.5), ("c_scale_1.5", 1.5)],
)
def test_c_scale_multiplies_every_preference(condition: str, factor: float) -> None:
    _, _, C2, _, _, gamma = rb.perturb_matrices(A, B, C, D, E, condition, gamma=16.0)
    assert C2 == pytest.approx([factor * value for value in C])
    assert gamma == pytest.approx(16.0)


def test_mixing_formulas_are_exact() -> None:
    _, B2, _, _, _, _ = rb.perturb_matrices(A, B, C, D, E, "b_mix_uniform_0.2")
    for u in range(3):
        for nxt in range(3):
            for prev in range(3):
                assert B2[u][nxt][prev] == pytest.approx(0.8 * B[u][nxt][prev] + 0.2 / 3)

    A2, _, _, _, _, _ = rb.perturb_matrices(A, B, C, D, E, "a_mix_uniform_0.2")
    for o in range(3):
        for s in range(3):
            assert A2[o][s] == pytest.approx(0.8 * A[o][s] + 0.2 / 3)

    _, _, _, D2, _, _ = rb.perturb_matrices(A, B, C, D, E, "d_mix_uniform_0.3")
    for s in range(3):
        assert D2[s] == pytest.approx(0.7 * D[s] + 0.3 / 3)
    assert sum(D2) == pytest.approx(1.0)


@pytest.mark.parametrize(("condition", "value"), [("gamma_8", 8.0), ("gamma_32", 32.0)])
def test_gamma_conditions_leave_matrices_untouched(condition: str, value: float) -> None:
    A2, B2, C2, D2, E2, gamma = rb.perturb_matrices(
        A, B, C, D, E, condition, gamma=16.0
    )
    assert (A2, B2, C2, D2, E2) == (A, B, C, D, E)
    assert gamma == value


def test_unknown_condition_and_invalid_matrices_raise() -> None:
    with pytest.raises(rb.UnknownConditionError):
        rb.perturb_matrices(A, B, C, D, E, "not_a_condition")
    bad_a = [[0.8, 0.1, 0.1], [0.1, 0.8, 0.1], [0.2, 0.2, 0.8]]
    with pytest.raises(rb.MatrixValidationError):
        rb.perturb_matrices(bad_a, B, C, D, E, "baseline")


def test_perturb_spec_is_pure_and_sets_gamma_only_for_gamma_conditions() -> None:
    spec = {
        "model_parameters": {"gamma": 16.0, "num_timesteps": 12},
        "initialparameterization": {"A": A, "B": B, "C": C, "D": D, "E": E},
    }
    original = json.loads(json.dumps(spec))
    out, gamma = rb.perturb_spec(spec, "gamma_32")
    assert gamma == 32.0
    assert out["model_parameters"]["gamma"] == 32.0
    assert out["initialparameterization"]["C"] == C
    assert spec == original

    out2, gamma2 = rb.perturb_spec(spec, "c_scale_0.5")
    assert gamma2 == 16.0
    assert out2["model_parameters"]["gamma"] == 16.0
    assert out2["initialparameterization"]["C"] == pytest.approx([0.5 * value for value in C])
    assert spec == original


def test_perturb_spec_requires_matrices() -> None:
    with pytest.raises(rb.MatrixValidationError):
        rb.perturb_spec({"model_parameters": {}}, "baseline")
    with pytest.raises(rb.MatrixValidationError):
        rb.perturb_spec(
            {"initialparameterization": {"A": A, "B": B, "C": C, "D": D}}, "baseline"
        )


# ---------------------------------------------------------------------------
# Paired statistics
# ---------------------------------------------------------------------------


def test_paired_statistics_matches_hand_computation() -> None:
    baseline = [1.0, 2.0, 3.0, 4.0]
    refined = [2.0, 4.0, 3.0, 8.0]
    stats = rb.paired_statistics(baseline, refined, resamples=500, rng_seed=11)
    diffs = [1.0, 2.0, 0.0, 4.0]
    assert stats["n"] == 4
    assert stats["baseline_mean"] == pytest.approx(2.5)
    assert stats["refined_mean"] == pytest.approx(4.25)
    assert stats["mean_diff"] == pytest.approx(1.75)
    assert stats["sd_diff"] == pytest.approx(statistics.stdev(diffs))
    assert stats["standardized_paired_effect"] == pytest.approx(
        1.75 / statistics.stdev(diffs)
    )
    assert stats["n_positive"] == 3
    assert stats["n_zero"] == 1
    assert stats["n_negative"] == 0
    assert stats["bootstrap_ci_95"] is not None
    low, high = stats["bootstrap_ci_95"]
    assert low <= stats["mean_diff"] <= high


def test_bootstrap_is_deterministic_and_degenerate_sd_gives_no_effect() -> None:
    values = [0.1, -0.2, 0.3, 0.0, 0.4]
    first = rb.bootstrap_mean_ci(values, resamples=200, rng_seed=5)
    second = rb.bootstrap_mean_ci(values, resamples=200, rng_seed=5)
    assert first == second

    stats = rb.paired_statistics([1.0, 2.0, 3.0], [2.0, 3.0, 4.0], resamples=100)
    assert stats["sd_diff"] == pytest.approx(0.0)
    assert stats["standardized_paired_effect"] is None
    assert stats["hedges_g"] is None
    assert stats["bootstrap_ci_95"] == pytest.approx([1.0, 1.0])


def test_paired_statistics_requires_equal_lengths() -> None:
    with pytest.raises(ValueError, match="equal length"):
        rb.paired_statistics([1.0, 2.0], [1.0])


@pytest.mark.parametrize(
    ("fail_to_pass", "pass_to_fail", "expected"),
    [(0, 0, 1.0), (2, 0, 0.5), (1, 1, 1.0), (5, 0, 2.0 / 32.0), (5, 5, 1.0)],
)
def test_mcnemar_exact_p(fail_to_pass: int, pass_to_fail: int, expected: float) -> None:
    assert rb.mcnemar_exact_p(fail_to_pass, pass_to_fail) == pytest.approx(expected)


def test_assemble_paired_analysis_transitions_and_filtering() -> None:
    baseline = {
        "M01": make_metrics("M01", passed=False),
        "M02": make_metrics("M02", passed=False),
        "M03": make_metrics("M03", passed=True),
        "M04": make_metrics("M04", passed=True),
        "M05": make_metrics("M05", passed=True),
    }
    refined = {
        "M01": make_metrics("M01", passed=True),
        "M02": make_metrics("M02", passed=False),
        "M03": make_metrics("M03", passed=True),
        "M04": make_metrics("M04", passed=False),
    }
    paired = rb.assemble_paired_analysis(baseline, refined, resamples=100)
    assert paired["n"] == 4
    assert paired["gate_transitions"] == {
        "fail_to_pass": 1,
        "pass_to_fail": 1,
        "both_pass": 1,
        "both_fail": 1,
    }
    assert paired["mcnemar_or_binomial_p"] == pytest.approx(1.0)
    gate = paired["metrics"]["gate_pass"]
    assert gate["baseline_pass"] == 2
    assert gate["refined_pass"] == 2
    assert gate["mean_diff"] == pytest.approx(0.0)
    assert paired["missing_baseline_codes"] == []
    assert paired["missing_refined_codes"] == ["M05"]
    assert set(paired["metrics"]) == {name for name, _, _ in rb.PAIRED_METRICS}

    subset = rb.assemble_paired_analysis(baseline, refined, codes=["M01", "M02"])
    assert subset["n"] == 2
    assert subset["gate_transitions"] == {
        "fail_to_pass": 1,
        "pass_to_fail": 0,
        "both_pass": 0,
        "both_fail": 1,
    }


def test_compare_seed0_detects_mismatch_and_ignores_traces() -> None:
    full = make_metrics("M01", preference_gain=1.0)
    full["actions"] = [0, 1, 2]
    compact = rb.compact_metrics(full)
    assert "actions" not in compact
    assert "observations" not in compact

    official = {"M01": make_metrics("M01", preference_gain=1.0)}
    check = rb.compare_seed0({"M01": compact}, official, tolerance=1e-5)
    assert check["seed0_matches_official"] is True
    assert check["max_seed0_abs_difference"] == pytest.approx(0.0)

    official["M01"]["preference_gain"] = 1.5
    check = rb.compare_seed0({"M01": compact}, official, tolerance=1e-5)
    assert check["seed0_matches_official"] is False
    assert check["seed0_mismatch_count"] == 1
    assert check["seed0_mismatches"][0]["field"] == "preference_gain"


# ---------------------------------------------------------------------------
# Aggregation
# ---------------------------------------------------------------------------


def test_assemble_multiseed_counts_histograms_and_groups() -> None:
    collected = {
        "M01": {
            0: make_metrics("M01", distinct=3, entropy=0.9, max_share=0.4),
            1: make_metrics("M01", distinct=2, entropy=0.6, max_share=0.6),
        },
        "M02": {
            0: make_metrics("M02", distinct=2, entropy=0.5, max_share=0.5),
            1: make_metrics(
                "M02",
                passed=False,
                checks={**{key: True for key in CHECK_KEYS}, "max_action_share": False},
                max_share=0.9,
            ),
        },
        "M03": {
            0: make_metrics(
                "M03", distinct=1, passed=False, checks={key: False for key in CHECK_KEYS}
            ),
            1: make_metrics(
                "M03", distinct=1, passed=False, checks={key: False for key in CHECK_KEYS}
            ),
        },
    }
    block = rb.assemble_multiseed(collected, ["M01", "M02", "M03"], [0, 1], IDEAS)
    assert block["seeds"] == [0, 1]
    assert set(block["per_seed"]) == {"0", "1"}
    assert block["models"]["M01"]["pass_count"] == 2
    assert block["models"]["M01"]["passes_all_seeds"] is True
    assert block["models"]["M01"]["distinct_actions_by_seed"] == {"0": 3, "1": 2}
    assert block["models"]["M02"]["pass_count"] == 1
    assert block["models"]["M02"]["passes_all_seeds"] is False
    assert block["models"]["M02"]["failing_gates_any_seed"] == ["max_action_share"]
    assert block["models"]["M02"]["worst_seed"]["seed"] == 1
    assert block["models"]["M02"]["worst_seed"]["gates_failed"] == 1

    overall = block["overall"]
    assert overall["models"] == 3
    assert overall["model_seeds"] == 6
    assert overall["thresholds_passed"] == 3
    assert overall["pass_rate"] == pytest.approx(0.5)
    assert overall["models_passing_all_seeds_codes"] == ["M01"]
    assert overall["models_passing_any_seed"] == 2
    assert overall["models_failing_any_gate"] == 2
    assert overall["gate_failure_counts"]["max_action_share"] == 3
    assert overall["distinct_actions_histogram"] == {"1": 2, "2": 3, "3": 1, "4": 0}
    assert overall["models_failing_gate_any_seed"]["distinct_actions"] == ["M03"]
    assert block["per_seed"]["0"]["thresholds_passed"] == 2
    assert block["per_seed"]["1"]["thresholds_passed"] == 1

    assert set(block["groups"]) == {"Group X", "Group Y"}
    assert block["groups"]["Group X"]["models"] == 2
    assert block["groups"]["Group X"]["model_seeds"] == 4
    assert block["groups"]["Group Y"]["models_passing_all_seeds"] == 0


def test_summarize_metrics_ignores_none_and_bools() -> None:
    items = [
        {"preference_gain": 1.0, "distinct_actions": 2, "checks": {}},
        {"preference_gain": 3.0, "distinct_actions": 3, "checks": {}},
        {"preference_gain": None, "distinct_actions": True, "checks": {}},
    ]
    summary = rb.summarize_metrics(items)
    assert summary["mean"]["preference_gain"] == pytest.approx(2.0)
    assert summary["std"]["preference_gain"] == pytest.approx(1.0)
    assert summary["min"]["preference_gain"] == pytest.approx(1.0)
    assert summary["max"]["preference_gain"] == pytest.approx(3.0)
    assert summary["mean"]["distinct_actions"] == pytest.approx(2.5)


def _sensitivity_fixture() -> dict[str, dict[str, dict]]:
    baseline_metrics = {
        "M01": make_metrics("M01", entropy=0.8, preference_gain=1.0),
        "M02": make_metrics("M02", entropy=0.6, preference_gain=0.5),
    }
    per_condition: dict[str, dict[str, dict]] = {}
    for condition in rb.ALL_CONDITIONS:
        per_condition[condition] = {
            "M01": json.loads(json.dumps(baseline_metrics["M01"])),
            "M02": json.loads(json.dumps(baseline_metrics["M02"])),
        }
    # One gate lost for M01 only under c_scale_0.5, plus a metric shift.
    broken_checks = {**{key: True for key in CHECK_KEYS}, "max_action_share": False}
    per_condition["c_scale_0.5"]["M01"] = make_metrics(
        "M01",
        entropy=0.2,
        preference_gain=0.4,
        max_share=0.85,
        checks=broken_checks,
    )
    return per_condition


def test_assemble_sensitivity_gate_rates_deltas_and_fragility() -> None:
    condition_metrics = _sensitivity_fixture()
    block = rb.assemble_sensitivity(
        condition_metrics, ["M01", "M02"], ideas=IDEAS[:2]
    )
    assert set(block["conditions"]) == set(rb.ALL_CONDITIONS)
    assert block["baseline_condition"] == "baseline"

    baseline_summary = block["conditions"]["baseline"]["summary"]
    assert baseline_summary["models"] == 2
    assert baseline_summary["gates_passed"] == 8
    assert baseline_summary["models_preserving_all_gates"] == 2

    broken = block["conditions"]["c_scale_0.5"]
    assert broken["summary"]["gates_passed"] == 7
    assert broken["summary"]["gate_pass_rates"]["max_action_share"] == pytest.approx(0.5)
    assert broken["summary"]["models_preserving_all_gates"] == 1
    assert broken["models"]["M01"]["checks_lost"] == ["max_action_share"]
    assert broken["models"]["M01"]["delta_vs_baseline"]["action_entropy_normalized"] == (
        pytest.approx(-0.6)
    )
    assert broken["models"]["M01"]["delta_vs_baseline"]["preference_gain"] == pytest.approx(-0.6)
    assert block["summary_comparison"]["c_scale_0.5"]["delta_gates_passed"] == -1
    assert block["summary_comparison"]["baseline"]["delta_gates_passed"] == 0

    fragile = block["fragile_models"]
    assert fragile[0]["code"] == "M01"
    assert fragile[0]["gates_lost_max"] == 1
    assert fragile[0]["conditions_losing_gates"][0]["condition"] == "c_scale_0.5"
    assert fragile[0]["fragility_score"] == pytest.approx(
        10.0 + (0.6 + 0.6) / len(rb.CONDITIONS)
    )


def test_assemble_sensitivity_records_errors_without_crashing() -> None:
    condition_metrics = _sensitivity_fixture()
    condition_metrics["gamma_8"]["M01"] = {"error": "simulation failed"}
    block = rb.assemble_sensitivity(condition_metrics, ["M01", "M02"], ideas=IDEAS[:2])
    entry = block["conditions"]["gamma_8"]["models"]["M01"]
    assert entry["error"] == "simulation failed"
    assert entry["thresholds_passed"] is False
    assert block["conditions"]["gamma_8"]["summary"]["models"] == 1
    assert block["conditions"]["gamma_8"]["summary"]["attempted_models"] == 2


# ---------------------------------------------------------------------------
# Real evidence and integration
# ---------------------------------------------------------------------------


def test_m01_seed0_reproduces_official_evidence_when_gnn_available() -> None:
    try:
        import gnn  # noqa: F401
    except Exception:
        pytest.skip("GNN Python/PyMDP environment not the active interpreter")
    if not ACTIVE_SUMMARY.is_file():
        pytest.skip("active inference summary evidence is absent")
    official = json.loads(ACTIVE_SUMMARY.read_text(encoding="utf-8"))["models"]
    spec = rb.load_spec(model_path("M01"))
    perturbed, gamma = rb.perturb_spec(spec, "baseline")
    assert gamma == pytest.approx(16.0)
    metrics = rb.compact_metrics(rb.evaluate_spec(perturbed, seed=0))
    check = rb.compare_seed0({"M01": metrics}, official)
    assert check["seed0_matches_official"], check["seed0_mismatches"]
    assert check["max_seed0_abs_difference"] <= rb.SEED0_TOLERANCE


@pytest.mark.skipif(
    not ROBUSTNESS_SUMMARY.is_file(), reason="robustness summary evidence not generated yet"
)
def test_committed_robustness_summary_shape() -> None:
    summary = json.loads(ROBUSTNESS_SUMMARY.read_text(encoding="utf-8"))
    assert summary["schema_version"] == rb.SCHEMA_VERSION
    assert set(summary) == {
        "schema_version",
        "generated_at",
        "source",
        "multiseed",
        "sensitivity",
        "paired_analysis",
        "validation",
    }
    source = summary["source"]
    assert source["active_summary_label"] == "v2_refined"
    assert source["baseline_label"] == "v1_baseline"
    assert source["seeds"] == list(rb.DEFAULT_SEEDS)
    assert source["conditions"] == list(rb.ALL_CONDITIONS)
    assert source["gnn_commit"]
    assert source["pymdp_version"]

    multiseed = summary["multiseed"]
    assert len(multiseed["models"]) == 46
    assert multiseed["seeds"] == list(rb.DEFAULT_SEEDS)
    for code in ("M01", "M46"):
        model = multiseed["models"][code]
        assert set(model["metrics_by_seed"]) == {"0", "1", "2", "3", "4"}
        assert "checks" in model["metrics_by_seed"]["0"]
        assert "actions" not in model["metrics_by_seed"]["0"]
        assert model["pass_count"] in range(6)
        assert model["distinct_actions_by_seed"].keys() == {"0", "1", "2", "3", "4"}
    assert multiseed["overall"]["models"] == 46
    assert multiseed["overall"]["model_seeds"] == 46 * len(rb.DEFAULT_SEEDS)

    sensitivity = summary["sensitivity"]
    assert set(sensitivity["conditions"]) == set(rb.ALL_CONDITIONS)
    for condition in rb.ALL_CONDITIONS:
        assert len(sensitivity["conditions"][condition]["models"]) == 46
    assert set(sensitivity["summary_comparison"]) == set(rb.ALL_CONDITIONS)
    assert sensitivity["fragile_models"]
    for entry in sensitivity["fragile_models"]:
        assert entry["code"] in multiseed["models"]

    paired = summary["paired_analysis"]
    assert paired["n"] == 46
    assert set(paired["metrics"]) == {name for name, _, _ in rb.PAIRED_METRICS}
    assert set(paired["gate_transitions"]) == {
        "fail_to_pass",
        "pass_to_fail",
        "both_pass",
        "both_fail",
    }
    for stats in paired["metrics"].values():
        assert stats["n"] == 46
        assert stats["n_positive"] + stats["n_zero"] + stats["n_negative"] == 46
        assert len(stats["bootstrap_ci_95"]) == 2

    validation = summary["validation"]
    assert validation["seed0_matches_official"] is True
    assert validation["max_seed0_abs_difference"] <= rb.SEED0_TOLERANCE
    assert validation["matrix_validation_errors"] == 0
    assert validation["simulation_errors"] == 0
    assert validation["total_simulations"] == 46 * (len(rb.DEFAULT_SEEDS) + len(rb.CONDITIONS))
    assert validation["runtime_seconds"] > 0


def test_paired_only_cli_writes_a_summary(tmp_path: Path) -> None:
    if not (ACTIVE_SUMMARY.is_file() and BASELINE_SUMMARY.is_file()):
        pytest.skip("committed evidence is absent")
    out = tmp_path / "paired.json"
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts" / "run_robustness.py"),
            "--modes",
            "paired",
            "--out",
            str(out),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    summary = json.loads(out.read_text(encoding="utf-8"))
    assert summary["paired_analysis"]["n"] == 46
    assert summary["validation"]["total_simulations"] == 0
    assert summary["multiseed"]["overall"]["models"] == 0
