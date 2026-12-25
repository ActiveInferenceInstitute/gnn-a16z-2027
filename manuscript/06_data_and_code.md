## Data and Code Availability

All artifacts generated or analyzed in this study are in the `gnn-a16z-2027` repository.

- **Source corpus.** `corpus/sources/raw/` holds the archived raw HTML snapshots of the two a16z *Big Ideas 2027* posts; `corpus/ideas.yaml` (and its JSON mirror), `corpus/manifest.json`, and the clean markdown files under `corpus/sources/` hold the deterministic extraction, section groups, frozen plan, provenance metadata, and SHA-256 digests. The archived essay text remains the property of the named a16z contributors and publisher and is included only as cited research input; see `NOTICE`.
- **Structured sections and GNN models.** `ideas/M01_<slug>/` through `ideas/M46_<slug>/` each contain `section.yaml` (validated against `schema/section.schema.json`, including the required `active_inference` reading) and `model.gnn.md` (canonical GNN v1, 3×3×3 categorical POMDP, v2-refined illustrative matrices). `templates/model_3x3.gnn.md` and `docs/model_authoring.md` document the authoring contract; `docs/v2_active_inference_refinement.md` documents the v2 refinement protocol.
- **Code and protocols.** Library code lives under `src/gnn_a16z_2027/` and command-line entry points under `scripts/`: `extract_corpus.py`, `validate_repo.py`, `collect_evidence.py`, `score_active_inference.py` (fast in-process GNN-parser/PyMDP design scorer), `analyze_active_inference.py` (per-model and summary diagnostic analysis), `run_interop.py`, `build_visualizations.py` (deterministic figure rendering), `build_repo.py` (catalog and model README consistency checks and generation), and `build_paper.py`, together with the repository's other integration scripts. The paper builder is `src/gnn_a16z_2027/paper.py` with the thin wrapper `scripts/build_paper.py`; narrative sources, `references.bib`, the LaTeX preamble, and the HTML stylesheet live under `manuscript/`.
- **Evidence and interoperability results.** `evidence/summary.json` (schema version 1.0), `evidence/validation.json`, the per-model evidence directories under `evidence/models/`, `evidence/interop_results.json`, `evidence/active_inference_summary.json` (v2 refined diagnostics), `evidence/baseline_v1_active_inference.json` (frozen v1 baseline), and the 46 per-model files under `evidence/active_inference/Mxx.json` record the GNN validation, extraction, rendering, PyMDP rollout, interoperability, and Active Inference diagnostic outputs. Every number reported in Sections 3.2, 3.3, and the model subsections is read from those files by the paper builder. The analysis definitions and schemas are documented in `docs/active_inference_metrics.md`.
- **Figures.** `manuscript/figures/` holds the {{n_figures}} committed evidence-grounded figures: `fig_corpus_map.png`, `fig_active_inference_dashboard.png`, `fig_interop_chains.png`, and `models/M01.png` through `models/M46.png`. They are deterministic outputs of `scripts/build_visualizations.py`, documented in `docs/visualization.md`; the manuscript embeds all of them, and the self-contained HTML embeds the image data while the Markdown and TeX reference the relative `figures/` paths.
- **Generated manuscript and model cards.** The build writes `manuscript/gnn-a16z-2027.md`, `manuscript/gnn-a16z-2027.tex`, `manuscript/gnn-a16z-2027.html`, and `manuscript/gnn-a16z-2027.pdf`, along with per-model Markdown cards (including the Active Inference reading, v2 diagnostics with the v1 baseline comparison, and relative figure links) and a deterministic manifest under `manuscript/generated/`.

The external GNN checkout and its Python environment are required for validation, rendering, and rollout and are not vendored here. Software provenance is recorded in the evidence summary: {{software_versions}} The GNN project is described in the GNN literature [@gnn2023; @gnn_software]; PyMDP is described in [@heins2022].

To reproduce the pipeline from a checkout with `GNN_HOME` pointing at a Generalized Notation Notation repository whose `.venv` is installed:

```sh
export GNN_HOME=/path/to/Generalized_Notation_Notation
PY="$GNN_HOME/.venv/bin/python"
"$PY" scripts/validate_repo.py --gnn --verbose
"$PY" scripts/collect_evidence.py --out-dir evidence --verbose
"$PY" scripts/analyze_active_inference.py --label v2_refined --verbose
"$PY" scripts/run_interop.py
"$PY" scripts/build_visualizations.py --verbose
"$PY" scripts/build_visualizations.py --check
"$PY" scripts/build_repo.py --check
"$PY" scripts/build_paper.py
```

The baseline comparison file `evidence/baseline_v1_active_inference.json` is captured from the frozen v1 evidence (`scripts/analyze_active_inference.py --label v1_baseline --summary-out evidence/baseline_v1_active_inference.json` without overwriting the per-model v2 files) and is kept unchanged when v2 evidence is re-analyzed. The default `scripts/build_paper.py` build requires all {{n_models}} complete sections (including `active_inference`), `evidence/summary.json`, `evidence/interop_results.json`, `evidence/active_inference_summary.json`, `evidence/baseline_v1_active_inference.json`, all {{n_models}} files under `evidence/active_inference/`, and all {{n_figures}} figures under `manuscript/figures/`; it exits nonzero and lists missing inputs otherwise. `scripts/build_paper.py --allow-partial --out-dir <dir>` is a development path that marks its outputs as partial and must not be used for the final manuscript. `scripts/build_paper.py --check` verifies that inputs are complete and that existing outputs contain every expected model heading, summary reference, and embedded figure reference without unresolved placeholders.

**Scholarly limits and citation audit.** Availability is not validation: the repository makes the construction inspectable and re-executable, but the models remain illustrative formalizations and the evidence remains evidence about the artifact system. Narrative sources use Pandoc citation keys resolved against `manuscript/references.bib`; the bibliographic audit for this version—DOI verification, entries added, and the claims each source supports—is recorded in `docs/scholarship_notes.md`. Archived a16z text is included only as cited research input and is not relicensed.

**Licensing.** Code and GNN model specifications are released under Apache-2.0 (`LICENSE`); prose and documentation are released under CC BY 4.0; archived a16z source texts remain the property of their authors and publisher (see `NOTICE`).
