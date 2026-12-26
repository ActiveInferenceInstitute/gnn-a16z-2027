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
    format_text_report,
    parse_gnn_sections,
    parse_model_parameters,
    validate_all,
)


def test_exemplar_gnn_sections_parse_in_canonical_order():
    secs = parse_gnn_sections(model_path("M01").read_text(encoding="utf-8"))
    assert [s for s in CANONICAL_SECTIONS if s in secs] == CANONICAL_SECTIONS
    assert secs["GNNSection"] == "ActInfFactored"
    assert secs["GNNVersionAndFlags"] == "GNN v1"
    params = parse_model_parameters(secs["ModelParameters"])
    assert any(
        key.startswith("b_tensor_order_") and value == "action_next_state_previous_state"
        for key, value in params.items()
    )
    assert params["num_hidden_states"] == "12"
    assert params["num_obs"] == "12"
    assert params["num_actions"] == "4"
    assert params["num_factors"] == "2"
    assert params["num_modalities"] == "3"


def test_find_todos_reports_placeholders():
    assert find_todos({"a": "TODO: x", "b": ["ok", ""]}) != []
    assert find_todos({"a": "done", "b": ["ok"]}) == []


def test_m01_passes_without_gnn_cli():
    report = validate_all(codes=["M01"], run_gnn=False)
    assert report["ok"]
    assert report["counts"] == {"selected": 1, "passed": 1, "failed": 0}
    assert report["ideas"]["M01"]["ok"] is True


def test_unfinished_skeleton_fails_validation_without_gnn_cli():
    # Independent of how many batch branches have been merged into the working tree.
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


# ---------------------------------------------------------------------------
# Hardening regression tests (matrix validation, CLI/report semantics, YAML)
# ---------------------------------------------------------------------------


def _stage_fake_repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, codes=("M01",)) -> Path:
    import gnn_a16z_2027.paths as paths
    import gnn_a16z_2027.validate as v

    fake_root = tmp_path
    shutil.copytree(ROOT / "corpus", fake_root / "corpus")
    shutil.copytree(ROOT / "schema", fake_root / "schema")
    (fake_root / "ideas").mkdir()
    for code in codes:
        src = next((ROOT / "ideas").glob(f"{code}_*"))
        shutil.copytree(src, fake_root / "ideas" / src.name)
    monkeypatch.setattr(paths, "ROOT", fake_root)
    monkeypatch.setattr(paths, "CORPUS_DIR", fake_root / "corpus")
    monkeypatch.setattr(paths, "IDEAS_DIR", fake_root / "ideas")
    monkeypatch.setattr(paths, "SCHEMA_DIR", fake_root / "schema")
    monkeypatch.setattr(v, "ROOT", fake_root)
    monkeypatch.setattr(v, "IDEAS_DIR", fake_root / "ideas")
    monkeypatch.setattr(v, "SCHEMA_DIR", fake_root / "schema")
    return fake_root


def _model_file(fake_root: Path, code: str) -> Path:
    return next((fake_root / "ideas").glob(f"{code}_*")) / "model.gnn.md"


def _section_file(fake_root: Path, code: str) -> Path:
    return next((fake_root / "ideas").glob(f"{code}_*")) / "section.yaml"


def _replace_model_block(text: str, symbol: str, new_block: str) -> str:
    import re

    pattern = re.compile(rf"^{symbol}=\{{.*?^\}}", re.MULTILINE | re.DOTALL)
    match = pattern.search(text)
    assert match, f"could not find {symbol} block"
    return text[: match.start()] + f"{symbol}={new_block}" + text[match.end() :]


def test_in_repo_matrix_validation_accepts_valid_m01_and_m02(monkeypatch, tmp_path):
    _stage_fake_repo(tmp_path, monkeypatch, codes=("M01", "M02"))
    report = validate_all(codes=["M01", "M02"], run_gnn=False)
    assert report["ok"], report["ideas"]


@pytest.mark.parametrize(
    ("symbol", "block", "needle"),
    [
        (
            "A_cost_readout",
            """{
 ((0.80,0.80,0.80,0.80),(0.80,0.80,0.80,0.80),(0.80,0.80,0.80,0.80)),
 ((0.20,0.20,0.20,0.20),(0.20,0.20,0.20,0.20),(0.20,0.20,0.20,0.20)),
 ((-0.10,-0.10,-0.10,-0.10),(-0.10,-0.10,-0.10,-0.10),(-0.10,-0.10,-0.10,-0.10))
}""",
            "sums to 0.9",
        ),
        (
            "B_cost_stage",
            """{
 ((0.0,0.26,0.18),(0.0,0.20,0.45),(0.0,0.54,0.37)),
 ((0.86,0.05,0.10),(0.12,0.37,0.34),(0.02,0.58,0.56)),
 ((0.88,0.15,0.03),(0.10,0.47,0.20),(0.02,0.38,0.77)),
 ((0.30,0.20,0.10),(0.30,0.30,0.20),(0.40,0.50,0.70))
}""",
            "column 0 sums to 0",
        ),
        (
            "B_cost_stage",
            """{
 ((0.32,0.65,0.03),(0.26,0.20,0.54),(0.18,0.45,0.37)),
 ((0.86,0.05,0.10),(0.12,0.37,0.34),(0.02,0.58,0.56)),
 ((0.88,0.15,0.03),(0.10,0.47,0.20),(0.02,0.38,0.77)),
 ((0.30,0.20,0.10),(0.30,0.30,0.20),(0.40,0.50,0.70))
}""",
            "previous-state column",
        ),
        (
            "A_cost_readout",
            """{
 ((NaN,0.11,0.11,0.11),(0.11,0.78,0.11,0.11),(0.11,0.11,0.78,0.11)),
 ((0.11,0.11,0.11,0.11),(0.11,0.11,0.11,0.11),(0.11,0.11,0.11,0.11)),
 ((0.11,0.11,0.11,0.11),(0.11,0.11,0.11,0.11),(0.11,0.11,0.11,0.11))
}""",
            "InitialParameterization",
        ),
        (
            "B_cost_stage",
            """{
 ((Inf,0.26,0.18),(0.65,0.20,0.45),(0.03,0.54,0.37)),
 ((0.86,0.05,0.10),(0.12,0.37,0.34),(0.02,0.58,0.56)),
 ((0.88,0.15,0.03),(0.10,0.47,0.20),(0.02,0.38,0.77)),
 ((0.30,0.20,0.10),(0.30,0.30,0.20),(0.40,0.50,0.70))
}""",
            "InitialParameterization",
        ),
    ],
)
def test_matrix_mutations_fail_without_gnn(monkeypatch, tmp_path, symbol, block, needle):
    fake_root = _stage_fake_repo(tmp_path, monkeypatch)
    path = _model_file(fake_root, "M01")
    path.write_text(_replace_model_block(path.read_text(encoding="utf-8"), symbol, block), encoding="utf-8")
    report = validate_all(codes=["M01"], run_gnn=False)
    assert report["ok"] is False
    errors = " ".join(report["ideas"]["M01"]["errors"])
    assert needle in errors, errors


def test_matrix_error_prevents_false_gnn_green(monkeypatch, tmp_path):
    import gnn_a16z_2027.validate as v

    fake_root = _stage_fake_repo(tmp_path, monkeypatch)
    path = _model_file(fake_root, "M01")
    text = path.read_text(encoding="utf-8")
    bad_a = """{
 ((0.80,0.80,0.80,0.80),(0.80,0.80,0.80,0.80),(0.80,0.80,0.80,0.80)),
 ((0.20,0.20,0.20,0.20),(0.20,0.20,0.20,0.20),(0.20,0.20,0.20,0.20)),
 ((-0.10,-0.10,-0.10,-0.10),(-0.10,-0.10,-0.10,-0.10),(-0.10,-0.10,-0.10,-0.10))
}"""
    path.write_text(_replace_model_block(text, "A_cost_readout", bad_a), encoding="utf-8")
    monkeypatch.setattr(v.gnn, "find_gnn", lambda: "/fake/gnn")
    called = []

    def fake_validate_file(*_args, **_kwargs):
        called.append(True)
        raise AssertionError("GNN validation should not run after local matrix failure")

    monkeypatch.setattr(v.gnn, "validate_file", fake_validate_file)
    report = validate_all(codes=["M01"], run_gnn=True)
    assert report["ok"] is False
    assert report["ideas"]["M01"]["ok"] is False
    assert called == []
    assert "GNN matrix contract failed" in " ".join(report["ideas"]["M01"]["errors"])


def test_missing_symbol_and_wrong_b_convention_fail(monkeypatch, tmp_path):
    import re

    fake_root = _stage_fake_repo(tmp_path, monkeypatch)
    path = _model_file(fake_root, "M01")
    original = path.read_text(encoding="utf-8")
    missing_c = re.sub(r"^C_cost_readout=\{[^}]*\}.*$", "", original, count=1, flags=re.MULTILINE)
    path.write_text(missing_c, encoding="utf-8")
    report = validate_all(codes=["M01"], run_gnn=False)
    assert report["ok"] is False
    errors = " ".join(report["ideas"]["M01"]["errors"])
    assert "C_cost_readout" in errors or "missing C" in errors or "Likelihood" not in errors

    wrong_order = original.replace(
        "b_tensor_order_cost_stage: action_next_state_previous_state",
        "b_tensor_order_cost_stage: previous_state_next_state_action",
    )
    path.write_text(wrong_order, encoding="utf-8")
    report = validate_all(codes=["M01"], run_gnn=False)
    assert report["ok"] is False
    assert "unsupported declared order" in " ".join(report["ideas"]["M01"]["errors"])


def test_missing_gnn_cli_fails_when_gnn_requested(monkeypatch, capsys):
    monkeypatch.setattr(gnn, "find_gnn", lambda: None)
    report = validate_all(codes=["M01"], run_gnn=True)
    assert report["ok"] is False
    assert report["gnn_validation_ran"] is False
    assert report["gnn_validation_requested"] is True
    assert any("GNN" in err for err in report["global_errors"])
    rendered = format_text_report(report)
    assert rendered.startswith("FAIL")
    assert "GLOBAL ERROR" in rendered

    ok_report = validate_all(codes=["M01"], run_gnn=False)
    assert ok_report["ok"] is True
    assert ok_report["gnn_validation_ran"] is False

    from gnn_a16z_2027 import cli

    assert cli.main(["validate", "--codes", "M01"]) == 1
    assert "FAIL" in capsys.readouterr().out
    assert cli.main(["validate", "--codes", "M01", "--no-gnn"]) == 0
    assert "OK" in capsys.readouterr().out


def test_unknown_or_empty_codes_fail():
    unknown = validate_all(codes=["M99"], run_gnn=False)
    assert unknown["ok"] is False
    assert unknown["counts"]["selected"] == 0
    assert any("unknown" in err.lower() for err in unknown["global_errors"])

    mixed = validate_all(codes=["M01", "M99"], run_gnn=False)
    assert mixed["ok"] is False
    assert mixed["ideas"]["M01"]["ok"] is True
    assert any("M99" in err for err in mixed["global_errors"])

    empty = validate_all(codes=[], run_gnn=False)
    assert empty["ok"] is False
    assert any("empty" in err.lower() for err in empty["global_errors"])


def test_only_existing_with_zero_validated_fails(monkeypatch, tmp_path):
    import gnn_a16z_2027.validate as v

    empty_ideas = tmp_path / "empty_ideas"
    empty_ideas.mkdir()
    monkeypatch.setattr(v, "IDEAS_DIR", empty_ideas)
    report = validate_all(codes=["M01"], run_gnn=False, only_existing=True)
    assert report["ok"] is False
    assert report["skipped_codes"] == ["M01"]
    assert report["counts"] == {"selected": 1, "passed": 0, "failed": 0}
    assert any("no ideas were validated" in err for err in report["global_errors"])


def test_duplicate_yaml_key_fails_validation(monkeypatch, tmp_path):
    fake_root = _stage_fake_repo(tmp_path, monkeypatch)
    path = _section_file(fake_root, "M01")
    text = path.read_text(encoding="utf-8")
    assert "\nthesis:" in text
    text = text.replace("\nthesis:", "\nthesis: 'hidden duplicate value'\nthesis:", 1)
    path.write_text(text, encoding="utf-8")
    report = validate_all(codes=["M01"], run_gnn=False)
    assert report["ok"] is False
    errors = " ".join(report["ideas"]["M01"]["errors"])
    assert "duplicate YAML key 'thesis'" in errors


def test_lowercase_placeholders_and_template_markers_fail(monkeypatch, tmp_path):
    fake_root = _stage_fake_repo(tmp_path, monkeypatch)
    section = _section_file(fake_root, "M01")
    text = section.read_text(encoding="utf-8")
    # Append inside the thesis scalar (keeps YAML valid for either plain or folded style).
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        if line.startswith("thesis:"):
            lines[idx] = line + " tbd todo FIXME"
            break
    section.write_text("\n".join(lines) + "\n", encoding="utf-8")
    report = validate_all(codes=["M01"], run_gnn=False)
    assert report["ok"] is False
    errors = " ".join(report["ideas"]["M01"]["errors"])
    assert "placeholder" in errors
    assert "todo" in errors.lower() and "tbd" in errors.lower() and "fixme" in errors.lower()

    # Restore section, put a template marker in the model file.
    section.write_text(
        (next((ROOT / "ideas").glob("M01_*")) / "section.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    model = _model_file(fake_root, "M01")
    model_text = model.read_text(encoding="utf-8")
    model_text = model_text.replace("## ModelAnnotation\n", "## ModelAnnotation\n{{unresolved}}\n", 1)
    model.write_text(model_text, encoding="utf-8")
    report = validate_all(codes=["M01"], run_gnn=False)
    assert report["ok"] is False
    assert "{{unresolved}}" in " ".join(report["ideas"]["M01"]["errors"])

    # find_todos is case-insensitive and detects template markers too.
    assert find_todos({"a": "lowercase todo", "b": ["fine", "{{x}}"]}) != []
