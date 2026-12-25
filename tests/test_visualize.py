"""Tests for the evidence-grounded visualization pipeline.

Pure-Python tests (paths, code resolution, data loading, metrics, check mode)
run in the project CI environment without matplotlib. Integration tests that
render figures skip cleanly when matplotlib is unavailable.
"""

from __future__ import annotations

import json
import math
import struct
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from gnn_a16z_2027 import visualize as viz  # noqa: E402
from gnn_a16z_2027.active_inference import compute_metrics  # noqa: E402


def _require_plotting() -> None:
    try:
        import matplotlib  # noqa: F401
        import numpy  # noqa: F401
    except ImportError as exc:  # pragma: no cover - depends on the environment
        pytest.skip(f"matplotlib/numpy unavailable: {exc}")


def _png_dimensions(raw: bytes) -> tuple[int, int]:
    assert raw[:8] == b"\x89PNG\r\n\x1a\n"
    width, height = struct.unpack(">II", raw[16:24])
    return int(width), int(height)


def _write_yaml(path: Path, payload: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(payload, sort_keys=False, allow_unicode=True), encoding="utf-8")


def _write_json(path: Path, payload: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def _synthetic_root(tmp_path: Path) -> Path:
    """A minimal repository with one degenerate, zero-probability 3x3x3 model."""
    root = tmp_path / "repo"
    _write_yaml(
        root / "corpus" / "ideas.yaml",
        {
            "ideas": [
                {
                    "code": "M01",
                    "number": 1,
                    "slug": "edge-case",
                    "batch": "A",
                    "planned_model_name": "Edge Case Model",
                    "part": 1,
                    "part_title": "Big Ideas 2027: Part 1",
                    "section": "Edge Section",
                    "title": "Edge case title",
                    "contributors": ["Ada Example"],
                }
            ]
        },
    )
    _write_yaml(
        root / "ideas" / "M01_edge-case" / "section.yaml",
        {
            "code": "M01",
            "number": 1,
            "slug": "edge-case",
            "part": 1,
            "part_title": "Big Ideas 2027: Part 1",
            "section": "Edge Section",
            "title": "Edge case title",
            "contributors": ["Ada Example"],
            "gnn_model": {
                "name": "Edge Case Model",
                "hidden_states": [
                    {"index": 0, "name": "Stuck", "meaning": "Collapsed state."},
                    {"index": 1, "name": "Mid", "meaning": "Middle state."},
                    {"index": 2, "name": "Ready", "meaning": "Target state."},
                ],
                "observations": [
                    {"index": 0, "name": "No signal", "meaning": "Ambiguous."},
                    {"index": 1, "name": "Weak signal", "meaning": "Partial."},
                    {"index": 2, "name": "Clear signal", "meaning": "Informative."},
                ],
                "actions": [
                    {"index": 0, "name": "Collapse", "meaning": "Collapses to state 0."},
                    {"index": 1, "name": "Hold", "meaning": "Preserves state."},
                    {"index": 2, "name": "Advance", "meaning": "Advances to state 2."},
                ],
            },
        },
    )
    extracted = {
        "status": "success",
        "meta": {"version": "test-gnn"},
        "data": {
            "num_states": 3,
            "num_observations": 3,
            "num_actions": 3,
            "model_name": "Edge Case Model",
            "A_matrix": [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]],
            "B_matrix": [
                [[1.0, 1.0, 1.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]],
                [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]],
                [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [1.0, 1.0, 1.0]],
            ],
            "C_vector": [0.0, 0.0, 0.0],
            "D_vector": [1.0, 0.0, 0.0],
            "E_vector": [1.0, 0.0, 0.0],
        },
    }
    _write_json(root / "evidence" / "models" / "M01" / "extracted.json", extracted)
    simulation = {
        "schema_version": "pymdp_simulation_v1",
        "success": True,
        "pymdp_version": "test-pymdp",
        "num_timesteps": 3,
        "actions": [0, 0, 0],
        "observations": [0, 0, 0],
        "beliefs": [[1.0, 0.0, 0.0], [1.0, 0.0, 0.0], [1.0, 0.0, 0.0]],
        "validation": {"all_valid": True, "all_beliefs_valid": True},
        "model_parameters": {"num_states": 3, "num_observations": 3, "num_actions": 3, "gamma": 16.0},
    }
    _write_json(root / "evidence" / "models" / "M01" / "simulation.json", simulation)
    return root


def test_helpers_labels_paths_and_entropy(tmp_path: Path) -> None:
    wrapped = viz._short_label("A deliberately long label that needs several lines", width=14, max_lines=2)
    assert len(wrapped.splitlines()) == 2
    assert wrapped.endswith("…")
    assert viz._wrap_plain("  multiple   spaces\nand lines ", 50) == "multiple spaces and lines"
    assert viz._text_color("#0072B2") == "#FFFFFF"
    assert viz._text_color("#FFFFFF") == "#111111"
    assert viz._normalized_entropy([1.0, 0.0, 0.0]) == 0.0
    assert math.isclose(viz._normalized_entropy([1 / 3, 1 / 3, 1 / 3]), 1.0)

    assert viz.model_figure_path(tmp_path, "M01") == tmp_path / "models" / "M01.png"
    assert viz.summary_figure_paths(tmp_path, root=ROOT) == [
        tmp_path / viz.DASHBOARD_FILENAME,
        tmp_path / viz.CORPUS_MAP_FILENAME,
        tmp_path / viz.INTEROP_FILENAME,
    ]
    assert viz.summary_figure_paths(tmp_path, root=ROOT, skip_summary=True) == []
    assert viz.summary_figure_paths(tmp_path, root=tmp_path) == [
        tmp_path / viz.DASHBOARD_FILENAME,
        tmp_path / viz.CORPUS_MAP_FILENAME,
    ]
    (tmp_path / "evidence").mkdir()
    _write_json(tmp_path / "evidence" / "interop_results.json", {"chains": []})
    assert tmp_path / viz.INTEROP_FILENAME in viz.summary_figure_paths(tmp_path, root=tmp_path)


def test_resolve_codes_defaults_subset_and_validation() -> None:
    all_codes = viz.resolve_codes(None, ROOT)
    assert len(all_codes) == 46
    assert all_codes[0] == "M01"
    assert all_codes[-1] == "M46"
    assert viz.resolve_codes("M02,M01", ROOT) == ["M02", "M01"]
    assert viz.resolve_codes(["m01,M01", "M03"], ROOT) == ["M01", "M03"]
    with pytest.raises(ValueError, match="unknown model code"):
        viz.resolve_codes("M99", ROOT)
    with pytest.raises(ValueError, match="no model codes"):
        viz.resolve_codes([], ROOT)


def test_load_model_data_m01_matches_evidence_and_metrics() -> None:
    data = viz.load_model_data("M01", ROOT)
    assert data["code"] == "M01"
    assert data["number"] == 1
    assert data["model_name"] == "Cost-Down Learning Curve"
    assert data["part"] == 1
    assert data["section"] == "Intelligence Gets Physical"
    assert data["title"] == "Cost down everything"
    assert data["contributors"] == ["Jess Leão"]
    assert data["labels"]["states"] == [
        "Early and expensive",
        "Learning rate proven, volume scaling",
        "Mature low-cost equilibrium",
    ]
    assert data["labels"]["observations"][0] == "High cost pressure"
    assert data["labels"]["actions"][0] == "Pilot small batch"
    assert len(data["A"]) == 3 and all(len(row) == 3 for row in data["A"])
    assert len(data["B"]) == 3
    assert math.isclose(sum(data["D"]), 1.0, abs_tol=1e-9)
    assert math.isclose(sum(data["E"]), 1.0, abs_tol=1e-9)
    assert data["versions"]["gnn"] not in ("", "unknown")
    assert data["versions"]["pymdp"] not in ("", "unknown")
    assert data["metrics"] is not None
    assert data["metrics_error"] is None
    direct = compute_metrics(
        data["A"], data["B"], data["C"], data["D"], data["E"], data["simulation"], gamma=data["gamma"]
    )
    assert data["metrics"]["action_counts"] == direct["action_counts"]
    assert data["metrics"]["timesteps"] == len(data["simulation"]["actions"])
    assert math.isclose(
        data["metrics"]["preference_gain"], direct["preference_gain"], abs_tol=1e-12
    )


def test_collect_summary_records_covers_corpus_in_order() -> None:
    records = viz.collect_summary_records(ROOT)
    assert len(records) == 46
    assert [record["code"] for record in records] == [f"M{index:02d}" for index in range(1, 47)]
    assert records[0]["number"] == 1
    assert records[0]["model_name"] == "Cost-Down Learning Curve"
    assert len({record["section"] for record in records}) == 6
    assert isinstance(records[0]["metrics"], dict)


def test_load_model_data_missing_evidence_and_unknown_code(tmp_path: Path) -> None:
    with pytest.raises(KeyError, match="M99"):
        viz.load_model_data("M99", ROOT)
    _write_yaml(
        tmp_path / "corpus" / "ideas.yaml",
        {
            "ideas": [
                {
                    "code": "M01",
                    "number": 1,
                    "slug": "missing",
                    "part": 1,
                    "section": "S",
                    "title": "T",
                    "contributors": [],
                    "planned_model_name": "Missing",
                }
            ]
        },
    )
    with pytest.raises(FileNotFoundError, match="extracted"):
        viz.load_model_data("M01", tmp_path)


def test_check_figures_and_check_cli(tmp_path: Path) -> None:
    out = tmp_path / "figures"
    assert viz.check_figures(["M01"], out, root=ROOT, skip_summary=True) == [
        f"missing: {viz.model_figure_path(out, 'M01')}"
    ]
    target = viz.model_figure_path(out, "M01")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(b"")
    problems = viz.check_figures(["M01"], out, root=ROOT, skip_summary=True)
    assert problems and problems[0].startswith("empty:")
    target.write_bytes(b"non-empty placeholder")
    assert viz.check_figures(["M01"], out, root=ROOT, skip_summary=True) == []

    assert viz.main(["--check", "--codes", "M01", "--out-dir", str(out), "--skip-summary"]) == 0
    target.unlink()
    assert viz.main(["--check", "--codes", "M01", "--out-dir", str(out), "--skip-summary"]) == 1
    assert viz.main(["--codes", "M99", "--out-dir", str(out), "--skip-summary"]) == 2


def test_synthetic_edge_case_data_loads_without_matplotlib(tmp_path: Path) -> None:
    root = _synthetic_root(tmp_path)
    data = viz.load_model_data("M01", root)
    assert data["model_name"] == "Edge Case Model"
    assert data["metrics"] is not None
    assert data["metrics"]["distinct_actions"] == 1
    assert data["metrics"]["action_counts"] == [3, 0, 0]
    assert data["metrics"]["max_action_share"] == 1.0
    assert data["metrics"]["efe_recomputation_max_abs_error"] is None
    assert data["validation"]["all_valid"] is True
    series = viz._behavior_series(data)
    assert series["t"] == [0.0, 1.0, 2.0]
    assert all(math.isclose(value, 1.0, abs_tol=1e-9) for value in series["max_policy_prob"])


def test_build_model_figure_m01(tmp_path: Path) -> None:
    _require_plotting()
    dpi = 90
    path = viz.build_model_figure("M01", tmp_path, root=ROOT, dpi=dpi)
    assert path == viz.model_figure_path(tmp_path, "M01")
    raw = path.read_bytes()
    width, height = _png_dimensions(raw)
    assert abs(width - round(14.0 * dpi)) <= 2
    assert abs(height - round(9.5 * dpi)) <= 2
    assert len(raw) > 30_000


def test_build_model_figure_handles_degenerate_and_missing_simulation(tmp_path: Path) -> None:
    _require_plotting()
    root = _synthetic_root(tmp_path)
    path = viz.build_model_figure("M01", tmp_path / "out", root=root, dpi=70)
    raw = path.read_bytes()
    width, height = _png_dimensions(raw)
    assert width >= 900 and height >= 600
    assert len(raw) > 10_000

    (root / "evidence" / "models" / "M01" / "simulation.json").unlink()
    missing_path = viz.build_model_figure("M01", tmp_path / "out_missing", root=root, dpi=70)
    missing_raw = missing_path.read_bytes()
    assert missing_raw[:8] == b"\x89PNG\r\n\x1a\n"
    assert len(missing_raw) > 10_000


def test_build_summary_figures(tmp_path: Path) -> None:
    _require_plotting()
    paths = viz.build_summary_figures(tmp_path, root=ROOT, dpi=80)
    names = [path.name for path in paths]
    assert viz.DASHBOARD_FILENAME in names
    assert viz.CORPUS_MAP_FILENAME in names
    interop_exists = (ROOT / "evidence" / "interop_results.json").exists()
    assert (viz.INTEROP_FILENAME in names) is interop_exists
    for path in paths:
        raw = path.read_bytes()
        width, height = _png_dimensions(raw)
        assert width >= 1000 and height >= 600
        assert len(raw) > 20_000


def test_build_summary_figures_without_interop(tmp_path: Path) -> None:
    _require_plotting()
    root = _synthetic_root(tmp_path)
    paths = viz.build_summary_figures(tmp_path / "out", root=root, dpi=60)
    names = [path.name for path in paths]
    assert names == [viz.DASHBOARD_FILENAME, viz.CORPUS_MAP_FILENAME]
    for path in paths:
        assert path.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"
