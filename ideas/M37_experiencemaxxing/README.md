<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M37 — Experiencemaxxing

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
| Code | `M37` |
| Number | 37 |
| GNN model name | Experience-Seeking Consumer Choice |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | Experiencemaxxing |
| Contributors | Alex Immerman |
| Contributor team | Growth |
| Source heading | Experiencemaxxing |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--20) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 37 (M37) — Experience-Seeking Consumer Choice: six-panel evidence figure](../../manuscript/figures/models/M37.png)

**Model 37 (M37) — Experience-Seeking Consumer Choice.** Six-panel evidence figure for the Big Idea “Experiencemaxxing” (Alex Immerman; What We Buy, Watch, and Play), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M37/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Shallow single-player state; s1 = Responsive solo experience; s2 = Shared immersive experience; o0 = Flat or utilitarian outcome; o1 = Engaging adaptive experience; o2 = Shared story worth remembering; u0 = Use efficient utility; u1 = Engage solo AI experience; u2 = Invite friends to co-create. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M37.png) · [vector PDF](../../manuscript/figures/models_pdf/M37.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M37/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M37/simulation.json`. Numbers (M37.1)–(M37.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M37

These equations instantiate the shared family definitions for **M37: Experience-Seeking Consumer Choice** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Shallow single-player state`; `s_1 = Responsive solo experience`; `s_2 = Shared immersive experience`; `o_0 = Flat or utilitarian outcome`; `o_1 = Engaging adaptive experience`; `o_2 = Shared story worth remembering`; `u_0 = Use efficient utility`; `u_1 = Engage solo AI experience`; `u_2 = Invite friends to co-create`

**M37.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Use efficient utility`, `Engage solo AI experience`, and `Invite friends to co-create`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.917755, 0.0646214, 0.017624)
\qquad \text{(M37.1)}
$$

**M37.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.76, 0.18, 0.06)
\qquad \text{(M37.2)}
$$

**M37.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-1.8, 0.35, 2.2)
\qquad \text{(M37.3)}
$$

**M37.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M37.4)}
$$

**M37.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.4, 0.35, 0.25)
\qquad \text{(M37.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Flat or utilitarian outcome” (index 0, C = -1.800); the prior is `D = (0.7600, 0.1800, 0.0600)` and the posterior after that observation is `q0 = (0.9178, 0.0646, 0.0176)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.773. Values are copied from [`evidence/worked_examples/M37.json`](../../evidence/worked_examples/M37.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Use efficient utility | (0.802, 0.149, 0.049) | (0.635, 0.270, 0.095) | -0.839 | +0.115 | -0.724 | 0.400 | 1.44e-05 | yes (max \|Δ\| = 6.18e-08) |
| **u1 — Engage solo AI experience** (selected) | (0.344, 0.570, 0.086) | (0.395, 0.435, 0.170) | -0.185 | +0.165 | -0.020 | 0.350 | 0.9802 | yes (max \|Δ\| = 1.06e-07) |
| u2 — Invite friends to co-create | (0.529, 0.372, 0.099) | (0.491, 0.358, 0.151) | -0.426 | +0.183 | -0.243 | 0.250 | 0.0198 | yes (max \|Δ\| = 6.04e-08) |

Highest policy probability at t = 0: u1 — Engage solo AI experience, `q(π=u1) = 0.9802`, with EU = -0.185, IG = +0.165, and neg-EFE = -0.020 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Engage solo AI experience (matches highest-probability action: yes). Max |Δneg-EFE| = 6.18e-08; max |Δq(π)| = 1.06e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Engage solo AI experience”) and observation `o0` (“Flat or utilitarian outcome”), the predicted next state is `p1 = (0.3436, 0.5702, 0.0862)`, the unnormalized update is `(0.2542, 0.1254, 0.0155)`, and the posterior is `q1 = (0.6433, 0.3174, 0.0393)`. PyMDP's committed `simulation.beliefs[1]` is `(0.6433, 0.3174, 0.0393)`, with maximum absolute error 3.69e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The consumer cannot observe whether the current session is shallow single-player or utilitarian s0, a responsive solo experience s1, or a genuinely shared immersive experience s2; engagement, adaptivity, and social presence arrive through noisy observations o0/o1/o2, and shared sessions can also return flat or ambiguous signals, so experience depth must be inferred before allocating the next block of attention.

### Epistemic value

Inviting friends is the IG-maximal action across most of the belief simplex (212 of 231 grid beliefs; one-hot IG 0.168 at s0 versus 0.166 for solo and 0.098 for utility, and 0.219 at s2 versus 0.130 for solo), because shared co-creation outcomes separate responsive from shared states. Solo engagement is never the grid IG-maximizer and is selected from shallow beliefs mainly for its pragmatic move toward responsive play, while utility u0 is IG-best on 19 grid beliefs but is never EFE-optimal and is a deliberately dominated foil.

### Pragmatic value

C ranks shared story o2 above adaptive solo o1 above flat or utilitarian o0. Solo engagement moves shallow s0 into responsive s1 (0.56), inviting friends converts responsive s1 into shared s2 (0.56), and efficient utility u0 keeps or pulls the session shallow; starting solo avoids wasting an invitation on a shallow session, then inviting friends targets the most preferred shared outcome.

### Policy reading

Design intent: probe with solo engagement while shallow s0 is plausible, invite friends once responsive or shared depth is believed, and return to solo after a flat signal or a shared-session lapse; utility u0 is a deliberately dominated incumbent foil. Observed seed-0 rollout: actions [1,1,2,2,2,1,2,1,2,1,2,2], counts u1 solo=5, u2 invite=7, u0 utility=0 (max share 0.583; mean chosen IG 0.190; preference gain 0.485). Across seeds 0-4 the u1/u2 counts are [5,7], [3,9], [5,7], [5,7], [4,8], all passing the thresholds with max share at most 0.750; the observed switches follow belief changes from observations rather than a fixed cycle.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Use efficient utility = 0; u1 Engage solo AI experience = 5; u2 Invite friends to co-create = 7 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.618 |
| Max single-action share | 0.583 |
| Preference gain | +0.485 |
| Mean chosen expected utility (EU) | 0.030 |
| Mean chosen information gain (IG) | 0.190 |
| Mean chosen neg-EFE | 0.220 |
| Policy entropy (normalized mean) | 0.377 |
| Belief entropy, initial → final | 0.298 → 0.880 (reduction -0.582) |
| EFE recomputation max abs error | 2.10e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.485 > 0); EFE-consistency check met (max |Δneg-EFE| 2.10e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +0.924 | +0.485 |
| Mean chosen EU (raw nats) | 1.273 | 0.030 |
| Mean chosen IG | 0.283 | 0.190 |

Per-model analysis: [`evidence/active_inference/M37.json`](../../evidence/active_inference/M37.json). Recomputed from `evidence/models/M37/extracted.json`, `evidence/models/M37/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.512–0.618 (mean 0.589); preference gain +0.356–+1.177 (mean +0.654); max action share 0.583–0.750 (mean 0.633).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 5 / 7 | 2 | 0.618 | +0.485 | 0.583 | met |
| 1 | 0 / 3 / 9 | 2 | 0.512 | +0.715 | 0.750 | met |
| 2 | 0 / 5 / 7 | 2 | 0.618 | +0.535 | 0.583 | met |
| 3 | 0 / 5 / 7 | 2 | 0.618 | +0.356 | 0.583 | met |
| 4 | 0 / 4 / 8 | 2 | 0.579 | +1.177 | 0.667 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Use efficient utility | u1 — Engage solo AI experience | u2 — Invite friends to co-create |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 68 (29.4%) | 163 (70.6%) |
| Best-IG grid points | 19 | 0 | 212 |
| Observed seed-0 action counts | 0 | 5 | 7 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.552); grid-optimal actions: u1 (Engage solo AI experience), u2 (Invite friends to co-create); observed seed-0 actions: u1 (Engage solo AI experience), u2 (Invite friends to co-create); unused in seed 0: u0 (Use efficient utility); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.205 | 0.121 | -0.084 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.727 | 0.458 | -0.270 |
| Preference range `max C - min C` (raw nats) | 4.500 | 4.000 | -0.500 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

After a phase in which AI was used mainly to maximize outcomes and efficiency, consumers in 2027 will demand AI products that deliver immersive, fun, social, and memorable experiences.

### Request or prediction

The contributor predicts that 2027 will produce a breakout consumer platform built around immersive, AI-generated experiences that people return to because they care what happens next, because their friends are there, and because it is fun.

### Source excerpt

> AI has been about outcomemaxxing. In 2027, consumers will demand experiencemaxxing.

Source: [Experiencemaxxing](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--20) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. AI capabilities such as better reasoning, memory, computer use, and faster image, voice, and video models make ambitious interactive consumer experiences feasible.
2. Games can generate worlds around players' choices while stories remember what happened last time and adapt as people participate.
3. Characters and friends can join the same experience and co-create or change it together, adding relationship context that single-player, single-medium products lacked.
4. People return because they care what happens next and because friends are present, turning immersive experiences into a breakout consumer platform.

### Bottleneck

Making experiences that are genuinely immersive and social rather than single-player and confined to one medium, so that consumers get fun, status, community, agency, and stories worth remembering instead of only efficiency.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A consumer choosing how to spend their next block of attention and participation among efficient utility work, solo AI experiences, and shared AI experiences.
- **Preference (`C`):** C=(-1.8, 0.35, 2.2) puts shared story worth remembering (o2) first, engaging adaptive experience (o1) second, and flat utilitarian outcome (o0) last.
- **Dynamics (`B`):** B is state-contingent rather than a generic ladder. Efficient utility (u0) mostly keeps s0 shallow (0.84) and drags responsive or shared sessions back toward shallow/solo use. Solo engagement (u1) lifts shallow s0 toward responsive s1 (0.56) and consolidates s1, but disengaging from a shared session can pull s2 back toward s1 (0.70). Inviting friends (u2) is premature from shallow s0 (0.56 stays shallow, 0.38 only partially responsive, and just 0.06 reaches shared), converts a responsive solo s1 session into shared s2 (0.56), and sustains shared s2 only partially (0.44) because group attention can lapse back to shallow s0 (0.32) or solo s1 (0.24).
- **Prior (`D`):** D=(0.76, 0.18, 0.06) puts most mass on shallow single-player utility use, matching the essay's observation that early AI entertainment was mostly single-player and single-medium, while leaving enough mass on responsive and shared states that experience depth must be inferred from noisy engagement signals.
- **Key tradeoff:** Solo engagement is the EFE-optimal entry move near shallow beliefs (59 of 231 grid beliefs), while inviting friends is EFE-optimal over responsive/shared beliefs (172 of 231) and is the IG-maximal action across most of the simplex (212 of 231; at pure s0 IG 0.168 versus 0.166 for solo and 0.098 for utility, and 0.219 versus 0.130 at s2). Solo is never an IG-grid maximizer; it is selected from shallow beliefs for pragmatic entry, and inviting from shallow s0 is premature because it mostly leaves the session shallow or only partially responsive. Efficient utility u0 is never EFE-optimal (0 of 231) and is a deliberately dominated incumbent outcomemaxxing foil retained for contrast.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Shallow single-player state | The experience is generic, single-player, single-medium, or absent, so it delivers little immersion or story worth remembering. |
| 1 | Responsive solo experience | An AI-generated experience adapts to the consumer's choices and remembers prior interactions, producing an engaging but still solo experience. |
| 2 | Shared immersive experience | Friends or characters are present in the experience and co-create or change it together, combining what happens next with community and relationship. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Flat or utilitarian outcome | The activity feels like an efficient utility task or forgettable output with low fun, agency, or emotional pull. |
| 1 | Engaging adaptive experience | The experience visibly responds to choices and memory, making the consumer care what happens next even though it remains mostly solo. |
| 2 | Shared story worth remembering | The experience is fun and socially shared, with friends present and a story or community worth returning to. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Use efficient utility | Spend the session on an outcome-maxxing or productivity task instead of an immersive experience. |
| 1 | Engage solo AI experience | Enter a single-player AI-generated game, story, or character interaction and iterate with it alone. |
| 2 | Invite friends to co-create | Bring friends into an AI-generated experience so they are present and can create and change it together. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `experience_engagement_signal` | `attention` | Observation of consumer engagement, return, and replay signals indicating whether an AI experience is immersive enough to keep attention. |
| `social_presence_signal` | `coordination` | Observation of whether friends are present and participating in the same experience or can be invited to co-create it. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `experience_mode_choice` | `attention` | Three-level consumer choice (utility task, solo experience, shared experience) that media and consumer-product models can treat as an observation. |
| `shared_experience_signal` | `coordination` | Signal that an experience is socially shared and co-created, useful to downstream social, community, and creator-platform models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Consumers shift time and spending from utility tasks and single-player novelty toward immersive AI experiences with memory and friends present, and return because they care what happens next and because their friends are there.
- **Failure signal:** Consumer AI remains dominated by efficiency use cases or single-player, single-medium novelty with high churn, and shared immersive experiences fail to attract sustained return visits.
- **Observable metrics:**
  - share of consumer AI time spent in immersive versus utility experiences
  - return rate and session frequency for AI-generated experiences
  - share of experience sessions that include friends or other participants
  - willingness to pay for immersive AI entertainment products

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP formalizing the decision structure of the essay; it is not an empirical forecast or a test of whether a breakout consumer platform appears in 2027.
- The model compresses fun, status, community, agency, healthier bodies, longer lives, and memorable stories into three hidden states and three observation classes.
- Inviting friends is treated as an action one consumer can take, ignoring network effects, platform design, and multi-user coordination complexity.
- Matrix entries are explicit illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to consumer engagement data.
- Efficient utility u0 is a deliberately dominated incumbent outcomemaxxing foil in this model and is never selected on seeds 0-4; the v3 remediation reports seed-0-4 robustness and keeps all entries illustrative rather than fitted.
- On the seed-0 rollout normalized belief entropy rises from 0.30 to 0.88 because shared and ambiguous observations plus the one-step horizon do not plan information retention; this diagnostic side effect of noisy observations is reported rather than hidden.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M37/extracted.json`](../../evidence/models/M37/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M37/simulation.json`](../../evidence/models/M37/simulation.json)
- Model evidence summary: [`evidence/models/M37/summary.json`](../../evidence/models/M37/summary.json)
- Active-inference analysis: [`evidence/active_inference/M37.json`](../../evidence/active_inference/M37.json)
- Worked two-step example: [`evidence/worked_examples/M37.json`](../../evidence/worked_examples/M37.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
