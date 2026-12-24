# AGENTS.md — gnn-a16z-2027

This repository turns all **46** contributions in a16z's *Big Ideas 2027* Parts 1
and 2 into a modular corpus of standalone, interoperable **Generalized Notation
Notation (GNN)** models and an IMRAD research paper.

## Ground rules

- **One directory per idea:** `ideas/Mxx_<slug>/` holds `model.gnn.md` and
  `section.yaml`. Never change the frozen numbering, slugs, model names, or source
  metadata in `corpus/ideas.yaml`.
- **Read the live GNN spec before authoring models.** The GNN source of truth is
  `ActiveInferenceInstitute/Generalized_Notation_Notation`; set `GNN_HOME` to a
  checkout and use its `.venv/bin/gnn` and `.venv/bin/python`.
- **All models are 3x3x3 categorical POMDPs** with canonical GNN v1 sections and
  the `action_next_state_previous_state` B convention declared in the file. Follow
  `templates/model_3x3.gnn.md` and `docs/model_authoring.md`.
- **No fabricated evidence.** Matrix values are explicit illustrative priors.
  Validation, execution and interoperability numbers come only from real runs and
  belong under `evidence/`. Do not describe a model as an empirical forecast.
- **Verify, do not assume.** Every model must pass
  `gnn validate ... --strict` and `scripts/validate_repo.py --codes ... --gnn`.
- **Scoped edits.** Batch authors only touch their assigned `ideas/Mxx_*`
  directories. Integration authors touch only their assigned lane. Do not edit
  another writer's files concurrently.

## Layout

| Path | Purpose |
| --- | --- |
| `corpus/` | Archived source HTML, extracted `ideas.yaml`, manifest, clean source markdown. |
| `ideas/` | 46 idea directories (model + structured section; generated READMEs). |
| `schema/` | JSON Schema for `section.yaml`. |
| `templates/` | Canonical GNN model template. |
| `src/gnn_a16z_2027/` | Validation, evidence, interoperability, and paper generation library. |
| `scripts/` | Thin command-line entry points (`extract_corpus.py`, `validate_repo.py`, ...). |
| `interop/` | Cross-model interoperability chains and bundles. |
| `evidence/` | Machine-readable validation, extraction, simulation, and interop results. |
| `manuscript/` | IMRAD paper sources and rendered PDF/HTML. |
| `docs/` | Authoring, architecture, interoperability, verification, and claims/limits guides. |

## Commands

```sh
export GNN_HOME=/Volumes/GitVault/Username/ActiveInferenceInstitute/Public/Generalized_Notation_Notation
PY="$GNN_HOME/.venv/bin/python"
"$PY" scripts/extract_corpus.py --write-skeletons
"$PY" scripts/validate_repo.py --codes M01,M02 --gnn --verbose
"$PY" scripts/validate_repo.py --gnn --verbose
```

See `docs/model_authoring.md` for the full authoring contract.
