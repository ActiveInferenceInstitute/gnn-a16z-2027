<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M41 — The rise of the tiny social network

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
| Code | `M41` |
| Number | 41 |
| GNN model name | Tiny-Network Trust Filter |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | The rise of the tiny social network |
| Contributors | Joshua Lu |
| Contributor team | Speedrun |
| Source heading | The rise of the tiny social network |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--24) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | yes |

## Figure

![Model 41 (M41) — Tiny-Network Trust Filter: six-panel evidence figure](../../manuscript/figures/models/M41.png)

**Model 41 (M41) — Tiny-Network Trust Filter.** Six-panel evidence figure for the Big Idea “The rise of the tiny social network” (Joshua Lu; What We Buy, Watch, and Play), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M41/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Stranger or broadcast context; s1 = Ambiguous acquaintance context; s2 = Trusted-circle context; o0 = Attention-grabbing noise; o1 = Useful information; o2 = Decisive trusted signal; u0 = Expand reach and broadcast; u1 = Scroll the global feed; u2 = Share within tiny circle. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M41.png) · [vector PDF](../../manuscript/figures/models_pdf/M41.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M41/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M41/simulation.json`. Numbers (M41.1)–(M41.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M41

These equations instantiate the shared family definitions for **M41: Tiny-Network Trust Filter** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Stranger or broadcast context`; `s_1 = Ambiguous acquaintance context`; `s_2 = Trusted-circle context`; `o_0 = Attention-grabbing noise`; `o_1 = Useful information`; `o_2 = Decisive trusted signal`; `u_0 = Expand reach and broadcast`; `u_1 = Scroll the global feed`; `u_2 = Share within tiny circle`

**M41.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Expand reach and broadcast`, `Scroll the global feed`, and `Share within tiny circle`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.873715, 0.118943, 0.00734215)
\qquad \text{(M41.1)}
$$

**M41.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.68, 0.27, 0.05)
\qquad \text{(M41.2)}
$$

**M41.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-1.8, 0.3, 2)
\qquad \text{(M41.3)}
$$

**M41.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M41.4)}
$$

**M41.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.4, 0.35, 0.25)
\qquad \text{(M41.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Attention-grabbing noise” (index 0, C = -1.800); the prior is `D = (0.6800, 0.2700, 0.0500)` and the posterior after that observation is `q0 = (0.8737, 0.1189, 0.0073)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.657. Values are copied from [`evidence/worked_examples/M41.json`](../../evidence/worked_examples/M41.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Expand reach and broadcast | (0.778, 0.175, 0.048) | (0.590, 0.312, 0.098) | -0.772 | +0.119 | -0.653 | 0.400 | 2.61e-06 | yes (max \|Δ\| = 1.25e-08) |
| **u1 — Scroll the global feed** (selected) | (0.213, 0.639, 0.147) | (0.315, 0.475, 0.210) | -0.003 | +0.162 | +0.158 | 0.350 | 1.0000 | yes (max \|Δ\| = 1.19e-07) |
| u2 — Share within tiny circle | (0.706, 0.206, 0.087) | (0.551, 0.323, 0.126) | -0.643 | +0.161 | -0.482 | 0.250 | 2.53e-05 | yes (max \|Δ\| = 2.22e-07) |

Highest policy probability at t = 0: u1 — Scroll the global feed, `q(π=u1) = 1.0000`, with EU = -0.003, IG = +0.162, and neg-EFE = +0.158 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Scroll the global feed (matches highest-probability action: yes). Max |Δneg-EFE| = 2.22e-07; max |Δq(π)| = 3.06e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Scroll the global feed”) and observation `o0` (“Attention-grabbing noise”), the predicted next state is `p1 = (0.2135, 0.6393, 0.1473)`, the unnormalized update is `(0.1494, 0.1534, 0.0118)`, and the posterior is `q1 = (0.4749, 0.4876, 0.0375)`. PyMDP's committed `simulation.beliefs[1]` is `(0.4749, 0.4876, 0.0375)`, with maximum absolute error 3.92e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The person or tiny-network product cannot directly see whether content sits in stranger/broadcast context s0, ambiguous acquaintance context s1, or trusted-circle context s2; polished content blurs attention noise, useful information, and trusted signals across noisy observations o0/o1/o2, so relationship context must be inferred before choosing an audience or feed posture.

### Epistemic value

Sharing within the tiny circle is the IG-maximal action across most of the belief simplex (222 of 231 grid beliefs; one-hot IG 0.271 at s2 versus 0.190 for scrolling and 0.194 for broadcast), because trusted-circle outcomes separate close-friend context from acquaintance noise. Scrolling is only slightly more informative near the pure stranger corner (IG 0.160 versus 0.112 for tiny-circle sharing at s0; 9 of 231 grid beliefs IG-best) and is selected from stranger and ambiguous beliefs mainly for its pragmatic move toward useful information and acquaintance context. Broadcasting is never IG-optimal and is a deliberately dominated reach foil.

### Pragmatic value

C ranks decisive trusted signal o2 above useful information o1 above attention noise o0. Scrolling the global feed lifts stranger s0 into acquaintance s1 (0.64) and holds s1 while scattering a trusted circle; sharing within the tiny circle consolidates s1 into trusted s2 (0.42) and sustains s2 only partly because attention drift cools trust; broadcasting pushes context back toward stranger noise s0.

### Policy reading

Design intent: scroll the global feed while relationship context is stranger or ambiguous, share within the tiny circle once trusted context is believed, and return to scrolling when attention drift cools the trusted thread; broadcasting is a deliberately dominated reach-maximizing incumbent foil. Observed seed-0 rollout: actions [1,1,2,2,2,1,1,1,2,1,1,2], counts u1 scroll=7, u2 tiny-circle=5, u0 broadcast=0 (max share 0.583; mean chosen IG 0.205; preference gain 0.298). Across seeds 0-4 the u1/u2 counts are [7,5], [5,7], [5,7], [6,6], [3,9], all passing with max share at most 0.750; switches follow belief changes from noisy observations and cooling trust rather than fixed cycling.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Expand reach and broadcast = 0; u1 Scroll the global feed = 7; u2 Share within tiny circle = 5 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.618 |
| Max single-action share | 0.583 |
| Preference gain | +0.298 |
| Mean chosen expected utility (EU) | 0.036 |
| Mean chosen information gain (IG) | 0.205 |
| Mean chosen neg-EFE | 0.241 |
| Policy entropy (normalized mean) | 0.223 |
| Belief entropy, initial → final | 0.371 → 0.573 (reduction -0.202) |
| EFE recomputation max abs error | 2.50e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.298 > 0); EFE-consistency check met (max |Δneg-EFE| 2.50e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.583 (met) |
| Normalized action entropy | 0.000 | 0.618 |
| Preference gain (raw nats) | +0.708 | +0.298 |
| Mean chosen EU (raw nats) | 0.853 | 0.036 |
| Mean chosen IG | 0.257 | 0.205 |

Per-model analysis: [`evidence/active_inference/M41.json`](../../evidence/active_inference/M41.json). Recomputed from `evidence/models/M41/extracted.json`, `evidence/models/M41/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.512–0.631 (mean 0.599); preference gain +0.190–+1.490 (mean +0.577); max action share 0.500–0.750 (mean 0.600).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 7 / 5 | 2 | 0.618 | +0.298 | 0.583 | met |
| 1 | 0 / 5 / 7 | 2 | 0.618 | +0.540 | 0.583 | met |
| 2 | 0 / 5 / 7 | 2 | 0.618 | +0.365 | 0.583 | met |
| 3 | 0 / 6 / 6 | 2 | 0.631 | +0.190 | 0.500 | met |
| 4 | 0 / 3 / 9 | 2 | 0.512 | +1.490 | 0.750 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Expand reach and broadcast | u1 — Scroll the global feed | u2 — Share within tiny circle |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 145 (62.8%) | 86 (37.2%) |
| Best-IG grid points | 0 | 9 | 222 |
| Observed seed-0 action counts | 0 | 7 | 5 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.601); grid-optimal actions: u1 (Scroll the global feed), u2 (Share within tiny circle); observed seed-0 actions: u1 (Scroll the global feed), u2 (Share within tiny circle); unused in seed 0: u0 (Expand reach and broadcast); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.144 | 0.079 | -0.066 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.705 | 0.483 | -0.222 |
| Preference range `max C - min C` (raw nats) | 4.900 | 3.800 | -1.100 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

In 2027 a new wave of social products will be built around the handful of people who matter most, because relationship context and trust make content more valuable as AI-polished content becomes abundant.

### Request or prediction

The contributor predicts a new wave of social products for tiny networks of close friends and invites builders building for the five or fifteen people someone most wants to hear from to get in touch.

### Source excerpt

> As polished content becomes easier to produce, I expect people to place a greater premium on who chose to send them something, and why.

Source: [The rise of the tiny social network](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--24) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Social products have rewarded expanding reach, but sharing is moving toward a barbell between global entertainment feeds and a few close friends who know taste, history, and humor.
2. The same content means something different depending on the sender: a recommendation from a friend who knows your taste can settle plans in a way a stranger's post cannot.
3. As AI makes polished content abundant, people place a greater premium on who chose to send something and why, making trust, shared experience, and personal attention more valuable.
4. Products built around small trusted networks turn messages, inside jokes, and recommendations into decisions and meetups while keeping each person's network deliberately small.

### Bottleneck

Designing social products that capture the relationship context and trust of a deliberately small network and turn it into useful decisions, plans, and shared history, without reverting to reach-maximizing feeds.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A person, or a tiny-network product acting for them, deciding whether to broadcast for reach, consume the global feed, or share and act within a small trusted circle.
- **Preference (`C`):** C=(-1.8, 0.30, 2.0) ranks a decisive trusted signal (o2) above useful information (o1) and both above attention-grabbing noise (o0).
- **Dynamics (`B`):** B is barbell-shaped rather than a generic three-stage ladder. Broadcasting (u0) pulls any context toward stranger/broadcast s0 (0.82 from s0, 0.48 from s1, 0.54 from s2). Scrolling the global feed (u1) lifts stranger s0 into acquaintance s1 (0.64), holds s1 (0.64), and scatters a trusted circle s2 back toward stranger/acquaintance (0.30 to s0, 0.54 to s1, only 0.16 retained in s2). Sharing within the tiny circle (u2) mostly leaves stranger s0 noisy (0.78 stays s0), consolidates acquaintance s1 into trusted s2 (0.42, with 0.40 staying s1 and 0.18 to s0), and from trusted s2 sustains trust only partly (0.32 stays s2) because attention drift cools the thread back to stranger s0 (0.46) or acquaintance s1 (0.22).
- **Prior (`D`):** D=(0.68, 0.27, 0.05) places most mass on stranger and acquaintance contexts after fifteen years in which social products rewarded expanding reach, while leaving room for trusted-circle context that must be inferred from who sent something and why.
- **Key tradeoff:** Scrolling the global feed is EFE-optimal over stranger/ambiguous beliefs (135 of 231 grid beliefs) and is slightly more informative only at the pure stranger corner (IG 0.160 versus 0.112 for tiny-circle sharing at s0). Tiny-circle sharing is EFE-optimal over trusted beliefs (96 of 231) and IG-maximal across most of the simplex (222 of 231), but sharing from stranger s0 is mostly noise; broadcasting u0 is a deliberately dominated reach-maximizing incumbent foil.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Stranger or broadcast context | Content comes from a distant or unknown source or a global feed, with no relationship context and mainly competes for attention. |
| 1 | Ambiguous acquaintance context | Content comes from the sprawling middle of friends, acquaintances, and former coworkers whose taste and intent are not clearly known. |
| 2 | Trusted-circle context | Content comes from a few close friends who know the person's taste, history, and sense of humor, supplying trust and shared context. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Attention-grabbing noise | Polished content competes for attention or feels irrelevant, with low trust and no relational context. |
| 1 | Useful information | Content is informative, such as a recommendation or event listing, but does not carry enough relationship context to settle a decision. |
| 2 | Decisive trusted signal | A friend's recommendation, invitation, or inside joke settles plans or organizes a weekend because of who sent it. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Expand reach and broadcast | Optimize for more friends, followers, and views by sharing widely to a broad audience. |
| 1 | Scroll the global feed | Consume entertainment from creators you may never meet at the global-feed end of the barbell. |
| 2 | Share within tiny circle | Send and engage with content among the handful of close friends who matter most and know the person's taste and history. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `relationship_context_signal` | `trust` | Observation of whether a sender is a stranger, acquaintance, or close trusted friend with shared taste, history, and humor. |
| `content_abundance_signal` | `attention` | Observation of the volume of polished AI-generated content competing for attention in feeds. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `sharing_audience_choice` | `attention` | Three-level sharing or filtering choice (broadcast, global feed, tiny circle) that social product models can treat as an observation. |
| `trusted_circle_signal` | `trust` | Trusted-network membership and relationship context exposed to downstream recommendation and planning models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Social products built around small close networks attract sustained use, people place greater weight on who sent content, sharing shifts toward tiny circles, and shared recommendations or inside jokes turn into plans and decisions.
- **Failure signal:** Reach-driven global feeds remain dominant, tiny-network products fail to reach millions of users while keeping networks small, and sharing stays concentrated in broad audiences.
- **Observable metrics:**
  - share of shares sent to a small close-friend circle
  - retention and engagement of tiny-network social products
  - share of shared content that leads to a decision or meetup
  - response and acceptance rates for trusted-sender versus stranger content

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP formalizing the decision structure of the essay; it is not an empirical forecast or a test of whether tiny social networks succeed in 2027.
- The model compresses relationship strength, trust, and shared history into three hidden states and treats the tiny circle as fixed rather than forming dynamically across users.
- It abstracts away multi-user network effects, creator economics, moderation, and product design details.
- Matrix entries are explicit illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to social engagement data.
- Broadcasting for reach u0 is a deliberately dominated incumbent/post-era foil in this model and is never selected on seeds 0-4; the v3 remediation uses barbell feed/trust dynamics and keeps entries illustrative.
- On the seed-0 rollout normalized belief entropy rises from 0.37 to 0.57 because polished-content noise and cooling trust blur observations and the one-step policy does not plan information retention.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M41/extracted.json`](../../evidence/models/M41/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M41/simulation.json`](../../evidence/models/M41/simulation.json)
- Model evidence summary: [`evidence/models/M41/summary.json`](../../evidence/models/M41/summary.json)
- Active-inference analysis: [`evidence/active_inference/M41.json`](../../evidence/active_inference/M41.json)
- Worked two-step example: [`evidence/worked_examples/M41.json`](../../evidence/worked_examples/M41.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
