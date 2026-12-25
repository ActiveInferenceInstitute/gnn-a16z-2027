# State-contingency, action-reachability, and scale-free payoff analysis

This document defines the v3 analyses requested by the scientific red team to
make the "state-contingent Active Inference" claim independently checkable
beyond the four recorded gates. The analyses are implemented in
`src/gnn_a16z_2027/state_contingency.py`, exposed by
`scripts/analyze_state_contingency.py`, and write two machine-readable,
source-bound artifacts:

- `evidence/state_contingency_summary.json` — gate-independent belief-simplex
  contingency and observed-action reachability for all 46 v2 models;
- `evidence/normalized_metrics_summary.json` — scale-free preference-gain and
  chosen-EU quantile metrics for v1 and v2, paired comparison, and a committed
  fallback mapping of v1 `C` ranges so downstream rendering does not require
  git.

> **Epistemic caveat.** Every number here is a post-hoc diagnostic of
> illustrative 3x3x3 categorical POMDPs under hand-authored priors. The belief
> grid is a diagnostic over the model's own policy, not a new quality gate, not
> an empirical forecast, and not evidence for any a16z *Big Ideas 2027*
> thesis. Nothing here was pre-registered; the analyses were requested after
> the red-team audits. See `docs/claims_and_limits.md` and
> `docs/active_inference_metrics.md`.

## 1. Inputs and provenance

`state_contingency_summary.json` reads, for each code in `corpus/ideas.yaml`:

- `evidence/models/<code>/extracted.json` — GNN-extracted `A` (3x3),
  `B` (3x3x3, `action_next_state_previous_state`), `C`, `D`, `E`, validated with
  `active_inference.validate_matrices`;
- `evidence/models/<code>/simulation.json` — seed-0 action trace, `gamma` from
  `model_parameters.gamma` (default `16.0`), and timesteps;
- `evidence/active_inference_summary.json` — cross-check that the simulation
  action counts equal the summary `action_counts` (hard error on mismatch);
- `evidence/summary.json` — provenance fields (`gnn_version`, `gnn_commit`,
  `pymdp_version`, summary SHA-256) via `active_analysis.load_source_info`.

At generation, the recorded provenance was GNN `2026.12.16`, GNN commit
`e218900b5a9950947a1a50b26655b19c6347f6e9`, PyMDP `1.0.5`, `simplex_step =
0.05`, `grid_points = 231`, `gamma_default = 16.0`. The source block also
records the evidence directory, relative evidence paths, summary hashes, and
the `thresholds_or_definitions` block (grid/tie/entropy rules).

`normalized_metrics_summary.json` uses:

- **v2 `C` vectors:** `evidence/models/<code>/extracted.json` (`data.C_vector`);
- **v2 raw EU and preference gain:** `evidence/active_inference_summary.json`
  (`models.<code>.mean_chosen_expected_utility`, `preference_gain`);
- **v1 `C` vectors:** the `model.gnn.md` files at git commit
  `00354ecda639ccd8873ba7b4b6b8a4f9ab0db164` (the last v1 commit before v2
  merges; requested as `00354ec`), extracted with `git rev-parse --verify`,
  `git ls-tree`, `git show`, and the pure-Python parser
  `interop.parse_model_text`;
- **v1 raw EU and preference gain:** `evidence/baseline_v1_active_inference.json`
  (label `v1_baseline`), not recomputed from v1 rollouts;
- **v2 label:** `v2_refined` from `evidence/active_inference_summary.json`.

The resolved full git SHA and `v1_c_source = "git_show_idea_model_C_vector"` are
recorded in `source`. If git is unavailable or the ref cannot be resolved, the
CLI fails clearly unless `--v1-c-fallback <normalized_metrics_summary.json>` is
passed; the fallback reads the top-level `v1_c_ranges_fallback` mapping
(`c_min`, `c_max`, `c_range`, `c_mean` per code) stored in the committed file,
sets `v1_c_fallback_used = true` and `v1_c_source =
"fallback_committed_mapping"`, and records the git error in
`v1_c_fallback_reason`. This does not require git for downstream rendering.

## 2. Gate-independent belief-simplex contingency

### 2.1 Grid, EFE decomposition, and tie rules

The grid is the uniform 3-state probability simplex with denominator
`n = round(1 / simplex_step)`. With the default `step = 0.05`, `n = 20` and the
grid contains all triples `(q0, q1, q2) = (i/n, j/n, k/n)` for nonnegative
integers `i + j + k = n`: **231 points** (`(n+1)(n+2)/2`). Each point is
renormalized by its floating-point sum; non-positive or negative points are
skipped. Steps must evenly divide 1 (a tolerance of `1e-9`), otherwise the
generator raises a clear error.

At each grid belief `q`, `active_inference.decompose_efe(A, B, C, q, gamma,
E)` returns per-action:

```
q_next(u) = B[u] q
q_obs(u)  = A q_next(u)
EU(u)     = sum_o q_obs(o) C[o]
IG(u)     = I(S'; O) = sum_{s',o} q_next(s') A[o, s'] log(A[o, s'] / q_obs(o))
neg_EFE(u)= EU(u) + IG(u)
log_score(u) = gamma * neg_EFE(u) + log(E[u])
q(pi = u) = softmax(log_score)(u)
```

The analysis uses **policy probability argmax** including the habit prior `E`
(not raw `neg_EFE` alone), as specified by the scientific request.

**Deterministic tie rule.** For a vector of scores (policy probability for the
optimal action; `info_gain` for the best-IG action), all actions within
`tie_tolerance = 1e-9` of the maximum are treated as tied and the **lowest
action index wins**. `tie_points` counts grid beliefs where more than one
action's policy probability is within `1e-9` of the maximum; 
`best_ig_tie_points` applies the same count to information gain. This makes
symmetric beliefs deterministic instead of depending on floating-point noise.

### 2.2 Per-model fields

Each `models.<code>` entry records:

| Field | Meaning |
| --- | --- |
| `code`, `section`, `part`, `gamma`, `timesteps` | model metadata and simulation `gamma`/trace length |
| `grid_points` | 231 at default step |
| `optimal_action_counts`, `optimal_action_fractions` | 3-vectors of policy-argmax counts/fractions over the grid |
| `n_optimal_actions` | number of actions optimal at least one grid point (1–3) |
| `simplex_action_entropy_normalized` | Shannon entropy of optimal-action frequencies divided by `log 3` (0 single action, 1 uniform) |
| `best_ig_action_counts`, `best_ig_action_fractions`, `n_best_ig_actions` | grid counts/fractions of the action with largest `IG` |
| `tie_points`, `best_ig_tie_points`, `tie_tolerance` | near-tie bookkeeping under the deterministic lowest-index rule |
| `all_actions_ever_optimal` | `n_optimal_actions == 3` |
| `observed_action_counts`, `observed_distinct_actions`, `observed_actions`, `unused_actions` | seed-0 rollout action facts |
| `grid_optimal_actions`, `grid_never_optimal_actions` | action sets from grid counts |
| `never_optimal_on_grid_but_observed` | observed actions with zero grid-optimal points (flag for near-tie / sampling / grid-resolution cases) |
| `never_observed_but_optimal_on_grid` | grid-optimal actions never selected in seed 0 (key reachable actions not exercised) |
| `observed_and_grid_optimal_actions`, `observed_grid_optimal_count` | intersection and count |
| `grid_optimal_observed_fraction` | `|observed ∩ grid_optimal| / |grid_optimal|` |
| `observed_actions_grid_optimal_fraction` | `|observed ∩ grid_optimal| / |observed|` |

No NLP or action-name parsing is used; "key action exercised" is represented
simply by the observed and grid-optimal action sets above.

### 2.3 Aggregate fields and exact results

`aggregates` contains the corpus histograms and means, explicit flag lists,
and per-group breakdowns under `groups` keyed by section in publication order.
Exact results:

| Metric | Value |
| --- | ---: |
| Models | 46 |
| Grid points per model | 231 |
| `n_optimal_actions` histogram (1 / 2 / 3) | **0 / 25 / 21** |
| `n_best_ig_actions` histogram (1 / 2 / 3) | **0 / 23 / 23** |
| Mean `n_optimal_actions` | 2.4565 |
| Mean `simplex_action_entropy_normalized` | 0.6963 |
| Mean `n_best_ig_actions` | 2.5000 |
| Total tie points / models with ties | 0 / none |
| Models with effectively single optimal action (`n_optimal_actions < 2`) | none |
| Models with an action never optimal on grid but observed | none |
| Models with an action grid-optimal but never observed | **M20** (`u1`) |
| Observed distinct-action histogram (1 / 2 / 3) | **0 / 26 / 20** |
| Observed unused-action count histogram (0 / 1 / 2 / 3) | 20 / 26 / 0 / 0 |
| Mean observed distinct actions | 2.4348 |
| Mean grid-optimal observed fraction | 0.9928 |
| Mean observed-actions grid-optimal fraction | 1.0000 |

Interpretation of the flags:

- **No model collapses to a single grid-optimal action**, and **every observed
  seed-0 action is policy-optimal somewhere on the 0.05 grid**
  (`never_optimal_on_grid_but_observed` is empty for all 46). Thus there is no
  case observed only because of sampling/tie noise at the committed grid.
- **25 models have exactly two grid-optimal actions and 21 have all three**,
  matching the scientific audit's 25/21 split. The 25 two-action models are
  effectively two-action POMDPs: one action is never policy-optimal anywhere
  on the grid (and never observed).
- **M20 is the only model with a grid-optimal action that is not exercised.**
  Its policy grid counts are `[5, 21, 205]` (u0/u1/u2), so `u1` ("AI-generate
  alternatives") is policy-optimal at 21/231 grid beliefs (including near the
  pure `s0` corner) but is never selected in the seed-0 rollout (`observed =
  [4, 0, 6]`). Its `grid_optimal_observed_fraction` is 2/3; every other model
  has 1.0. This supports the red-team R6 diagnosis without changing any model.
- **Empty-vs-not flags:** `models_with_zero_grid_optimal_but_observed` is the
  same empty list as `models_with_never_optimal_on_grid_but_observed`; there
  are no such models.

**M20 count note vs the scientific audit.** The scientific red-team report
states that `u1` is optimal in 19/231 grid beliefs. That count is the argmax of
`EU + IG` *ignoring the habit prior `E`*: M20 has `E = [0.40, 0.35, 0.25]`, and
raw `neg_efe` argmax gives counts `[4, 19, 208]`. Including `E` in the policy
probability, as this analysis does and as the recorded policy does, shifts two
near-tie grid points and gives `[5, 21, 205]`. Both agree on the substantive
point: `u1` is optimal in a small corner and is never selected from the rollout
beliefs. The committed rollouts select policy argmax at every step (red-team
R10), so M20's omission is a prior/reachability issue, not sampling noise.

**Other named models.**

- **M33:** grid counts `[0, 171, 60]`, best-IG `[0, 164, 67]`, observed
  `[0, 6, 2]`; `u0` is never policy-optimal and never observed.
  `n_optimal_actions = 2`, normalized entropy 0.521. Consistent with the
  red-team's note that `u0` is dominated; its seed-4 gate fragility is a
  trajectory/max-share issue, not a missing grid-optimal action.
- **M45:** grid counts `[38, 50, 143]`, best-IG `[139, 14, 78]`, observed
  `[4, 4, 4]`; all three actions are grid-optimal and all are exercised;
  normalized entropy 0.842. The near-tie at the prior `D` noted by the model
  audit does not prevent all three actions from being optimal in distinct
  belief regions.

**By section group:**

| Section | Models | n_optimal 1/2/3 | Best-IG 1/2/3 | Mean n_opt | Mean entropy | Observed distinct 1/2/3 | Unexercised grid-optimal |
| --- | ---: | --- | --- | ---: | ---: | --- | --- |
| Intelligence Gets Physical | 5 | 0 / 0 / 5 | 0 / 0 / 5 | 3.000 | 0.970 | 0 / 0 / 5 | none |
| The Company That Learns | 8 | 0 / 4 / 4 | 0 / 1 / 7 | 2.500 | 0.691 | 0 / 4 / 4 | none |
| Life, Reengineered | 8 | 0 / 3 / 5 | 0 / 4 / 4 | 2.625 | 0.705 | 0 / 4 / 4 | M20 (`u1`) |
| Trust Under Fire | 7 | 0 / 4 / 3 | 0 / 4 / 3 | 2.429 | 0.665 | 0 / 4 / 3 | none |
| The New Founder Class | 8 | 0 / 8 / 0 | 0 / 8 / 0 | 2.000 | 0.590 | 0 / 8 / 0 | none |
| What We Buy, Watch, and Play | 10 | 0 / 6 / 4 | 0 / 6 / 4 | 2.400 | 0.664 | 0 / 6 / 4 | none |

### 2.4 `state_contingency_summary.json` schema

Top-level keys: `schema_version` (`"1.0"`), `generated_at` (UTC, the only
volatile field ignored by `--check`), `source`, `thresholds_or_definitions`,
`models` (keyed by code), `aggregates`, and `groups` (keyed by section).
Per-model and aggregate keys are listed in §§2.2–2.3; `thresholds_or_definitions`
records the grid step, tie tolerance, argmax/entropy definitions, and the
explicit statement that this is a diagnostic, not a gate.

## 3. Scale-free payoff metrics and paired v1–v2 comparison

### 3.1 Formulas

For a model with preference vector `C` and raw metrics from its version's
summary:

```
c_min = min(C)
c_max = max(C)
c_range = c_max - c_min          (validated > 0)
c_mean = mean(C)
PG_norm = preference_gain_raw / c_range
EU_quantile = (chosen_eu_raw - c_min) / c_range
```

`PG_norm` is preference gain divided by the model's own payoff scale; `EU_q`
locates the mean chosen expected utility on the model's `[min C, max C]` scale.
Raw EU and preference gain remain in `*_raw` fields for context only.

Paired statistics use the common v3 paired protocol
(`robustness.paired_statistics`, `resamples = 10000`, fixed RNG seed
`20261224`, fresh `random.Random` stream per metric, linear-interpolated
percentile 95% interval). Differences are **v2_refined − v1_baseline**;
`n_up`/`n_down`/`n_tie` count positive/negative/zero differences with a
`1e-15` tolerance; `standardized_paired_effect = mean_diff / sample_sd_diff`
(`ddof = 1`); `hedges_g = effect * (1 - 3 / (4(n-1) - 1))`. These are
descriptive summaries of the fixed 46-model corpus, not population inference.

### 3.2 Exact paired results (n = 46)

| Metric | v1 mean | v2 mean | Mean diff (v2−v1) | SD diff | Bootstrap 95% CI | Up / Down / Tie | dz | Hedges g |
| --- | ---: | ---: | ---: | ---: | --- | --- | ---: | ---: |
| `preference_gain_normalized` | 0.252713 | 0.209239 | **−0.043474** | 0.054803 | **[−0.059246, −0.028301]** | **10 / 36 / 0** | −0.7933 | −0.7800 |
| `chosen_eu_quantile` | 0.741248 | 0.661534 | **−0.079714** | 0.056062 | **[−0.096006, −0.063619]** | **2 / 44 / 0** | −1.4219 | −1.3981 |
| `preference_gain_raw` | 1.128215 | 0.841476 | −0.286739 | 0.342039 | [−0.385748, −0.195137] | 8 / 38 / 0 | −0.8383 | −0.8243 |
| `chosen_eu_raw` | 1.097107 | 0.661766 | −0.435340 | 0.326911 | [−0.531663, −0.342978] | 3 / 43 / 0 | −1.3317 | −1.3094 |
| `c_range` | 4.398913 | 4.015217 | −0.383696 | 0.739725 | [−0.605005, −0.187603] | 4 / 22 / 20 | −0.5187 | −0.5100 |

All expected red-team R2 headline numbers are reproduced exactly: mean `C`
range 4.399 → 4.015; normalized PG 0.253 → 0.209; quantile EU 0.741 → 0.662;
PG_norm down in 36/46 and up in 10/46; quantile EU down in 44/46 and up in
2/46; raw PG down 38/46 and raw EU down 43/46 (seed 0). The paired effect for
the scale-free metrics is negative with bootstrap intervals excluding zero.

### 3.3 Decomposition of the raw preference-gain drop

Define `PG = c_range * PG_norm`. With `R_v = c_range_v` and `N_v = PG_norm_v`:

```
raw_drop = mean(PG_2 - PG_1) = -0.286739
counterfactual = mean(R_1 * N_2) = 0.925929
within_model_normalized_contribution = mean(R_1 * (N_2 - N_1)) = -0.202286  (70.5% of raw_drop)
c_scale_contribution = mean((R_2 - R_1) * N_2) = -0.084453                  (29.5% of raw_drop)
```

These two terms sum exactly to `raw_drop`. An alternative ordering gives
`c_scale_alt = mean((R_2 - R_1) * N_1) = -0.113151` (39.5%),
`within_alt = mean(R_2 * (N_2 - N_1)) = -0.173588` (60.5%); the Shapley
average of the two scale terms is `-0.098802` (34.5%). The correlation of
`ΔPG_raw` with `ΔC_range` is **0.7108**. The suggested formula
`mean((R_1 - R_2) * N_2)` equals **+0.084453** (the positive amount by which
`C` compression lowered raw PG relative to holding v1 scale). Thus the
direction and smaller scale-free trade-off are robust, but **under any
ordering only ~30–39% of the raw mean PG drop is attributable to the `C`
rescale**, while ~60–70% is the within-model normalized change.

> **Discrepancy with the red-team wording.** `docs/red_team_science.md` R2
> reports the same three levels (raw 1.128 → counterfactual 0.926 → refined
> 0.841) and the same components (−0.202 and −0.084, 70%/30%), but labels
> −0.202 the "scale contribution" and −0.084 the "within-model normalized
> contribution". Given its own definition ("holding v2's normalized PG at v1's
> C scale gives a mean of 0.926"), the baseline→counterfactual change −0.202
> changes only normalized PG while holding `C` fixed, so it is the within-model
> normalized/behavioral component; the counterfactual→refined change −0.084
> changes only `C` range, so it is the scale component. The numbers and the
> qualitative warning about raw units are correct; the attribution labels are
> reversed in the audit prose. Both orderings and the Shapley split are stored
> in `decomposition` so a paper can state the attribution without ambiguity.

`C` range changed between v1 and v2 in 26/46 models: **22 compressed** (M01,
M02, M03, M04, M05, M06, M07, M08, M09, M10, M11, M13, M14, M25, M26, M27,
M29, M30, M33, M37, M39, M45), **4 expanded** (M28, M38, M40, M42), and 20 were
unchanged. The largest compressions include M01 (4.00 → 2.29), M02 (5.00 →
2.30), M03 (4.50 → 2.28), M25 (5.00 → 3.80), and M45 (4.80 → 3.70). Per-model
values are in Appendix B and in `evidence/normalized_metrics_summary.json`.

### 3.4 `normalized_metrics_summary.json` schema

Top-level keys:

- `schema_version`: `"1.0"`;
- `generated_at`: UTC timestamp (ignored by `--check`);
- `source`: `baseline_label`, `refined_label`, `v1_models_git_ref` (full SHA),
  `v1_models_git_ref_requested`, `v1_c_source`, `v1_c_fallback_used`,
  `v2_c_source`, `c_range_source`, `metrics_source_v1`, `metrics_source_v2`,
  `evidence_dir`, `baseline_summary_sha256`, `refined_summary_sha256`,
  `bootstrap_resamples`, `bootstrap_rng_seed`, plus fallback fields when used;
- `models`: per-code `{"v1": {...}, "v2": {...}}` with `c_min`, `c_max`,
  `c_range`, `c_mean`, `preference_gain_raw`, `preference_gain_normalized`,
  `chosen_eu_raw`, `chosen_eu_quantile`;
- `paired`: keyed by `preference_gain_normalized`, `chosen_eu_quantile`,
  `preference_gain_raw`, `chosen_eu_raw`, `c_range`; each block contains `n`,
  `baseline_mean`, `refined_mean`, `mean_diff`, `sd_diff`, `bootstrap_ci_95`,
  `n_positive`/`n_zero`/`n_negative` with aliases `n_up`/`n_tie`/`n_down`,
  `standardized_paired_effect`, `hedges_g`, `effect_formula`, `resamples`,
  `rng_seed`, `field`;
- `decomposition`: formulas and values from §3.3;
- `v1_c_ranges_fallback`: `{code: {c_min, c_max, c_range, c_mean}}` for all
  46 models;
- `notes`: caveat strings.

## 4. Commands, tests, and verification

Environment: the project venv (stdlib + PyYAML + pytest + ruff) is sufficient;
no NumPy or GNN import is needed by the module or tests. The commands below use
the GNN checkout Python, which also provides pytest and ruff.

```sh
export GNN_HOME=/Volumes/GitVault/Username/ActiveInferenceInstitute/Public/Generalized_Notation_Notation
PY="$GNN_HOME/.venv/bin/python"

# Generate both committed evidence files (defaults: simplex_step=0.05, git ref 00354ec)
"$PY" scripts/analyze_state_contingency.py --verbose

# Recompute and compare with committed JSON ignoring generated_at
"$PY" scripts/analyze_state_contingency.py --check

# State-contingency only
"$PY" scripts/analyze_state_contingency.py --skip-normalized --out /tmp/state.json

# Git unavailable: use committed fallback mapping for v1 C bounds
"$PY" scripts/analyze_state_contingency.py \
  --models-git-ref 00354ec \
  --v1-c-fallback evidence/normalized_metrics_summary.json

# Tests and lint
"$PY" -m pytest tests/test_state_contingency.py -q
"$PY" -m ruff check src/gnn_a16z_2027/state_contingency.py \
  scripts/analyze_state_contingency.py tests/test_state_contingency.py
```

Tests cover synthetic 3x3x3 matrices (231-point grid, known optimal-action and
tie pattern, observed/unexercised flags), normalized metric formulas, paired
bootstrap determinism and sign counts, v1 `C` parsing from a model fixture,
fallback mapping loading/building, JSON comparison ignoring volatile fields,
import without `gnn`/`numpy`, and real-repository checks on both committed JSON
files including direct recomputation of M01 from committed matrices.

## 5. Interpretation, limits, and guidance for the v3 paper/catalog

**What this supports.** The grid diagnostic establishes, independently of the
four gates, that 46/46 models have at least two policy-optimal actions somewhere
on the belief simplex and that 21/46 have all three. Every committed seed-0
action is policy-optimal at some grid belief, so the observed action switching
is belief/policy-driven rather than action-sampling or tie noise. For 45/46
models the observed action set covers all grid-optimal actions; only M20 leaves
a grid-optimal action (`u1`) unexercised. This makes the "state-contingent"
claim checkable per model: report `n_optimal_actions`, optimal-action
fractions/entropy, and the unexercised grid-optimal flag (M20) rather than
relying on `distinct_actions ≥ 2`. The section breakdown also shows the Founder
Class is uniformly two-action (8/8 with exactly two grid-optimal actions),
which is an honest structural limitation.

**What this does not support.** The grid is a diagnostic over the model's own
primitives, not a new gate and not evidence of empirical validity. It uses
`gamma = 16` (from `simulation.json`), seed-0 observed trajectories, 0.05 grid
resolution (231 points), and horizon-1 `EU + IG` with the model's own `E`, and
it treats tie tolerances deterministically. A grid point is not a reachable
rollout belief; conversely a policy-optimal action may be hard to reach (M20).
The policy includes `E`, which explains the 21 vs 19 M20 count relative to raw
`EU + IG`. Illustrative priors, cloned matrices (M31–M36), and horizon-1
dynamics remain the corpus limitations documented elsewhere.

**Guidance for v3 paper/catalog.**

- Replace "gate-independent state-contingency" wording with a precise
  description: "policy argmax over a 231-point belief simplex at `gamma = 16`";
  report the 46/46 ≥2 and 21/46 all-three counts alongside the caveat that
  "distinct actions ≥ 2" over the rollout is implied by `max share ≤ 0.80` and
  is not the same diagnostic.
- Add a per-model card line such as `Grid-optimal actions: u0/u1/u2
  (99/75/57 of 231); unexercised: none` and flag M20 explicitly (`u1` optimal
  in 21/231 grid beliefs, 0 observed actions; never exercised) until the model
  or its prose is revised.
- Report `PG_norm` and `EU_quantile` in the paired results table with sign
  counts and the bootstrap CI, not raw-nat means as a common unit. Disclose that
  26/46 models changed `C` range (22 compressed, 4 expanded) and include the
  per-model `C` range table or supplementary file.
- Use the normalized attribution (§3.3): under the stated counterfactual the
  raw PG drop is roughly 30% `C`-scale and 70% within-model normalized (Shapley
  scale share ≈34.5%); state that both decomposition orderings are available.
  Avoid repeating the red-team's swapped label attribution without noting it.
- Keep the 19 vs 21 M20 nuance in mind if citing the scientific audit: the 19
  count is raw `EU + IG` argmax; the recorded policy includes `E` and yields 21.
- Do not present bootstrap intervals as population confidence intervals: the
  46 models are a fixed authored corpus, and the paired resampling is
  descriptive.
- The JSON files are generated only by `scripts/analyze_state_contingency.py`;
  regenerate them after any model/evidence edit rather than hand-editing.

## Appendix A — Per-model state-contingency table (v2, 231 grid points)

| Model | Grid-optimal counts u0/u1/u2 | n opt | Norm. entropy | Best-IG counts u0/u1/u2 | Observed counts u0/u1/u2 | Unused | Unexercised grid-optimal |
| --- | --- | ---: | ---: | --- | --- | --- | --- |
| M01 | 99/75/57 | 3 | 0.977 | 131/67/33 | 4/2/6 | — | — |
| M02 | 96/70/65 | 3 | 0.986 | 113/91/27 | 4/3/7 | — | — |
| M03 | 96/70/65 | 3 | 0.986 | 129/81/21 | 4/3/9 | — | — |
| M04 | 112/44/75 | 3 | 0.939 | 116/42/73 | 5/5/4 | — | — |
| M05 | 110/60/61 | 3 | 0.960 | 135/74/22 | 5/4/9 | — | — |
| M06 | 82/95/54 | 3 | 0.977 | 27/125/79 | 12/4/4 | — | — |
| M07 | 62/103/66 | 3 | 0.975 | 0/89/142 | 3/5/4 | — | — |
| M08 | 0/51/180 | 2 | 0.481 | 68/10/153 | 0/4/8 | u0 | — |
| M09 | 0/69/162 | 2 | 0.555 | 74/7/150 | 0/4/8 | u0 | — |
| M10 | 57/0/174 | 2 | 0.509 | 65/64/102 | 4/0/8 | u1 | — |
| M11 | 0/12/219 | 2 | 0.186 | 67/10/154 | 0/4/8 | u0 | — |
| M12 | 47/109/75 | 3 | 0.950 | 2/87/142 | 3/3/6 | — | — |
| M13 | 33/120/78 | 3 | 0.896 | 124/55/52 | 7/4/1 | — | — |
| M14 | 39/68/124 | 3 | 0.905 | 99/0/132 | 5/3/4 | — | — |
| M15 | 51/48/132 | 3 | 0.892 | 21/28/182 | 3/5/4 | — | — |
| M16 | 0/141/90 | 2 | 0.609 | 65/0/166 | 0/6/6 | u0 | — |
| M17 | 0/151/80 | 2 | 0.587 | 27/0/204 | 0/7/5 | u0 | — |
| M18 | 55/40/136 | 3 | 0.871 | 43/145/43 | 3/4/5 | — | — |
| M19 | 18/71/142 | 3 | 0.783 | 125/15/91 | 4/2/6 | — | — |
| M20 | 5/21/205 | 3 | 0.370 | 156/20/55 | 4/0/6 | u1 | u1 |
| M21 | 0/128/103 | 2 | 0.626 | 141/0/90 | 0/14/6 | u0 | — |
| M22 | 0/98/133 | 2 | 0.620 | 117/0/114 | 0/5/7 | u0 | — |
| M23 | 3/124/104 | 3 | 0.682 | 182/1/48 | 4/3/5 | — | — |
| M24 | 0/214/17 | 2 | 0.239 | 144/0/87 | 0/7/9 | u0 | — |
| M25 | 32/86/113 | 3 | 0.902 | 44/169/18 | 3/4/5 | — | — |
| M26 | 46/80/105 | 3 | 0.953 | 32/67/132 | 2/8/4 | — | — |
| M27 | 0/109/122 | 2 | 0.629 | 107/0/124 | 0/7/3 | u0 | — |
| M28 | 0/103/128 | 2 | 0.626 | 188/0/43 | 0/7/3 | u0 | — |
| M29 | 0/85/146 | 2 | 0.599 | 185/0/46 | 0/12/6 | u0 | — |
| M30 | 0/104/127 | 2 | 0.626 | 126/0/105 | 0/10/6 | u0 | — |
| M31 | 0/148/83 | 2 | 0.594 | 90/0/141 | 0/6/6 | u0 | — |
| M32 | 0/154/77 | 2 | 0.579 | 90/0/141 | 0/5/5 | u0 | — |
| M33 | 0/171/60 | 2 | 0.521 | 0/164/67 | 0/6/2 | u0 | — |
| M34 | 0/152/79 | 2 | 0.585 | 90/0/141 | 0/8/6 | u0 | — |
| M35 | 0/140/91 | 2 | 0.610 | 90/0/141 | 0/10/6 | u0 | — |
| M36 | 0/144/87 | 2 | 0.603 | 90/0/141 | 0/5/4 | u0 | — |
| M37 | 0/175/56 | 2 | 0.504 | 33/0/198 | 0/9/3 | u0 | — |
| M38 | 0/169/62 | 2 | 0.529 | 27/0/204 | 0/5/5 | u0 | — |
| M39 | 0/166/65 | 2 | 0.541 | 33/0/198 | 0/8/4 | u0 | — |
| M40 | 75/0/156 | 2 | 0.574 | 0/17/214 | 5/0/10 | u1 | — |
| M41 | 0/190/41 | 2 | 0.426 | 27/0/204 | 0/8/4 | u0 | — |
| M42 | 0/192/39 | 2 | 0.413 | 30/0/201 | 0/10/4 | u0 | — |
| M43 | 72/101/58 | 3 | 0.976 | 17/116/98 | 4/2/6 | — | — |
| M44 | 50/133/48 | 3 | 0.888 | 24/100/107 | 2/5/5 | — | — |
| M45 | 38/50/143 | 3 | 0.842 | 139/14/78 | 4/4/4 | — | — |
| M46 | 46/74/111 | 3 | 0.945 | 129/19/83 | 4/4/4 | — | — |

## Appendix B — Per-model normalized metrics table (v1 vs v2)

| Model | v1 C range | v2 C range | v1 PG_norm | v2 PG_norm | v1 EU quantile | v2 EU quantile |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | 4.00 | 2.29 | 0.2692 | 0.1611 | 0.7594 | 0.6033 |
| M02 | 5.00 | 2.30 | 0.3179 | 0.1645 | 0.7217 | 0.6137 |
| M03 | 4.50 | 2.28 | 0.2932 | 0.2487 | 0.6966 | 0.6220 |
| M04 | 4.40 | 2.30 | 0.2170 | 0.2346 | 0.7580 | 0.6225 |
| M05 | 4.20 | 2.23 | 0.3902 | 0.2932 | 0.7436 | 0.6512 |
| M06 | 4.40 | 2.45 | 0.4078 | 0.3256 | 0.7277 | 0.6501 |
| M07 | 4.50 | 4.40 | 0.2642 | 0.1569 | 0.7137 | 0.6331 |
| M08 | 4.80 | 4.50 | 0.2108 | 0.1638 | 0.7395 | 0.5621 |
| M09 | 4.50 | 4.40 | 0.2115 | 0.2033 | 0.7563 | 0.6278 |
| M10 | 4.80 | 4.70 | 0.2809 | 0.2250 | 0.7742 | 0.5867 |
| M11 | 4.70 | 4.40 | 0.2474 | 0.1592 | 0.7422 | 0.5851 |
| M12 | 4.60 | 4.60 | 0.2958 | 0.2424 | 0.7728 | 0.6257 |
| M13 | 3.80 | 3.00 | 0.1996 | 0.1464 | 0.8157 | 0.7789 |
| M14 | 3.50 | 3.40 | 0.2121 | 0.2072 | 0.7158 | 0.6631 |
| M15 | 3.50 | 3.50 | 0.2212 | 0.2570 | 0.5942 | 0.6835 |
| M16 | 3.50 | 3.50 | 0.2593 | 0.2134 | 0.7376 | 0.6870 |
| M17 | 2.90 | 2.90 | 0.2158 | 0.2644 | 0.7349 | 0.7451 |
| M18 | 3.00 | 3.00 | 0.1906 | 0.1625 | 0.7145 | 0.6965 |
| M19 | 4.50 | 4.50 | 0.2417 | 0.1767 | 0.8032 | 0.6937 |
| M20 | 5.00 | 5.00 | 0.2215 | 0.2380 | 0.7551 | 0.6864 |
| M21 | 4.00 | 4.00 | 0.3467 | 0.3318 | 0.7866 | 0.7382 |
| M22 | 5.00 | 5.00 | 0.2186 | 0.1894 | 0.7883 | 0.7003 |
| M23 | 4.00 | 4.00 | 0.1878 | 0.1625 | 0.8105 | 0.7553 |
| M24 | 5.00 | 5.00 | 0.2513 | 0.2553 | 0.7454 | 0.7451 |
| M25 | 5.00 | 3.80 | 0.2526 | 0.1473 | 0.7754 | 0.6707 |
| M26 | 4.90 | 4.60 | 0.2493 | 0.2618 | 0.7377 | 0.7311 |
| M27 | 5.00 | 4.80 | 0.2136 | 0.1950 | 0.7699 | 0.6989 |
| M28 | 4.20 | 4.40 | 0.1913 | 0.2176 | 0.7603 | 0.7306 |
| M29 | 5.00 | 4.60 | 0.3678 | 0.2884 | 0.7342 | 0.7083 |
| M30 | 5.20 | 5.00 | 0.2731 | 0.2504 | 0.7057 | 0.6939 |
| M31 | 4.50 | 4.50 | 0.1883 | 0.1335 | 0.7104 | 0.6784 |
| M32 | 4.80 | 4.80 | 0.2863 | 0.1841 | 0.7755 | 0.6844 |
| M33 | 5.10 | 4.80 | 0.3089 | 0.2248 | 0.7352 | 0.5887 |
| M34 | 4.90 | 4.90 | 0.4098 | 0.2557 | 0.7515 | 0.6950 |
| M35 | 4.90 | 4.90 | 0.4992 | 0.3033 | 0.7772 | 0.6513 |
| M36 | 4.65 | 4.65 | 0.2431 | 0.1678 | 0.7336 | 0.6467 |
| M37 | 4.50 | 4.30 | 0.2054 | 0.1813 | 0.7272 | 0.6081 |
| M38 | 4.60 | 4.90 | 0.2624 | 0.3092 | 0.7292 | 0.6801 |
| M39 | 4.40 | 4.30 | 0.1687 | 0.1381 | 0.6645 | 0.6200 |
| M40 | 4.20 | 4.30 | 0.2597 | 0.2706 | 0.7645 | 0.6173 |
| M41 | 4.90 | 4.90 | 0.1444 | 0.1143 | 0.7048 | 0.6406 |
| M42 | 4.20 | 4.40 | 0.2894 | 0.2316 | 0.7626 | 0.6666 |
| M43 | 3.80 | 3.80 | 0.2013 | 0.1180 | 0.7892 | 0.6447 |
| M44 | 3.40 | 3.40 | 0.0197 | 0.0638 | 0.6126 | 0.5871 |
| M45 | 4.80 | 3.70 | 0.2270 | 0.2244 | 0.6813 | 0.5649 |
| M46 | 3.30 | 3.30 | 0.1914 | 0.1611 | 0.7874 | 0.6667 |
