<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M39 — Agents and devices unlock ‘proactive commerce’: buy before you ask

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
| Code | `M39` |
| Number | 39 |
| GNN model name | Pre-Intent Proactive Commerce |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | Agents and devices unlock ‘proactive commerce’: buy before you ask |
| Contributors | Noah Levine |
| Contributor team | Frontier |
| Source heading | Agents and devices unlock ‘proactive commerce’: buy before you ask |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--22) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 39 (M39) — Pre-Intent Proactive Commerce: six-panel evidence figure](../../manuscript/figures/models/M39.png)

**Model 39 (M39) — Pre-Intent Proactive Commerce.** Six-panel evidence figure for the Big Idea “Agents and devices unlock ‘proactive commerce’: buy before you ask” (Noah Levine; What We Buy, Watch, and Play), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M39/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Under-informed context; s1 = Signal-rich ambiguous need; s2 = Inferred need confirmed; o0 = Mismatched or uncertain need; o1 = Plausible product suggestion; o2 = Well-matched proactive purchase; u0 = Wait for explicit request; u1 = Suggest from device signals; u2 = Buy proactively. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M39.png) · [vector PDF](../../manuscript/figures/models_pdf/M39.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M39/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M39/simulation.json`. Numbers (M39.1)–(M39.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M39

These equations instantiate the shared family definitions for **M39: Pre-Intent Proactive Commerce** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Under-informed context`; `s_1 = Signal-rich ambiguous need`; `s_2 = Inferred need confirmed`; `o_0 = Mismatched or uncertain need`; `o_1 = Plausible product suggestion`; `o_2 = Well-matched proactive purchase`; `u_0 = Wait for explicit request`; `u_1 = Suggest from device signals`; `u_2 = Buy proactively`

**M39.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Wait for explicit request`, `Suggest from device signals`, and `Buy proactively`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.886076, 0.0949367, 0.0189873)
\qquad \text{(M39.1)}
$$

**M39.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.64, 0.24, 0.12)
\qquad \text{(M39.2)}
$$

**M39.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-1.8, 0.25, 2.5)
\qquad \text{(M39.3)}
$$

**M39.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M39.4)}
$$

**M39.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.42, 0.34, 0.24)
\qquad \text{(M39.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Mismatched or uncertain need” (index 0, C = -1.800); the prior is `D = (0.6400, 0.2400, 0.1200)` and the posterior after that observation is `q0 = (0.8861, 0.0949, 0.0190)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.417. Values are copied from [`evidence/worked_examples/M39.json`](../../evidence/worked_examples/M39.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Wait for explicit request** (selected) | (0.394, 0.491, 0.114) | (0.383, 0.424, 0.193) | -0.102 | +0.215 | +0.113 | 0.420 | 0.9712 | yes (max \|Δ\| = 1.05e-07) |
| u1 — Suggest from device signals | (0.590, 0.275, 0.134) | (0.479, 0.342, 0.179) | -0.330 | +0.233 | -0.097 | 0.340 | 0.0274 | yes (max \|Δ\| = 6.28e-08) |
| u2 — Buy proactively | (0.676, 0.210, 0.114) | (0.524, 0.320, 0.156) | -0.473 | +0.210 | -0.263 | 0.240 | 0.0014 | yes (max \|Δ\| = 4.34e-08) |

Highest policy probability at t = 0: u0 — Wait for explicit request, `q(π=u0) = 0.9712`, with EU = -0.102, IG = +0.215, and neg-EFE = +0.113 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Wait for explicit request (matches highest-probability action: yes). Max |Δneg-EFE| = 6.28e-08; max |Δq(π)| = 1.05e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Wait for explicit request”) and observation `o0` (“Mismatched or uncertain need”), the predicted next state is `p1 = (0.3943, 0.4915, 0.1142)`, the unnormalized update is `(0.2760, 0.0983, 0.0091)`, and the posterior is `q1 = (0.7198, 0.2563, 0.0238)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7198, 0.2563, 0.0238)`, with maximum absolute error 3.74e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The proactive shopping agent cannot directly observe whether its context is under-informed s0, signal-rich but ambiguous s1, or confirmed s2; it must infer context sufficiency from noisy device-derived observations o0/o1/o2 before acting without an explicit request, and an explicit request itself can resolve sparse context.

### Epistemic value

Waiting is slightly more informative at pure s0 (IG 0.210 versus 0.190 for suggesting and 0.178 for buying) and is EFE-optimal in the under-informed corner (53 of 231 grid beliefs). Suggesting is IG-maximal on 69 of 231 grid beliefs and EFE-optimal across the ambiguous middle (105 of 231), but at pure s1 buying has slightly higher IG (0.296 versus 0.237) while risking mismatch and much lower EU; suggesting wins there pragmatically. Buying is IG-maximal over most confirmed and uncertain beliefs (160 of 231) and EFE-optimal over confirmed s2 (73 of 231).

### Pragmatic value

C ranks matched proactive purchase o2 above plausible suggestion o1 above mismatch o0. Waiting from s0 lets an explicit request establish s1 (0.47), suggesting converts ambiguous s1 into confirmed s2 (0.58), and buying converts confirmed s2 into a matched purchase (0.78 to s2) while mismatching on thinner context.

### Policy reading

Design intent: wait for an explicit request when context is under-informed s0, suggest from device signals in the ambiguous middle s1, and buy proactively once need is confirmed s2, returning to suggestion or waiting when context decays. Observed seed-0 rollout: actions [0,0,1,2,2,0,1,1,2,2,0,1], counts u0 wait=4, u1 suggest=4, u2 buy=4 (max share 0.333; mean chosen IG 0.244; preference gain 0.751), so all three levers are exercised. Across seeds 0-4 counts are [4,4,4], [3,3,6], [3,4,5], [3,4,5], [0,3,9]: wait drops out on seed 4 when early observations favor confirmed context, buy rises to 9/12 (max share 0.750), and every seed passes the thresholds.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Wait for explicit request = 4; u1 Suggest from device signals = 4; u2 Buy proactively = 4 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 1.000 |
| Max single-action share | 0.333 |
| Preference gain | +0.751 |
| Mean chosen expected utility (EU) | 0.594 |
| Mean chosen information gain (IG) | 0.244 |
| Mean chosen neg-EFE | 0.839 |
| Policy entropy (normalized mean) | 0.349 |
| Belief entropy, initial → final | 0.370 → 0.711 (reduction -0.342) |
| EFE recomputation max abs error | 1.39e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.333 ≤ 0.8); preference-gain check met (PG +0.751 > 0); EFE-consistency check met (max |Δneg-EFE| 1.39e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.333 (met) |
| Normalized action entropy | 0.000 | 1.000 |
| Preference gain (raw nats) | +0.742 | +0.751 |
| Mean chosen EU (raw nats) | 1.124 | 0.594 |
| Mean chosen IG | 0.300 | 0.244 |

Per-model analysis: [`evidence/active_inference/M39.json`](../../evidence/active_inference/M39.json). Recomputed from `evidence/models/M39/extracted.json`, `evidence/models/M39/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.512–1.000 (mean 0.884); preference gain +0.751–+2.167 (mean +1.167); max action share 0.333–0.750 (mean 0.483).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 4 / 4 / 4 | 3 | 1.000 | +0.751 | 0.333 | met |
| 1 | 3 / 3 / 6 | 3 | 0.946 | +1.092 | 0.500 | met |
| 2 | 3 / 4 / 5 | 3 | 0.981 | +0.905 | 0.417 | met |
| 3 | 3 / 4 / 5 | 3 | 0.981 | +0.922 | 0.417 | met |
| 4 | 0 / 3 / 9 | 2 | 0.512 | +2.167 | 0.750 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Wait for explicit request | u1 — Suggest from device signals | u2 — Buy proactively |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 58 (25.1%) | 108 (46.8%) | 65 (28.1%) |
| Best-IG grid points | 2 | 69 | 160 |
| Observed seed-0 action counts | 4 | 4 | 4 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.964); grid-optimal actions: u0 (Wait for explicit request), u1 (Suggest from device signals), u2 (Buy proactively); observed seed-0 actions: u0 (Wait for explicit request), u1 (Suggest from device signals), u2 (Buy proactively); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.169 | 0.175 | +0.006 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.664 | 0.557 | -0.108 |
| Preference range `max C - min C` (raw nats) | 4.400 | 4.300 | -0.100 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Once AI agents receive rich context from wearables, cameras, fridges, and other devices, shopping can begin before a person searches, and people may adopt data-capturing devices because they make their agents more effective.

### Request or prediction

The contributor predicts that in 2027 people may more willingly embrace devices and modalities that capture data because better-informed agents are more effective, unlocking proactive commerce in which purchases start from device observations and inferred needs rather than expressed intent.

### Source excerpt

> Once an agent can get all those signals, then the shopping can start before anyone goes searching. Call it “proactive commerce”: A wearable picks up a change in skin or sleep and suggests a product to address it.

Source: [Agents and devices unlock ‘proactive commerce’: buy before you ask](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--22) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Wearables, smart glasses, smart mirrors, in-home cameras, and connected fridges give an agent a fuller picture of a person's body, home, habits, and wardrobe.
2. People weigh privacy concerns against the benefits of a better-informed agent, so the agent's effectiveness becomes the reason to adopt data-capturing devices.
3. With those signals, the agent infers needs and suggests or purchases products before anyone goes searching, starting from what the device observes.
4. As more purchases begin with an agent's recommendation, merchants adapt and brands gain an incentive to build bespoke, made-to-order products matched to personalized agent signals.

### Bottleneck

Getting enough rich, trusted context from devices for an agent to infer needs accurately before intent is expressed, while people weigh privacy concerns around data capture against the benefits of a more effective agent.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A proactive shopping agent acting for a person, choosing whether to wait for an explicit request, suggest a product from device signals, or buy proactively based on inferred need.
- **Preference (`C`):** C=(-1.8, 0.25, 2.5) puts a well-matched proactive purchase (o2) first, a plausible product suggestion (o1) second, and a mismatched or uncertain need (o0) last.
- **Dynamics (`B`):** B gives each action a distinct stage: waiting for an explicit request (u0) lets a request arrive from under-informed s0 and establish signal-rich context s1 (0.47), while mostly preserving context from s1 or s2 without buying; suggesting from device signals (u1) is weak from sparse s0 (0.65 stays under-informed) but confirms an ambiguous need s1 toward s2 (0.58); buying proactively (u2) mismatches or stalls from s0 and s1 but executes and sustains a matched purchase from confirmed s2 (0.78 to s2, 0.14 to s1, 0.08 to s0).
- **Prior (`D`):** D=(0.64, 0.24, 0.12) starts mostly under-informed, matching the essay's premise that an agent is only as good as its context, while leaving meaningful mass on signal-rich and confirmed states so context sufficiency must be inferred.
- **Key tradeoff:** Waiting, suggesting, and buying are all genuine levers: waiting is EFE-optimal from under-informed beliefs (53 of 231 grid beliefs), suggesting from the ambiguous middle (105 of 231), and buying from confirmed beliefs (73 of 231). Suggesting wins at pure s1 on pragmatic EU (0.960 versus 0.196 for buying) even though buying has somewhat higher one-step IG there (0.296 versus 0.237) because buying risks a mismatch; buying becomes IG- and EFE-dominant once context is confirmed.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Under-informed context | The agent has sparse signals about the person's body, home, and habits, so it cannot reliably infer what they need. |
| 1 | Signal-rich ambiguous need | Devices supply useful sleep, skin, inventory, or room signals, but the right product or action is not yet clear. |
| 2 | Inferred need confirmed | Rich context pins down a specific need, such as a replenishment, sleep or skin change, or furniture fit, that a purchase can address. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Mismatched or uncertain need | Little usable signal arrives or the inferred need does not fit the person's habits, yielding an unhelpful outcome. |
| 1 | Plausible product suggestion | Device signals point to a candidate product or reorder that plausibly addresses an observed change. |
| 2 | Well-matched proactive purchase | A purchase initiated from observed and inferred context fits the person's body, home, and habits with no expressed intent. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Wait for explicit request | Work from a chat window and act only after the person searches or states intent. |
| 1 | Suggest from device signals | Use device observations to propose a product or reorder for the person to approve. |
| 2 | Buy proactively | Execute a purchase or reorder from inferred need before the person asks. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `device_context_signal` | `state` | Observation of sleep, diet, home, wardrobe, and fridge signals from wearables, glasses, mirrors, cameras, and connected appliances. |
| `privacy_acceptance_signal` | `trust` | Observation of the person's willingness to adopt data-capturing devices and modalities in exchange for a more effective agent. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `proactive_purchase_action` | `option` | Three-level shopping action (wait, suggest, buy proactively) that merchant and assistant models can treat as an observation. |
| `inferred_need_signal` | `market` | Personalized need signal inferred from device context that brands and merchants can use to adapt offerings and design. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** A growing share of purchases starts from device-observed context without an explicit search, device adoption rises because agents become more effective, and merchants and brands adapt with bespoke or made-to-order products matched to agent signals.
- **Failure signal:** Privacy concerns block adoption of data-capturing devices, proactive purchases are frequently mismatched or unwanted, and commerce remains initiated by explicit user search.
- **Observable metrics:**
  - share of purchases initiated by an agent before explicit search
  - adoption rate of wearables, cameras, smart fridges, and other context devices
  - acceptance and return rates for proactive suggestions and purchases
  - share of merchant offerings that are bespoke or made-to-order

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP formalizing the decision structure of the essay; it is not an empirical forecast or a test of whether proactive commerce spreads in 2027.
- Privacy costs and device adoption are represented implicitly in the prior, habit prior, and tradeoff rather than as explicit states or observations.
- The model omits the merchant-side feedback loop in which brands redesign products around agent signals, as well as payments, trust, data governance, and explicit-request timing details.
- Matrix entries are explicit illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to consumer or retail data.
- All three actions are EFE-optimal in some belief region and appear on the seed-0 rollout, though waiting can drop out on an unlucky seed-4 trajectory; the v3 remediation keeps every action competitive and entries illustrative.
- On the seed-0 rollout normalized belief entropy rises from 0.37 to 0.71 (and the reduction varies across seeds) because the one-step horizon does not plan information retention; this is reported as a diagnostic property of the illustrative stochastic transitions.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M39/extracted.json`](../../evidence/models/M39/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M39/simulation.json`](../../evidence/models/M39/simulation.json)
- Model evidence summary: [`evidence/models/M39/summary.json`](../../evidence/models/M39/summary.json)
- Active-inference analysis: [`evidence/active_inference/M39.json`](../../evidence/active_inference/M39.json)
- Worked two-step example: [`evidence/worked_examples/M39.json`](../../evidence/worked_examples/M39.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
