"""Unit and integration tests for the GNN evidence pipeline.

Most tests are pure: they exercise statistics extraction, the aggregate schema,
report formatting, and orchestration prechecks with synthetic data and fake GNN
steps. The single integration test runs the real pipeline on M01 when a live GNN
CLI is available (GNN_HOME / GNN_BIN) and skips cleanly otherwise.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import stat
import sys
from pathlib import Path
from typing import Any

import pytest

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from gnn_a16z_2027 import evidence, gnn  # noqa: E402

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def make_sim(**overrides: Any) -> dict[str, Any]:
    sim: dict[str, Any] = {
        "schema_version": "pymdp_simulation_v1",
        "success": True,
        "pymdp_version": "1.0.5",
        "num_timesteps": 4,
        "observations": [0, 1, 2, 2],
        "actions": [2, 2, 1, 0],
        "beliefs": [[0.7, 0.2, 0.1]] * 4,
        "variational_free_energy": [1.0, 2.0, 3.0, 4.0],
        "expected_free_energy": [
            [1.0, 2.0, 3.0],
            [2.0, 3.0, 4.0],
            [3.0, 4.0, 5.0],
            [4.0, 5.0, 6.0],
        ],
        "validation": {
            "all_beliefs_valid": True,
            "beliefs_sum_to_one": True,
            "actions_in_range": True,
            "pymdp_version_ge_1_0_0": True,
            "all_valid": True,
        },
    }
    sim.update(overrides)
    return sim


def populated_entry(code: str, **overrides: Any) -> dict[str, Any]:
    entry = evidence.make_model_entry(code)
    entry.update(
        {
            "gnn_valid": True,
            "variables": 12,
            "connections": 11,
            "parsed_num_states": 3,
            "parsed_num_observations": 3,
            "parsed_num_actions": 3,
            "rendered": True,
            "executed": True,
            "simulation_success": True,
            "num_timesteps": 12,
            "observation_counts": [5, 1, 6],
            "action_counts": [0, 0, 12],
            "mean_variational_free_energy": 1.25,
            "mean_neg_efe": -0.5,
            "all_beliefs_valid": True,
            "runtime_seconds": 3.5,
        }
    )
    entry.update(overrides)
    return entry


def load_cli_module():
    path = ROOT / "scripts" / "collect_evidence.py"
    spec = importlib.util.spec_from_file_location("collect_evidence_script", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def install_fake_model_files(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, existing_codes: list[str]
) -> dict[str, Path]:
    """Point evidence.model_file_path at temp files without touching the repo."""
    known = evidence.all_codes()
    paths: dict[str, Path] = {}
    for code in known:
        if code in existing_codes:
            path = tmp_path / "fake_ideas" / code / "model.gnn.md"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("## ModelName\n\nDummy\n", encoding="utf-8")
        else:
            path = tmp_path / "fake_ideas" / code / "missing.gnn.md"
        paths[code] = path
    monkeypatch.setattr(evidence, "model_file_path", lambda code: paths[code])
    return paths


def make_validation_report(codes: list[str], ok: bool = True) -> dict[str, Any]:
    failed = [] if ok else codes[-1:]
    return {
        "ok": ok,
        "gnn_cli": "/fake/gnn",
        "gnn_validation_requested": True,
        "gnn_validation_ran": True,
        "selected_codes": list(codes),
        "counts": {
            "selected": len(codes),
            "passed": len(codes) - len(failed),
            "failed": len(failed),
        },
        "ideas": {
            code: {
                "ok": code not in failed,
                "errors": [] if code not in failed else [f"validation failed for {code}"],
                "model_name": f"Model {code}",
            }
            for code in codes
        },
        "global_errors": [],
    }


def patch_orchestration_env(monkeypatch: pytest.MonkeyPatch, validation_calls: list[Any]):
    monkeypatch.setattr(evidence.gnn, "find_gnn", lambda: "/fake/gnn")
    monkeypatch.setattr(evidence, "discover_gnn_commit", lambda: "abc123def456")
    monkeypatch.setattr(evidence, "probe_gnn_version", lambda: "2026.12.16")
    monkeypatch.setattr(evidence, "probe_pymdp_version", lambda: "1.0.5")

    def fake_validate_all(codes=None, run_gnn=True, only_existing=False):
        validation_calls.append({"codes": codes, "run_gnn": run_gnn, "only_existing": only_existing})
        selected = list(codes) if codes is not None else evidence.all_codes()
        return make_validation_report(selected, ok=True)

    monkeypatch.setattr(evidence, "validate_all", fake_validate_all)


def make_fake_collect_model(fail_codes: set[str] | None = None, calls: list[str] | None = None):
    fail_codes = fail_codes or set()
    calls = calls if calls is not None else []

    def fake_collect_model(code, out_dir, *, timeout=300, skip_simulation=False, log=None):
        calls.append(code)
        entry = evidence.make_model_entry(code)
        errors: list[str] = []
        if code in fail_codes:
            errors.append(f"simulated failure for {code}")
        else:
            simulated = not skip_simulation
            entry.update(
                {
                    "gnn_valid": True,
                    "variables": 12,
                    "connections": 11,
                    "parsed_num_states": 3,
                    "parsed_num_observations": 3,
                    "parsed_num_actions": 3,
                    "rendered": True,
                    "executed": simulated,
                    "simulation_success": simulated,
                    "num_timesteps": 12 if simulated else 0,
                    "observation_counts": [5, 1, 6] if simulated else [0, 0, 0],
                    "action_counts": [0, 0, 12] if simulated else [0, 0, 0],
                    "mean_variational_free_energy": 1.5 if simulated else 0.0,
                    "mean_neg_efe": 0.75 if simulated else 0.0,
                    "all_beliefs_valid": simulated,
                    "runtime_seconds": 1.25 if simulated else 0.0,
                }
            )
            model_dir = Path(out_dir) / "models" / code
            model_dir.mkdir(parents=True, exist_ok=True)
            evidence.write_json(entry, model_dir / "summary.json")
        return evidence.ModelRun(
            code=code,
            entry=entry,
            errors=errors,
            skipped_simulation=skip_simulation,
            gnn_version="2026.12.16" if not errors else "",
            pymdp_version="1.0.5" if not errors else "",
        )

    return fake_collect_model, calls


# ---------------------------------------------------------------------------
# Pure statistics tests
# ---------------------------------------------------------------------------


def test_summarize_simulation_extracts_statistics():
    sim = make_sim()
    stats = evidence.summarize_simulation(sim)
    assert stats["simulation_success"] is True
    assert stats["schema_version"] == "pymdp_simulation_v1"
    assert stats["num_timesteps"] == 4
    assert stats["observation_counts"] == [1, 1, 2]
    assert stats["action_counts"] == [1, 1, 2]
    assert stats["mean_variational_free_energy"] == pytest.approx(2.5)
    # mean of every numeric entry in the legacy expected_free_energy (neg_efe) field
    flatten = [value for row in sim["expected_free_energy"] for value in row]
    assert stats["mean_neg_efe"] == pytest.approx(sum(flatten) / len(flatten))
    assert stats["mean_neg_efe"] == pytest.approx(3.5)
    assert stats["all_beliefs_valid"] is True
    assert stats["pymdp_version"] == "1.0.5"


def test_summarize_simulation_omits_null_vfe_and_handles_empty_histograms():
    sim = make_sim(
        observations=[],
        actions=[],
        variational_free_energy=[1.0, None, 3.0, None],
        expected_free_energy=[[1.0, 2.0], [3.0, 4.0], [5.0, 6.0], [7.0, 8.0]],
    )
    stats = evidence.summarize_simulation(sim)
    assert stats["observation_counts"] == [0, 0, 0]
    assert stats["action_counts"] == [0, 0, 0]
    assert stats["mean_variational_free_energy"] == pytest.approx(2.0)
    assert stats["mean_neg_efe"] == pytest.approx(4.5)
    assert stats["simulation_success"] is True


def test_summarize_simulation_success_requires_success_and_schema_v1():
    assert evidence.summarize_simulation(make_sim(success=False))["simulation_success"] is False
    assert (
        evidence.summarize_simulation(make_sim(schema_version="something_else"))[
            "simulation_success"
        ]
        is False
    )
    stats = evidence.summarize_simulation(make_sim(success=False))
    assert stats["all_beliefs_valid"] is True


def test_summarize_simulation_requires_both_belief_validation_flags():
    only_beliefs = make_sim(validation={"all_beliefs_valid": True, "all_valid": False})
    assert evidence.summarize_simulation(only_beliefs)["all_beliefs_valid"] is False
    only_overall = make_sim(validation={"all_beliefs_valid": False, "all_valid": True})
    assert evidence.summarize_simulation(only_overall)["all_beliefs_valid"] is False
    missing_validation = make_sim(validation={})
    assert evidence.summarize_simulation(missing_validation)["all_beliefs_valid"] is False


def test_summarize_simulation_rejects_malformed_values():
    with pytest.raises(ValueError):
        evidence.summarize_simulation(make_sim(observations=[0, 3]))
    with pytest.raises(ValueError):
        evidence.summarize_simulation(make_sim(actions=[-1]))
    with pytest.raises(ValueError):
        evidence.summarize_simulation(make_sim(variational_free_energy=[1.0, "bad"]))
    with pytest.raises(ValueError):
        evidence.summarize_simulation(make_sim(observations="not-a-list"))


# ---------------------------------------------------------------------------
# Schema / shape tests
# ---------------------------------------------------------------------------


def test_model_entry_has_exact_schema_and_types():
    entry = evidence.make_model_entry("M01")
    assert list(entry) == list(evidence.MODEL_ENTRY_KEYS)
    assert entry["code"] == "M01"
    assert entry["model_name"] == "Cost-Down Learning Curve"
    assert type(entry["gnn_valid"]) is bool
    for key in ("variables", "connections", "parsed_num_states", "parsed_num_observations",
                "parsed_num_actions", "num_timesteps"):
        assert type(entry[key]) is int, key
    for key in ("observation_counts", "action_counts"):
        assert type(entry[key]) is list
        assert len(entry[key]) == 3
        assert all(type(value) is int for value in entry[key])
    for key in ("mean_variational_free_energy", "mean_neg_efe", "runtime_seconds"):
        assert type(entry[key]) is float, key
    for key in ("gnn_valid", "rendered", "executed", "simulation_success", "all_beliefs_valid"):
        assert type(entry[key]) is bool, key


def test_aggregate_summary_has_exact_schema_counts_and_json_types():
    good = populated_entry("M01")
    bad = evidence.make_model_entry("M02")
    summary = evidence.build_aggregate_summary(
        {"M01": good, "M02": bad},
        gnn_commit="abc123",
        gnn_version="2026.12.16",
        pymdp_version="1.0.5",
        generated_at="2026-01-02T03:04:05Z",
    )
    assert list(summary) == list(evidence.SUMMARY_KEYS)
    assert summary["schema_version"] == "1.0"
    assert summary["generated_at"] == "2026-01-02T03:04:05Z"
    assert summary["gnn_commit"] == "abc123"
    assert summary["gnn_version"] == "2026.12.16"
    assert summary["pymdp_version"] == "1.0.5"
    assert list(summary["counts"]) == list(evidence.COUNT_KEYS)
    assert summary["counts"] == {
        "models": 2,
        "gnn_valid": 1,
        "rendered": 1,
        "executed": 1,
        "simulated": 1,
    }
    assert list(summary["models"]) == ["M01", "M02"]
    assert list(summary["models"]["M01"]) == list(evidence.MODEL_ENTRY_KEYS)
    assert list(summary["models"]["M02"]) == list(evidence.MODEL_ENTRY_KEYS)
    assert summary["models"]["M01"]["observation_counts"] == [5, 1, 6]
    assert summary["models"]["M01"]["action_counts"] == [0, 0, 12]
    assert summary["models"]["M01"]["mean_neg_efe"] == pytest.approx(-0.5)
    # JSON-round-trip preserves the exact schema.
    round_tripped = json.loads(json.dumps(summary))
    assert round_tripped == summary
    assert list(round_tripped["models"]["M01"]) == list(evidence.MODEL_ENTRY_KEYS)


def test_generated_at_is_iso8601_utc():
    stamp = evidence.now_utc_iso()
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", stamp)


def test_report_markdown_contains_table_counts_provenance_and_failures():
    good = populated_entry("M01")
    bad = evidence.make_model_entry("M02", model_name="Broken | Model")
    summary = evidence.build_aggregate_summary(
        {"M01": good, "M02": bad},
        gnn_commit="abc123",
        gnn_version="2026.12.16",
        pymdp_version="1.0.5",
        generated_at="2026-01-02T03:04:05Z",
    )
    validation = make_validation_report(["M01", "M02"], ok=False)
    validation["global_errors"] = ["duplicate something"]
    report = evidence.format_report_markdown(
        summary,
        total_wall_time_seconds=12.3456,
        python_version="3.12.1",
        command="python scripts/collect_evidence.py",
        failures={"M02": ["simulated failure for M02"]},
        validation_report=validation,
        skipped_simulation_codes=["M02"],
        not_attempted=[],
    )
    assert "| M01 | Cost-Down Learning Curve | yes | yes | yes | 12 | [0, 0, 12] | 1.2500 | -0.5000 |" in report
    assert "| M02 | Broken \\| Model | no | no | skipped | 0 | [0, 0, 0] | 0.0000 | 0.0000 |" in report
    assert "| Models | 2 |" in report
    assert "Repo validation (`validation.json`): **FAIL**" in report
    assert "- `M02`: simulated failure for M02" in report
    assert "duplicate something" in report
    assert "2026-01-02T03:04:05Z" in report
    assert "abc123" in report
    assert "12.3456" not in report and "12.346" in report
    assert "neg-EFE" in report and "neg_efe" in report
    assert "Not Attempted" not in report


def test_report_markdown_lists_not_attempted_codes():
    summary = evidence.build_aggregate_summary(
        {"M01": populated_entry("M01")},
        gnn_commit="",
        gnn_version="",
        pymdp_version="",
        generated_at="2026-01-02T03:04:05Z",
    )
    report = evidence.format_report_markdown(
        summary,
        total_wall_time_seconds=1.0,
        python_version="3.12.1",
        command="cmd",
        failures={},
        validation_report=make_validation_report(["M01"], ok=True),
        skipped_simulation_codes=[],
        not_attempted=["M02", "M03"],
    )
    assert "## Not Attempted" in report
    assert "`M02`, `M03`" in report


# ---------------------------------------------------------------------------
# Selection / CLI precheck tests
# ---------------------------------------------------------------------------


def test_resolve_codes_default_is_all_46_in_corpus_order():
    codes = evidence.resolve_codes(None)
    assert len(codes) == 46
    assert codes[0] == "M01" and codes[-1] == "M46"
    assert evidence.resolve_codes(["m02", "M01", "M02"]) == ["M01", "M02"]
    with pytest.raises(ValueError, match="Unknown model code"):
        evidence.resolve_codes(["M99"])
    with pytest.raises(ValueError, match="No model codes"):
        evidence.resolve_codes([])


def test_collect_evidence_default_requires_all_model_files(tmp_path, monkeypatch):
    install_fake_model_files(monkeypatch, tmp_path, existing_codes=["M01"])
    out_dir = tmp_path / "out"
    with pytest.raises(evidence.MissingModelFilesError) as excinfo:
        evidence.collect_evidence(codes=None, out_dir=out_dir)
    missing_codes = [code for code, _rel in excinfo.value.missing]
    assert len(missing_codes) == 45
    assert "M02" in missing_codes and "M46" in missing_codes
    assert "M02" in str(excinfo.value)
    assert "45 code(s)" in str(excinfo.value)
    assert not out_dir.exists()


def test_cli_default_requires_all_model_files_with_clear_list(tmp_path, monkeypatch, capsys):
    install_fake_model_files(monkeypatch, tmp_path, existing_codes=["M01"])
    cli = load_cli_module()
    out_dir = tmp_path / "out"
    rc = cli.main(["--out-dir", str(out_dir)])
    captured = capsys.readouterr()
    assert rc != 0
    assert "Missing model file(s) for 45 code(s)" in captured.err
    assert "M02" in captured.err
    assert "M46" in captured.err
    assert not out_dir.exists()


def test_cli_parses_codes_and_defaults():
    cli = load_cli_module()
    parser = cli.build_parser()
    defaults = parser.parse_args([])
    assert defaults.workers == 1
    assert defaults.timeout == evidence.DEFAULT_TIMEOUT
    assert defaults.only_existing is False
    assert defaults.skip_simulation is False
    assert defaults.verbose is False
    assert cli.parse_codes(["m01, M02", "M03"]) == ["M01", "M02", "M03"]
    assert cli.parse_codes(None) is None


# ---------------------------------------------------------------------------
# Orchestration tests with fake model runners
# ---------------------------------------------------------------------------


def test_collect_evidence_only_existing_writes_summary_validation_and_report(
    tmp_path, monkeypatch
):
    install_fake_model_files(monkeypatch, tmp_path, existing_codes=["M01"])
    validation_calls: list[Any] = []
    patch_orchestration_env(monkeypatch, validation_calls)
    fake_collect, calls = make_fake_collect_model()
    monkeypatch.setattr(evidence, "collect_model", fake_collect)

    out_dir = tmp_path / "out"
    result = evidence.collect_evidence(
        codes=None,
        out_dir=out_dir,
        only_existing=True,
        command="python scripts/collect_evidence.py --only-existing",
    )
    assert result["ok"] is True
    assert calls == ["M01"]
    assert result["selected_codes"] == ["M01"]
    assert result["attempted_codes"] == ["M01"]
    assert result["not_attempted"] == []
    assert len(result["missing_model_files"]) == 45

    summary = json.loads((out_dir / "summary.json").read_text(encoding="utf-8"))
    assert list(summary) == list(evidence.SUMMARY_KEYS)
    assert summary["schema_version"] == "1.0"
    assert summary["gnn_commit"] == "abc123def456"
    assert summary["gnn_version"] == "2026.12.16"
    assert summary["pymdp_version"] == "1.0.5"
    assert summary["counts"] == {
        "models": 1,
        "gnn_valid": 1,
        "rendered": 1,
        "executed": 1,
        "simulated": 1,
    }
    assert list(summary["models"]) == ["M01"]
    entry = summary["models"]["M01"]
    assert list(entry) == list(evidence.MODEL_ENTRY_KEYS)
    assert entry["observation_counts"] == [5, 1, 6]
    assert entry["action_counts"] == [0, 0, 12]
    assert entry["mean_variational_free_energy"] == pytest.approx(1.5)
    assert entry["mean_neg_efe"] == pytest.approx(0.75)

    assert validation_calls == [
        {"codes": ["M01"], "run_gnn": True, "only_existing": False}
    ]
    validation = json.loads((out_dir / "validation.json").read_text(encoding="utf-8"))
    assert validation["ok"] is True
    assert validation["counts"]["selected"] == 1

    report = (out_dir / "report.md").read_text(encoding="utf-8")
    assert "| M01 | Cost-Down Learning Curve | yes | yes | yes | 12 | [0, 0, 12] | 1.5000 | 0.7500 |" in report
    assert "Repo validation (`validation.json`): **PASS**" in report
    # per-model summary written by the fake runner still uses the exact entry schema
    per_model = json.loads((out_dir / "models" / "M01" / "summary.json").read_text(encoding="utf-8"))
    assert list(per_model) == list(evidence.MODEL_ENTRY_KEYS)


def test_collect_evidence_skip_simulation_marks_not_executed(tmp_path, monkeypatch):
    install_fake_model_files(monkeypatch, tmp_path, existing_codes=["M01"])
    validation_calls: list[Any] = []
    patch_orchestration_env(monkeypatch, validation_calls)
    fake_collect, calls = make_fake_collect_model()
    monkeypatch.setattr(evidence, "collect_model", fake_collect)

    out_dir = tmp_path / "out"
    result = evidence.collect_evidence(
        codes=["M01"], out_dir=out_dir, skip_simulation=True, command="cmd"
    )
    assert result["ok"] is True
    assert calls == ["M01"]
    summary = result["summary"]
    assert summary["counts"] == {
        "models": 1,
        "gnn_valid": 1,
        "rendered": 1,
        "executed": 0,
        "simulated": 0,
    }
    entry = summary["models"]["M01"]
    assert entry["rendered"] is True
    assert entry["executed"] is False
    assert entry["simulation_success"] is False
    report = (out_dir / "report.md").read_text(encoding="utf-8")
    assert "| M01 | Cost-Down Learning Curve | yes | yes | skipped | 0 |" in report


@pytest.mark.parametrize(
    ("keep_going", "expected_calls", "expected_not_attempted"),
    [
        (False, ["M01"], ["M02"]),
        (True, ["M01", "M02"], []),
    ],
)
def test_collect_evidence_failure_fail_fast_vs_keep_going(
    tmp_path, monkeypatch, keep_going, expected_calls, expected_not_attempted
):
    install_fake_model_files(monkeypatch, tmp_path, existing_codes=["M01", "M02"])
    validation_calls: list[Any] = []
    patch_orchestration_env(monkeypatch, validation_calls)
    fake_collect, calls = make_fake_collect_model(fail_codes={"M01"})
    monkeypatch.setattr(evidence, "collect_model", fake_collect)

    out_dir = tmp_path / "out"
    result = evidence.collect_evidence(
        codes=["M01", "M02"],
        out_dir=out_dir,
        keep_going=keep_going,
        command="cmd",
    )
    assert result["ok"] is False
    assert calls == expected_calls
    assert result["attempted_codes"] == expected_calls
    assert result["not_attempted"] == expected_not_attempted
    assert "simulated failure for M01" in " ".join(result["failures"]["M01"])

    summary = json.loads((out_dir / "summary.json").read_text(encoding="utf-8"))
    assert list(summary["models"]) == expected_calls
    assert summary["counts"]["models"] == len(expected_calls)
    report = (out_dir / "report.md").read_text(encoding="utf-8")
    assert "simulated failure for M01" in report
    if expected_not_attempted:
        assert "## Not Attempted" in report
        assert "`M02`" in report
    else:
        assert "## Not Attempted" not in report
    assert validation_calls[0]["codes"] == expected_calls


def test_collect_evidence_repo_validation_failure_marks_not_ok(tmp_path, monkeypatch):
    install_fake_model_files(monkeypatch, tmp_path, existing_codes=["M01"])
    validation_calls: list[Any] = []
    patch_orchestration_env(monkeypatch, validation_calls)
    monkeypatch.setattr(
        evidence,
        "validate_all",
        lambda codes=None, run_gnn=True, only_existing=False: make_validation_report(
            ["M01"], ok=False
        ),
    )
    fake_collect, _calls = make_fake_collect_model()
    monkeypatch.setattr(evidence, "collect_model", fake_collect)

    out_dir = tmp_path / "out"
    result = evidence.collect_evidence(codes=["M01"], out_dir=out_dir, command="cmd")
    assert result["ok"] is False
    assert result["failures"] == {}
    report = (out_dir / "report.md").read_text(encoding="utf-8")
    assert "Repo validation (`validation.json`): **FAIL**" in report
    assert "Repo validation: 1 failed of 1 selected; failed codes: M01" in report


def test_collect_evidence_parallel_workers_process_all_in_order(tmp_path, monkeypatch):
    install_fake_model_files(monkeypatch, tmp_path, existing_codes=["M01", "M02", "M33"])
    validation_calls: list[Any] = []
    patch_orchestration_env(monkeypatch, validation_calls)
    fake_collect, calls = make_fake_collect_model()
    monkeypatch.setattr(evidence, "collect_model", fake_collect)

    out_dir = tmp_path / "out"
    result = evidence.collect_evidence(
        codes=["M33", "M01", "M02"], out_dir=out_dir, workers=2, command="cmd"
    )
    assert result["ok"] is True
    assert sorted(calls) == ["M01", "M02", "M33"]
    assert result["attempted_codes"] == ["M01", "M02", "M33"]
    summary = json.loads((out_dir / "summary.json").read_text(encoding="utf-8"))
    assert list(summary["models"]) == ["M01", "M02", "M33"]
    assert summary["counts"]["simulated"] == 3


def test_cli_only_existing_success_prints_summary(tmp_path, monkeypatch, capsys):
    install_fake_model_files(monkeypatch, tmp_path, existing_codes=["M01"])
    validation_calls: list[Any] = []
    patch_orchestration_env(monkeypatch, validation_calls)
    fake_collect, calls = make_fake_collect_model()
    monkeypatch.setattr(evidence, "collect_model", fake_collect)

    cli = load_cli_module()
    out_dir = tmp_path / "out"
    rc = cli.main(["--out-dir", str(out_dir), "--only-existing", "--verbose"])
    captured = capsys.readouterr()
    assert rc == 0
    assert calls == ["M01"]
    assert "Models: 1 | GNN valid: 1 | Rendered: 1 | Executed: 1 | Simulated: 1" in captured.out
    assert (out_dir / "summary.json").is_file()
    assert (out_dir / "report.md").is_file()
    assert (out_dir / "validation.json").is_file()


# ---------------------------------------------------------------------------
# Per-model failure recording (fake GNN CLI)
# ---------------------------------------------------------------------------


def test_collect_model_records_extract_cardinality_failure(tmp_path, monkeypatch):
    model_file = tmp_path / "model.gnn.md"
    model_file.write_text("## ModelName\n\nDummy Model\n", encoding="utf-8")
    monkeypatch.setattr(evidence, "model_file_path", lambda code: model_file)

    calls: list[list[str]] = []

    def fake_call_gnn(args, timeout=300):
        calls.append(list(args))
        if args[0] == "validate":
            payload = {
                "status": "success",
                "data": {
                    "valid": True,
                    "compliance": {"level": "compliance", "compliant": True},
                    "variables_count": 12,
                    "connections_count": 11,
                },
                "error": None,
                "meta": {"version": "2026.12.16", "command": "validate"},
            }
            return gnn.GNNResult(True, ["gnn", *args], 0, payload, "", "")
        if args[0] == "extract":
            payload = {
                "status": "success",
                "data": {
                    "model_name": "Dummy Model",
                    "num_states": 2,
                    "num_observations": 3,
                    "num_actions": 3,
                    "A_matrix": [[0.5, 0.5], [0.5, 0.5]],
                    "B_matrix": [[[0.5, 0.5], [0.5, 0.5]]] * 3,
                    "C_vector": [0.0, 0.0, 0.0],
                    "D_vector": [0.5, 0.5],
                    "E_vector": [0.33, 0.33, 0.33],
                },
                "error": None,
                "meta": {"version": "2026.12.16", "command": "extract"},
            }
            return gnn.GNNResult(True, ["gnn", *args], 0, payload, "", "")
        raise AssertionError(f"unexpected gnn call: {args}")

    monkeypatch.setattr(evidence.gnn, "call_gnn", fake_call_gnn)

    out_dir = tmp_path / "out"
    run = evidence.collect_model("M01", out_dir, timeout=5)
    assert run.ok is False
    assert [call[0] for call in calls] == ["validate", "extract"]
    entry = run.entry
    assert list(entry) == list(evidence.MODEL_ENTRY_KEYS)
    assert entry["gnn_valid"] is True
    assert entry["variables"] == 12
    assert entry["connections"] == 11
    assert entry["parsed_num_states"] == 2
    assert entry["parsed_num_observations"] == 3
    assert entry["parsed_num_actions"] == 3
    assert entry["rendered"] is False
    assert entry["executed"] is False
    assert entry["simulation_success"] is False
    assert entry["observation_counts"] == [0, 0, 0]
    assert entry["action_counts"] == [0, 0, 0]
    assert any("matrix parse failed" in error or "extract" in error for error in run.errors)
    model_dir = out_dir / "models" / "M01"
    assert (model_dir / "gnn_validation.json").is_file()
    assert (model_dir / "extracted.json").is_file()
    assert not (model_dir / "render.json").exists()
    assert (model_dir / "summary.json").is_file()
    provenance = json.loads((model_dir / "provenance.json").read_text(encoding="utf-8"))
    assert provenance["gnn_validation"]["compliance"] == "compliance"
    assert provenance["extract"]["matrix_shapes"]["A_matrix"] is None
    assert provenance["render"]["skipped"] is True
    assert provenance["errors"]
    summary = json.loads((model_dir / "summary.json").read_text(encoding="utf-8"))
    assert list(summary) == list(evidence.MODEL_ENTRY_KEYS)


def test_collect_model_records_validate_failure_and_continues_to_extract(tmp_path, monkeypatch):
    model_file = tmp_path / "model.gnn.md"
    model_file.write_text("## ModelName\n\nDummy Model\n", encoding="utf-8")
    monkeypatch.setattr(evidence, "model_file_path", lambda code: model_file)

    calls: list[list[str]] = []

    def fake_call_gnn(args, timeout=300):
        calls.append(list(args))
        if args[0] == "validate":
            payload = {
                "status": "error",
                "data": None,
                "error": "strict validation failed on warning",
                "meta": {"version": "2026.12.16", "command": "validate"},
            }
            return gnn.GNNResult(False, ["gnn", *args], 1, payload, "", "")
        if args[0] == "extract":
            payload = {
                "status": "success",
                "data": {
                    "model_name": "Dummy Model",
                    "num_states": 3,
                    "num_observations": 3,
                    "num_actions": 3,
                    "A_matrix": [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
                    "B_matrix": [[[1, 0, 0], [0, 1, 0], [0, 0, 1]]] * 3,
                    "C_vector": [0.0, 0.0, 0.0],
                    "D_vector": [0.33, 0.33, 0.34],
                    "E_vector": [0.33, 0.33, 0.34],
                },
                "error": None,
                "meta": {"version": "2026.12.16", "command": "extract"},
            }
            return gnn.GNNResult(True, ["gnn", *args], 0, payload, "", "")
        if args[0] == "render":
            payload = {"status": "error", "data": None, "error": "render refused invalid model"}
            return gnn.GNNResult(False, ["gnn", *args], 1, payload, "", "")
        raise AssertionError(f"unexpected gnn call: {args}")

    monkeypatch.setattr(evidence.gnn, "call_gnn", fake_call_gnn)

    out_dir = tmp_path / "out"
    run = evidence.collect_model("M01", out_dir, timeout=5)
    assert run.ok is False
    assert [call[0] for call in calls] == ["validate", "extract"]
    assert run.entry["gnn_valid"] is False
    assert run.entry["variables"] == 0
    assert run.entry["parsed_num_states"] == 3
    assert run.entry["rendered"] is False
    assert any("validate" in error for error in run.errors)
    assert any("matrix parse failed" in error or "extract" in error for error in run.errors)


# ---------------------------------------------------------------------------
# Real integration test on M01 (skipped when the live GNN CLI is unavailable)
# ---------------------------------------------------------------------------


def test_m01_real_pipeline_integration(tmp_path):
    if gnn.find_gnn() is None or gnn.gnn_python() is None:
        pytest.skip("GNN CLI/Python not available (set GNN_HOME or GNN_BIN)")
    if not evidence.model_file_path("M01").is_file():
        pytest.skip("M01 model file not present in this checkout")

    out_dir = tmp_path / "evidence"
    result = evidence.collect_evidence(
        codes=["M01"],
        out_dir=out_dir,
        timeout=300,
        command="pytest tests/test_evidence.py::test_m01_real_pipeline_integration",
    )
    assert result["ok"] is True, result["failures"]
    assert result["attempted_codes"] == ["M01"]
    assert result["not_attempted"] == []

    summary = json.loads((out_dir / "summary.json").read_text(encoding="utf-8"))
    assert list(summary) == list(evidence.SUMMARY_KEYS)
    assert summary["schema_version"] == "1.0"
    assert summary["gnn_commit"]
    assert summary["gnn_version"]
    assert summary["pymdp_version"]
    assert list(summary["counts"]) == list(evidence.COUNT_KEYS)
    assert summary["counts"] == {
        "models": 1,
        "gnn_valid": 1,
        "rendered": 1,
        "executed": 1,
        "simulated": 1,
    }
    assert list(summary["models"]) == ["M01"]
    entry = summary["models"]["M01"]
    assert list(entry) == list(evidence.MODEL_ENTRY_KEYS)
    assert entry["code"] == "M01"
    assert entry["model_name"] == "Cost-Down Learning Curve"
    assert entry["gnn_valid"] is True
    assert entry["variables"] == 17
    assert entry["connections"] == 20
    assert (entry["parsed_num_states"], entry["parsed_num_observations"], entry["parsed_num_actions"]) == (12, 12, 4)
    assert entry["rendered"] is True
    assert entry["executed"] is True
    assert entry["simulation_success"] is True
    assert entry["all_beliefs_valid"] is True
    assert entry["num_timesteps"] == 12
    assert len(entry["observation_counts"]) == 12
    assert len(entry["action_counts"]) == 4
    assert sum(entry["observation_counts"]) == entry["num_timesteps"]
    assert sum(entry["action_counts"]) == entry["num_timesteps"]
    assert isinstance(entry["mean_variational_free_energy"], float)
    assert isinstance(entry["mean_neg_efe"], float)
    assert entry["runtime_seconds"] > 0.0
    assert type(entry["gnn_valid"]) is bool
    assert type(entry["rendered"]) is bool
    assert type(entry["executed"]) is bool
    assert type(entry["simulation_success"]) is bool
    assert type(entry["all_beliefs_valid"]) is bool

    model_dir = out_dir / "models" / "M01"
    for name in (
        "gnn_validation.json",
        "extracted.json",
        "render.json",
        "rendered_pymdp.py",
        "rendered_pymdp.py.sha256",
        "simulation.json",
        "run.log",
        "summary.json",
        "provenance.json",
    ):
        assert (model_dir / name).is_file(), name

    rendered_bytes = (model_dir / "rendered_pymdp.py").read_bytes()
    digest = hashlib.sha256(rendered_bytes).hexdigest()
    sidecar = (model_dir / "rendered_pymdp.py.sha256").read_text(encoding="utf-8").strip()
    assert sidecar == f"{digest}  rendered_pymdp.py"
    # The evidence copy is read-only.
    assert stat.S_IMODE((model_dir / "rendered_pymdp.py").stat().st_mode) & 0o222 == 0

    sim = json.loads((model_dir / "simulation.json").read_text(encoding="utf-8"))
    stats = evidence.summarize_simulation(
        sim,
        n_obs=len(entry["observation_counts"]),
        n_actions=len(entry["action_counts"]),
    )
    assert entry["observation_counts"] == stats["observation_counts"]
    assert entry["action_counts"] == stats["action_counts"]
    assert entry["mean_variational_free_energy"] == pytest.approx(stats["mean_variational_free_energy"])
    assert entry["mean_neg_efe"] == pytest.approx(stats["mean_neg_efe"])
    assert sim["success"] is True
    assert sim["schema_version"] == "pymdp_simulation_v1"

    provenance = json.loads((model_dir / "provenance.json").read_text(encoding="utf-8"))
    assert provenance["gnn_validation"]["compliance"] == "compliance"
    assert provenance["extract"]["matrix_shapes"] == {
        "A_matrix": [12, 12],
        "B_matrix": [4, 12, 12],
        "C_vector": [12],
        "D_vector": [12],
        "E_vector": [4],
    }
    assert provenance["render"]["artifact_sha256"] == digest
    assert provenance["execution"]["returncode"] == 0
    assert provenance["errors"] == []

    simulation_envelope = json.loads((model_dir / "gnn_validation.json").read_text(encoding="utf-8"))
    assert simulation_envelope["status"] == "success"
    assert simulation_envelope["data"]["valid"] is True
    extracted_envelope = json.loads((model_dir / "extracted.json").read_text(encoding="utf-8"))
    assert extracted_envelope["status"] == "success"
    render_envelope = json.loads((model_dir / "render.json").read_text(encoding="utf-8"))
    assert render_envelope["status"] == "success"
    run_log = (model_dir / "run.log").read_text(encoding="utf-8")
    assert "returncode: 0" in run_log
    assert digest in run_log

    validation = json.loads((out_dir / "validation.json").read_text(encoding="utf-8"))
    assert validation["ok"] is True
    assert validation["selected_codes"] == ["M01"]
    assert validation["ideas"]["M01"]["ok"] is True
    report = (out_dir / "report.md").read_text(encoding="utf-8")
    assert "| M01 | Cost-Down Learning Curve | yes | yes | yes | 12 |" in report
    assert "Repo validation (`validation.json`): **PASS**" in report
    assert "mean_neg_efe" in report and "neg-EFE" in report


# ---------------------------------------------------------------------------
# Hardening regression tests (strict JSON, path hygiene, traversal guards)
# ---------------------------------------------------------------------------


def test_summarize_simulation_rejects_nonfinite_numbers():
    with pytest.raises(ValueError, match="non-finite"):
        evidence.summarize_simulation(
            make_sim(expected_free_energy=[[float("nan"), 1.0, 2.0]])
        )
    with pytest.raises(ValueError, match="non-finite"):
        evidence.summarize_simulation(
            make_sim(variational_free_energy=[1.0, float("inf")])
        )


def test_strict_json_loader_rejects_nan_and_infinity(tmp_path):
    for token in ("NaN", "Infinity", "-Infinity"):
        with pytest.raises(ValueError, match="non-standard JSON constant"):
            evidence.loads_json_strict(f'{{"value": {token}}}')
    assert evidence.loads_json_strict('{"value": 1.5}') == {"value": 1.5}
    path = tmp_path / "bad.json"
    path.write_text('{"value": NaN}\n', encoding="utf-8")
    with pytest.raises(ValueError, match="non-standard JSON constant"):
        evidence.loads_json_strict(path.read_text(encoding="utf-8"))


def test_write_json_rejects_nonfinite_values(tmp_path):
    with pytest.raises(ValueError):
        evidence.write_json({"mean_neg_efe": float("nan")}, tmp_path / "out.json")


def test_provenance_path_sanitization_and_command_normalization():
    users_root = "/" + "Users"
    volumes_root = "/" + "Volumes"
    assert evidence._sanitize_text_paths(f"{users_root}/alice/project/model.gnn.md") == "model.gnn.md"
    command = [
        f"{volumes_root}/GitVault/gnn/.venv/bin/gnn",
        "validate",
        f"{users_root}/alice/project/ideas/M01/model.gnn.md",
        "--json",
    ]
    sanitized = evidence._sanitize_command(command)
    assert sanitized[0] == "gnn"
    assert all(not str(token).startswith(f"{users_root}/") for token in sanitized)
    assert all(not str(token).startswith(f"{volumes_root}/") for token in sanitized)

    envelope = evidence._sanitize_envelope(
        {
            "status": "success",
            "command": command,
            "data": {"file": f"{users_root}/alice/project/ideas/M01/model.gnn.md"},
        }
    )
    assert envelope["command"][0] == "gnn"
    assert envelope["data"]["file"] == "model.gnn.md"


def test_locate_simulation_file_rejects_traversal_and_accepts_safe_names(tmp_path):
    run_dir = tmp_path / "run"
    base = run_dir / "output" / "pymdp_simulations"
    safe = base / "Cost-Down Learning Curve"
    safe.mkdir(parents=True)
    target = safe / "simulation_results.json"
    target.write_text("{}", encoding="utf-8")
    assert evidence._locate_simulation_file(run_dir, "Cost-Down Learning Curve") == target
    for bad_name in ("../evil", "a/b", "a\\b", "..", ".", "", "name\x00x"):
        assert evidence._locate_simulation_file(run_dir, bad_name) is None


def test_locate_rendered_artifact_is_restricted_to_temp_render_dir(tmp_path):
    render_out = tmp_path / "render"
    render_out.mkdir()
    inside = render_out / "model_pymdp.py"
    inside.write_text("# rendered\n", encoding="utf-8")
    outside = tmp_path / "outside.py"
    outside.write_text("# outside\n", encoding="utf-8")

    assert evidence._locate_rendered_artifact({"artifact": str(inside)}, render_out) == inside
    # An outside artifact path is ignored; the only .py file inside the render dir is used.
    assert evidence._locate_rendered_artifact({"artifact": str(outside)}, render_out) == inside

    other = tmp_path / "other_render"
    other.mkdir()
    assert evidence._locate_rendered_artifact({"artifact": str(outside)}, other) is None
