"""Tests for the reproducible IMRAD manuscript generator.

Most tests use synthetic fixtures in ``tmp_path`` so they do not depend on the
live state of the ideas/evidence directories: a complete 46-model fixture and a
partial fixture containing only the real M01 section. One lightweight test checks
that the repository's current inputs are internally complete.
"""

from __future__ import annotations

import copy
import html as html_lib
import json
import math
import re
import shutil
import struct
import subprocess
import sys
import zlib
from pathlib import Path
from typing import Any

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from gnn_a16z_2027.paper import (  # noqa: E402
    EXPECTED_FIGURES,
    NARRATIVE_FILES,
    PAPER_SLUG,
    SUMMARY_FIGURES,
    SUPPORT_FILES,
    PaperInputError,
    build_paper,
    check_paper,
    collect_data,
    input_problems,
)

M01_DIR = ROOT / "ideas" / "M01_cost-down-everything"


def _load_corpus(root: Path) -> list[dict[str, Any]]:
    corpus = yaml.safe_load((root / "corpus" / "ideas.yaml").read_text(encoding="utf-8"))
    return sorted(corpus["ideas"], key=lambda x: int(x["number"]))


def _write_placeholder_png(path: Path, width: int = 280, height: int = 190) -> None:
    """Write a tiny valid RGB PNG without external libraries."""
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = b"".join(b"\x00" + bytes([240, 244, 248]) * width for _ in range(height))

    def chunk(kind: bytes, data: bytes) -> bytes:
        return (
            struct.pack(">I", len(data))
            + kind
            + data
            + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
        )

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 9))
    png += chunk(b"IEND", b"")
    path.write_bytes(png)


def _make_section(base: dict[str, Any], idea: dict[str, Any]) -> dict[str, Any]:
    sec = copy.deepcopy(base)
    for key in (
        "number",
        "slug",
        "part",
        "part_title",
        "section",
        "title",
        "contributors",
        "contributor_team",
        "call_to_builders",
    ):
        sec[key] = copy.deepcopy(idea[key])
    sec["code"] = idea["code"]
    para = re.sub(r"\s+", " ", idea["paragraphs"][0]).strip()
    excerpt = para[:160] if len(para) > 160 else para
    if len(excerpt) < 30:
        excerpt = para
    sec["source"] = {
        "url": idea["source_url"],
        "anchor": idea["source_anchor"],
        "published": idea["published"],
        "heading": idea["source_heading"],
        "excerpt": excerpt,
    }
    sec["gnn_model"]["name"] = idea["planned_model_name"]
    sec["gnn_model"]["horizon"] = 10 + (int(idea["number"]) % 5)
    sec["gnn_model"]["decision_maker"] = f"Fixture decision maker for {idea['code']}: {idea['title']}."
    req = (
        f"Fixture request for {idea['code']} ({idea['title']}): builders should test the idea "
        "with a measurable decision loop."
    )
    if len(req) < 40:
        req += " This sentence keeps the schema minimum length satisfied."
    sec["request_or_prediction"] = req
    thesis = f"Fixture thesis for {idea['code']}: {idea['title']} is formalized as an illustrative decision problem."
    sec["thesis"] = thesis
    active = sec.get("active_inference")
    if not isinstance(active, dict):
        active = {}
    sec["active_inference"] = {
        "inference_problem": active.get(
            "inference_problem",
            f"Fixture inference problem for {idea['code']}: the decision maker cannot observe the latent state directly and must infer it from noisy observations.",
        ),
        "epistemic_value": active.get(
            "epistemic_value",
            f"Fixture epistemic value for {idea['code']}: probing actions resolve state uncertainty before commitment.",
        ),
        "pragmatic_value": active.get(
            "pragmatic_value",
            f"Fixture pragmatic value for {idea['code']}: preferred observations reward actions that move the system toward the favorable state.",
        ),
        "policy_reading": active.get(
            "policy_reading",
            f"Fixture policy reading for {idea['code']}: the policy should switch across actions as beliefs change.",
        ),
    }
    return sec


def _horizon_for(num: int) -> int:
    return 17 if num == 1 else 10 + (num % 5)


def _action_counts_for(num: int, horizon: int, refined: bool) -> list[int]:
    if refined:
        if num <= 20:
            a = horizon // 3
            b = (horizon - a) // 2
            c = horizon - a - b
            return [a, b, c]
        a = max(1, (3 * horizon + 4) // 5)
        return [a, horizon - a, 0]
    if num <= 30:
        return [0, 0, horizon]
    if num <= 37:
        a = max(1, (7 * horizon + 9) // 10)
        if a > horizon:
            a = horizon
        return [a, horizon - a, 0]
    a = max(1, (9 * horizon + 9) // 10)
    if a >= horizon:
        a = horizon - 1
    return [a, horizon - a, 0]


def _normalized_entropy(counts: list[int]) -> float:
    total = sum(counts)
    if total <= 0:
        return 0.0
    h = 0.0
    for c in counts:
        if c > 0:
            p = c / total
            h -= p * math.log(p)
    return h / math.log(3)


def _ai_metrics_for(idea: dict[str, Any], refined: bool) -> dict[str, Any]:
    code = idea["code"]
    num = int(idea["number"])
    horizon = _horizon_for(num)
    counts = _action_counts_for(num, horizon, refined)
    distinct = sum(1 for x in counts if x > 0)
    max_share = max(counts) / horizon
    checks = {
        "distinct_actions": distinct >= 2,
        "max_action_share": max_share <= 0.8,
        "preference_gain": True,
        "efe_recomputed": True,
    }
    thresholds_passed = all(checks.values())
    pref_gain = (0.8 if refined else 1.2) + num / 1000.0
    eu = (0.6 if refined else 1.0) + num / 1000.0
    ig = 0.3 if refined else 0.2
    policy_entropy = 0.3 if refined else 0.4
    belief_initial = 0.2
    belief_final = 0.5 if refined else 0.1
    return {
        "code": code,
        "number": num,
        "model_name": idea["planned_model_name"],
        "title": idea["title"],
        "section": idea["section"],
        "part": idea["part"],
        "contributors": idea["contributors"],
        "idea_kind": idea.get("idea_kind", "prescription"),
        "timesteps": horizon,
        "action_counts": counts,
        "observation_counts": [horizon - 1, 1, 0],
        "distinct_actions": distinct,
        "max_action_share": max_share,
        "action_entropy_normalized": _normalized_entropy(counts),
        "action_switch_rate": 0.0 if distinct == 1 else 0.5,
        "mean_observed_preference": pref_gain,
        "prior_expected_preference": 0.0,
        "preference_gain": pref_gain,
        "mean_chosen_expected_utility": eu,
        "mean_chosen_info_gain": ig,
        "mean_chosen_neg_efe": eu + ig,
        "policy_entropy_normalized_mean": policy_entropy,
        "max_policy_prob_mean": 0.8,
        "belief_entropy_initial": belief_initial,
        "belief_entropy_final": belief_final,
        "belief_entropy_mean": 0.35,
        "belief_entropy_reduction": belief_initial - belief_final,
        "efe_recomputation_max_abs_error": 5e-7 if refined else 4e-7,
        "gamma": 16.0,
        "checks": checks,
        "thresholds_passed": thresholds_passed,
    }


def _summary_fixture(ideas: list[dict[str, Any]]) -> dict[str, Any]:
    models: dict[str, Any] = {}
    for idea in ideas:
        code = idea["code"]
        num = int(idea["number"])
        horizon = _horizon_for(num)
        actions = _action_counts_for(num, horizon, refined=True)
        obs = [horizon - 1, 1, 0]
        models[code] = {
            "code": code,
            "model_name": idea["planned_model_name"],
            "gnn_valid": True,
            "variables": 12,
            "connections": 11,
            "parsed_num_states": 3,
            "parsed_num_observations": 3,
            "parsed_num_actions": 3,
            "rendered": True,
            "executed": True,
            "simulation_success": True,
            "num_timesteps": horizon,
            "observation_counts": obs,
            "action_counts": actions,
            "mean_variational_free_energy": round(1.0 + num / 100, 4),
            "mean_neg_efe": round(0.5 + num / 200, 4),
            "all_beliefs_valid": True,
            "runtime_seconds": round(2.0 + num / 100, 2),
        }
    return {
        "schema_version": "1.0",
        "generated_at": "2026-12-24T00:00:00Z",
        "gnn_commit": "abc123def4567890",
        "gnn_version": "2026.12.16",
        "pymdp_version": "1.0.5",
        "counts": {"models": 46, "gnn_valid": 46, "rendered": 46, "executed": 46, "simulated": 46},
        "models": models,
    }


def _interop_fixture(ideas: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "schema_version": "1.0",
        "method": {"name": "fixture_horizon1", "steps": 4, "seeds": [3, 4]},
        "chains": [
            {
                "id": "fixture-section-loop",
                "title": "Fixture section loop across the first three models",
                "kind": "section_loop",
                "sequence": ["M01", "M02", "M03"],
                "edges": [
                    {
                        "from": "M01",
                        "to": "M02",
                        "semantic_type": "option",
                        "mapping": [0, 1, 2],
                        "rationale": "Fixture edge.",
                    },
                    {
                        "from": "M02",
                        "to": "M03",
                        "semantic_type": "state",
                        "mapping": [0, 1, 2],
                        "rationale": "Fixture edge.",
                    },
                ],
                "steps": 4,
                "seeds": [3, 4],
                "per_edge_effects": {},
                "mean_response_rate": 0.4321,
            },
            {
                "id": "fixture-spanning-loop",
                "title": "Fixture spanning loop across later models",
                "kind": "spanning_loop",
                "sequence": ["M04", "M05", "M06"],
                "edges": [
                    {
                        "from": "M04",
                        "to": "M05",
                        "semantic_type": "evidence",
                        "mapping": [0, 1, 2],
                        "rationale": "Fixture edge.",
                    },
                    {
                        "from": "M05",
                        "to": "M06",
                        "semantic_type": "outcome",
                        "mapping": [0, 1, 2],
                        "rationale": "Fixture edge.",
                    },
                ],
                "steps": 4,
                "seeds": [3, 4],
                "per_edge_effects": {},
                "mean_response_rate": 0.3925,
            },
        ],
        "coverage": {
            "models_expected": 46,
            "models_covered": [idea["code"] for idea in ideas],
            "uncovered": [],
            "chains_covering_all": True,
        },
        "summary": {
            "n_chains": 2,
            "section_loops": 1,
            "spanning_loops": 1,
            "mean_response_rate": 0.4123,
            "min_edge_response_rate": 0.1234,
            "max_edge_response_rate": 0.7891,
        },
    }


def _validation_fixture() -> dict[str, Any]:
    return {
        "ok": True,
        "gnn_validation_ran": True,
        "gnn_validation_requested": True,
        "counts": {"selected": 46, "passed": 46, "failed": 0},
        "global_errors": [],
    }


def _active_summary_fixture(ideas: list[dict[str, Any]], *, label: str, refined: bool) -> dict[str, Any]:
    models: dict[str, Any] = {}
    for idea in ideas:
        code = idea["code"]
        metrics = _ai_metrics_for(idea, refined)
        compact = {k: v for k, v in metrics.items() if k not in {"actions", "observations"}}
        models[code] = compact

    def mean_over(key: str) -> float:
        vals = [float(m[key]) for m in models.values()]
        return sum(vals) / len(vals)

    distinct_counts = {str(k): sum(1 for m in models.values() if m["distinct_actions"] == k) for k in (1, 2, 3)}
    checks_failed = {
        key: sum(1 for m in models.values() if m["checks"][key] is not True)
        for key in ("distinct_actions", "max_action_share", "preference_gain", "efe_recomputed")
    }
    counts = {
        "models": len(models),
        "complete": len(models),
        "thresholds_passed": sum(1 for m in models.values() if m["thresholds_passed"]),
        **{f"distinct_actions_{k}": distinct_counts[str(k)] for k in (1, 2, 3)},
        "mean_distinct_actions": mean_over("distinct_actions"),
        "mean_action_entropy_normalized": mean_over("action_entropy_normalized"),
        "mean_max_action_share": mean_over("max_action_share"),
        "mean_preference_gain": mean_over("preference_gain"),
        "mean_chosen_expected_utility": mean_over("mean_chosen_expected_utility"),
        "mean_chosen_info_gain": mean_over("mean_chosen_info_gain"),
        "mean_belief_entropy_reduction": mean_over("belief_entropy_reduction"),
        "mean_belief_entropy_final": mean_over("belief_entropy_final"),
        "mean_policy_entropy_normalized": mean_over("policy_entropy_normalized_mean"),
        "max_efe_recomputation_error": max(float(m["efe_recomputation_max_abs_error"]) for m in models.values()),
        "checks_failed": checks_failed,
    }
    groups: dict[str, Any] = {}
    for idea in ideas:
        group = str(idea["section"])
        if group in groups:
            continue
        group_ideas = [x for x in ideas if x["section"] == group]
        codes = [x["code"] for x in group_ideas]
        gmodels = [models[c] for c in codes]
        groups[group] = {
            "part": int(idea["part"]),
            "codes": codes,
            "models": len(codes),
            "thresholds_passed": sum(1 for m in gmodels if m["thresholds_passed"]),
            "distinct_actions_counts": {
                str(k): sum(1 for m in gmodels if m["distinct_actions"] == k) for k in (1, 2, 3)
            },
            "mean_distinct_actions": sum(float(m["distinct_actions"]) for m in gmodels) / len(gmodels),
            "mean_action_entropy_normalized": sum(float(m["action_entropy_normalized"]) for m in gmodels) / len(gmodels),
            "mean_preference_gain": sum(float(m["preference_gain"]) for m in gmodels) / len(gmodels),
            "mean_chosen_expected_utility": sum(float(m["mean_chosen_expected_utility"]) for m in gmodels) / len(gmodels),
            "mean_chosen_info_gain": sum(float(m["mean_chosen_info_gain"]) for m in gmodels) / len(gmodels),
            "mean_belief_entropy_reduction": sum(float(m["belief_entropy_reduction"]) for m in gmodels) / len(gmodels),
        }
    return {
        "schema_version": "1.0",
        "generated_at": "2026-12-24T00:00:01Z",
        "label": label,
        "source": {
            "evidence_summary_sha256": "fixture",
            "evidence_generated_at": "2026-12-24T00:00:00Z",
            "gnn_version": "2026.12.16",
            "gnn_commit": "abc123def4567890",
            "pymdp_version": "1.0.5",
        },
        "thresholds": {
            "min_distinct_actions": 2,
            "max_single_action_share": 0.8,
            "min_preference_gain_exclusive": 0.0,
            "max_efe_recomputation_error": 0.01,
        },
        "counts": counts,
        "groups": groups,
        "models": models,
        "rankings": {
            "by_preference_gain": [],
            "by_chosen_info_gain": [],
            "by_action_entropy": [],
        },
    }


def _active_model_file(idea: dict[str, Any]) -> dict[str, Any]:
    metrics = _ai_metrics_for(idea, refined=True)
    metadata = {
        k: metrics[k]
        for k in ("code", "number", "model_name", "title", "section", "part", "contributors", "idea_kind")
    }
    return {
        "schema_version": "1.0",
        "code": idea["code"],
        "metadata": metadata,
        "metrics": {k: v for k, v in metrics.items() if k not in {"title", "section", "part", "contributors", "idea_kind"}},
        "thresholds_passed": metrics["thresholds_passed"],
        "source": {
            "extracted": f"models/{idea['code']}/extracted.json",
            "simulation": f"models/{idea['code']}/simulation.json",
        },
    }


def make_fixture(
    tmp_path: Path,
    *,
    complete: bool = True,
    with_evidence: bool = True,
    with_interop: bool = True,
    with_active: bool = True,
    with_figures: bool = True,
) -> tuple[Path, list[dict[str, Any]]]:
    """Create a temporary repository root with narrative sources and fixtures."""
    root = tmp_path / "repo"
    (root / "corpus").mkdir(parents=True)
    (root / "schema").mkdir()
    (root / "manuscript").mkdir()
    shutil.copy2(ROOT / "corpus" / "ideas.yaml", root / "corpus" / "ideas.yaml")
    shutil.copy2(ROOT / "corpus" / "manifest.json", root / "corpus" / "manifest.json")
    shutil.copy2(ROOT / "schema" / "section.schema.json", root / "schema" / "section.schema.json")
    for name in NARRATIVE_FILES + SUPPORT_FILES:
        shutil.copy2(ROOT / "manuscript" / name, root / "manuscript" / name)
    ideas = _load_corpus(root)
    base = yaml.safe_load((M01_DIR / "section.yaml").read_text(encoding="utf-8"))
    for idea in ideas:
        code = idea["code"]
        d = root / "ideas" / f"{code}_{idea['slug']}"
        d.mkdir(parents=True)
        if code == "M01":
            shutil.copy2(M01_DIR / "section.yaml", d / "section.yaml")
        elif complete:
            sec = _make_section(base, idea)
            (d / "section.yaml").write_text(
                yaml.safe_dump(sec, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8"
            )
        elif code == "M02":
            sec = _make_section(base, idea)
            sec["thesis"] = "TODO: unfinished thesis"
            (d / "section.yaml").write_text(
                yaml.safe_dump(sec, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8"
            )
        # M03-M46 intentionally have no section file in the partial fixture.
    if with_figures:
        figures = root / "manuscript" / "figures"
        for name in SUMMARY_FIGURES:
            _write_placeholder_png(figures / name)
        for idea in ideas:
            _write_placeholder_png(figures / "models" / f"{idea['code']}.png")
    if with_evidence:
        (root / "evidence").mkdir(exist_ok=True)
        (root / "evidence" / "summary.json").write_text(
            json.dumps(_summary_fixture(ideas), indent=2) + "\n", encoding="utf-8"
        )
        (root / "evidence" / "validation.json").write_text(
            json.dumps(_validation_fixture(), indent=2) + "\n", encoding="utf-8"
        )
    if with_interop:
        (root / "evidence").mkdir(exist_ok=True)
        (root / "evidence" / "interop_results.json").write_text(
            json.dumps(_interop_fixture(ideas), indent=2) + "\n", encoding="utf-8"
        )
    if with_active:
        (root / "evidence").mkdir(exist_ok=True)
        (root / "evidence" / "active_inference_summary.json").write_text(
            json.dumps(_active_summary_fixture(ideas, label="v2_refined", refined=True), indent=2) + "\n",
            encoding="utf-8",
        )
        (root / "evidence" / "baseline_v1_active_inference.json").write_text(
            json.dumps(_active_summary_fixture(ideas, label="v1_baseline", refined=False), indent=2) + "\n",
            encoding="utf-8",
        )
        ai_dir = root / "evidence" / "active_inference"
        ai_dir.mkdir(parents=True, exist_ok=True)
        for idea in ideas:
            (ai_dir / f"{idea['code']}.json").write_text(
                json.dumps(_active_model_file(idea), indent=2) + "\n", encoding="utf-8"
            )
    return root, ideas


def _run_cli(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "build_paper.py"), *args],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        timeout=300,
    )


def _flat(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def _model_sections(md: str) -> list[str]:
    lines = md.splitlines()
    starts = [i for i, line in enumerate(lines) if re.match(r"^### 3\.\d+ Model ", line)]
    discussion = next((i for i, line in enumerate(lines) if line.startswith("## 4 Discussion")), len(lines))
    sections: list[str] = []
    for k, start in enumerate(starts):
        end = starts[k + 1] if k + 1 < len(starts) else discussion
        sections.append("\n".join(lines[start:end]))
    return sections


def test_strict_build_requires_all_sections_and_evidence(tmp_path: Path) -> None:
    root, _ = make_fixture(
        tmp_path, complete=False, with_evidence=False, with_interop=False, with_active=False, with_figures=False
    )
    out = tmp_path / "out"
    with pytest.raises(PaperInputError) as excinfo:
        build_paper(root=root, out_dir=out, skip_pdf=True)
    msg = str(excinfo.value)
    assert "incomplete or missing" in msg
    assert "M02" in msg and "M46" in msg
    assert "evidence/summary.json" in msg
    assert "evidence/interop_results.json" in msg
    assert "evidence/active_inference_summary.json" in msg
    assert "evidence/baseline_v1_active_inference.json" in msg
    assert "evidence/active_inference/M01.json" in msg
    assert "manuscript/figures/models/M01.png" in msg
    assert "active_inference" in msg

    proc = _run_cli(["--root", str(root), "--out-dir", str(out), "--skip-pdf"])
    assert proc.returncode != 0
    assert "Missing or incomplete inputs" in proc.stderr
    assert "evidence/summary.json" in proc.stderr
    assert "evidence/active_inference_summary.json" in proc.stderr
    assert not (out / f"{PAPER_SLUG}.md").exists()


def test_allow_partial_with_m01(tmp_path: Path) -> None:
    root, _ = make_fixture(tmp_path, complete=False, with_evidence=False, with_interop=False, with_active=False)
    out = tmp_path / "partial-out"
    proc = _run_cli(
        ["--root", str(root), "--out-dir", str(out), "--skip-pdf", "--allow-partial"]
    )
    assert proc.returncode == 0, proc.stderr
    assert "partial development build" in proc.stdout
    md_path = out / f"{PAPER_SLUG}.md"
    tex_path = out / f"{PAPER_SLUG}.tex"
    html_path = out / f"{PAPER_SLUG}.html"
    assert md_path.exists() and tex_path.exists() and html_path.exists()
    assert not (out / f"{PAPER_SLUG}.pdf").exists()
    md = md_path.read_text(encoding="utf-8")
    assert "Partial development build" in md
    assert "### 3.4 Model 1 (M01) — Cost-Down Learning Curve" in md
    assert "### 3.5 Model 2 (M02)" not in md
    md_flat = _flat(md)
    assert "Standalone pipeline evidence was not available" in md_flat
    assert "Interoperability results were not available" in md_flat
    assert "Per-model active-inference evidence was not available" in md_flat
    assert "](figures/models/M01.png)" in md
    for name in (md_path, tex_path, html_path):
        text = name.read_text(encoding="utf-8")
        assert not re.search(r"\{\{[A-Za-z0-9_]+\}\}", text)
        assert "TODO" not in text
    assert (out / "generated" / "models" / "M01.md").exists()
    assert not (out / "generated" / "models" / "M02.md").exists()
    card = (out / "generated" / "models" / "M01.md").read_text(encoding="utf-8")
    assert "## Active inference reading" in card
    assert "../../figures/models/M01.png" in card
    manifest = json.loads((out / "generated" / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["partial"] is True
    assert manifest["n_models_included"] == 1


def test_complete_fixture_builds_all_46_models(tmp_path: Path) -> None:
    root, ideas = make_fixture(tmp_path, complete=True)
    out = tmp_path / "full-out"
    report = build_paper(root=root, out_dir=out, skip_pdf=True)
    assert report["ok"] and not report["partial"]
    assert report["n_models_included"] == 46
    md = (out / f"{PAPER_SLUG}.md").read_text(encoding="utf-8")
    tex = (out / f"{PAPER_SLUG}.tex").read_text(encoding="utf-8")
    html = (out / f"{PAPER_SLUG}.html").read_text(encoding="utf-8")
    md_flat = _flat(md)
    tex_flat = _flat(tex).replace("\\&", "&")
    html_flat = html_lib.unescape(_flat(html))

    # Every model heading appears in publication order with number, code, and exact name.
    positions = []
    for idea in ideas:
        number = int(idea["number"])
        heading = f"### 3.{number + 3} Model {number} ({idea['code']}) — {idea['planned_model_name']}"
        assert heading in md, heading
        positions.append(md.index(heading))
        assert idea["planned_model_name"] in tex_flat
        assert idea["planned_model_name"] in html_flat
    assert positions == sorted(positions)
    assert len(re.findall(r"^### 3\.\d+ Model ", md, flags=re.M)) == 46

    # Generated model prose comes from section.yaml, not from corpus metadata alone.
    assert "Fixture request for M02" in md_flat
    assert "Fixture decision maker for M03" in md_flat
    assert "Fixture request for M46" in md_flat

    # Evidence numbers and derived counts come from the fixture JSON.
    assert "46 / 46" in md_flat
    assert "horizon 17 steps" in md_flat
    assert "The evidence records 12 variables per model; 11 connections per model" in md_flat
    assert "fixture-section-loop" in md_flat and "fixture-spanning-loop" in md_flat
    assert "Fixture section loop across the first three models" in md_flat
    assert "0.412" in md_flat and "0.123" in md_flat and "0.789" in md_flat
    assert "Table 1." in md_flat and "Table 2." in md_flat and "Table 3." in md_flat and "Table 4." in md_flat
    assert "## References" in md and "10.5281/zenodo.25306355" in md_flat
    assert "https://www.a16z.news/p/big-ideas-2027-part-1" in md_flat
    assert "https://a16z.com/newsletter/big-ideas-2027-part-2/" in md_flat
    assert "[@" not in md

    # Active-inference comparison values propagate from fixtures.
    abstract = _flat(md.split("## Abstract", 1)[1].split("## 1 Introduction", 1)[0])
    assert "from 7 to 46" in abstract
    assert "30/16/0 to 0/26/20" in abstract
    assert "49 evidence-grounded figures" in abstract
    assert "7 / 46" in md_flat and "46 / 46" in md_flat
    assert "30 / 16 / 0" in md_flat and "0 / 26 / 20" in md_flat

    # Summary figures and 46 model figures are referenced and present.
    for name in SUMMARY_FIGURES:
        assert f"](figures/{name})" in md
        assert (out / "figures" / name).exists()
    assert len(re.findall(r"\]\(figures/models/M\d\d\.png\)", md)) == 46
    assert len(re.findall(r"\\includegraphics", tex)) == EXPECTED_FIGURES
    assert html.count("data:image/png;base64") >= EXPECTED_FIGURES
    assert 'src="figures/' not in html
    for text in (md, tex, html):
        assert not re.search(r"\{\{[A-Za-z0-9_]+\}\}", text)
        assert "TODO" not in text
    assert "\\documentclass" in tex and "\\begin{document}" in tex and "\\end{document}" in tex
    assert "<style" in html
    assert '<link rel="stylesheet"' not in html
    assert 'src="http' not in html
    assert 'class="csl-entry"' not in html

    # Word count and required field coverage for every model subsection.
    sections = _model_sections(md)
    assert len(sections) == 46
    for idx, sec in enumerate(sections, start=1):
        words = len(sec.split())
        assert 400 <= words <= 950, (idx, words)
        flat_sec = _flat(sec)
        for needle in (
            "Idea and source.",
            "GNN model.",
            "Decision maker:",
            "Hidden states:",
            "Observations:",
            "Actions:",
            "Key tradeoff:",
            "Active inference reading.",
            "Epistemic value:",
            "Pragmatic value:",
            "Policy reading:",
            "Active inference evidence (v2).",
            "normalized action entropy",
            "preference gain",
            "mean chosen expected utility",
            "mean chosen information gain",
            "v1 baseline used",
            "Ports and evaluation.",
            "Standalone evidence.",
            "valid/rendered/executed/simulated =",
            "action counts u0/u1/u2 =",
        ):
            assert needle in flat_sec, (needle, sec[:80])
        code = f"M{idx:02d}"
        assert f"](figures/models/{code}.png)" in sec
        assert f"Figure {idx + 3}. Model {idx} ({code})" in flat_sec

    cards = sorted((out / "generated" / "models").glob("M*.md"))
    assert len(cards) == 46
    for card in cards:
        code = card.stem
        text = card.read_text(encoding="utf-8")
        assert "## Active inference reading" in text
        assert "## Active inference evidence (v2)" in text
        assert "## Figure" in text
        assert f"../../figures/models/{code}.png" in text
    manifest = json.loads((out / "generated" / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["partial"] is False
    assert manifest["n_models_included"] == 46
    assert manifest["n_models_expected"] == 46
    assert manifest["complete_inputs"] is True
    assert len(manifest["models"]) == 46
    assert manifest["models"][0]["subsection_heading"] == (
        "### 3.4 Model 1 (M01) — Cost-Down Learning Curve"
    )
    assert manifest["models"][0]["figure_number"] == 4
    assert manifest["figures"]["n_available"] == EXPECTED_FIGURES
    assert manifest["input_sha256"]["corpus/ideas.yaml"]
    assert manifest["input_sha256"]["evidence/active_inference_summary.json"]
    assert manifest["input_sha256"]["evidence/active_inference/M01.json"]

    check = check_paper(root=root, out_dir=out, skip_pdf=True)
    assert check["ok"], check["errors"]


def test_numbers_reflect_inputs_and_stage_failures(tmp_path: Path) -> None:
    root, _ = make_fixture(tmp_path, complete=True)
    summary_path = root / "evidence" / "summary.json"
    interop_path = root / "evidence" / "interop_results.json"
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    interop = json.loads(interop_path.read_text(encoding="utf-8"))

    summary["models"]["M01"]["gnn_valid"] = False
    summary["models"]["M01"]["executed"] = False
    summary["counts"]["gnn_valid"] = 45
    summary["counts"]["executed"] = 45
    interop["summary"]["mean_response_rate"] = 0.3333
    interop["summary"]["min_edge_response_rate"] = 0.1111
    interop["summary"]["max_edge_response_rate"] = 0.6666
    interop["chains"][0]["mean_response_rate"] = 0.3333
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    interop_path.write_text(json.dumps(interop, indent=2), encoding="utf-8")

    out = tmp_path / "changed-out"
    build_paper(root=root, out_dir=out, skip_pdf=True)
    md = (out / f"{PAPER_SLUG}.md").read_text(encoding="utf-8")
    flat = _flat(md)

    assert re.search(r"`gnn validate --strict` \(`gnn_valid`\)\s+45 / 46", flat)
    assert re.search(r"Rendered script execution \(`executed`\)\s+45 / 46", flat)
    assert "gnn_valid: M01" in flat and "executed: M01" in flat
    m01_section = _flat(_model_sections(md)[0])
    assert "valid/rendered/executed/simulated = no/yes/no/yes" in m01_section
    assert "0.333" in flat and "0.111" in flat and "0.667" in flat
    assert "0.412" not in flat and "0.789" not in flat
    abstract = _flat(md.split("## Abstract", 1)[1].split("## 1 Introduction", 1)[0])
    assert "45 passed strict GNN validation" in abstract
    assert "mean edge response rate 0.333" in abstract


def test_value_propagation_from_active_inference_inputs(tmp_path: Path) -> None:
    root, _ = make_fixture(tmp_path, complete=True)
    summary_path = root / "evidence" / "active_inference_summary.json"
    baseline_path = root / "evidence" / "baseline_v1_active_inference.json"
    m01_path = root / "evidence" / "active_inference" / "M01.json"

    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    baseline = json.loads(baseline_path.read_text(encoding="utf-8"))
    summary["counts"]["thresholds_passed"] = 44
    summary["counts"]["mean_chosen_info_gain"] = 0.4321
    baseline["counts"]["thresholds_passed"] = 5
    baseline["counts"]["mean_chosen_info_gain"] = 0.1234
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    baseline_path.write_text(json.dumps(baseline, indent=2), encoding="utf-8")
    m01 = json.loads(m01_path.read_text(encoding="utf-8"))
    m01["metrics"]["preference_gain"] = 0.777
    m01_path.write_text(json.dumps(m01, indent=2), encoding="utf-8")

    out = tmp_path / "ai-changed-out"
    build_paper(root=root, out_dir=out, skip_pdf=True)
    md = (out / f"{PAPER_SLUG}.md").read_text(encoding="utf-8")
    flat = _flat(md)
    abstract = _flat(md.split("## Abstract", 1)[1].split("## 1 Introduction", 1)[0])
    assert "from 5 to 44" in abstract
    assert "0.432" in abstract and "0.123" in abstract
    assert "5 / 46" in flat and "44 / 46" in flat
    m01_section = _flat(_model_sections(md)[0])
    assert "preference gain 0.777" in m01_section
    card = (out / "generated" / "models" / "M01.md").read_text(encoding="utf-8")
    assert "**Preference gain:** 0.777" in card


def test_incomplete_evidence_or_coverage_is_rejected(tmp_path: Path) -> None:
    root, _ = make_fixture(tmp_path, complete=True)
    summary_path = root / "evidence" / "summary.json"
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    del summary["models"]["M46"]
    summary["counts"]["models"] = 45
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    with pytest.raises(PaperInputError) as excinfo:
        build_paper(root=root, out_dir=tmp_path / "out1", skip_pdf=True)
    msg = str(excinfo.value)
    assert "evidence/summary.json" in msg and "M46" in msg

    root2, _ = make_fixture(tmp_path / "second", complete=True)
    interop_path = root2 / "evidence" / "interop_results.json"
    interop = json.loads(interop_path.read_text(encoding="utf-8"))
    interop["coverage"]["models_covered"] = [c for c in interop["coverage"]["models_covered"] if c != "M46"]
    interop["coverage"]["uncovered"] = ["M46"]
    interop["coverage"]["chains_covering_all"] = False
    interop_path.write_text(json.dumps(interop, indent=2), encoding="utf-8")
    with pytest.raises(PaperInputError) as excinfo2:
        build_paper(root=root2, out_dir=tmp_path / "out2", skip_pdf=True)
    msg2 = str(excinfo2.value)
    assert "evidence/interop_results.json" in msg2 and "M46" in msg2

    # --allow-partial still builds in this situation and marks the output as partial.
    report = build_paper(root=root2, out_dir=tmp_path / "partial2", allow_partial=True, skip_pdf=True)
    assert report["partial"] is True


def test_missing_active_inference_inputs_or_figures_are_rejected(tmp_path: Path) -> None:
    cases = [
        ("evidence/active_inference_summary.json", "evidence/active_inference_summary.json"),
        ("evidence/baseline_v1_active_inference.json", "evidence/baseline_v1_active_inference.json"),
        ("evidence/active_inference/M46.json", "evidence/active_inference/M46.json"),
        ("manuscript/figures/models/M46.png", "manuscript/figures/models/M46.png"),
        ("manuscript/figures/fig_corpus_map.png", "manuscript/figures/fig_corpus_map.png"),
    ]
    for idx, (rel, needle) in enumerate(cases):
        root, _ = make_fixture(tmp_path / f"case{idx}", complete=True)
        (root / rel).unlink()
        with pytest.raises(PaperInputError) as excinfo:
            build_paper(root=root, out_dir=tmp_path / f"out{idx}", skip_pdf=True)
        assert needle in str(excinfo.value), str(excinfo.value)[:400]

    # A section missing active_inference is incomplete.
    root, _ = make_fixture(tmp_path / "case-section", complete=True)
    sec_path = next((root / "ideas").glob("M05_*/section.yaml"))
    sec = yaml.safe_load(sec_path.read_text(encoding="utf-8"))
    del sec["active_inference"]
    sec_path.write_text(yaml.safe_dump(sec, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8")
    with pytest.raises(PaperInputError) as excinfo:
        build_paper(root=root, out_dir=tmp_path / "out-section", skip_pdf=True)
    msg = str(excinfo.value)
    assert "incomplete or missing" in msg and "M05" in msg and "active_inference" in msg


def test_check_mode_reports_missing_outputs_and_figures(tmp_path: Path) -> None:
    root, _ = make_fixture(tmp_path, complete=True)
    out = tmp_path / "check-out"
    before = check_paper(root=root, out_dir=out, skip_pdf=True)
    assert not before["ok"]
    assert any("missing or empty output" in e for e in before["errors"])
    build_paper(root=root, out_dir=out, skip_pdf=True)
    after = check_paper(root=root, out_dir=out, skip_pdf=True)
    assert after["ok"], after["errors"]
    md_path = out / f"{PAPER_SLUG}.md"
    md_path.unlink()
    broken = check_paper(root=root, out_dir=out, skip_pdf=True)
    assert not broken["ok"]

    # Rebuild, then remove an embedded figure from the output directory.
    build_paper(root=root, out_dir=out, skip_pdf=True)
    (out / "figures" / "models" / "M01.png").unlink()
    missing_fig = check_paper(root=root, out_dir=out, skip_pdf=True)
    assert not missing_fig["ok"]
    assert any("M01.png" in e for e in missing_fig["errors"])


def test_pdf_compilation_when_tools_available(tmp_path: Path) -> None:
    if not shutil.which("pandoc"):
        pytest.skip("pandoc is not installed")
    engine = next(
        (shutil.which(name) for name in ("tectonic", "xelatex", "pdflatex") if shutil.which(name)),
        None,
    )
    if engine is None:
        pytest.skip("no LaTeX PDF engine (tectonic, xelatex, pdflatex) is installed")
    root, _ = make_fixture(tmp_path, complete=True)
    out = tmp_path / "pdf-out"
    report = build_paper(root=root, out_dir=out, skip_pdf=False)
    pdf = out / f"{PAPER_SLUG}.pdf"
    assert pdf.exists(), report
    assert pdf.stat().st_size > 20_000
    raw = pdf.read_bytes()
    assert raw.startswith(b"%PDF-")
    if shutil.which("pdfimages"):
        listing = subprocess.run(
            ["pdfimages", "-list", str(pdf)], capture_output=True, text=True, check=True
        ).stdout
        image_rows = [ln for ln in listing.splitlines() if re.match(r"^\s*\d+\s+\d+\s+image", ln)]
        assert len(image_rows) >= EXPECTED_FIGURES, listing[:500]
    if shutil.which("pdfinfo"):
        info = subprocess.run(
            ["pdfinfo", str(pdf)], capture_output=True, text=True, check=True
        ).stdout
        pages = re.search(r"^Pages:\s+(\d+)", info, flags=re.M)
        assert pages and int(pages.group(1)) >= 46
    if shutil.which("pdftotext"):
        text = subprocess.run(
            ["pdftotext", str(pdf), "-"], capture_output=True, text=True, check=True
        ).stdout
        assert "Cost-Down Learning Curve" in text
        assert "Voice-to-Writing Thought Loop" in text
        assert "References" in text
        assert "TODO" not in text
        assert "Active inference evidence (v2)" in text


def test_repository_inputs_are_complete() -> None:
    data = collect_data(ROOT, allow_partial=False)
    assert data.incomplete_codes == []
    assert input_problems(data) == []
    assert len(data.sections) == 46
    assert "M01" in data.sections
    assert len(data.active_models) == 46
    assert len(data.figures_available) == EXPECTED_FIGURES
    assert isinstance(data.active_summary, dict)
    assert isinstance(data.baseline_summary, dict)
