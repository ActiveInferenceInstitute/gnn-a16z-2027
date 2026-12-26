<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M38 — From your imagination to real products almost instantly with AI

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
| Code | `M38` |
| Number | 38 |
| GNN model name | Imagine-to-Make Custom Product |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | From your imagination to real products almost instantly with AI |
| Contributors | Josh Elman |
| Contributor team | Consumer |
| Source heading | From your imagination to real products almost instantly with AI |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--21) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 38 (M38) — Imagine-to-Make Custom Product: six-panel evidence figure](../../manuscript/figures/models/M38.png)

**Model 38 (M38) — Imagine-to-Make Custom Product.** Six-panel evidence figure for the Big Idea “From your imagination to real products almost instantly with AI” (Josh Elman; What We Buy, Watch, and Play), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M38/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Vague or generic product; s1 = Refined custom design; s2 = Realized one-of-a-kind product; o0 = Generic or stalled outcome; o1 = Fitting design preview; o2 = Custom product delivered; u0 = Pick in-stock mass-produced item; u1 = Visualize and customize with AI; u2 = Order custom make. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M38.png) · [vector PDF](../../manuscript/figures/models_pdf/M38.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M38/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M38/simulation.json`. Numbers (M38.1)–(M38.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M38

These equations instantiate the shared family definitions for **M38: Imagine-to-Make Custom Product** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Vague or generic product`; `s_1 = Refined custom design`; `s_2 = Realized one-of-a-kind product`; `o_0 = Generic or stalled outcome`; `o_1 = Fitting design preview`; `o_2 = Custom product delivered`; `u_0 = Pick in-stock mass-produced item`; `u_1 = Visualize and customize with AI`; `u_2 = Order custom make`

**M38.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Pick in-stock mass-produced item`, `Visualize and customize with AI`, and `Order custom make`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.88296, 0.0996087, 0.0174315)
\qquad \text{(M38.1)}
$$

**M38.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.73, 0.2, 0.07)
\qquad \text{(M38.2)}
$$

**M38.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-1.9, 0.6, 2.7)
\qquad \text{(M38.3)}
$$

**M38.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M38.4)}
$$

**M38.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.62, 0.27, 0.11)
\qquad \text{(M38.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Generic or stalled outcome” (index 0, C = -1.900); the prior is `D = (0.7300, 0.2000, 0.0700)` and the posterior after that observation is `q0 = (0.8830, 0.0996, 0.0174)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.574. Values are copied from [`evidence/worked_examples/M38.json`](../../evidence/worked_examples/M38.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Pick in-stock mass-produced item | (0.837, 0.112, 0.050) | (0.608, 0.297, 0.095) | -0.721 | +0.089 | -0.632 | 0.620 | 4.35e-06 | yes (max \|Δ\| = 5.75e-08) |
| **u1 — Visualize and customize with AI** (selected) | (0.261, 0.608, 0.132) | (0.366, 0.471, 0.163) | +0.028 | +0.163 | +0.192 | 0.270 | 0.9998 | yes (max \|Δ\| = 4.05e-08) |
| u2 — Order custom make | (0.692, 0.178, 0.131) | (0.538, 0.316, 0.146) | -0.440 | +0.167 | -0.273 | 0.110 | 2.39e-04 | yes (max \|Δ\| = 1.04e-07) |

Highest policy probability at t = 0: u1 — Visualize and customize with AI, `q(π=u1) = 0.9998`, with EU = +0.028, IG = +0.163, and neg-EFE = +0.192 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Visualize and customize with AI (matches highest-probability action: yes). Max |Δneg-EFE| = 1.04e-07; max |Δq(π)| = 5.88e-09 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Visualize and customize with AI”) and observation `o0` (“Generic or stalled outcome”), the predicted next state is `p1 = (0.2607, 0.6076, 0.1317)`, the unnormalized update is `(0.1773, 0.1701, 0.0184)`, and the posterior is `q1 = (0.4845, 0.4651, 0.0504)`. PyMDP's committed `simulation.beliefs[1]` is `(0.4845, 0.4651, 0.0504)`, with maximum absolute error 5.90e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The shopper-creator cannot directly observe whether the product is still a vague or generic idea (s0), a refined custom design close to a buildable specification (s1), or a realized one-of-a-kind product made and shipped (s2). Slick renders make vague ideas emit fitting-preview readouts (o1 0.26 from s0), production feasibility stalls make refined designs look generic (o0 0.28 from s1), and shipping glitches make delivered products look stalled or preview-like (o0 0.14, o1 0.20 from s2; o2 0.66), so production readiness must be inferred before customizing or ordering.

### Epistemic value

Ordering custom make (u2) spreads predicted outcomes most across the states the likelihood distinguishes. Over the 231-point grid at gamma 16, policy argmax splits u0 0, u1 153, u2 78; mean IG is 0.162 for u0, 0.178 for u1, 0.216 for u2; IG-maximal counts are u0 15, u1 22, u2 194. At the prior D the policy posterior is (0.000, 0.997, 0.003).

### Pragmatic value

C=(-1.9, 0.6, 2.7) ranks delivered custom product o2 above fitting design preview o1 above generic or stalled outcome o0. Customizing (u1) moves vague s0 to refined s1 (0.60) and begins a fresh iteration from s2 (0.58 s1); ordering (u2) converts refined s1 into realized s2 (0.58 to s2 from s1) with remake risk, but mostly stalls from vague s0 (0.76 s0) and remake-resets from s2 when no new design is ready (0.26 s0, 0.60 s1, 0.14 s2); in-stock purchasing keeps or pulls products generic.

### Policy reading

Design intent: customize with AI (u1) while the idea is vague and after a delivery to start the next item, order a custom make (u2) once a refined design is credible, and treat in-stock purchasing (u0) as the incumbent habit (never policy-argmax on the 231-point grid; policy argmax: u1 153, u2 78, u0 0). On seed 0 the realized action sequence is [1,1,1,2,1,2,1,1,1,2], counts u0=0, u1=7, u2=3 (max share 0.700, preference gain +0.554, mean chosen IG 0.197, observation trace 0021200021), with switches driven by preview, stall, and delivery readouts.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 10 steps |
| Action counts (seed 0) | u0 Pick in-stock mass-produced item = 0; u1 Visualize and customize with AI = 7; u2 Order custom make = 3 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.556 |
| Max single-action share | 0.700 |
| Preference gain | +0.554 |
| Mean chosen expected utility (EU) | 0.258 |
| Mean chosen information gain (IG) | 0.197 |
| Mean chosen neg-EFE | 0.456 |
| Policy entropy (normalized mean) | 0.338 |
| Belief entropy, initial → final | 0.373 → 0.555 (reduction -0.182) |
| EFE recomputation max abs error | 1.58e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.700 ≤ 0.8); preference-gain check met (PG +0.554 > 0); EFE-consistency check met (max |Δneg-EFE| 1.58e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.700 (met) |
| Normalized action entropy | 0.000 | 0.556 |
| Preference gain (raw nats) | +1.207 | +0.554 |
| Mean chosen EU (raw nats) | 0.954 | 0.258 |
| Mean chosen IG | 0.247 | 0.197 |

Per-model analysis: [`evidence/active_inference/M38.json`](../../evidence/active_inference/M38.json). Recomputed from `evidence/models/M38/extracted.json`, `evidence/models/M38/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.556–0.631 (mean 0.612); preference gain +0.554–+1.724 (mean +0.947); max action share 0.500–0.700 (mean 0.560).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 7 / 3 | 2 | 0.556 | +0.554 | 0.700 | met |
| 1 | 0 / 5 / 5 | 2 | 0.631 | +1.264 | 0.500 | met |
| 2 | 0 / 5 / 5 | 2 | 0.631 | +0.594 | 0.500 | met |
| 3 | 0 / 5 / 5 | 2 | 0.631 | +0.594 | 0.500 | met |
| 4 | 0 / 6 / 4 | 2 | 0.613 | +1.724 | 0.600 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Pick in-stock mass-produced item | u1 — Visualize and customize with AI | u2 — Order custom make |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 153 (66.2%) | 78 (33.8%) |
| Best-IG grid points | 15 | 22 | 194 |
| Observed seed-0 action counts | 0 | 7 | 3 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.582); grid-optimal actions: u1 (Visualize and customize with AI), u2 (Order custom make); observed seed-0 actions: u1 (Visualize and customize with AI), u2 (Order custom make); unused in seed 0: u0 (Pick in-stock mass-produced item); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.262 | 0.121 | -0.142 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.729 | 0.469 | -0.260 |
| Preference range `max C - min C` (raw nats) | 4.600 | 4.600 | 0.000 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

AI is moving product creation beyond fast fashion and just-in-time bulk inventory toward on-demand, one-of-a-kind physical goods that consumers imagine, customize, and order directly.

### Request or prediction

The contributor predicts that in 2027 AI will extend from visual and audio ideation into physical products such as clothing, home goods, and accessories, turning a consumer's imagined design into patterns, supplies, factory routing, and quick shipment.

### Source excerpt

> The AI can turn it into the actual patterns, supplies needed, and route your idea to the right factory to get it made and shipped to you quickly.

Source: [From your imagination to real products almost instantly with AI](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--21) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. A consumer imagines a new product and uses AI to visualize, customize, and adjust it until the design is just right.
2. Once ordered, AI translates the design into actual patterns and supplies needed for production rather than relying on a pre-designed catalog.
3. The AI routes the idea to the right factory to have it made and shipped quickly.
4. Because every order can be generated from the customer's own design, the resulting market offers infinite options where each item is one-of-a-kind.

### Bottleneck

Bridging the gap from AI-generated visualization to physical production: turning a customized idea into correct patterns, supplies, and factory routing while still getting the one-of-a-kind product made and shipped quickly.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A shopper-creator deciding whether to fall back on an in-stock mass-produced item, iterate on a custom design with AI, or order a one-of-a-kind product to be made and shipped.
- **Preference (`C`):** C=(-1.9, 0.6, 2.7) puts a delivered custom product (o2) first, a fitting design preview (o1) second, and a generic or stalled outcome (o0) last: o0 < o1 < o2. A fitting preview is worth something because design progress is real, but only delivery realizes the one-of-a-kind product.
- **Dynamics (`B`):** B models a design-iteration and remake loop. Picking in stock (u0) keeps vague supply generic (0.88 from s0), pulls refined designs back toward bulk generic (0.54 s0, 0.34 s1), and replaces realized products with bulk supply (0.38 s0, 0.44 s1, 0.18 s2 from s2). Customizing with AI (u1) moves vague s0 into refined design (0.60 to s1, 0.12 s2), iterates on s1 (0.68 s1, 0.22 s2), and begins a fresh iteration after delivery from s2 (0.58 s1, 0.22 s2, 0.20 s0). Ordering a custom make (u2) mostly stalls from vague s0 (0.76 s0, 0.16 s1, 0.08 s2), converts refined s1 to realized s2 with remake risk (0.58 s2, 0.26 s1, 0.16 s0), and remake-resets from s2 under repeated ordering without a new design (0.60 s1, 0.26 s0, 0.14 s2).
- **Prior (`D`):** D=(0.73, 0.20, 0.07) starts mostly vague or generic, reflecting the essay's point that most goods are still bulk in-stock items designed by someone else, while leaving meaningful mass on refined and realized states so design readiness must be inferred from previews and deliveries.
- **Key tradeoff:** Picking in stock is habitual (E[u0]=0.62) and safe but keeps or pulls products back to bulk generic supply; customizing with AI is the design-iteration move from vague ideas and the way to start the next item after delivery; ordering is the conversion move from a refined design to a realized product, but mostly stalls from vague ideas and remake-resets after delivery. Because renders can look buildable before production is feasible (A[o1|s0]=0.26) and delivery glitches can look stalled or preview-like, production readiness must be inferred; u0 is a deliberately disfavored incumbent habit (never policy-argmax on the 231-point grid; policy argmax: u1 153, u2 78, u0 0).
- **Horizon:** 10 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Vague or generic product | The idea is still unformed or defaults to a mass-produced product designed by someone else, made in bulk, and held in inventory; slick AI visuals can make it look closer to buildable than it is. |
| 1 | Refined custom design | AI visualization and customization have converged on a specific design close to a buildable production specification, though factory routing and supply feasibility are not yet proven. |
| 2 | Realized one-of-a-kind product | Patterns, supplies, and factory routing are matched and the custom physical product is made and shipped to the customer. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Generic or stalled outcome | The item looks generic or misrouted, the design does not translate into production, or making and shipping stall; a delivery glitch can also look stalled (A[o0\|s2]=0.14). |
| 1 | Fitting design preview | The AI-generated visualization or adjustment looks right to the consumer but no physical one-of-a-kind product has yet been delivered; a slick render of a vague idea can imitate this (A[o1\|s0]=0.26) and delivery tracking can look preview-like (A[o1\|s2]=0.20). |
| 2 | Custom product delivered | A one-of-a-kind physical product matching the imagined design arrives quickly after ordering (A[o2\|s2]=0.66). |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Pick in-stock mass-produced item | Choose an existing product designed by someone else that is made in bulk and already held in inventory; the incumbent habit that keeps or pulls products back to generic bulk supply. |
| 1 | Visualize and customize with AI | Generate, adjust, and refine the imagined product design with AI until it looks right; turns vague ideas into refined designs, iterates on designs, and begins a fresh iteration after delivery. |
| 2 | Order custom make | Send the refined design for pattern and supply generation, factory routing, making, and quick shipment; converts refined designs into realized products, mostly stalls from vague ideas, and remake-resets when repeated after delivery. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Josh Elman's prediction that AI moves product creation beyond fast fashion and just-in-time bulk inventory—products still mostly designed by someone else, made in bulk, and held in inventory—toward on-demand, one-of-a-kind physical goods. The essay describes imagining a new product, visualizing and customizing it with AI until it is just right, ordering it, and having AI turn it into actual patterns, supplies needed, and the right factory route so it is made and shipped quickly, yielding infinite options where everything is one-of-a-kind. The model compresses a shopper-creator's choice among picking an in-stock mass-produced item, visualizing/customizing with AI, and ordering a custom make over vague/generic, refined-custom-design, and realized-product states; it abstracts away factory capacity, supply availability, pricing, returns, shipping logistics, quality control, design intellectual property, and platform trust. It treats delivery glitches and remake loops as illustration of production friction rather than a forecast of manufacturing performance.

### Modeling choices

- The decision maker is a shopper-creator choosing whether to buy in stock, iterate on a custom design with AI, or order a one-of-a-kind product because the essay's pathway runs from consumer imagination to physical order.
- The three hidden states track production readiness (vague or generic product, refined custom design, realized and shipped one-of-a-kind product) because the essay's distinguishing step is turning an imagined design into buildable patterns, supplies, and factory routing.
- The three observations separate generic/stalled outcomes, fitting design previews, and delivered custom products, with renders able to look buildable before production is feasible and delivery glitches able to look stalled or preview-like.
- The three actions—pick in-stock mass-produced item, visualize and customize with AI, and order custom make—map directly to the incumbent bulk alternative and the essay's customization-then-order workflow.
- C ranks delivered custom product above fitting preview above generic/stalled outcome; D starts mostly vague to reflect bulk in-stock defaults; E tilts strongly toward in-stock buying as the incumbent habit; horizon 10 covers design iteration, ordering, delivery, and the next design loop.

### Parameter rationale

- The A entries are authored illustrative priors: slick renders make vague ideas look like fitting previews at 0.26, feasibility stalls make refined designs look generic at 0.28, and delivered products read as delivered at 0.66 with glitch confusions of 0.14 stalled and 0.20 preview-like. These encode the essay's imagination-to-production gap and are not fitted conversion or quality metrics.
- The B entries are authored illustrative priors: in-stock buying keeps or pulls products generic (0.88 s0; 0.54 s1 to s0; 0.38 s0/0.44 s1 from s2), customization moves vague ideas into refined design (0.60 to s1, 0.12 s2), iterates on refined designs (0.68 s1), and starts a fresh iteration after delivery (0.58 s1, 0.22 s2, 0.20 s0 from s2), while ordering converts refined designs into realized products with remake risk (0.58 to s2 from s1), mostly stalls from vague ideas (0.76 s0, 0.16 s1, 0.08 s2), and remake-resets from s2 under repeated ordering without a new design (0.60 s1, 0.26 s0, 0.14 s2). They are hand-authored illustrative priors, not estimated manufacturing rates.
- C=(-1.9, 0.6, 2.7), D=(0.73, 0.20, 0.07), and E=(0.62, 0.27, 0.11) are authored priors representing the stakes of a delivered one-of-a-kind product versus a generic item, the mostly vague in-stock starting point, and the in-stock buying habit; they are illustrative, not fitted consumer parameters.
- The horizon of 10 and gamma of 16 are conventions of the categorical POMDP interface; the essay's infinite-options vision is compressed into a single remake-loop state transition rather than modeled as a product catalog.

### Empirical anchors

- Time from imagined design to delivered custom product, and preview-to-delivery fidelity or remake rate for custom orders, measured from e-commerce or manufacturing pipeline logs.
- Share of purchases that are made-to-order or one-of-a-kind versus in-stock bulk items, and repeat custom-purchase rates compared with in-stock buying.
- Cost and lead-time differences between AI-routed custom production and in-stock inventory, including feasibility failures where designs cannot be translated into available patterns, supplies, or factory capacity.
- Customer return, complaint, or cancel rates for custom products with delivery glitches, which could calibrate the delivery confusion terms in A.

### Rival explanations

- An incumbent-manufacturing account says bulk in-stock goods remain cheaper, faster, and more reliable for most purchases, and custom one-of-a-kind goods stay a niche; the model treats in-stock buying as a disfavored habit and does not include price or convenience tradeoffs.
- A supply-chain account says the binding constraint is factory capacity, materials availability, and logistics rather than consumer customization or design readiness; the model compresses these into transition noise and remake resets.
- A creative-labor account says the scarce input is good design and taste rather than AI visualization or routing; the model treats refinement as a state transition but cannot distinguish AI-aided design quality from consumer preferences.

### Policy reading

The model's contingent policy implies that a shopper-creator should customize with AI while the idea is vague and after a delivery to start the next item, order a custom make once a refined design is credible, and treat in-stock purchasing mainly as a fallback. For builders and manufacturers, it points to reducing the render-to-production feasibility gap and remake resets while making the next design iteration easy after delivery. These implications depend on the authored feasibility and remake transitions; they break down if bulk inventory stays much cheaper or faster, if factory capacity and material availability dominate delivery, or if AI-generated design quality is not the bottleneck for consumer demand.

### Revision conditions

- If real custom-order lead times, remake rates, or unit costs remain much worse than in-stock alternatives, the in-stock habit and remake penalties should be strengthened and the policy reading revised.
- If AI routing reliably handles patterns, supplies, and factory selection without feasibility stalls, the s1-to-s0 stall and s2 remake-reset probabilities should be reduced.
- If consumer demand is driven mainly by design uniqueness or social status rather than delivery speed, the preference vector C should be revised to weight preview and uniqueness differently.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `design_preview_signal` | `information` | Observation of the AI-generated visualization and customization preview showing whether the design matches the shopper's intent. |
| `production_feasibility_signal` | `capability` | Observation of whether patterns, supplies, and the right factory are available to make and ship the custom design quickly. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `custom_order_request` | `option` | Three-level shopper choice (in-stock item, customize with AI, order custom make) that factory and production models can treat as an observation. |
| `design_specification_signal` | `information` | Refined design preferences and specifications passed downstream to manufacturing, materials, and fulfillment models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Consumers routinely turn imagined ideas into delivered one-of-a-kind physical products quickly, with custom orders matching previews and repeat custom purchases replacing some bulk inventory buying.
- **Failure signal:** AI customization remains stuck at visual previews, physical custom orders are slow, error-prone, or expensive, and shoppers revert to in-stock mass-produced goods.
- **Observable metrics:**
  - time from imagined design to delivered custom product
  - share of purchases that are one-of-a-kind or made-to-order
  - preview-to-delivery fidelity or remake rate for custom orders
  - number of customization iterations before an order

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP formalizing the decision structure of the essay; it is not an empirical forecast or a test of whether custom physical products become common in 2027.
- The model compresses visualization, customization, pattern generation, supply selection, factory routing, and shipment into three hidden states and three actions, and does not represent factory capacity, materials costs, returns, shipping logistics, design intellectual property, or platform trust.
- Matrix entries are explicit illustrative priors chosen to encode the essay's qualitative mechanism; they are not estimates fitted to manufacturing or retail data. Render-versus-feasibility confusion (A[o1|s0]=0.26, A[o0|s1]=0.28) and delivery glitches (A[o0|s2]=0.14, A[o1|s2]=0.20) and delivered-product readout (A[o2|s2]=0.66) are simplifying illustrative confusions.
- Picking an in-stock mass-produced item (u0) is a deliberately disfavored incumbent habit and is never policy-argmax on the 231-point grid; ordering from a realized state remake-resets unless a new design is ready, and ordering a vague idea mostly stalls (0.76), reflecting an illustrative reading of the essay's infinite-options loop.
- Seeds 0-4 are checked at horizon 10 and gamma 16; the seed-0 rollout is one illustrative draw, not a unique optimum; t=0/t=1 worked values are generated from the committed matrices under evidence/worked_examples/M38.json and the manuscript table.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M38/extracted.json`](../../evidence/models/M38/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M38/simulation.json`](../../evidence/models/M38/simulation.json)
- Model evidence summary: [`evidence/models/M38/summary.json`](../../evidence/models/M38/summary.json)
- Active-inference analysis: [`evidence/active_inference/M38.json`](../../evidence/active_inference/M38.json)
- Worked two-step example: [`evidence/worked_examples/M38.json`](../../evidence/worked_examples/M38.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
