"""Pure tests for the Active Inference evidence analysis layer."""

from __future__ import annotations

import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from gnn_a16z_2027.active_analysis import (  # noqa: E402
    CHECK_KEYS,
    COMPACT_METRIC_KEYS,
    METADATA_KEYS,
    aggregate_summary,
    compact_metrics,
    load_model_record,
)
from gnn_a16z_2027.active_inference import decompose_efe  # noqa: E402
from gnn_a16z_2027.paths import corpus_ideas  # noqa: E402

EVIDENCE = ROOT / "evidence"
BASELINE = EVIDENCE / "baseline_v1_active_inference.json"
SUMMARY = EVIDENCE / "active_inference_summary.json"

REQUIRED_TOP_KEYS = {
    "schema_version",
    "generated_at",
    "label",
    "source",
    "thresholds",
    "counts",
    "groups",
    "models",
    "rankings",
}
REQUIRED_SOURCE_KEYS = {
    "evidence_summary_sha256",
    "evidence_generated_at",
    "gnn_version",
    "gnn_commit",
    "pymdp_version",
}
REQUIRED_THRESHOLD_KEYS = {
    "min_distinct_actions",
    "max_single_action_share",
    "min_preference_gain_exclusive",
    "max_efe_recomputation_error",
}
REQUIRED_COUNT_KEYS = {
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
    "mean_belief_entropy_final",
    "mean_policy_entropy_normalized",
    "max_efe_recomputation_error",
}
REQUIRED_GROUP_KEYS = {
    "part",
    "codes",
    "models",
    "thresholds_passed",
    "distinct_actions_counts",
    "mean_distinct_actions",
    "mean_action_entropy_normalized",
    "mean_preference_gain",
    "mean_chosen_expected_utility",
    "mean_chosen_info_gain",
    "mean_belief_entropy_reduction",
}


def _metrics(**overrides):
    base = {
        "timesteps": 10,
        "num_states": 3,
        "num_obs": 3,
        "num_actions": 3,
        "action_counts": [10, 0, 0],
        "observation_counts": [3, 3, 4],
        "distinct_actions": 1,
        "max_action_share": 1.0,
        "action_entropy_normalized": 0.0,
        "action_switch_rate": 0.0,
        "mean_observed_preference": 0.0,
        "prior_expected_preference": 0.0,
        "preference_gain": 0.0,
        "mean_chosen_expected_utility": 0.0,
        "mean_chosen_info_gain": 0.0,
        "mean_chosen_neg_efe": 0.0,
        "policy_entropy_normalized_mean": 0.0,
        "max_policy_prob_mean": 1.0,
        "belief_entropy_initial": 1.0,
        "belief_entropy_final": 1.0,
        "belief_entropy_mean": 1.0,
        "belief_entropy_reduction": 0.0,
        "efe_recomputation_max_abs_error": 0.0,
        "checks": {key: True for key in CHECK_KEYS},
        "thresholds_passed": True,
        "gamma": 16.0,
    }
    base.update(overrides)
    return base


def _record(code, section, part, metrics):
    return {
        "code": code,
        "number": int(code[1:]),
        "model_name": f"Model {code}",
        "title": f"Title {code}",
        "section": section,
        "part": part,
        "contributors": ["A Contributor"],
        "idea_kind": "prescription",
        "metrics": metrics,
        "thresholds_passed": metrics["thresholds_passed"],
    }


def _sample_records():
    m01_checks = {"distinct_actions": False, "max_action_share": False, "preference_gain": True, "efe_recomputed": True}
    m01 = _metrics(
        distinct_actions=1,
        max_action_share=1.0,
        action_entropy_normalized=0.0,
        preference_gain=0.1,
        mean_chosen_expected_utility=0.5,
        mean_chosen_info_gain=0.2,
        belief_entropy_reduction=0.3,
        belief_entropy_final=0.4,
        policy_entropy_normalized_mean=0.5,
        efe_recomputation_max_abs_error=0.001,
        checks=m01_checks,
        thresholds_passed=False,
    )
    m02 = _metrics(
        distinct_actions=3,
        max_action_share=0.4,
        action_entropy_normalized=1.0,
        preference_gain=0.5,
        mean_chosen_expected_utility=1.0,
        mean_chosen_info_gain=0.4,
        belief_entropy_reduction=0.1,
        belief_entropy_final=0.2,
        policy_entropy_normalized_mean=0.8,
        efe_recomputation_max_abs_error=0.005,
        thresholds_passed=True,
    )
    m03_checks = {"distinct_actions": True, "max_action_share": True, "preference_gain": False, "efe_recomputed": True}
    m03 = _metrics(
        distinct_actions=2,
        max_action_share=0.6,
        action_entropy_normalized=0.9,
        preference_gain=0.3,
        mean_chosen_expected_utility=0.7,
        mean_chosen_info_gain=0.1,
        belief_entropy_reduction=-0.1,
        belief_entropy_final=0.9,
        policy_entropy_normalized_mean=0.6,
        efe_recomputation_max_abs_error=0.002,
        checks=m03_checks,
        thresholds_passed=False,
    )
    return [
        _record("M01", "Section A", 1, m01),
        _record("M02", "Section A", 1, m02),
        _record("M03", "Section B", 2, m03),
    ]


def test_aggregate_summary_counts_groups_rankings_and_order():
    source = {
        "evidence_summary_sha256": "abc123",
        "evidence_generated_at": "2026-12-24T00:00:00Z",
        "gnn_version": "2026.12.16",
        "gnn_commit": "deadbeef",
        "pymdp_version": "1.0.5",
    }
    summary = aggregate_summary(
        _sample_records(),
        source=source,
        label="synthetic",
        generated_at="2026-12-24T01:02:03Z",
    )
    assert summary["schema_version"] == "1.0"
    assert summary["generated_at"] == "2026-12-24T01:02:03Z"
    assert summary["label"] == "synthetic"
    assert summary["source"] == source
    assert summary["thresholds"] == {
        "min_distinct_actions": 2,
        "max_single_action_share": 0.8,
        "min_preference_gain_exclusive": 0.0,
        "max_efe_recomputation_error": 0.01,
    }

    counts = summary["counts"]
    assert counts["models"] == 3
    assert counts["complete"] == 3
    assert counts["thresholds_passed"] == 1
    assert counts["distinct_actions_1"] == 1
    assert counts["distinct_actions_2"] == 1
    assert counts["distinct_actions_3"] == 1
    assert counts["mean_distinct_actions"] == pytest.approx(2.0)
    assert counts["mean_action_entropy_normalized"] == pytest.approx((0.0 + 1.0 + 0.9) / 3)
    assert counts["mean_max_action_share"] == pytest.approx((1.0 + 0.4 + 0.6) / 3)
    assert counts["mean_preference_gain"] == pytest.approx(0.3)
    assert counts["mean_chosen_expected_utility"] == pytest.approx((0.5 + 1.0 + 0.7) / 3)
    assert counts["mean_chosen_info_gain"] == pytest.approx((0.2 + 0.4 + 0.1) / 3)
    assert counts["mean_belief_entropy_reduction"] == pytest.approx((0.3 + 0.1 - 0.1) / 3)
    assert counts["mean_belief_entropy_final"] == pytest.approx((0.4 + 0.2 + 0.9) / 3)
    assert counts["mean_policy_entropy_normalized"] == pytest.approx((0.5 + 0.8 + 0.6) / 3)
    assert counts["max_efe_recomputation_error"] == pytest.approx(0.005)
    assert counts["checks_failed"] == {
        "distinct_actions": 1,
        "max_action_share": 1,
        "preference_gain": 1,
        "efe_recomputed": 0,
    }

    assert list(summary["groups"]) == ["Section A", "Section B"]
    group_a = summary["groups"]["Section A"]
    assert group_a["part"] == 1
    assert group_a["codes"] == ["M01", "M02"]
    assert group_a["models"] == 2
    assert group_a["thresholds_passed"] == 1
    assert group_a["distinct_actions_counts"] == {"1": 1, "2": 0, "3": 1, "4": 0}
    assert group_a["mean_distinct_actions"] == pytest.approx(2.0)
    assert group_a["mean_action_entropy_normalized"] == pytest.approx(0.5)
    assert group_a["mean_preference_gain"] == pytest.approx(0.3)
    assert group_a["mean_chosen_expected_utility"] == pytest.approx(0.75)
    assert group_a["mean_chosen_info_gain"] == pytest.approx(0.3)
    assert group_a["mean_belief_entropy_reduction"] == pytest.approx(0.2)
    group_b = summary["groups"]["Section B"]
    assert group_b["part"] == 2
    assert group_b["codes"] == ["M03"]
    assert group_b["models"] == 1
    assert group_b["thresholds_passed"] == 0
    assert group_b["distinct_actions_counts"] == {"1": 0, "2": 1, "3": 0, "4": 0}

    assert list(summary["models"]) == ["M01", "M02", "M03"]
    m01_entry = summary["models"]["M01"]
    assert m01_entry["code"] == "M01"
    assert m01_entry["model_name"] == "Model M01"
    assert m01_entry["section"] == "Section A"
    assert m01_entry["part"] == 1
    assert m01_entry["contributors"] == ["A Contributor"]
    assert m01_entry["idea_kind"] == "prescription"
    assert m01_entry["thresholds_passed"] is False
    assert "actions" not in m01_entry
    assert "observations" not in m01_entry
    for key in COMPACT_METRIC_KEYS:
        assert key in m01_entry

    assert summary["rankings"]["by_preference_gain"] == [
        {"code": "M02", "value": pytest.approx(0.5)},
        {"code": "M03", "value": pytest.approx(0.3)},
        {"code": "M01", "value": pytest.approx(0.1)},
    ]
    assert [row["code"] for row in summary["rankings"]["by_preference_gain"]] == ["M02", "M03", "M01"]
    assert [row["code"] for row in summary["rankings"]["by_chosen_info_gain"]] == ["M02", "M01", "M03"]
    assert [row["code"] for row in summary["rankings"]["by_action_entropy"]] == ["M02", "M03", "M01"]


def test_summary_schema_keys():
    summary = aggregate_summary(_sample_records(), source=None, label="schema", generated_at="2026-01-01T00:00:00Z")
    assert REQUIRED_TOP_KEYS <= set(summary)
    assert REQUIRED_SOURCE_KEYS <= set(summary["source"])
    assert REQUIRED_THRESHOLD_KEYS <= set(summary["thresholds"])
    assert REQUIRED_COUNT_KEYS <= set(summary["counts"])
    for group in summary["groups"].values():
        assert REQUIRED_GROUP_KEYS <= set(group)
        assert set(group["distinct_actions_counts"]) == {"1", "2", "3", "4"}
    assert set(summary["rankings"]) == {
        "by_preference_gain",
        "by_chosen_info_gain",
        "by_action_entropy",
    }
    for ranking in summary["rankings"].values():
        assert ranking
        for row in ranking:
            assert set(row) == {"code", "value"}
    for entry in summary["models"].values():
        assert set(METADATA_KEYS) <= set(entry)
        assert set(COMPACT_METRIC_KEYS) <= set(entry)


def test_compact_metrics_excludes_raw_traces_and_incomplete_records():
    full = _metrics(efe_recomputation_max_abs_error=None, thresholds_passed=False)
    full["actions"] = [0, 1, 2]
    full["observations"] = [2, 1, 0]
    full["source"] = "evidence_simulation"
    compact = compact_metrics(full)
    assert set(compact) == set(COMPACT_METRIC_KEYS)
    assert "actions" not in compact
    assert "observations" not in compact
    assert "source" not in compact

    record = _record("M01", "Section A", 1, full)
    summary = aggregate_summary([record], label="incomplete", generated_at="2026-01-01T00:00:00Z")
    assert summary["counts"]["models"] == 1
    assert summary["counts"]["complete"] == 0
    assert summary["counts"]["max_efe_recomputation_error"] == 0.0


# ---------------------------------------------------------------------------
# Synthetic evidence fixtures for loader / CLI tests
# ---------------------------------------------------------------------------

FIXTURE_A = [[0.8, 0.1, 0.1], [0.1, 0.8, 0.1], [0.1, 0.1, 0.8]]
FIXTURE_B = [
    [[1.0, 1.0, 1.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]],
    [[0.0, 0.0, 0.0], [1.0, 1.0, 1.0], [0.0, 0.0, 0.0]],
    [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]],
]
FIXTURE_C = [-1.0, 0.0, 1.0]
FIXTURE_D = [1 / 3, 1 / 3, 1 / 3]
FIXTURE_E = [1 / 3, 1 / 3, 1 / 3]


def _fixture_extracted():
    return {
        "status": "success",
        "data": {
            "A_matrix": FIXTURE_A,
            "B_matrix": FIXTURE_B,
            "C_vector": FIXTURE_C,
            "D_vector": FIXTURE_D,
            "E_vector": FIXTURE_E,
            "model_parameters": {"num_timesteps": 4},
            "gnn_version": "fixture-1.0",
        },
        "error": None,
        "meta": {"version": "fixture-1.0"},
    }


def _fixture_simulation():
    actions = [0, 1, 2, 2]
    observations = [0, 1, 2, 2]
    beliefs = [[0.7, 0.2, 0.1], [0.2, 0.6, 0.2], [0.1, 0.2, 0.7], [0.1, 0.2, 0.7]]
    efe_rows = []
    policy_rows = []
    for q in beliefs:
        rows = decompose_efe(FIXTURE_A, FIXTURE_B, FIXTURE_C, q, gamma=16.0, E=FIXTURE_E)
        efe_rows.append([row["neg_efe"] for row in rows])
        policy_rows.append([row["policy_prob"] for row in rows])
    return {
        "schema_version": "pymdp_simulation_v1",
        "success": True,
        "pymdp_version": "1.0.5",
        "num_timesteps": 4,
        "actions": actions,
        "observations": observations,
        "beliefs": beliefs,
        "expected_free_energy": efe_rows,
        "policy_posterior": policy_rows,
        "model_parameters": {"gamma": 16.0},
    }


def _write_evidence_fixture(tmp_path: Path) -> Path:
    evidence_dir = tmp_path / "evidence"
    model_dir = evidence_dir / "models" / "M01"
    model_dir.mkdir(parents=True)
    (model_dir / "extracted.json").write_text(json.dumps(_fixture_extracted()), encoding="utf-8")
    (model_dir / "simulation.json").write_text(json.dumps(_fixture_simulation()), encoding="utf-8")
    (evidence_dir / "summary.json").write_text(
        json.dumps(
            {
                "schema_version": "1.0",
                "generated_at": "2026-01-01T00:00:00Z",
                "gnn_version": "fixture-1.0",
                "gnn_commit": "fixture-commit",
                "pymdp_version": "1.0.5",
            }
        ),
        encoding="utf-8",
    )
    return evidence_dir


def test_load_model_record_computes_metrics_and_metadata_from_fixture(tmp_path):
    evidence_dir = _write_evidence_fixture(tmp_path)
    record = load_model_record("M01", evidence_dir)
    assert record["code"] == "M01"
    assert record["number"] == 1
    assert record["model_name"] == "Cost-Down Learning Curve"
    assert record["title"] == "Cost down everything"
    assert record["section"] == "Intelligence Gets Physical"
    assert record["part"] == 1
    assert record["contributors"] == ["Jess Leão"]
    assert record["idea_kind"] == "prescription"
    assert record["source"] == {
        "extracted": "models/M01/extracted.json",
        "simulation": "models/M01/simulation.json",
    }
    metrics = record["metrics"]
    assert metrics["timesteps"] == 4
    assert metrics["action_counts"] == [1, 1, 2]
    assert metrics["observation_counts"] == [1, 1, 2]
    assert metrics["distinct_actions"] == 3
    assert metrics["actions"] == [0, 1, 2, 2]
    assert metrics["observations"] == [0, 1, 2, 2]
    assert metrics["efe_recomputation_max_abs_error"] < 1e-12
    assert metrics["preference_gain"] > 0
    assert metrics["gamma"] == 16.0
    assert set(metrics["checks"]) == set(CHECK_KEYS)
    assert record["thresholds_passed"] is True


def test_cli_writes_summary_and_per_model_files(tmp_path):
    evidence_dir = _write_evidence_fixture(tmp_path)
    summary_out = tmp_path / "out" / "active_inference_summary.json"
    per_model_dir = tmp_path / "per_models"
    completed = subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts" / "analyze_active_inference.py"),
            "--evidence-dir",
            str(evidence_dir),
            "--summary-out",
            str(summary_out),
            "--per-model-dir",
            str(per_model_dir),
            "--codes",
            "M01",
            "--label",
            "test_label",
            "--verbose",
        ],
        check=False,
        capture_output=True,
        text=True,
    )
    assert completed.returncode == 0, completed.stderr
    assert "Wrote" in completed.stdout
    assert "M01" in completed.stdout

    summary = json.loads(summary_out.read_text(encoding="utf-8"))
    assert REQUIRED_TOP_KEYS <= set(summary)
    assert summary["schema_version"] == "1.0"
    assert summary["label"] == "test_label"
    assert summary["generated_at"].endswith("Z")
    assert summary["counts"]["models"] == 1
    assert list(summary["models"]) == ["M01"]
    assert summary["models"]["M01"]["model_name"] == "Cost-Down Learning Curve"
    expected_sha = hashlib.sha256((evidence_dir / "summary.json").read_bytes()).hexdigest()
    assert summary["source"]["evidence_summary_sha256"] == expected_sha
    assert summary["source"]["gnn_commit"] == "fixture-commit"
    assert summary["source"]["evidence_generated_at"] == "2026-01-01T00:00:00Z"
    assert "actions" not in summary["models"]["M01"]
    assert list(summary["groups"]) == ["Intelligence Gets Physical"]
    assert summary["rankings"]["by_preference_gain"][0]["code"] == "M01"

    per_model_path = per_model_dir / "M01.json"
    assert per_model_path.exists()
    per_model = json.loads(per_model_path.read_text(encoding="utf-8"))
    assert set(per_model) == {"schema_version", "code", "metadata", "metrics", "thresholds_passed", "source"}
    assert per_model["code"] == "M01"
    assert per_model["metadata"]["model_name"] == "Cost-Down Learning Curve"
    assert per_model["metadata"]["contributors"] == ["Jess Leão"]
    assert per_model["metrics"]["actions"] == [0, 1, 2, 2]
    assert per_model["metrics"]["observations"] == [0, 1, 2, 2]
    assert per_model["thresholds_passed"] is True
    assert per_model["source"]["simulation"] == "models/M01/simulation.json"

    skipped_dir = tmp_path / "never_written"
    skipped = subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts" / "analyze_active_inference.py"),
            "--evidence-dir",
            str(evidence_dir),
            "--summary-out",
            str(tmp_path / "out" / "skip_summary.json"),
            "--per-model-dir",
            str(skipped_dir),
            "--codes",
            "M01",
            "--label",
            "skip",
            "--skip-per-model",
        ],
        check=False,
        capture_output=True,
        text=True,
    )
    assert skipped.returncode == 0, skipped.stderr
    assert not skipped_dir.exists()


def test_cli_fails_clearly_on_missing_evidence(tmp_path):
    evidence_dir = tmp_path / "empty_evidence"
    evidence_dir.mkdir()
    summary_out = tmp_path / "summary.json"
    completed = subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts" / "analyze_active_inference.py"),
            "--evidence-dir",
            str(evidence_dir),
            "--summary-out",
            str(summary_out),
            "--codes",
            "M01",
        ],
        check=False,
        capture_output=True,
        text=True,
    )
    assert completed.returncode == 2
    assert "Missing evidence" in completed.stderr
    assert "M01" in completed.stderr
    assert not summary_out.exists()


# ---------------------------------------------------------------------------
# Real repository evidence contracts (skipped cleanly when absent)
# ---------------------------------------------------------------------------


def _assert_metric_matches(actual, expected, key):
    actual_value = actual[key]
    expected_value = expected[key]
    if isinstance(expected_value, float) or isinstance(actual_value, float):
        assert math.isclose(float(actual_value), float(expected_value), rel_tol=1e-12, abs_tol=1e-12), key
    else:
        assert actual_value == expected_value, key


@pytest.mark.skipif(not BASELINE.exists(), reason="baseline_v1_active_inference.json not generated")
def test_baseline_v1_shape_and_m01_consistency_when_snapshot_matches():
    baseline = json.loads(BASELINE.read_text(encoding="utf-8"))
    assert REQUIRED_TOP_KEYS <= set(baseline)
    assert baseline["schema_version"] == "1.0"
    assert baseline["label"] == "v1_baseline"
    assert baseline["counts"]["models"] == 46
    assert baseline["counts"]["complete"] == 46
    assert len(baseline["models"]) == 46
    expected_codes = {idea["code"] for idea in corpus_ideas()}
    assert set(baseline["models"]) == expected_codes
    assert sum(group["models"] for group in baseline["groups"].values()) == 46
    for ranking in baseline["rankings"].values():
        assert len(ranking) == 46
        assert {row["code"] for row in ranking} == expected_codes

    summary_path = EVIDENCE / "summary.json"
    if not summary_path.exists() or not (EVIDENCE / "models" / "M01" / "simulation.json").exists():
        return
    current_sha = hashlib.sha256(summary_path.read_bytes()).hexdigest()
    if baseline["source"]["evidence_summary_sha256"] != current_sha:
        # Later v2 evidence overwrote evidence/models; the baseline is intentionally frozen.
        return
    record = load_model_record("M01", EVIDENCE)
    expected = compact_metrics(record["metrics"])
    actual = baseline["models"]["M01"]
    for key in COMPACT_METRIC_KEYS:
        _assert_metric_matches(actual, expected, key)


@pytest.mark.skipif(not SUMMARY.exists(), reason="active_inference_summary.json not generated")
def test_active_inference_summary_matches_current_evidence_m01_when_fresh():
    summary = json.loads(SUMMARY.read_text(encoding="utf-8"))
    assert REQUIRED_TOP_KEYS <= set(summary)
    assert summary["schema_version"] == "1.0"
    assert summary["counts"]["models"] == len(summary["models"])
    assert sum(group["models"] for group in summary["groups"].values()) == summary["counts"]["models"]
    summary_path = EVIDENCE / "summary.json"
    model_sim = EVIDENCE / "models" / "M01" / "simulation.json"
    if not summary_path.exists() or not model_sim.exists():
        return
    current_sha = hashlib.sha256(summary_path.read_bytes()).hexdigest()
    if summary["source"]["evidence_summary_sha256"] != current_sha:
        pytest.skip("summary was generated from a different evidence snapshot")
    record = load_model_record("M01", EVIDENCE)
    expected = compact_metrics(record["metrics"])
    actual = summary["models"]["M01"]
    for key in COMPACT_METRIC_KEYS:
        _assert_metric_matches(actual, expected, key)
