<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M29 — The billion $ lemonade stand

> **Generated file (v6 catalog).** This page is generated from [`section.yaml`](section.yaml),
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml), and committed
> evidence under [`evidence/`](../../evidence/) by `scripts/build_repo.py`, including
> auto-numbered instantiated equations, a worked two-step example, the Active Inference
> reading, and v3 robustness/state-contingency/scale-free diagnostics. Do not edit it by hand:
> edit `section.yaml` (and `model.gnn.md` for GNN matrices), regenerate evidence, then rerun
> the builder.

[Ideas catalog](../README.md) · [Formalisms](../../docs/formalisms.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Robustness](../../docs/robustness_analysis.md) · [State contingency](../../docs/state_contingency_analysis.md) · [Visualization](../../docs/visualization.md) · [Claims and limits](../../docs/claims_and_limits.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M29` |
| Number | 29 |
| GNN model name | AI-Native Student Venture Launch |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | The New Founder Class |
| Title | The billion $ lemonade stand |
| Contributors | Jonathan Lai |
| Contributor team | Speedrun |
| Source heading | The billion $ lemonade stand |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--11) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | yes |

## Figure

![Model 29 (M29) — AI-Native Student Venture Launch: six-panel evidence figure](../../manuscript/figures/models/M29.png)

**Model 29 (M29) — AI-Native Student Venture Launch.** Six-panel evidence figure for the Big Idea “The billion $ lemonade stand” (Jonathan Lai; The New Founder Class), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M29/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_attraction(3: passion_experiment/niche_launched/global_breakout) × s_reach_runway(4: local_fragile/local_durable/global_fragile/global_durable); o0–o5 = joint observations over o_traction_signal(3: lemonade_traction/niche_traction/breakout_traction) × o_community_signal(2: niche_core_weak/niche_core_strong); u0 = Small community-rooted stand; u1 = Launch niche passion product; u2 = Scale globally. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M29.png) · [vector PDF](../../manuscript/figures/models_pdf/M29.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M29/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M29/simulation.json`. Numbers (M29.1)–(M29.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M29

These equations instantiate the shared family definitions for **M29: AI-Native Student Venture Launch** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_attraction (Venture attraction, 3 levels)`; `s_reach_runway (Audience reach and runway durability, 4 levels)`; `o_traction_signal (Traction signal, 3 levels)`; `o_community_signal (Community signal, 2 levels)`; `u_0 = Small community-rooted stand`; `u_1 = Launch niche passion product`; `u_2 = Scale globally`

**M29.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Small community-rooted stand`, `Launch niche passion product`, and `Scale globally`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.1975, 0.1713, 0.111, \ldots, 0.003387, 0.002032) \;[12 entries]
\qquad \text{(M29.1)}
$$

**M29.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.2604, 0.186, 0.0992, \ldots, 0.0224, 0.0168) \;[12 entries]
\qquad \text{(M29.2)}
$$

**M29.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.5, -1.2, 0.1, 1.4, 2.1, 3.4)
\qquad \text{(M29.3)}
$$

**M29.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M29.4)}
$$

**M29.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.42, 0.36, 0.22)
\qquad \text{(M29.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o2` — “niche_traction × niche_core_weak” (index 2, C = +0.100); the prior is `D = (0.2604, 0.1860, 0.0992, 0.0744, 0.1008, 0.0720, 0.0384, 0.0288, 0.0588, 0.0420, 0.0224, 0.0168)` and the posterior after that observation is `q0 = (0.1975, 0.1713, 0.1110, 0.0971, 0.1418, 0.1078, 0.0650, 0.0505, 0.0332, 0.0193, 0.0034, 0.0020)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.396. Values are copied from [`evidence/worked_examples/M29.json`](../../evidence/worked_examples/M29.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Small community-rooted stand | (0.249, 0.161, 0.057, 0.035, 0.178, 0.114, 0.040, 0.024, 0.073, 0.046, 0.015, 0.009) | (0.354, 0.117, 0.165, 0.182, 0.073, 0.109) | -0.231 | +0.354 | +0.124 | 0.420 | 3.44e-08 | yes (max \|Δ\| = 5.41e-09) |
| **u1 — Launch niche passion product** (selected) | (0.039, 0.063, 0.030, 0.050, 0.116, 0.187, 0.088, 0.147, 0.061, 0.098, 0.046, 0.076) | (0.143, 0.094, 0.180, 0.254, 0.104, 0.224) | +0.884 | +0.310 | +1.194 | 0.360 | 0.8082 | yes (max \|Δ\| = 4.08e-08) |
| u2 — Scale globally | (0.070, 0.044, 0.166, 0.104, 0.050, 0.030, 0.115, 0.071, 0.066, 0.040, 0.152, 0.092) | (0.211, 0.089, 0.149, 0.170, 0.115, 0.265) | +0.760 | +0.375 | +1.135 | 0.220 | 0.1918 | yes (max \|Δ\| = 7.64e-08) |

Highest policy probability at t = 0: u1 — Launch niche passion product, `q(π=u1) = 0.8082`, with EU = +0.884, IG = +0.310, and neg-EFE = +1.194 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Launch niche passion product (matches highest-probability action: yes). Max |Δneg-EFE| = 7.64e-08; max |Δq(π)| = 4.08e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Launch niche passion product”) and observation `o0` (“lemonade_traction × niche_core_weak”), the predicted next state is `p1 = (0.0387, 0.0628, 0.0296, 0.0496, 0.1159, 0.1873, 0.0881, 0.1472, 0.0613, 0.0980, 0.0457, 0.0757)`, the unnormalized update is `(0.0273, 0.0421, 0.0127, 0.0191, 0.0108, 0.0148, 0.0051, 0.0071, 0.0017, 0.0022, 0.0002, 0.0002)`, and the posterior is `q1 = (0.1904, 0.2939, 0.0886, 0.1332, 0.0756, 0.1035, 0.0354, 0.0493, 0.0120, 0.0153, 0.0015, 0.0013)`. PyMDP's committed `simulation.beliefs[1]` is `(0.1904, 0.2939, 0.0886, 0.1332, 0.0756, 0.1035, 0.0354, 0.0493, 0.0120, 0.0153, 0.0015, 0.0013)`, with maximum absolute error 3.73e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The student founder must infer attraction s_attraction (passion experiment, niche launched, global breakout) and reach/runway s_reach_runway (local vs global crossed with fragile vs durable runway) from o_traction_signal and o_community_signal. Friends-and-family enthusiasm can mimic niche traction, spillover or viral moments can mimic breakout, and fragile runway perturbs traction readouts.

### Epistemic value

Information gain comes from actions that test traction while revealing community strength and runway effects: small stands probe local/community signal, niche launches test whether passion converts into niche traction and global reach, and global scaling reveals whether breakout survives expansion or burns runway while sustaining community core strength.

### Pragmatic value

C_traction_signal = (-2.0, 0.6, 2.6) values breakout above niche above local traction, and C_community_signal = (-0.5, 0.8) rewards a strong niche core. Launching converts passion to niche (0.60) and expands organically (0.44), scaling converts niche to breakout (0.72) but stalls from passion (0.60) and fragments breakout (0.54 to niche) while burning durable runway to fragile (0.42), and a community-rooted stand sustains breakout (0.66) but dilutes earlier stages.

### Policy reading

Design intent: launch a niche passion product from a passion experiment, scale globally once niche traction is plausible, and preserve the community core with a small stand after breakout rather than over-scaling; premature scaling is misaligned. In the seed-0 factored rollout the 18-step action counts are u0/u1/u2 = [0, 12, 6] with max single-action share 0.667, preference gain +1.385, action sequence [1,1,1,1,1,1,2,2,1,2,1,2,1,1,1,2,2,1], and joint-observation sequence [2,0,5,5,5,0,1,2,5,3,0,3,5,5,5,4,2,0]. All seeds 0-4 pass the recorded thresholds (max share 0.56-0.67, preference gain +1.385 to +2.657); implications break down if the modeled domain mechanisms or observations are falsified.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 18 steps |
| Action counts (seed 0) | u0 Small community-rooted stand = 0; u1 Launch niche passion product = 12; u2 Scale globally = 6 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.579 |
| Max single-action share | 0.667 |
| Preference gain | +1.385 |
| Mean chosen expected utility (EU) | 1.254 |
| Mean chosen information gain (IG) | 0.304 |
| Mean chosen neg-EFE | 1.558 |
| Policy entropy (normalized mean) | 0.346 |
| Belief entropy, initial → final | 0.869 → 0.763 (reduction +0.106) |
| EFE recomputation max abs error | 2.31e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.667 ≤ 0.8); preference-gain check met (PG +1.385 > 0); EFE-consistency check met (max |Δneg-EFE| 2.31e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.667 (met) |
| Normalized action entropy | 0.000 | 0.579 |
| Preference gain (raw nats) | +1.839 | +1.385 |
| Mean chosen EU (raw nats) | 1.671 | 1.254 |
| Mean chosen IG | 0.153 | 0.304 |

Per-model analysis: [`evidence/active_inference/M29.json`](../../evidence/active_inference/M29.json). Recomputed from `evidence/models/M29/extracted.json`, `evidence/models/M29/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.579–0.625 (mean 0.604); preference gain +1.385–+2.657 (mean +1.821); max action share 0.556–0.667 (mean 0.611).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 12 / 6 | 2 | 0.579 | +1.385 | 0.667 | met |
| 1 | 0 / 11 / 7 | 2 | 0.608 | +1.679 | 0.611 | met |
| 2 | 0 / 10 / 8 | 2 | 0.625 | +1.896 | 0.556 | met |
| 3 | 0 / 6 / 12 | 2 | 0.579 | +1.490 | 0.667 | met |
| 4 | 0 / 10 / 8 | 2 | 0.625 | +2.657 | 0.556 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Small community-rooted stand | u1 — Launch niche passion product | u2 — Scale globally |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 9 (3.9%) | 138 (59.7%) | 84 (36.4%) |
| Best-IG grid points | 196 | 7 | 28 |
| Observed seed-0 action counts | 0 | 12 | 6 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.730); grid-optimal actions: u0 (Small community-rooted stand), u1 (Launch niche passion product), u2 (Scale globally); observed seed-0 actions: u1 (Launch niche passion product), u2 (Scale globally); unused in seed 0: u0 (Small community-rooted stand); grid-optimal actions never observed (unexercised key actions): u0 (Small community-rooted stand); observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 2 of 3 actions in its seed-0 rollout; the unused action is policy-optimal on part of the belief simplex but unexercised at seed 0, while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.368 | 0.235 | -0.133 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.734 | 0.636 | -0.098 |
| Preference range `max C - min C` (raw nats) | 5.000 | 5.900 | +0.900 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

AI and fleets of agents remove the hard-skills and mentorship barriers that once limited student entrepreneurship, enabling young AI-native founders to turn personal passions and niches into global products—and, Lai predicts, producing a $1B business created by a high school student.

### Request or prediction

Lai predicts a $1B business created by a high school student in the near future and encourages young AI-native founders working on niche, passion-driven "billion $ lemonade stands" to build with agents; the Speedrun team invites them to reach out.

### Source excerpt

> Now with AI, any student with a great idea and a fleet of agents can launch a business to the world and learn those skills as they build.

Source: [The billion $ lemonade stand](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--11) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Hard skills such as coding, sales, fundraising, and recruiting used to gate student entrepreneurship, and mentorship was hard to find early on.
2. With AI, a student with a great idea and a fleet of agents can launch a business to the world and learn those skills while building, without years of professional experience.
3. Lower barriers let young AI-native founders pursue previously dismissed niche ideas such as bespoke hardware, custom vertical models, dev tools, micro-apps for niche interests, mods as a service, or interactive fan worlds.
4. The right product can massively expand an initially small niche audience into a global market of hundreds of millions.
5. As AI reinvents product categories, opportunities for young founders multiply, supporting the prediction of a $1B student-created business.

### Bottleneck

The old barrier was hard skills and scarce early mentorship, which agents now mitigate; the remaining hard part is turning a personal passion or niche into the right product that can massively expand its audience beyond a small initial market.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** Young AI-native founder (student) deciding whether to keep a community-rooted lemonade stand, launch a niche passion product, or scale globally.
- **Preference (`C`, modality log-preferences):** C_traction_signal = (-2, 0.6, 2.6) over outcomes (lemonade_traction, niche_traction, breakout_traction); C_community_signal = (-0.5, 0.8) over outcomes (niche_core_weak, niche_core_strong); the composed joint preference sums all modality vectors.
- **Dynamics (`B`, factor transitions):** B_attraction is action-controlled over ['passion_experiment', 'niche_launched', 'global_breakout']: u0 (from passion_experiment: passion_experiment 0.68, niche_launched 0.24, global_breakout 0.08, from niche_launched: passion_experiment 0.28, niche_launched 0.56, global_breakout 0.16, from global_breakout: passion_experiment 0.12, niche_launched 0.22, global_breakout 0.66); u1 (from passion_experiment: passion_experiment 0.24, niche_launched 0.60, global_breakout 0.16, from niche_launched: passion_experiment 0.10, niche_launched 0.46, global_breakout 0.44, from global_breakout: passion_experiment 0.10, niche_launched 0.42, global_breakout 0.48); u2 (from passion_experiment: passion_experiment 0.60, niche_launched 0.28, global_breakout 0.12, from niche_launched: passion_experiment 0.08, niche_launched 0.20, global_breakout 0.72, from global_breakout: passion_experiment 0.16, niche_launched 0.54, global_breakout 0.30). B_reach_runway is action-controlled over ['local_fragile', 'local_durable', 'global_fragile', 'global_durable']: u0 (from local_fragile: local_fragile 0.63, local_durable 0.25, global_fragile 0.09, global_durable 0.03, from local_durable: local_fragile 0.42, local_durable 0.46, global_fragile 0.06, global_durable 0.06, from global_fragile: local_fragile 0.50, local_durable 0.20, global_fragile 0.22, global_durable 0.08, from global_durable: local_fragile 0.34, local_durable 0.36, global_fragile 0.14, global_durable 0.16); u1 (from local_fragile: local_fragile 0.29, local_durable 0.33, global_fragile 0.17, global_durable 0.21, from local_durable: local_fragile 0.17, local_durable 0.45, global_fragile 0.11, global_durable 0.27, from global_fragile: local_fragile 0.21, local_durable 0.24, global_fragile 0.25, global_durable 0.30, from global_durable: local_fragile 0.13, local_durable 0.32, global_fragile 0.15, global_durable 0.40); u2 (from local_fragile: local_fragile 0.27, local_durable 0.07, global_fragile 0.51, global_durable 0.15, from local_durable: local_fragile 0.14, local_durable 0.20, global_fragile 0.28, global_durable 0.38, from global_fragile: local_fragile 0.17, local_durable 0.05, global_fragile 0.61, global_durable 0.17, from global_durable: local_fragile 0.09, local_durable 0.13, global_fragile 0.33, global_durable 0.45).
- **Prior (`D`, factor priors):** D_attraction = (0.62, 0.24, 0.14) over ['passion_experiment', 'niche_launched', 'global_breakout']; D_reach_runway = (0.42, 0.3, 0.16, 0.12) over ['local_fragile', 'local_durable', 'global_fragile', 'global_durable']; factor priors compose into the joint prior over all joint states.
- **Habit (`E`, action prior):** E = (0.42, 0.36, 0.22) over actions (Small community-rooted stand, Launch niche passion product, Scale globally).
- **Key tradeoff:** Using the agent fleet to launch a niche and scale globally without premature over-scaling, while recognizing that a community-rooted stand sustains breakout better than further scale yet dilutes earlier-stage ventures.
- **Horizon:** 18 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_attraction` | Venture attraction | 3 | passion_experiment / niche_launched / global_breakout | How far the venture has progressed from experiment to global breakout. |
| 1 | `s_reach_runway` | Audience reach and runway durability | 4 | local_fragile / local_durable / global_fragile / global_durable | Cross-product of audience reach (local network vs global reach) and runway durability (fragile vs durable student attention/resources). |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_traction_signal` | Traction signal | 3 | lemonade_traction / niche_traction / breakout_traction | Observed local, niche, or breakout traction. |
| 1 | `o_community_signal` | Community signal | 2 | niche_core_weak / niche_core_strong | Observed strength of the community core. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Agent fleet leverage | `resource` | Fleets of AI agents let a student cover coding, sales, fundraising, and recruiting while learning by building. | Action u1 launch_niche_product and the s_attraction transition from passion_experiment (0.60 to niche_launched). |
| Niche community core | `feedback` | An engaged niche audience and community core sustain a breakout product, but can be diluted by local focus or over-scaling. | o_community_signal (niche_core_weak/strong), C_community_signal (-0.5, 0.8), and the s_attraction breakout stay probability under u0 (0.66). |
| Runway durability | `resource` | Student attention, time, and resources can be fragile or durable; premature scaling burns runway while disciplined launches build it. | s_reach_runway fragile/durable levels and B_reach_runway transitions: u2 durable->fragile 0.42 and fragile stay 0.78 vs u1 fragile->durable 0.54. |
| Friendly-enthusiasm traction noise | `observation_signal` | Friends-and-family enthusiasm and niche spillover can look like niche or breakout traction before durable demand exists. | A_traction_signal niche probability 0.24-0.28 from passion_experiment/global and breakout probability 0.18-0.20 in that noisy corner. |
| Premature global scaling | `failure_mode` | Scaling before niche traction stalls the venture and burns student focus, behaving differently from scaling a launched niche. | B_attraction u2 passion_experiment column: 0.60 stays passion, 0.28 niche, 0.12 breakout; B_reach_runway runway burn. |
| Local lemonade stand | `action_lever` | A small community-rooted stand keeps the product local; it dilutes launched niches but preserves community roots that sustain a breakout. | Action u0 small_community_stand with B_attraction niche->passion 0.28 and breakout stay 0.66. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Small community-rooted stand | Action Small community-rooted stand acts through action slice u0: s_attraction: passion_experiment->passion_experiment 0.68; niche_launched->niche_launched 0.56; global_breakout->global_breakout 0.66 \| s_reach_runway: local_fragile->local_fragile 0.63; local_durable->local_durable 0.46; global_fragile->local_fragile 0.50; global_durable->local_durable 0.36. |
| 1 | Launch niche passion product | Action Launch niche passion product acts through action slice u1: s_attraction: passion_experiment->niche_launched 0.60; niche_launched->niche_launched 0.46; global_breakout->global_breakout 0.48 \| s_reach_runway: local_fragile->local_durable 0.33; local_durable->local_durable 0.45; global_fragile->global_durable 0.30; global_durable->global_durable 0.40. |
| 2 | Scale globally | Action Scale globally acts through action slice u2: s_attraction: passion_experiment->passion_experiment 0.60; niche_launched->global_breakout 0.72; global_breakout->niche_launched 0.54 \| s_reach_runway: local_fragile->global_fragile 0.51; local_durable->global_durable 0.38; global_fragile->global_fragile 0.61; global_durable->global_durable 0.45. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

This model formalizes the essay's student-entrepreneurship thesis: AI and fleets of agents remove hard-skill and mentorship barriers that once gated student founders, letting young founders pursue previously dismissed niche ideas (bespoke hardware, vertical models, dev tools, micro-apps, mods, fan worlds) and turn personal passions into global products, with the prediction that a high-school student will build a $1B business. The decision situation is a young founder deciding among a community-rooted small lemonade stand, launching a niche passion product, and scaling globally. The model abstracts niche product categories, agent tooling, fundraising, and team formation into two state factors: a 3-level attraction state and a 4-level cross-product of audience reach and runway durability.

### Modeling choices

- A young AI-native founder is the decision maker because the essay centers on student founders empowered by agent fleets to launch and scale passion-driven ventures.
- Two state factors structure the model: s_attraction (passion_experiment, niche_launched, global_breakout) tracks venture evidence, and s_reach_runway (local_fragile, local_durable, global_fragile, global_durable) folds audience reach with fragile vs durable student runway.
- Two observation modalities separate traction (lemonade, niche, breakout) from community core strength (weak, strong), exposing friendly-enthusiasm and spillover noise while rewarding durable community roots.
- Three actions represent keeping a small community-rooted stand, launching a niche passion product with agents, and scaling the niche globally.
- A 12-joint-state, 6-joint-observation factored POMDP captures non-monotone effects of premature scaling, over-scaling, and community-rooted sustainment while staying fast for multi-seed simulation.

### Parameter rationale

- A_traction_signal is authored so friends-and-family enthusiasm mimics niche traction (0.24-0.28) and global passion experiments or niche spillover mimic breakout (0.18-0.20, 0.32), while breakouts retain a niche core; A_community_signal makes strong cores rise with attraction and global reach; these are authored illustrative priors, never fitted numbers.
- B_attraction and B_reach_runway encode side effects and reversals: launch converts passion to niche (0.60) and expands organically (0.44); scaling converts niche to breakout (0.72) but stalls from passion (0.60) and fragments breakout (0.54 to niche) while burning runway (durable->fragile 0.42); community-rooted stand sustains breakout (.66) but dilutes niches (.28 to passion).
- C_traction_signal = (-2.0, 0.6, 2.6) and C_community_signal = (-0.5, 0.8) value global breakout and strong community core over niche traction and local traction; all are illustrative authored stakes.
- D_attraction = (0.62, 0.24, 0.14), D_reach_runway = (0.4176, 0.3024, 0.1624, 0.1176), and E = (0.42, 0.36, 0.22) start local and fragile with a launch habit; all are authored illustrative priors.

### Empirical anchors

- Observed progression of student-founded or young founder ventures from first niche launch to audience/revenue expansion across categories.
- Distribution of traction signals—local/friends-and-family sales, engaged niche adoption, and global breakout—and how often early enthusiasm predicts later retention or revenue.
- Share of venture work performed by agent fleets and changes in launch time or cost for previously niche products.
- Counts of student-founded businesses reaching large scale or valuation, and survival/expansion rates for ventures that stay local versus scale.

### Rival explanations

- A capital-and-distribution story holds that venture scale is determined mainly by funding, channels, and team experience rather than niche passion and agent leverage; the model cannot represent financing or competitive dynamics outside its traction states.
- A product-market-fit timing story holds that premature scaling fails and over-scaling fragments focus; the model encodes these effects in B but cannot distinguish them from noise in traction readouts or from founder skill.
- A local-first story holds that small community-rooted stands are a durable end state rather than a dilution risk; the model gives community-rooted building a sustainment niche at breakout but cannot evaluate lifestyle-business goals outside the C preference ordering.

### Policy reading

Design intent: launch a niche passion product from a passion experiment, scale globally once niche traction is plausible, and preserve the community core with a small stand after breakout rather than over-scaling; premature scaling is misaligned. In the seed-0 factored rollout the 18-step action counts are u0/u1/u2 = [0, 12, 6] with max single-action share 0.667, preference gain +1.385, action sequence [1,1,1,1,1,1,2,2,1,2,1,2,1,1,1,2,2,1], and joint-observation sequence [2,0,5,5,5,0,1,2,5,3,0,3,5,5,5,4,2,0]. All seeds 0-4 pass the recorded thresholds (max share 0.56-0.67, preference gain +1.385 to +2.657); implications break down if the modeled domain mechanisms or observations are falsified.

### Revision conditions

- Evidence that friends-and-family enthusiasm rarely predicts niche adoption would lower the o1-from-s0 mimicry entry and make early traction readouts more trustworthy.
- Data showing global scale does not fragment community-rooted breakout ventures would reduce the s2-to-s1 over-scaling risk and weaken the small-stand sustainment role.
- Evidence that launching adjacent niches reliably expands a breakout without fragmentation would raise the sustainment of launch from s2 and alter the late-stage policy.
- Observed distributions of student venture outcomes and agent-fleet productivity would be needed to replace authored C stakes, D prior, and transition probabilities with calibrated parameters.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `niche_passion_signal` | `market` | Observation of a student founder's personal passion or niche interest that could seed a new product. |
| `agent_capability_signal` | `capability` | Observation of the fleet of AI agents available to cover coding, sales, fundraising, and recruiting work. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `venture_stage_choice` | `option` | Three-level signal (small local lemonade stand u0, launch niche passion product u1, or scale globally u2) that downstream startup and market models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Young AI-native founders launch niche, passion-driven products with agents and expand them into large global audiences, with examples reaching significant scale.
- **Failure signal:** Student ventures remain stuck as small local lemonade stands, or niche launches fail to expand beyond an initial small audience.
- **Observable metrics:**
  - number of student-founded AI-native startups launched
  - audience or revenue growth from niche launch to global scale
  - share of venture tasks executed by agent fleets
  - count of student-founded businesses reaching a billion-dollar valuation

## Assumptions and limits

- This is a 12-joint-state, 6-joint-observation illustrative factored categorical POMDP (state factors s_attraction and s_reach_runway, observation modalities o_traction_signal and o_community_signal), not an empirical forecast or test of the 2027 thesis; all matrix entries are authored illustrative priors, not fitted estimates.
- The model compresses a rich real situation into two state factors and two observation modalities; the folded mechanisms (Agent fleet leverage; Niche community core; Runway durability) are represented only through factor levels, transition entries, and custom-element notes.
- Seeds 0-4 all pass the recorded thresholds (max single-action share 0.56-0.67, preference gain +1.385 to +2.657); clearing these diagnostics does not establish real-world validity or a unique policy optimum.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M29/extracted.json`](../../evidence/models/M29/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M29/simulation.json`](../../evidence/models/M29/simulation.json)
- Model evidence summary: [`evidence/models/M29/summary.json`](../../evidence/models/M29/summary.json)
- Active-inference analysis: [`evidence/active_inference/M29.json`](../../evidence/active_inference/M29.json)
- Worked two-step example: [`evidence/worked_examples/M29.json`](../../evidence/worked_examples/M29.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
