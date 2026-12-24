## Data and Code Availability

All artifacts generated or analyzed in this study are in the `gnn-a16z-2027` repository.

- **Source corpus.** `corpus/sources/raw/` holds the archived raw HTML snapshots of the two a16z *Big Ideas 2027* posts; `corpus/ideas.yaml` (and its JSON mirror), `corpus/manifest.json`, and the clean markdown files under `corpus/sources/` hold the deterministic extraction, section groups, frozen plan, provenance metadata, and SHA-256 digests. The archived essay text remains the property of the named a16z contributors and publisher and is included only as cited research input; see `NOTICE`.
- **Structured sections and GNN models.** `ideas/M01_<slug>/` through `ideas/M46_<slug>/` each contain `section.yaml` (validated against `schema/section.schema.json`) and `model.gnn.md` (canonical GNN v1, 3×3×3 categorical POMDP). `templates/model_3x3.gnn.md` and `docs/model_authoring.md` document the authoring contract.
- **Code and protocols.** Library code lives under `src/gnn_a16z_2027/` and command-line entry points under `scripts/` (`extract_corpus.py`, `validate_repo.py`, `collect_evidence.py`, `run_interop.py`, and `build_paper.py`, together with the repository's other integration scripts). The paper builder is `src/gnn_a16z_2027/paper.py` with the thin wrapper `scripts/build_paper.py`; narrative sources, `references.bib`, the LaTeX preamble, and the HTML stylesheet live under `manuscript/`.
- **Evidence and interoperability results.** `evidence/summary.json` (schema version 1.0), `evidence/validation.json`, the per-model evidence directories under `evidence/models/`, and `evidence/interop_results.json` record the GNN validation, extraction, rendering, PyMDP rollout, and interoperability outputs. Every number reported in Sections 3.2, 3.3, and the model subsections is read from those files by the paper builder.
- **Generated manuscript and model cards.** The build writes `manuscript/gnn-a16z-2027.md`, `manuscript/gnn-a16z-2027.tex`, `manuscript/gnn-a16z-2027.html`, and `manuscript/gnn-a16z-2027.pdf`, along with per-model Markdown cards and a deterministic manifest under `manuscript/generated/`.

The external GNN checkout and its Python environment are required for validation, rendering, and rollout and are not vendored here. Software provenance is recorded in the evidence summary: {{software_versions}} The GNN project is described in [@gnn2023; @gnn_software]; PyMDP is described in [@heins2022].

To reproduce the pipeline from a checkout with `GNN_HOME` pointing at a Generalized Notation Notation repository whose `.venv` is installed:

```sh
export GNN_HOME=/path/to/Generalized_Notation_Notation
PY="$GNN_HOME/.venv/bin/python"
"$PY" scripts/validate_repo.py --gnn --verbose
"$PY" scripts/collect_evidence.py --out-dir evidence --verbose
"$PY" scripts/run_interop.py
"$PY" scripts/build_paper.py
```

The default `scripts/build_paper.py` build requires all {{n_models}} complete sections, `evidence/summary.json`, and `evidence/interop_results.json`; it exits nonzero and lists missing inputs otherwise. `scripts/build_paper.py --allow-partial --out-dir <dir>` is a development path that marks its outputs as partial and must not be used for the final manuscript. `scripts/build_paper.py --check` verifies that inputs are complete and that existing outputs contain every expected model heading without unresolved placeholders.

**Licensing.** Code and GNN model specifications are released under Apache-2.0 (`LICENSE`); prose and documentation are released under CC BY 4.0; archived a16z source texts remain the property of their authors and publisher (see `NOTICE`).
