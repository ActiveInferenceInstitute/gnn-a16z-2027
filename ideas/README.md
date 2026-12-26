<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# Ideas — a16z Big Ideas 2027 as GNN models

> **Generated catalog (v3).** This file is generated from [`corpus/ideas.yaml`](../corpus/ideas.yaml),
> each idea's `section.yaml`, and committed v3 evidence under `evidence/` by
> `scripts/build_repo.py`. Do not edit it by hand. Regenerate with
> `python scripts/build_repo.py`; check drift with `python scripts/build_repo.py --check`.

All 46 contributions in a16z's *Big Ideas 2027* (Part 1: 21, Part 2: 25) have one
directory each: a standalone 3x3x3 categorical POMDP (`model.gnn.md`), a structured
section (`section.yaml`), and a generated overview (`README.md`) with the v3 Active
Inference reading, instantiated equations, worked t=0 example, and v3 evidence. Each model
is an illustrative formalization of the contribution's decision structure, not an
empirical forecast or a test of the thesis (see
[`docs/claims_and_limits.md`](../docs/claims_and_limits.md)).

## Counts

### By part

| Part | Part title | Ideas |
| ---: | --- | ---: |
| 1 | Big Ideas 2027: Part 1 | 21 |
| 2 | Big Ideas 2027: Part 2 | 25 |
| **Total** |  | **46** |

### By section group

| Part | Section group | Ideas | Codes |
| ---: | --- | ---: | --- |
| 1 | Intelligence Gets Physical | 5 | M01–M05 |
| 1 | The Company That Learns | 8 | M06–M13 |
| 1 | Life, Reengineered | 8 | M14–M21 |
| 2 | Trust Under Fire | 7 | M22–M28 |
| 2 | The New Founder Class | 8 | M29–M36 |
| 2 | What We Buy, Watch, and Play | 10 | M37–M46 |
| **Total** |  | **46** | **M01–M46** |

## Active inference at a glance

| Diagnostic | v1 baseline | v3 refined (seed 0) |
| --- | ---: | ---: |
| Models evaluated | 46 | 46 |
| Models meeting recorded criteria (seed 0) | 7 | 46 |
| Distinct actions 1 / 2 / 3 | 30 / 16 / 0 | 0 / 20 / 26 |
| Mean distinct actions | 1.348 | 2.565 |
| Mean normalized action entropy | 0.154 | 0.753 |
| Mean max single-action share | 0.919 | 0.557 |
| Mean preference gain (raw nats) | 1.128 | 0.656 |
| Mean chosen expected utility (raw nats) | 1.097 | 0.505 |
| Mean chosen information gain (IG) | 0.218 | 0.221 |
| Mean belief entropy reduction (initial - final) | 0.170 | -0.161 |
| Max EFE recomputation error | 3.82e-07 | 3.66e-07 |

Caveat: these are diagnostics of illustrative 3x3x3 models under seed-0 PyMDP
rollouts, not empirical validation, forecasts, or tests of any Big Idea. Threshold-guided
refinement is model design: it shows the illustrative policy uses more than one action
and steers observations toward its stated preferences, and nothing about real-world
validity. The refined summary (`evidence/active_inference_summary.json`) retains the label
`v2_refined` for continuity and describes the v3-remediated refined family. Recorded
criteria are post-hoc design targets, not independent quality gates. Definitions:
[`docs/active_inference_metrics.md`](../docs/active_inference_metrics.md).

## V3 at a glance

### Baseline v1 → v3 seed-0 tradeoffs and scale-free metrics

| Metric | v1 baseline mean | v3 refined mean | Mean diff (v3 − v1) | Bootstrap 95% CI | Up / Down / Tie | Hedges g |
| --- | ---: | ---: | ---: | --- | --- | ---: |
| Normalized preference gain `PG / range(C)` | 0.2527 | 0.1473 | -0.1054 | [-0.129, -0.081] | 4 / 42 / 0 | -1.215 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.7412 | 0.5905 | -0.1507 | [-0.172, -0.129] | 0 / 46 / 0 | -1.966 |
| Preference range `max C - min C` (raw nats) | 4.3989 | 4.5087 | +0.1098 | [-0.135, 0.348] | 25 / 20 / 1 | 0.125 |

Raw preference gain (arbitrary per-model nats) moved from 1.128 to 0.656 (mean diff -0.472); raw chosen EU moved from 1.097 to 0.505. `C` range changed in 45/46 models (20 compressed, 25 expanded, 1 unchanged), so raw means mix behavioral change with payoff rescaling and are not a common-unit measure.

Decomposing the raw mean preference-gain drop (-0.472) on this regenerated evidence: within-model normalized contribution -0.467 (98.9%) and `C`-scale contribution -0.005 (1.1%); Shapley `C`-scale share 0.3% with correlation `0.457` between `ΔPG_raw` and `ΔC_range`. The direction of the trade-off (lower raw payoff, higher action diversity/information gain) is real in these units, but the scale-free values above are the comparable quantities. See [`docs/state_contingency_analysis.md`](../docs/state_contingency_analysis.md) and [`evidence/normalized_metrics_summary.json`](../evidence/normalized_metrics_summary.json).

Paired seed-0 recorded-criteria transitions (`v1_baseline` → refined): fail→pass 39, pass→fail 0, both pass 7, both fail 0; exploratory exact McNemar/binomial p = 3.64e-12. This is a descriptive comparison of two committed snapshots, not a hypothesis test.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 46/46 models across every seed (seeds 0–4): 230/230 model-seeds passed (100.0%; failing models: 0). Gate-failure counts across all model-seeds: distinct actions 0, max share 0, preference gain 0, EFE consistency 0. Distinct-action histogram over model-seeds: 1 action 0, 2 actions 115, 3 actions 115; means: distinct actions 2.500, normalized action entropy 0.723, max share 0.579, preference gain +1.053, chosen IG 0.221, chosen EU 0.560.

| Seed | Models meeting recorded criteria | Mean distinct actions | Mean normalized action entropy | Mean max action share | Mean preference gain |
| ---: | --- | ---: | ---: | ---: | ---: |
| 0 | 46/46 | 2.565 | 0.753 | 0.557 | +0.656 |
| 1 | 46/46 | 2.457 | 0.712 | 0.590 | +1.155 |
| 2 | 46/46 | 2.565 | 0.739 | 0.570 | +0.880 |
| 3 | 46/46 | 2.565 | 0.747 | 0.568 | +0.852 |
| 4 | 46/46 | 2.348 | 0.661 | 0.611 | +1.721 |

Seed-0 robustness validation against official evidence: matches = yes (max seed-0 abs difference 0.00e+00, tolerance 1.00e-05, compared 46 models); 552 simulations, 0 matrix validation errors, 0 simulation errors.

Seeds vary PyMDP/JAX sampling only, not the hand-authored priors. Five seeds are a small fixed set; seed 0 is the design snapshot and seeds 1–4 are evaluation seeds. This is not population inference. See [`docs/robustness_analysis.md`](../docs/robustness_analysis.md).

### One-factor sensitivity (seed 0)

| Condition | Checks met | Models preserving all criteria | Failing model (criteria lost) | Mean action entropy | Mean preference gain | Δ mean PG vs baseline |
| --- | ---: | ---: | --- | ---: | ---: | ---: |
| `baseline` | 184/184 | 46/46 | — | 0.753 | 0.656 | 0.000 |
| `c_scale_0.5` | 183/184 | 45/46 | M01 (max_action_share) | 0.721 | 0.321 | -0.335 |
| `c_scale_1.5` | 182/184 | 45/46 | M06 (distinct_actions, max_action_share) | 0.733 | 0.972 | +0.317 |
| `b_mix_uniform_0.2` | 183/184 | 45/46 | M17 (preference_gain) | 0.740 | 0.620 | -0.036 |
| `a_mix_uniform_0.2` | 176/184 | 39/46 | M06 (distinct_actions, max_action_share); M09 (max_action_share); M10 (preference_gain); M14 (preference_gain); M37 (preference_gain); M41 (preference_gain); M42 (max_action_share) | 0.728 | 0.424 | -0.232 |
| `d_mix_uniform_0.3` | 182/184 | 44/46 | M14 (preference_gain); M41 (preference_gain) | 0.735 | 0.523 | -0.133 |
| `gamma_8` | 184/184 | 46/46 | — | 0.735 | 0.649 | -0.007 |
| `gamma_32` | 183/184 | 45/46 | M06 (max_action_share) | 0.738 | 0.656 | 0.000 |

9 of 46 models lose at least one recorded criterion under a perturbation: `M01` under c_scale_0.5 (max_action_share); `M06` under c_scale_1.5 (distinct_actions, max_action_share), a_mix_uniform_0.2 (distinct_actions, max_action_share), gamma_32 (max_action_share); `M09` under a_mix_uniform_0.2 (max_action_share); `M10` under a_mix_uniform_0.2 (preference_gain); `M14` under a_mix_uniform_0.2 (preference_gain), d_mix_uniform_0.3 (preference_gain); `M17` under b_mix_uniform_0.2 (preference_gain); `M37` under a_mix_uniform_0.2 (preference_gain); `M41` under a_mix_uniform_0.2 (preference_gain), d_mix_uniform_0.3 (preference_gain); `M42` under a_mix_uniform_0.2 (max_action_share).

Fragility-screen top entries (heuristic ordering score, not a statistic): M06 (max criteria lost 2, screen score 20.371); M09 (max criteria lost 1, screen score 10.425); M42 (max criteria lost 1, screen score 10.328).

This is a selected one-factor fragility screen (C salience scaled, A/B/D mixed toward uniform, gamma overridden; seed 0), not a global sensitivity analysis, posterior predictive check, or robustness guarantee. See [`docs/robustness_analysis.md`](../docs/robustness_analysis.md).

### State contingency (belief-simplex grid)

| Statistic | Value |
| --- | --- |
| Models | 46 |
| Grid points per model | 231 |
| Grid-optimal actions per model (1 / 2 / 3) | 0 / 11 / 35 |
| Best-IG actions per model (1 / 2 / 3) | 1 / 20 / 25 |
| Mean grid-optimal actions | 2.761 |
| Mean normalized simplex action entropy | 0.762 |
| Mean best-IG actions | 2.522 |
| Observed distinct actions (1 / 2 / 3) | 0 / 20 / 26 |
| Models with an unused action in seed 0 | 20 (M01, M06–M07, M10, M12, M17, M19, M21–M24, M32–M38, M42, M44) |
| Models with an unexercised grid-optimal action | 9 (M01, M06–M07, M10, M12, M19, M23, M32–M33) |
| Mean fraction of observed actions that are grid-optimal | 1.000 |
| Mean fraction of grid-optimal actions observed | 0.935 |
| Total tie points across corpus | 0 |

In every model, each seed-0 observed action is policy-optimal somewhere on the grid; the mean fraction of observed actions that are grid-optimal is 1.000 and the mean fraction of grid-optimal actions observed at seed 0 is 0.935. Unused actions differ from grid-never-optimal actions in: M01, M06–M07, M10, M12, M19, M23, M32–M33. 20 models use two actions in seed 0: in 11 the unused action is never policy-optimal on the grid (a documented dominated foil), and in 9 it is grid-optimal somewhere on the simplex but unexercised at seed 0 (M01, M06–M07, M10, M12, M19, M23, M32–M33), while all three actions remain grid-optimal in 35 models. 9 models leave at least one grid-optimal action unexercised at seed 0 (M01, M06–M07, M10, M12, M19, M23, M32–M33).

Grid-optimal means policy-probability argmax over the uniform simplex grid (231 points) at each model's gamma and habit prior `E`; best-IG means expected state information gain argmax. This is a post-hoc diagnostic over model primitives, not a gate, reachability claim, or empirical validation. See [`docs/state_contingency_analysis.md`](../docs/state_contingency_analysis.md).

### Interoperability refreshed results and sensitivity

Refreshed default run: 11 chains (6 section loops + 5 spanning loops), 63 chain-edge occurrences, coverage 46/46 models (`chains_covering_all = yes`; coverage is enforced by construction, not an empirical finding). Mean edge response rate 0.0862 (min edge 0.0052, max edge 0.2448); chain-mean range 0.0378–0.1317; default horizon T = 24, seeds 0–7 (63 edge occurrences; 24 steps × 8 seeds paired per edge).

| Condition | T | Seeds | Mean edge response rate | Δ mean vs default | Min edge | Max edge | Spearman ρ vs default | Degenerate edges |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `default` | 24 | 0–7 | 0.0862 | 0.0000 | 0.0052 | 0.2448 | 1.000 | 0/63 |
| `shifted_seeds` | 24 | 8–15 | 0.0896 | +0.0034 | 0.0208 | 0.2240 | 0.791 | 0/63 |
| `short_horizon` | 12 | 0–7 | 0.0797 | -0.0065 | 0.0000 | 0.2812 | 0.936 | 2/63 |
| `long_horizon` | 48 | 0–7 | 0.0876 | +0.0014 | 0.0078 | 0.2266 | 0.864 | 0/63 |
| `third_seed_block` | 24 | 16–23 | 0.0870 | +0.0007 | 0.0104 | 0.2396 | 0.736 | 0/63 |

Default confirmation matches committed evidence: `committed_default_matches = yes`; all conditions run: yes coverage / yes chains / yes edges; 63/63 edges remain strictly between 0 and 1 in the default condition and degenerate-edge count is zero across all conditions: no.

Seed-block stability at T = 24: seed-block condition means `default` 0.0862, `shifted_seeds` 0.0896, `third_seed_block` 0.0870; chain-rank Spearman ρ vs default `shifted_seeds` 0.791, `third_seed_block` 0.736; mean per-edge range 0.0333, widest edge `section-1-intelligence-gets-physical:M04->M05` range 0.0677 (population SD 0.0295), max chain-mean range 0.0234 (`section-4-trust-under-fire`); overall edge range (0.0052, 0.2448).

Horizon effect at seeds 0–7: means `short_horizon` (T=12) 0.0797, `default` (T=24) 0.0862, `long_horizon` (T=48) 0.0876; chain-rank Spearman ρ vs default `short_horizon` 0.936, `long_horizon` 0.864; mean per-edge range 0.0243, widest edge `section-5-the-new-founder-class:M31->M32` range 0.0703, max chain-mean range 0.0214 (`section-6-what-we-buy-watch-and-play`); overall edge range (0.0000, 0.2812).

The overall level of response is stable across these perturbations, but individual edge rates have substantial seed-block variation and the full chain ranking is only moderately stable across independent seed blocks; do not treat mid-table chain order as stable. Response rates are paired action-disagreement indicators (a policy shift that does not cross the aligned RNG draw is invisible), the chain-edge occurrences include repeated model pairs, seeds and horizons are not fully crossed, and coverage 46/46 is structural. Not a causal effect or forecast. See [`docs/interop_sensitivity.md`](../docs/interop_sensitivity.md) and [`docs/interoperability.md`](../docs/interoperability.md).

### Worked-example verification (t = 0)

Worked two-step examples cover 46 models: 46/46 passed all checks (all_checks_passed = yes). Maximum absolute neg-EFE error against PyMDP float32 output = 3.04e-07; maximum absolute policy-posterior probability error = 7.49e-07; maximum absolute t=1 belief-update error = 1.05e-07 (tolerance = 1.00e-05). Each per-model example recomputes `q(s'|u) = B[u] q0`, `q(o|u) = A q(s'|u)`, EU with per-observation terms, IG with per-(s',o) contributions, `neg-EFE = EU + IG`, `q(pi=u)`, and the t=1 update `p1 = B[u0] q0`, `q1 ∝ A[o1] p1` from the committed matrices and rollout; it is a numerical consistency check, not a new simulation. See [`docs/formalisms.md`](../docs/formalisms.md) and [`evidence/worked_examples_summary.json`](../evidence/worked_examples_summary.json).

### V3 remediation and audit summary

The v3 release addressed four red-team audits: [`docs/red_team_models.md`](../docs/red_team_models.md) (H1–H8, M1–M4, S1–S5, P1–P5 model and prose findings), [`docs/red_team_science.md`](../docs/red_team_science.md) (R1–R12 on seed selection, scale-free units, gate independence, paired reporting, and interpretation), [`docs/red_team_paper.md`](../docs/red_team_paper.md) (F01–F33 on wording, captions, alt text, duplicate counts, tables, and figures), and [`docs/red_team_code.md`](../docs/red_team_code.md) (H-1–H-3, M-1–M-7, L-1–L-3 on verification integrity, fail-closed validation, and reproducibility).

- **Models.** All 46 model pairs now have distinct `A`/`B` matrices (minimum `max(|ΔA|,|ΔB|) = 0.17` between `M12` and `M39`); instantiated equations and t=0 worked examples replace generic equation blocks and make policy claims auditable; 20 models use two actions at seed 0 (11 leave a never-policy-optimal action unused and 9 leave a grid-optimal action unexercised), an explicit structural limit of the illustrative dynamics rather than evidence of three exercised levers in every model. M20 exercises all three actions at seed 0 in this evidence.

- **Science.** Multi-seed evaluation (seeds 0–4), a 231-point state-contingency grid, scale-free `PG_norm`/chosen-EU-quantile metrics with paired bootstrap intervals, a one-factor sensitivity screen, and explicit design-vs-evaluation wording were added; EFE errors are reported in scientific notation. Recorded criteria are described as post-hoc design targets rather than four independent quality gates.

- **Paper and catalog.** Each idea page now carries short alt text plus a full caption (panels A–F, full state/observation/action labels, provenance, caveat), auto-numbered instantiated equations, a worked t=0 table, one merged seed-0 evidence block without duplicated action counts, calibrated criteria wording, literal GFM pipe tables, and PNG + vector PDF links. Manuscript-level typography and navigation changes are reported in the paper lane.

- **Code and evidence loading.** This catalog fails clearly in default mode when required v3 evidence or figures are missing and only degrades with explicit warnings in the `--only-existing` development mode; output is deterministic and checked by `scripts/build_repo.py --check`.

- **Trace uniqueness.** Seed-0 action+observation traces number 46 distinct across 46 models in this checkout; trace uniqueness is computed from the loaded per-model evidence, not assumed.

- **Honest residual limitations.** Thresholds and criteria are post-hoc; distinct actions is implied by the max-share bound at T >= 5 and the EFE check is numerical bookkeeping; 20 models use two actions at seed 0 (11 leave a never-policy-optimal foil unused and 9 leave a grid-optimal action unexercised); M20's key action is reached after remediation; the one-factor sensitivity screen is selected, not a global uncertainty analysis; the bootstrap intervals are descriptive of this fixed authored corpus and exploratory; all models are illustrative hand-authored priors, not empirical forecasts or tests of any a16z thesis.

## Caveats

- **Seed-0 design vs multi-seed evaluation.** Seed 0 is the design snapshot that guided v2/v3 refinement; seeds 0–4 are now reported as a small fixed evaluation set of the same hand-authored priors, not a random sample. Even when all seeds meet the recorded criteria, the design/evaluation distinction and post-hoc thresholds remain.
- **Criteria independence and Goodhart risk.** The recorded design criteria are not four independent quality gates: `distinct_actions >= 2` is implied by `max_action_share <= 0.80` at these horizons, `preference_gain > 0` is a near-automatic consequence of maximizing EU + IG, and the EFE recomputation check verifies bookkeeping. Thresholds were chosen after seeing v1, so passing them is a design achievement vulnerable to Goodhart effects.
- **Illustrative models, not empirical forecasts.** Every number describes a coarse 3x3x3 categorical POMDP with hand-authored illustrative priors. Nothing here is a fitted or calibrated model, an empirical forecast, investment advice, or a test of any a16z *Big Ideas 2027* thesis.
- **Paired bootstrap is exploratory.** Bootstrap intervals and standardized paired effects resample the fixed authored corpus; they are descriptive and exploratory, not population confidence intervals or hypothesis tests.
- **Diagnostics are not gates.** The belief-simplex grid measures policy argmax over model primitives (not reachability or empirical validity); the sensitivity screen is a selected one-factor fragility check (not global uncertainty analysis); and interoperability response rates are paired action-disagreement indicators under one mapping and RNG design, with coverage by construction, not causal effect sizes.

## Summary figures

### Corpus map

[![Corpus map of all 46 models grouped by part and section](../manuscript/figures/fig_corpus_map.png)](../manuscript/figures/fig_corpus_map.png)

**Figure — Corpus map.** All 46 models arranged in two columns (Part 1 (21 models) and Part 2 (25 models)) and three section-group panels per column. Each row prints the compact identity `Mxx · ModelName` followed by `acts/3 · H · ΔC` (distinct actions of 3, normalized action entropy, preference gain in nats). Generated from committed evidence under `evidence/models/` and `corpus/ideas.yaml` (GNN 2026.12.16; PyMDP 1.0.5); illustrative model mechanics, not an empirical forecast.

[PNG](../manuscript/figures/fig_corpus_map.png) · [vector PDF](../manuscript/figures/pdf/fig_corpus_map.pdf) · [`docs/visualization.md`](../docs/visualization.md)

### Active inference dashboard

[![Active inference dashboard: action breadth, concentration, preference gain, and chosen EU vs IG](../manuscript/figures/fig_active_inference_dashboard.png)](../manuscript/figures/fig_active_inference_dashboard.png)

**Figure — Active inference dashboard.** Four panels over all 46 models: **(a)** distinct actions of 3 with the threshold guide; **(b)** max single-action share with the 0.8 guide; **(c)** preference gain in nats with the zero guide; **(d)** mean chosen expected utility EU versus mean chosen state information gain IG, with marker shape and colour encoding section group. Generated from seed-0 committed evidence (GNN 2026.12.16; PyMDP 1.0.5); illustrative model mechanics, not an empirical forecast. See [`docs/active_inference_metrics.md`](../docs/active_inference_metrics.md).

[PNG](../manuscript/figures/fig_active_inference_dashboard.png) · [vector PDF](../manuscript/figures/pdf/fig_active_inference_dashboard.pdf) · [`docs/visualization.md`](../docs/visualization.md)

### Interoperability chains

[![Interoperability chains: chain mean response rates and coverage matrix](../manuscript/figures/fig_interop_chains.png)](../manuscript/figures/fig_interop_chains.png)

**Figure — Interoperability chains.** **(a)** Chain mean response rate for all chains (section loops solid blue; spanning loops hatched orange), sorted descending with the overall mean edge response rate as a dashed guide; **(b)** coverage matrix showing which chains each of the 46 models appears in (split into Part 1 and Part 2 halves), with a `deg` column giving the number of covering chains. Edge response rate is edge-level and chain mean response rate is the unweighted mean of its edges; the two ranges are distinct. The default run has 11 chains (6 section loops + 5 spanning loops) and mean edge response rate 0.0862 (edge-level range 0.0052–0.2448; chain-mean range 0.0378–0.1317). Generated from `evidence/interop_results.json` (GNN 2026.12.16; PyMDP 1.0.5); a mechanism demonstration, not a causal effect or forecast.

[PNG](../manuscript/figures/fig_interop_chains.png) · [vector PDF](../manuscript/figures/pdf/fig_interop_chains.pdf) · [`docs/visualization.md`](../docs/visualization.md)

## Catalog

Rows follow frozen publication order (`M01`–`M46`). Each code links to its
idea README. The identity table lists attribution, section, and source files; the
v3 evidence table lists seed-0 action counts, distinct actions, multi-seed results,
grid-optimal actions, and recorded-criteria status (`—` means no evidence entry in
this checkout). `Acts v3 (seed 0)` gives action counts in `u0 / u1 / u2` order;
`Optimal actions (grid)` gives the number of policy-optimal actions of 3 over the
uniform belief-simplex grid; `Criteria (seed 0)` uses the calibrated recorded-criteria
wording (behavioral max-share criterion, preference-gain and EFE-consistency checks,
and descriptive distinct-actions count; not four independent quality gates).

| # | Code | GNN model name | Big Idea title | Contributors | Team | Section | Files |
| ---: | --- | --- | --- | --- | --- | --- | --- |
| 1 | [M01](M01_cost-down-everything/README.md) | Cost-Down Learning Curve | Cost down everything | Jess Leão | American Dynamism | Intelligence Gets Physical | [model.gnn.md](M01_cost-down-everything/model.gnn.md) · [section.yaml](M01_cost-down-everything/section.yaml) |
| 2 | [M02](M02_superhuman-hardware-engineering/README.md) | Atoms-in-the-Loop Hardware Studio | Superhuman hardware engineering | Christian Keil | American Dynamism | Intelligence Gets Physical | [model.gnn.md](M02_superhuman-hardware-engineering/model.gnn.md) · [section.yaml](M02_superhuman-hardware-engineering/section.yaml) |
| 3 | [M03](M03_machine-ergonomics/README.md) | Machine-Ergonomic Factory Retrofitter | Machine ergonomics | Will Bitsky | American Dynamism | Intelligence Gets Physical | [model.gnn.md](M03_machine-ergonomics/model.gnn.md) · [section.yaml](M03_machine-ergonomics/section.yaml) |
| 4 | [M04](M04_physical-design-loop/README.md) | Physical Design Verification Loop | The next killer model use case is physical design | Shangda Xu | Growth | Intelligence Gets Physical | [model.gnn.md](M04_physical-design-loop/model.gnn.md) · [section.yaml](M04_physical-design-loop/section.yaml) |
| 5 | [M05](M05_bits-wedge-atoms-prize/README.md) | Bits-to-Atoms Crossing | Bits are the wedge, atoms are the prize | Troy Kirwin | Speedrun | Intelligence Gets Physical | [model.gnn.md](M05_bits-wedge-atoms-prize/model.gnn.md) · [section.yaml](M05_bits-wedge-atoms-prize/section.yaml) |
| 6 | [M06](M06_self-improving-harness/README.md) | Self-Improving Harness | AI applications will become self-improving harnesses | Fabrizio Serafini | Apps | The Company That Learns | [model.gnn.md](M06_self-improving-harness/model.gnn.md) · [section.yaml](M06_self-improving-harness/section.yaml) |
| 7 | [M07](M07_every-team-like-engineering/README.md) | Goal-to-Experiment Business Loop | Every team operates like engineering | Seema Amble | Apps | The Company That Learns | [model.gnn.md](M07_every-team-like-engineering/model.gnn.md) · [section.yaml](M07_every-team-like-engineering/section.yaml) |
| 8 | [M08](M08_enterprise-owns-intelligence/README.md) | Sovereign Enterprise Reward Model | In 2027, enterprises will take back ownership of their intelligence | Angela Strange, James da Costa | Apps | The Company That Learns | [model.gnn.md](M08_enterprise-owns-intelligence/model.gnn.md) · [section.yaml](M08_enterprise-owns-intelligence/section.yaml) |
| 9 | [M09](M09_human-coordination-capability/README.md) | Coordination-Aware Change Agent | Human coordination becomes a model capability | Anish Acharya | Apps | The Company That Learns | [model.gnn.md](M09_human-coordination-capability/model.gnn.md) · [section.yaml](M09_human-coordination-capability/section.yaml) |
| 10 | [M10](M10_multi-enterprise-agents/README.md) | Verifiable Cross-Enterprise Delegation | Unlocking multi-enterprise agents | Christian Crowley | Frontier | The Company That Learns | [model.gnn.md](M10_multi-enterprise-agents/model.gnn.md) · [section.yaml](M10_multi-enterprise-agents/section.yaml) |
| 11 | [M11](M11_agentic-watercooler/README.md) | Engineered Serendipity Broker | The agentic watercooler engineers serendipity | Maggie Hsu | Frontier | The Company That Learns | [model.gnn.md](M11_agentic-watercooler/model.gnn.md) · [section.yaml](M11_agentic-watercooler/section.yaml) |
| 12 | [M12](M12_agents-close-intro-gap/README.md) | Mutual-Consent Introduction Agent | Agents close the gap between people who should know each other | Erik Torenberg | New Media | The Company That Learns | [model.gnn.md](M12_agents-close-intro-gap/model.gnn.md) · [section.yaml](M12_agents-close-intro-gap/section.yaml) |
| 13 | [M13](M13_swarm-at-frontier/README.md) | Frontier-Task Swarm Allocator | A swarm will be useful only at the frontier | Andrew Tretyakov | Frontier | The Company That Learns | [model.gnn.md](M13_swarm-at-frontier/model.gnn.md) · [section.yaml](M13_swarm-at-frontier/section.yaml) |
| 14 | [M14](M14_model-the-scientist/README.md) | Scientist-Trace R&D Learner | Model the scientist, not just the science: AI learns to do R&D | Lisha Li | Infra | Life, Reengineered | [model.gnn.md](M14_model-the-scientist/model.gnn.md) · [section.yaml](M14_model-the-scientist/section.yaml) |
| 15 | [M15](M15_bio-computing-commercial/README.md) | Bio-Computing Validation Gate | We’ll see early commercial applications of bio-computing | Guy Wuollet | Frontier | Life, Reengineered | [model.gnn.md](M15_bio-computing-commercial/model.gnn.md) · [section.yaml](M15_bio-computing-commercial/section.yaml) |
| 16 | [M16](M16_phase-infinity-convergence/README.md) | Phase-Infinity Evidence Loop | Phase ∞: The science + services convergence | Julie Yoo | Bio + Health | Life, Reengineered | [model.gnn.md](M16_phase-infinity-convergence/model.gnn.md) · [section.yaml](M16_phase-infinity-convergence/section.yaml) |
| 17 | [M17](M17_physical-ai-healthcare/README.md) | Hospital Physical-AI Task Router | The physical AI revolution | Eva Steinman, Daisy Wolf | Bio + Health | Life, Reengineered | [model.gnn.md](M17_physical-ai-healthcare/model.gnn.md) · [section.yaml](M17_physical-ai-healthcare/section.yaml) |
| 18 | [M18](M18_brain-breakout-year/README.md) | Brain-Interface Translation Cycle | The brain’s breakout year | Zak Doric | Bio + Health | Life, Reengineered | [model.gnn.md](M18_brain-breakout-year/model.gnn.md) · [section.yaml](M18_brain-breakout-year/section.yaml) |
| 19 | [M19](M19_world-model-intuition/README.md) | Inverse-Question World Model | AI will start to see straight to the answer | Scott Duke Kominers | Frontier | Life, Reengineered | [model.gnn.md](M19_world-model-intuition/model.gnn.md) · [section.yaml](M19_world-model-intuition/section.yaml) |
| 20 | [M20](M20_ai-mathematical-modeling/README.md) | Model-Formulation Search Loop | AI-assisted mathematical modeling | Tim Roughgarden | Frontier | Life, Reengineered | [model.gnn.md](M20_ai-mathematical-modeling/model.gnn.md) · [section.yaml](M20_ai-mathematical-modeling/section.yaml) |
| 21 | [M21](M21_scientific-paradigm-cracks/README.md) | Anomaly-Replication Paradigm Probe | Cracks in the scientific paradigm begin to show | Tom Hollands | New Media | Life, Reengineered | [model.gnn.md](M21_scientific-paradigm-cracks/model.gnn.md) · [section.yaml](M21_scientific-paradigm-cracks/section.yaml) |
| 22 | [M22](M22_cyber-stack-rebuilt-efficacy/README.md) | Continuous-Efficacy Defense Stack | The cyber stack (finally) gets rebuilt for efficacy | Stephenie Zhang | Growth | Trust Under Fire | [model.gnn.md](M22_cyber-stack-rebuilt-efficacy/model.gnn.md) · [section.yaml](M22_cyber-stack-rebuilt-efficacy/section.yaml) |
| 23 | [M23](M23_ai-safety-becomes-security/README.md) | Containment-and-Monitor Gate | AI Safety becomes AI Security | Owen Colby | Infrastructure | Trust Under Fire | [model.gnn.md](M23_ai-safety-becomes-security/model.gnn.md) · [section.yaml](M23_ai-safety-becomes-security/section.yaml) |
| 24 | [M24](M24_security-new-moat/README.md) | Trust-Moat Investment Game | Security is the New Moat | Joel de la Garza | Information Security | Trust Under Fire | [model.gnn.md](M24_security-new-moat/model.gnn.md) · [section.yaml](M24_security-new-moat/section.yaml) |
| 25 | [M25](M25_models-rebuild-software/README.md) | Specification-First Software Rebuild | The models that broke our software will rebuild it | Dan Boneh, Ittai Abraham | Frontier | Trust Under Fire | [model.gnn.md](M25_models-rebuild-software/model.gnn.md) · [section.yaml](M25_models-rebuild-software/section.yaml) |
| 26 | [M26](M26_cryptography-built-for-change/README.md) | Crypto-Agility Upgrade Planner | Cryptography gets built for change | Ittai Abraham, Justin Thaler | Frontier | Trust Under Fire | [model.gnn.md](M26_cryptography-built-for-change/model.gnn.md) · [section.yaml](M26_cryptography-built-for-change/section.yaml) |
| 27 | [M27](M27_ai-native-programming-verification/README.md) | Spec-Led Verification Workflow | AI-native programming changes how we design and verify software (but leave more room for human programmers) | Joachim Neu | Frontier | Trust Under Fire | [model.gnn.md](M27_ai-native-programming-verification/model.gnn.md) · [section.yaml](M27_ai-native-programming-verification/section.yaml) |
| 28 | [M28](M28_make-agentic-hacking-costly/README.md) | Deception-Defense Cost Raiser | Making agentic hacking more costly | Matt Gleason | Frontier | Trust Under Fire | [model.gnn.md](M28_make-agentic-hacking-costly/model.gnn.md) · [section.yaml](M28_make-agentic-hacking-costly/section.yaml) |
| 29 | [M29](M29_billion-dollar-lemonade-stand/README.md) | AI-Native Student Venture Launch | The billion $ lemonade stand | Jonathan Lai | Speedrun | The New Founder Class | [model.gnn.md](M29_billion-dollar-lemonade-stand/model.gnn.md) · [section.yaml](M29_billion-dollar-lemonade-stand/section.yaml) |
| 30 | [M30](M30_specialists-win-ai-native/README.md) | Spiky-Specialist Team Assembly | Why specialists will win in AI-native startups | Tom Hammer | Speedrun | The New Founder Class | [model.gnn.md](M30_specialists-win-ai-native/model.gnn.md) · [section.yaml](M30_specialists-win-ai-native/section.yaml) |
| 31 | [M31](M31_build-with-them/README.md) | Design-Partner Discovery Loop | Build with them, not for them | Marcus Segal | Speedrun | The New Founder Class | [model.gnn.md](M31_build-with-them/model.gnn.md) · [section.yaml](M31_build-with-them/section.yaml) |
| 32 | [M32](M32_agents-no-skin-in-game/README.md) | Accountable-Cofounder Escalation | Your agents don’t have skin in the game | Emily Bennett | Speedrun | The New Founder Class | [model.gnn.md](M32_agents-no-skin-in-game/model.gnn.md) · [section.yaml](M32_agents-no-skin-in-game/section.yaml) |
| 33 | [M33](M33_fundraise-function-call/README.md) | Permissioned Seed-Round Matching | The fundraise becomes a function call | Andrew Lee | Speedrun | The New Founder Class | [model.gnn.md](M33_fundraise-function-call/model.gnn.md) · [section.yaml](M33_fundraise-function-call/section.yaml) |
| 34 | [M34](M34_revenue-new-pre-seed/README.md) | Traction-First Seed Screen | Revenue is the new pre-seed | Jacqueline Young | Speedrun | The New Founder Class | [model.gnn.md](M34_revenue-new-pre-seed/model.gnn.md) · [section.yaml](M34_revenue-new-pre-seed/section.yaml) |
| 35 | [M35](M35_dming-the-hiring-manager/README.md) | Hiring-Manager Honeypot | 2027 will be the year of “DMing the hiring manager" | Katie Shwartz | Ecosystem Growth | The New Founder Class | [model.gnn.md](M35_dming-the-hiring-manager/model.gnn.md) · [section.yaml](M35_dming-the-hiring-manager/section.yaml) |
| 36 | [M36](M36_hiring-signal-edit-history/README.md) | Revision-History Talent Signal | The hiring signal is in the edit history | Charlie Keinath | Frontier | The New Founder Class | [model.gnn.md](M36_hiring-signal-edit-history/model.gnn.md) · [section.yaml](M36_hiring-signal-edit-history/section.yaml) |
| 37 | [M37](M37_experiencemaxxing/README.md) | Experience-Seeking Consumer Choice | Experiencemaxxing | Alex Immerman | Growth | What We Buy, Watch, and Play | [model.gnn.md](M37_experiencemaxxing/model.gnn.md) · [section.yaml](M37_experiencemaxxing/section.yaml) |
| 38 | [M38](M38_imagination-to-products/README.md) | Imagine-to-Make Custom Product | From your imagination to real products almost instantly with AI | Josh Elman | Consumer | What We Buy, Watch, and Play | [model.gnn.md](M38_imagination-to-products/model.gnn.md) · [section.yaml](M38_imagination-to-products/section.yaml) |
| 39 | [M39](M39_proactive-commerce/README.md) | Pre-Intent Proactive Commerce | Agents and devices unlock ‘proactive commerce’: buy before you ask | Noah Levine | Frontier | What We Buy, Watch, and Play | [model.gnn.md](M39_proactive-commerce/model.gnn.md) · [section.yaml](M39_proactive-commerce/section.yaml) |
| 40 | [M40](M40_agentic-mechanism-design/README.md) | Agentic Marketplace Mechanism | Mechanism design by agents becomes real | Pranav Garimidi | Frontier | What We Buy, Watch, and Play | [model.gnn.md](M40_agentic-mechanism-design/model.gnn.md) · [section.yaml](M40_agentic-mechanism-design/section.yaml) |
| 41 | [M41](M41_tiny-social-network/README.md) | Tiny-Network Trust Filter | The rise of the tiny social network | Joshua Lu | Speedrun | What We Buy, Watch, and Play | [model.gnn.md](M41_tiny-social-network/model.gnn.md) · [section.yaml](M41_tiny-social-network/section.yaml) |
| 42 | [M42](M42_offline-world-online/README.md) | Conversational Offline Marketplace | AI will bring the rest of the offline world online | Kenan Saleh | Speedrun | What We Buy, Watch, and Play | [model.gnn.md](M42_offline-world-online/model.gnn.md) · [section.yaml](M42_offline-world-online/section.yaml) |
| 43 | [M43](M43_research-media-as-access/README.md) | Lab-to-Media Distribution Funnel | Research media as access | Steven Xiao | New Media | What We Buy, Watch, and Play | [model.gnn.md](M43_research-media-as-access/model.gnn.md) · [section.yaml](M43_research-media-as-access/section.yaml) |
| 44 | [M44](M44_new-media-gets-old/README.md) | Media-Cycle Position Tracker | New media gets old (and that’s a good thing) | Elena Burger | New Media | What We Buy, Watch, and Play | [model.gnn.md](M44_new-media-gets-old/model.gnn.md) · [section.yaml](M44_new-media-gets-old/section.yaml) |
| 45 | [M45](M45_vibe-coding-to-vibe-crafting/README.md) | Taste-Details Craft Loop | We move from vibe-coding to vibe-crafting | Robert Hackett | Frontier | What We Buy, Watch, and Play | [model.gnn.md](M45_vibe-coding-to-vibe-crafting/model.gnn.md) · [section.yaml](M45_vibe-coding-to-vibe-crafting/section.yaml) |
| 46 | [M46](M46_fourth-age-of-orality/README.md) | Voice-to-Writing Thought Loop | We’re entering the fourth age of orality | Tim Sullivan | Frontier | What We Buy, Watch, and Play | [model.gnn.md](M46_fourth-age-of-orality/model.gnn.md) · [section.yaml](M46_fourth-age-of-orality/section.yaml) |

| # | Code | Acts v3 (seed 0) | Distinct / 3 | Seeds 0–4 met | Optimal actions (grid) | Criteria (seed 0) |
| ---: | --- | --- | ---: | ---: | ---: | --- |
| 1 | [M01](M01_cost-down-everything/README.md) | 0 / 8 / 4 | 2 / 3 | 5/5 | 3 / 3 | met |
| 2 | [M02](M02_superhuman-hardware-engineering/README.md) | 3 / 5 / 6 | 3 / 3 | 5/5 | 3 / 3 | met |
| 3 | [M03](M03_machine-ergonomics/README.md) | 5 / 4 / 7 | 3 / 3 | 5/5 | 3 / 3 | met |
| 4 | [M04](M04_physical-design-loop/README.md) | 1 / 4 / 9 | 3 / 3 | 5/5 | 3 / 3 | met |
| 5 | [M05](M05_bits-wedge-atoms-prize/README.md) | 9 / 5 / 4 | 3 / 3 | 5/5 | 3 / 3 | met |
| 6 | [M06](M06_self-improving-harness/README.md) | 5 / 15 / 0 | 2 / 3 | 5/5 | 3 / 3 | met |
| 7 | [M07](M07_every-team-like-engineering/README.md) | 0 / 6 / 6 | 2 / 3 | 5/5 | 3 / 3 | met |
| 8 | [M08](M08_enterprise-owns-intelligence/README.md) | 5 / 2 / 5 | 3 / 3 | 5/5 | 3 / 3 | met |
| 9 | [M09](M09_human-coordination-capability/README.md) | 5 / 3 / 4 | 3 / 3 | 5/5 | 3 / 3 | met |
| 10 | [M10](M10_multi-enterprise-agents/README.md) | 6 / 6 / 0 | 2 / 3 | 5/5 | 3 / 3 | met |
| 11 | [M11](M11_agentic-watercooler/README.md) | 2 / 5 / 5 | 3 / 3 | 5/5 | 3 / 3 | met |
| 12 | [M12](M12_agents-close-intro-gap/README.md) | 0 / 9 / 3 | 2 / 3 | 5/5 | 3 / 3 | met |
| 13 | [M13](M13_swarm-at-frontier/README.md) | 6 / 5 / 1 | 3 / 3 | 5/5 | 3 / 3 | met |
| 14 | [M14](M14_model-the-scientist/README.md) | 2 / 3 / 7 | 3 / 3 | 5/5 | 3 / 3 | met |
| 15 | [M15](M15_bio-computing-commercial/README.md) | 3 / 3 / 6 | 3 / 3 | 5/5 | 3 / 3 | met |
| 16 | [M16](M16_phase-infinity-convergence/README.md) | 1 / 7 / 4 | 3 / 3 | 5/5 | 3 / 3 | met |
| 17 | [M17](M17_physical-ai-healthcare/README.md) | 0 / 7 / 5 | 2 / 3 | 5/5 | 2 / 3 | met |
| 18 | [M18](M18_brain-breakout-year/README.md) | 1 / 7 / 4 | 3 / 3 | 5/5 | 3 / 3 | met |
| 19 | [M19](M19_world-model-intuition/README.md) | 5 / 0 / 7 | 2 / 3 | 5/5 | 3 / 3 | met |
| 20 | [M20](M20_ai-mathematical-modeling/README.md) | 6 / 3 / 1 | 3 / 3 | 5/5 | 3 / 3 | met |
| 21 | [M21](M21_scientific-paradigm-cracks/README.md) | 0 / 11 / 9 | 2 / 3 | 5/5 | 2 / 3 | met |
| 22 | [M22](M22_cyber-stack-rebuilt-efficacy/README.md) | 0 / 5 / 7 | 2 / 3 | 5/5 | 2 / 3 | met |
| 23 | [M23](M23_ai-safety-becomes-security/README.md) | 0 / 9 / 3 | 2 / 3 | 5/5 | 3 / 3 | met |
| 24 | [M24](M24_security-new-moat/README.md) | 0 / 8 / 8 | 2 / 3 | 5/5 | 2 / 3 | met |
| 25 | [M25](M25_models-rebuild-software/README.md) | 4 / 5 / 3 | 3 / 3 | 5/5 | 3 / 3 | met |
| 26 | [M26](M26_cryptography-built-for-change/README.md) | 1 / 7 / 6 | 3 / 3 | 5/5 | 3 / 3 | met |
| 27 | [M27](M27_ai-native-programming-verification/README.md) | 5 / 3 / 2 | 3 / 3 | 5/5 | 3 / 3 | met |
| 28 | [M28](M28_make-agentic-hacking-costly/README.md) | 2 / 4 / 4 | 3 / 3 | 5/5 | 3 / 3 | met |
| 29 | [M29](M29_billion-dollar-lemonade-stand/README.md) | 8 / 5 / 5 | 3 / 3 | 5/5 | 3 / 3 | met |
| 30 | [M30](M30_specialists-win-ai-native/README.md) | 6 / 1 / 9 | 3 / 3 | 5/5 | 3 / 3 | met |
| 31 | [M31](M31_build-with-them/README.md) | 4 / 3 / 5 | 3 / 3 | 5/5 | 3 / 3 | met |
| 32 | [M32](M32_agents-no-skin-in-game/README.md) | 5 / 0 / 5 | 2 / 3 | 5/5 | 3 / 3 | met |
| 33 | [M33](M33_fundraise-function-call/README.md) | 3 / 9 / 0 | 2 / 3 | 5/5 | 3 / 3 | met |
| 34 | [M34](M34_revenue-new-pre-seed/README.md) | 0 / 8 / 6 | 2 / 3 | 5/5 | 2 / 3 | met |
| 35 | [M35](M35_dming-the-hiring-manager/README.md) | 0 / 10 / 6 | 2 / 3 | 5/5 | 2 / 3 | met |
| 36 | [M36](M36_hiring-signal-edit-history/README.md) | 0 / 6 / 6 | 2 / 3 | 5/5 | 2 / 3 | met |
| 37 | [M37](M37_experiencemaxxing/README.md) | 0 / 4 / 8 | 2 / 3 | 5/5 | 2 / 3 | met |
| 38 | [M38](M38_imagination-to-products/README.md) | 0 / 7 / 3 | 2 / 3 | 5/5 | 2 / 3 | met |
| 39 | [M39](M39_proactive-commerce/README.md) | 1 / 7 / 4 | 3 / 3 | 5/5 | 3 / 3 | met |
| 40 | [M40](M40_agentic-mechanism-design/README.md) | 7 / 1 / 7 | 3 / 3 | 5/5 | 3 / 3 | met |
| 41 | [M41](M41_tiny-social-network/README.md) | 5 / 6 / 1 | 3 / 3 | 5/5 | 3 / 3 | met |
| 42 | [M42](M42_offline-world-online/README.md) | 0 / 10 / 4 | 2 / 3 | 5/5 | 2 / 3 | met |
| 43 | [M43](M43_research-media-as-access/README.md) | 1 / 8 / 3 | 3 / 3 | 5/5 | 3 / 3 | met |
| 44 | [M44](M44_new-media-gets-old/README.md) | 0 / 3 / 9 | 2 / 3 | 5/5 | 2 / 3 | met |
| 45 | [M45](M45_vibe-coding-to-vibe-crafting/README.md) | 3 / 3 / 6 | 3 / 3 | 5/5 | 3 / 3 | met |
| 46 | [M46](M46_fourth-age-of-orality/README.md) | 4 / 1 / 7 | 3 / 3 | 5/5 | 3 / 3 | met |

## How to read an idea section

Each idea directory `ideas/Mxx_<slug>/` contains:

- `README.md` — generated v3 overview of the contribution and its model: metadata,
  six-panel figure with short alt text and full caption, auto-numbered instantiated
  equations, worked two-step (t = 0 policy, t = 1 update) example, Active Inference reading, v3 evidence
  (seed-0 official rollout, v1 baseline contrast, multi-seed robustness, state contingency,
  scale-free payoff, sensitivity), idea and request, GNN model card, interoperability
  ports, evaluation signals, assumptions and limits, and evidence paths. Generated from
  `section.yaml` plus `evidence/`; never hand-edit.
- `section.yaml` — structured source of truth for the idea and its model card,
  conforming to [`schema/section.schema.json`](../schema/section.schema.json) when
  complete, with frozen metadata from `corpus/ideas.yaml`.
- `model.gnn.md` — standalone GNN v1 categorical POMDP in canonical GNN sections.
  The numeric matrices and vectors (`A`, `B`, `C`, `D`, `E`) live only in this
  file; the README summarizes them qualitatively and instantiates the shared equations.
- Evidence — per-model matrices and rollouts live under `evidence/models/<code>/`,
  diagnostics under `evidence/active_inference/<code>.json`, worked examples under
  `evidence/worked_examples/<code>.json`, and corpus summaries at
  `evidence/active_inference_summary.json` (label `v2_refined` retained for continuity; it
  describes the v3-remediated refined family), `evidence/baseline_v1_active_inference.json`,
  `evidence/robustness_summary.json`, `evidence/state_contingency_summary.json`,
  `evidence/normalized_metrics_summary.json`, `evidence/worked_examples_summary.json`,
  `evidence/interop_results.json`, and `evidence/interop_sensitivity.json`. Generated
  READMEs copy values from those files and describe them as illustrative model mechanics,
  not empirical results.

Reading order for a section: metadata (attribution and frozen identifiers) → figure
(six panels A–F with full labels, provenance, and caveat) → auto-numbered formal model
(instantiated equations) → worked two-step example (t = 0 policy table, t = 1 belief update, PyMDP agreement) →
"active inference reading" (design intent: inference problem, epistemic value, pragmatic
value, policy reading) → "active inference evidence (v3)" (seed-0 rollout, baseline
contrast, multi-seed robustness, state contingency, scale-free payoff, sensitivity) →
"idea and request" (thesis, request or prediction, verbatim source excerpt, mechanism,
bottleneck) → "GNN model" (decision maker, three hidden states, three observations,
three actions, preference/dynamics/prior, key tradeoff, horizon) →
"interoperability" (consumed and exposed signal ports) → "evaluation signals" (what
would support or count against the thesis if tested) → "assumptions and limits" →
evidence paths.

See [`docs/architecture.md`](../docs/architecture.md) for the repository workflow,
[`docs/verification.md`](../docs/verification.md) for how artifacts are checked,
[`docs/formalisms.md`](../docs/formalisms.md) for definitions, symbol table, global
equations, and worked-example formulas, [`docs/active_inference_metrics.md`](../docs/active_inference_metrics.md) for the
diagnostics, [`docs/robustness_analysis.md`](../docs/robustness_analysis.md) for
multi-seed/sensitivity/paired analysis, [`docs/state_contingency_analysis.md`](../docs/state_contingency_analysis.md) for the
belief-simplex grid and scale-free metrics, [`docs/interoperability.md`](../docs/interoperability.md) and
[`docs/interop_sensitivity.md`](../docs/interop_sensitivity.md) for chains and their
sensitivity, [`docs/visualization.md`](../docs/visualization.md) for the figures,
[`docs/claims_and_limits.md`](../docs/claims_and_limits.md) for scope,
[`docs/model_authoring.md`](../docs/model_authoring.md) for authoring guidance, and the
four red-team audits: [`docs/red_team_models.md`](../docs/red_team_models.md),
[`docs/red_team_science.md`](../docs/red_team_science.md),
[`docs/red_team_paper.md`](../docs/red_team_paper.md), and
[`docs/red_team_code.md`](../docs/red_team_code.md).
