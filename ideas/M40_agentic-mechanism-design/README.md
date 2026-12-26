<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M40 — Mechanism design by agents becomes real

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
| Code | `M40` |
| Number | 40 |
| GNN model name | Agentic Marketplace Mechanism |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | Mechanism design by agents becomes real |
| Contributors | Pranav Garimidi |
| Contributor team | Frontier |
| Source heading | Mechanism design by agents becomes real |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--23) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 40 (M40) — Agentic Marketplace Mechanism: six-panel evidence figure](../../manuscript/figures/models/M40.png)

**Model 40 (M40) — Agentic Marketplace Mechanism.** Six-panel evidence figure for the Big Idea “Mechanism design by agents becomes real” (Pranav Garimidi; What We Buy, Watch, and Play), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M40/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Legacy or blocked agent channel; s1 = Rich interface without shared offers; s2 = Agent-native mechanism; o0 = Strained agent interaction; o1 = Partial agent fit; o2 = Well-run agent market; u0 = Treat agents as humans; u1 = Block or restrict agents; u2 = Design agent-native mechanism. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M40.png) · [vector PDF](../../manuscript/figures/models_pdf/M40.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M40/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M40/simulation.json`. Numbers (M40.1)–(M40.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M40

These equations instantiate the shared family definitions for **M40: Agentic Marketplace Mechanism** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Legacy or blocked agent channel`; `s_1 = Rich interface without shared offers`; `s_2 = Agent-native mechanism`; `o_0 = Strained agent interaction`; `o_1 = Partial agent fit`; `o_2 = Well-run agent market`; `u_0 = Treat agents as humans`; `u_1 = Block or restrict agents`; `u_2 = Design agent-native mechanism`

**M40.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Treat agents as humans`, `Block or restrict agents`, and `Design agent-native mechanism`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.877461, 0.109281, 0.0132583)
\qquad \text{(M40.1)}
$$

**M40.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.78, 0.16, 0.06)
\qquad \text{(M40.2)}
$$

**M40.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.1, 0.55, 2.4)
\qquad \text{(M40.3)}
$$

**M40.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M40.4)}
$$

**M40.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.38, 0.34, 0.28)
\qquad \text{(M40.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Strained agent interaction” (index 0, C = -2.100); the prior is `D = (0.7800, 0.1600, 0.0600)` and the posterior after that observation is `q0 = (0.8775, 0.1093, 0.0133)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.535. Values are copied from [`evidence/worked_examples/M40.json`](../../evidence/worked_examples/M40.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Treat agents as humans | (0.494, 0.408, 0.098) | (0.426, 0.406, 0.168) | -0.268 | +0.091 | -0.178 | 0.380 | 0.2457 | yes (max \|Δ\| = 2.54e-08) |
| **u1 — Block or restrict agents** (selected) | (0.342, 0.575, 0.083) | (0.396, 0.431, 0.173) | -0.180 | +0.075 | -0.105 | 0.340 | 0.7069 | yes (max \|Δ\| = 1.38e-07) |
| u2 — Design agent-native mechanism | (0.632, 0.263, 0.106) | (0.455, 0.385, 0.160) | -0.359 | +0.097 | -0.261 | 0.280 | 0.0474 | yes (max \|Δ\| = 1.31e-07) |

Highest policy probability at t = 0: u1 — Block or restrict agents, `q(π=u1) = 0.7069`, with EU = -0.180, IG = +0.075, and neg-EFE = -0.105 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Block or restrict agents (matches highest-probability action: yes). Max |Δneg-EFE| = 1.31e-07; max |Δq(π)| = 1.38e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Block or restrict agents”) and observation `o0` (“Strained agent interaction”), the predicted next state is `p1 = (0.3418, 0.5750, 0.0832)`, the unnormalized update is `(0.1914, 0.1955, 0.0092)`, and the posterior is `q1 = (0.4833, 0.4936, 0.0231)`. PyMDP's committed `simulation.beliefs[1]` is `(0.4833, 0.4936, 0.0231)`, with maximum absolute error 4.90e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The platform designer cannot directly observe whether the marketplace sits in a legacy or blocked agent channel s0, a rich interface without shared offers s1, or an agent-native mechanism s2; it must infer mechanism quality from noisy observations o0/o1/o2, where routine legacy flows can look partial, no-offer-board hold-ups can look strained, and experimental churn blurs strained, partial, and well-run states.

### Epistemic value

Information gain comes from testing whether an interface can support agent-to-agent exchange: human-style treatment separates a workable partial interface from a blocked legacy channel, while agent-native experimentation reveals whether shared offer visibility actually produces negotiations or churn. Observations from gated lanes and offer-board experiments are informative even when they fail, though native experimentation also risks pragmatic regressions.

### Pragmatic value

C=(-2.1, 0.55, 2.4) ranks well-run agent market o2 above partial agent fit o1 above strained interaction o0. Human-style treatment and restricted gating can move legacy s0 into partial fit, agent-native design converts partial fit s1 into native s2 (0.44) with churn, and only native design sustains s2 (0.52) against experimental regressions.

### Policy reading

Design intent: when the platform is stuck in a chaotic legacy or blocked channel, use either human-style treatment or a controlled gated lane to reach partial fit; once partial fit is established, shift to agent-native mechanism design, while returning to safer treatment after experimental churn. Observed seed-0 illustrative rollout: actions [1,0,2,2,2,0,0,0,2,2,0,0,0,2,2] with counts u0/human-style=7, u1/restrict=1, u2/native-design=7 (max single-action share 0.467, preference gain 0.819), exercising all three postures across legacy, partial, and native beliefs.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 15 steps |
| Action counts (seed 0) | u0 Treat agents as humans = 7; u1 Block or restrict agents = 1; u2 Design agent-native mechanism = 7 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.812 |
| Max single-action share | 0.467 |
| Preference gain | +0.819 |
| Mean chosen expected utility (EU) | 0.102 |
| Mean chosen information gain (IG) | 0.136 |
| Mean chosen neg-EFE | 0.238 |
| Policy entropy (normalized mean) | 0.513 |
| Belief entropy, initial → final | 0.377 → 0.629 (reduction -0.253) |
| EFE recomputation max abs error | 1.94e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.467 ≤ 0.8); preference-gain check met (PG +0.819 > 0); EFE-consistency check met (max |Δneg-EFE| 1.94e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.467 (met) |
| Normalized action entropy | 0.000 | 0.812 |
| Preference gain (raw nats) | +1.091 | +0.819 |
| Mean chosen EU (raw nats) | 1.011 | 0.102 |
| Mean chosen IG | 0.186 | 0.136 |

Per-model analysis: [`evidence/active_inference/M40.json`](../../evidence/active_inference/M40.json). Recomputed from `evidence/models/M40/extracted.json`, `evidence/models/M40/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.600); normalized action entropy 0.613–0.812 (mean 0.687); preference gain +0.272–+1.419 (mean +0.745); max action share 0.467–0.733 (mean 0.613).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 7 / 1 / 7 | 3 | 0.812 | +0.819 | 0.467 | met |
| 1 | 9 / 0 / 6 | 2 | 0.613 | +0.819 | 0.600 | met |
| 2 | 10 / 1 / 4 | 3 | 0.731 | +0.395 | 0.667 | met |
| 3 | 11 / 1 / 3 | 3 | 0.664 | +0.272 | 0.733 | met |
| 4 | 6 / 0 / 9 | 2 | 0.613 | +1.419 | 0.600 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Treat agents as humans | u1 — Block or restrict agents | u2 — Design agent-native mechanism |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 58 (25.1%) | 15 (6.5%) | 158 (68.4%) |
| Best-IG grid points | 0 | 0 | 231 |
| Observed seed-0 action counts | 7 | 1 | 7 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.714); grid-optimal actions: u0 (Treat agents as humans), u1 (Block or restrict agents), u2 (Design agent-native mechanism); observed seed-0 actions: u0 (Treat agents as humans), u1 (Block or restrict agents), u2 (Design agent-native mechanism); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.260 | 0.182 | -0.078 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.765 | 0.489 | -0.275 |
| Preference range `max C - min C` (raw nats) | 4.200 | 4.500 | +0.300 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

As consumer agents become trusted to transact on people's behalf, platforms will redesign for agent interaction and set up agents to negotiate with each other, and marketplaces that figure out agentic mechanism design first will win.

### Request or prediction

The contributor predicts that in 2027 platforms will redesign how agents interact with them and with each other, especially in two-sided marketplaces, and argues that platforms should give agents richer interfaces and shared communication like global message boards for offers.

### Source excerpt

> In 2027, I expect platforms to not only start redesigning the ways agents interact with them but also to set up agents to better interact with each other too.

Source: [Mechanism design by agents becomes real](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--23) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Mainstream consumer AI assistants make agents capable and easy enough that people let them make reservations, order items, and book travel.
2. Platforms that treat agents like humans or block them leave an opening for platforms that design for agents instead.
3. Agents manage more context than people and disclose information selectively, so richer agent interfaces and shared offer visibility, such as global message boards, let buyer and seller agents negotiate terms of trade better.
4. Experimentation and research identify which agentic mechanisms work, and the marketplaces that figure out agentic mechanism design first run better markets and win.

### Bottleneck

Discovering the right mechanisms for agents, including richer interfaces for selective disclosure and shared communication such as global offer boards, amid open questions and much experimentation over which platform designs work best.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A two-sided marketplace platform designer choosing whether to treat agents like human users, restrict them into a controlled gated lane, or build an agent-native mechanism with richer interfaces and shared offer visibility for agent-to-agent negotiation.
- **Preference (`C`):** C=(-2.1, 0.55, 2.4) ranks a well-run agent market (o2) above partial agent fit (o1) and both above strained interaction (o0), reflecting the essay's claim that better agent interfaces and shared offer visibility run better markets.
- **Dynamics (`B`):** B is state-contingent with experimental churn. Treating agents as humans (u0) slowly opens partial fit from legacy s0 (s1 0.38, s0 0.54), consolidates s1 (0.62) with some native spillover (s2 0.22), and erodes s2 toward s1/s0 (0.50/0.18). Blocking or restricting agents (u1) restores an orderly gated partial lane from legacy s0 (s1 0.60) but breaks rich interfaces from s1 (s0 0.50) and destroys native shared visibility from s2 (s0 0.48, s1 0.36, s2 0.16). Designing agent-native mechanisms (u2) mostly stalls from s0 (0.68 stays s0, 0.24 s1, 0.08 s2), converts partial fit s1 toward native s2 (0.44) with experimental churn (s1 0.32, s0 0.24), and sustains s2 (0.52) amid churn to s1 (0.32) and s0 (0.16).
- **Prior (`D`):** D=(0.78, 0.16, 0.06) places most mass on the legacy or blocked state, reflecting the essay's observation that platforms so far mostly treated agents like humans or tried to block them, while leaving some mass on partial-fit and agent-native states so mechanism quality must be inferred.
- **Key tradeoff:** Agent-native design is the only route to a well-run market but stalls from a blocked legacy channel and suffers experimental churn; human-style treatment is a slower safe path that erodes native mechanisms, while restricted gating can restore order from legacy strain but destroys shared offer visibility in richer states.
- **Horizon:** 15 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Legacy or blocked agent channel | Agents are forced through human-oriented flows or blocked; interfaces are thin and there is no shared visibility of offers, so interactions are strained though routine manual transactions can resemble partial fit. |
| 1 | Rich interface without shared offers | Agents can use a richer interface and disclose context selectively, but lack shared communication such as a global message board of offers; hidden-offer hold-ups and races can look strained. |
| 2 | Agent-native mechanism | Buyer and seller agents interact through a richer interface with shared offer visibility and negotiate terms of trade; experimental churn can still regress toward partial or strained flows. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Strained agent interaction | Agents fail, are blocked, or are forced through human-style flows, producing poor market outcomes. |
| 1 | Partial agent fit | Agents can act and share context but cannot easily see or compare each other's offers to negotiate. |
| 2 | Well-run agent market | Buyer and seller agents negotiate terms smoothly with rich context and visible offers, running a better market. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Treat agents as humans | Keep the existing human-oriented platform interface and make agents interact the way people do; a safe incremental path from legacy to partial fit that erodes native mechanisms. |
| 1 | Block or restrict agents | Block abusive agents or confine them to a restricted, allowlisted lane; can restore order from a chaotic legacy channel but breaks richer interfaces and destroys shared offer visibility. |
| 2 | Design agent-native mechanism | Build a richer interface for agents, support selective disclosure, and add shared communication such as global message boards; stalls on a blocked legacy channel and carries experimental churn from partial fit. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `agent_interface_signal` | `information` | Observation of how rich an interface the platform gives agents for disclosing context selectively when dealing with other agents. |
| `cross_agent_offer_signal` | `coordination` | Observation of whether shared communication exists, such as a global message board where agents can see each other's offers. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `mechanism_design_choice` | `option` | Three-level platform posture (treat as humans, block, agent-native design) that marketplace and agent models can treat as an observation. |
| `offer_board_signal` | `market` | Shared offer and negotiation visibility exposed to buyer and seller agents downstream. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Agent-to-agent negotiation becomes common in two-sided marketplaces, platforms with richer interfaces and shared offer boards run better markets with improved matching and transaction outcomes, and experimentation identifies effective agentic mechanisms.
- **Failure signal:** Platforms continue to treat agents like humans or block them, agents cannot see or compare each other's offers, and market frictions remain unresolved.
- **Observable metrics:**
  - share of marketplace transactions negotiated by agents
  - availability and response latency of shared agent offer boards
  - match rate and transaction volume on agent-native versus legacy interfaces
  - number of platform design experiments and their market outcomes

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP formalizing the decision structure of the essay; it is not an empirical forecast or a test of whether agentic mechanism design succeeds in 2027.
- The model collapses pricing, auctions, reputation, and selective-disclosure rules into three states and three actions, and represents experimental mechanism-design churn stochastically rather than as explicit experiments.
- It does not model strategic collusion, adversarial gaming of offer boards, or competition among platforms; restricted gating as a legacy-only containment move is an illustrative reading of the essay's blocking posture.
- Matrix entries are explicit illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to marketplace data.
- The v4 redesign gives each posture a distinct causal tradeoff, including a state-contingent niche for restricted gating in a chaotic legacy channel; all entries remain illustrative and seeded rollout diagnostics are not empirical measurements.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M40/extracted.json`](../../evidence/models/M40/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M40/simulation.json`](../../evidence/models/M40/simulation.json)
- Model evidence summary: [`evidence/models/M40/summary.json`](../../evidence/models/M40/summary.json)
- Active-inference analysis: [`evidence/active_inference/M40.json`](../../evidence/active_inference/M40.json)
- Worked two-step example: [`evidence/worked_examples/M40.json`](../../evidence/worked_examples/M40.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
