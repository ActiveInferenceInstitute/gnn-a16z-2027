# Robustness, sensitivity, and paired-effect analysis

This document defines the v3 robustness layer for the 46 Active Inference models
in `gnn-a16z-2027`. The layer is implemented in
`src/gnn_a16z_2027/robustness.py`, exposed by `scripts/run_robustness.py`, and
writes a single machine-readable artifact, `evidence/robustness_summary.json`.

The layer asks three separate questions:

1. **Multi-seed robustness** — do the v2 gate outcomes and diagnostics survive
   different random seeds?
2. **One-factor parameter sensitivity** — how much do gate outcomes and key
   metrics move when one ingredient of the illustrative model is perturbed?
3. **Paired baseline-vs-refined effects** — how do the frozen v1 and v2 summaries
   differ, model by model, with uncertainty summarized by bootstrap intervals?

> **Epistemic caveat.** Every number here describes illustrative 3x3x3
> categorical POMDPs under hand-authored priors. Nothing here is an empirical
> forecast, a calibration result, or evidence for an a16z *Big Ideas 2027*
> thesis. Seed variation, selected perturbations, and bootstrap intervals
> characterize these committed models only. See `docs/claims_and_limits.md` and
> `docs/active_inference_metrics.md`.

## 1. Inputs and provenance

Multi-seed and sensitivity modes use:

- `ideas/Mxx_<slug>/model.gnn.md` — parsed once per model with the live GNN
  parser (`gnn.render.pymdp.pymdp_renderer.parse_gnn_markdown`);
- the real PyMDP 1.0 simulator
  (`gnn.execute.pymdp.simulation.run_pymdp_simulation`);
- the same compact diagnostics as the official evidence
  (`gnn_a16z_2027.active_inference.compute_metrics`), not a reimplementation.

Seed 0 is compared field by field (tolerance `1e-5` on numeric fields; exact on
counts, checks, and booleans) against the committed official evidence in
`evidence/active_inference_summary.json`. Any mismatch is recorded in
`validation.seed0_mismatches`; the CLI prints it loudly and exits `1`. A mismatch
means the in-process route and the `gnn render` + generated-script route have
diverged and the robustness numbers must not be used until it is explained.

Paired mode uses only committed evidence and needs no GNN installation:

- `evidence/baseline_v1_active_inference.json` (label `v1_baseline`);
- `evidence/active_inference_summary.json` (label `v2_refined`).

The `source` block records the labels, SHA-256 hashes of both summaries, installed
GNN/PyMDP versions, the GNN checkout commit, the seeds, the conditions, and the
selected model codes. If the GNN package is not importable, versions fall back to
the values recorded in the committed evidence.

## 2. Multi-seed protocol

For every selected model and every seed in `0,1,2,3,4`:

- parse the model once;
- set `model_parameters.random_seed = seed` (the same override the official
  evidence route uses);
- keep the model's own `model_parameters.num_timesteps` and its gamma
  (`model_parameters.gamma`, or `16.0` when omitted);
- run the real PyMDP rollout and compute the compact diagnostics from
  `docs/active_inference_metrics.md`.

The four gate checks are unchanged from v2:

| Criterion | Threshold |
| --- | --- |
| `distinct_actions` | `>= 2` |
| `max_action_share` | `<= 0.80` |
| `preference_gain` | `> 0` |
| `efe_recomputed` | `<= 1e-2` |

Per model the summary reports:

- `pass_count` (0–5), `pass_rate`, `passes_all_seeds`;
- `metrics_by_seed` (compact metrics; no raw action/observation traces);
- `mean`, `std`, `min`, `max` of each numeric metric across the five seeds
  (population SD, `ddof=0`, because the five seeds are the complete fixed set);
- `distinct_action_histogram` and `distinct_actions_by_seed`;
- `gate_failures_by_seed` and `failing_gates_any_seed`;
- `worst_seed` — the seed with the most failed gates, tie-broken by fewest
  distinct actions, then lowest normalized action entropy, then lowest
  preference gain. Its full compact metrics are included.

The corpus summary contains `per_seed` aggregates, an `overall` block (model-seed
pass counts, pass-rate by seed, gate-failure counts, models passing all / any
seeds, action-diversity histogram over all model-seeds, means/std/min/max), and
`groups` keyed by Big Ideas section in publication order.

## 3. Sensitivity protocol (seed 0)

Each condition deep-copies the parsed spec, transforms only
`initialparameterization`, re-validates the matrices with
`validate_matrices`, and re-runs the seed-0 rollout. The unperturbed model is the
`baseline` condition. Notation: `A[o][s] = P(o | s)`,
`B[u][next][previous] = P(next | previous, u)`, `C[o]` log preference,
`D[s]` prior, `E[u]` policy prior.

| Condition | Exact transform | Interpretation |
| --- | --- | --- |
| `c_scale_0.5` | `C'[o] = 0.5 · C[o]` | Halve preference salience; ordering preserved. |
| `c_scale_1.5` | `C'[o] = 1.5 · C[o]` | Increase preference salience; ordering preserved. |
| `b_mix_uniform_0.2` | `B'[u,n,p] = 0.8 · B[u,n,p] + 0.2/3` | Transition noise / misspecification. |
| `a_mix_uniform_0.2` | `A'[o,s] = 0.8 · A[o,s] + 0.2/3` | Sensor noise. |
| `d_mix_uniform_0.3` | `D'[s] = 0.7 · D[s] + 0.3/3` | Diffuse initial prior (still sums to 1). |
| `gamma_8` | `model_parameters.gamma = 8.0` | Softer policy precision; matrices unchanged. |
| `gamma_32` | `model_parameters.gamma = 32.0` | Sharper policy precision; matrices unchanged. |

All mixing transforms preserve the stochastic normalization: `A` and `B` columns
remain 1, and `D` remains a probability vector. `C` is a log-preference vector and
is intentionally not normalized; scaling it preserves preference ordering and
sign. Every transformed matrix set is validated before simulation, and the
number of validation failures is recorded in
`validation.matrix_validation_errors`.

This is a **selected one-factor fragility screen**, not a full uncertainty
analysis. Conditions are not combined, no prior is placed over perturbations,
and the perturbations have no claim to being likely misspecifications.

Per condition the summary reports:

- `summary`: gate-pass count (sum of individual checks), pass rate, distinct
  action histogram, per-criterion gate pass rates, per-criterion failure counts,
  models preserving all four gates, and mean/std/min/max of numeric metrics;
- `models`: compact metrics per model plus `gates_passed`, `checks_lost`, and
  `delta_vs_baseline` for the ten delta metrics;
- `summary_comparison`: corpus-level gates passed, gate delta versus baseline,
  mean action entropy / preference gain / chosen EU / chosen IG, and their deltas;
- `fragile_models`: top 12 by the transparent screening score
  `10 · gates_lost_max + mean_abs_delta_action_entropy +
  mean_abs_delta_preference_gain`, where means are over the seven perturbations
  (each model's own baseline makes the baseline delta zero and is excluded from
  the shift means). The score is a heuristic for ordering, not a statistic.

## 4. Paired baseline-vs-refined analysis

Baseline (`v1_baseline`) and refined (`v2_refined`) summaries are joined by model
code; the default run pairs 46 models. For each metric in

`gate_pass` (1 if all four checks pass), `distinct_actions`,
`action_entropy_normalized`, `max_action_share`, `preference_gain`,
`mean_chosen_expected_utility`, `mean_chosen_info_gain`,
`mean_chosen_neg_efe`, `belief_entropy_reduction`,
`policy_entropy_normalized_mean`

the analysis reports:

- `n`, `baseline_mean`, `refined_mean`;
- `mean_diff = mean(refined − baseline)`;
- `sd_diff` — sample SD of the paired differences (`ddof=1`);
- `bootstrap_ci_95` — 95% percentile bootstrap interval of `mean_diff`, using
  10,000 resamples and RNG seed `20261224`, with linear interpolation between
  order statistics. Every metric starts the same RNG stream, so the same
  resample indices are used across metrics; the result is reproducible and
  independent of metric ordering;
- sign counts `n_positive`, `n_zero`, `n_negative` (zero tolerance `1e-15`);
- `standardized_paired_effect = mean_diff / sd_diff` (Cohen's dz-style
  descriptive quantity; `null` if `sd_diff` is zero);
- `hedges_g = standardized_paired_effect · (1 − 3/(4(n−1)−1))`, a small-sample
  descriptive adjustment. Neither quantity is a hypothesis test.

For the binary gate, the summary also reports `baseline_pass`, `refined_pass`,
the `gate_transitions` matrix (`fail_to_pass`, `pass_to_fail`, `both_pass`,
`both_fail`), and the exact two-sided McNemar/binomial p-value over discordant
pairs: with `b = fail_to_pass`, `c = pass_to_fail`,
`p = min(1, 2 · Σ_{k=0}^{min(b,c)} C(b+c, k) / 2^(b+c))`, and `p = 1` when
`b + c = 0`. This p-value is included for completeness and labelled exploratory.

**Interpretation limits.** The analysis is exploratory and descriptive: it was
not pre-registered, the thresholds were defined after v1 results were known, and
the 46 models are the fixed corpus rather than a random sample. The intervals
summarize bootstrap variability of this corpus; they are not population
confidence intervals. Paired effects on the gates are expected because the v2
refinement explicitly targeted action collapse; they are not independent
evidence about the source essays.

## 5. JSON schema

`evidence/robustness_summary.json` (`schema_version` `"1.0"`) has exactly these
top-level keys:

```
schema_version, generated_at, source, multiseed, sensitivity,
paired_analysis, validation
```

`source` contains `active_summary_label`, `baseline_label`,
`active_summary_sha256`, `baseline_summary_sha256`, `gnn_commit`, `gnn_version`,
`pymdp_version`, `evidence_gnn_version`, `evidence_gnn_commit`, `seeds`,
`conditions`, `modes`, `codes`, and the bootstrap settings.

`multiseed` contains `seeds`, `seed_override`, `horizon`, `gamma`, `per_seed`,
`overall`, `models`, and `groups`.

`sensitivity` contains `design` (baseline condition, conditions, seed,
perturbation formulas, note), `baseline_condition`, `conditions` (including the
`baseline` condition), `summary_comparison`, `fragile_models`, and `groups`.

`paired_analysis` contains `n`, `analysis_type`, `codes`,
`missing_baseline_codes`, `missing_refined_codes`, `bootstrap`, `metrics`,
`gate_transitions`, `mcnemar_or_binomial_p`, `gate_pass_note`, `units`, and
`caveats`.

`validation` contains `seed0_matches_official`,
`max_seed0_abs_difference`, `seed0_tolerance`, `seed0_mismatch_count`,
`seed0_mismatches`, `seed0_models_compared`, `matrix_validation_errors`,
`simulation_errors`, `total_simulations`, `runtime_seconds`,
`runtime_by_mode`, and `thresholds`.

The default full run performs `46 × (5 + 7) = 552` in-process PyMDP rollouts: 230
multi-seed baseline rollouts plus 322 new sensitivity rollouts. The sensitivity
`baseline` condition is served from the multi-seed seed-0 cache, so it is not
simulated twice. `validation.total_simulations` therefore equals 552 on a full
run. Partial runs (`--modes paired`, subsets of codes/seeds) record the smaller
counts honestly, and unrun blocks are present with explicit zero/`not run`
markers rather than fabricated values.

Action and observation traces are never stored; only compact metrics, counts,
and summaries are included.

## 6. Reproducing

Set the live GNN checkout and use its interpreter:

```sh
export GNN_HOME=/Volumes/GitVault/Username/ActiveInferenceInstitute/Public/Generalized_Notation_Notation
PY="$GNN_HOME/.venv/bin/python"

# Full analysis (default modes, seeds 0-4, writes evidence/robustness_summary.json)
PYTHONPATH=src "$PY" scripts/run_robustness.py --verbose

# Fast paired-only analysis (no GNN/PyMDP needed)
PYTHONPATH=src "$PY" scripts/run_robustness.py --modes paired

# Development subset
PYTHONPATH=src "$PY" scripts/run_robustness.py \
  --modes multiseed,sensitivity --codes M01,M02 --seeds 0,1 \
  --out /tmp/robustness-M01-M02.json --verbose

# Tests and lint
PYTHONPATH=src "$PY" -m pytest tests/test_robustness.py -q
"$PY" -m ruff check src/gnn_a16z_2027/robustness.py \
  scripts/run_robustness.py tests/test_robustness.py
```

The CLI reads committed evidence from `evidence/` and writes the summary through
`--out`; it never edits models, sections, or other evidence. The default command
is the only supported way to regenerate the committed
`evidence/robustness_summary.json`.

Runtime is dominated by PyMDP/JAX compilation and rollouts. On the reference M4
Pro workstation the committed full run took **499.3 s (8.3 min)** for 552
simulations: 189.2 s multi-seed, 309.6 s sensitivity, and 0.19 s paired. The
generated JSON records the exact wall time. Paired-only runs finish in well under
a second. `--seeds` controls the multi-seed mode; the sensitivity screen is always
evaluated at seed 0 (its baseline is reused from the multi-seed cache when seed 0
is included).

## 7. Results (default full run)

Numbers below are from the committed default run (552 simulations, 499.3 s).
They are descriptive summaries of this corpus, not confirmatory tests.

**Seed-0 agreement.** `validation.seed0_matches_official` is `true` for all 46
models; `max_seed0_abs_difference` is exactly `0.0` over all compared fields,
`matrix_validation_errors` and `simulation_errors` are `0`, and
`total_simulations` is `552`.

**Multi-seed (seeds 0–4).**

- 208 of 230 model-seeds passed all four gates (90.4%); 33 of 46 models passed
  all five seeds, and every model passed at least one seed.
- Pass counts by seed: seed 0: 46/46 (the official snapshot), seed 1: 40/46,
  seed 2: 42/46, seed 3: 44/46, seed 4: 36/46.
- The 13 models that failed at least one seed were M08–M13, M15, M16, M26, M33,
  M39, M40, and M41. All their failures were `max_action_share` (12 models, 21
  model-seeds) and/or `distinct_actions` (M08–M11, 5 model-seeds); M13 failed
  `preference_gain` on seed 4 only (1 model-seed). No model ever failed the EFE
  recomputation check.
- Across all 230 model-seeds the distinct-action histogram was 1 action: 5,
  2 actions: 135, 3 actions: 90; mean distinct actions 2.370, mean normalized
  action entropy 0.674, mean preference gain 1.378, mean chosen information gain
  0.277.
- Section pass rates ranged from 0.675 (`The Company That Learns`, 2/8 models
  passing all seeds) to 1.0 (`Intelligence Gets Physical`, 5/5). Full per-seed
  and per-group detail is in `multiseed`.

**Sensitivity (seed 0).** Baseline passes all 184 model-gates (46 models × 4).
`c_scale_0.5`, `c_scale_1.5`, `b_mix_uniform_0.2`, and `gamma_32` preserve all
184 gates and all 46 models. `a_mix_uniform_0.2` is the most disruptive condition
(−5 gates; 41/46 models preserve all gates), followed by `d_mix_uniform_0.3` and
`gamma_8` (−1 gate each; 45/46 models). Every gate loss is `max_action_share`;
`distinct_actions`, `preference_gain`, and `efe_recomputed` are never lost under
these perturbations. The five `a_mix_uniform_0.2` losses are M09, M11, M20, M37,
and M42; M11 also loses `max_action_share` under `d_mix_uniform_0.3`, and M37
under `gamma_8`.

Mean shifts mirror the intended mechanism: halving/doubling `C` salience moves
mean preference gain by −0.423/+0.425 with no gate loss; `a_mix_uniform_0.2`
lowers mean preference gain by 0.224 and mean action entropy by 0.043;
`d_mix_uniform_0.3` lowers mean preference gain by 0.130. The top fragility
screen entries are M20, M37, M42, M11, and M09 (each losing one gate under
sensor noise), while M38 shifts preference gain substantially (mean absolute
delta 0.331) without losing a gate.

**Paired v1 vs v2 (n = 46).**

- Gate pass: 7/46 baseline → 46/46 refined; transitions 39 fail→pass, 0
  pass→fail, 7 both-pass, 0 both-fail. Exploratory exact McNemar p = 3.6e-12.
- Distinct actions +1.087 (bootstrap 95% CI 0.913 to 1.261; 39 positive, 7 zero,
  0 negative), normalized action entropy +0.589 (0.519 to 0.658; 45/1/0), and
  maximum action share −0.362 (−0.405 to −0.318; 0/2/44).
- Mean chosen information gain +0.0748 (0.0567 to 0.0925; 39/0/7), while mean
  chosen expected utility fell −0.435 (−0.532 to −0.343; 3/0/43) and preference
  gain fell −0.287 (−0.386 to −0.195; 8/0/38). Refined preference gain remained
  positive for all 46 models at seed 0, but the margin is smaller.
- Belief entropy reduction moved −0.193 (−0.305 to −0.071; 11/0/35) and mean
  normalized policy entropy moved −0.0615 (−0.131 to +0.0064; 23/0/23), the only
  interval that includes zero.
- Descriptive standardized paired effects ranged from −2.42 (`max_action_share`)
  to +2.38 (`action_entropy_normalized`) in absolute magnitude; see
  `paired_analysis.metrics` for every interval, sign count, and effect.

## 8. How the v3 paper and catalog should cite this

- Cite the multi-seed result as seed stability of an illustrative model set, e.g.
  "across five seeds, X of 46 models passed every Active Inference gate; the
  remaining models failed gate Y on at least one seed." Do not describe the
  seeds as a sample from a data-generating process.
- Cite sensitivity as a selected one-factor fragility screen, naming the exact
  perturbations. Do not describe it as a global sensitivity analysis, a posterior
  predictive check, or a robustness guarantee.
- Cite paired effects as descriptive differences between two committed snapshots
  of the same 46 hand-authored models. Report bootstrap intervals as corpus
  summaries and label any McNemar/binomial p-value exploratory. Avoid
  "significant", "causal", and "validated".
- For per-model prose, use `multiseed.models.<code>` (pass count, worst seed,
  distinct-action histogram) and `sensitivity.conditions.<condition>.models.<code>`
  (gate loss and metric deltas). The catalog generator can read these fields
  directly if a future release chooses to surface robustness badges.
- Keep the v1 baseline file untouched; the robustness artifact is additive and
  reproducible from the commands above.

## 9. Limitations

- Seeds only vary PyMDP/JAX action and environment sampling; they do not vary
  the hand-authored priors. Five seeds are a small, fixed set.
- The perturbations are one-factor, additive-uniform mixes with arbitrary
  magnitudes (0.2/0.3) and two gamma values; they are not fitted, weighted, or
  exhaustive.
- The metrics are diagnostics of the model rollout, not of the source essay's
  real-world claim.
- Gate thresholds are modest by design and were chosen during the v2 refinement;
  sensitivity results inherit that post-hoc choice.
- Bootstrap intervals resample 46 paired model differences; they say nothing
  about other possible models or about population parameters.
- Paired mode reads the committed summaries, so its provenance is the provenance
  of those files, not a fresh simulation.
