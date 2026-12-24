# gnn-a16z-2027

**Forty-six a16z Big Ideas 2027, expressed as forty-six standalone and interoperable
Generalized Notation Notation models, with an IMRAD research paper.**

This project reads every named contribution in Andreessen Horowitz's *Big Ideas 2027:
Part 1* (21 ideas) and *Part 2* (25 ideas), freezes the source corpus, and turns each
idea or request into:

1. a structured, machine-readable **section** (`ideas/Mxx_<slug>/section.yaml`) with
   attribution, thesis, mechanism, model card, interoperability ports, evaluation
   signals, and limits; and
2. a standalone **GNN model** (`ideas/Mxx_<slug>/model.gnn.md`) written in canonical
   GNN v1 syntax as a 3×3×3 categorical POMDP.

The same 46 models are composed into explicit cross-model interoperability chains,
run through the live GNN pipeline, and reported in an IMRAD paper.

> **Epistemic status.** The GNN models are coarse, illustrative formalizations of each
> essay's decision structure. They are not empirical forecasts, tests of the theses,
> or fitted models. Validation, rendering, execution, and interoperability numbers
> come only from reproducible runs tracked under `evidence/`. See
> [`docs/claims_and_limits.md`](docs/claims_and_limits.md).

## Start here

| What | Where |
| --- | --- |
| **IMRAD paper (PDF)** | [`manuscript/gnn-a16z-2027.pdf`](manuscript/gnn-a16z-2027.pdf) · [Markdown](manuscript/gnn-a16z-2027.md) · [HTML](manuscript/gnn-a16z-2027.html) · [LaTeX](manuscript/gnn-a16z-2027.tex) |
| **All 46 ideas catalog** | [`ideas/README.md`](ideas/README.md) |
| **Evidence report** | [`evidence/report.md`](evidence/report.md) · [`evidence/summary.json`](evidence/summary.json) · [`evidence/validation.json`](evidence/validation.json) |
| **Interoperability** | [`docs/interoperability.md`](docs/interoperability.md) · [`interop/chains.yaml`](interop/chains.yaml) · [`evidence/interop_results.json`](evidence/interop_results.json) |
| **Independent corpus audit** | [`docs/corpus_audit.md`](docs/corpus_audit.md) — PASS, 46/46 bodies match the source |
| **Documentation index** | [`docs/README.md`](docs/README.md) |

## Results at a glance

These are the actual recorded outcomes from the runs committed in this repository.

| Check | Result |
| --- | --- |
| Corpus | 46 contributions (21 Part 1 + 25 Part 2), 6 section groups, 6 explicit calls to builders (M17, M29, M30, M31, M32, M41) |
| Structured sections | 46/46 complete and schema-valid; 46 generated idea READMEs |
| GNN strict validation | **46/46** pass `gnn validate --strict` (GNN 2026.12.16, commit `e218900b5a99`; 12 variables, 11 connections each) |
| Triple Play execution | **46/46** extracted to 3×3×3 canonical POMDP, rendered to PyMDP, executed and simulated (PyMDP 1.0.5); all belief trajectories valid |
| Standalone rollout behavior | 30/46 models used one action across all timesteps, 16/46 used two, 0/46 used all three; horizons 8–20 (median 12). Mean VFE 0.654–1.219; mean PyMDP neg-EFE 0.336–1.588. Descriptive only, not thesis tests. |
| Interoperability | **11 chains** (6 section loops + 5 cross-domain spanning loops), 63 typed edges, **46/46 models covered**; mean edge response rate **0.0805** (min edge 0.0052, max edge 0.2135; 8 seeds × 24 steps = 192 observations per edge) |
| Paper | IMRAD, 46 numbered and named model subsections, 46 generated model cards, 52-page PDF, ~20,100 words |
| Audit and tests | Corpus audit PASS; release audit PASS; `pytest` 95 passed, 1 skipped (with `GNN_HOME` set); `ruff` clean |

The standalone action histograms show preference-consistent action bias under the
illustrative priors and PyMDP's horizon-1 policy selection, not rich policy
exploration. Interoperability response rates are modest and demonstrate that the
typed coupling protocol transmits and changes behavior; they are not effect sizes or
economic evidence.

## Sources

| Part | URL | Ideas | Section groups |
| --- | --- | ---: | --- |
| Part 1 | <https://www.a16z.news/p/big-ideas-2027-part-1> | 21 | Intelligence Gets Physical; The Company That Learns; Life, Reengineered |
| Part 2 | <https://a16z.com/newsletter/big-ideas-2027-part-2/> | 25 | Trust Under Fire; The New Founder Class; What We Buy, Watch, and Play |
| **Total** | | **46** | |

The raw source pages, clean archives, and extracted paragraph-level corpus are in
`corpus/`. Source text remains the work of the named a16z contributors (see `NOTICE`).

## Repository map

| Path | What is here |
| --- | --- |
| `corpus/` | Archived sources, `ideas.yaml` (46 ideas), manifest, clean markdown. |
| `schema/section.schema.json` | JSON Schema for each structured section. |
| `ideas/Mxx_<slug>/` | `model.gnn.md`, `section.yaml`, generated `README.md` (46 of each). |
| `templates/model_3x3.gnn.md` | Canonical GNN 3×3×3 model template. |
| `docs/` | Authoring, architecture, interoperability, verification, claims/limits, corpus audit. |
| `src/gnn_a16z_2027/` | Validation, evidence collection, interoperability runtime, catalog and paper builders. |
| `scripts/` | Thin CLI entry points and `audit_release.py`. |
| `interop/` | Interoperability chains and design notes. |
| `evidence/` | GNN validation, extraction, rendering, PyMDP execution, and interop evidence. |
| `manuscript/` | IMRAD paper source, narrative, LaTeX, PDF, HTML, and per-model cards. |
| `tests/` | 96 tests (95 pass, 1 conditional skip with `GNN_HOME`) covering corpus, sections, models, interop, evidence, catalog, and paper. |

## Reproduce

```sh
# 1. Point at a checkout of the live GNN repository (its .venv must be installed).
export GNN_HOME=/path/to/Generalized_Notation_Notation
PY="$GNN_HOME/.venv/bin/python"

# 2. Validate every structured section and GNN model with the live GNN pipeline.
"$PY" scripts/validate_repo.py --gnn --verbose

# 3. Collect real GNN evidence (validate, extract, render PyMDP, seeded rollout).
"$PY" scripts/collect_evidence.py --workers 3

# 4. Re-run the interoperability chains (deterministic given the recorded chains).
"$PY" scripts/run_interop.py

# 5. Check generated idea READMEs and rebuild the IMRAD paper (pandoc + tectonic).
"$PY" scripts/build_repo.py --check
"$PY" scripts/build_paper.py

# 6. Independent release audit over the final artifacts.
uv run python scripts/audit_release.py
```

For the repository's own development environment:

```sh
uv sync --extra dev
uv run pytest
uv run ruff check src scripts tests
```

Equivalently, run the complete Python suites with the GNN interpreter when GNN is
available:

```sh
GNN_HOME="$GNN_HOME" "$PY" -m pytest
```

## Model family at a glance

Every model uses the same GNN v1 section inventory (`GNNSection`, `GNNVersionAndFlags`,
`ModelName`, `ModelAnnotation`, `StateSpaceBlock`, `Connections`,
`InitialParameterization`, `Equations`, `Time`, `ActInfOntologyAnnotation`,
`ModelParameters`, `Footer`, `Signature`) and the same ontology vocabulary. Fixing
three hidden states, three observations, and three actions gives a controlled family
in which domain semantics vary while the interface is shared:

- **Standalone:** each `model.gnn.md` validates with `gnn validate --strict`, extracts
  to a canonical POMDP, renders to PyMDP, and runs a seeded rollout.
- **Interoperable:** each model exposes its action vector as a typed decision signal
  and consumes upstream signals as observations. `interop/chains.yaml` wires models
  into six section loops plus five cross-domain spanning loops; the interop runtime
  drives coupled belief-update and action-selection loops and compares them with
  autonomous baselines.

## License

Code and GNN model specifications: Apache-2.0 (`LICENSE`). Prose and documentation:
CC BY 4.0. Archived a16z source texts remain the property of their authors and
publisher and are included only as cited research input (`NOTICE`). This project is
not affiliated with or endorsed by Andreessen Horowitz.
