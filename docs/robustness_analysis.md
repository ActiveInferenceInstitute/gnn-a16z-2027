# Robustness, multi-seed, and sensitivity analysis (v6.0.0)

This document summarizes the committed robustness layer in `evidence/robustness_summary.json` for the 46 illustrative factored categorical POMDP models (schema 2.0; two state factors, 2–4 observation modalities, 2–4 actions, composed joint state/observation spaces bounded at twelve). All numbers are descriptive consequences of hand-authored illustrative priors and fixed seeds, not empirical forecasts, calibration evidence, or population inferences.

> **Epistemic caveat.** Every number describes illustrative factored POMDP priors and seeded PyMDP rollouts. Multi-seed, sensitivity, and paired bootstrap results are exploratory and descriptive over this fixed authored corpus.

## 1. Multi-seed robustness (seeds 0–4)

- Models: 46; model-seed runs: 230; runs meeting all recorded criteria: 230 (100.0%).
- Models meeting criteria on every seed: 46/46; failing any gate on any seed: 0.
- Distinct-action histogram over model-seeds (1/2/3/4 actions): 0 / 112 / 113 / 5.
- Means across model-seeds: distinct actions 2.535, normalized action entropy 0.677, max action share 0.581, preference gain +1.426, chosen EU +0.778, chosen IG +0.321.

| Seed | Models meeting criteria | Distinct-action histogram (1/2/3/4) | Mean H | Mean max share | Mean PG |
| ---: | --- | --- | ---: | ---: | ---: |
| 0 | 46/46 | 0/19/26/1 | 0.705 | 0.567 | +1.026 |
| 1 | 46/46 | 0/23/22/1 | 0.655 | 0.603 | +1.446 |
| 2 | 46/46 | 0/20/25/1 | 0.702 | 0.564 | +1.244 |
| 3 | 46/46 | 0/21/24/1 | 0.688 | 0.576 | +1.134 |
| 4 | 46/46 | 0/29/16/1 | 0.636 | 0.596 | +2.280 |

Seed 0 is the design snapshot; seeds 1–4 are held-out probes. Five fixed seeds vary only sampling streams for fixed hand-authored priors; they are not a random sample.

## 2. One-factor sensitivity screen (seed 0)

Each condition perturbs one ingredient at seed 0: C scaled by 0.5/1.5, A/B/D mixed toward uniform at weight 0.2/0.2/0.3, and gamma set to 8/32. This is a selected fragility screen, not a global sensitivity analysis.

| Condition | Checks met | Models preserving all criteria | Failing models (criteria lost) | Mean H | Mean PG |
| --- | ---: | ---: | --- | ---: | ---: |
| `baseline` | 184/184 | 46/46 | — | 0.705 | +1.026 |
| `c_scale_0.5` | 181/184 | 43/46 | M01 (max_action_share); M10 (preference_gain); M18 (max_action_share) | 0.680 | +0.500 |
| `c_scale_1.5` | 184/184 | 46/46 | — | 0.687 | +1.546 |
| `b_mix_uniform_0.2` | 183/184 | 45/46 | M01 (max_action_share) | 0.674 | +0.952 |
| `a_mix_uniform_0.2` | 179/184 | 41/46 | M01 (max_action_share); M16 (max_action_share); M23 (preference_gain); M25 (max_action_share); M43 (max_action_share) | 0.649 | +0.639 |
| `d_mix_uniform_0.3` | 182/184 | 44/46 | M25 (max_action_share); M41 (preference_gain) | 0.687 | +0.799 |
| `gamma_8` | 183/184 | 45/46 | M01 (max_action_share) | 0.694 | +1.046 |
| `gamma_32` | 184/184 | 46/46 | — | 0.687 | +1.015 |

## 3. Paired baseline comparison (descriptive)

Paired v1 baseline vs refined differences over n = 46; gate transitions: fail→pass 39, pass→fail 0, both pass 7, both fail 0 (exploratory exact McNemar/binomial p = 3.64e-12).

| Metric | v1 mean | Refined mean | Mean diff | 95% bootstrap CI | Up / Down / Tie |
| --- | ---: | ---: | ---: | --- | --- |
| `gate_pass` | 0.1522 | 1.0000 | +0.8478 | [0.7391, 0.9348] | n/a/n/a/n/a |
| `distinct_actions` | 1.3478 | 2.6087 | +1.2609 | [1.0652, 1.4565] | n/a/n/a/n/a |
| `action_entropy_normalized` | 0.1537 | 0.7054 | +0.5517 | [0.4680, 0.6321] | n/a/n/a/n/a |
| `max_action_share` | 0.9192 | 0.5673 | -0.3519 | [-0.4075, -0.2929] | n/a/n/a/n/a |
| `preference_gain` | 1.1282 | 1.0256 | -0.1026 | [-0.2247, 0.0264] | n/a/n/a/n/a |
| `mean_chosen_expected_utility` | 1.0971 | 0.7123 | -0.3848 | [-0.5175, -0.2556] | n/a/n/a/n/a |
| `mean_chosen_info_gain` | 0.2183 | 0.3208 | +0.1025 | [0.0785, 0.1278] | n/a/n/a/n/a |
| `mean_chosen_neg_efe` | 1.3154 | 1.0331 | -0.2823 | [-0.4147, -0.1528] | n/a/n/a/n/a |
| `belief_entropy_reduction` | 0.1702 | 0.0074 | -0.1627 | [-0.2735, -0.0482] | n/a/n/a/n/a |
| `policy_entropy_normalized_mean` | 0.3482 | 0.3592 | +0.0110 | [-0.0676, 0.0889] | n/a/n/a/n/a |

See `docs/state_contingency_analysis.md` for scale-free payoff metrics and `docs/claims_and_limits.md` for scope. The paired bootstrap resamples the fixed authored corpus and is exploratory, not a population confidence interval.
