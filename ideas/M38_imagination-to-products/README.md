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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.888889, 0.0888889, 0.0222222)
\qquad \text{(M38.1)}
$$

**M38.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.7, 0.21, 0.09)
\qquad \text{(M38.2)}
$$

**M38.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.3, 0.4, 2.4)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.46, 0.33, 0.21)
\qquad \text{(M38.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Generic or stalled outcome” (index 0, C = -2.300); the prior is `D = (0.7000, 0.2100, 0.0900)` and the posterior after that observation is `q0 = (0.8889, 0.0889, 0.0222)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.914. Values are copied from [`evidence/worked_examples/M38.json`](../../evidence/worked_examples/M38.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Pick in-stock mass-produced item | (0.794, 0.156, 0.050) | (0.616, 0.304, 0.080) | -1.103 | +0.125 | -0.978 | 0.460 | 2.47e-05 | yes (max \|Δ\| = 2.48e-07) |
| **u1 — Visualize and customize with AI** (selected) | (0.352, 0.585, 0.062) | (0.403, 0.483, 0.114) | -0.461 | +0.165 | -0.295 | 0.330 | 0.9913 | yes (max \|Δ\| = 7.22e-08) |
| u2 — Order custom make | (0.616, 0.272, 0.112) | (0.525, 0.350, 0.126) | -0.765 | +0.202 | -0.563 | 0.210 | 0.0087 | yes (max \|Δ\| = 1.20e-07) |

Highest policy probability at t = 0: u1 — Visualize and customize with AI, `q(π=u1) = 0.9913`, with EU = -0.461, IG = +0.165, and neg-EFE = -0.295 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Visualize and customize with AI (matches highest-probability action: yes). Max |Δneg-EFE| = 2.48e-07; max |Δq(π)| = 1.34e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Visualize and customize with AI”) and observation `o0` (“Generic or stalled outcome”), the predicted next state is `p1 = (0.3524, 0.5853, 0.0622)`, the unnormalized update is `(0.2538, 0.1405, 0.0087)`, and the posterior is `q1 = (0.6298, 0.3486, 0.0216)`. PyMDP's committed `simulation.beliefs[1]` is `(0.6298, 0.3486, 0.0216)`, with maximum absolute error 6.92e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The shopper-creator cannot directly observe whether the product is still a vague or generic idea s0, a refined custom design s1, or a realized one-of-a-kind product s2; design previews, delivery notices, and stalls are noisy observations o0/o1/o2, and a delivered product can briefly look delayed, so production progress must be inferred before choosing whether to customize or order.

### Epistemic value

Ordering custom make is the IG-maximal action across almost the entire belief simplex (230 of 231 grid beliefs; one-hot IG 0.256 at s1 and 0.283 at s2) because routing and delivery outcomes distinguish realized from refined or stalled states. Customization is only marginally more informative at the pure vague corner (IG 0.167 versus 0.162 at s0) and one grid belief is IG-optimal for customization; in-stock purchasing is never IG-optimal and is a deliberately dominated foil.

### Pragmatic value

C ranks delivered custom product o2 above fitting design preview o1 above generic or stalled outcome o0. Customization moves vague s0 to refined s1 (0.56) and iterates on s1, ordering converts refined s1 into realized s2 (0.55) with remake or backtrack risk, and picking in stock u0 keeps the product generic; the policy refines while design readiness is vague and orders once a fitting preview makes refined s1 plausible.

### Policy reading

Design intent: customize while the design is vague or a new iteration starts, order once a refined preview is credible, and return to customization after a stall, remake, or reset following delivery; picking in stock u0 is a deliberately dominated foil. Observed seed-0 rollout: actions [1,2,2,2,2,1,2,2,2,1], counts u1 customize=3, u2 order=7, u0 in-stock=0 (max share 0.700; mean chosen IG 0.247; preference gain 0.764). Across seeds 0-4 the u1/u2 counts are [3,7], [3,7], [4,6], [4,6], [3,7], all passing; observed switches follow belief updates after previews and delivery or stall observations rather than fixed alternation.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 10 steps |
| Action counts (seed 0) | u0 Pick in-stock mass-produced item = 0; u1 Visualize and customize with AI = 3; u2 Order custom make = 7 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.556 |
| Max single-action share | 0.700 |
| Preference gain | +0.764 |
| Mean chosen expected utility (EU) | -0.315 |
| Mean chosen information gain (IG) | 0.247 |
| Mean chosen neg-EFE | -0.068 |
| Policy entropy (normalized mean) | 0.360 |
| Belief entropy, initial → final | 0.368 → 0.523 (reduction -0.155) |
| EFE recomputation max abs error | 2.48e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.700 ≤ 0.8); preference-gain check met (PG +0.764 > 0); EFE-consistency check met (max |Δneg-EFE| 2.48e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +1.207 | +0.764 |
| Mean chosen EU (raw nats) | 0.954 | -0.315 |
| Mean chosen IG | 0.247 | 0.247 |

Per-model analysis: [`evidence/active_inference/M38.json`](../../evidence/active_inference/M38.json). Recomputed from `evidence/models/M38/extracted.json`, `evidence/models/M38/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.556–0.613 (mean 0.579); preference gain +0.094–+1.774 (mean +0.606); max action share 0.600–0.700 (mean 0.660).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 3 / 7 | 2 | 0.556 | +0.764 | 0.700 | met |
| 1 | 0 / 3 / 7 | 2 | 0.556 | +0.234 | 0.700 | met |
| 2 | 0 / 4 / 6 | 2 | 0.613 | +0.094 | 0.600 | met |
| 3 | 0 / 4 / 6 | 2 | 0.613 | +0.164 | 0.600 | met |
| 4 | 0 / 3 / 7 | 2 | 0.556 | +1.774 | 0.700 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Pick in-stock mass-produced item | u1 — Visualize and customize with AI | u2 — Order custom make |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 72 (31.2%) | 159 (68.8%) |
| Best-IG grid points | 0 | 1 | 230 |
| Observed seed-0 action counts | 0 | 3 | 7 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.565); grid-optimal actions: u1 (Visualize and customize with AI), u2 (Order custom make); observed seed-0 actions: u1 (Visualize and customize with AI), u2 (Order custom make); unused in seed 0: u0 (Pick in-stock mass-produced item); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.262 | 0.163 | -0.100 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.729 | 0.422 | -0.307 |
| Preference range `max C - min C` (raw nats) | 4.600 | 4.700 | +0.100 |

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
- **Preference (`C`):** C=(-2.3, 0.40, 2.4) puts a delivered custom product (o2) first, a fitting design preview (o1) second, and a generic or stalled outcome (o0) last.
- **Dynamics (`B`):** B models a design-iteration loop with remakes. Picking in stock (u0) keeps vague supply generic and pulls refined or realized states back toward bulk generic outcomes. Customizing with AI (u1) moves vague s0 into refined design s1 (0.56), iterates on s1 (0.84 stays refined), and begins a fresh iteration from a realized product s2 (0.58 back to s1, 0.26 to vague s0). Ordering a custom make (u2) mostly stalls from vague s0 (0.66 stays vague), converts refined s1 to realized s2 with remake risk (0.55 to s2, 0.25 stays refined, 0.20 to vague s0), and from realized s2 sustains delivery only partially (0.42) while resetting much of the pipeline to vague s0 (0.52) or refined s1 (0.06) for another item.
- **Prior (`D`):** D=(0.70, 0.21, 0.09) starts mostly vague or generic, reflecting the essay's point that most goods are still bulk in-stock items designed by someone else, while leaving meaningful mass on refined and realized states so design readiness must be inferred from previews and deliveries.
- **Key tradeoff:** Customization is the EFE-optimal entry move from vague design beliefs (63 of 231 grid beliefs; IG 0.167 versus 0.162 for ordering at pure s0), while ordering is EFE-optimal over refined/realized beliefs (168 of 231) and is the IG-maximal action across almost the whole simplex (230 of 231; IG 0.283 at s2). Ordering from a realized state is intentionally soft (policy 0.647 versus 0.353 for customization at one-hot s2 because a new order or variant can re-enter the design pipeline), while picking in stock u0 is a deliberately dominated incumbent foil.
- **Horizon:** 10 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Vague or generic product | The idea is still unformed or defaults to a mass-produced product designed by someone else, made in bulk, and held in inventory. |
| 1 | Refined custom design | AI visualization and customization have converged on a specific design that is close to a buildable production specification. |
| 2 | Realized one-of-a-kind product | Patterns, supplies, and factory routing are matched and the custom physical product is made and shipped to the customer. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Generic or stalled outcome | The item looks generic or misrouted, the design does not translate into production, or making and shipping stall. |
| 1 | Fitting design preview | The AI-generated visualization or adjustment looks right to the consumer but no physical one-of-a-kind product has yet been delivered. |
| 2 | Custom product delivered | A one-of-a-kind physical product matching the imagined design arrives quickly after ordering. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Pick in-stock mass-produced item | Choose an existing product designed by someone else that is made in bulk and already held in inventory. |
| 1 | Visualize and customize with AI | Generate, adjust, and refine the imagined product design with AI until it looks right. |
| 2 | Order custom make | Send the refined design for pattern and supply generation, factory routing, making, and quick shipment. |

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
- The model compresses visualization, customization, pattern generation, supply selection, and factory routing into three hidden states and three actions.
- It does not represent factory capacity, materials costs, returns, shipping logistics, or design intellectual property.
- Matrix entries are explicit illustrative priors chosen to encode the essay's qualitative mechanism, not estimates fitted to manufacturing or retail data.
- Picking an in-stock mass-produced item u0 is a deliberately dominated incumbent foil and is never selected on seeds 0-4; ordering from a realized state is intentionally soft because another order or variant can re-enter the design pipeline, and all entries remain illustrative.
- On the seed-0 rollout normalized belief entropy rises from 0.37 to 0.52 because previews, remakes, and delivery resets are noisy and the one-step policy does not plan future information; the final entropy is reported candidly.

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
