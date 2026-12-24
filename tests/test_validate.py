"""Tests for the repository validator itself."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from gnn_a16z_2027 import gnn
from gnn_a16z_2027.paths import ROOT, model_path, section_path
from gnn_a16z_2027.validate import (
    CANONICAL_SECTIONS,
    find_todos,
    parse_gnn_sections,
    parse_model_parameters,
    validate_all,
)


def test_exemplar_gnn_sections_parse_in_canonical_order():
    secs = parse_gnn_sections(model_path("M01").read_text(encoding="utf-8"))
    assert [s for s in CANONICAL_SECTIONS if s in secs] == CANONICAL_SECTIONS
    assert secs["GNNSection"] == "ActInfPOMDP"
    assert secs["GNNVersionAndFlags"] == "GNN v1"
    params = parse_model_parameters(secs["ModelParameters"])
    assert params["b_tensor_order"] == "action_next_state_previous_state"
    assert params["num_hidden_states"] == "3"
    assert params["num_obs"] == "3"
    assert params["num_actions"] == "3"


def test_find_todos_reports_placeholders():
    assert find_todos({"a": "TODO: x", "b": ["ok", ""]}) != []
    assert find_todos({"a": "done", "b": ["ok"]}) == []


def test_m01_passes_without_gnn_cli():
    report = validate_all(codes=["M01"], run_gnn=False)
    assert report["ok"]
    assert report["counts"] == {"selected": 1, "passed": 1, "failed": 0}
    assert report["ideas"]["M01"]["ok"] is True


def test_unfinished_skeleton_fails_validation_without_gnn_cli():
    # Use a temporary copy of the corpus/schema layout so the test is independent
    # of how many batch branches have been merged into the working tree.
    import gnn_a16z_2027.validate as v

    code = "M46"
    if not section_path(code).exists():
        pytest.skip("M46 directory not present")
    text = section_path(code).read_text(encoding="utf-8")
    if "TODO" not in text:
        pytest.skip("M46 is already complete in this checkout")
    report = validate_all(codes=[code], run_gnn=False)
    assert report["ok"] is False
    assert any("TODO" in e for e in report["ideas"][code]["errors"])


def test_gnn_cli_validation_runs_when_available():
    if gnn.find_gnn() is None:
        pytest.skip("GNN CLI not available (set GNN_HOME or GNN_BIN)")
    report = validate_all(codes=["M01"], run_gnn=True)
    assert report["gnn_validation_ran"] is True
    assert report["ok"], report["ideas"]["M01"]["errors"]
    assert report["ideas"]["M01"]["gnn"]["valid"] is True


def test_excerpt_must_be_verbatim(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    # Copy the repository's schema and M01 directory into a temp root and corrupt the excerpt.
    import gnn_a16z_2027.paths as paths
    import gnn_a16z_2027.validate as v

    fake_root = tmp_path
    shutil.copytree(ROOT / "corpus", fake_root / "corpus")
    shutil.copytree(ROOT / "schema", fake_root / "schema")
    (fake_root / "ideas").mkdir()
    src = ROOT / "ideas" / "M01_cost-down-everything"
    dst = fake_root / "ideas" / "M01_cost-down-everything"
    shutil.copytree(src, dst)
    text = (dst / "section.yaml").read_text(encoding="utf-8")
    text = text.replace(
        "SpaceX taught us a lesson with Starlink: cost down matters.",
        "SpaceX taught us a lesson with Starlink: costs always fall.",
    )
    (dst / "section.yaml").write_text(text, encoding="utf-8")
    monkeypatch.setattr(paths, "ROOT", fake_root)
    monkeypatch.setattr(paths, "CORPUS_DIR", fake_root / "corpus")
    monkeypatch.setattr(paths, "IDEAS_DIR", fake_root / "ideas")
    monkeypatch.setattr(paths, "SCHEMA_DIR", fake_root / "schema")
    monkeypatch.setattr(v, "ROOT", fake_root)
    monkeypatch.setattr(v, "IDEAS_DIR", fake_root / "ideas")
    monkeypatch.setattr(v, "SCHEMA_DIR", fake_root / "schema")
    monkeypatch.setattr(v, "section_path", lambda code: fake_root / "ideas" / "M01_cost-down-everything" / "section.yaml")
    # validate_all imported corpus_ideas directly; its corpus loader follows CORPUS_DIR patched above.
    report = validate_all(codes=["M01"], run_gnn=False)
    assert report["ok"] is False
    assert any("verbatim" in e for e in report["ideas"]["M01"]["errors"])
