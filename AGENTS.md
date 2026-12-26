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
- **All models are custom factored categorical POMDPs** (schema `2.0`,
  `model_class: factored_categorical_pomdp`) with exactly 2 named state factors (GNN PyMDP renderer composes A in 2D/3D)
  and 2-4 observation modalities, 2-4 actions, 4-8 bespoke `custom_elements`, canonical
  GNN v1 sections (`GNNSection=ActInfFactored`), and the
  `action_next_state_previous_state` B convention declared per controlled factor.
  Follow `templates/model_factored.gnn.md`, `docs/model_authoring.md`, and the v2
  contract in `docs/v2_active_inference_refinement.md`.
- **Every section carries the v2 `active_inference` reading** (`inference_problem`,
  `epistemic_value`, `pragmatic_value`, `policy_reading`); every model must pass the
  Active Inference quality gates (at least 2 actions, max single-action share ≤ 0.80,
  positive preference gain, EFE recomputation error ≤ 1e-2) and have a six-panel
  figure generated from its committed evidence.
- **No fabricated evidence.** Matrix values are explicit illustrative priors.
  Validation, execution, Active Inference diagnostics, and interoperability numbers
  come only from real runs and belong under `evidence/`. Do not describe a model as
  an empirical forecast.
- **Verify, do not assume.** Every model must pass
  `gnn validate ... --strict`, `scripts/validate_repo.py --codes ... --gnn`, and
  `scripts/score_active_inference.py --codes ... --thresholds`. Regenerate figures,
  catalog, and paper with the committed builders; do not hand-edit generated files.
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
export GNN_HOME=/path/to/Generalized_Notation_Notation
PY="$GNN_HOME/.venv/bin/python"
"$PY" scripts/extract_corpus.py --write-skeletons
"$PY" scripts/validate_repo.py --codes M01,M02 --gnn --verbose
"$PY" scripts/validate_repo.py --gnn --verbose
"$PY" scripts/score_active_inference.py --codes M01,M02 --thresholds
"$PY" scripts/collect_evidence.py --workers 3 --verbose
export PYTHONPATH=src
"$PY" scripts/analyze_active_inference.py --label v2_refined --verbose
"$PY" scripts/build_worked_examples.py --verbose
"$PY" scripts/analyze_state_contingency.py --verbose
"$PY" scripts/run_robustness.py --verbose
"$PY" scripts/run_interop.py
"$PY" scripts/run_interop_sensitivity.py --verbose
"$PY" scripts/build_visualizations.py --out-dir manuscript/figures
"$PY" scripts/build_graphical_abstracts.py --out-dir manuscript/figures --verbose
"$PY" scripts/build_graphical_abstracts.py --out-dir manuscript/figures --check
"$PY" scripts/build_repo.py --verbose
"$PY" scripts/build_paper.py
"$PY" scripts/build_paper.py --check
"$PY" scripts/audit_release.py
```

`v2_refined` is the retained label for the refined Active Inference evidence
family; after the v3 remediation, v4.0.0 model-specific redesign, and v5.0.0
scholarship-enrichment pass, and the v6.0.0 factored-model architecture pass it
describes the regenerated refined models. See
`docs/red_team_remediation.md` for the v3 record and the v4/v5 addenda.
Generated READMEs, figures, paper outputs, and the paper manifest are derived:
rebuild them, never hand-edit. The four red-team reports and
`docs/red_team_remediation.md` record what v3 changed and what remains limited.

See `docs/model_authoring.md` for the full authoring contract.
