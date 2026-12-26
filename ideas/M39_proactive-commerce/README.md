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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.364363, 0.591662, 0.0439749)
\qquad \text{(M39.1)}
$$

**M39.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.58, 0.28, 0.14)
\qquad \text{(M39.2)}
$$

**M39.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.2, 0.6, 2.6)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.46, 0.32, 0.22)
\qquad \text{(M39.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Plausible product suggestion” (index 1, C = +0.600); the prior is `D = (0.5800, 0.2800, 0.1400)` and the posterior after that observation is `q0 = (0.3644, 0.5917, 0.0440)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.360. Values are copied from [`evidence/worked_examples/M39.json`](../../evidence/worked_examples/M39.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Wait for explicit request | (0.407, 0.463, 0.130) | (0.379, 0.446, 0.175) | -0.111 | +0.335 | +0.225 | 0.460 | 1.42e-04 | yes (max \|Δ\| = 6.35e-08) |
| **u1 — Suggest from device signals** (selected) | (0.328, 0.372, 0.300) | (0.309, 0.380, 0.310) | +0.355 | +0.446 | +0.801 | 0.320 | 0.9903 | yes (max \|Δ\| = 6.26e-08) |
| u2 — Buy proactively | (0.435, 0.308, 0.258) | (0.373, 0.352, 0.275) | +0.104 | +0.430 | +0.534 | 0.220 | 0.0095 | yes (max \|Δ\| = 1.74e-08) |

Highest policy probability at t = 0: u1 — Suggest from device signals, `q(π=u1) = 0.9903`, with EU = +0.355, IG = +0.446, and neg-EFE = +0.801 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Suggest from device signals (matches highest-probability action: yes). Max |Δneg-EFE| = 6.35e-08; max |Δq(π)| = 1.48e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Suggest from device signals”) and observation `o0` (“Mismatched or uncertain need”), the predicted next state is `p1 = (0.3284, 0.3717, 0.2999)`, the unnormalized update is `(0.2364, 0.0669, 0.0060)`, and the posterior is `q1 = (0.7643, 0.2163, 0.0194)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7643, 0.2163, 0.0194)`, with maximum absolute error 2.38e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The proactive shopping agent cannot directly observe whether its context is under-informed s0, signal-rich but ambiguous s1, or confirmed s2; it must infer context sufficiency from noisy device-derived observations o0/o1/o2, where sparse telemetry can fake a plausible suggestion, conflicting sensor modalities can misfire or look merely plausible, and only converging evidence emits a clean matched-purchase signal.

### Epistemic value

Information gain comes from actions that expose whether context is thick enough: suggesting in ambiguous s1 elicits approval feedback that separates a real need from a noisy pattern, waiting in sparse s0 can surface an explicit request, and proactive buying in thin context yields mismatch feedback that reveals under-informed state at pragmatic cost. The asymmetric A makes bounded, state-dependent probing valuable rather than uniform exploration.

### Pragmatic value

C=(-2.2, 0.6, 2.6) ranks matched proactive purchase o2 above plausible suggestion o1 above mismatch o0. Waiting converts sparse s0 into s1 when a request arrives, suggesting converts ambiguous s1 into confirmed s2 and executes well from s2, while buying executes best from confirmed s2 (0.52 stay s2) and risks mismatch/backlash from s0/s1.

### Policy reading

Design intent: wait for an explicit request when context is sparse s0, suggest from device signals in the ambiguous middle s1, and buy proactively once converging evidence confirms s2, falling back when a suggestion becomes redundant or context goes stale. Observed seed-0 illustrative rollout: observations 101220122101 and actions [1,0,1,2,2,1,1,2,2,1,1,1] with counts u0/wait=1, u1/suggest=7, u2/buy=4 (max single-action share 0.583, preference gain 0.927); all seeds 0-4 pass thresholds in the revised matrices.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Wait for explicit request = 1; u1 Suggest from device signals = 7; u2 Buy proactively = 4 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.808 |
| Max single-action share | 0.583 |
| Preference gain | +0.927 |
| Mean chosen expected utility (EU) | 0.551 |
| Mean chosen information gain (IG) | 0.428 |
| Mean chosen neg-EFE | 0.979 |
| Policy entropy (normalized mean) | 0.167 |
| Belief entropy, initial → final | 0.743 → 0.692 (reduction +0.051) |
| EFE recomputation max abs error | 1.86e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.927 > 0); EFE-consistency check met (max |Δneg-EFE| 1.86e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.583 (met) |
| Normalized action entropy | 0.000 | 0.808 |
| Preference gain (raw nats) | +0.742 | +0.927 |
| Mean chosen EU (raw nats) | 1.124 | 0.551 |
| Mean chosen IG | 0.300 | 0.428 |

Per-model analysis: [`evidence/active_inference/M39.json`](../../evidence/active_inference/M39.json). Recomputed from `evidence/models/M39/extracted.json`, `evidence/models/M39/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.579–0.873 (mean 0.775); preference gain +0.294–+2.294 (mean +1.027); max action share 0.583–0.667 (mean 0.600).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 1 / 7 / 4 | 3 | 0.808 | +0.927 | 0.583 | met |
| 1 | 1 / 7 / 4 | 3 | 0.808 | +0.694 | 0.583 | met |
| 2 | 1 / 7 / 4 | 3 | 0.808 | +0.927 | 0.583 | met |
| 3 | 2 / 7 / 3 | 3 | 0.873 | +0.294 | 0.583 | met |
| 4 | 0 / 4 / 8 | 2 | 0.579 | +2.294 | 0.667 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Wait for explicit request | u1 — Suggest from device signals | u2 — Buy proactively |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 56 (24.2%) | 93 (40.3%) | 82 (35.5%) |
| Best-IG grid points | 17 | 58 | 156 |
| Observed seed-0 action counts | 1 | 7 | 4 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.981); grid-optimal actions: u0 (Wait for explicit request), u1 (Suggest from device signals), u2 (Buy proactively); observed seed-0 actions: u0 (Wait for explicit request), u1 (Suggest from device signals), u2 (Buy proactively); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.169 | 0.193 | +0.024 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.664 | 0.573 | -0.091 |
| Preference range `max C - min C` (raw nats) | 4.400 | 4.800 | +0.400 |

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
- **Decision maker:** A proactive shopping agent acting for a person, inferring context sufficiency from wearables, smart glasses, mirrors, cameras, and connected appliances before choosing to wait for an explicit request, suggest from device signals, or buy proactively.
- **Preference (`C`):** C=(-2.2, 0.6, 2.6) puts a well-matched proactive purchase (o2) first, a plausible product suggestion (o1) second, and a mismatched or uncertain need (o0) last, reflecting both the convenience upside and the privacy/trust cost of a wrong proactive purchase.
- **Dynamics (`B`):** B gives each action a situation-specific causal profile. Waiting (u0) lets an explicit request turn sparse s0 into signal-rich s1 (0.54, s0 0.38) but lets ambiguous s1 and confirmed s2 go stale (s1->s0 0.44; s2->s1 0.40, s2 0.42). Suggesting (u1) mostly stalls in s0 (0.58) via feedback to s1 (0.35), converts ambiguous s1 into confirmed s2 (0.44) through approval, and erodes confirmed s2 toward s1/s0 (0.44/0.24, s2 0.32) as repeated suggestions become redundant. Buying proactively (u2) stays under-informed from s0 (0.74), is risky from s1 (s2 0.36, s1 0.37, s0 0.27), and executes from s2 (0.52) with replenishment-cycle drift to s1 (0.36) and s0 (0.12).
- **Prior (`D`):** D=(0.58, 0.28, 0.14) starts mostly under-informed because the essay says agents are only as good as the context they have, while leaving meaningful mass on signal-rich and confirmed context so the agent must infer sufficiency from device readouts.
- **Key tradeoff:** Acting proactively before intent is expressed versus risking mismatch, returns, and privacy backlash on thin or conflicting device context; waiting is safe in s0 but lets rich context go stale, suggesting elicits confirming feedback in s1 but becomes nagging in s2, and proactive buying is only well aligned once evidence converges.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Under-informed context | Sparse, stale, or absent device telemetry about body, home, and habits, so the agent cannot reliably infer a need before someone searches. |
| 1 | Signal-rich ambiguous need | Multiple device modalities (sleep, skin, fridge inventory, room style, wardrobe) supply rich but conflicting or incomplete cues, leaving the need ambiguous and the right product uncertain. |
| 2 | Inferred need confirmed | Converging device evidence pins down a specific need, such as a replenishment, sleep or skin change, or furniture fit, that a purchase could address before explicit intent. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Mismatched or uncertain need | Little usable signal arrives, or conflicting device cues produce a recommendation that does not fit the person's habits; an explicit request has not yet clarified the need. |
| 1 | Plausible product suggestion | Device signals point to a candidate product or reorder that plausibly addresses an observed change, producing a suggestion or weak readout rather than a confirmed fit. |
| 2 | Well-matched proactive purchase | A purchase initiated from observed and inferred context fits the person's body, home, and habits with no expressed intent, reading as a matched proactive outcome. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Wait for explicit request | Hold off and work from the chat-window assumption that intent must be stated; an explicit request can clarify sparse context, but waiting lets rich signals and the proactive timing window go stale. |
| 1 | Suggest from device signals | Use device observations to propose a product or reorder for approval; suggestion elicits feedback that can confirm an ambiguous need, but becomes redundant or nagging once the need is confirmed. |
| 2 | Buy proactively | Execute a purchase or reorder from inferred need before the person asks; well-matched from confirmed evidence, but a risky mismatch, return, and privacy-trust backlash from thin or ambiguous context. |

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
- Privacy costs, device adoption, and merchant-side reaction are represented only implicitly in the prior, habit prior, tradeoff, and mismatch risk rather than as explicit states or observations.
- The model compresses wearables, glasses, mirrors, cameras, and fridges into one context-sufficiency state and omits payments, data governance, and explicit-request timing details.
- Matrix entries are explicit illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to consumer or retail data.
- The v4.1 trace-separation revision sharpens A's asymmetric readouts (including a clean o2 signal from confirmed need) while keeping B's stale-context wait, feedback-driven suggestion, and backlash-prone buy mechanisms; all entries remain illustrative and seeded rollout diagnostics are not empirical measurements.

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
