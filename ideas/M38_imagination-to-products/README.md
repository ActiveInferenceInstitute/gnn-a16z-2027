<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M38 — From your imagination to real products almost instantly with AI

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

**Model 38 (M38) — Imagine-to-Make Custom Product.** Six-panel evidence figure for the Big Idea “From your imagination to real products almost instantly with AI” (Josh Elman; What We Buy, Watch, and Play), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M38/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_readiness(3: Vague idea/generic item/Refined custom design/Realized one-of-a-kind product) × s_route(2: Infeasible/unrouted/Factory and supplies routed); o0–o5 = joint observations over o_item(3: Generic/stalled item/Fitting design preview/Custom product delivered) × o_feasibility(2: Speculative/pattern not buildable/Patterns and factory route confirmed); u0 = Pick in-stock item; u1 = Visualize/customize with AI; u2 = Order custom make. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M38.png) · [vector PDF](../../manuscript/figures/models_pdf/M38.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M38/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M38/simulation.json`. Numbers (M38.1)–(M38.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M38

These equations instantiate the shared family definitions for **M38: Imagine-to-Make Custom Product** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_readiness (Production readiness, 3 levels)`; `s_route (Factory and supply routing, 2 levels)`; `o_item (Item signal, 3 levels)`; `o_feasibility (Feasibility signal, 2 levels)`; `u_0 = Pick in-stock item`; `u_1 = Visualize/customize with AI`; `u_2 = Order custom make`

**M38.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Pick in-stock item`, `Visualize/customize with AI`, and `Order custom make`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.33993, 0.466956, 0.100543, 0.0361601, 0.0485158, 0.00789558)
\qquad \text{(M38.1)}
$$

**M38.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.5396, 0.1704, 0.1596, 0.0504, 0.0608, 0.0192)
\qquad \text{(M38.2)}
$$

**M38.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.6, -0.6, -0.3, 1.7, 1.8, 3.8)
\qquad \text{(M38.3)}
$$

**M38.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M38.4)}
$$

**M38.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.6, 0.27, 0.13)
\qquad \text{(M38.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Generic/stalled item × Patterns and factory route confirmed” (index 1, C = -0.600); the prior is `D = (0.5396, 0.1704, 0.1596, 0.0504, 0.0608, 0.0192)` and the posterior after that observation is `q0 = (0.3399, 0.4670, 0.1005, 0.0362, 0.0485, 0.0079)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.855. Values are copied from [`evidence/worked_examples/M38.json`](../../evidence/worked_examples/M38.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Pick in-stock item | (0.570, 0.235, 0.103, 0.033, 0.044, 0.015) | (0.469, 0.130, 0.210, 0.093, 0.058, 0.040) | -0.945 | +0.206 | -0.739 | 0.600 | 8.92e-12 | yes (max \|Δ\| = 7.78e-08) |
| **u1 — Visualize/customize with AI** (selected) | (0.091, 0.145, 0.248, 0.378, 0.057, 0.082) | (0.184, 0.110, 0.214, 0.287, 0.057, 0.148) | +0.544 | +0.357 | +0.901 | 0.270 | 1.0000 | yes (max \|Δ\| = 7.56e-08) |
| u2 — Order custom make | (0.275, 0.358, 0.107, 0.108, 0.082, 0.070) | (0.319, 0.159, 0.192, 0.164, 0.061, 0.104) | -0.197 | +0.322 | +0.126 | 0.130 | 1.96e-06 | yes (max \|Δ\| = 2.14e-07) |

Highest policy probability at t = 0: u1 — Visualize/customize with AI, `q(π=u1) = 1.0000`, with EU = +0.544, IG = +0.357, and neg-EFE = +0.901 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Visualize/customize with AI (matches highest-probability action: yes). Max |Δneg-EFE| = 2.14e-07; max |Δq(π)| = 5.48e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Visualize/customize with AI”) and observation `o0` (“Generic/stalled item × Speculative/pattern not buildable”), the predicted next state is `p1 = (0.0908, 0.1451, 0.2481, 0.3779, 0.0567, 0.0815)`, the unnormalized update is `(0.0589, 0.0387, 0.0715, 0.0068, 0.0084, 0.0002)`, and the posterior is `q1 = (0.3190, 0.2098, 0.3873, 0.0369, 0.0457, 0.0013)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3190, 0.2098, 0.3873, 0.0369, 0.0457, 0.0013)`, with maximum absolute error 3.75e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The shopper-creator observes o_item (generic/stalled, fitting preview, delivered) and o_feasibility (speculative vs patterns and factory route confirmed) while hidden factors are s_readiness (Vague idea/generic item, Refined custom design, Realized one-of-a-kind product) and s_route (Infeasible/unrouted vs Factory and supplies routed). Slick renders emit fitting previews 0.22–0.32 from vague states, feasibility stalls make refined designs look generic 0.36, and delivery glitches make realized products look stalled 0.24 or preview-like 0.46, so readiness and routing must be inferred jointly.

### Epistemic value

Two modalities separate item status from production feasibility: A_item distinguishes generic (0.72 vague+unrouted) from delivered (0.80 realized+routed), while A_feasibility distinguishes speculative (0.90 vague+unrouted) from confirmed (0.82 refined+routed, 0.94 realized+routed). Customization and ordering spread predictions across readiness and route; at prior D the one-step policy posterior is u1 customize ≈1.00 with u0/u2 ≈0.00.

### Pragmatic value

Joint preference sums C_item=(-1.8, 0.5, 2.6) and C_feasibility=(-0.8, 1.2): delivered custom product plus routed is best (+3.8), fitting preview plus routed +1.7, and generic plus unrouted worst (-2.6). u1 refines designs, improves routing, and starts next iterations; u2 converts refined designs to realized products when routed but stalls or remake-resets otherwise; u0 keeps products generic and unrouted.

### Policy reading

Design intent: customize with AI (u1) while the idea is vague and after delivery to start the next item, route and order a custom make (u2) once a refined design is credible, and treat in-stock buying (u0) as incumbent habit. On seed 0 the policy realizes action trace 1121211121 with observation trace 1055501252, counts u0=0, u1=7, u2=3 (max share 0.700, preference gain +1.675, mean chosen IG 0.370). All seeds 0–4 pass; implications break down if bulk inventory stays cheaper or faster, or if factory capacity and materials dominate delivery.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 10 steps |
| Action counts (seed 0) | u0 Pick in-stock item = 0; u1 Visualize/customize with AI = 7; u2 Order custom make = 3 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.556 |
| Max single-action share | 0.700 |
| Preference gain | +1.675 |
| Mean chosen expected utility (EU) | 0.849 |
| Mean chosen information gain (IG) | 0.370 |
| Mean chosen neg-EFE | 1.219 |
| Policy entropy (normalized mean) | 0.263 |
| Belief entropy, initial → final | 0.702 → 0.866 (reduction -0.163) |
| EFE recomputation max abs error | 2.71e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.700 ≤ 0.8); preference-gain check met (PG +1.675 > 0); EFE-consistency check met (max |Δneg-EFE| 2.71e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +1.207 | +1.675 |
| Mean chosen EU (raw nats) | 0.954 | 0.849 |
| Mean chosen IG | 0.247 | 0.370 |

Per-model analysis: [`evidence/active_inference/M38.json`](../../evidence/active_inference/M38.json). Recomputed from `evidence/models/M38/extracted.json`, `evidence/models/M38/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.455–0.631 (mean 0.574); preference gain +0.635–+2.175 (mean +1.499); max action share 0.500–0.800 (mean 0.640).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 7 / 3 | 2 | 0.556 | +1.675 | 0.700 | met |
| 1 | 0 / 8 / 2 | 2 | 0.455 | +1.095 | 0.800 | met |
| 2 | 0 / 6 / 4 | 2 | 0.613 | +0.635 | 0.600 | met |
| 3 | 0 / 6 / 4 | 2 | 0.613 | +1.915 | 0.600 | met |
| 4 | 0 / 5 / 5 | 2 | 0.631 | +2.175 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Pick in-stock item | u1 — Visualize/customize with AI | u2 — Order custom make |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 213 (92.2%) | 18 (7.8%) |
| Best-IG grid points | 1 | 67 | 163 |
| Observed seed-0 action counts | 0 | 7 | 3 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.249); grid-optimal actions: u1 (Visualize/customize with AI), u2 (Order custom make); observed seed-0 actions: u1 (Visualize/customize with AI), u2 (Order custom make); unused in seed 0: u0 (Pick in-stock item); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 2 of 3 actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.262 | 0.262 | -0.001 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.729 | 0.539 | -0.190 |
| Preference range `max C - min C` (raw nats) | 4.600 | 6.400 | +1.800 |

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

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** A shopper-creator deciding whether to fall back on an in-stock mass-produced item, iterate on a custom design with AI, or order a one-of-a-kind product to be made and shipped.
- **Preference (`C`, modality log-preferences):** C_item=(-1.8, 0.5, 2.6) ranks delivered custom product above fitting design preview above generic/stalled; C_feasibility=(-0.8, 1.2) favors confirmed patterns and factory route over speculative unbuildable design. Jointly, delivered custom product plus routed is best (+3.8), fitting preview plus routed +1.7, generic plus unrouted worst (-2.6).
- **Dynamics (`B`, factor transitions):** B_readiness[u, next, prev] rows next: u0 in-stock ((0.88,0.54,0.38),(0.08,0.34,0.44),(0.04,0.12,0.18)); u1 customize ((0.26,0.10,0.22),(0.62,0.68,0.58),(0.12,0.22,0.20)); u2 order ((0.74,0.16,0.26),(0.18,0.26,0.60),(0.08,0.58,0.14)). B_route[u]: u0 ((0.88,0.56),(0.12,0.44)); u1 ((0.60,0.20),(0.40,0.80)); u2 ((0.78,0.16),(0.22,0.84)). In-stock keeps generic 0.88 and pulls refined/realized back to bulk; customization turns vague→refined 0.62, iterates refined 0.68, and begins a new iteration after delivery (realized→refined 0.58, stay realized 0.20) while improving routing 0.40; ordering converts refined→realized 0.60 and routed→routed 0.84, stalls from vague 0.74, and repeated ordering from realized remake-resets to refined 0.58 with only 0.14 staying realized.
- **Prior (`D`, factor priors):** D_readiness=(0.71, 0.21, 0.08) and D_route=(0.76, 0.24) start mostly vague/generic with unrouted production, reflecting goods still mostly designed by someone else, made in bulk, and held in inventory.
- **Habit (`E`, action prior):** E=(0.60, 0.27, 0.13) leans strongly toward picking an existing in-stock mass-produced item, with AI customization second and custom ordering least habitual.
- **Key tradeoff:** Picking in stock is habitual (E 0.60) and safe but keeps or pulls products generic (0.88; refined→generic 0.54) and unrouted (0.88; routed→unrouted 0.56). Customizing with AI turns vague ideas into refined designs (0.62), improves routing (0.40), and starts a fresh iteration after delivery (realized→refined 0.58); ordering converts refined designs into realized products (0.60) and executes routed production (routed retention 0.84) but stalls from vague ideas (0.74) and remake-resets from realized (0.58 refined, 0.14 realized). Slick renders look like fitting previews from vague states (A_item preview 0.22/0.32) and production feasibility stalls read generic (0.36), so readiness and routing must be inferred jointly.
- **Horizon:** 10 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_readiness` | Production readiness | 3 | Vague idea/generic item / Refined custom design / Realized one-of-a-kind product | Whether the product is a vague idea or generic in-stock item, a refined custom design close to buildable specification, or a realized and shipped one-of-a-kind product. |
| 1 | `s_route` | Factory and supply routing | 2 | Infeasible/unrouted / Factory and supplies routed | Whether patterns, supplies, and the right factory are unrouted or confirmed feasible for production. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_item` | Item signal | 3 | Generic/stalled item / Fitting design preview / Custom product delivered | Observed product readout: generic or stalled item, fitting design preview, or delivered custom product; slick renders can look ready before production is feasible. |
| 1 | `o_feasibility` | Feasibility signal | 2 | Speculative/pattern not buildable / Patterns and factory route confirmed | Whether the design is speculative and unbuildable or confirmed with patterns, supplies, and factory routing. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Just-in-time bulk inventory | `constraint` | Fast fashion and just-in-time manufacturing still mostly offer products designed by someone else, made in bulk, and held in inventory. | Action u0, D_readiness[0]=0.71, E[0]=0.60; B_readiness keeps generic 0.88 and B_route keeps unrouted 0.88. |
| AI visualization and customization | `action_lever` | Imagine a new product, visualize it with AI, and customize and adjust until it is just right. | Action u1; B_readiness vague→refined 0.62, refined retention 0.68, and realized→refined next-iteration 0.58; B_route improves routing 0.40. |
| Pattern, supply, and factory router | `instrument` | AI turns a refined design into actual patterns, supplies needed, and the right factory route so it can be made and shipped quickly. | State factor s_route; B_route ordering unrouted→routed 0.22 and routed retention 0.84; A_feasibility confirmed 0.82/0.94 at refined/routed and realized/routed. |
| Render-versus-production gap | `observation_signal` | A slick AI visualization can look like a fitting design preview even when the idea is vague and patterns or supplies are not buildable. | A_item emits fitting preview 0.22 (unrouted) or 0.32 (routed) from vague ideas; A_feasibility emits speculative 0.90/0.46 there. |
| Remake-reset loop | `failure_mode` | Repeated custom ordering without a new design remake-resets production from realized products back through refinement. | B_readiness u2 from realized yields refined 0.58, vague 0.08, realized 0.14; B_route unrouted stay 0.78 under u2. |
| One-of-a-kind delivery threshold | `threshold` | A custom physical product is realized only when patterns, supplies, and factory routing align and it is made and shipped. | A_item emits delivered 0.80 at realized+routed versus 0.30 at realized+unrouted; A_feasibility confirmed 0.94 at realized+routed; C_item delivered +2.6. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Pick in-stock item | Choose an existing mass-produced product designed by someone else, made in bulk, and held in inventory; habitual and fast but generic. |
| 1 | Visualize/customize with AI | Generate, adjust, and refine the imagined product with AI until the design looks just right; turns vague ideas into refined designs and starts the next iteration after delivery. |
| 2 | Order custom make | Send the refined design for pattern and supply generation, factory routing, making, and quick shipment to get a one-of-a-kind product delivered. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Josh Elman’s prediction that AI moves product creation beyond fast fashion and just-in-time bulk inventory—products still mostly designed by someone else, made in bulk, and held in inventory—toward on-demand, one-of-a-kind physical goods. The essay describes imagining a new product, visualizing and customizing it with AI until it is just right, ordering it, and having AI turn it into actual patterns, supplies needed, and the right factory route so it is made and shipped quickly, yielding infinite options where everything is one-of-a-kind. The factored model represents a shopper-creator choosing in-stock buying, visualization/customization, or custom ordering over production readiness and factory/supply routing, with item-signal and feasibility modalities; it abstracts away factory capacity, supply availability, pricing, returns, shipping logistics, quality control, design IP, and platform trust.

### Modeling choices

- The decision maker is a shopper-creator choosing whether to buy in stock, iterate on a custom design with AI, or order a one-of-a-kind product because the essay’s pathway runs from consumer imagination to physical order.
- Two state factors separate production readiness (Vague idea/generic item, Refined custom design, Realized one-of-a-kind product) from factory and supply routing (Infeasible/unrouted vs Routed), capturing the essay’s patterns-supplies-factory step explicitly.
- Two observation modalities separate item signal (generic/stalled, fitting preview, delivered) from feasibility signal (speculative vs patterns and factory route confirmed), so a slick render can be distinguished from a buildable design.
- Three actions—in-stock pick, AI customize, order custom make—map the incumbent bulk alternative and the essay’s customization-then-order workflow; C_item/C_feasibility reward delivered custom products with confirmed routing and penalize generic unrouted items.
- D_readiness=(0.71, 0.21, 0.08) and D_route=(0.76, 0.24) start vague/unrouted; E=(0.60, 0.27, 0.13) tilts toward in-stock buying; horizon 10 covers design iteration, ordering, delivery, and the next loop.

### Parameter rationale

- All entries are authored illustrative priors, not fitted manufacturing or retail data. A_item gives vague states preview 0.22–0.32 and generic 0.58–0.72, refined+unrouted preview 0.56 with generic stall 0.36, and realized+routed delivered 0.80; A_feasibility separates speculative 0.90/0.80/0.62 (unrouted) from confirmed 0.54/0.82/0.94 (routed).
- B_readiness encodes in-stock regression (generic stay 0.88), customization refinement (vague→refined 0.62; refined retention 0.68; realized→refined 0.58) and ordering conversion (refined→realized 0.60) with vague stall 0.74 and remake reset from realized (refined 0.58, realized stay 0.14). B_route encodes routing improvement under customization (0.40; retention 0.80), order execution (routed retention 0.84), and in-stock erosion (routed→unrouted 0.56).
- C_item=(-1.8, 0.5, 2.6), C_feasibility=(-0.8, 1.2), D_readiness=(0.71, 0.21, 0.08), D_route=(0.76, 0.24), and E=(0.60, 0.27, 0.13) are authored priors for stakes, vague/unrouted start, and in-stock habit.
- Horizon 10 and gamma 16 are interface conventions; the essay’s infinite-options vision is compressed into a single remake loop rather than a product catalog.

### Empirical anchors

- Time from imagined design to delivered custom product and preview-to-delivery fidelity or remake rate for custom orders, measured from e-commerce or manufacturing pipeline logs.
- Share of purchases that are made-to-order or one-of-a-kind versus in-stock bulk items, and repeat custom-purchase rates compared with in-stock buying.
- Cost and lead-time differences between AI-routed custom production and in-stock inventory, including feasibility failures when patterns, supplies, or factory capacity are unavailable.
- Customer return, complaint, or cancel rates for custom products with delivery glitches, which could calibrate delivery confusion probabilities.

### Rival explanations

- An incumbent-manufacturing account says bulk in-stock goods remain cheaper, faster, and more reliable for most purchases and custom goods stay a niche; the model treats in-stock buying as disfavored and omits price and convenience tradeoffs.
- A supply-chain account says the binding constraint is factory capacity, materials availability, and logistics rather than consumer customization or design readiness; these are compressed into transition noise and remake resets.
- A creative-labor account says the scarce input is design taste rather than AI visualization or routing; the model treats refinement as a state transition but cannot distinguish design quality from consumer preferences.

### Policy reading

Contingent policies imply shopper-creators should customize with AI while the idea is vague and after delivery to start the next item, route and order a custom make once a refined design is credible, and treat in-stock buying as fallback. For builders and manufacturers this points to reducing the render-to-production feasibility gap and remake resets while making next-iteration customization easy. Implications break down if bulk inventory stays cheaper or faster, if factory capacity dominates delivery, or if design quality is not the bottleneck.

### Revision conditions

- If real custom-order lead times, remake rates, or unit costs remain much worse than in-stock alternatives, strengthen the in-stock habit and remake penalties and revise the policy reading.
- If AI routing reliably handles patterns, supplies, and factory selection without feasibility stalls, reduce the refined-to-generic stall and realized remake-reset probabilities.
- If consumer demand is driven mainly by design uniqueness or social status rather than delivery speed, revise C_item/C_feasibility to weight preview and uniqueness differently.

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

- This is an illustrative factored categorical POMDP (2 state factors, 2 observation modalities, 3 actions, 6 joint states and 6 joint observations), not an empirical forecast or test of custom manufacturing adoption.
- The model compresses visualization, customization, pattern generation, supply selection, factory routing, and shipment into two factors and three actions, and does not represent factory capacity, material costs, returns, shipping logistics, design IP, or platform trust.
- All matrix entries are authored illustrative priors encoding the render-versus-feasibility gap, remake loops, and routing gains; they are not fitted to manufacturing or retail data.
- Picking an in-stock mass-produced item (u0) is a disfavored incumbent habit, but bulk inventory is not modeled as harmful, only generic and unrouted; ordering from a realized state remake-resets unless a new design is ready.
- Seeds 0–4 are checked at horizon 10 and gamma 16; seed-0 traces are one illustrative draw; worked t=0/t=1 values are generated from the committed factorized matrices in evidence.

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
