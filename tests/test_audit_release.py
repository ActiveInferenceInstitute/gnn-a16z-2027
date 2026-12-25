"""Regression tests for the strengthened release audit.

The tests operate on a hardlink-based temporary copy of the repository.  Every
mutation replaces the directory entry (never writes through a hardlink), so the
real working tree is never modified.  Most tamper tests skip the slow Poppler
subprocess checks (``run_pdf_tools=False``) while still exercising all manifest,
hash, evidence, schema, and cross-artifact integrity checks; the happy-path test
runs the full audit when Poppler tools are available.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import shutil
import sys
from pathlib import Path
from typing import Any

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "audit_release.py"
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

_spec = importlib.util.spec_from_file_location("audit_release_under_test", SCRIPT)
assert _spec is not None and _spec.loader is not None
audit_release = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(audit_release)

PDF_TOOLS_PRESENT = all(shutil.which(tool) for tool in audit_release.PDF_TOOLS)
SKIP_DIRS = {".git", ".venv", "__pycache__", ".pytest_cache", ".ruff_cache"}


def _copy_linked(src: Path, dst: Path) -> None:
    for dirpath, dirnames, filenames in os.walk(src):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        rel = os.path.relpath(dirpath, src)
        target_dir = dst if rel == "." else dst / rel
        target_dir.mkdir(parents=True, exist_ok=True)
        for name in filenames:
            source = Path(dirpath) / name
            target = target_dir / name
            try:
                os.link(source, target)
            except OSError:
                shutil.copy2(source, target)


@pytest.fixture(scope="session")
def base_copy(tmp_path_factory: pytest.TempPathFactory) -> Path:
    base = tmp_path_factory.mktemp("audit_base") / "repo"
    _copy_linked(ROOT, base)
    return base


@pytest.fixture
def repo_copy(base_copy: Path, tmp_path: Path) -> Path:
    target = tmp_path / "repo"
    _copy_linked(base_copy, target)
    return target


def _write_bytes(path: Path, data: bytes) -> None:
    """Replace a file without writing through a hardlink to the real repo."""
    tmp = path.with_name(path.name + ".tmp_audit_test")
    tmp.write_bytes(data)
    os.replace(tmp, path)


def _write_text(path: Path, text: str) -> None:
    _write_bytes(path, text.encode("utf-8"))


def _replace_text(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text, f"pattern not found in {path}: {old!r}"
    _write_text(path, text.replace(old, new, 1))


def _mutate_json(path: Path, mutator: Any) -> None:
    data = json.loads(path.read_text(encoding="utf-8"))
    mutator(data)
    _write_text(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def _failing_names(result: Any) -> list[str]:
    return [name for name, ok, _ in result.results if not name.startswith("== ") and not ok]


def _run(root: Path, *, tools: bool = False) -> Any:
    return audit_release.audit(root, run_pdf_tools=tools)


def test_happy_path_release_audit_passes_on_temp_copy(repo_copy: Path) -> None:
    result = _run(repo_copy, tools=PDF_TOOLS_PRESENT)
    assert result.ok, result.report()
    assert result.summary_counts["failed"] == 0
    assert result.summary_counts["passed"] >= 80


def test_tamper_model_file_detected(repo_copy: Path) -> None:
    model = repo_copy / "ideas" / "M01_cost-down-everything" / "model.gnn.md"
    _write_text(model, model.read_text(encoding="utf-8") + "# tampered model comment\n")
    result = _run(repo_copy)
    assert not result.ok
    fails = _failing_names(result)
    assert any("provenance" in name for name in fails)
    assert any("manifest input_sha256" in name for name in fails)


def test_tamper_rendered_script_hash_detected(repo_copy: Path) -> None:
    rendered = repo_copy / "evidence" / "models" / "M01" / "rendered_pymdp.py"
    _write_text(rendered, rendered.read_text(encoding="utf-8") + "# tampered comment\n")
    result = _run(repo_copy)
    assert not result.ok
    assert any("rendered scripts" in name for name in _failing_names(result))


def test_tamper_per_model_and_aggregate_summary_detected(repo_copy: Path) -> None:
    per_model = repo_copy / "evidence" / "models" / "M01" / "summary.json"
    original = per_model.read_bytes()

    def mutate_per(data: dict[str, Any]) -> None:
        data["mean_neg_efe"] = 123.456

    _mutate_json(per_model, mutate_per)
    first = _run(repo_copy)
    assert not first.ok
    assert any("every per-model summary.json equals" in name for name in _failing_names(first))
    # Restore the exact original bytes, then tamper the aggregate summary instead.
    _write_bytes(per_model, original)
    aggregate = repo_copy / "evidence" / "summary.json"

    def mutate_agg(data: dict[str, Any]) -> None:
        data["models"]["M01"]["mean_neg_efe"] = 123.456
        data["models"]["M01"]["action_counts"] = [0, 0, 12]

    _mutate_json(aggregate, mutate_agg)
    second = _run(repo_copy)
    assert not second.ok
    fails = _failing_names(second)
    assert any("per-model summary.json" in name or "evidence/summary.json" in name for name in fails)
    assert any("active Inference" in name or "active_inference" in name or "strict JSON" in name for name in fails) or any(
        "source evidence SHA" in name for name in fails
    )


def test_tamper_active_inference_summary_and_per_model_detected(repo_copy: Path) -> None:
    active = repo_copy / "evidence" / "active_inference_summary.json"
    original = active.read_bytes()

    def mutate_active(data: dict[str, Any]) -> None:
        data["models"]["M01"]["preference_gain"] = 999.0

    _mutate_json(active, mutate_active)
    first = _run(repo_copy)
    assert not first.ok
    assert any("recompute" in name for name in _failing_names(first))
    _write_bytes(active, original)

    per_model = repo_copy / "evidence" / "active_inference" / "M01.json"

    def mutate_per(data: dict[str, Any]) -> None:
        data["metrics"]["preference_gain"] = 999.0

    _mutate_json(per_model, mutate_per)
    second = _run(repo_copy)
    assert not second.ok
    assert any("46 per-model active inference JSON" in name for name in _failing_names(second))


def test_tamper_figure_swap_and_manifest_hash_detected(repo_copy: Path) -> None:
    m01 = repo_copy / "manuscript" / "figures" / "models" / "M01.png"
    m02 = repo_copy / "manuscript" / "figures" / "models" / "M02.png"
    original_m01 = m01.read_bytes()
    _write_bytes(m01, m02.read_bytes())
    first = _run(repo_copy)
    assert not first.ok
    assert any("manifest input_sha256" in name for name in _failing_names(first))
    _write_bytes(m01, original_m01)
    manifest = repo_copy / "manuscript" / "generated" / "manifest.json"

    def mutate_figure_hash(data: dict[str, Any]) -> None:
        data["input_sha256"]["manuscript/figures/models/M01.png"] = "f" * 64

    _mutate_json(manifest, mutate_figure_hash)
    second = _run(repo_copy)
    assert not second.ok
    assert any("manifest input_sha256" in name for name in _failing_names(second))


def test_tamper_paper_output_narrative_and_manifest_hash_detected(repo_copy: Path) -> None:
    md = repo_copy / "manuscript" / "gnn-a16z-2027.md"
    original_md = md.read_bytes()
    _replace_text(md, "46/46", "0/46")
    first = _run(repo_copy)
    assert not first.ok
    assert any("manifest output_sha256" in name for name in _failing_names(first))
    _write_bytes(md, original_md)

    narrative = repo_copy / "manuscript" / "01_introduction.md"
    original_narr = narrative.read_bytes()
    _write_text(narrative, narrative.read_text(encoding="utf-8") + "\nTampered sentence.\n")
    second = _run(repo_copy)
    assert not second.ok
    assert any("manifest input_sha256" in name for name in _failing_names(second))
    _write_bytes(narrative, original_narr)

    manifest = repo_copy / "manuscript" / "generated" / "manifest.json"

    def mutate_manifest(data: dict[str, Any]) -> None:
        data["input_sha256"]["corpus/ideas.yaml"] = "0" * 64

    _mutate_json(manifest, mutate_manifest)
    third = _run(repo_copy)
    assert not third.ok
    assert any("manifest input_sha256" in name for name in _failing_names(third))


def test_tamper_interop_coverage_chain_and_edges_detected(repo_copy: Path) -> None:
    interop = repo_copy / "evidence" / "interop_results.json"

    def mutate(data: dict[str, Any]) -> None:
        data["coverage"]["uncovered"] = ["M01"]
        data["coverage"]["models_covered"] = [c for c in data["coverage"]["models_covered"] if c != "M01"]
        chain = data["chains"][0]
        # Break an edge count by removing the last edge occurrence.
        last_key = next(reversed(chain["per_edge_effects"]))
        chain["per_edge_effects"].pop(last_key)
        chain["edges"].pop()
        # Break a response rate so trace recomputation disagrees.
        other = data["chains"][1]
        other["per_edge_effects"][next(iter(other["per_edge_effects"]))]["response_rate"] = 0.5

    _mutate_json(interop, mutate)
    result = _run(repo_copy)
    assert not result.ok
    fails = _failing_names(result)
    assert any("coverage" in name or "63 edges" in name for name in fails)
    assert any("recompute from traces" in name or "per-chain" in name for name in fails)


@pytest.mark.parametrize(
    ("rel", "mutator", "expected_substring"),
    [
        (
            "evidence/worked_examples/M01.json",
            lambda d: d["t0"]["actions"][0].__setitem__("expected_utility", 99.0),
            "worked_examples",
        ),
        (
            "evidence/robustness_summary.json",
            lambda d: d["multiseed"]["per_seed"]["0"].__setitem__("thresholds_passed", 45),
            "multiseed",
        ),
        (
            "evidence/state_contingency_summary.json",
            lambda d: d["models"]["M01"].__setitem__("optimal_action_counts", [0, 141, 55]),
            "state_contingency",
        ),
        (
            "evidence/normalized_metrics_summary.json",
            lambda d: d["paired"]["preference_gain_normalized"].__setitem__("baseline_mean", 9.0),
            "normalized_metrics",
        ),
    ],
)
def test_corrupt_evidence_summaries_detected(
    repo_copy: Path, rel: str, mutator: Any, expected_substring: str
) -> None:
    _mutate_json(repo_copy / rel, mutator)
    result = _run(repo_copy)
    assert not result.ok
    assert any(expected_substring in name for name in _failing_names(result))


def test_nonfinite_json_detected(repo_copy: Path) -> None:
    summary = repo_copy / "evidence" / "summary.json"
    text = summary.read_text(encoding="utf-8")
    # Replace the first numeric mean_neg_efe value with the non-standard NaN token.
    idx = text.find('"mean_neg_efe"')
    assert idx != -1
    colon = text.find(":", idx)
    comma = text.find(",", colon)
    mutated = text[: colon + 1] + " NaN" + text[comma:]
    _write_text(summary, mutated)
    result = _run(repo_copy)
    assert not result.ok
    assert any("JSON inputs parse strictly" in name for name in _failing_names(result))


def test_remove_required_doc_and_figure_detected(repo_copy: Path) -> None:
    (repo_copy / "docs" / "formalisms.md").unlink()
    (repo_copy / "manuscript" / "figures" / "models" / "M46.png").unlink()
    result = _run(repo_copy)
    assert not result.ok
    fails = _failing_names(result)
    assert any("required docs" in name for name in fails)
    assert any("PNG figures" in name or "manifest input_sha256" in name for name in fails)


def test_tamper_duplicate_yaml_and_short_schema_field_detected(repo_copy: Path) -> None:
    section = repo_copy / "ideas" / "M01_cost-down-everything" / "section.yaml"
    original = section.read_text(encoding="utf-8")
    # Duplicate YAML key must be rejected by the strict loader.
    _write_text(section, "thesis: hidden duplicate\n" + original)
    first = _run(repo_copy)
    assert not first.ok
    assert any("strict YAML" in name or "parse as strict YAML" in name for name in _failing_names(first))
    # Restore, then shorten an active_inference field below schema minLength.
    import yaml

    data = yaml.safe_load(original)
    data["active_inference"]["policy_reading"] = "too short"
    _write_text(section, yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=110))
    second = _run(repo_copy)
    assert not second.ok
    assert any("JSON Schema" in name for name in _failing_names(second))


def test_tex_hidelinks_detected_even_if_manifest_updated(repo_copy: Path) -> None:
    tex = repo_copy / "manuscript" / "gnn-a16z-2027.tex"
    new_tex = tex.read_text(encoding="utf-8").replace(
        "colorlinks=true,",
        "hidelinks,\n  colorlinks=true,",
        1,
    )
    assert "hidelinks" in new_tex
    _write_text(tex, new_tex)
    manifest = repo_copy / "manuscript" / "generated" / "manifest.json"

    def update(data: dict[str, Any]) -> None:
        data["output_sha256"]["gnn-a16z-2027.tex"] = hashlib.sha256(new_tex.encode("utf-8")).hexdigest()

    _mutate_json(manifest, update)
    result = _run(repo_copy)
    assert not result.ok
    assert any("TeX red hyperlinks" in name for name in _failing_names(result))


def test_layout_and_link_helper_rejects_unexpected_margin() -> None:
    good_pages = [
        {
            "width": 612.0,
            "height": 792.0,
            "words": [(68.4, 400.0), (300.0, 543.6)],
        }
    ]
    errs, detail = audit_release._check_pdf_layout(good_pages)
    assert errs == []
    assert "left margin=68.40" in detail and "right margin=68.40" in detail

    bad_pages = [
        {
            "width": 612.0,
            "height": 792.0,
            "words": [(60.0, 400.0), (300.0, 590.0)],
        }
    ]
    bad_errs, _ = audit_release._check_pdf_layout(bad_pages)
    assert any("left text margin" in e for e in bad_errs)
    assert any("right text margin" in e for e in bad_errs)
    assert any("overflow" in e for e in bad_errs)

    # Link color helper should accept the dark-red PDF rendering and reject black.
    assert audit_release._is_redish("#af001f")
    assert audit_release._is_redish("#b00020")
    assert not audit_release._is_redish("#000000")
    assert not audit_release._is_redish("#1f4e79")
    # Whole-document link scan: alphanumeric body spans red; punctuation and header excluded.
    xml = (
        '<fontspec id="1" size="12" family="x" color="#af001f"/>'
        '<fontspec id="2" size="12" family="x" color="#000000"/>'
        '<page number="1"><text top="70" left="1" font="2">'
        '<a href="https://example.org">Running header</a></text>'
        '<text top="120" left="1" font="1"><a href="https://example.org">Body link</a></text>'
        '<text top="140" left="1" font="2"><a href="#x">)</a></text></page>'
    )
    link_errs, detail = audit_release._check_all_pdf_links(xml)
    assert any("only 1 alphanumeric" in e for e in link_errs)
    assert "body link spans=1" in detail
    bad_xml = xml.replace('<text top="120" left="1" font="1">', '<text top="120" left="1" font="2">')
    bad_link_errs, _ = audit_release._check_all_pdf_links(bad_xml)
    assert any("non-dark-red body link spans" in e for e in bad_link_errs)
    css_errs = audit_release._check_html_css_links(
        ":root { --link: #B00020; } a { color: var(--link); } @media print { a { color: var(--ink); } }"
    )
    assert any("print media" in e for e in css_errs)
    assert "hidelinks" in " ".join(audit_release._check_tex_links("hidelinks"))


def test_missing_poppler_tools_fails_reporting_missing_tools(
    repo_copy: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    real_which = audit_release.shutil.which
    tools = set(audit_release.PDF_TOOLS)

    def fake_which(name: str) -> str | None:
        if name in tools:
            return None
        return real_which(name)

    monkeypatch.setattr(audit_release.shutil, "which", fake_which)
    result = _run(repo_copy, tools=True)
    assert not result.ok
    fails = _failing_names(result)
    assert any("required Poppler PDF tools" in name for name in fails)


def test_tamper_graphical_abstract_plate_detected(repo_copy: Path) -> None:
    first = repo_copy / "manuscript" / "figures" / "abstracts" / "M01.png"
    second = repo_copy / "manuscript" / "figures" / "abstracts" / "M02.png"
    _write_bytes(first, second.read_bytes())
    result = _run(repo_copy)
    assert not result.ok
    fails = _failing_names(result)
    assert any("manifest input_sha256" in name for name in fails)


def test_tamper_graphical_abstract_manifest_metadata_detected(repo_copy: Path) -> None:
    manifest = repo_copy / "manuscript" / "generated" / "manifest.json"
    _mutate_json(
        manifest,
        lambda data: data["figures"]["graphical_abstracts"].__setitem__("n_expected", 46),
    )
    result = _run(repo_copy)
    assert not result.ok
    fails = _failing_names(result)
    assert any("manuscript manifest schema" in name for name in fails)


def test_tamper_paper_missing_graphical_abstract_reference_detected(repo_copy: Path) -> None:
    md = repo_copy / "manuscript" / "gnn-a16z-2027.md"
    _replace_text(md, "](figures/abstracts/M46.png)", "](figures/abstracts/MISSING.png)")
    result = _run(repo_copy)
    assert not result.ok
    fails = _failing_names(result)
    assert any("manuscript Markdown" in name for name in fails)
