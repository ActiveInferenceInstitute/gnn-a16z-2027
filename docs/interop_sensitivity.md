# Interoperability robustness and sensitivity analysis (v6.0.0)

> **Epistemic status.** Everything in this document is a **descriptive sensitivity analysis of a mechanism demonstration** on 46 illustrative factored categorical POMDP models. Response rates measure how often a coupled downstream model's sampled action differs from its paired uncoupled baseline under the declared coupling and seeded runtime. They are a coarse action-disagreement indicator, not empirical effect sizes, forecasts, or population estimates; the seed blocks and horizons are not a statistical sampling design. Coverage 46/46 is enforced by construction.

The main run (`evidence/interop_results.json`) executes 11 chains and 63 chain-edge occurrences covering 46/46 models at T=24 with seeds 0–7. Legacy three-slot edge mappings are projected deterministically onto factored action counts and joint-observation ranges as documented in `docs/interoperability.md`. `scripts/run_interop_sensitivity.py` reruns the same chains under alternate seed blocks and horizons and confirms the default condition reproduces the committed results field by field.

## Conditions and headline results

| Condition | T | Seeds | Mean edge rate | Min edge | Max edge | Chain-rank ρ vs default | Degenerate edges |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| `default` | 24 | 0–7 | 0.106564 | 0.036458 | 0.203125 | 1.000 | 0/63 |
| `shifted_seeds` | 24 | 8–15 | 0.111524 | 0.020833 | 0.234375 | 0.845 | 0/63 |
| `short_horizon` | 12 | 0–7 | 0.106151 | 0.000000 | 0.208333 | 0.818 | 1/63 |
| `long_horizon` | 48 | 0–7 | 0.108218 | 0.041667 | 0.197917 | 0.900 | 0/63 |
| `third_seed_block` | 24 | 16–23 | 0.103505 | 0.031250 | 0.234375 | 0.836 | 0/63 |

Default confirmation: `committed_default_matches = true`. Across conditions, mean edge response rates span 0.1035–0.1115. Degenerate edges (rate 0 or 1) occur only in the short-horizon T=12 condition (1/63); all other conditions have 0/63. Chain-rank Spearman correlations versus default are shifted_seeds 0.845, short_horizon 0.818, long_horizon 0.900, third_seed_block 0.836.

## Reading

These rates establish that the declared ports and chains transmit signals into belief updating and action selection under the recorded one-step Active Inference runtime, and that corpus-level response levels are modest and fairly stable across independent seed blocks and horizons. Individual edges are noisy (one observation changes an edge rate by ~1/192 ≈ 0.0052) and chain rankings are only moderately stable across seed blocks. They do not establish causal influence between domains, policy-distribution divergence, or any empirical claim about the source essays. See `docs/interoperability.md` and `docs/claims_and_limits.md`.
