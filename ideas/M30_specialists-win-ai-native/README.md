<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M30 — Why specialists will win in AI-native startups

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
| Code | `M30` |
| Number | 30 |
| GNN model name | Spiky-Specialist Team Assembly |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | The New Founder Class |
| Title | Why specialists will win in AI-native startups |
| Contributors | Tom Hammer |
| Contributor team | Speedrun |
| Source heading | Why specialists will win in AI-native startups |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--12) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | yes |

## Figure

![Model 30 (M30) — Spiky-Specialist Team Assembly: six-panel evidence figure](../../manuscript/figures/models/M30.png)

**Model 30 (M30) — Spiky-Specialist Team Assembly.** Six-panel evidence figure for the Big Idea “Why specialists will win in AI-native startups” (Tom Hammer; The New Founder Class), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M30/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_team(3: consensus_generalists/unmanaged_spiky_hire/ai_leveraged_specialists) × s_edge_coverage(4: consensus_thin/consensus_broad/spike_thin/spike_broad); o0–o5 = joint observations over o_output_signal(3: consensus_output/visible_specialist_edge/specialist_generalist_outperformance) × o_coverage_signal(2: weakness_exposed/weakness_covered); u0 = hire_consensus_generalist; u1 = hire_spiky_specialist; u2 = equip_with_ai_leverage. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M30.png) · [vector PDF](../../manuscript/figures/models_pdf/M30.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M30/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M30/simulation.json`. Numbers (M30.1)–(M30.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M30

These equations instantiate the shared family definitions for **M30: Spiky-Specialist Team Assembly** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_team (Team configuration, 3 levels)`; `s_edge_coverage (Judgment edge and AI coverage, 4 levels)`; `o_output_signal (Output signal, 3 levels)`; `o_coverage_signal (Coverage signal, 2 levels)`; `u_0 = hire_consensus_generalist`; `u_1 = hire_spiky_specialist`; `u_2 = equip_with_ai_leverage`

**M30.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `hire_consensus_generalist`, `hire_spiky_specialist`, and `equip_with_ai_leverage`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.3957, 0.09244, 0.1735, \ldots, 0.01112, 0.0003123) \;[12 entries]
\qquad \text{(M30.1)}
$$

**M30.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.24, 0.12, 0.156, \ldots, 0.0416, 0.0224) \;[12 entries]
\qquad \text{(M30.2)}
$$

**M30.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-3.6, -2.4, -0.3, 0.9, 2.4, 3.6)
\qquad \text{(M30.3)}
$$

**M30.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M30.4)}
$$

**M30.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.48, 0.32, 0.2)
\qquad \text{(M30.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “consensus_output × weakness_exposed” (index 0, C = -3.600); the prior is `D = (0.2400, 0.1200, 0.1560, 0.0840, 0.0960, 0.0480, 0.0624, 0.0336, 0.0640, 0.0320, 0.0416, 0.0224)` and the posterior after that observation is `q0 = (0.3957, 0.0924, 0.1735, 0.0365, 0.1472, 0.0189, 0.0580, 0.0066, 0.0547, 0.0051, 0.0111, 0.0003)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -1.443. Values are copied from [`evidence/worked_examples/M30.json`](../../evidence/worked_examples/M30.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — hire_consensus_generalist | (0.373, 0.173, 0.106, 0.050, 0.098, 0.044, 0.027, 0.012, 0.064, 0.028, 0.017, 0.008) | (0.395, 0.310, 0.107, 0.092, 0.045, 0.051) | -1.822 | +0.153 | -1.669 | 0.480 | 4.25e-08 | yes (max \|Δ\| = 1.51e-07) |
| u1 — hire_spiky_specialist | (0.031, 0.008, 0.117, 0.033, 0.108, 0.028, 0.410, 0.117, 0.024, 0.006, 0.091, 0.025) | (0.285, 0.150, 0.262, 0.149, 0.072, 0.081) | -0.866 | +0.198 | -0.668 | 0.320 | 0.2566 | yes (max \|Δ\| = 9.14e-07) |
| **u2 — equip_with_ai_leverage** (selected) | (0.070, 0.231, 0.056, 0.180, 0.026, 0.083, 0.020, 0.063, 0.036, 0.116, 0.029, 0.089) | (0.205, 0.345, 0.088, 0.166, 0.051, 0.144) | -0.804 | +0.232 | -0.572 | 0.200 | 0.7434 | yes (max \|Δ\| = 9.31e-07) |

Highest policy probability at t = 0: u2 — equip_with_ai_leverage, `q(π=u2) = 0.7434`, with EU = -0.804, IG = +0.232, and neg-EFE = -0.572 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — equip_with_ai_leverage (matches highest-probability action: yes). Max |Δneg-EFE| = 1.90e-07; max |Δq(π)| = 9.31e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“equip_with_ai_leverage”) and observation `o0` (“consensus_output × weakness_exposed”), the predicted next state is `p1 = (0.0704, 0.2315, 0.0562, 0.1800, 0.0259, 0.0828, 0.0202, 0.0631, 0.0364, 0.1160, 0.0286, 0.0891)`, the unnormalized update is `(0.0400, 0.0614, 0.0215, 0.0269, 0.0137, 0.0112, 0.0065, 0.0043, 0.0107, 0.0063, 0.0026, 0.0004)`, and the posterior is `q1 = (0.1945, 0.2988, 0.1047, 0.1311, 0.0665, 0.0545, 0.0315, 0.0207, 0.0521, 0.0307, 0.0128, 0.0021)`. PyMDP's committed `simulation.beliefs[1]` is `(0.1945, 0.2988, 0.1047, 0.1311, 0.0665, 0.0545, 0.0315, 0.0207, 0.0521, 0.0307, 0.0128, 0.0021)`, with maximum absolute error 8.65e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The startup founder must infer team configuration s_team (consensus generalists, unmanaged spiky hire, AI-leveraged specialists) and edge/coverage s_edge_coverage (consensus vs non-consensus spike crossed with thin vs broad AI coverage) from o_output_signal and o_coverage_signal. Fluent consensus answers can mimic visible edge, uncovered weaknesses make spiky hires look consensus-grade, and AI leverage without a spike can look broad but homogenize.

### Epistemic value

Information gain comes from actions that reveal whether a spike exists, whether AI coverage actually covers weaknesses, and whether team composition sustains or dilutes the edge: spiky hiring probes for a non-consensus spike, AI leverage tests whether weaknesses become covered, and consensus hiring tests whether breadth complements or dilutes the team.

### Pragmatic value

C_output_signal = (-2.8, 0.5, 3.2) rewards specialist-generalist outperformance most, modestly values visible edge, and penalizes consensus output; C_coverage_signal = (-0.8, 0.4) penalizes exposed weaknesses and mildly rewards coverage. Spiky hiring moves consensus to unmanaged (0.70) and creates a spike (0.76), AI leverage converts unmanaged to leveraged (0.62) and broadens coverage (0.74/0.88) but homogenizes spikes if over-applied, and consensus hiring dilutes spikes (0.46 to consensus) yet sustains leveraged teams (0.60).

### Policy reading

Design intent: hire a spiky specialist when consensus output dominates, equip that specialist with AI leverage to cover weaknesses, and sustain the leveraged team with further spiky hires or complementary consensus breadth rather than over-applying AI or stacking unmanaged spikes. In the seed-0 factored rollout the 16-step action counts are u0/u1/u2 = [0, 5, 11] with max single-action share 0.688, preference gain +0.824, action sequence [2,1,2,2,2,2,1,2,2,1,2,1,2,1,2,2], and joint-observation sequence [0,0,5,3,4,0,1,1,3,1,0,3,1,5,3,3]. All seeds 0-4 pass the recorded thresholds (max share 0.56-0.69, preference gain +0.111 to +2.530); implications break down if the modeled domain mechanisms or observations are falsified.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 16 steps |
| Action counts (seed 0) | u0 hire_consensus_generalist = 0; u1 hire_spiky_specialist = 5; u2 equip_with_ai_leverage = 11 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.565 |
| Max single-action share | 0.688 |
| Preference gain | +0.824 |
| Mean chosen expected utility (EU) | -0.345 |
| Mean chosen information gain (IG) | 0.259 |
| Mean chosen neg-EFE | -0.086 |
| Policy entropy (normalized mean) | 0.304 |
| Belief entropy, initial → final | 0.726 → 0.806 (reduction -0.080) |
| EFE recomputation max abs error | 4.12e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.688 ≤ 0.8); preference-gain check met (PG +0.824 > 0); EFE-consistency check met (max |Δneg-EFE| 4.12e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 2 |
| Max single-action share (behavioral criterion) | 0.875 (not met) | 0.688 (met) |
| Normalized action entropy | 0.343 | 0.565 |
| Preference gain (raw nats) | +1.420 | +0.824 |
| Mean chosen EU (raw nats) | 1.269 | -0.345 |
| Mean chosen IG | 0.151 | 0.259 |

Per-model analysis: [`evidence/active_inference/M30.json`](../../evidence/active_inference/M30.json). Recomputed from `evidence/models/M30/extracted.json`, `evidence/models/M30/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.565–0.624 (mean 0.596); preference gain +0.111–+2.530 (mean +1.150); max action share 0.562–0.688 (mean 0.625).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 5 / 11 | 2 | 0.565 | +0.824 | 0.688 | met |
| 1 | 0 / 7 / 9 | 2 | 0.624 | +1.330 | 0.562 | met |
| 2 | 0 / 5 / 11 | 2 | 0.565 | +0.955 | 0.688 | met |
| 3 | 0 / 6 / 10 | 2 | 0.602 | +0.111 | 0.625 | met |
| 4 | 0 / 7 / 9 | 2 | 0.624 | +2.530 | 0.562 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — hire_consensus_generalist | u1 — hire_spiky_specialist | u2 — equip_with_ai_leverage |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 88 (38.1%) | 143 (61.9%) |
| Best-IG grid points | 6 | 69 | 156 |
| Observed seed-0 action counts | 0 | 5 | 11 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.605); grid-optimal actions: u1 (hire_spiky_specialist), u2 (equip_with_ai_leverage); observed seed-0 actions: u1 (hire_spiky_specialist), u2 (equip_with_ai_leverage); unused in seed 0: u0 (hire_consensus_generalist); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 2 of 3 actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.273 | 0.114 | -0.159 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.706 | 0.452 | -0.254 |
| Preference range `max C - min C` (raw nats) | 5.200 | 7.200 | +2.000 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

AI agents let spiky specialists operate as generalists while keeping their unique non-consensus edge, so AI-native startups that hire uncomfortably spiky specialists for the narrow problem they must win will outperform incumbents that rely on consensus hiring and generic AI answers.

### Request or prediction

Hammer expects 2027 to be the year of the specialist and advises founders to exploit startups' structural hiring advantage by recruiting spiky specialists whose towering strength fits the narrow problem, using AI to reduce the cost of their weaknesses.

### Source excerpt

> Generalists think AI agents are turning them into specialists. I think the bigger opportunity runs counter: agents let specialists operate as generalists, while maintaining their unique edge.

Source: [Why specialists will win in AI-native startups](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--12) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Language models can sound authoritative outside the user's expertise, but in a specialist's own narrow domain their answers often have subtle gaps or are merely consensus, providing no alpha.
2. Startups have a structural advantage over incumbents: they can stomach glaring weaknesses to hire uncomfortably spiky people whose exceptional strength aligns with the narrow problem they must solve.
3. AI-native companies make that tradeoff more palatable by reducing the cost of the specialist's weaknesses.
4. A specialist with exceptional judgment and unique opinions in a narrow technical domain can use AI to be very good at surrounding work while continuing to outperform consensus thinking where the startup needs an edge.
5. Teams built around such specialists capture an edge incumbents cannot replicate, making 2027 the year of the specialist.

### Bottleneck

Incumbents' consensus-driven hiring filters out spiky candidates, and generalist AI answers in a specialist domain are plausible at best or subtly wrong at worst; startups must identify true spikes matched to the narrow problem and pair them with AI to cover weaknesses.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** AI-native startup founder deciding whom to hire and how to deploy AI leverage around a spiky specialist.
- **Preference (`C`, modality log-preferences):** C_output_signal = (-2.8, 0.5, 3.2) over outcomes (consensus_output, visible_specialist_edge, specialist_generalist_outperformance); C_coverage_signal = (-0.8, 0.4) over outcomes (weakness_exposed, weakness_covered); the composed joint preference sums all modality vectors.
- **Dynamics (`B`, factor transitions):** B_team is action-controlled over ['consensus_generalists', 'unmanaged_spiky_hire', 'ai_leveraged_specialists']: u0 (from consensus_generalists: consensus_generalists 0.84, unmanaged_spiky_hire 0.10, ai_leveraged_specialists 0.06, from unmanaged_spiky_hire: consensus_generalists 0.46, unmanaged_spiky_hire 0.40, ai_leveraged_specialists 0.14, from ai_leveraged_specialists: consensus_generalists 0.14, unmanaged_spiky_hire 0.26, ai_leveraged_specialists 0.60); u1 (from consensus_generalists: consensus_generalists 0.18, unmanaged_spiky_hire 0.70, ai_leveraged_specialists 0.12, from unmanaged_spiky_hire: consensus_generalists 0.24, unmanaged_spiky_hire 0.64, ai_leveraged_specialists 0.12, from ai_leveraged_specialists: consensus_generalists 0.12, unmanaged_spiky_hire 0.38, ai_leveraged_specialists 0.50); u2 (from consensus_generalists: consensus_generalists 0.70, unmanaged_spiky_hire 0.14, ai_leveraged_specialists 0.16, from unmanaged_spiky_hire: consensus_generalists 0.14, unmanaged_spiky_hire 0.26, ai_leveraged_specialists 0.60, from ai_leveraged_specialists: consensus_generalists 0.24, unmanaged_spiky_hire 0.48, ai_leveraged_specialists 0.28). B_edge_coverage is action-controlled over ['consensus_thin', 'consensus_broad', 'spike_thin', 'spike_broad']: u0 (from consensus_thin: consensus_thin 0.62, consensus_broad 0.24, spike_thin 0.10, spike_broad 0.04, from consensus_broad: consensus_thin 0.43, consensus_broad 0.43, spike_thin 0.07, spike_broad 0.07, from spike_thin: consensus_thin 0.42, consensus_broad 0.16, spike_thin 0.30, spike_broad 0.12, from spike_broad: consensus_thin 0.29, consensus_broad 0.29, spike_thin 0.21, spike_broad 0.21); u1 (from consensus_thin: consensus_thin 0.20, consensus_broad 0.04, spike_thin 0.62, spike_broad 0.14, from consensus_broad: consensus_thin 0.14, consensus_broad 0.10, spike_thin 0.44, spike_broad 0.32, from spike_thin: consensus_thin 0.10, consensus_broad 0.02, spike_thin 0.72, spike_broad 0.16, from spike_broad: consensus_thin 0.07, consensus_broad 0.05, spike_thin 0.51, spike_broad 0.37); u2 (from consensus_thin: consensus_thin 0.16, consensus_broad 0.46, spike_thin 0.10, spike_broad 0.28, from consensus_broad: consensus_thin 0.07, consensus_broad 0.55, spike_thin 0.05, spike_broad 0.33, from spike_thin: consensus_thin 0.11, consensus_broad 0.31, spike_thin 0.15, spike_broad 0.43, from spike_broad: consensus_thin 0.05, consensus_broad 0.37, spike_thin 0.07, spike_broad 0.51).
- **Prior (`D`, factor priors):** D_team = (0.6, 0.24, 0.16) over ['consensus_generalists', 'unmanaged_spiky_hire', 'ai_leveraged_specialists']; D_edge_coverage = (0.4, 0.2, 0.26, 0.14) over ['consensus_thin', 'consensus_broad', 'spike_thin', 'spike_broad']; factor priors compose into the joint prior over all joint states.
- **Habit (`E`, action prior):** E = (0.48, 0.32, 0.2) over actions (hire_consensus_generalist, hire_spiky_specialist, equip_with_ai_leverage).
- **Key tradeoff:** Tolerating glaring weaknesses to hire a spiky specialist and covering them with AI leverage versus consensus hiring that dilutes edge but supplies complementary breadth; stacking more spikes without AI support or over-applying AI coverage both have diminishing or homogenizing returns.
- **Horizon:** 16 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_team` | Team configuration | 3 | consensus_generalists / unmanaged_spiky_hire / ai_leveraged_specialists | How the team is composed and supported. |
| 1 | `s_edge_coverage` | Judgment edge and AI coverage | 4 | consensus_thin / consensus_broad / spike_thin / spike_broad | Cross-product of judgment edge (consensus vs non-consensus spike) and AI coverage of surrounding weaknesses (thin vs broad). |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_output_signal` | Output signal | 3 | consensus_output / visible_specialist_edge / specialist_generalist_outperformance | Observed quality and distinctiveness of team output. |
| 1 | `o_coverage_signal` | Coverage signal | 2 | weakness_exposed / weakness_covered | Observed whether surrounding weaknesses are covered. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Spiky specialist | `actor` | An uncomfortably spiky candidate with towering narrow judgment and glaring weaknesses matched to the startup's narrow problem. | s_team unmanaged_spiky_hire level, s_edge_coverage spike levels, action u1 hire_spiky_specialist, and B_team consensus->unmanaged 0.70. |
| Gell-Mann amnesia | `observation_signal` | AI or consensus answers sound authoritative outside expertise yet are merely consensus or subtly wrong in a specialist domain. | o_output_signal consensus_output / visible_specialist_edge confusion and o_coverage_signal weakness_exposed; B_team u2 from consensus stays consensus 0.70. |
| AI leverage coverage | `instrument` | AI agents cover surrounding work so the specialist's weaknesses matter less while the spike remains the edge. | s_edge_coverage broad coverage levels, action u2 equip_with_ai_leverage, and B_edge_coverage thin->broad 0.74/0.88. |
| Incumbent consensus hiring filter | `institution` | Large-company hiring panels err toward consensus and veto spiky candidates with glaring weaknesses. | Action u0 hire_consensus_generalist transitions and habit E weight 0.48; o_output_signal consensus_output penalty in C_output_signal. |
| Weakness overload | `failure_mode` | Stacking multiple spiky hires without AI coverage multiplies weaknesses and coordination costs rather than adding teams. | B_team u1 from unmanaged_spiky_hire: 0.64 stays unmanaged, 0.24 returns consensus, 0.12 leveraged; o_coverage_signal exposes weaknesses 0.80 with thin AI coverage. |
| Complementary consensus breadth | `action_lever` | A consensus generalist hire can absorb routine breadth around an already AI-leveraged specialist team. | B_team u0 from ai_leveraged_specialists: 0.60 stays leveraged, 0.26 unmanaged, 0.14 consensus; supports o_coverage_signal covered 0.50 broad even under consensus hiring. |
| Non-consensus alpha | `incentive` | Startups win by exploiting narrow structural advantages and non-consensus answers rather than excellent consensus output. | C_output_signal = (-2.4, 0.5, 3.0) and C_coverage_signal = (-0.8, 0.7) prefer spike-broad outperformance. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | hire_consensus_generalist | Action hire_consensus_generalist acts through action slice u0: s_team: consensus_generalists->consensus_generalists 0.84; unmanaged_spiky_hire->consensus_generalists 0.46; ai_leveraged_specialists->ai_leveraged_specialists 0.60 \| s_edge_coverage: consensus_thin->consensus_thin 0.62; consensus_broad->consensus_thin 0.43; spike_thin->consensus_thin 0.42; spike_broad->consensus_thin 0.29. |
| 1 | hire_spiky_specialist | Action hire_spiky_specialist acts through action slice u1: s_team: consensus_generalists->unmanaged_spiky_hire 0.70; unmanaged_spiky_hire->unmanaged_spiky_hire 0.64; ai_leveraged_specialists->ai_leveraged_specialists 0.50 \| s_edge_coverage: consensus_thin->spike_thin 0.62; consensus_broad->spike_thin 0.44; spike_thin->spike_thin 0.72; spike_broad->spike_thin 0.51. |
| 2 | equip_with_ai_leverage | Action equip_with_ai_leverage acts through action slice u2: s_team: consensus_generalists->consensus_generalists 0.70; unmanaged_spiky_hire->ai_leveraged_specialists 0.60; ai_leveraged_specialists->unmanaged_spiky_hire 0.48 \| s_edge_coverage: consensus_thin->consensus_broad 0.46; consensus_broad->consensus_broad 0.55; spike_thin->spike_broad 0.43; spike_broad->spike_broad 0.51. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

This model formalizes the essay's specialist thesis: generalists think AI turns them into specialists, but agents let specialists operate as generalists while keeping their unique edge; language models can sound authoritative outside one's expertise (Gell-Mann amnesia) yet offer consensus answers or subtle gaps in a specialist's own domain, so startups win by hiring uncomfortably spiky people whose towering strength fits the narrow problem and using AI to reduce the cost of their glaring weaknesses. The decision situation is a startup founder assembling and supporting a team. The model abstracts individual personalities, hiring processes, org design, and labor markets into two state factors: a 3-level team configuration and a 4-level cross-product of judgment edge and AI weakness coverage.

### Modeling choices

- The AI-native startup founder is the decision maker because the essay asks founders to hire spiky specialists and deploy AI around them as a deliberate structural advantage over incumbents.
- Two state factors structure the model: s_team (consensus_generalists, unmanaged_spiky_hire, ai_leveraged_specialists) tracks composition, and s_edge_coverage (consensus_thin, consensus_broad, spike_thin, spike_broad) folds non-consensus edge with AI coverage of weaknesses.
- Two observation modalities separate output quality (consensus_output, visible_specialist_edge, specialist_generalist_outperformance) from coverage (weakness_exposed, weakness_covered), preserving Gell-Mann-amnesia confusion and visible weaknesses.
- Three actions encode hiring a consensus generalist, hiring a spiky specialist, and equipping the specialist with AI leverage.
- A 12-joint-state, 6-joint-observation factored POMDP captures weakness overload from stacking spikes, AI homogenization/saturation when over-applied, and the late-stage complementary breadth of consensus hires.

### Parameter rationale

- A_output_signal is authored so consensus teams with consensus judgment read consensus 0.78-0.86, latent spikes with broad coverage show visible edge/outperformance, unmanaged spikes expose weaknesses (0.40 thin consensus output), and leveraged spike-broad states read outperformance 0.70; A_coverage_signal exposes thin coverage 0.80 unmanaged vs 0.08 covered leveraged-broad; these are authored illustrative priors, never fitted numbers.
- B_team and B_edge_coverage encode side effects and reversals: spiky hiring moves consensus to unmanaged (0.70) and creates a spike (0.76), stacking spikes stays unmanaged (0.64), AI leverage converts unmanaged to leveraged (0.62) and broadens coverage (0.74/0.88) while homogenizing spikes and saturating, consensus hiring dilutes unmanaged (0.46) yet sustains leveraged teams (0.60).
- C_output_signal = (-2.4, 0.5, 3.0) and C_coverage_signal = (-0.8, 0.7) reward non-consensus outperformance and coverage while penalizing consensus output and exposed weaknesses; all are authored illustrative stakes.
- D_team = (0.56, 0.26, 0.18), D_edge_coverage = (0.3472, 0.2128, 0.2728, 0.1672), and E = (0.48, 0.32, 0.20) start near a consensus team with consensus judgment and thin AI coverage; all are authored illustrative priors.

### Empirical anchors

- Performance of teams built around spiky specialists with AI support versus consensus-hired teams on narrow target problems and adjacent generalist work.
- Hiring outcomes for candidates with exceptional narrow strengths and glaring weaknesses, including time-to-hire and incumbent screening rejection rates.
- Frequency of authoritative-but-wrong or merely consensus AI answers in specialist domains, and whether AI coverage reduces time spent on surrounding non-specialist work.
- Retention and coordination costs when stacking multiple specialists versus adding AI leverage or complementary generalists.

### Rival explanations

- A generalist-advantage story holds that balanced teams with AI are more adaptable and resilient than spiky hires; the model allows consensus hiring to sustain an AI-leveraged team but cannot represent breadth across changing problems over time.
- An AI-substitution story holds that AI agents alone can supply specialist judgment and make hiring spiky humans unnecessary; the model's consensus-output state and Gell-Mann-amnesia confusions only proxy this, without modeling model capability growth.
- A star-hire story holds that one exceptional specialist suffices without AI or complementary hires; the model explicitly includes weakness overload from stacking spikes and a consolidation role for consensus breadth, but cannot separate individual talent from team process.

### Policy reading

Design intent: hire a spiky specialist when consensus output dominates, equip that specialist with AI leverage to cover weaknesses, and sustain the leveraged team with further spiky hires or complementary consensus breadth rather than over-applying AI or stacking unmanaged spikes. In the seed-0 factored rollout the 16-step action counts are u0/u1/u2 = [0, 5, 11] with max single-action share 0.688, preference gain +0.824, action sequence [2,1,2,2,2,2,1,2,2,1,2,1,2,1,2,2], and joint-observation sequence [0,0,5,3,4,0,1,1,3,1,0,3,1,5,3,3]. All seeds 0-4 pass the recorded thresholds (max share 0.56-0.69, preference gain +0.111 to +2.530); implications break down if the modeled domain mechanisms or observations are falsified.

### Revision conditions

- Evidence that AI agents provide reliable non-consensus judgment in specialist domains would reduce the need for spiky human hires and revise the consensus-to-spike transition value.
- Data showing stacked spiky specialists perform well without AI coverage would raise the s1-to-s1/s2 entries for spiky hiring and weaken the weakness-overload mechanism.
- Evidence that consensus generalists consistently outperform specialists with AI on narrow target problems would flip the relative value of consensus output versus visible edge in C and the policy reading.
- Measurements of AI-coverage diminishing returns and homogenization would recalibrate the u2 entries on s2 and the AI-leverage conversion rate on s1.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `candidate_spike_signal` | `capability` | Observation of a candidate's towering strength and glaring weaknesses relative to the narrow problem the startup must solve. |
| `ai_leverage_readiness` | `resource` | Observation of how well AI agents can cover the non-specialist work surrounding a specialist's domain. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `team_assembly_choice` | `option` | Three-level signal (hire consensus generalist u0, hire spiky specialist u1, or equip specialist with AI leverage u2) that downstream hiring and organization models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** AI-native startups that pair spiky specialists with AI leverage outperform consensus-hiring teams on the narrow problems they target, and specialists operate effectively across adjacent generalist work.
- **Failure signal:** Spiky hires fail because weaknesses overwhelm the team, AI fails to cover surrounding work, or consensus teams match them with no edge.
- **Observable metrics:**
  - performance of AI-native teams relative to consensus-hired incumbents
  - breadth of work a spiky specialist covers with AI support
  - time to hire and retain spiky specialists
  - rate of non-consensus answers providing alpha in the startup's target domain

## Assumptions and limits

- This is a 12-joint-state, 6-joint-observation illustrative factored categorical POMDP (state factors s_team and s_edge_coverage, observation modalities o_output_signal and o_coverage_signal), not an empirical forecast or test of the 2027 thesis; all matrix entries are authored illustrative priors, not fitted estimates.
- The model compresses a rich real situation into two state factors and two observation modalities; the folded mechanisms (Spiky specialist; Gell-Mann amnesia; AI leverage coverage) are represented only through factor levels, transition entries, and custom-element notes.
- Seeds 0-4 all pass the recorded thresholds (max single-action share 0.56-0.69, preference gain +0.111 to +2.530); clearing these diagnostics does not establish real-world validity or a unique policy optimum.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M30/extracted.json`](../../evidence/models/M30/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M30/simulation.json`](../../evidence/models/M30/simulation.json)
- Model evidence summary: [`evidence/models/M30/summary.json`](../../evidence/models/M30/summary.json)
- Active-inference analysis: [`evidence/active_inference/M30.json`](../../evidence/active_inference/M30.json)
- Worked two-step example: [`evidence/worked_examples/M30.json`](../../evidence/worked_examples/M30.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
