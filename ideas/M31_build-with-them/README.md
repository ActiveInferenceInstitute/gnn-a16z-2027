<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M31 — Build with them, not for them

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
| Code | `M31` |
| Number | 31 |
| GNN model name | Design-Partner Discovery Loop |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | The New Founder Class |
| Title | Build with them, not for them |
| Contributors | Marcus Segal |
| Contributor team | Speedrun |
| Source heading | Build with them, not for them |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--13) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prescription` |
| Call to builders | yes |

## Figure

![Model 31 (M31) — Design-Partner Discovery Loop: six-panel evidence figure](../../manuscript/figures/models/M31.png)

**Model 31 (M31) — Design-Partner Discovery Loop.** Six-panel evidence figure for the Big Idea “Build with them, not for them” (Marcus Segal; The New Founder Class), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M31/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Speculative whiteboard build; s1 = Partner-shaped learning; s2 = Validated pull; o0 = Thin or no sign-up; o1 = Partner engagement; o2 = Paid pull and expansion; u0 = Build from the whiteboard; u1 = Co-build with a design partner; u2 = Test paid pull. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M31.png) · [vector PDF](../../manuscript/figures/models_pdf/M31.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M31/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M31/simulation.json`. Numbers (M31.1)–(M31.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M31

These equations instantiate the shared family definitions for **M31: Design-Partner Discovery Loop** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Speculative whiteboard build`; `s_1 = Partner-shaped learning`; `s_2 = Validated pull`; `o_0 = Thin or no sign-up`; `o_1 = Partner engagement`; `o_2 = Paid pull and expansion`; `u_0 = Build from the whiteboard`; `u_1 = Co-build with a design partner`; `u_2 = Test paid pull`

**M31.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Build from the whiteboard`, `Co-build with a design partner`, and `Test paid pull`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.880435, 0.0988142, 0.020751)
\qquad \text{(M31.1)}
$$

**M31.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.66, 0.2, 0.14)
\qquad \text{(M31.2)}
$$

**M31.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.6, 0.6, 2.4)
\qquad \text{(M31.3)}
$$

**M31.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M31.4)}
$$

**M31.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.48, 0.34, 0.18)
\qquad \text{(M31.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Thin or no sign-up” (index 0, C = -2.600); the prior is `D = (0.6600, 0.2000, 0.1400)` and the posterior after that observation is `q0 = (0.8804, 0.0988, 0.0208)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.307. Values are copied from [`evidence/worked_examples/M31.json`](../../evidence/worked_examples/M31.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Build from the whiteboard | (0.798, 0.141, 0.061) | (0.463, 0.372, 0.165) | -0.584 | +0.085 | -0.499 | 0.480 | 1.81e-07 | yes (max \|Δ\| = 1.24e-07) |
| **u1 — Co-build with a design partner** (selected) | (0.093, 0.758, 0.148) | (0.211, 0.535, 0.254) | +0.383 | +0.110 | +0.493 | 0.340 | 0.9999 | yes (max \|Δ\| = 1.59e-07) |
| u2 — Test paid pull | (0.589, 0.248, 0.163) | (0.377, 0.390, 0.233) | -0.189 | +0.162 | -0.027 | 0.180 | 1.29e-04 | yes (max \|Δ\| = 3.30e-09) |

Highest policy probability at t = 0: u1 — Co-build with a design partner, `q(π=u1) = 0.9999`, with EU = +0.383, IG = +0.110, and neg-EFE = +0.493 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Co-build with a design partner (matches highest-probability action: yes). Max |Δneg-EFE| = 1.59e-07; max |Δq(π)| = 1.22e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Co-build with a design partner”) and observation `o0` (“Thin or no sign-up”), the predicted next state is `p1 = (0.0932, 0.7585, 0.1483)`, the unnormalized update is `(0.0504, 0.1517, 0.0089)`, and the posterior is `q1 = (0.2387, 0.7191, 0.0422)`. PyMDP's committed `simulation.beliefs[1]` is `(0.2387, 0.7191, 0.0422)`, with maximum absolute error 1.05e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The founder cannot directly observe whether the product is still a whiteboard guess, is being shaped by a committed design partner's real workflow, or has reached validated pull with paid contracts and expansion. Friendly uncommitted prospects can emit an engagement-like signal from speculative build (o1 from s0 = 0.34) and a free pilot can look like paid pull (o2 from s0 = 0.12); partner-shaped learning still meets declines from other prospects (o0 from s1 = 0.20) and early conversions (o2 from s1 = 0.18); validated pull shows ongoing partner workflow requests (o1 from s2 = 0.18) and occasional churn (0.12).

### Epistemic value

Information gain comes from actions that spread predicted next-state mass across evidence positions the likelihood only partly separates. Co-building can resolve speculative build into partner-shaped learning, continued guessing, or early paid conversion; paid-pull testing can resolve partner-shaped learning into validated pull, friendly non-signing, or procurement delay; vision-led building can reveal whether a validated-pull position survives without partner demands or slips back to guesswork. Because friendly feedback and free pilots mimic stronger signals, the founder learns by watching whether engagement produces paid conversion and whether validated pull persists without roadmap capture.

### Pragmatic value

C = (-2.6, 0.6, 2.4) prefers paid pull and expansion over partner engagement and penalizes thin or no sign-up. Co-building is the pragmatic route from speculative build to partner-shaped learning (s0->s1 = 0.78) and partially converts to paid pull (s1->s2 = 0.36) while one-off custom work traps the loop in s1 (s1->s1 = 0.60) and over-customization erodes validated pull (s2->s1 = 0.60); testing paid pull is the conversion move from partner-shaped learning (s1->s2 = 0.70) but stalls from speculative build (s0->s0 = 0.66), can stall in procurement (s1->s1 = 0.24), and erodes pull under repeated selling pressure (s2->s1 = 0.62); vision-led building is misaligned before a committed partner exists yet sustains validated pull against roadmap capture once pull is established (s2->s2 = 0.76).

### Policy reading

Design intent: co-build with a design partner when speculative build is believed, test paid pull when partner-shaped learning is inferred, and use vision-led whiteboard building to sustain validated pull against roadmap capture by the loudest partner; whiteboard building before partner evidence is the old failed playbook. On seed 0 the 12-step rollout uses all three actions with counts u0/u1/u2 = [4, 3, 5], max single-action share 0.417, preference gain +0.173, action sequence [1,2,0,2,0,1,2,2,0,0,1,2], and observation sequence [0,0,2,1,2,0,0,1,2,2,0,1]. Seeds 0-4 all exercise all three actions and pass the recorded thresholds (max share 0.42-0.50, preference gain +0.173 to +1.957); switches follow noisy prospect, partner, and paid-pull readouts rather than a fixed cycle.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Build from the whiteboard = 4; u1 Co-build with a design partner = 3; u2 Test paid pull = 5 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.981 |
| Max single-action share | 0.417 |
| Preference gain | +0.173 |
| Mean chosen expected utility (EU) | 0.796 |
| Mean chosen information gain (IG) | 0.180 |
| Mean chosen neg-EFE | 0.976 |
| Policy entropy (normalized mean) | 0.169 |
| Belief entropy, initial → final | 0.383 → 0.488 (reduction -0.105) |
| EFE recomputation max abs error | 2.99e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.417 ≤ 0.8); preference-gain check met (PG +0.173 > 0); EFE-consistency check met (max |Δneg-EFE| 2.99e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.833 (not met) | 0.417 (met) |
| Normalized action entropy | 0.410 | 0.981 |
| Preference gain (raw nats) | +0.847 | +0.173 |
| Mean chosen EU (raw nats) | 0.797 | 0.796 |
| Mean chosen IG | 0.276 | 0.180 |

Per-model analysis: [`evidence/active_inference/M31.json`](../../evidence/active_inference/M31.json). Recomputed from `evidence/models/M31/extracted.json`, `evidence/models/M31/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.836–0.981 (mean 0.922); preference gain +0.173–+1.957 (mean +1.160); max action share 0.417–0.500 (mean 0.450).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 4 / 3 / 5 | 3 | 0.981 | +0.173 | 0.417 | met |
| 1 | 5 / 2 / 5 | 3 | 0.936 | +1.840 | 0.417 | met |
| 2 | 4 / 2 / 6 | 3 | 0.921 | +0.707 | 0.500 | met |
| 3 | 5 / 2 / 5 | 3 | 0.936 | +1.123 | 0.417 | met |
| 4 | 6 / 1 / 5 | 3 | 0.836 | +1.957 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Build from the whiteboard | u1 — Co-build with a design partner | u2 — Test paid pull |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 45 (19.5%) | 113 (48.9%) | 73 (31.6%) |
| Best-IG grid points | 123 | 3 | 105 |
| Observed seed-0 action counts | 4 | 3 | 5 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.940); grid-optimal actions: u0 (Build from the whiteboard), u1 (Co-build with a design partner), u2 (Test paid pull); observed seed-0 actions: u0 (Build from the whiteboard), u1 (Co-build with a design partner), u2 (Test paid pull); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.188 | 0.035 | -0.154 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.710 | 0.679 | -0.031 |
| Preference range `max C - min C` (raw nats) | 4.500 | 5.000 | +0.500 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

AI makes it cheap enough to ship a working prototype in a weekend that founders should sign design partners or pilots first and write code second, letting a real customer shape the product from the first commit. Building alongside committed partners compresses the feedback loop, supplies real workflow evidence, and produces the earliest signs of product-market pull.

### Request or prediction

Segal describes and recommends flipping the old build-first, sell-second playbook: founders sign design partners or paid pilots first, co-build a working prototype with a real customer, treat partner conversations as the cheapest market test, and aim for three to five committed partners with agreed success metrics that unlock paid contracts.

### Source excerpt

> More and more of the founders we see in Speedrun sign design partners or pilots first and write code second. The customer shapes the product from the first commit.

Source: [Build with them, not for them](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--13) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. AI lowers the cost of shipping a working prototype to a weekend, so a founder can co-build with a real prospective customer instead of guessing at an MVP first.
2. Signing design partners or paid pilots first gives the founder real documents, edge cases, workflows, and data that shape the product from the first commit, while the founder stays keeper of the product vision and treats feedback as evidence rather than instructions.
3. Hours-long feedback loops, where a partner flags a bug in the morning and an agent-assisted team ships a fix by dinner, turn partner evidence into improvements faster than a whiteboard can.
4. Design partners and paid pilots double as sales references, making a pre-seed or seed round easier to raise than a thin demo and a deck alone.
5. Pitching a prototype or free pilot to many prospects tests demand cheaply; partners who bring peers, expand usage, or fight to keep the product are the earliest signs of product-market fit.

### Bottleneck

Knowing what to build has become the hard part: the founder must pick three to five committed partners, agree up front on success metrics that unlock a paid contract, stay keeper of the product vision while treating feedback as evidence rather than instructions, and avoid the four design-partner risks—the loudest partner quietly taking over the roadmap, one-off custom work leaving a tool nobody else wants, friendly partners who never sign a contract, and a Fortune 500 partner whose procurement cycle and security review can eat a quarter or two.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Founder of a pre-seed or seed-stage startup choosing how to run the next cycle of the design-partner discovery loop: build from the founder's own whiteboard/product vision, co-build with a committed design partner, or test paid pull against agreed success metrics.
- **Preference (`C`):** C = (-2.6, 0.6, 2.4) ranks validated pull (o2, paid pull and expansion) above partner engagement (o1) and strongly penalizes thin or no sign-up (o0): o0 < o1 < o2.
- **Dynamics (`B`):** B makes whiteboard building (u0) the old failed playbook from speculative or partner-shaped states (s0->s0 = 0.84, s1->s0 = 0.58) yet the vision-keeper move that sustains validated pull against roadmap capture once pull exists (s2->s2 = 0.76, s2->s1 = 0.20). Co-building (u1) moves speculative build to partner-shaped learning (s0->s1 = 0.78) and partially converts to paid pull (s1->s2 = 0.36) while one-off custom work keeps the loop in s1 (s1->s1 = 0.60) and over-customization erodes validated pull (s2->s1 = 0.60). Testing paid pull (u2) stalls from speculative build (s0->s0 = 0.66), converts partner-shaped learning into validated pull with some procurement delay (s1->s2 = 0.70, s1->s1 = 0.24), and repeated selling pressure erodes validated pull (s2->s1 = 0.62). A lets friendly uncommitted prospects mimic engagement (o1 from s0 = 0.34) and free pilots mimic paid pull (o2 from s0 = 0.12).
- **Prior (`D`):** D = (0.66, 0.20, 0.14) starts near speculative build with meaningful uncertainty because the founder begins without a committed design partner or real workflow evidence.
- **Key tradeoff:** Co-building with a design partner moves a speculative guess into partner-shaped learning (s0->s1 = 0.78) but can trap the team in one-off custom work (s1->s1 = 0.60), testing paid pull converts partner learning into validated contracts (s1->s2 = 0.70) but stalls from guesses (s0->s0 = 0.66) and erodes pull under repeated selling pressure (s2->s1 = 0.62), while vision-led whiteboard building is the old failed playbook before a partner exists yet preserves validated pull once the loudest partner threatens the roadmap (s2->s2 = 0.76).
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Speculative whiteboard build | The product is built on the founder's whiteboard assumptions with no committed design partner or real workflow evidence yet. |
| 1 | Partner-shaped learning | A committed design partner is using a working prototype and feeding real documents, edge cases, and workflow evidence back into fast iterations. |
| 2 | Validated pull | Partners pay, expand usage, bring peers, or ask to roll out across their company, producing validated pull and the earliest signs of product-market fit. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Thin or no sign-up | Prospects decline a pilot or offer only polite, uncommitted feedback; dominant from speculative build (0.54) but partner-shaped learning still meets declines from other prospects (0.20) and validated pull shows occasional churn (0.12). |
| 1 | Partner engagement | A partner shares real documents, edge cases, and data, flags bugs, and iterates through an hours-long feedback loop; dominant from partner-shaped learning (0.62), but friendly uncommitted prospects can emit engagement-like signals (0.34) and validated pull shows ongoing partner workflow requests (0.18). |
| 2 | Paid pull and expansion | A partner signs a paid contract, expands usage, refers peers, or asks to roll the product out across the company; dominant from validated pull (0.72), but a free pilot can look like paid pull (0.12) and an early partner conversion can appear from partner-shaped learning (0.18). |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Build from the whiteboard | Build from the founder's whiteboard/product vision (old build-first playbook): guessing before a committed customer mostly stalls in speculative build (s0->s0 = 0.84, s0->s1 = 0.12, s0->s2 = 0.04), ignoring partner evidence pulls partner-shaped learning back to guesswork (s1->s0 = 0.58, s1->s1 = 0.32, s1->s2 = 0.10), but once pull is validated, keeping the founder's roadmap against loud-partner capture sustains validated pull (s2->s2 = 0.76, s2->s1 = 0.20, s2->s0 = 0.04). |
| 1 | Co-build with a design partner | Co-build with a design partner: moves speculative build into partner-shaped learning fast (s0->s1 = 0.78, s0->s0 = 0.10, s0->s2 = 0.12); one-off custom work and friendly non-signers keep the loop in partner-shaped learning (s1->s0 = 0.04, s1->s1 = 0.60, s1->s2 = 0.36); over-customizing to the loudest partner erodes validated pull toward partner-shaped work (s2->s1 = 0.60, s2->s2 = 0.34, s2->s0 = 0.06). |
| 2 | Test paid pull | Test paid pull by pitching a prototype or free pilot and converting against agreed success metrics: cheap market test but stalls from whiteboard guesses (s0->s0 = 0.66, s0->s1 = 0.24, s0->s2 = 0.10); converts partner-shaped learning into paid pull, though procurement and security review can delay conversion (s1->s2 = 0.70, s1->s1 = 0.24, s1->s0 = 0.06); repeated selling pressure or procurement slog erodes validated pull back toward partner-shaped learning (s2->s1 = 0.62, s2->s2 = 0.28, s2->s0 = 0.10). |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

This model formalizes the essay's design-partner-first playbook: instead of building an MVP from guesses and selling later, AI-enabled founders ship a working prototype alongside a real prospective customer, sign design partners or paid pilots first, compress feedback loops to hours, use real documents and edge cases to improve the product, treat partner conversations as a cheap market test across many prospects, and aim for three to five committed partners with agreed success metrics. The essay also names four risks—the loudest partner taking over the roadmap, one-off custom work leaving a tool nobody else wants, friendly non-signing partners, and slow Fortune 500 procurement/security review—and stresses keeping product vision while saying no to unreasonable demands. The model abstracts these into three evidence positions and three loop actions, omitting specific sales, pricing, fundraising, and legal processes.

### Modeling choices

- The pre-seed or seed founder is the decision maker because the essay addresses founders choosing how to run customer discovery before and after writing code.
- Three hidden states represent evidence position: speculative whiteboard build, partner-shaped learning with a committed design partner, and validated pull with paid contracts and expansion.
- Three observations map to the essay's signals—thin or no sign-up, partner engagement with real documents and fast fixes, and paid pull/expansion—while allowing friendly feedback and free pilots to mislead.
- Three actions capture the essay's loop choices: build from the founder's whiteboard/product vision, co-build with a design partner, and test paid pull against agreed success metrics.
- A 3x3x3 POMDP is useful because the same action has opposite value across evidence positions—whiteboard building fails early yet protects validated pull from roadmap capture, while paid-pull testing converts partner learning yet can erode established pull—so a simple build-versus-sell ladder would miss the risks.

### Parameter rationale

- A is authored so friendly uncommitted prospects look like engagement from speculative build (0.34), free pilots mimic paid pull (0.12), partner-shaped learning still meets declines (0.20) and early conversions (0.18), and validated pull shows ongoing workflow requests (0.18) and churn (0.12); these are authored illustrative priors, not fitted or estimated numbers.
- B encodes the essay's side effects and reversals: co-building moves speculative build into partner-shaped learning (0.78) and partially converts to paid pull (0.36) while one-off custom work traps the loop in s1 (0.60); paid-pull testing converts partner learning (0.70) but can stall in procurement (0.24) and erodes validated pull under repeated selling pressure (s2->s1 = 0.62); vision-led building sustains validated pull (0.76) against loud-partner capture while failing from guesses (s0->s0 = 0.84).
- C = (-2.6, 0.6, 2.4) strongly penalizes thin or no sign-up, gives positive value to partner engagement, and values paid pull/expansion most, matching the essay's claim that paid pilots and expansion are the earliest signs of product-market fit.
- D = (0.66, 0.20, 0.14) and E = (0.48, 0.34, 0.18) start near speculative build with a tilt toward the old build-first playbook; all values are illustrative authored priors, never fitted estimates.

### Empirical anchors

- Conversion rates from design-partner conversations or free pilots to paid contracts and rollout requests, and time from first partner conversation to working prototype.
- Number of committed design partners signed before writing core code, and days from partner bug report to shipped fix.
- Incidence of one-off custom requests, roadmap capture by a single partner, or partner-driven usage expansion and peer referrals.
- Sales-cycle length and security-review/procurement delay for large enterprise partners versus smaller design partners.

### Rival explanations

- A build-first-and-sell story holds that a compelling demo can create demand without early design partners; the model allows whiteboard build to accidentally convert but cannot represent outbound sales or demos as separate channels.
- A single-loud-partner story holds that any committed partner is sufficient for learning; the model lets one-off custom work trap the loop in partner-shaped learning but cannot represent partner identity or portfolio concentration beyond the hidden state mix.
- A fundraising-and-references story holds that paid pilots matter mainly as fundraising signals; the model treats paid pull as product-market evidence and cannot separate financing effects from product learning.

### Policy reading

The contingent policy implies founders should use co-building to escape speculative guesses, apply paid-pull tests against agreed success metrics to convert partner learning into contracts, and protect validated pull by keeping product vision and saying no to roadmap capture rather than chasing every custom request. For institutional design it supports accelerators that reward signed pilots with pre-agreed success metrics and warn against over-customization. The implications break down if friendly partners provide reliable word-of-mouth without paying, if procurement cycles dominate conversion more than product fit, or if a single enterprise partner's requirements legitimately define the product.

### Revision conditions

- Evidence that friendly non-signing partners rarely mimic engagement signals or that free pilots reliably convert would lower the o1/o2-from-s0 confusion entries.
- Data showing co-building with partners rarely produces one-off custom traps or roadmap capture would raise the s1-to-s2 and s2-to-s2 entries for u1.
- Evidence that enterprise procurement delays are short or that large partners accelerate expansion would lower the s1-to-s1 procurement-delay entry for u2.
- Measurement of conversion funnels, pilot-to-paid rates, and time-to-fix across design-partner programs would be needed to calibrate C stakes, prior, and transition probabilities beyond illustrative priors.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `partner_workflow_evidence` | `evidence` | Upstream signals of partner usage, real documents, edge cases, bug reports, and workflow pain that update beliefs about product evidence. |
| `prospect_demand_signal` | `market` | Observable response from prospects such as pilot sign-ups, declines, paid commitments, or rollout requests that this model treats as observations of demand. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `partner_loop_action` | `option` | The chosen loop action (whiteboard build, co-build with a partner, or test paid pull) as a three-level decision signal for downstream product and go-to-market models. |
| `pull_evidence_signal` | `evidence` | Belief-updated indicator of validated pull (paid contract, expansion, peer referrals) that downstream fundraising or hiring models can consume. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, founders running a design-partner-first loop would show faster time to a working prototype, higher conversion from partner or pilot to paid contract, and earlier product-market-fit signals than founders who build first and sell second.
- **Failure signal:** Founders following the loop would spend months on one-off custom work without paid conversion, remain dependent on a single loud partner, or show no better outcomes than build-first teams.
- **Observable metrics:**
  - time from first partner conversation to working prototype
  - number of committed design partners signed before writing core code
  - conversion rate from design partner or free pilot to paid contract
  - days from partner bug report to shipped fix
  - rate of partner-driven usage expansion or peer referrals

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of whether design-partner-first building outperforms other approaches.
- The model collapses the founder's many levers (recruiting partners, scoping pilots, pricing, saying no, protecting the roadmap) into three actions and three latent states.
- Whiteboard/vision-led building (u0) is the old failed build-first playbook before a partner exists yet also represents the founder keeping the product vision against loud-partner roadmap capture once validated pull exists; this dual role is an illustrative modeling choice.
- Matrix entries are illustrative authored priors; friendly-prospect engagement mimicry (0.34), free-pilot paid mimicry (0.12), and procurement-delay entries are illustrative unresolved hypotheses, and seeds 0-4 pass (max share 0.42-0.50, preference gain +0.173 to +1.957) without establishing real startup outcomes.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M31/extracted.json`](../../evidence/models/M31/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M31/simulation.json`](../../evidence/models/M31/simulation.json)
- Model evidence summary: [`evidence/models/M31/summary.json`](../../evidence/models/M31/summary.json)
- Active-inference analysis: [`evidence/active_inference/M31.json`](../../evidence/active_inference/M31.json)
- Worked two-step example: [`evidence/worked_examples/M31.json`](../../evidence/worked_examples/M31.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
