# Model Authoring Guide (one idea directory, v6 factored contract)

Every one of the 46 a16z Big Ideas 2027 contributions gets exactly one directory:

```
ideas/Mxx_<slug>/
  model.gnn.md     # standalone GNN v1 factored categorical POMDP
  section.yaml     # structured section (metadata, thesis, model card, interop ports, limits)
  README.md        # generated later from section.yaml; do not hand-edit
```

The source corpus, frozen numbering, slugs and planned model names live in
`corpus/ideas.yaml`. **Do not edit `corpus/`, `schema/`, `scripts/`, `src/`, or
other ideas' directories.** All frozen metadata prefilled in `section.yaml` (code,
number, slug, part, section, title, contributors, contributor_team, source
URL/anchor/published/heading, `gnn_model.name`, `call_to_builders`) must stay
unchanged. Your job is to author a situation-specific factored model and its
structured section.

## 1. Read the source first

In `corpus/ideas.yaml`, find your assigned `code` and read **all** of its
`paragraphs`. The `source.excerpt` you place in `section.yaml` must be a verbatim
substring of one of those paragraphs (whitespace-normalized). Do not paraphrase
inside `source.excerpt`.

The model is an **illustrative formalization of the idea's decision structure**,
not a test of whether the prediction will come true. Stay faithful to the source:
do not attribute claims or numbers the contributor did not make, and do not turn a
contribution into a different idea.

## 2. Complete `section.yaml` (schema version 2.0)

The schema is `schema/section.schema.json` (`schema_version: '2.0'`). All fields
are required. The v6 architecture replaces the old 3×3×3 single-factor model with
a custom **factored categorical POMDP**:

- `gnn_model.model_class`: `factored_categorical_pomdp`.
- `gnn_model.hidden_states`: **exactly 2 state factors** (the GNN PyMDP
  renderer composes `A_<mod>` only in 2D or 3D, so 3+ state factors render 4D and
  fail); each has `index`, `gnn_name` (`s_<snake_case>`), `name`, `size` (2–4),
  `levels` (exactly `size` custom level names), and `meaning`. Joint state count
  = product of sizes; keep ≤ 12.
- `gnn_model.observations`: 2–4 observation modalities; each has `index`,
  `gnn_name` (`o_<snake_case>`), `name`, `size` (2–4), `levels` (exactly `size`
  outcome names), and `meaning`. Joint observation count = product of sizes; keep
  ≤ 12.
- `gnn_model.actions`: 2–4 action levels, each `{index, name, meaning}` (one
  control factor `u`).
- `gnn_model.preference`, `dynamics`, `prior`: factor/modality-specific prose
  consistent with the numeric matrices.
- `gnn_model.habit`: prose describing the action habit prior `E` (≥ 20 chars).
- `gnn_model.key_tradeoff`: domain-specific central tradeoff.
- `gnn_model.horizon`: integer 5–40; must equal `ModelTimeHorizon` and
  `num_timesteps`.
- `gnn_model.custom_elements`: 4–8 situation-specific objects
  `{name, kind, description, gnn_mapping}`. `kind` is one of schema enum values
  (`actor`, `state_mechanism`, `observation_signal`, `action_lever`,
  `constraint`, `threshold`, `feedback`, `failure_mode`, `institution`,
  `instrument`, `resource`, `incentive`). `gnn_mapping` states exactly how the
  element maps to factors, modalities, level thresholds, or matrix entries.

Other required blocks:

| Field | What to write |
| --- | --- |
| `source.excerpt` | One verbatim sentence (or two short adjacent sentences) from this idea's source paragraphs. |
| `idea_kind` | `prediction`, `prescription`, `thesis`, or `prediction_and_prescription`. |
| `thesis` | 1-2 plain sentences capturing the contribution's core claim. |
| `request_or_prediction` | What the contributor predicts will happen, asks builders to build, or both. |
| `mechanism` | 3-5 causal steps from the idea's mechanism to its claimed outcome. |
| `bottleneck` | The binding constraint or hard part named or implied by the essay. |
| `active_inference.*` | Required readings (`inference_problem`, `epistemic_value`, `pragmatic_value`, `policy_reading`) consistent with the factor structure. |
| `scholarship.source_grounding` | 1+ paragraphs mapping the formal model faithfully to the source and naming what it abstracts away. |
| `scholarship.modeling_choices` | 4-6 entries justifying factors, modalities, levels, actions, custom elements, preferences, priors, habit, and horizon. |
| `scholarship.parameter_rationale` | 3-5 entries mapping illustrative `A` confusions, `B` mechanisms, `C` stakes, `D` priors, and `E` habits to domain claims; explicitly note these are illustrative priors, not fitted estimates. |
| `scholarship.empirical_anchors` | 3-5 concrete observables/experiments that could calibrate or falsify the model; never fabricate citations or numbers. |
| `scholarship.rival_explanations` | 2-4 alternative interpretations/models. |
| `scholarship.policy_reading` | What contingent policies imply for the actor or institutional design. |
| `scholarship.revision_conditions` | 2-4 evidence or critiques that should trigger revision. |
| `interoperability.consumes` / `exposes` | 1-3 ports each; frozen port names and semantic types. |
| `evaluation.*` | Conditional success/failure signals and observable metrics. |
| `assumptions_and_limits` | 2-6 candid limits; always include that this is an illustrative factored model, not an empirical forecast. |

## 3. Write `model.gnn.md` (factored GNN)

Start from `templates/model_factored.gnn.md`. Keep the canonical GNN v1 sections
in order: `GNNSection`, `GNNVersionAndFlags`, `ModelName`, `ModelAnnotation`,
`StateSpaceBlock`, `Connections`, `InitialParameterization`, `Equations`, `Time`,
`ActInfOntologyAnnotation`, `ModelParameters`, `Footer`, `Signature`.

Required choices:

- `GNNSection` = `ActInfFactored`; `GNNVersionAndFlags` = `GNN v1`.
- `ModelName` = exact frozen `gnn_model.name`.
- `StateSpaceBlock`: declare each state factor `s_<suffix>[size,1,type=float]`,
  each observation modality `o_<suffix>[size,1,type=int]`, `u[A,1,type=int]`, and
  matrices/vectors: `A_<mod>[obs_size,*state_factor_sizes,type=float]`,
  `B_<factor>` tensors, `C_<mod>[obs_size,type=float]`,
  `D_<factor>[factor_size,type=float]`, `E[A,type=float]`.
- **Suffix pairing:** `A_<x>` and `C_<x>` pair with modality `o_<x>`;
  `B_<x>` and `D_<x>` pair with factor `s_<x>`. Use distinct factor and modality
  suffixes.
- `A_<mod>`: observations axis first, then ALL state factors in declaration
  order; each outcome distribution over axis 0 sums to 1 for every state
  combination. Connections: `(s_f0,s_f1,...)>A_<mod>`, `A_<mod>>o_<mod>`,
  `C_<mod>>o_<mod>`.
- `B_<factor>`: for action-conditioned factors, outer slices are actions and each
  slice is `[next_state, previous_state]` (each column sums to 1); declare
  `b_tensor_order_<suffix>: action_next_state_previous_state`. For a factor
  unaffected by action, write one 2D block wrapped once in braces. Connections:
  `D_<x>>s_<x>`, `B_<x>>s_<x>`, and `(s_<x>,u)>B_<x>` for controlled factors.
- `C_<mod>`: real log-preference vector; `D_<factor>` and `E`: nonnegative
  probability vectors summing to 1. Keep entries positive where possible.
- `ModelParameters`: `num_hidden_states` (product of factor sizes), `num_obs`
  (product of modality sizes), `num_actions`, `num_factors`, `num_modalities`,
  `num_control_factors: 1`, `b_tensor_order_<suffix>` for controlled factors,
  `num_timesteps: <horizon>`, `gamma: 16.0`.
- `ActInfOntologyAnnotation`: map every factor (`HiddenStateFactor0..`), modality
  (`ObservationModality0..`), `u=Action`, each `A_<mod>=LikelihoodMatrixModalityN`,
  `B_<factor>=TransitionMatrixFactorN`, `C_<mod>=PreferenceModalityN`,
  `D_<factor>=PriorFactorN`, `E=Habit`.
- `Footer`: illustrative factored categorical POMDP; not an empirical forecast.
- `Signature`: `pending`.

The `action_next_state_previous_state` convention is declared in both the
`InitialParameterization` comments and `ModelParameters` for each controlled
`B_<factor>`, and is accepted by `gnn validate --strict` and the PyMDP renderer.
The repository composes factorized matrices into joint `A[o,s]` and `B[u,s',s]`
for evidence extraction, simulation diagnostics, and interoperability; keep joint
state and observation counts ≤ 12 and action counts in 2..4 for tractable runs.

## 4. Validate (mandatory before committing)

Set the GNN checkout variables once:

```sh
export GNN_HOME=/path/to/Generalized_Notation_Notation
PY="$GNN_HOME/.venv/bin/python"
GNNBIN="$GNN_HOME/.venv/bin/gnn"
export PYTHONPATH=src
```

Validate directly with live GNN and the repository validator:

```sh
"$GNNBIN" validate ideas/Mxx_<slug>/model.gnn.md --strict --json
"$PY" scripts/validate_repo.py --codes M01,M02 --gnn --verbose
"$PY" scripts/score_active_inference.py --codes M01,M02 --thresholds
```

Iterate matrices until all five seeds 0–4 meet the recorded criteria:

```sh
"$PY" scripts/run_robustness.py --modes multiseed --seeds 0,1,2,3,4 \
  --codes M01,M02 --out /private/var/folders/vc/rgmbpjpj0dbg61vr54xjskc80000gn/T/opencode/check.json
```

Do **not** overwrite committed `evidence/` during authoring, and do not run
rendered PyMDP scripts inside the GNN checkout; use a temporary directory under
`/private/var/folders/vc/rgmbpjpj0dbg61vr54xjskc80000gn/T/opencode/`.

## 5. Commit and report

Work only on your assigned directories. Do not push. In your final message
include the per-model factor structure, validation PASS counts, multi-seed pass
counts, and any unresolved concern.
