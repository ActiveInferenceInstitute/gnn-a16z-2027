<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M30 — Why specialists will win in AI-native startups

> **Generated file (v3 catalog).** This page is generated from [`section.yaml`](section.yaml),
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml), and committed
> v3 evidence under [`evidence/`](../../evidence/) by `scripts/build_repo.py`, including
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

**Model 30 (M30) — Spiky-Specialist Team Assembly.** Six-panel evidence figure for the Big Idea “Why specialists will win in AI-native startups” (Tom Hammer; The New Founder Class), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M30/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Consensus generalist team; s1 = Spiky specialist hired; s2 = AI-leveraged specialist team; o0 = Consensus output; o1 = Specialist edge visible; o2 = Specialist-as-generalist outperformance; u0 = Hire a consensus generalist; u1 = Hire a spiky specialist; u2 = Equip the specialist with AI leverage. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M30.png) · [vector PDF](../../manuscript/figures/models_pdf/M30.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M30/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M30/simulation.json`. Numbers (M30.1)–(M30.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M30

These equations instantiate the shared family definitions for **M30: Spiky-Specialist Team Assembly** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Consensus generalist team`; `s_1 = Spiky specialist hired`; `s_2 = AI-leveraged specialist team`; `o_0 = Consensus output`; `o_1 = Specialist edge visible`; `o_2 = Specialist-as-generalist outperformance`; `u_0 = Hire a consensus generalist`; `u_1 = Hire a spiky specialist`; `u_2 = Equip the specialist with AI leverage`

**M30.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Hire a consensus generalist`, `Hire a spiky specialist`, and `Equip the specialist with AI leverage`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.780658, 0.206927, 0.0124156)
\qquad \text{(M30.1)}
$$

**M30.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.56, 0.25, 0.19)
\qquad \text{(M30.2)}
$$

**M30.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.2, 0.6, 2.8)
\qquad \text{(M30.3)}
$$

**M30.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M30.4)}
$$

**M30.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.48, 0.32, 0.2)
\qquad \text{(M30.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Consensus output” (index 0, C = -2.200); the prior is `D = (0.5600, 0.2500, 0.1900)` and the posterior after that observation is `q0 = (0.7807, 0.2069, 0.0124)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.207. Values are copied from [`evidence/worked_examples/M30.json`](../../evidence/worked_examples/M30.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Hire a consensus generalist | (0.717, 0.195, 0.088) | (0.536, 0.327, 0.137) | -0.598 | +0.149 | -0.449 | 0.480 | 8.52e-05 | yes (max \|Δ\| = 5.15e-08) |
| u1 — Hire a spiky specialist | (0.212, 0.664, 0.124) | (0.392, 0.416, 0.193) | -0.073 | +0.162 | +0.089 | 0.320 | 0.3126 | yes (max \|Δ\| = 1.59e-07) |
| **u2 — Equip the specialist with AI leverage** (selected) | (0.609, 0.149, 0.242) | (0.454, 0.296, 0.250) | -0.119 | +0.287 | +0.168 | 0.200 | 0.6873 | yes (max \|Δ\| = 1.27e-07) |

Highest policy probability at t = 0: u2 — Equip the specialist with AI leverage, `q(π=u2) = 0.6873`, with EU = -0.119, IG = +0.287, and neg-EFE = +0.168 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Equip the specialist with AI leverage (matches highest-probability action: yes). Max |Δneg-EFE| = 6.30e-08; max |Δq(π)| = 1.59e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Equip the specialist with AI leverage”) and observation `o0` (“Consensus output”), the predicted next state is `p1 = (0.6089, 0.1491, 0.2421)`, the unnormalized update is `(0.3897, 0.0566, 0.0073)`, and the posterior is `q1 = (0.8591, 0.1249, 0.0160)`. PyMDP's committed `simulation.beliefs[1]` is `(0.8591, 0.1249, 0.0160)`, with maximum absolute error 7.83e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The startup founder cannot directly observe whether the team is a consensus generalist group, an unmanaged spiky specialist hire, or an AI-leveraged specialist team. A fluent consensus answer can look like a specialist edge (o1 from s0 = 0.30), a spiky hire's uncovered weaknesses make its output look consensus-grade (o0 from s1 = 0.38) and a rare spike hit can mimic broad outperformance (o2 from s1 = 0.12), while an AI-leveraged team still shows a visible edge without full breadth (o1 from s2 = 0.16).

### Epistemic value

Information gain comes from actions that spread predicted next-state mass across team configurations whose output signatures differ. Hiring a spiky specialist can resolve a consensus team into an unmanaged spike or a still-consensus outcome; AI leverage can resolve a spiky hire into broad outperformance, a lingering spike, or a misdirected consensus result; consensus hiring can resolve an unmanaged spike into dilution or a leveraged team into consolidated breadth. Because consensus output can masquerade as edge or vice versa, the founder learns by testing whether an edge survives AI coverage and whether broad outperformance persists.

### Pragmatic value

C = (-2.2, 0.6, 2.8) strongly rewards specialist-as-generalist outperformance, positively values a visible edge, and penalizes consensus output. Spiky hiring is the route from a consensus team to a specialist hire (s0->s1 = 0.68) and sustains an AI-leveraged team; AI leverage is the conversion move from unmanaged spike to leveraged team (s1->s2 = 0.62) but is misaligned without a specialist (s0->s0 = 0.74) and saturates once leveraged (s2->s1 = 0.46); consensus hiring is misaligned early but consolidates an already leveraged team (s2->s2 = 0.62).

### Policy reading

Design intent: hire a spiky specialist when consensus output dominates, equip that specialist with AI leverage when a visible edge signals uncovered weaknesses, and use a complementary consensus generalist or further spiky hires to sustain an AI-leveraged team; AI leverage is misaligned before a specialist exists. On seed 0 the 16-step rollout uses all three actions with counts u0/u1/u2 = [6, 1, 9], max single-action share 0.562, preference gain +0.894, action sequence [2,1,2,0,0,2,2,2,0,2,2,2,2,0,0,0], and observation sequence [0,0,2,2,2,0,1,1,2,1,0,1,0,2,2,2]. Seeds 0-4 all pass the recorded thresholds (max share 0.50-0.69, preference gain +0.657 to +1.694); seed 0 exercises all three actions while seed 4 uses two.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 16 steps |
| Action counts (seed 0) | u0 Hire a consensus generalist = 6; u1 Hire a spiky specialist = 1; u2 Equip the specialist with AI leverage = 9 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.787 |
| Max single-action share | 0.562 |
| Preference gain | +0.894 |
| Mean chosen expected utility (EU) | 0.556 |
| Mean chosen information gain (IG) | 0.312 |
| Mean chosen neg-EFE | 0.868 |
| Policy entropy (normalized mean) | 0.113 |
| Belief entropy, initial → final | 0.522 → 0.300 (reduction +0.222) |
| EFE recomputation max abs error | 1.80e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.562 ≤ 0.8); preference-gain check met (PG +0.894 > 0); EFE-consistency check met (max |Δneg-EFE| 1.80e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.875 (not met) | 0.562 (met) |
| Normalized action entropy | 0.343 | 0.787 |
| Preference gain (raw nats) | +1.420 | +0.894 |
| Mean chosen EU (raw nats) | 1.269 | 0.556 |
| Mean chosen IG | 0.151 | 0.312 |

Per-model analysis: [`evidence/active_inference/M30.json`](../../evidence/active_inference/M30.json). Recomputed from `evidence/models/M30/extracted.json`, `evidence/models/M30/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.624–0.802 (mean 0.742); preference gain +0.657–+1.694 (mean +0.944); max action share 0.500–0.688 (mean 0.575).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 6 / 1 / 9 | 3 | 0.787 | +0.894 | 0.562 | met |
| 1 | 7 / 1 / 8 | 3 | 0.802 | +0.719 | 0.500 | met |
| 2 | 4 / 1 / 11 | 3 | 0.708 | +0.657 | 0.688 | met |
| 3 | 6 / 1 / 9 | 3 | 0.787 | +0.757 | 0.562 | met |
| 4 | 9 / 0 / 7 | 2 | 0.624 | +1.694 | 0.562 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Hire a consensus generalist | u1 — Hire a spiky specialist | u2 — Equip the specialist with AI leverage |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 57 (24.7%) | 38 (16.5%) | 136 (58.9%) |
| Best-IG grid points | 81 | 1 | 149 |
| Observed seed-0 action counts | 6 | 1 | 9 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.868); grid-optimal actions: u0 (Hire a consensus generalist), u1 (Hire a spiky specialist), u2 (Equip the specialist with AI leverage); observed seed-0 actions: u0 (Hire a consensus generalist), u1 (Hire a spiky specialist), u2 (Equip the specialist with AI leverage); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.273 | 0.179 | -0.094 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.706 | 0.551 | -0.154 |
| Preference range `max C - min C` (raw nats) | 5.200 | 5.000 | -0.200 |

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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** AI-native startup founder deciding whom to hire—a consensus generalist or a spiky specialist—and how to deploy AI leverage around a specialist.
- **Preference (`C`):** C = (-2.2, 0.6, 2.8) ranks o2 specialist-as-generalist outperformance (2.8) above o1 visible specialist edge (0.6) above o0 consensus output (-2.2): non-consensus outperformance is the target, a visible spike is positive but incomplete, and consensus output is penalized.
- **Dynamics (`B`):** Spiky hiring (u1) moves a consensus team to a specialist hire (s0->s1 = 0.68) but stacking spikes without AI support keeps or degrades the unmanaged spike state (s1->s1 = 0.62, s1->s0 = 0.26); AI leverage (u2) converts a spiky hire into an AI-leveraged team (s1->s2 = 0.62) but on a consensus team mostly yields consensus output (s0->s0 = 0.74) and saturates once already leveraged (s2->s2 = 0.36, s2->s1 = 0.46); consensus hiring (u0) dilutes an unmanaged spike (s1->s0 = 0.44) yet sustains an AI-leveraged team through complementary breadth (s2->s2 = 0.62). A encodes the Gell-Mann-amnesia confusion that consensus output can look like specialist edge (0.30) and that a spiky hire's weaknesses look consensus-grade (0.38).
- **Prior (`D`):** D = (0.56, 0.25, 0.19) starts mostly with a consensus generalist team, some probability on a spiky hire, and little on an AI-leveraged team, reflecting typical startup teams before founders deliberately hire and support spiky specialists.
- **Key tradeoff:** Tolerating glaring weaknesses to hire a spiky specialist and pairing them with AI leverage, versus consensus hiring that dilutes edge but can supply complementary breadth once AI leverage exists; stacking more spikes or more AI tools has diminishing or risky returns.
- **Horizon:** 16 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Consensus generalist team | Balanced hires with no glaring weaknesses and no exceptional edge produce consensus output. |
| 1 | Spiky specialist hired | An uncomfortably spiky specialist with towering narrow judgment and glaring weaknesses is on board without AI coverage. |
| 2 | AI-leveraged specialist team | AI covers the specialist's weaknesses across surrounding work while the specialist keeps a non-consensus edge, producing specialist-as-generalist performance. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Consensus output | Plausible but consensus-grade results with no differentiated alpha; dominant for a consensus team (0.64) but a spiky hire whose weaknesses show looks consensus-grade too (0.38), while an AI-leveraged team rarely looks this way (0.03). |
| 1 | Specialist edge visible | Exceptional narrow judgment shows while surrounding weaknesses are also apparent; dominant for a spiky hire (0.50), but a fluent consensus answer can look like a specialist edge (0.30) and an AI-leveraged team still shows a visible spike (0.16). |
| 2 | Specialist-as-generalist outperformance | Unique non-consensus judgment plus broad AI-enabled execution beats consensus thinking; dominant for an AI-leveraged specialist team (0.81), but a rare spike hit can mimic broad outperformance (0.12) and consensus output rarely does (0.06). |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Hire a consensus generalist | Hire a consensus generalist: keeps a consensus team in place (s0->s0 = 0.80, s0->s1 = 0.14), dilutes a spiky hire toward consensus (s1->s0 = 0.44, s1->s1 = 0.40, s1->s2 = 0.16), and once a specialist team is AI-leveraged acts as a complementary breadth operator that sustains it (s2->s2 = 0.62, s2->s1 = 0.26, s2->s0 = 0.12). |
| 1 | Hire a spiky specialist | Hire a spiky specialist: moves a consensus team to an unmanaged spike (s0->s1 = 0.68, s0->s0 = 0.20, s0->s2 = 0.12), stacking more spikes without AI support multiplies weaknesses and coordination cost (s1->s0 = 0.26, s1->s1 = 0.62, s1->s2 = 0.12), and further spiky hires sustain an AI-leveraged team (s2->s2 = 0.42, s2->s1 = 0.42, s2->s0 = 0.16). |
| 2 | Equip the specialist with AI leverage | Equip the specialist with AI leverage: on a consensus team it mostly produces plausible consensus output and can homogenize the team (s0->s0 = 0.74, s0->s1 = 0.12, s0->s2 = 0.14), converts a spiky hire into an AI-leveraged team (s1->s2 = 0.62, s1->s1 = 0.24, s1->s0 = 0.14) with Gell-Mann-amnesia failures sending the specialist astray, and re-equipping an already leveraged team has diminishing returns (s2->s2 = 0.36, s2->s1 = 0.46, s2->s0 = 0.18). |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

This model formalizes the essay's specialist thesis: generalists think AI turns them into specialists, but agents let specialists operate as generalists while keeping their unique edge; language models can sound authoritative outside one's expertise (Gell-Mann amnesia) yet offer consensus answers or subtle gaps in a specialist's own domain, so startups win by hiring uncomfortably spiky people whose towering strength fits the narrow problem and using AI to reduce the cost of their glaring weaknesses. The decision situation is a startup founder assembling and supporting a team. The model abstracts away individual personalities, hiring processes, org design, and labor markets into three configurations and three personnel/AI moves.

### Modeling choices

- The AI-native startup founder is the decision maker because the essay asks founders to hire spiky specialists and deploy AI around them as a deliberate structural advantage over incumbents.
- Three hidden states separate consensus generalist team, unmanaged spiky specialist hire, and AI-leveraged specialist team, because the value of a spike depends on whether AI covers its weaknesses.
- Three observations represent consensus output, visible specialist edge, and specialist-as-generalist outperformance, preserving Gell-Mann-amnesia confusion and the way weaknesses mask an edge.
- Three actions correspond to hiring a consensus generalist, hiring a spiky specialist, and equipping the specialist with AI leverage; consensus hiring is not a pure foil because it can complement a leveraged team.
- A 3x3x3 POMDP is useful because hiring spikes without support can backfire, AI leverage saturates if over-applied, and consensus breadth has a late-stage consolidation role, while remaining an auditable illustration.

### Parameter rationale

- A is authored so a fluent consensus answer can look like specialist edge (0.30), spiky-hire weaknesses make output look consensus-grade (0.38), rare spike hits mimic broad outperformance (0.12), and an AI-leveraged team reads outperformance (0.81); these are authored illustrative priors, not fitted or estimated numbers.
- B encodes state-contingent effects and reversals: spiky hiring moves consensus teams to unmanaged spikes (0.68) but stacking spikes without AI support stalls or degrades (s1->s1 = 0.62, s1->s0 = 0.26), AI leverage converts spiky hires (s1->s2 = 0.62) but on consensus teams mostly yields consensus output (s0->s0 = 0.74), and consensus hiring dilutes spikes (s1->s0 = 0.44) yet complements AI-leveraged teams (s2->s2 = 0.62).
- C = (-2.2, 0.6, 2.8) makes consensus output a penalty, a visible spike a modest positive, and specialist-as-generalist outperformance the target, matching the essay's distinction between consensus answers without alpha and spiky judgment amplified by AI.
- D = (0.56, 0.25, 0.19) and E = (0.48, 0.32, 0.20) start mostly with a consensus generalist team and reflect incumbent-style consensus hiring; all values are illustrative authored priors, never fitted estimates.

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

The contingent policy implies founders should first hire for a genuine spike matched to the narrow problem, then invest in AI leverage around that person's weaknesses, and use complementary consensus breadth or further spiky hires to sustain a leveraged team rather than over-applying AI or stacking unmanaged spikes. For institutional design it implies startups should protect non-consensus hiring from large-panel vetoes while pairing it with AI support systems. The implications break down if AI can reliably supply the spike itself, if consensus teams match outperformance through breadth, or if coordination costs dominate any single-spike advantage.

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

- This 3x3x3 hiring POMDP is a qualitative toy model rather than a forecast or empirical test of the claim that 2027 will be the year of the specialist; all matrix values are authored hand-chosen priors.
- The consensus-generalist action u0 is not a pure foil: besides diluting an unmanaged spike, it is modeled as a complementary breadth hire that can sustain an already AI-leveraged specialist team; this is an illustrative mechanism, not a claim the essay endorses.
- Team composition, hiring process, and AI coverage collapse into three postures, omitting individual personalities, org design, and labor-market dynamics.
- Seeds 0-4 all pass (max single-action share 0.50-0.69, preference gain +0.657 to +1.694); seed 0 exercises all three actions while seed 4 uses two, and these threshold checks do not show that spiky-specialist teams outperform in practice.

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
