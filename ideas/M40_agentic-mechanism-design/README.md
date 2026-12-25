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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.901491, 0.0769656, 0.021543)
\qquad \text{(M40.1)}
$$

**M40.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.72, 0.19, 0.09)
\qquad \text{(M40.2)}
$$

**M40.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2, 0.35, 2.2)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.42, 0.3, 0.28)
\qquad \text{(M40.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Strained agent interaction” (index 0, C = -2.000); the prior is `D = (0.7200, 0.1900, 0.0900)` and the posterior after that observation is `q0 = (0.9015, 0.0770, 0.0215)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.684. Values are copied from [`evidence/worked_examples/M40.json`](../../evidence/worked_examples/M40.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Treat agents as humans** (selected) | (0.292, 0.604, 0.104) | (0.345, 0.454, 0.201) | -0.089 | +0.144 | +0.055 | 0.420 | 0.9997 | yes (max \|Δ\| = 1.32e-07) |
| u1 — Block or restrict agents | (0.835, 0.121, 0.044) | (0.600, 0.306, 0.094) | -0.887 | +0.095 | -0.792 | 0.300 | 9.27e-07 | yes (max \|Δ\| = 7.59e-08) |
| u2 — Design agent-native mechanism | (0.637, 0.280, 0.083) | (0.506, 0.354, 0.140) | -0.579 | +0.154 | -0.425 | 0.280 | 3.10e-04 | yes (max \|Δ\| = 2.23e-08) |

Highest policy probability at t = 0: u0 — Treat agents as humans, `q(π=u0) = 0.9997`, with EU = -0.089, IG = +0.144, and neg-EFE = +0.055 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Treat agents as humans (matches highest-probability action: yes). Max |Δneg-EFE| = 1.32e-07; max |Δq(π)| = 3.22e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Treat agents as humans”) and observation `o0` (“Strained agent interaction”), the predicted next state is `p1 = (0.2920, 0.6045, 0.1035)`, the unnormalized update is `(0.1986, 0.1330, 0.0135)`, and the posterior is `q1 = (0.5755, 0.3855, 0.0390)`. PyMDP's committed `simulation.beliefs[1]` is `(0.5755, 0.3855, 0.0390)`, with maximum absolute error 4.56e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The platform designer cannot directly observe whether the marketplace sits in a legacy or blocked agent channel s0, a rich interface without shared offers s1, or an agent-native mechanism s2; it must infer mechanism quality from noisy observations of agent interaction o0/o1/o2, where friction and experimental churn blur strained, partial, and well-run states.

### Epistemic value

Designing an agent-native mechanism is IG-maximal across almost the entire simplex (225 of 231 grid beliefs; one-hot IG 0.223 at s2 versus 0.176 for human-style treatment and 0.167 for blocking, and 0.178 at s1 versus 0.114 and 0.154) because offer-board and negotiation outcomes separate native mechanisms from partial interfaces. Human-style treatment is slightly more informative only near pure legacy s0 (IG 0.145 versus 0.125 for native design; 6 of 231 grid beliefs IG-best) and is selected there mainly for its pragmatic move to partial fit s1. Blocking never becomes IG-, EU-, or EFE-optimal and is a deliberately dominated containment foil.

### Pragmatic value

C ranks well-run agent market o2 above partial agent fit o1 above strained interaction o0. Treating agents as humans opens partial fit s1 from legacy s0 (0.60), designing agent-native adds shared offer visibility from s1 to native s2 (0.54) with experimental churn from s2, and blocking keeps or pushes the platform into legacy strain s0.

### Policy reading

Design intent: use human-style treatment as the diagnostic opening move from legacy s0 toward partial fit s1, switch to agent-native mechanism design once partial fit is believed, and return to human-style experimentation when churn makes legacy or strained context plausible; blocking is a deliberately dominated incumbent foil. Observed seed-0 rollout: actions [0,0,2,2,2,0,0,0,2,0,0,2,2,2,0], counts u0 treat-as-humans=8, u2 design-native=7, u1 block=0 (max share 0.533; mean chosen IG 0.181; preference gain 0.678). Across seeds 0-4 counts are [8,0,7], [5,0,10], [7,0,8], [7,0,8], [4,0,11], all passing with max share at most 0.733; seed-0 switches follow observed market signals and churn rather than deterministic alternation.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 15 steps |
| Action counts (seed 0) | u0 Treat agents as humans = 8; u1 Block or restrict agents = 0; u2 Design agent-native mechanism = 7 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.629 |
| Max single-action share | 0.533 |
| Preference gain | +0.678 |
| Mean chosen expected utility (EU) | -0.025 |
| Mean chosen information gain (IG) | 0.181 |
| Mean chosen neg-EFE | 0.156 |
| Policy entropy (normalized mean) | 0.243 |
| Belief entropy, initial → final | 0.340 → 0.965 (reduction -0.625) |
| EFE recomputation max abs error | 1.66e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.533 ≤ 0.8); preference-gain check met (PG +0.678 > 0); EFE-consistency check met (max |Δneg-EFE| 1.66e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.533 (met) |
| Normalized action entropy | 0.000 | 0.629 |
| Preference gain (raw nats) | +1.091 | +0.678 |
| Mean chosen EU (raw nats) | 1.011 | -0.025 |
| Mean chosen IG | 0.186 | 0.181 |

Per-model analysis: [`evidence/active_inference/M40.json`](../../evidence/active_inference/M40.json). Recomputed from `evidence/models/M40/extracted.json`, `evidence/models/M40/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.528–0.629 (mean 0.599); preference gain +0.341–+1.304 (mean +0.738); max action share 0.533–0.733 (mean 0.600).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 8 / 0 / 7 | 2 | 0.629 | +0.678 | 0.533 | met |
| 1 | 5 / 0 / 10 | 2 | 0.579 | +0.901 | 0.667 | met |
| 2 | 7 / 0 / 8 | 2 | 0.629 | +0.341 | 0.533 | met |
| 3 | 7 / 0 / 8 | 2 | 0.629 | +0.464 | 0.533 | met |
| 4 | 4 / 0 / 11 | 2 | 0.528 | +1.304 | 0.733 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Treat agents as humans | u1 — Block or restrict agents | u2 — Design agent-native mechanism |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 105 (45.5%) | 0 (0.0%) | 126 (54.5%) |
| Best-IG grid points | 6 | 0 | 225 |
| Observed seed-0 action counts | 8 | 0 | 7 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.627); grid-optimal actions: u0 (Treat agents as humans), u2 (Design agent-native mechanism); observed seed-0 actions: u0 (Treat agents as humans), u2 (Design agent-native mechanism); unused in seed 0: u1 (Block or restrict agents); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.260 | 0.161 | -0.098 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.765 | 0.470 | -0.294 |
| Preference range `max C - min C` (raw nats) | 4.200 | 4.200 | 0.000 |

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
- **Decision maker:** A two-sided marketplace platform designer choosing whether to treat agents like human users, block them, or build an agent-native mechanism for agent-to-agent interaction.
- **Preference (`C`):** C=(-2.0, 0.35, 2.2) ranks a well-run agent market (o2) above partial agent fit (o1) and both above strained interaction (o0).
- **Dynamics (`B`):** B is state-contingent with substantial experimental churn. Treating agents as humans (u0) opens a partial human-style interface from legacy s0 toward s1 (0.60), consolidates s1 (0.72 stays s1), and erodes a native mechanism s2 back to partial/legacy states. Blocking or restricting agents (u1) preserves legacy/blocked s0 or pushes richer channels back toward s0. Designing an agent-native mechanism (u2) mostly stalls in legacy strain from s0 (0.68 stays s0, 0.28 partial fit), adds shared offer visibility from partial fit s1 toward native s2 (0.54), and from native s2 sustains the mechanism only partly (0.26 stays s2) amid churn back to legacy strain s0 (0.54) and partial fit s1 (0.20).
- **Prior (`D`):** D=(0.72, 0.19, 0.09) places most mass on the legacy or blocked state, reflecting the essay's observation that platforms so far treated agents like humans or tried to block them, while leaving meaningful mass on partial-fit and agent-native states so the designer must infer mechanism quality.
- **Key tradeoff:** Human-style treatment is the EFE-optimal diagnostic opening move from legacy beliefs (97 of 231 grid beliefs), while agent-native design is EFE-optimal over partial/native beliefs (134 of 231) and is IG-maximal in 225 of 231 grid beliefs. Blocking or restricting agents u1 is never EFE-, EU-, or IG-optimal anywhere on the grid and is a deliberately dominated incumbent containment foil; experimental churn makes native mechanism quality hard to sustain and drives returns to human-style experimentation.
- **Horizon:** 15 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Legacy or blocked agent channel | Agents are treated like human users or blocked, with thin interfaces and no shared visibility of offers between agents. |
| 1 | Rich interface without shared offers | Agents can use a richer interface and disclose context selectively, but lack shared communication such as a global message board of offers. |
| 2 | Agent-native mechanism | Buyer and seller agents interact through a richer interface with shared offer visibility and negotiate terms of trade with each other. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Strained agent interaction | Agents fail, are blocked, or are forced through human-style flows, producing poor market outcomes. |
| 1 | Partial agent fit | Agents can act and share context but cannot easily see or compare each other's offers to negotiate. |
| 2 | Well-run agent market | Buyer and seller agents negotiate terms smoothly with rich context and visible offers, running a better market. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Treat agents as humans | Keep the existing human-oriented platform interface and make agents interact the same way people do. |
| 1 | Block or restrict agents | Prevent or constrain agents from transacting on the platform. |
| 2 | Design agent-native mechanism | Build a richer interface for agents, support selective disclosure, and add shared communication such as global message boards where agents see offers. |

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
- The model collapses many mechanism design dimensions such as pricing, auctions, reputation, and information disclosure rules into three states and three actions.
- It does not model strategic misbehavior, collusion, or gaming of selective disclosure by agents, nor competition among platforms; the high experimental churn from native s2 is a stylized stand-in for unresolved mechanism-design experimentation.
- Matrix entries are explicit illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to marketplace data.
- Blocking or restricting agents u1 is a deliberately dominated incumbent containment foil kept because the essay names it as an incumbent platform posture; it is never selected on seeds 0-4. The v3 remediation keeps treat-as-humans and design-native both exercised and all entries illustrative.
- On the seed-0 rollout normalized belief entropy rises from 0.34 to 0.97 because experimental churn and noisy interaction signals leave mechanism quality uncertain and the one-step policy has no future-information term.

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
