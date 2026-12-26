"""Tests for the full-page cover and per-idea graphical abstracts."""

from __future__ import annotations

import math
import struct
from pathlib import Path
from typing import Any

import pytest

from gnn_a16z_2027 import abstracts as ga
from gnn_a16z_2027.paper import _bookmark_label

ROOT = Path(__file__).resolve().parents[1]


def _require_matplotlib() -> None:
    try:
        import matplotlib  # noqa: F401
        import numpy  # noqa: F401
    except Exception as exc:  # noqa: BLE001
        pytest.skip(f"matplotlib/numpy unavailable: {exc}")


def _png_size(path: Path) -> tuple[int, int]:
    data = path.read_bytes()[:24]
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    width, height = struct.unpack(">II", data[16:24])
    return int(width), int(height)


def _install_text_spy(monkeypatch: pytest.MonkeyPatch) -> list[dict[str, Any]]:
    """Capture every Text artist (text, size, extents) for each saved Figure."""
    import matplotlib.figure
    import matplotlib.text

    captures: list[dict[str, Any]] = []
    original = matplotlib.figure.Figure.savefig

    def spy(self: Any, *args: Any, **kwargs: Any) -> Any:
        texts: list[tuple[str, float]] = []
        for artist in self.findobj(matplotlib.text.Text):
            value = artist.get_text()
            if value and value.strip():
                texts.append((str(value), float(artist.get_fontsize())))
        # Extents check using a renderer after a draw.
        self.canvas.draw()
        renderer = self.canvas.get_renderer()
        width, height = self.get_size_inches() * self.dpi
        outside: list[str] = []
        for artist in self.findobj(matplotlib.text.Text):
            value = artist.get_text()
            if not value or not value.strip():
                continue
            bbox = artist.get_window_extent(renderer=renderer)
            if bbox.x0 < -1.5 or bbox.y0 < -1.5 or bbox.x1 > width + 1.5 or bbox.y1 > height + 1.5:
                outside.append(f"{value!r}:{bbox.bounds}")
        captures.append({"texts": texts, "outside": outside, "size": (width, height)})
        return original(self, *args, **kwargs)

    monkeypatch.setattr(matplotlib.figure.Figure, "savefig", spy)
    return captures


def test_pure_helpers_paths_formats_and_codes(tmp_path: Path) -> None:
    assert ga.parse_formats(None) == ("png", "pdf")
    assert ga.parse_formats("PNG, pdf") == ("png", "pdf")
    assert ga.parse_formats(["pdf", "png", "pdf"]) == ("pdf", "png")
    with pytest.raises(ValueError, match="unsupported abstract format"):
        ga.parse_formats("svg")
    with pytest.raises(ValueError, match="no output formats"):
        ga.parse_formats(" ")

    codes = ga.parse_codes(None, root=ROOT)
    assert len(codes) == 46 and codes[0] == "M01" and codes[-1] == "M46"
    assert ga.parse_codes(["M02,M01", "M01"], root=ROOT) == ["M02", "M01"]
    with pytest.raises(ValueError, match="unknown model code"):
        ga.parse_codes("M99", root=ROOT)
    with pytest.raises(ValueError, match="no model codes"):
        ga.parse_codes(" , ", root=ROOT)

    assert ga.cover_abstract_path(tmp_path) == tmp_path / "graphical_abstract_cover.png"
    assert ga.cover_abstract_path(tmp_path, "pdf") == tmp_path / "graphical_abstract_cover.pdf"
    assert ga.idea_abstract_path(tmp_path, "M01") == tmp_path / "abstracts" / "M01.png"
    paths = ga.expected_abstract_paths(["M01"], tmp_path)
    assert paths == [
        tmp_path / "graphical_abstract_cover.png",
        tmp_path / "graphical_abstract_cover.pdf",
        tmp_path / "abstracts" / "M01.png",
        tmp_path / "abstracts" / "M01.pdf",
    ]
    assert len(ga.expected_abstract_paths(None, tmp_path, root=ROOT)) == 2 * (1 + 46)
    assert ga.expected_abstract_paths(["M01"], tmp_path, formats="png", skip_cover=True) == [
        tmp_path / "abstracts" / "M01.png"
    ]

    wrapped = ga._wrap("A long label " * 12, 24)
    assert len(wrapped) > 1
    assert "\u2026" not in "".join(wrapped)
    assert ga._fmt_signed(-0.1234) == "\u22120.12"
    assert ga._fmt_signed(0.5) == "+0.50"
    assert ga._sci(4.8e-7) == "4.8e-07"
    assert _bookmark_label("M01 \u2014 Cost-Down: 100% $x$") == "M01 - Cost-Down: 100 x"


def test_check_reports_missing_and_invalid_files(tmp_path: Path) -> None:
    problems = ga.check_graphical_abstracts(["M01"], tmp_path, root=ROOT)
    assert len(problems) == 4
    assert all("missing" in p for p in problems)

    target = ga.idea_abstract_path(tmp_path, "M01", "png")
    target.parent.mkdir(parents=True)
    target.write_bytes(b"not a png" * 4)
    problems = ga.check_graphical_abstracts(["M01"], tmp_path, formats="png", skip_cover=True, root=ROOT)
    assert len(problems) == 1 and "invalid PNG signature" in problems[0]


def test_load_cover_and_idea_evidence() -> None:
    cover = ga.load_cover_abstract_data(ROOT)
    assert cover["n_models"] == 46
    assert cover["n_part1"] == 21 and cover["n_part2"] == 25
    assert cover["n_groups"] == 6
    assert len(cover["tiles"]) == 46
    assert cover["interop_edges"] == 63
    assert cover["n_references"] >= 40
    assert cover["group_colors"] and len(set(cover["group_colors"].values())) == 6
    tiles = {tile["code"]: tile for tile in cover["tiles"]}
    assert sum(sum(t["action_counts"]) for t in tiles.values()) > 0
    assert tiles["M01"]["distinct_actions"] in (2, 3)
    example = cover["example"]
    assert example["code"] == "M01"
    n_states = len(example["D"])
    n_obs = len(example["C"])
    n_actions = len(example["E"])
    assert len(example["A"]) == n_obs and all(len(row) == n_states for row in example["A"])
    assert len(example["B"]) == n_actions and all(len(matrix) == n_states for matrix in example["B"])
    assert example["decision_maker"]
    assert all(
        math.isclose(sum(example["A"][row][col] for row in range(n_obs)), 1.0, abs_tol=1e-6)
        for col in range(n_states)
    )
    assert all(
        math.isclose(sum(matrix[row][col] for row in range(n_states)), 1.0, abs_tol=1e-6)
        for matrix in example["B"]
        for col in range(n_states)
    )

    data = ga.load_idea_abstract_data("M01", ROOT)
    assert data["code"] == "M01"
    assert data["model_name"] == "Cost-Down Learning Curve"
    assert data["section_data"]["title"] == "Cost down everything"
    assert data["metrics"]["distinct_actions"] == 3
    assert data["seeds_total"] == 5 and data["sensitivity_total"] == 8
    assert data["multiseed"]["pass_count"] == 5
    assert data["sensitivity_passed"] == 4
    assert data["worked"]["t0"]["selected_action_index"] == data["worked"]["t0"]["selected_action_index"]
    facts = ga._idea_outcome_facts(data)
    assert facts["criteria_met"] == 4
    assert sum(facts["action_counts"]) == data["metrics"]["timesteps"]
    assert sum(facts["grid_counts"]) == ga.load_idea_abstract_data("M01", ROOT)["state"]["grid_points"]
    assert facts["distinct_actions"] == 3
    assert facts["selected_idx"] == data["worked"]["t0"]["selected_action_index"]
    # v3.2 dense-plate evidence: situation excerpt, ranks, sensitivity details, and state-space stats.
    situation = data["situation"]
    assert situation["decision_maker"] and situation["tension"]
    assert situation["tension_label"] in ("BOTTLENECK", "KEY TRADEOFF")
    assert "\u2026" not in situation["decision_maker"] and "\u2026" not in situation["tension"]
    assert set(data["corpus_ranks"]) == {"H", "IG", "PG", "EU", "share"}
    assert all(1 <= rank["rank"] <= 46 for rank in data["corpus_ranks"].values())
    assert set(data["sensitivity_details"]) == set(ga.SENSITIVITY_ORDER)
    assert len(data["seeds_detail"]) == 5
    assert data["matrix_stats"]["c_range"] > 0
    assert 0.0 <= data["matrix_stats"]["obs_mutual_info"] <= math.log(float(len(data["C"])) + 1e-9)
    assert 0.0 <= data["matrix_stats"]["mean_self_transition"] <= 1.0
    assert isinstance(data["interop_chains"], list)
    assert data["ports_consumed"] >= 0 and data["ports_exposed"] >= 0


def test_print_constants_and_kpi_rows() -> None:
    assert ga.PAGE_FIGSIZE[0] == 6.2 and 8.4 <= ga.PAGE_FIGSIZE[1] <= 8.7
    assert ga.DEFAULT_DPI == 300
    assert ga.MIN_FONT_SIZE >= 7.0
    assert ga.DEFAULT_FORMATS == ("png", "pdf")
    for value in (
        ga.TITLE_FONT,
        ga.COVER_TITLE_FONT,
        ga.LABEL_FONT,
        ga.SOURCE_FONT,
        ga.IDEA_FONT_MAX,
        ga.IDEA_FONT_MIN,
        ga.VOCAB_FONT,
        ga.READING_FONT,
        ga.KPI_VALUE_FONT,
        ga.KPI_CAPTION_FONT,
    ):
        assert value >= 7.0
    for key in ("font.size", "axes.labelsize", "xtick.labelsize", "ytick.labelsize", "legend.fontsize"):
        assert float(ga.BASE_RC[key]) >= 7.0
    kpis = ga._kpi_rows(ga.load_cover_abstract_data(ROOT))
    assert len(kpis) == 6
    assert all(value and caption for value, caption in kpis)
    assert kpis[0][0] == "46/46"


def test_build_idea_abstract_m01_outputs_fonts_and_extents(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _require_matplotlib()
    spy = _install_text_spy(monkeypatch)
    written = ga.build_idea_abstract("M01", tmp_path, root=ROOT)
    assert written == [tmp_path / "abstracts" / "M01.png", tmp_path / "abstracts" / "M01.pdf"]
    png, pdf = written
    assert _png_size(png) == (1860, round(ga.PAGE_FIGSIZE[1] * 300))
    assert pdf.read_bytes().startswith(b"%PDF-") and pdf.stat().st_size > 5000
    assert ga.check_graphical_abstracts(["M01"], tmp_path, root=ROOT, skip_cover=True) == []
    assert len(spy) == 2
    for capture in spy:
        sizes = [size for _, size in capture["texts"]]
        assert sizes and min(sizes) >= ga.MIN_FONT_SIZE - 1e-9
        assert capture["outside"] == []
        joined = "\n".join(text for text, _ in capture["texts"])
        assert "IDEA GRAPHICAL ABSTRACT" in joined and "M01" in joined
        assert "Cost-Down Learning Curve" in joined
        assert "IDEA IN BRIEF" in joined
        assert "DECISION SITUATION" in joined and "WHO DECIDES" in joined
        assert "HIDDEN STATE FACTORS" in joined and "ACTIONS" in joined
        assert "Decision at a glance" in joined
        assert "PERFORMANCE BENCHMARK" in joined
        assert "SENSITIVITY SCREEN (8)" in joined
        assert "STATE SPACE & CONTEXT" in joined
        assert "Rank/46" in joined and "Simplex 231" in joined and "Seeds 0-4" in joined
    # The PNG plot is a print-size vector-derived plate, not a blank canvas.
    assert png.stat().st_size > 100_000


def test_build_cover_and_edge_models_without_clipping(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _require_matplotlib()
    spy = _install_text_spy(monkeypatch)
    cover_paths = ga.build_cover_abstract(tmp_path, root=ROOT, formats="png")
    assert cover_paths == [tmp_path / "graphical_abstract_cover.png"]
    assert _png_size(cover_paths[0]) == (1860, round(ga.COVER_FIGSIZE[1] * 300))
    for code in ("M08", "M21", "M31", "M32", "M43", "M44"):  # long labels, T=20, longest thesis/situation/vocab
        paths = ga.build_idea_abstract(code, tmp_path, root=ROOT, formats="png")
        assert paths[0].exists() and _png_size(paths[0])[0] == 1860
    assert len(spy) == 7
    for capture in spy:
        sizes = [size for _, size in capture["texts"]]
        assert sizes and min(sizes) >= ga.MIN_FONT_SIZE - 1e-9
        assert capture["outside"] == []
    cover_text = "\n".join(text for text, _ in spy[0]["texts"])
    assert "46-MODEL ATLAS" in cover_text
    assert "MODEL ANATOMY" in cover_text
    assert "WORKED EXAMPLE M01" in cover_text
    assert "A[o,s] likelihood" in cover_text and "B[u0,s\u2032,s] dynamics" in cover_text
    assert "KEY VERIFIED RESULTS" in cover_text
    assert "46/46" in cover_text and "230/230" in cover_text


def test_cli_build_check_and_errors(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    _require_matplotlib()
    out = tmp_path / "figures"
    assert ga.main(["--codes", "M01", "--out-dir", str(out), "--formats", "png", "--skip-cover"]) == 0
    assert ga.idea_abstract_path(out, "M01", "png").exists()
    assert ga.main(["--codes", "M01", "--out-dir", str(out), "--formats", "png", "--skip-cover", "--check"]) == 0
    assert "CHECK OK: 1 graphical abstract" in capsys.readouterr().out
    ga.idea_abstract_path(out, "M01", "png").unlink()
    assert ga.main(["--codes", "M01", "--out-dir", str(out), "--formats", "png", "--skip-cover", "--check"]) == 1
    assert "PROBLEM" in capsys.readouterr().err
    assert ga.main(["--codes", "M99", "--out-dir", str(out), "--formats", "png", "--skip-cover"]) == 2
    assert "unknown model code" in capsys.readouterr().err
    assert ga.main(["--formats", "svg", "--out-dir", str(out)]) == 2


def test_repository_abstract_files_exist_and_are_valid() -> None:
    _require_matplotlib()
    problems = ga.check_graphical_abstracts(None, ROOT / "manuscript" / "figures", root=ROOT)
    assert problems == []
    assert len(list((ROOT / "manuscript" / "figures" / "abstracts").glob("M*.png"))) == 46
    assert len(list((ROOT / "manuscript" / "figures" / "abstracts").glob("M*.pdf"))) == 46
    assert (ROOT / "manuscript" / "figures" / "graphical_abstract_cover.png").exists()
    assert (ROOT / "manuscript" / "figures" / "graphical_abstract_cover.pdf").exists()
    assert math.isclose(ga.PAGE_FIGSIZE[0], 6.2)
