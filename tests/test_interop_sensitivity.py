"""Tests for the interoperability sensitivity/robustness analysis."""

from __future__ import annotations

import copy
import json
import math
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from gnn_a16z_2027 import interop_sensitivity as sens  # noqa: E402
from gnn_a16z_2027.interop_sensitivity import (  # noqa: E402
    Condition,
    average_ranks,
    compute_condition_deltas,
    compute_horizon_effect,
    compute_seed_blocks,
    condense_chains,
    confirm_default,
    population_sd,
    run_sensitivity,
    spearman_rank_correlation,
    summarize_condition,
)
from gnn_a16z_2027.paths import IDEAS_DIR, INTEROP_DIR  # noqa: E402

REQUIRED_CONDITION_SUMMARY_KEYS = {
    "n_chains",
    "edges",
    "coverage_models",
    "uncovered",
    "mean_response_rate",
    "min_edge_response_rate",
    "max_edge_response_rate",
    "degenerate_edges",
    "strict_between_0_and_1_edges",
    "coupled_action_totals",
    "baseline_action_totals",
}


def _entry(chain_defs: dict[str, dict], *, models_covered=(("M01", "M02")), models_expected=2):
    """Build a compact condition entry from synthetic rate/action-count definitions.

    ``chain_defs`` maps chain id to ``{"kind", "sequence", "edges": {edge_key: (rate,
    coupled_counts, baseline_counts, n_observations)}}``.
    """
    chains = {}
    for chain_id, spec in chain_defs.items():
        per_edge = {}
        for edge_key, (rate, coupled, baseline, n_obs) in spec["edges"].items():
            per_edge[edge_key] = {
                "response_rate": rate,
                "coupled_action_counts": list(coupled),
                "baseline_action_counts": list(baseline),
                "n_observations": n_obs,
            }
        rates = [effect["response_rate"] for effect in per_edge.values()]
        chains[chain_id] = {
            "kind": spec.get("kind", "section_loop"),
            "sequence": spec.get("sequence", ["M01", "M02"]),
            "mean_response_rate": sum(rates) / len(rates),
            "per_edge_effects": per_edge,
        }
    coverage = {
        "models_expected": models_expected,
        "models_covered": list(models_covered),
        "uncovered": [],
    }
    return {"summary": summarize_condition(chains, coverage), "chains": chains}


def _assert_schema(result: dict) -> None:
    json.dumps(result, allow_nan=False)
    assert result["schema_version"] == "1.0"
    assert set(result) >= {"schema_version", "generated_at", "source", "conditions", "comparison", "validation"}
    assert result["generated_at"].endswith("Z")
    assert set(result["source"]) >= {"chains_file", "gnn_commit", "gnn_version", "pymdp_version"}
    assert isinstance(result["conditions"], dict) and "default" in result["conditions"]
    for name, entry in result["conditions"].items():
        assert isinstance(name, str)
        assert isinstance(entry["steps"], int) and entry["steps"] >= 1
        assert isinstance(entry["seeds"], list) and entry["seeds"]
        assert REQUIRED_CONDITION_SUMMARY_KEYS <= set(entry["summary"])
        assert isinstance(entry["chains"], dict)
        for chain in entry["chains"].values():
            assert set(chain) == {"kind", "sequence", "mean_response_rate", "per_edge_effects"}
            for effect in chain["per_edge_effects"].values():
                assert set(effect) == {
                    "response_rate",
                    "coupled_action_counts",
                    "baseline_action_counts",
                    "n_observations",
                }
    comparison = result["comparison"]
    assert set(comparison) == {"condition_deltas", "seed_blocks", "horizon_effect"}
    assert set(comparison["condition_deltas"]) == set(result["conditions"])
    for delta in comparison["condition_deltas"].values():
        assert "mean_response_rate_delta" in delta
        assert "rank_correlation_vs_default" in delta
    seed_blocks = comparison["seed_blocks"]
    assert set(seed_blocks) >= {
        "blocks",
        "per_edge_range",
        "chain_mean_ranges",
        "overall_range",
        "max_edge_range",
        "max_edge_range_key",
    }
    for entry in seed_blocks["per_edge_range"].values():
        assert set(entry) == {"min", "max", "mean", "sd", "values_by_block"}
    horizon = comparison["horizon_effect"]
    assert set(horizon) >= {"conditions", "per_edge_range", "chain_mean_ranges", "overall_range"}
    for entry in horizon["per_edge_range"].values():
        assert set(entry) == {"min", "max", "mean", "sd", "values_by_condition"}
    validation = result["validation"]
    assert isinstance(validation["committed_default_matches"], bool)
    assert isinstance(validation["conditions_run"], list)


# ---------------------------------------------------------------------------
# Rank correlation and dispersion helpers
# ---------------------------------------------------------------------------


def test_average_ranks_handles_ties() -> None:
    assert average_ranks([10, 20, 30]) == [1.0, 2.0, 3.0]
    assert average_ranks([5, 5, 1]) == [2.5, 2.5, 1.0]
    assert average_ranks([2, 2, 2]) == [2.0, 2.0, 2.0]


def test_spearman_rank_correlation_basic_and_tied() -> None:
    assert spearman_rank_correlation([1, 2, 3, 4], [10, 20, 30, 40]) == pytest.approx(1.0)
    assert spearman_rank_correlation([1, 2, 3, 4], [40, 30, 20, 10]) == pytest.approx(-1.0)
    # Strictly monotone nonlinear transform preserves rank correlation.
    assert spearman_rank_correlation([1, 2, 3, 4], [1, 8, 27, 64]) == pytest.approx(1.0)
    # Average-rank ties: [1,1,2] vs [1,2,3] -> ranks [1.5,1.5,3] vs [1,2,3].
    rho = spearman_rank_correlation([1, 1, 2], [1, 2, 3])
    assert rho is not None and 0.8 < rho < 0.9
    assert spearman_rank_correlation([1, 2], [5, 5]) is None
    assert spearman_rank_correlation([1], [2]) is None
    with pytest.raises(ValueError):
        spearman_rank_correlation([1, 2], [1])


def test_population_sd() -> None:
    assert population_sd([2, 4, 6]) == pytest.approx(math.sqrt(8 / 3))
    assert population_sd([3.5]) == 0.0
    assert population_sd([]) == 0.0


# ---------------------------------------------------------------------------
# Condensing and summarizing
# ---------------------------------------------------------------------------


def test_condense_chains_and_summarize_condition() -> None:
    raw = {
        "chains": [
            {
                "id": "c1",
                "kind": "section_loop",
                "sequence": ["M01", "M02", "M03"],
                "mean_response_rate": 0.5,
                "per_edge_effects": {
                    "M01->M02": {
                        "response_rate": 0.0,
                        "coupled_action_counts": [2, 3, 4],
                        "baseline_action_counts": [1, 1, 1],
                        "n_observations": 9,
                    },
                    "M02->M03": {
                        "response_rate": 1.0,
                        "coupled_action_counts": [1, 0, 2],
                        "baseline_action_counts": [1, 1, 1],
                        "n_observations": 3,
                    },
                },
            }
        ]
    }
    chains = condense_chains(raw)
    assert chains["c1"]["sequence"] == ["M01", "M02", "M03"]
    assert set(chains["c1"]["per_edge_effects"]) == {"M01->M02", "M02->M03"}
    coverage = {
        "models_expected": 3,
        "models_covered": ["M01", "M02", "M03"],
        "uncovered": [],
    }
    summary = summarize_condition(chains, coverage)
    assert summary["n_chains"] == 1
    assert summary["edges"] == 2
    assert summary["coverage_models"] == 3
    assert summary["uncovered"] == []
    assert summary["mean_response_rate"] == pytest.approx(0.5)
    assert summary["min_edge_response_rate"] == 0.0
    assert summary["max_edge_response_rate"] == 1.0
    assert summary["degenerate_edges"] == 2
    assert summary["strict_between_0_and_1_edges"] == 0
    assert summary["zero_response_edges"] == 1
    assert summary["full_response_edges"] == 1
    assert summary["coupled_action_totals"] == [3, 3, 6]
    assert summary["baseline_action_totals"] == [2, 2, 2]
    assert summary["mean_chain_mean_response_rate"] == pytest.approx(0.5)


# ---------------------------------------------------------------------------
# Condition deltas, seed blocks, horizon effect
# ---------------------------------------------------------------------------


def _synthetic_conditions() -> dict[str, dict]:
    default = _entry(
        {
            "chain-a": {"edges": {"M01->M02": (0.1, [1, 0, 0], [1, 0, 0], 10), "M02->M03": (0.3, [0, 1, 0], [0, 1, 0], 10)}},
            "chain-b": {"edges": {"M03->M04": (0.5, [1, 1, 0], [1, 0, 1], 10), "M04->M05": (0.5, [0, 1, 1], [1, 0, 1], 10)}},
        }
    )
    shifted = _entry(
        {
            "chain-a": {"edges": {"M01->M02": (0.15, [1, 0, 0], [1, 0, 0], 10), "M02->M03": (0.35, [0, 1, 0], [0, 1, 0], 10)}},
            "chain-b": {"edges": {"M03->M04": (0.3, [1, 1, 0], [1, 0, 1], 10), "M04->M05": (0.5, [0, 1, 1], [1, 0, 1], 10)}},
        }
    )
    return {"default": default, "shifted_seeds": shifted}


def test_compute_condition_deltas() -> None:
    conditions = _synthetic_conditions()
    deltas = compute_condition_deltas(conditions)
    ref = deltas["default"]
    assert ref["mean_response_rate_delta"] == 0.0
    assert ref["rank_correlation_vs_default"] == pytest.approx(1.0)
    shifted = deltas["shifted_seeds"]
    assert shifted["mean_response_rate_delta"] == pytest.approx(0.325 - 0.35)
    assert shifted["min_edge_delta"] == pytest.approx(0.15 - 0.1)
    assert shifted["max_edge_delta"] == pytest.approx(0.0)
    assert shifted["rank_correlation_vs_default"] == pytest.approx(1.0)
    assert shifted["chain_mean_deltas"]["chain-a"] == pytest.approx(0.05)
    assert shifted["chain_mean_deltas"]["chain-b"] == pytest.approx(-0.1)
    assert shifted["mean_abs_chain_mean_delta"] == pytest.approx(0.075)
    assert shifted["max_abs_chain_mean_delta"] == pytest.approx(0.1)
    assert shifted["max_abs_chain_mean_delta_chain"] == "chain-b"
    assert shifted["mean_abs_edge_rate_delta"] == pytest.approx(0.075)
    assert shifted["max_abs_edge_rate_delta"] == pytest.approx(0.2)
    assert shifted["max_abs_edge_rate_delta_edge"] == "chain-b:M03->M04"
    with pytest.raises(ValueError):
        compute_condition_deltas({"shifted_seeds": conditions["shifted_seeds"]})


def test_compute_seed_blocks_with_three_blocks() -> None:
    base = _synthetic_conditions()["default"]
    third = _entry(
        {
            "chain-a": {"edges": {"M01->M02": (0.6, [1, 0, 0], [1, 0, 0], 10), "M02->M03": (0.7, [0, 1, 0], [0, 1, 0], 10)}},
            "chain-b": {"edges": {"M03->M04": (0.8, [1, 1, 0], [1, 0, 1], 10), "M04->M05": (0.9, [0, 1, 1], [1, 0, 1], 10)}},
        }
    )
    conditions = {
        "default": base,
        "shifted_seeds": _synthetic_conditions()["shifted_seeds"],
        "third_seed_block": third,
    }
    blocks = compute_seed_blocks(conditions)
    assert blocks["blocks"] == ["default", "shifted_seeds", "third_seed_block"]
    assert blocks["n_edges"] == 4
    key = "chain-a:M01->M02"
    entry = blocks["per_edge_range"][key]
    values = [0.1, 0.15, 0.6]
    assert entry["values_by_block"] == {
        "default": 0.1,
        "shifted_seeds": 0.15,
        "third_seed_block": 0.6,
    }
    assert entry["min"] == 0.1 and entry["max"] == 0.6
    assert entry["mean"] == pytest.approx(sum(values) / 3)
    assert entry["sd"] == pytest.approx(population_sd(values))
    assert blocks["overall_range"] == [0.1, 0.9]
    assert blocks["max_edge_range_key"] in {"chain-a:M01->M02", "chain-b:M03->M04"}
    assert blocks["max_edge_range"] == pytest.approx(0.6 - 0.1)
    assert blocks["chain_mean_ranges"]["chain-a"] == [
        pytest.approx(0.2),
        pytest.approx(0.65),
    ]
    assert blocks["chain_mean_ranges"]["chain-b"] == [
        pytest.approx(0.4),
        pytest.approx(0.85),
    ]
    assert blocks["max_chain_mean_range"] == pytest.approx(0.45)
    assert blocks["max_chain_mean_range_chain"] in {"chain-a", "chain-b"}


def test_compute_horizon_effect_values_and_rank_correlation() -> None:
    short = _entry(
        {
            "chain-a": {"edges": {"M01->M02": (0.2, [1, 0, 0], [1, 0, 0], 10), "M02->M03": (0.4, [0, 1, 0], [0, 1, 0], 10)}},
            "chain-b": {"edges": {"M03->M04": (0.6, [1, 1, 0], [1, 0, 1], 10), "M04->M05": (0.8, [0, 1, 1], [1, 0, 1], 10)}},
        }
    )
    default = _entry(
        {
            "chain-a": {"edges": {"M01->M02": (0.25, [1, 0, 0], [1, 0, 0], 10), "M02->M03": (0.45, [0, 1, 0], [0, 1, 0], 10)}},
            "chain-b": {"edges": {"M03->M04": (0.5, [1, 1, 0], [1, 0, 1], 10), "M04->M05": (0.9, [0, 1, 1], [1, 0, 1], 10)}},
        }
    )
    long = _entry(
        {
            "chain-a": {"edges": {"M01->M02": (0.3, [1, 0, 0], [1, 0, 0], 10), "M02->M03": (0.5, [0, 1, 0], [0, 1, 0], 10)}},
            "chain-b": {"edges": {"M03->M04": (0.4, [1, 1, 0], [1, 0, 1], 10), "M04->M05": (0.7, [0, 1, 1], [1, 0, 1], 10)}},
        }
    )
    conditions = {"short_horizon": short, "default": default, "long_horizon": long}
    effect = compute_horizon_effect(conditions)
    assert effect["conditions"] == ["short_horizon", "default", "long_horizon"]
    entry = effect["per_edge_range"]["chain-b:M04->M05"]
    assert entry["values_by_condition"] == {
        "short_horizon": 0.8,
        "default": 0.9,
        "long_horizon": 0.7,
    }
    assert entry["min"] == 0.7 and entry["max"] == 0.9
    assert effect["mean_response_rate_by_condition"]["short_horizon"] == pytest.approx(0.5)
    assert effect["mean_response_rate_by_condition"]["default"] == pytest.approx(0.525)
    assert effect["mean_response_rate_by_condition"]["long_horizon"] == pytest.approx(0.475)
    assert effect["rank_correlation_vs_default"]["default"] == pytest.approx(1.0)
    # short chain order [0.3,0.7] vs default [0.35,0.7] -> rho 1; long [0.4,0.55] -> rho 1.
    assert effect["rank_correlation_vs_default"]["short_horizon"] == pytest.approx(1.0)
    assert effect["rank_correlation_vs_default"]["long_horizon"] == pytest.approx(1.0)
    assert effect["chain_mean_ranges"]["chain-a"] == [pytest.approx(0.3), pytest.approx(0.4)]


# ---------------------------------------------------------------------------
# Default confirmation mismatch detection
# ---------------------------------------------------------------------------


def test_confirm_default_reports_mismatches() -> None:
    broken_raw = {
        "summary": {
            "n_chains": 0,
            "mean_response_rate": 0.0,
            "min_edge_response_rate": 0.0,
            "max_edge_response_rate": 0.0,
        },
        "coverage": {
            "models_expected": 1,
            "models_covered": [],
            "uncovered": ["M01"],
            "chains_covering_all": False,
        },
        "chains": [],
    }
    committed = {"method": {"steps": 24}, "summary": {}, "chains": []}
    mismatches = confirm_default(broken_raw, committed)
    text = "\n".join(mismatches)
    assert "models_expected" in text
    assert "models_covered" in text
    assert "n_chains" in text
    assert "edges" in text
    assert "summary.mean_response_rate" in text
    assert "summary.min_edge_response_rate" in text
    assert "summary.max_edge_response_rate" in text


def test_confirm_default_reports_chain_and_edge_mismatches() -> None:
    # Build a structurally correct-shaped raw/committed pair from a mutated real committed file.
    committed_path = sens.DEFAULT_COMMITTED_PATH
    if not committed_path.is_file():
        pytest.skip("committed interop evidence not present")
    committed = json.loads(committed_path.read_text(encoding="utf-8"))
    raw = {
        "summary": dict(committed["summary"]),
        "coverage": dict(committed["coverage"]),
        "chains": copy.deepcopy(committed["chains"]),
    }
    # Make raw match the hard-coded constants if the committed file is the known default.
    assert confirm_default(raw, committed) == []

    mutated = copy.deepcopy(raw)
    mutated["chains"][0]["sequence"] = list(reversed(mutated["chains"][0]["sequence"]))
    mutated["chains"][0]["mean_response_rate"] += 0.01
    first_edge = next(iter(mutated["chains"][0]["per_edge_effects"]))
    mutated["chains"][0]["per_edge_effects"][first_edge]["response_rate"] += 0.02
    mismatches = confirm_default(mutated, committed)
    text = "\n".join(mismatches)
    assert "sequence differs from committed" in text
    assert "mean_response_rate=" in text
    assert f"edge {first_edge}: response_rate=" in text


# ---------------------------------------------------------------------------
# Real-run tests (skipped cleanly when the full 46-model corpus is absent)
# ---------------------------------------------------------------------------


def _full_corpus_available() -> bool:
    chains = INTEROP_DIR / "chains.yaml"
    if not chains.is_file():
        return False
    return len(list(IDEAS_DIR.glob("M*/model.gnn.md"))) >= 46


@pytest.mark.skipif(not _full_corpus_available(), reason="full 46-model corpus not present")
def test_default_match_and_schema_on_real_corpus(monkeypatch: pytest.MonkeyPatch) -> None:
    def _no_write(*args, **kwargs):
        raise AssertionError("run_sensitivity must not write files when called directly")

    monkeypatch.setattr(sens, "write_json", _no_write)
    result = run_sensitivity(
        condition_names=["default"],
        probe_versions=False,
        now="2026-01-01T00:00:00Z",
        check_committed=True,
    )
    _assert_schema(result)
    default = result["conditions"]["default"]
    assert default["matches_committed_default"] is True
    assert result["validation"]["committed_default_matches"] is True
    summary = default["summary"]
    assert summary["n_chains"] == 11
    assert summary["edges"] == 63
    assert summary["coverage_models"] == 46
    assert summary["models_expected"] == 46
    assert summary["uncovered"] == []
    assert summary["mean_response_rate"] == pytest.approx(sens.EXPECTED_DEFAULT_MEAN, abs=1e-15)
    assert summary["min_edge_response_rate"] == pytest.approx(sens.EXPECTED_DEFAULT_MIN, abs=1e-15)
    assert summary["max_edge_response_rate"] == pytest.approx(sens.EXPECTED_DEFAULT_MAX, abs=1e-15)
    assert sum(len(chain["per_edge_effects"]) for chain in default["chains"].values()) == 63
    assert len(default["chains"]) == 11


@pytest.mark.skipif(
    not (IDEAS_DIR / "M01_cost-down-everything" / "model.gnn.md").is_file()
    or not list(IDEAS_DIR.glob("M02_*/model.gnn.md")),
    reason="M01/M02 fixtures not present",
)
def test_partial_chain_sensitivity_in_temp_dir_writes_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    chains_file = tmp_path / "chains.yaml"
    chains_file.write_text(
        """
chains:
  - id: "tmp-m01-m02"
    title: "Temporary M01 to M02 chain"
    kind: "spanning_loop"
    rationale: "Temporary chain for sensitivity unit integration test."
    steps: [M01, M02]
    seeds: [0, 1]
    edges:
      - from: M01
        to: M02
        semantic_type: option
        mapping: [0, 1, 2]
        rationale: "Identity mapping [0,1,2] for the temporary probe chain."
""".lstrip(),
        encoding="utf-8",
    )

    def _no_write(*args, **kwargs):
        raise AssertionError("run_sensitivity must not write files when called directly")

    monkeypatch.setattr(sens, "write_json", _no_write)
    conditions = (
        Condition("default", 2, (0, 1)),
        Condition("shifted_seeds", 2, (2, 3)),
    )
    result = run_sensitivity(
        chains_path=chains_file,
        models_dir=IDEAS_DIR,
        conditions=conditions,
        allow_partial=True,
        check_committed=False,
        probe_versions=False,
        now="2026-01-01T00:00:00Z",
    )
    _assert_schema(result)
    default = result["conditions"]["default"]
    assert default["steps"] == 2
    assert default["seeds"] == [0, 1]
    assert default["summary"]["n_chains"] == 1
    assert default["summary"]["edges"] == 1
    assert default["summary"]["coverage_models"] == 2
    assert len(default["summary"]["uncovered"]) == 44
    assert result["comparison"]["seed_blocks"]["blocks"] == ["default", "shifted_seeds"]
    assert list(result["comparison"]["seed_blocks"]["per_edge_range"]) == ["tmp-m01-m02:M01->M02"]
    assert result["validation"]["committed_default_matches"] is False
    assert result["validation"]["coverage_all_conditions"] is False
    assert sorted(p.name for p in tmp_path.iterdir()) == ["chains.yaml"]

    monkeypatch.undo()
    out_path = tmp_path / "out.json"
    written = sens.write_sensitivity(result, out_path)
    assert written == out_path
    loaded = json.loads(out_path.read_text(encoding="utf-8"))
    assert loaded["schema_version"] == "1.0"
    assert loaded["generated_at"] == "2026-01-01T00:00:00Z"
