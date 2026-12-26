"""Tests for the print-first visualization pipeline.

Pure-Python tests (paths, format handling, code resolution, data loading,
metrics, diagnostics wording, interop summaries, check mode) run in the
project environment without matplotlib. Rendering tests skip cleanly when
matplotlib/numpy are unavailable.
"""

from __future__ import annotations

import json
import math
import re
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


def _fake_png(width: int = 1000, height: int = 600) -> bytes:
    return (
        b"\x89PNG\r\n\x1a\n"
        + struct.pack(">I", 13)
        + b"IHDR"
        + struct.pack(">II", width, height)
        + b"\x08\x02\x00\x00\x00"
    )


def _fake_pdf() -> bytes:
    return b"%PDF-1.4\n1 0 obj\n<< /Type /Catalog >>\nendobj\n%%EOF\n"


def _pdf_mediabox(raw: bytes) -> tuple[float, float]:
    match = re.search(rb"/MediaBox\s*\[\s*([.\d]+)\s+([.\d]+)\s+([.\d]+)\s+([.\d]+)\s*\]", raw)
    assert match is not None, "PDF has no MediaBox"
    x0, y0, x1, y1 = (float(value) for value in match.groups())
    assert abs(x0) < 1e-6 and abs(y0) < 1e-6
    return x1, y1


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
        # Degenerate deterministic model: EU = IG = neg-EFE = 0 for every action,
        # and the habit prior selects u0 at every step.
        "expected_free_energy": [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]],
        "policy_posterior": [[1.0, 0.0, 0.0], [1.0, 0.0, 0.0], [1.0, 0.0, 0.0]],
        "validation": {"all_valid": True, "all_beliefs_valid": True},
        "model_parameters": {"num_states": 3, "num_observations": 3, "num_actions": 3, "gamma": 16.0},
    }
    _write_json(root / "evidence" / "models" / "M01" / "simulation.json", simulation)
    return root


def _install_text_spy(monkeypatch: pytest.MonkeyPatch) -> dict[int, list[tuple[str, float]]]:
    """Capture every Text artist (string, pt) on each saved Figure once."""
    import matplotlib.figure
    import matplotlib.text

    captures: dict[int, list[tuple[str, float]]] = {}
    original = matplotlib.figure.Figure.savefig

    def spy(self, *args, **kwargs):  # type: ignore[no-untyped-def]
        key = id(self)
        if key not in captures:
            texts: list[tuple[str, float]] = []
            for artist in self.findobj(matplotlib.text.Text):
                value = artist.get_text()
                if value and value.strip():
                    texts.append((str(value), float(artist.get_fontsize())))
            captures[key] = texts
        return original(self, *args, **kwargs)

    monkeypatch.setattr(matplotlib.figure.Figure, "savefig", spy)
    return captures


def test_helpers_labels_paths_and_entropy(tmp_path: Path) -> None:
    wrapped = viz._short_label("A deliberately long label that needs several lines", width=14)
    assert len(wrapped.splitlines()) >= 2
    assert "\u2026" not in wrapped
    assert "deliberately" in wrapped
    assert wrapped.endswith("lines")
    assert viz._wrap_plain("  multiple   spaces\nand lines ", 50) == "multiple spaces and lines"
    assert viz._text_color("#0072B2") == "#FFFFFF"
    assert viz._text_color("#E69F00") == "#111111"
    assert viz._text_color("#FFFFFF") == "#111111"
    for color in viz.SECTION_PALETTE + viz.STATE_COLORS + viz.OBS_COLORS + viz.ACTION_COLORS:
        fill = viz._text_color(color)
        assert viz._contrast_ratio(color, fill) >= 4.5
    assert viz._normalized_entropy([1.0, 0.0, 0.0]) == 0.0
    assert math.isclose(viz._normalized_entropy([1 / 3, 1 / 3, 1 / 3]), 1.0)

    assert viz.model_figure_path(tmp_path, "M01") == tmp_path / "models" / "M01.png"
    assert viz.model_figure_path(tmp_path, "M01", "pdf") == tmp_path / "models_pdf" / "M01.pdf"
    assert viz.summary_figure_path(tmp_path, viz.DASHBOARD_FILENAME) == tmp_path / viz.DASHBOARD_FILENAME
    assert viz.summary_figure_path(tmp_path, viz.DASHBOARD_FILENAME, "pdf") == (
        tmp_path / "pdf" / "fig_active_inference_dashboard.pdf"
    )
    assert viz.summary_figure_paths(tmp_path, root=ROOT) == [
        tmp_path / viz.DASHBOARD_FILENAME,
        tmp_path / "pdf" / "fig_active_inference_dashboard.pdf",
        tmp_path / viz.CORPUS_MAP_FILENAME,
        tmp_path / "pdf" / "fig_corpus_map.pdf",
        tmp_path / viz.INTEROP_FILENAME,
        tmp_path / "pdf" / "fig_interop_chains.pdf",
    ]
    assert viz.summary_figure_paths(tmp_path, root=ROOT, formats="png") == [
        tmp_path / viz.DASHBOARD_FILENAME,
        tmp_path / viz.CORPUS_MAP_FILENAME,
        tmp_path / viz.INTEROP_FILENAME,
    ]
    assert viz.summary_figure_paths(tmp_path, root=ROOT, skip_summary=True) == []
    assert viz.summary_figure_paths(tmp_path, root=tmp_path) == [
        tmp_path / viz.DASHBOARD_FILENAME,
        tmp_path / "pdf" / "fig_active_inference_dashboard.pdf",
        tmp_path / viz.CORPUS_MAP_FILENAME,
        tmp_path / "pdf" / "fig_corpus_map.pdf",
    ]
    (tmp_path / "evidence").mkdir()
    _write_json(tmp_path / "evidence" / "interop_results.json", {"chains": []})
    assert tmp_path / viz.INTEROP_FILENAME not in viz.summary_figure_paths(tmp_path, root=tmp_path)
    _write_json(tmp_path / "evidence" / "interop_results.json", {"chains": [{"id": "c1"}]})
    assert tmp_path / viz.INTEROP_FILENAME in viz.summary_figure_paths(tmp_path, root=tmp_path)

    assert viz.parse_formats(None) == ("png", "pdf")
    assert viz.parse_formats("png") == ("png",)
    assert viz.parse_formats(["PDF, png", "png"]) == ("pdf", "png")
    with pytest.raises(ValueError, match="unsupported figure format"):
        viz.parse_formats("svg")
    with pytest.raises(ValueError, match="no output formats"):
        viz.parse_formats(" ")


def test_print_layout_constants_and_font_floor() -> None:
    assert viz.DEFAULT_DPI == 300
    assert viz.DEFAULT_FORMATS == ("png", "pdf")
    assert viz.MIN_FONT_SIZE >= 7.0
    assert viz.MODEL_FIGSIZE[0] == 6.2
    assert 3.8 <= viz.MODEL_FIGSIZE[1] <= 4.4
    assert viz.DASHBOARD_FIGSIZE[0] == 6.2
    assert viz.CORPUS_MAP_FIGSIZE[0] == 6.2
    assert viz.INTEROP_FIGSIZE[0] == 6.2
    for key in (
        "font.size",
        "axes.titlesize",
        "axes.labelsize",
        "xtick.labelsize",
        "ytick.labelsize",
        "legend.fontsize",
        "figure.titlesize",
    ):
        assert float(viz.BASE_RC[key]) >= 7.0, key
    for value in (
        viz.PANEL_TITLE_FONT_SIZE,
        viz.PANEL_LETTER_FONT_SIZE,
        viz.TITLE_FONT_SIZE,
        viz.AXIS_LABEL_FONT_SIZE,
        viz.TICK_FONT_SIZE,
        viz.CELL_FONT_SIZE,
        viz.LEGEND_FONT_SIZE,
        viz.DIAGNOSTIC_FONT_SIZE,
        viz.SUBTITLE_FONT_SIZE,
    ):
        assert value >= 7.0
    assert viz.PANEL_LETTER_FONT_SIZE >= 8.5
    assert 8.0 <= viz.PANEL_TITLE_FONT_SIZE <= 8.5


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

    lines = viz._diagnostic_lines(data)
    assert len(lines) == 7
    joined = "\n".join(lines)
    assert "actions 2/3" in joined
    assert "preference gain" in joined
    assert "chosen EU" in joined and "IG" in joined
    assert "EFE err" in joined
    assert "thresholds 4/4 met" in joined
    assert "PASS" not in joined and "FAIL" not in joined
    assert "\u2026" not in joined and "..." not in joined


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


def test_summarize_interop_evidence_terminology_and_values() -> None:
    payload = json.loads((ROOT / "evidence" / "interop_results.json").read_text(encoding="utf-8"))
    codes = viz.resolve_codes(None, ROOT)
    result = viz.summarize_interop(payload, codes)
    chains = result["chains"]
    summary = result["summary"]
    assert len(chains) == 11
    rates = [chain["mean_response_rate"] for chain in chains]
    assert rates == sorted(rates, reverse=True)
    assert summary["n_chains"] == 11
    assert summary["n_section"] == 6
    assert summary["n_spanning"] == 5
    assert summary["n_edges"] == 63
    assert summary["steps"] == 24
    assert summary["seeds"] == 8
    assert math.isclose(summary["mean_edge_rate"], 0.08622685185185186, rel_tol=1e-9)
    assert math.isclose(summary["min_edge_rate"], 0.005208333333333333, rel_tol=1e-9)
    assert math.isclose(summary["max_edge_rate"], 0.24479166666666666, rel_tol=1e-9)
    assert math.isclose(summary["min_chain_mean"], 0.037760416666666666, rel_tol=1e-9)
    assert math.isclose(summary["max_chain_mean"], 0.13169642857142858, rel_tol=1e-9)
    assert summary["covered"] == 46 and summary["total"] == 46
    short_labels = {chain["id"]: chain["short_label"] for chain in chains}
    assert short_labels["section-1-intelligence-gets-physical"] == "S1 Intelligence"
    assert short_labels["section-2-the-company-that-learns"] == "S2 Company"
    assert short_labels["spanning-trustworthy-atoms"] == "Span: Trustworthy atoms"
    matrix_labels = {chain["id"]: chain["matrix_label"] for chain in chains}
    assert matrix_labels["section-1-intelligence-gets-physical"] == "S1"
    assert matrix_labels["spanning-trustworthy-atoms"] == "SpTr"


def test_check_figures_and_check_cli(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    out = tmp_path / "figures"
    png_path = viz.model_figure_path(out, "M01")
    pdf_path = viz.model_figure_path(out, "M01", "pdf")
    expected = viz.expected_figure_paths(["M01"], out, root=ROOT, skip_summary=True)
    assert expected == [png_path, pdf_path]
    assert viz.check_figures(["M01"], out, root=ROOT, skip_summary=True) == [
        f"missing: {png_path}",
        f"missing: {pdf_path}",
    ]
    assert viz.check_figures(["M01"], out, root=ROOT, skip_summary=True, formats="png") == [
        f"missing: {png_path}",
    ]

    png_path.parent.mkdir(parents=True, exist_ok=True)
    png_path.write_bytes(b"")
    problems = viz.check_figures(["M01"], out, root=ROOT, skip_summary=True, formats="png")
    assert problems == [f"empty: {png_path}"]
    png_path.write_bytes(b"non-empty placeholder")
    problems = viz.check_figures(["M01"], out, root=ROOT, skip_summary=True, formats="png")
    assert problems and problems[0].startswith(f"invalid PNG signature: {png_path}")
    png_path.write_bytes(_fake_png())
    assert viz.check_figures(["M01"], out, root=ROOT, skip_summary=True, formats="png") == []
    png_path.write_bytes(_fake_png(width=50, height=50))
    problems = viz.check_figures(["M01"], out, root=ROOT, skip_summary=True, formats="png")
    assert problems and problems[0].startswith("implausible PNG dimensions")

    png_path.write_bytes(_fake_png())
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    pdf_path.write_bytes(b"not a pdf")
    problems = viz.check_figures(["M01"], out, root=ROOT, skip_summary=True)
    assert problems == [f"invalid PDF header: {pdf_path}"]
    pdf_path.write_bytes(_fake_pdf())
    assert viz.check_figures(["M01"], out, root=ROOT, skip_summary=True) == []

    assert viz.main(["--check", "--codes", "M01", "--out-dir", str(out), "--skip-summary"]) == 0
    assert "CHECK OK: 2 figures" in capsys.readouterr().out
    pdf_path.unlink()
    assert viz.main(["--check", "--codes", "M01", "--out-dir", str(out), "--skip-summary"]) == 1
    assert viz.main(["--check", "--codes", "M01", "--out-dir", str(out), "--skip-summary", "--formats", "png"]) == 0
    assert viz.main(["--codes", "M99", "--out-dir", str(out), "--skip-summary"]) == 2
    with pytest.raises(SystemExit) as excinfo:
        viz.main(["--formats", "svg", "--out-dir", str(out), "--skip-summary"])
    assert excinfo.value.code == 2


def test_synthetic_edge_case_data_loads_without_matplotlib(tmp_path: Path) -> None:
    root = _synthetic_root(tmp_path)
    data = viz.load_model_data("M01", root)
    assert data["model_name"] == "Edge Case Model"
    assert data["metrics"] is not None
    assert data["metrics"]["distinct_actions"] == 1
    assert data["metrics"]["action_counts"] == [3, 0, 0]
    assert data["metrics"]["max_action_share"] == 1.0
    assert data["metrics"]["efe_recomputation_max_abs_error"] is not None
    assert math.isclose(data["metrics"]["efe_recomputation_max_abs_error"], 0.0, abs_tol=1e-9)
    assert data["validation"]["all_valid"] is True
    series = viz._behavior_series(data)
    assert series["t"] == [0.0, 1.0, 2.0]
    assert all(math.isclose(value, 1.0, abs_tol=1e-9) for value in series["max_policy_prob"])
    lines = viz._diagnostic_lines(data)
    assert any("thresholds" in line for line in lines)
    assert "PASS" not in "\n".join(lines)


def test_build_model_figure_m01_print_outputs(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _require_plotting()
    captures = _install_text_spy(monkeypatch)
    paths = viz.build_model_figure("M01", tmp_path, root=ROOT)
    assert paths == [
        viz.model_figure_path(tmp_path, "M01"),
        viz.model_figure_path(tmp_path, "M01", "pdf"),
    ]
    png_path, pdf_path = paths
    raw_png = png_path.read_bytes()
    width, height = _png_dimensions(raw_png)
    assert width == round(6.2 * viz.DEFAULT_DPI) == 1860
    assert height == round(4.3 * viz.DEFAULT_DPI) == 1290
    assert len(raw_png) > 30_000
    raw_pdf = pdf_path.read_bytes()
    assert raw_pdf.startswith(b"%PDF-")
    assert len(raw_pdf) > 5_000
    pdf_width, pdf_height = _pdf_mediabox(raw_pdf)
    assert abs(pdf_width - 6.2 * 72.0) <= 0.5
    assert abs(pdf_height - 4.3 * 72.0) <= 0.5

    assert len(captures) == 1
    texts = next(iter(captures.values()))
    assert min(size for _, size in texts) >= 7.0
    assert not any("\u2026" in text or "..." in text for text, _ in texts)
    plain_texts = {text.strip() for text, _ in texts}
    assert {"A", "B", "C", "D", "E", "F"}.issubset(plain_texts)
    assert not any("Model 1 (M01)" in text for text in plain_texts)
    assert not any("evidence/models/" in text for text in plain_texts)


def test_build_model_figure_handles_degenerate_and_missing_simulation(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _require_plotting()
    captures = _install_text_spy(monkeypatch)
    root = _synthetic_root(tmp_path)
    paths = viz.build_model_figure("M01", tmp_path / "out", root=root, dpi=70)
    assert len(paths) == 2
    raw = paths[0].read_bytes()
    width, height = _png_dimensions(raw)
    assert abs(width - round(6.2 * 70)) <= 2
    assert abs(height - round(4.3 * 70)) <= 2
    assert len(raw) > 10_000
    assert paths[1].read_bytes().startswith(b"%PDF-")
    texts = next(iter(captures.values()))
    assert len(texts) >= 10
    assert min(size for _, size in texts) >= 7.0
    assert not any("\u2026" in text or "..." in text for text, _ in texts)

    (root / "evidence" / "models" / "M01" / "simulation.json").unlink()
    missing_paths = viz.build_model_figure("M01", tmp_path / "out_missing", root=root, dpi=70, formats="png")
    assert len(missing_paths) == 1
    missing_raw = missing_paths[0].read_bytes()
    assert missing_raw[:8] == b"\x89PNG\r\n\x1a\n"
    assert len(missing_raw) > 10_000


def test_build_summary_figures_print_outputs(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _require_plotting()
    captures = _install_text_spy(monkeypatch)
    paths = viz.build_summary_figures(tmp_path, root=ROOT, dpi=80)
    expected_png = [
        tmp_path / viz.DASHBOARD_FILENAME,
        tmp_path / viz.CORPUS_MAP_FILENAME,
        tmp_path / viz.INTEROP_FILENAME,
    ]
    expected_pdf = [
        tmp_path / "pdf" / "fig_active_inference_dashboard.pdf",
        tmp_path / "pdf" / "fig_corpus_map.pdf",
        tmp_path / "pdf" / "fig_interop_chains.pdf",
    ]
    assert paths == [
        expected_png[0],
        expected_pdf[0],
        expected_png[1],
        expected_pdf[1],
        expected_png[2],
        expected_pdf[2],
    ]
    for png_path, pdf_path in zip(expected_png, expected_pdf, strict=True):
        raw_png = png_path.read_bytes()
        width, height = _png_dimensions(raw_png)
        assert width == round(6.2 * 80) == 496
        assert height >= 300
        assert len(raw_png) > 20_000
        raw_pdf = pdf_path.read_bytes()
        assert raw_pdf.startswith(b"%PDF-")
        assert len(raw_pdf) > 5_000
        pdf_width, _ = _pdf_mediabox(raw_pdf)
        assert abs(pdf_width - 6.2 * 72.0) <= 0.5

    assert len(captures) == 3
    for texts in captures.values():
        assert texts
        assert min(size for _, size in texts) >= 7.0
        assert not any("\u2026" in text or "..." in text for text, _ in texts)


def test_build_summary_figures_without_interop(tmp_path: Path) -> None:
    _require_plotting()
    root = _synthetic_root(tmp_path)
    paths = viz.build_summary_figures(tmp_path / "out", root=root, dpi=60)
    names = [path.relative_to(tmp_path / "out").as_posix() for path in paths]
    assert names == [
        viz.DASHBOARD_FILENAME,
        "pdf/fig_active_inference_dashboard.pdf",
        viz.CORPUS_MAP_FILENAME,
        "pdf/fig_corpus_map.pdf",
    ]
    for png_path in [path for path in paths if path.suffix == ".png"]:
        raw = png_path.read_bytes()
        assert raw[:8] == b"\x89PNG\r\n\x1a\n"
        width, _ = _png_dimensions(raw)
        assert abs(width - round(6.2 * 60)) <= 2
    for pdf_path in [path for path in paths if path.suffix == ".pdf"]:
        raw = pdf_path.read_bytes()
        assert raw.startswith(b"%PDF-")
