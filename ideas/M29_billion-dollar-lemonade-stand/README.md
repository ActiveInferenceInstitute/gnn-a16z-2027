<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M29 — The billion $ lemonade stand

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

**Model 29 (M29) — AI-Native Student Venture Launch.** Six-panel evidence figure for the Big Idea “The billion $ lemonade stand” (Jonathan Lai; The New Founder Class), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M29/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Passion experiment; s1 = Niche product launched; s2 = Global breakout business; o0 = Lemonade-stand traction; o1 = Niche traction; o2 = Breakout traction; u0 = Build a small lemonade stand; u1 = Launch a niche passion product; u2 = Scale the niche product globally. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M29.png) · [vector PDF](../../manuscript/figures/models_pdf/M29.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M29/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M29/simulation.json`. Numbers (M29.1)–(M29.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M29

These equations instantiate the shared family definitions for **M29: AI-Native Student Venture Launch** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Passion experiment`; `s_1 = Niche product launched`; `s_2 = Global breakout business`; `o_0 = Lemonade-stand traction`; `o_1 = Niche traction`; `o_2 = Breakout traction`; `u_0 = Build a small lemonade stand`; `u_1 = Launch a niche passion product`; `u_2 = Scale the niche product globally`

**M29.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Build a small lemonade stand`, `Launch a niche passion product`, and `Scale the niche product globally`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.484958, 0.447653, 0.0673887)
\qquad \text{(M29.1)}
$$

**M29.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.62, 0.24, 0.14)
\qquad \text{(M29.2)}
$$

**M29.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2, 0.6, 2.6)
\qquad \text{(M29.3)}
$$

**M29.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M29.4)}
$$

**M29.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.46, 0.36, 0.18)
\qquad \text{(M29.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Niche traction” (index 1, C = +0.600); the prior is `D = (0.6200, 0.2400, 0.1400)` and the posterior after that observation is `q0 = (0.4850, 0.4477, 0.0674)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.159. Values are copied from [`evidence/worked_examples/M29.json`](../../evidence/worked_examples/M29.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Build a small lemonade stand | (0.482, 0.363, 0.155) | (0.387, 0.375, 0.238) | +0.072 | +0.259 | +0.331 | 0.460 | 9.17e-06 | yes (max \|Δ\| = 1.80e-07) |
| **u1 — Launch a niche passion product** (selected) | (0.168, 0.525, 0.307) | (0.211, 0.418, 0.370) | +0.790 | +0.271 | +1.062 | 0.360 | 0.8633 | yes (max \|Δ\| = 3.35e-07) |
| u2 — Scale the niche product globally | (0.356, 0.258, 0.386) | (0.289, 0.314, 0.396) | +0.640 | +0.350 | +0.990 | 0.180 | 0.1367 | yes (max \|Δ\| = 3.24e-07) |

Highest policy probability at t = 0: u1 — Launch a niche passion product, `q(π=u1) = 0.8633`, with EU = +0.790, IG = +0.271, and neg-EFE = +1.062 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Launch a niche passion product (matches highest-probability action: yes). Max |Δneg-EFE| = 1.80e-07; max |Δq(π)| = 3.35e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Launch a niche passion product”) and observation `o0` (“Lemonade-stand traction”), the predicted next state is `p1 = (0.1679, 0.5252, 0.3069)`, the unnormalized update is `(0.1108, 0.0945, 0.0061)`, and the posterior is `q1 = (0.5240, 0.4470, 0.0290)`. PyMDP's committed `simulation.beliefs[1]` is `(0.5240, 0.4470, 0.0290)`, with maximum absolute error 1.05e-07 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The student founder cannot directly observe whether the venture is still a passion experiment, has launched a niche product with real traction, or has broken out globally. Friends-and-family enthusiasm can look like niche traction from a passion experiment (o1 = 0.26) and a one-off viral moment like breakout (o2 = 0.08); a launched niche can show tiny local traction (0.18) and adjacent-community spillover that mimics breakout (0.20); a global breakout retains a niche core (o1 = 0.16).

### Epistemic value

Information gain comes from actions that move predicted state mass across traction signatures the likelihood only partly separates. Launching a niche splits a passion experiment into local, niche, or early-breakout outcomes; scaling splits a launched niche into breakout, niche, or stall; keeping a community-rooted small stand mostly preserves local or niche traction but can reveal whether a breakout has an authentic community core. Because enthusiasm and spillover confound the readouts, the founder learns by observing whether niche traction persists and whether breakout signals survive repeated cycles rather than trusting one spike.

### Pragmatic value

C = (-2.0, 0.6, 2.6) values breakout traction most, niche traction positively, and local lemonade-stand traction negatively. Launching a niche product is the pragmatic route out of a passion experiment; scaling globally is the conversion move from a launched niche to breakout; keeping a community-rooted small stand is pragmatic only for sustaining an already global breakout, where over-scaling would fragment it. Premature scaling is misaligned from a passion experiment.

### Policy reading

Design intent: launch a niche passion product from a passion experiment, scale globally when niche traction is plausible, and preserve the community core with a small stand once breakout is established rather than over-scaling it. On seed 0 the 18-step rollout uses all three actions with counts u0/u1/u2 = [8, 5, 5], max single-action share 0.444, and preference gain +1.325; switches track local, niche, and breakout traction readouts and the community-rooted stand sustains breakout stretches. Seeds 0-4 all pass the recorded thresholds and exercise all three actions (max share 0.39-0.61, preference gain +0.703 to +2.092).

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 18 steps |
| Action counts (seed 0) | u0 Build a small lemonade stand = 8; u1 Launch a niche passion product = 5; u2 Scale the niche product globally = 5 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.976 |
| Max single-action share | 0.444 |
| Preference gain | +1.325 |
| Mean chosen expected utility (EU) | 1.107 |
| Mean chosen information gain (IG) | 0.297 |
| Mean chosen neg-EFE | 1.404 |
| Policy entropy (normalized mean) | 0.314 |
| Belief entropy, initial → final | 0.812 → 0.478 (reduction +0.334) |
| EFE recomputation max abs error | 2.33e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.444 ≤ 0.8); preference-gain check met (PG +1.325 > 0); EFE-consistency check met (max |Δneg-EFE| 2.33e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.444 (met) |
| Normalized action entropy | 0.000 | 0.976 |
| Preference gain (raw nats) | +1.839 | +1.325 |
| Mean chosen EU (raw nats) | 1.671 | 1.107 |
| Mean chosen IG | 0.153 | 0.297 |

Per-model analysis: [`evidence/active_inference/M29.json`](../../evidence/active_inference/M29.json). Recomputed from `evidence/models/M29/extracted.json`, `evidence/models/M29/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.753–0.976 (mean 0.927); preference gain +0.703–+2.092 (mean +1.399); max action share 0.389–0.611 (mean 0.467).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 8 / 5 / 5 | 3 | 0.976 | +1.325 | 0.444 | met |
| 1 | 8 / 4 / 6 | 3 | 0.966 | +1.581 | 0.444 | met |
| 2 | 8 / 6 / 4 | 3 | 0.966 | +1.292 | 0.444 | met |
| 3 | 4 / 7 / 7 | 3 | 0.973 | +0.703 | 0.389 | met |
| 4 | 11 / 1 / 6 | 3 | 0.753 | +2.092 | 0.611 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Build a small lemonade stand | u1 — Launch a niche passion product | u2 — Scale the niche product globally |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 28 (12.1%) | 149 (64.5%) | 54 (23.4%) |
| Best-IG grid points | 113 | 3 | 115 |
| Observed seed-0 action counts | 8 | 5 | 5 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.800); grid-optimal actions: u0 (Build a small lemonade stand), u1 (Launch a niche passion product), u2 (Scale the niche product globally); observed seed-0 actions: u0 (Build a small lemonade stand), u1 (Launch a niche passion product), u2 (Scale the niche product globally); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.368 | 0.288 | -0.080 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.734 | 0.676 | -0.059 |
| Preference range `max C - min C` (raw nats) | 5.000 | 4.600 | -0.400 |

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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Young AI-native founder (student) deciding whether to build a small community-rooted lemonade stand, launch a niche passion product with a fleet of agents, or scale the niche globally.
- **Preference (`C`):** C = (-2.0, 0.6, 2.6) ranks o2 breakout traction (2.6) above o1 niche traction (0.6) above o0 lemonade-stand traction (-2.0), so global breakout is the primary target and niche traction is a positive intermediate.
- **Dynamics (`B`):** Launching a niche product (u1) converts a passion experiment to a launched niche (s0->s1 = 0.60) and sustains organic expansion (s1->s2 = 0.44); scaling globally (u2) converts a launched niche to breakout (s1->s2 = 0.68) but stalls from a passion experiment (s0->s0 = 0.62) and over-scaling fragments a breakout (s2->s1 = 0.50); a community-rooted small stand (u0) sustains a breakout by preserving its niche core (s2->s2 = 0.66) while diluting earlier-stage ventures (s1->s0 = 0.30). A lets friends-and-family enthusiasm mimic niche traction and niche spillover mimic breakout.
- **Prior (`D`):** D = (0.62, 0.24, 0.14) starts mostly in the passion-experiment state with agents ready to launch, some already niche-launched, and a little breakout.
- **Key tradeoff:** Using the agent fleet to launch a niche and scale it globally without over-scaling before niche traction exists, while recognizing that a community-rooted small stand sustains a breakout once it arrives even though it dilutes a passion experiment or launched niche.
- **Horizon:** 18 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Passion experiment | A student with a personal passion and a fleet of agents is exploring an idea before real market traction. |
| 1 | Niche product launched | A niche product is live and serving a small but engaged audience that can still expand. |
| 2 | Global breakout business | The niche product has expanded its audience into a large global breakout business. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Lemonade-stand traction | Tiny local sales to friends and family or no real market pull yet; dominant for a passion experiment (0.66), but a launched niche can still show small local traction (0.18) and a breakout can retain a tiny local community (0.02). |
| 1 | Niche traction | An engaged niche audience adopts the product and early traction appears; dominant for a launched niche (0.62), but friends-and-family enthusiasm in a passion experiment can masquerade as niche traction (0.26) and a global breakout retains a niche core (0.16). |
| 2 | Breakout traction | The audience expands massively beyond the original niche toward global scale; dominant for a breakout (0.82), but a one-off viral post in a passion experiment (0.08) and niche-community spillover (0.20) can mimic it. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Build a small lemonade stand | Build a small lemonade stand (community-rooted local build): mostly stays local from a passion experiment (s0->s0 = 0.70, s0->s1 = 0.22), dilutes a launched niche back toward local focus (s1->s0 = 0.30, s1->s1 = 0.54, s1->s2 = 0.16), but preserving the community core sustains a breakout better than over-scaling (s2->s2 = 0.66, s2->s1 = 0.22, s2->s0 = 0.12). |
| 1 | Launch a niche passion product | Launch a niche passion product with the agent fleet: converts a passion experiment into a launched niche (s0->s1 = 0.60, s0->s0 = 0.24, s0->s2 = 0.16), sustains and expands a launched niche organically (s1->s1 = 0.46, s1->s2 = 0.44, s1->s0 = 0.10), and launches adjacent niches once global while fragmenting focus (s2->s2 = 0.48, s2->s1 = 0.42, s2->s0 = 0.10). |
| 2 | Scale the niche product globally | Scale the niche product globally: premature scaling from a passion experiment stalls and burns focus (s0->s0 = 0.62, s0->s1 = 0.26, s0->s2 = 0.12), converts a launched niche into global breakout (s1->s2 = 0.68, s1->s1 = 0.22, s1->s0 = 0.10), and over-scaling a breakout fragments operations and slips toward niche scale (s2->s1 = 0.50, s2->s2 = 0.34, s2->s0 = 0.16). |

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

- This 3x3x3 student-venture POMDP is an illustrative construct, not a forecast or empirical test of whether a high-school student creates a $1B business; all numbers are author priors.
- Diverse niche paths (bespoke hardware, vertical models, dev tools, micro-apps, mods, fan worlds) collapse into one launch action, and team, cap table, and product specifics are omitted.
- The small lemonade stand (u0) is modeled as a community-rooted local build that dilutes earlier-stage ventures but sustains an established breakout; this dual role is an illustrative modeling choice, not a claim that local stands cause global scale.
- Observations deliberately let friends-and-family enthusiasm mimic niche traction (0.26) and niche spillover mimic breakout (0.20); seeds 0-4 pass (max share 0.39-0.61, preference gain +0.703 to +2.092), but these diagnostics do not validate real venture outcomes.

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
