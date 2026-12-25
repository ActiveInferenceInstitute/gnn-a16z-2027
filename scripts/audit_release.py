#!/usr/bin/env python3
"""Release acceptance audit for gnn-a16z-2027.

Checks the final, integrated repository artifacts against the project brief:
46 ideas in corpus, 46 complete sections + GNN models, 46 generated idea READMEs,
real evidence for all 46 models, full interoperability coverage, and an IMRAD paper
with all 46 numbered and named models.

This is intentionally independent of the pipeline that produces the artifacts.
Run with the project venv or the GNN venv:

    python scripts/audit_release.py
    python scripts/audit_release.py --json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import yaml  # noqa: E402


class Audit:
    def __init__(self) -> None:
        self.results: list[tuple[str, bool, str]] = []

    def check(self, name: str, ok: bool, detail: str = "") -> bool:
        self.results.append((name, bool(ok), detail))
        return bool(ok)

    def section(self, title: str) -> None:
        self.results.append((f"== {title} ==", True, ""))

    @property
    def ok(self) -> bool:
        return all(ok for name, ok, _ in self.results if not name.startswith("== "))

    def report(self) -> str:
        lines = []
        for name, ok, detail in self.results:
            if name.startswith("== "):
                lines.append(name)
            else:
                lines.append(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))
        fails = sum(1 for n, ok, _ in self.results if not n.startswith("== ") and not ok)
        lines.append("")
        lines.append(f"RELEASE AUDIT: {'PASS' if self.ok else 'FAIL'} ({fails} failing checks)")
        return "\n".join(lines)


def pdf_page_count(path: Path) -> int:
    """Count PDF pages using pdfinfo when available, with a raw regex fallback."""
    if shutil.which("pdfinfo"):
        proc = subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True, timeout=60)
        m = re.search(r"^Pages:\s+(\d+)\s*$", proc.stdout, flags=re.M)
        if m:
            return int(m.group(1))
    # Fallback for uncompressed page dictionaries.
    return len(re.findall(rb"/Type\s*/Page\b", path.read_bytes()))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    a = Audit()

    # ---- Corpus ----
    a.section("Corpus")
    corpus = yaml.safe_load((ROOT / "corpus" / "ideas.yaml").read_text(encoding="utf-8"))
    ideas = corpus["ideas"]
    a.check("corpus has 46 ideas", len(ideas) == 46, f"found {len(ideas)}")
    a.check(
        "publication order M01-M46",
        [x["code"] for x in ideas] == [f"M{i:02d}" for i in range(1, 47)],
    )
    a.check(
        "numbering 1..46",
        [x["number"] for x in ideas] == list(range(1, 47)),
    )
    a.check(
        "part counts 21 + 25",
        sum(1 for x in ideas if x["part"] == 1) == 21 and sum(1 for x in ideas if x["part"] == 2) == 25,
    )
    for field in ("code", "slug", "planned_model_name"):
        vals = [x[field] for x in ideas]
        a.check(f"unique {field}", len(vals) == len(set(vals)))
    manifest = json.loads((ROOT / "corpus" / "manifest.json").read_text(encoding="utf-8"))
    a.check("manifest total_ideas == 46", manifest.get("total_ideas") == 46)
    for src in manifest.get("sources", []):
        p = ROOT / src["raw_file"]
        ok = p.exists() and hashlib.sha256(p.read_bytes()).hexdigest() == src["raw_sha256"]
        a.check(f"raw sha256 matches {src['raw_file']}", ok)

    # ---- Ideas, sections, models ----
    a.section("Structured sections, GNN models, generated READMEs")
    ideas_dir = ROOT / "ideas"
    todo_hits: list[str] = []
    bad_models: list[str] = []
    missing_readmes: list[str] = []
    missing_active_inference: list[str] = []
    section_by_code: dict[str, dict] = {}
    for idea in ideas:
        code, slug = idea["code"], idea["slug"]
        d = ideas_dir / f"{code}_{slug}"
        sp, mp, rp = d / "section.yaml", d / "model.gnn.md", d / "README.md"
        if not (d.is_dir() and sp.exists() and mp.exists()):
            bad_models.append(f"{code} missing dir/section/model")
            continue
        try:
            sec = yaml.safe_load(sp.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            bad_models.append(f"{code} section parse error: {exc}")
            continue
        section_by_code[code] = sec
        if "TODO" in sp.read_text(encoding="utf-8") or "TODO" in mp.read_text(encoding="utf-8"):
            todo_hits.append(code)
        if not rp.exists():
            missing_readmes.append(code)
        ai = sec.get("active_inference")
        if not isinstance(ai, dict) or not all(
            isinstance(ai.get(k), str) and len(ai.get(k, "").strip()) >= 20
            for k in ("inference_problem", "epistemic_value", "pragmatic_value", "policy_reading")
        ):
            missing_active_inference.append(code)
        if sec.get("gnn_model", {}).get("name") != idea["planned_model_name"]:
            bad_models.append(f"{code} section model name mismatch")
        if "## ModelName" not in mp.read_text(encoding="utf-8"):
            bad_models.append(f"{code} GNN missing ModelName")
        elif idea["planned_model_name"] not in mp.read_text(encoding="utf-8"):
            bad_models.append(f"{code} GNN ModelName not found in file")
    a.check("46 idea dirs have section.yaml + model.gnn.md", len(section_by_code) == 46 and not bad_models, "; ".join(bad_models[:5]))
    a.check("no TODO markers in section.yaml/model.gnn.md", not todo_hits, ",".join(todo_hits[:10]))
    a.check("all 46 sections have the active_inference reading", not missing_active_inference, ",".join(missing_active_inference[:10]))
    a.check("46 generated idea README.md files", not missing_readmes, ",".join(missing_readmes[:10]))
    index_path = ideas_dir / "README.md"
    index_text = index_path.read_text(encoding="utf-8") if index_path.exists() else ""
    missing_index = [x["code"] for x in ideas if x["code"] not in index_text]
    missing_names = [x["planned_model_name"] for x in ideas if x["planned_model_name"] not in index_text]
    a.check("ideas/README.md exists", index_path.exists())
    a.check("ideas/README.md lists all 46 codes", not missing_index, ",".join(missing_index[:10]))
    a.check("ideas/README.md lists all 46 model names", not missing_names, ",".join(missing_names[:5]))
    unlinked_readmes = []
    for idea in ideas:
        code = idea["code"]
        rp = ideas_dir / f"{code}_{idea['slug']}" / "README.md"
        if rp.exists():
            txt = rp.read_text(encoding="utf-8")
            if f"figures/models/{code}.png" not in txt or "Active inference" not in txt:
                unlinked_readmes.append(code)
    a.check("each idea README embeds its figure and Active Inference reading", not unlinked_readmes, ",".join(unlinked_readmes[:10]))

    # ---- Evidence ----
    a.section("Standalone GNN evidence")
    val_path = ROOT / "evidence" / "validation.json"
    sum_path = ROOT / "evidence" / "summary.json"
    validation = json.loads(val_path.read_text(encoding="utf-8")) if val_path.exists() else {}
    summary = json.loads(sum_path.read_text(encoding="utf-8")) if sum_path.exists() else {}
    a.check("evidence/validation.json exists and ok", bool(validation.get("ok")), str(validation.get("counts")))
    a.check("validation.json selected/passed == 46", validation.get("counts", {}).get("passed") == 46 and validation.get("counts", {}).get("selected") == 46)
    a.check("validation.json ran GNN CLI", bool(validation.get("gnn_validation_ran")))
    v_models = validation.get("ideas", {})
    v_bad = [x["code"] for x in ideas if not v_models.get(x["code"], {}).get("ok")]
    a.check("all 46 ideas pass validation report", not v_bad, ",".join(v_bad[:10]))
    counts = summary.get("counts", {})
    a.check("evidence/summary.json exists", sum_path.exists())
    for k in ("models", "gnn_valid", "rendered", "executed", "simulated"):
        a.check(f"summary.counts.{k} == 46", counts.get(k) == 46, f"got {counts.get(k)}")
    s_models = summary.get("models", {})
    s_bad: list[str] = []
    for idea in ideas:
        code = idea["code"]
        m = s_models.get(code)
        if not m:
            s_bad.append(f"{code} missing")
            continue
        required_true = ("gnn_valid", "rendered", "executed", "simulation_success", "all_beliefs_valid")
        if not all(m.get(k) is True for k in required_true):
            s_bad.append(f"{code} flags")
            continue
        if (m.get("parsed_num_states"), m.get("parsed_num_observations"), m.get("parsed_num_actions")) != (3, 3, 3):
            s_bad.append(f"{code} dims")
        if m.get("num_timesteps") != section_by_code.get(code, {}).get("gnn_model", {}).get("horizon"):
            s_bad.append(f"{code} horizon")
        if len(m.get("action_counts", [])) != 3 or sum(m.get("action_counts", [])) != m.get("num_timesteps"):
            s_bad.append(f"{code} action histogram")
        if not isinstance(m.get("mean_variational_free_energy"), (int, float)) or not isinstance(m.get("mean_neg_efe"), (int, float)):
            s_bad.append(f"{code} free energy")
    a.check("all 46 model evidence summaries valid", not s_bad, "; ".join(s_bad[:8]))
    per_model_missing = []
    for idea in ideas:
        code = idea["code"]
        d = ROOT / "evidence" / "models" / code
        for fn in ("gnn_validation.json", "extracted.json", "render.json", "rendered_pymdp.py", "simulation.json", "summary.json"):
            if not (d / fn).exists():
                per_model_missing.append(f"{code}/{fn}")
    a.check("per-model evidence files present (6 each)", not per_model_missing, ",".join(per_model_missing[:8]))
    a.check("evidence/report.md exists", (ROOT / "evidence" / "report.md").exists())

    # ---- Active Inference refinement analysis ----
    a.section("Active Inference analysis (v1 baseline → v2 refined)")
    ai_path = ROOT / "evidence" / "active_inference_summary.json"
    base_path = ROOT / "evidence" / "baseline_v1_active_inference.json"
    ai = json.loads(ai_path.read_text(encoding="utf-8")) if ai_path.exists() else {}
    base = json.loads(base_path.read_text(encoding="utf-8")) if base_path.exists() else {}
    a.check("evidence/active_inference_summary.json exists (v2_refined)", ai.get("label") == "v2_refined", str(ai.get("label")))
    a.check("evidence/baseline_v1_active_inference.json exists (v1_baseline)", base.get("label") == "v1_baseline", str(base.get("label")))
    ai_counts = ai.get("counts", {})
    base_counts = base.get("counts", {})
    a.check("active inference summary has 46 models and 46/46 gates passed", ai_counts.get("models") == 46 and ai_counts.get("thresholds_passed") == 46, str({k: ai_counts.get(k) for k in ("models", "thresholds_passed", "distinct_actions_1", "distinct_actions_2", "distinct_actions_3")}))
    a.check("zero single-action models in v2", ai_counts.get("distinct_actions_1") == 0, f"baseline single-action={base_counts.get('distinct_actions_1')}")
    a.check("baseline has 46 models and fewer gates passed than v2", base_counts.get("models") == 46 and isinstance(base_counts.get("thresholds_passed"), int) and base_counts.get("thresholds_passed", 0) < ai_counts.get("thresholds_passed", 0), f"{base_counts.get('thresholds_passed')} → {ai_counts.get('thresholds_passed')}")
    a.check("v2 EFE recomputation error <= 0.01", isinstance(ai_counts.get("max_efe_recomputation_error"), (int, float)) and ai_counts.get("max_efe_recomputation_error", 99) <= 0.01, str(ai_counts.get("max_efe_recomputation_error")))
    ai_models = ai.get("models", {})
    ai_bad = [x["code"] for x in ideas if not (ai_models.get(x["code"], {}).get("thresholds_passed") is True and isinstance(ai_models.get(x["code"], {}).get("distinct_actions"), int) and ai_models[x["code"]]["distinct_actions"] >= 2)]
    a.check("all 46 models pass active inference gates in summary", not ai_bad, ",".join(ai_bad[:10]))
    per_ai_missing = [x["code"] for x in ideas if not (ROOT / "evidence" / "active_inference" / f"{x['code']}.json").exists()]
    a.check("46 per-model active inference JSON files exist", not per_ai_missing, ",".join(per_ai_missing[:10]))
    a.check("docs/active_inference_metrics.md and docs/v2_active_inference_refinement.md exist", (ROOT / "docs" / "active_inference_metrics.md").exists() and (ROOT / "docs" / "v2_active_inference_refinement.md").exists())

    # ---- Visualizations ----
    a.section("Visualizations")
    fig_root = ROOT / "manuscript" / "figures"
    model_figs = [fig_root / "models" / f"{x['code']}.png" for x in ideas]
    summary_figs = [fig_root / n for n in ("fig_corpus_map.png", "fig_active_inference_dashboard.png", "fig_interop_chains.png")]
    bad_figs = [p.name for p in model_figs + summary_figs if not (p.exists() and p.stat().st_size > 20_000 and p.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n")]
    a.check("46 per-model PNGs + 3 summary PNGs exist, valid signature, non-trivial size", not bad_figs, ",".join(bad_figs[:8]))
    a.check("docs/visualization.md and scripts/build_visualizations.py exist", (ROOT / "docs" / "visualization.md").exists() and (ROOT / "scripts" / "build_visualizations.py").exists())

    # ---- Interop ----
    a.section("Interoperability")
    interop_path = ROOT / "evidence" / "interop_results.json"
    interop = json.loads(interop_path.read_text(encoding="utf-8")) if interop_path.exists() else {}
    a.check("evidence/interop_results.json exists", interop_path.exists())
    cov = interop.get("coverage", {})
    all_codes = {x["code"] for x in ideas}
    covered = set(cov.get("models_covered", []))
    a.check("interop covers all 46 models", covered == all_codes and not cov.get("uncovered"), f"covered={len(covered)}")
    chains = interop.get("chains", [])
    sections = [c for c in chains if c.get("kind") == "section_loop"]
    spanning = [c for c in chains if c.get("kind") == "spanning_loop"]
    a.check("at least 6 section_loop chains covering all 46", len(sections) >= 6 and set().union(*[set(c.get("sequence", [])) for c in sections]) == all_codes if sections else False, f"{len(sections)} section loops")
    a.check("at least 3 spanning_loop chains", len(spanning) >= 3, f"{len(spanning)} spanning loops")
    bad_chains = []
    for c in chains:
        if not c.get("edges"):
            bad_chains.append(f"{c.get('id')} no edges")
        for e in c.get("edges", []):
            if e.get("from") not in all_codes or e.get("to") not in all_codes:
                bad_chains.append(f"{c.get('id')} bad edge")
            if e.get("mapping") not in ([0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]):
                bad_chains.append(f"{c.get('id')} mapping {e.get('mapping')}")
        if not isinstance(c.get("mean_response_rate"), (int, float)):
            bad_chains.append(f"{c.get('id')} rate")
    a.check("all interop chains structurally valid with numeric response rates", not bad_chains, "; ".join(bad_chains[:6]))
    a.check("interop/chains.yaml exists", (ROOT / "interop" / "chains.yaml").exists())
    a.check("docs/interoperability.md exists", (ROOT / "docs" / "interoperability.md").exists())

    # ---- Paper ----
    a.section("IMRAD paper")
    ms = ROOT / "manuscript"
    md_p, tex_p, pdf_p, html_p = (
        ms / "gnn-a16z-2027.md",
        ms / "gnn-a16z-2027.tex",
        ms / "gnn-a16z-2027.pdf",
        ms / "gnn-a16z-2027.html",
    )
    md = md_p.read_text(encoding="utf-8") if md_p.exists() else ""
    a.check("manuscript/gnn-a16z-2027.md exists", md_p.exists(), f"{len(md.split())} words")
    headings = [ln for ln in md.splitlines() if ln.startswith("#")]
    # IMRAD sections (case-insensitive heading match).
    for label, pat in (
        ("Introduction", r"^#+\s+(?:\d+\.?\s+)?Introduction\b"),
        ("Methods", r"^#+\s+(?:\d+\.?\s+)?Methods\b"),
        ("Results", r"^#+\s+(?:\d+\.?\s+)?Results\b"),
        ("Discussion", r"^#+\s+(?:\d+\.?\s+)?Discussion\b"),
    ):
        a.check(f"IMRAD section present: {label}", any(re.search(pat, h, flags=re.I | re.M) for h in headings))
    missing_models = []
    for idea in ideas:
        code, name = idea["code"], idea["planned_model_name"]
        # Require a heading that contains code AND exact model name.
        if not any(code in h and name in h for h in headings):
            missing_models.append(f"{code} {name}")
    a.check("all 46 numbered/named models have headings in paper", not missing_models, "; ".join(missing_models[:6]))
    a.check("paper mentions all 46 codes", all(x["code"] in md for x in ideas))
    missing_fig_refs = [f"models/{x['code']}.png" for x in ideas if f"models/{x['code']}.png" not in md]
    a.check("paper embeds/references all 46 per-model figures", not missing_fig_refs, ",".join(missing_fig_refs[:8]))
    missing_summary_refs = [n for n in ("fig_corpus_map.png", "fig_active_inference_dashboard.png", "fig_interop_chains.png") if n not in md]
    a.check("paper references all 3 summary figures", not missing_summary_refs, ",".join(missing_summary_refs))
    a.check("paper has no TODO/placeholder markers", not re.search(r"\bTODO\b|\{\{[^}]+\}\}", md))
    a.check("manuscript/gnn-a16z-2027.tex exists", tex_p.exists() and tex_p.stat().st_size > 10_000, f"{tex_p.stat().st_size if tex_p.exists() else 0} bytes")
    html_text = html_p.read_text(encoding="utf-8", errors="ignore") if html_p.exists() else ""
    html_fig_hits = html_text.count("figures/models/") + html_text.count("data:image/png;base64")
    a.check("HTML references/embeds the model figures", html_fig_hits >= 46, f"{html_fig_hits} figure hits")
    if pdf_p.exists():
        pdf_bytes = pdf_p.read_bytes()
        pages = pdf_page_count(pdf_p)
        a.check("manuscript/gnn-a16z-2027.pdf exists and has >= 80 pages", len(pdf_bytes) > 500_000 and pages >= 80, f"{len(pdf_bytes)} bytes, {pages} pages")
        if shutil.which("pdfimages"):
            proc = subprocess.run(["pdfimages", "-list", str(pdf_p)], capture_output=True, text=True, timeout=120)
            img_lines = [ln for ln in proc.stdout.splitlines()[2:] if ln.strip()]
            a.check("PDF embeds at least 49 images (46 model + 3 summary figures)", len(img_lines) >= 49, f"{len(img_lines)} image objects")
    else:
        a.check("manuscript/gnn-a16z-2027.pdf exists and has >= 80 pages", False, "missing")
    a.check("manuscript/gnn-a16z-2027.html exists", html_p.exists() and html_p.stat().st_size > 20_000, f"{html_p.stat().st_size if html_p.exists() else 0} bytes")

    # ---- Docs / CI / tests presence ----
    a.section("Repository completeness")
    for rel in (
        "docs/README.md",
        "docs/architecture.md",
        "docs/model_authoring.md",
        "docs/claims_and_limits.md",
        "docs/verification.md",
        "docs/corpus_audit.md",
        "docs/interoperability.md",
        "docs/visualization.md",
        "docs/active_inference_metrics.md",
        "docs/v2_active_inference_refinement.md",
        "evidence/README.md",
        "interop/README.md",
        ".github/workflows/ci.yml",
        "scripts/score_active_inference.py",
        "scripts/analyze_active_inference.py",
        "scripts/build_visualizations.py",
        "tests/test_corpus.py",
        "tests/test_interop.py",
        "tests/test_evidence.py",
        "tests/test_paper.py",
        "tests/test_catalog.py",
        "tests/test_active_inference.py",
        "tests/test_active_analysis.py",
        "tests/test_visualize.py",
    ):
        a.check(f"{rel} exists", (ROOT / rel).exists())

    if args.json:
        print(
            json.dumps(
                {
                    "ok": a.ok,
                    "checks": [{"name": n, "ok": ok, "detail": d} for n, ok, d in a.results if not n.startswith("== ")],
                },
                indent=2,
            )
        )
    else:
        print(a.report())
    return 0 if a.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
