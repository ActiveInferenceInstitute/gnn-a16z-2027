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
   GNN v1 syntax as a 3x3x3 categorical POMDP.

The same 46 models are composed into explicit cross-model interoperability chains,
validated and executed through the live GNN pipeline, and reported in an IMRAD paper
(`manuscript/gnn-a16z-2027.pdf`).

> **Epistemic status.** The GNN models are coarse, illustrative formalizations of each
> essay's decision structure. They are not empirical forecasts, tests of the theses,
> or fitted models. All validation, execution, and interoperability numbers in the
> paper come from reproducible runs tracked under `evidence/`.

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
| `templates/model_3x3.gnn.md` | Canonical GNN 3x3x3 model template. |
| `docs/` | Authoring guide, architecture, interoperability, verification, claims and limits. |
| `src/gnn_a16z_2027/` | Validation, evidence collection, interoperability runtime, paper builder. |
| `scripts/` | Thin CLI entry points. |
| `interop/` | Interoperability chains, bundle files and results. |
| `evidence/` | GNN validation, extraction, PyMDP execution and interop evidence. |
| `manuscript/` | IMRAD paper source, LaTeX, PDF, and offline HTML. |
| `tests/` | Unit and integration tests for corpus, sections, models, interop, and paper. |

## Quick start

```sh
# 1. Point at a checkout of the live GNN repository (its .venv must be installed).
export GNN_HOME=/path/to/Generalized_Notation_Notation
PY="$GNN_HOME/.venv/bin/python"

# 2. Validate every structured section and every GNN model with GNN validate --strict.
"$PY" scripts/validate_repo.py --gnn --verbose

# 3. Collect real GNN evidence (validate, extract, render, PyMDP rollout).
"$PY" scripts/collect_evidence.py

# 4. Run the interoperability chains.
"$PY" scripts/run_interop.py

# 5. Rebuild the generated READMEs, site index, and IMRAD paper.
"$PY" scripts/build_repo.py
"$PY" scripts/build_paper.py
```

If a project virtualenv is preferred for the repository's own tests:

```sh
uv sync --extra dev
uv run pytest
uv run ruff check src scripts tests
```

## Model family at a glance

Every model uses the same GNN v1 section inventory (`GNNSection`, `GNNVersionAndFlags`,
`ModelName`, `ModelAnnotation`, `StateSpaceBlock`, `Connections`,
`InitialParameterization`, `Equations`, `Time`, `ActInfOntologyAnnotation`,
`ModelParameters`, `Footer`, `Signature`) and the same `ActInfOntologyAnnotation`
vocabulary. Fixing three hidden states, three observations, and three actions gives a
controlled family in which domain semantics vary while the interface is shared:

- **Standalone:** each `model.gnn.md` validates with `gnn validate --strict`, extracts
  to a canonical POMDP, renders to PyMDP, and runs a seeded rollout.
- **Interoperable:** each model exposes its action vector as a typed decision signal
  and consumes upstream signals as observations. `interop/chains.yaml` wires models
  into cross-domain chains; the interop runtime drives coupled belief-update and
  action-selection loops and compares them with autonomous baselines.

## License

Code and GNN model specifications: Apache-2.0 (`LICENSE`). Prose and documentation:
CC BY 4.0. Archived a16z source texts remain the property of their authors and
publisher and are included only as cited research input (`NOTICE`).
