# Active Inference metrics and evidence analysis

This document defines the diagnostics computed by
`src/gnn_a16z_2027/active_analysis.py` and the command-line entry point
`scripts/analyze_active_inference.py`. The analysis is a pure-Python layer over
the committed evidence produced by `scripts/collect_evidence.py`: it reads each
model's `extracted.json` matrices and `simulation.json` PyMDP rollout, recomputes
the expected-free-energy decomposition from the GNN matrices and the recorded
posterior beliefs, and writes a stable summary schema for the manuscript and
audits.

> **Epistemic caveat.** Every number here is a diagnostic of an illustrative
> factored categorical POMDP (composed joint matrices) under hand-authored prior parameters. The rollouts are
> consequences of those priors, not empirical evidence, forecasts, or tests of
> any a16z *Big Ideas 2027* thesis. See `docs/claims_and_limits.md`. In
> particular, passing the quality thresholds shows only that the illustrative
> model exhibits state-contingent action selection rather than collapsing onto a
> single action; it says nothing about real-world validity or calibration.

## 1. Inputs

For each code (`M01`–`M46`, in frozen publication order from
`corpus/ideas.yaml`):

- `evidence/models/<code>/extracted.json` — the GNN `extract` envelope. Its
  `data` block supplies the composed joint matrices (factorization metadata is also recorded):
  `A_matrix` (`A[o][s] = P(o | s)`, columns sum to 1),
  `B_matrix` (`B[u][s'][s] = P(s' | s, u)`, action slices, rows = next states,
  columns = previous states; each column sums to 1),
  `C_vector` (log-preferences over observations, not normalized),
  `D_vector` (initial state prior, sums to 1), and
  `E_vector` (policy prior, sums to 1).
- `evidence/models/<code>/simulation.json` — the PyMDP rollout with `actions`,
  `observations`, `beliefs` (per-timestep posterior `q(s_t)`),
  `expected_free_energy` (per-timestep per-action PyMDP `neg-efe` values),
  `policy_posterior`, and `model_parameters.gamma` (default 16.0).
- Metadata from `corpus/ideas.yaml` and `ideas/Mxx_<slug>/section.yaml`:
  `code`, `number`, `model_name` (`gnn_model.name`), `title`, `section`, `part`,
  `contributors`, and `idea_kind`.
- Provenance from `<evidence-dir>/summary.json`: its SHA-256, `generated_at`,
  `gnn_version`, `gnn_commit`, and `pymdp_version`.

The matrix validation and the metric computation reuse
`gnn_a16z_2027.active_inference.compute_metrics`; the analysis layer does not
reimplement the formulas.

## 2. Exact formulas and sign conventions

Notation: `A[o][s] = P(o | s)`, `B[u][s'][s] = P(s' | s, u)`, `C[o]` is the
log-preference over observations, `D[s]` the initial prior, `E[u]` the policy
prior, `q(s)` the current posterior belief, and `gamma` the policy precision
(`16.0` in the default evidence). All logarithms are natural.

For each action `u ∈ {0, 1, 2}` and current belief `q`:

1. **Predicted next-state belief**
   ```
   q(s') = Σ_s B[u][s'][s] · q(s)
   ```
2. **Predicted observation distribution**
   ```
   q(o) = Σ_s' A[o][s'] · q(s')
   ```
3. **Expected utility (pragmatic value)**
   ```
   EU(u) = Σ_o q(o) · C[o]
   ```
   This is a linear payoff against the log-preference `C`, not a KL divergence.
4. **Expected state information gain (epistemic value / Bayesian surprise)**
   ```
   IG(u) = I(S'; O) = Σ_{s', o} A[o][s'] · q(s') · log( A[o][s'] / q(o) )
   ```
   Terms with a zero joint or zero marginal contribute 0.
5. **One-step negative expected free energy (PyMDP 1.0 sign convention)**
   ```
   neg-EFE(u) = EU(u) + IG(u)
   ```
   PyMDP 1.0's historical `expected_free_energy` simulation field stores
   `neg_efe` unchanged, where `neg_efe = -EFE = expected utility + hidden-state
   information gain` under its enabled terms (utility and state information gain
   enabled, parameter information gain disabled). It is **not** the risk +
   ambiguity EFE and must not be described or compared as such without sign and
   convention mapping. See `evidence/README.md`.
6. **Policy posterior**
   ```
   q(π = u) ∝ E[u] · exp( gamma · neg-EFE(u) )
   ```
   (implemented with log-space softmax over `gamma · neg-EFE(u) + log E[u]`).

The analysis recomputes `neg-EFE(u)` from the GNN matrices and PyMDP beliefs at
every timestep and compares it with PyMDP's reported `expected_free_energy`
array. The maximum absolute discrepancy across timesteps and actions is
`efe_recomputation_max_abs_error`; it is a numerical consistency check that the
decomposition above matches the producer's `neg_efe`, not an empirical fit.

### Preference gain

The prior-predictive observation distribution under the initial prior `D` is
```
q_prior(o) = Σ_s A[o][s] · D[s]
```
and the prior expected preference is
```
prior_expected_preference = Σ_o q_prior(o) · C[o]
```
The mean observed preference over the rollout of length `T` is
```
mean_observed_preference = (1/T) Σ_t C[o_t]
```
The preference gain is
```
preference_gain = mean_observed_preference - prior_expected_preference
```
A positive gain means the realized observations are preferred relative to what
the prior predictive distribution would produce with no adaptive action.

### Entropies

All entropies are Shannon entropies in nats; `normalized_entropy(p)` divides by
`log(n)` (the number of categories, 3 for actions and hidden states), yielding
`[0, 1]`. Zero-probability terms contribute 0.

- `action_entropy_normalized`: normalized entropy of the action histogram
  `action_counts` over the whole rollout.
- `policy_entropy_normalized_mean`: mean over timesteps of the normalized
  entropy of PyMDP's `policy_posterior` at that timestep (a uniform policy has
  value 1; a deterministic policy has value 0).
- `belief_entropy_initial` / `final` / `mean`: normalized entropy of the
  posterior belief `q(s_t)` at the first timestep, last timestep, and averaged
  over all timesteps.
- `belief_entropy_reduction = belief_entropy_initial - belief_entropy_final`.
  Positive values indicate the agent ends more certain than it started;
  negative values indicate increasing uncertainty (which can be rational for an
  epistemic policy exploring an initially certain but wrong prior).

## 3. Metric definitions

Per model, `compute_metrics` returns:

| Metric | Meaning |
| --- | --- |
| `timesteps` | Rollout length `T = len(actions)`. |
| `action_counts` | `[n0, n1, n2]` counts of actions taken. |
| `observation_counts` | `[n0, n1, n2]` counts of observations received. |
| `distinct_actions` | Number of actions with count > 0. |
| `max_action_share` | `max(action_counts) / T`. |
| `action_entropy_normalized` | Normalized entropy of the action histogram. |
| `action_switch_rate` | Fraction of consecutive timesteps with `a_t != a_{t-1}` (0 if `T = 1`). |
| `mean_observed_preference` | `(1/T) Σ_t C[o_t]`. |
| `prior_expected_preference` | `Σ_o (A D)[o] C[o]`. |
| `preference_gain` | Difference of the two preferences above. |
| `mean_chosen_expected_utility` | Mean over timesteps of `EU(a_t)` at the pre-action belief. |
| `mean_chosen_info_gain` | Mean over timesteps of `IG(a_t)` at the pre-action belief. |
| `mean_chosen_neg_efe` | Mean over timesteps of `neg-EFE(a_t) = EU + IG`. |
| `policy_entropy_normalized_mean` | Mean normalized entropy of the policy posterior. |
| `max_policy_prob_mean` | Mean over timesteps of the largest policy posterior probability. |
| `belief_entropy_initial` / `final` / `mean` | Normalized posterior belief entropy at first/last timestep and mean. |
| `belief_entropy_reduction` | `initial - final`. |
| `efe_recomputation_max_abs_error` | Max `|PyMDP neg_efe - recomputed (EU + IG)|` over timesteps and actions (`null` if PyMDP did not emit the array). |
| `checks` | Booleans for the four threshold criteria below. |
| `thresholds_passed` | `all(checks.values())`. |
| `gamma` | Policy precision used for the recomputation / recorded in `model_parameters`. |
| `actions`, `observations` | Raw per-timestep traces; kept in per-model files only. |

## 4. Thresholds and rationale

The thresholds are defined in `src/gnn_a16z_2027/active_inference.py` and
recorded in every summary:

| Criterion | Threshold | Rationale |
| --- | --- | --- |
| `distinct_actions` | ≥ 2 | The policy must use at least two of the three actions across the rollout; a single-action rollout does not demonstrate belief-contingent choice. Using all three is a stretch goal, not required. |
| `max_action_share` | ≤ 0.80 | No single action may dominate more than 80% of timesteps; prevents a nearly degenerate policy that technically uses a second action once. |
| `preference_gain` | > 0.0 (strictly) | Realized observations must be preferred relative to the prior-predictive expectation. Together with action diversity this shows the actions are steering observations toward `C`. |
| `efe_recomputed` | ≤ 1e-2 | Our EU + IG decomposition must agree with PyMDP's reported `neg-efe` to numerical tolerance; verifies the diagnostics use the right matrices, beliefs, and sign convention. |

Stretch goals (not pass/fail): all three actions used, healthy action entropy,
positive mean chosen information gain, and belief entropy reduction or
maintained low uncertainty. The threshold values are modest by design: they
detect passivity, not empirical quality.

## 5. v1 baseline versus v2 refined evidence

- **v1 baseline** is the evidence collected at commit `79bd4fa` from the first
  release models. The grid was uniformly "one action dominates in every hidden
  state", so rollouts were passive: 30 of 46 models used one distinct action, 16
  used two, and 0 used three. That snapshot is preserved in
  `evidence/baseline_v1_active_inference.json` (label `v1_baseline`, generated
  from evidence summary SHA-256
  `f438afb4f1a0f89240179c2a6a3545abf93bf0ec75adb44da69a289a039e948b`, GNN
  `2026.12.16` at commit `e218900b5a9950947a1a50b26655b19c6347f6e9`, PyMDP
  `1.0.5`). Its aggregate counts are:

  | Field | v1 baseline value |
  | --- | --- |
  | `models` / `complete` | 46 / 46 |
  | `thresholds_passed` | 7 |
  | `distinct_actions_1` / `_2` / `_3` | 30 / 16 / 0 |
  | `mean_distinct_actions` | 1.347826 |
  | `mean_action_entropy_normalized` | 0.153724 |
  | `mean_max_action_share` | 0.919212 |
  | `mean_preference_gain` | +1.128215 |
  | `mean_chosen_expected_utility` | +1.097107 |
  | `mean_chosen_info_gain` | +0.218307 |
  | `mean_belief_entropy_reduction` | +0.170169 |
  | `mean_belief_entropy_final` | 0.318819 |
  | `mean_policy_entropy_normalized` | 0.348190 |
  | `max_efe_recomputation_error` | 3.824290e-07 |
  | `checks_failed` | `distinct_actions`: 30, `max_action_share`: 39, `preference_gain`: 0, `efe_recomputed`: 0 |

  All v1 models already had positive preference gain and exact EFE
  recomputation; the failures were action collapse (too few distinct actions
  and high single-action share).

- **v2 refined evidence** is produced by the orchestrator after the v2
  refinement pass (`docs/v2_active_inference_refinement.md`): redesigned `B`,
  `C`, `D`, `E` and `A` matrices so action appropriateness depends on the hidden
  state/belief, plus the new `active_inference` reading in `section.yaml`. Once
  fresh evidence is collected, rerunning the analysis overwrites
  `evidence/active_inference_summary.json` and `evidence/active_inference/Mxx.json`
  while leaving `evidence/baseline_v1_active_inference.json` untouched. Compare
  the two summaries by their `label` and `source.evidence_summary_sha256`.

The analyzer is fully data-driven: no per-model values are hard-coded, and it
works on any evidence directory whose models follow the committed evidence
layout.

## 6. JSON schemas

### 6.1 Summary: `evidence/active_inference_summary.json`

`schema_version` is `"1.0"`. Top-level keys:

- `schema_version`: `"1.0"`.
- `generated_at`: ISO-8601 UTC timestamp ending in `Z`.
- `label`: caller-supplied label (e.g. `v1_baseline`, `v2_refined`; default
  `unlabeled`).
- `source`: object with `evidence_summary_sha256`, `evidence_generated_at`,
  `gnn_version`, `gnn_commit`, `pymdp_version`, copied/hashed from
  `<evidence-dir>/summary.json`.
- `thresholds`: `min_distinct_actions` (2), `max_single_action_share` (0.8),
  `min_preference_gain_exclusive` (0.0), `max_efe_recomputation_error` (0.01).
- `counts`: `models`, `complete`, `thresholds_passed`,
  `distinct_actions_1`, `distinct_actions_2`, `distinct_actions_3`,
  `mean_distinct_actions`, `mean_action_entropy_normalized`,
  `mean_max_action_share`, `mean_preference_gain`,
  `mean_chosen_expected_utility`, `mean_chosen_info_gain`,
  `mean_belief_entropy_reduction`, `mean_belief_entropy_final`,
  `mean_policy_entropy_normalized`, `max_efe_recomputation_error`, and
  `checks_failed` (per-criterion count of models failing that check).
  `complete` counts models whose compact metrics are all present and whose
  `efe_recomputation_max_abs_error` is not null; `max_efe_recomputation_error`
  is the maximum over models with a non-null error (0.0 if none).
- `groups`: keyed by section name, in publication order (first appearance by
  frozen idea number). Each group has `part`, `codes`, `models`,
  `thresholds_passed`, `distinct_actions_counts` (`"1"`, `"2"`, `"3"`),
  `mean_distinct_actions`, `mean_action_entropy_normalized`,
  `mean_preference_gain`, `mean_chosen_expected_utility`,
  `mean_chosen_info_gain`, `mean_belief_entropy_reduction`.
- `models`: keyed by code, sorted by code. Each entry contains the metadata
  fields (`code`, `number`, `model_name`, `title`, `section`, `part`,
  `contributors`, `idea_kind`) plus all compact metric fields (section 3),
  including `checks`, `thresholds_passed`, and `gamma`. Raw `actions` and
  `observations` lists and the bare `source` tag are excluded.
- `rankings`: three descending lists of `{"code": ..., "value": ...}`, ties
  broken by code ascending:
  - `by_preference_gain` → `preference_gain`,
  - `by_chosen_info_gain` → `mean_chosen_info_gain`,
  - `by_action_entropy` → `action_entropy_normalized`.

### 6.2 Per-model: `evidence/active_inference/Mxx.json`

Six top-level keys:

- `schema_version`: `"1.0"`.
- `code`: `M01` … `M46`.
- `metadata`: the eight metadata fields above.
- `metrics`: the full `compute_metrics` output, including the raw `actions`
  and `observations` traces, `checks`, `thresholds_passed`, and `gamma`.
- `thresholds_passed`: boolean.
- `source`: `{"extracted": "models/M01/extracted.json", "simulation":
  "models/M01/simulation.json"}` (paths relative to the evidence directory).

## 7. Running the analysis

The analysis requires only the project virtual environment (PyYAML plus the
standard library); it does not need `GNN_HOME`, the GNN package, PyMDP, or
matplotlib. Run from the repository root after `scripts/collect_evidence.py`
has written fresh evidence:

```sh
# Recompute the current summary and per-model files from the live evidence/
.venv/bin/python scripts/analyze_active_inference.py --label v2_refined --verbose

# Development check on a subset (writes a partial summary to a custom path)
.venv/bin/python scripts/analyze_active_inference.py \
  --codes M01,M02 --summary-out /tmp/ai-summary.json \
  --per-model-dir /tmp/ai-per-model --verbose

# Capture a frozen baseline without writing per-model files
.venv/bin/python scripts/analyze_active_inference.py \
  --summary-out evidence/baseline_v1_active_inference.json \
  --skip-per-model --label v1_baseline --verbose

# Tests and lint (no GNN/matplotlib required)
.venv/bin/python -m pytest tests/test_active_analysis.py -q
.venv/bin/python -m ruff check src/gnn_a16z_2027/active_analysis.py \
  scripts/analyze_active_inference.py tests/test_active_analysis.py
```

Options: `--evidence-dir` (default `<repo>/evidence`), `--summary-out` (default
`<evidence-dir>/active_inference_summary.json`), `--per-model-dir` (default
`<evidence-dir>/active_inference`), `--skip-per-model`, `--label` (default
`unlabeled`), `--codes M01,M02` (development subset; repeatable/comma-separated),
and `--verbose`. Relative paths are resolved against the repository root. The
command exits `2` with a `Missing evidence:` message (and writes nothing) if any
required `extracted.json`, `simulation.json`, or `summary.json` is absent or a
code is unknown; it exits `1` if evidence is present but malformed or matrices
fail validation.

When new evidence is collected, do not delete
`evidence/baseline_v1_active_inference.json`: it is the frozen before/after
reference for the manuscript. Regenerating the default summary is expected to
overwrite `evidence/active_inference_summary.json` and
`evidence/active_inference/`.
