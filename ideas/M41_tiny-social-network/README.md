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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.0293288, 0.970107, 0.000564015)
\qquad \text{(M41.1)}
$$

**M41.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.13, 0.86, 0.01)
\qquad \text{(M41.2)}
$$

**M41.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-1.9, 0.5, 2.4)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.42, 0.36, 0.22)
\qquad \text{(M41.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Attention-grabbing noise” (index 0, C = -1.900); the prior is `D = (0.1300, 0.8600, 0.0100)` and the posterior after that observation is `q0 = (0.0293, 0.9701, 0.0006)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.639. Values are copied from [`evidence/worked_examples/M41.json`](../../evidence/worked_examples/M41.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Expand reach and broadcast | (0.583, 0.337, 0.080) | (0.275, 0.583, 0.143) | +0.112 | +0.221 | +0.333 | 0.420 | 0.1757 | yes (max \|Δ\| = 3.77e-07) |
| **u1 — Scroll the global feed** (selected) | (0.617, 0.283, 0.099) | (0.247, 0.595, 0.158) | +0.208 | +0.231 | +0.439 | 0.360 | 0.8210 | yes (max \|Δ\| = 3.90e-07) |
| u2 — Share within tiny circle | (0.382, 0.529, 0.089) | (0.366, 0.493, 0.141) | -0.110 | +0.236 | +0.126 | 0.220 | 0.0034 | yes (max \|Δ\| = 3.96e-08) |

Highest policy probability at t = 0: u1 — Scroll the global feed, `q(π=u1) = 0.8210`, with EU = +0.208, IG = +0.231, and neg-EFE = +0.439 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Scroll the global feed (matches highest-probability action: yes). Max |Δneg-EFE| = 1.20e-07; max |Δq(π)| = 3.90e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Scroll the global feed”) and observation `o0` (“Attention-grabbing noise”), the predicted next state is `p1 = (0.6174, 0.2831, 0.0995)`, the unnormalized update is `(0.0741, 0.1699, 0.0030)`, and the posterior is `q1 = (0.3001, 0.6879, 0.0121)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3001, 0.6879, 0.0121)`, with maximum absolute error 4.21e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The person or tiny-network product cannot directly see whether content sits in stranger/broadcast context s0, ambiguous acquaintance context s1, or trusted-circle context s2; polished content blurs attention noise o0, useful stranger information o1, and decisive trusted signals o2, so relationship context must be inferred before choosing an audience or feed posture.

### Epistemic value

Information gain comes from actions whose outcomes separate relationship contexts: broadcasting and scrolling reveal whether the current context is broad stranger/broadcast or sticky ambiguous acquaintance through informative o1 versus noisy o0 readouts, while tiny-circle sharing reveals whether shared history actually exists because trust either surfaces a decisive o2 signal or falls back to ambiguous noise.

### Pragmatic value

C=(-1.9, 0.5, 2.4) ranks decisive trusted signal o2 above useful information o1 above attention noise o0. Broadcasting and scrolling can move the noisy acquaintance middle s1 into stranger/broadcast context that yields useful information, and tiny-circle sharing is the route to and sustainer of decisive trusted signals from s2, while broadcasting and scrolling erode trusted context.

### Policy reading

Design intent: broadcast from stranger/broadcast context to hold useful reach, scroll the global feed to pull ambiguous middle acquaintances back toward informative global context, and share within the tiny circle only once trusted context is believed, returning to global or broadcast moves when attention drift cools trust. Observed seed-0 illustrative rollout: actions [1,1,0,0,2,1,1,1,1,0,0,0] with counts u0/broadcast=5, u1/scroll=6, u2/tiny-circle=1 (max single-action share 0.500, preference gain 0.097), switching across all three postures as noisy o0/o1 signals and false o2 readouts move belief between contexts.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Expand reach and broadcast = 5; u1 Scroll the global feed = 6; u2 Share within tiny circle = 1 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.836 |
| Max single-action share | 0.500 |
| Preference gain | +0.097 |
| Mean chosen expected utility (EU) | 0.212 |
| Mean chosen information gain (IG) | 0.232 |
| Mean chosen neg-EFE | 0.443 |
| Policy entropy (normalized mean) | 0.665 |
| Belief entropy, initial → final | 0.125 → 0.467 (reduction -0.343) |
| EFE recomputation max abs error | 1.31e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +0.097 > 0); EFE-consistency check met (max |Δneg-EFE| 1.31e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.500 (met) |
| Normalized action entropy | 0.000 | 0.836 |
| Preference gain (raw nats) | +0.708 | +0.097 |
| Mean chosen EU (raw nats) | 0.853 | 0.212 |
| Mean chosen IG | 0.257 | 0.232 |

Per-model analysis: [`evidence/active_inference/M41.json`](../../evidence/active_inference/M41.json). Recomputed from `evidence/models/M41/extracted.json`, `evidence/models/M41/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.808–0.981 (mean 0.888); preference gain +0.097–+1.055 (mean +0.647); max action share 0.417–0.583 (mean 0.483).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 5 / 6 / 1 | 3 | 0.836 | +0.097 | 0.500 | met |
| 1 | 4 / 5 / 3 | 3 | 0.981 | +0.814 | 0.417 | met |
| 2 | 7 / 4 / 1 | 3 | 0.808 | +0.497 | 0.583 | met |
| 3 | 5 / 3 / 4 | 3 | 0.981 | +1.055 | 0.417 | met |
| 4 | 1 / 5 / 6 | 3 | 0.836 | +0.772 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Expand reach and broadcast | u1 — Scroll the global feed | u2 — Share within tiny circle |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 29 (12.6%) | 37 (16.0%) | 165 (71.4%) |
| Best-IG grid points | 0 | 36 | 195 |
| Observed seed-0 action counts | 5 | 6 | 1 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.723); grid-optimal actions: u0 (Expand reach and broadcast), u1 (Scroll the global feed), u2 (Share within tiny circle); observed seed-0 actions: u0 (Expand reach and broadcast), u1 (Scroll the global feed), u2 (Share within tiny circle); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.144 | 0.023 | -0.122 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.705 | 0.491 | -0.214 |
| Preference range `max C - min C` (raw nats) | 4.900 | 4.300 | -0.600 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Recorded criteria were not met under 2 of 7 seed-0 one-factor perturbations:

- `a_mix_uniform_0.2`: lost `preference_gain` (action counts `5 / 5 / 2`, distinct actions 3, max share 0.417, preference gain -0.139).
- `d_mix_uniform_0.3`: lost `preference_gain` (action counts `5 / 6 / 1`, distinct actions 3, max share 0.500, preference gain -0.247).

The other 5 perturbation(s) preserved the recorded criteria. This is a selected one-factor fragility screen, not a global sensitivity analysis or posterior predictive check; see [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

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
- **Decision maker:** A person, or a tiny-network social product acting for them, deciding whether to broadcast for reach, scroll the global feed, or share within a small trusted circle while the relationship context behind content is hidden.
- **Preference (`C`):** C=(-1.9, 0.5, 2.4) ranks a decisive trusted signal (o2) above useful information (o1) and both above attention-grabbing noise (o0), reflecting the essay's claim that relationship context makes content more valuable as polished content becomes abundant.
- **Dynamics (`B`):** B is barbell-shaped and state-contingent. Broadcasting (u0) consolidates stranger/broadcast s0 from s0 (0.68), converts ambiguous acquaintances s1 back into broad audience s0 (0.58, s1 0.34, s2 0.08), and breaches trusted intimacy from s2 (s0 0.44, s1 0.42, s2 0.14). Scrolling the global feed (u1) keeps global s0 from s0 (0.54, s1 0.38), draws the ambiguous middle s1 back toward stranger/broadcast s0 (0.62, s1 0.28), and neglects close ties from s2 (s1 0.56, s0 0.24, s2 0.20). Sharing within the tiny circle (u2) is mostly ignored from strangers s0 (0.78 stay s0, s1 0.17, s2 0.05), mostly stays awkward middle with rare deepening from s1 (s0 0.37, s1 0.54, s2 0.09), and sustains trusted context from s2 (0.52) with attention drift to s1 (0.36) and s0 (0.12).
- **Prior (`D`):** D=(0.13, 0.86, 0.01) concentrates on the sprawling ambiguous acquaintance middle, reflecting the essay's observation that fifteen years of reach rewards left people with wide acquaintance networks while trusted-circle context is rare and must be inferred from who sends something and why.
- **Key tradeoff:** The lure of broad reach and global-feed information versus the relational context that makes a friend's signal decisive; broadcast and scrolling are useful or natural in global context and can escape the noisy acquaintance middle, but only tiny-circle sharing sustains trust once it exists, while tiny-circle sharing is cold and ignored from stranger context and hard to grow from mere acquaintances.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Stranger or broadcast context | Content comes from distant strangers, creators one may never meet, or a broadcast audience; relational context is absent, though a stranger's recommendation can still be useful information. |
| 1 | Ambiguous acquaintance context | Content comes from the sprawling middle of friends, acquaintances, and former coworkers whose taste, intent, and shared history are unclear; polished content competes for attention without settling decisions. |
| 2 | Trusted-circle context | Content comes from a few close friends who know the person's taste, history, and sense of humor, so the sender supplies context that content alone cannot and messages can settle plans or organize a weekend. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Attention-grabbing noise | Polished content or ambient feed material competes for attention or feels irrelevant, with low trust and no relational context. |
| 1 | Useful information | Content is informative, such as a stranger's recommendation or an event listing, but carries too little relationship context to settle a decision. |
| 2 | Decisive trusted signal | A close friend's recommendation, invitation, or inside joke settles plans or organizes a weekend because of who sent it and why. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Expand reach and broadcast | Optimize for more friends, followers, and views by sharing widely to a broad audience; consolidates stranger/broadcast context and thins ambiguous middle ties. |
| 1 | Scroll the global feed | Consume entertainment and information from creators you may never meet at the global-feed end of the barbell; keeps global context and pulls the ambiguous middle back toward broadcast. |
| 2 | Share within tiny circle | Send and engage with content among the handful of close friends who matter most; cold and ignored from strangers, deepens shared history from acquaintances, and sustains trust when the circle is already established. |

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
- It abstracts away multi-user network effects, creator economics, moderation, and product design details, including Fisherian/strong-tie network theory beyond the essay's own barbell framing.
- Matrix entries are explicit illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to social engagement data.
- The v4 redesign makes the acquaintance middle the noisy prior state, gives global/broadcast context a real useful-information payoff, and makes tiny-circle sharing low-yield from strangers; all entries remain illustrative and seeded rollout diagnostics are not empirical measurements.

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
