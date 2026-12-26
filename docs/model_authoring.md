# Model Authoring Guide (one idea directory)

Every one of the 46 a16z Big Ideas 2027 contributions gets exactly one directory:

```
ideas/Mxx_<slug>/
  model.gnn.md     # standalone GNN v1 categorical POMDP (3x3x3)
  section.yaml     # structured section (metadata, thesis, model card, interop ports, limits)
  README.md        # generated later from section.yaml; do not hand-edit
```

The source corpus, frozen numbering, slugs and planned model names live in
`corpus/ideas.yaml`. **Do not edit `corpus/`, `schema/`, `scripts/`, `src/`, or
other ideas' directories.** All metadata prefilled in `section.yaml` (code, number,
slug, part, section, title, contributors, contributor_team, source URL/anchor/
published/heading, `gnn_model.name`, `gnn_model.model_class`, `call_to_builders`)
must stay unchanged. Your job is to fill the `TODO` fields and write `model.gnn.md`.

## 1. Read the source first

In `corpus/ideas.yaml`, find your assigned `code` and read **all** of its
`paragraphs`. The `source.excerpt` you place in `section.yaml` must be a verbatim
substring of one of those paragraphs (whitespace-normalized). Do not paraphrase
inside `source.excerpt`.

The model is an **illustrative formalization of the idea's decision structure**,
not a test of whether the prediction will come true. Stay faithful to the source:
do not attribute claims or numbers the contributor did not make, and do not turn a
contribution into a different idea.

## 2. Complete `section.yaml`

The schema is `schema/section.schema.json`. All fields are required. Guidance:

| Field | What to write |
| --- | --- |
| `source.excerpt` | One verbatim sentence (or two short adjacent sentences) from this idea's source paragraphs. |
| `idea_kind` | `prediction`, `prescription`, `thesis`, or `prediction_and_prescription`. |
| `thesis` | 1-2 plain sentences capturing the contribution's core claim. |
| `request_or_prediction` | What the contributor predicts will happen, asks builders to build, or both. |
| `mechanism` | 3-5 causal steps from the idea's mechanism to its claimed outcome. |
| `bottleneck` | The binding constraint or hard part named or implied by the essay. |
| `gnn_model.decision_maker` | The actor who chooses among the three actions. |
| `gnn_model.hidden_states` | Exactly 3 items, indices 0, 1, 2. These are the semantics of latent states `s[0..2]`. |
| `gnn_model.observations` | Exactly 3 items, indices 0, 1, 2. Semantics of `o[0..2]` and the order of `C`. |
| `gnn_model.actions` | Exactly 3 items, indices 0, 1, 2. Semantics of action slices `B[0]`, `B[1]`, `B[2]`. |
| `gnn_model.preference` | What `C` favors; keep the ordering consistent with the numeric `C` vector. |
| `gnn_model.dynamics` | How `B` encodes action-conditioned transitions; keep consistent with the numbers. |
| `gnn_model.prior` | What `D` says about the initial state and why it fits the idea. |
| `gnn_model.key_tradeoff` | The central tradeoff the decision maker faces. |
| `gnn_model.horizon` | Integer in 5..40; must equal `ModelTimeHorizon` and `num_timesteps`. |
| `scholarship.source_grounding` | 1+ paragraphs mapping the formal model faithfully to the source contribution and naming what it abstracts away. |
| `scholarship.modeling_choices` | 4-6 entries justifying the decision maker, states, observations, actions, preference, dynamics, prior, habit, and horizon; why a 3x3x3 lens is useful and what it omits. |
| `scholarship.parameter_rationale` | 3-5 entries mapping illustrative `A` confusions, `B` mechanisms/reversals, `C` stakes, `D` prior, and `E` habits to qualitative domain claims; explicitly note these are illustrative priors, not fitted estimates. |
| `scholarship.empirical_anchors` | 3-5 concrete observables, experiments, or operational measurements that could calibrate or falsify the model; never fabricate citations or numbers. |
| `scholarship.rival_explanations` | 2-4 alternative interpretations/models and what this formalization can or cannot distinguish from them. |
| `scholarship.policy_reading` | What contingent policies imply for the actor or institutional design, plus where those implications break down. |
| `scholarship.revision_conditions` | 2-4 evidence, critiques, or measurement results that should trigger revision of states, mechanisms, or parameters. |
| `interoperability.consumes` | 1-3 input ports. `port` is snake_case; `semantic_type` is one of the schema enum values; describe the upstream signal as an observation. |
| `interoperability.exposes` | 1-3 output ports describing what this model's three actions can signal downstream. |
| `evaluation.success_signal` / `failure_signal` | What evidence would support or count against the thesis **if someone tested it** (not a result you observed). |
| `evaluation.observable_metrics` | 1-5 concrete quantities one could measure. |
| `assumptions_and_limits` | 2-6 candid limits. Always include that this is a coarse 3x3x3 illustrative model, not an empirical forecast or test of the thesis. |

Controlled `semantic_type` values: `capability`, `risk`, `trust`, `resource`,
`evidence`, `coordination`, `market`, `attention`, `state`, `option`, `outcome`,
`information`.

## 3. Write `model.gnn.md`

Start from `templates/model_3x3.gnn.md`. Keep all canonical GNN v1 sections in
the same order. Required choices for this corpus:

- `GNNSection` = `ActInfPOMDP`; `GNNVersionAndFlags` = `GNN v1`.
- `ModelName` = the exact `gnn_model.name` (frozen planned name).
- `ModelAnnotation`: 2-5 sentences naming the decision maker, the three hidden
  states, three observation classes, three actions, preference ordering, and the
  illustrative-not-forecast caveat.
- `StateSpaceBlock`: exactly the 12 variables in the template (`A`, `B`, `C`, `D`,
  `E`, `s`, `s_prime`, `o`, `u`, `π`, `G`, `t`) with dimensions `[3,3]`, `[3,3,3]`,
  `[3]`, `[3,1]`, `[3]`, `[3,1]`, `[3,1]`, `[3,1]`, `[1]`, `[3]`, `[π]`, `[1]`.
- `Connections`: use the template's 11 edges unchanged.
- `InitialParameterization`: concrete numeric matrices/vectors. **Design them for
  this idea; do not leave the template numbers unchanged.**
  - `A[o,s] = P(o | s)`: rows = observations, columns = hidden states; every
    column sums to 1 (columns are conditional distributions over observations).
  - `B` is written in **action-slice order**: outer blocks are actions `u0,u1,u2`;
    within each block rows = next states `s'` and columns = previous states `s`;
    every column sums to 1. Each action's 3x3 block must differ meaningfully.
  - `C` is a 3-vector of real log-preferences over observations `o0,o1,o2`; only
    differences matter. Make the ordering match `gnn_model.preference`.
  - `D` and `E` are 3-vectors of nonnegative probabilities summing to 1.
  - Avoid degenerate rows/columns (no all-zero row or column; prefer all entries
    in `(0, 1)` unless a structural zero is clearly justified in the prose).
- `Equations`: keep the standard generative-model, belief-update, and policy
  equations (the template is fine; add one sentence tying `B` to this idea).
- `Time`: `Time=t`, `Dynamic`, `Discrete`, `ModelTimeHorizon=<horizon>`.
- `ActInfOntologyAnnotation`: keep the template's 12 mappings unchanged.
- `ModelParameters`: `b_tensor_order: action_next_state_previous_state`,
  `num_hidden_states: 3`, `num_obs: 3`, `num_actions: 3`,
  `num_timesteps: <horizon>`.
- `Footer`: `<ModelName> v1 - GNN representation of a16z Big Ideas 2027 idea <Mxx>
  (<Contributors>: "<Title>"). Illustrative 3x3x3 categorical POMDP; not an
  empirical forecast.`
- `Signature`: `pending`.

The `B` convention is the **accepted alternative** described in GNN's syntax
reference; the comment in `InitialParameterization` and `b_tensor_order` in
`ModelParameters` must both declare it (as the template does). This orientation is
accepted by `gnn validate --strict` and correctly normalized by the PyMDP renderer.

## 4. Validate (mandatory before committing)

In this environment the GNN checkout lives at
`/path/to/Generalized_Notation_Notation`.
Set two variables once:

```sh
export GNN_HOME=/path/to/Generalized_Notation_Notation
PY="$GNN_HOME/.venv/bin/python"
GNNBIN="$GNN_HOME/.venv/bin/gnn"
```

Validate each model directly with the live GNN pipeline:

```sh
"$GNNBIN" validate ideas/M01_cost-down-everything/model.gnn.md --strict --json
```

Then run the repository validator over your batch (it checks schema, verbatim
excerpt, metadata consistency, GNN text structure, and GNN `validate --strict`):

```sh
"$PY" scripts/validate_repo.py --codes M01,M02,M03,M04,M05,M06 --gnn --verbose
```

It must print `OK` and list every code as `PASS`. If it reports errors, fix them
and rerun. Do **not** run rendered PyMDP scripts inside the GNN checkout; if you
need to execute a rendered model, use a temporary directory under
`/private/var/folders/vc/rgmbpjpj0dbg61vr54xjskc80000gn/T/opencode/`.

## 5. Commit and report

Work only on your assigned directories. Commit on your worktree branch:

```sh
git add ideas/M01_* ideas/M02_* ...   # only your assigned directories
git commit -m "Add GNN models and structured sections for M01-M06"
```

Do not push. In your final message include: the commit hash, the files changed,
the exact validator summary line(s), and any unresolved concern.
