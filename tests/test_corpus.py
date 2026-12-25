"""Tests for the frozen a16z Big Ideas 2027 corpus."""

from __future__ import annotations

import hashlib
import json
import re

from gnn_a16z_2027.paths import CORPUS_DIR, ROOT, load_corpus
from gnn_a16z_2027.validate import validate_all


def test_corpus_has_46_ideas_in_publication_order():
    ideas = load_corpus()["ideas"]
    assert len(ideas) == 46
    assert [x["code"] for x in ideas] == [f"M{i:02d}" for i in range(1, 47)]
    assert [x["number"] for x in ideas] == list(range(1, 47))
    assert [x["part"] for x in ideas] == [1] * 21 + [2] * 25


def test_part2_section_groups():
    ideas = load_corpus()["ideas"]
    by_code = {x["code"]: x["section"] for x in ideas}
    assert {by_code[f"M{i:02d}"] for i in range(1, 6)} == {"Intelligence Gets Physical"}
    assert {by_code[f"M{i:02d}"] for i in range(6, 14)} == {"The Company That Learns"}
    assert {by_code[f"M{i:02d}"] for i in range(14, 22)} == {"Life, Reengineered"}
    assert {by_code[f"M{i:02d}"] for i in range(22, 29)} == {"Trust Under Fire"}
    assert {by_code[f"M{i:02d}"] for i in range(29, 37)} == {"The New Founder Class"}
    assert {by_code[f"M{i:02d}"] for i in range(37, 47)} == {"What We Buy, Watch, and Play"}


def test_plan_fields_are_unique():
    ideas = load_corpus()["ideas"]
    for field in ("code", "number", "slug", "planned_model_name"):
        vals = [x[field] for x in ideas]
        assert len(vals) == len(set(vals)), field


def test_raw_source_hashes_match_manifest():
    manifest = json.loads((CORPUS_DIR / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["total_ideas"] == 46
    assert [s["ideas"] for s in manifest["sources"]] == [21, 25]
    for src in manifest["sources"]:
        path = ROOT / src["raw_file"]
        assert path.exists()
        assert hashlib.sha256(path.read_bytes()).hexdigest() == src["raw_sha256"]
        assert path.stat().st_size == src["raw_bytes"]


def test_source_paragraphs_are_complete_and_attributed():
    ideas = load_corpus()["ideas"]
    for idea in ideas:
        assert idea["contributors"], idea["code"]
        assert idea["paragraphs"], idea["code"]
        text = " ".join(idea["paragraphs"])
        assert "About the Contributor" not in text, idea["code"]
        assert "More From this Contributor" not in text, idea["code"]
        assert idea["word_count"] == sum(len(p.split()) for p in idea["paragraphs"])
        assert idea["call_to_builders"] is False or "love" in text.lower()


def test_call_to_builders_flags():
    ideas = {x["code"]: x for x in load_corpus()["ideas"]}
    flagged = [code for code, x in ideas.items() if x["call_to_builders"]]
    assert flagged == ["M17", "M29", "M30", "M31", "M32", "M41"]
    # The contributor pairs with ampersands/commas are split correctly.
    assert ideas["M08"]["contributors"] == ["Angela Strange", "James da Costa"]
    assert ideas["M25"]["contributors"] == ["Dan Boneh", "Ittai Abraham"]
    assert ideas["M26"]["contributors"] == ["Ittai Abraham", "Justin Thaler"]
    assert ideas["M17"]["contributors"] == ["Eva Steinman", "Daisy Wolf"]


def test_clean_archives_contain_every_code():
    p1 = (CORPUS_DIR / "sources" / "part1_big_ideas_2027.md").read_text(encoding="utf-8")
    p2 = (CORPUS_DIR / "sources" / "part2_big_ideas_2027.md").read_text(encoding="utf-8")
    for i in range(1, 22):
        assert f"### M{i:02d} — " in p1
    for i in range(22, 47):
        assert f"### M{i:02d} — " in p2


def test_exemplar_section_and_model_validate_without_gnn_cli():
    report = validate_all(codes=["M01"], run_gnn=False)
    assert report["ok"], report["ideas"]["M01"]["errors"]


def test_corpus_json_matches_yaml():
    yaml_data = load_corpus()
    json_data = json.loads((CORPUS_DIR / "ideas.json").read_text(encoding="utf-8"))
    assert json_data["ideas"] == yaml_data["ideas"]
    assert json_data["manifest"]["total_ideas"] == 46
    assert re.fullmatch(r"[0-9a-f]{64}", json_data["manifest"]["sources"][0]["raw_sha256"])


def test_extraction_date_is_frozen_and_overridable(tmp_path):
    import importlib.util

    import pytest

    script = ROOT / "scripts" / "extract_corpus.py"
    spec = importlib.util.spec_from_file_location("extract_corpus_hardening", script)
    assert spec is not None and spec.loader is not None
    extractor = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(extractor)

    committed_date = json.loads((CORPUS_DIR / "manifest.json").read_text(encoding="utf-8"))[
        "extraction_date"
    ]
    assert committed_date == "2026-12-24"
    assert extractor.DEFAULT_EXTRACTION_DATE == committed_date
    assert extractor.resolve_extraction_date() == committed_date

    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps({"extraction_date": "2021-02-03"}), encoding="utf-8")
    assert extractor.resolve_extraction_date(None, manifest_path=manifest) == "2021-02-03"
    assert extractor.resolve_extraction_date("2022-04-05", manifest_path=manifest) == "2022-04-05"
    for bad in ("not-a-date", "2022-13-01", "2022-1-1"):
        with pytest.raises(ValueError):
            extractor.resolve_extraction_date(bad, manifest_path=manifest)


def test_extractor_rebuilds_committed_corpus_byte_identically_in_temp(tmp_path):
    import importlib.util
    import shutil

    script = ROOT / "scripts" / "extract_corpus.py"
    spec = importlib.util.spec_from_file_location("extract_corpus_rebuild", script)
    assert spec is not None and spec.loader is not None
    extractor = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(extractor)

    temp_root = tmp_path / "repo"
    shutil.copytree(CORPUS_DIR, temp_root / "corpus")
    extractor.ROOT = temp_root
    extractor.RAW = temp_root / "corpus" / "sources" / "raw"
    extractor.OUT_DIR = temp_root / "corpus"
    assert extractor.main([]) == 0

    for rel in (
        "corpus/ideas.yaml",
        "corpus/ideas.json",
        "corpus/manifest.json",
        "corpus/sources/part1_big_ideas_2027.md",
        "corpus/sources/part2_big_ideas_2027.md",
    ):
        assert (temp_root / rel).read_bytes() == (ROOT / rel).read_bytes(), rel
