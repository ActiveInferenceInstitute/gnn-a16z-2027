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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.878589, 0.117309, 0.00410172)
\qquad \text{(M37.1)}
$$

**M37.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.68, 0.22, 0.1)
\qquad \text{(M37.2)}
$$

**M37.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-1.4, 1, 2.2)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.54, 0.31, 0.15)
\qquad \text{(M37.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Flat or utilitarian outcome” (index 0, C = -1.400); the prior is `D = (0.6800, 0.2200, 0.1000)` and the posterior after that observation is `q0 = (0.8786, 0.1173, 0.0041)` (`simulation.beliefs[0]`). Prior-predictive expected preference = 0.019. Values are copied from [`evidence/worked_examples/M37.json`](../../evidence/worked_examples/M37.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Use efficient utility | (0.818, 0.134, 0.048) | (0.551, 0.326, 0.123) | -0.175 | +0.091 | -0.084 | 0.540 | 3.23e-05 | yes (max \|Δ\| = 7.68e-08) |
| **u1 — Engage solo AI experience** (selected) | (0.296, 0.572, 0.133) | (0.338, 0.474, 0.188) | +0.416 | +0.173 | +0.589 | 0.310 | 0.8836 | yes (max \|Δ\| = 3.62e-08) |
| u2 — Invite friends to co-create | (0.446, 0.398, 0.156) | (0.388, 0.415, 0.197) | +0.306 | +0.201 | +0.507 | 0.150 | 0.1164 | yes (max \|Δ\| = 3.98e-08) |

Highest policy probability at t = 0: u1 — Engage solo AI experience, `q(π=u1) = 0.8836`, with EU = +0.416, IG = +0.173, and neg-EFE = +0.589 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Engage solo AI experience (matches highest-probability action: yes). Max |Δneg-EFE| = 7.68e-08; max |Δq(π)| = 3.62e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Engage solo AI experience”) and observation `o0` (“Flat or utilitarian outcome”), the predicted next state is `p1 = (0.2956, 0.5717, 0.1326)`, the unnormalized update is `(0.1863, 0.1487, 0.0027)`, and the posterior is `q1 = (0.5518, 0.4404, 0.0079)`. PyMDP's committed `simulation.beliefs[1]` is `(0.5518, 0.4404, 0.0079)`, with maximum absolute error 1.16e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The consumer cannot observe whether the current session is shallow single-player or utilitarian (s0), a responsive solo experience (s1), or a genuinely shared immersive experience (s2). Novelty sheen makes shallow sessions emit engaging-adaptive readouts (o1 0.28 from s0), bad solo sessions feel flat (o0 0.26 from s1), and shared sessions still read as adaptive solo play (o1 0.28 from s2) though rarely flat (o0 0.02), so experience depth must be inferred before allocating the next block of attention.

### Epistemic value

Inviting friends (u2) spreads predicted outcomes most across the states the likelihood distinguishes. Over the 231-point grid at gamma 16, policy argmax splits u0 0, u1 98, u2 133; mean IG is 0.162 for u0, 0.202 for u1, 0.243 for u2; IG-maximal counts are u0 0, u1 31, u2 200. At the prior D the policy posterior is (0.000, 0.527, 0.473).

### Pragmatic value

C=(-1.4, 1.0, 2.2) ranks shared story o2 above adaptive solo o1 above flat/utilitarian o0. Solo engagement (u1) lifts shallow s0 into responsive s1 (0.56) and sustains a responsive solo experience from s2 when friends lapse (0.34 s2, 0.56 s1); inviting friends (u2) converts responsive solo s1 into shared co-creation (0.72 s2) but stalls from s0 and lapses under repetition; utility (u0) keeps or pulls sessions shallow.

### Policy reading

Design intent: probe with solo engagement (u1) while shallow s0 is plausible, invite friends (u2) once responsive solo depth is believed, return to solo engagement (u1) when a shared session lapses toward solo or needs re-entry, and treat utility (u0) as the outcome-maxxing incumbent habit (never policy-argmax on the 231-point grid; policy argmax: u1 98, u2 133, u0 0). On seed 0 the realized action sequence is [1,2,1,2,1,2,2,2,1,2,2,2], counts u0=0, u1=4, u2=8 (max share 0.667, preference gain +0.281, mean chosen IG 0.249, observation trace 002120102101), with switches following noisy flat, adaptive, and shared-story readouts.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Use efficient utility = 0; u1 Engage solo AI experience = 4; u2 Invite friends to co-create = 8 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.579 |
| Max single-action share | 0.667 |
| Preference gain | +0.281 |
| Mean chosen expected utility (EU) | 0.860 |
| Mean chosen information gain (IG) | 0.249 |
| Mean chosen neg-EFE | 1.109 |
| Policy entropy (normalized mean) | 0.126 |
| Belief entropy, initial → final | 0.353 → 0.915 (reduction -0.562) |
| EFE recomputation max abs error | 1.52e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.667 ≤ 0.8); preference-gain check met (PG +0.281 > 0); EFE-consistency check met (max |Δneg-EFE| 1.52e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.667 (met) |
| Normalized action entropy | 0.000 | 0.579 |
| Preference gain (raw nats) | +0.924 | +0.281 |
| Mean chosen EU (raw nats) | 1.273 | 0.860 |
| Mean chosen IG | 0.283 | 0.249 |

Per-model analysis: [`evidence/active_inference/M37.json`](../../evidence/active_inference/M37.json). Recomputed from `evidence/models/M37/extracted.json`, `evidence/models/M37/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.512–0.631 (mean 0.586); preference gain +0.281–+1.581 (mean +0.881); max action share 0.500–0.750 (mean 0.617).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 4 / 8 | 2 | 0.579 | +0.281 | 0.667 | met |
| 1 | 0 / 3 / 9 | 2 | 0.512 | +1.181 | 0.750 | met |
| 2 | 0 / 6 / 6 | 2 | 0.631 | +0.681 | 0.500 | met |
| 3 | 0 / 4 / 8 | 2 | 0.579 | +0.681 | 0.667 | met |
| 4 | 0 / 6 / 6 | 2 | 0.631 | +1.581 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Use efficient utility | u1 — Engage solo AI experience | u2 — Invite friends to co-create |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 98 (42.4%) | 133 (57.6%) |
| Best-IG grid points | 0 | 31 | 200 |
| Observed seed-0 action counts | 0 | 4 | 8 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.620); grid-optimal actions: u1 (Engage solo AI experience), u2 (Invite friends to co-create); observed seed-0 actions: u1 (Engage solo AI experience), u2 (Invite friends to co-create); unused in seed 0: u0 (Use efficient utility); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.205 | 0.078 | -0.127 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.727 | 0.628 | -0.099 |
| Preference range `max C - min C` (raw nats) | 4.500 | 3.600 | -0.900 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Recorded criteria were not met under 1 of 7 seed-0 one-factor perturbations:

- `a_mix_uniform_0.2`: lost `preference_gain` (action counts `0 / 4 / 8`, distinct actions 2, max share 0.667, preference gain -0.035).

The other 6 perturbation(s) preserved the recorded criteria. This is a selected one-factor fragility screen, not a global sensitivity analysis or posterior predictive check; see [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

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
- **Preference (`C`):** C=(-1.4, 1.0, 2.2) puts shared story worth remembering (o2) first, engaging adaptive experience (o1) second, and flat utilitarian outcome (o0) last: o0 < o1 < o2. The moderate penalty on o0 reflects that utility work is not harmful, just less alive than experience.
- **Dynamics (`B`):** B is state-contingent and cyclic rather than a generic ladder. Efficient utility (u0) mostly keeps s0 shallow (0.86) and drags responsive or shared sessions back toward shallow/utilitarian use (0.52 s0 from s1; 0.36 s0, 0.46 s1 from s2). Solo engagement (u1) lifts shallow s0 toward responsive s1 (0.56 to s1, 0.12 to s2), consolidates s1 (0.66 s1, 0.22 s2), and sustains a shared session as a responsive solo fallback when friends lapse (0.56 s1, 0.34 s2, 0.10 s0 from s2). Inviting friends (u2) is premature from shallow s0 (0.50 s0, 0.42 s1, 0.08 s2), converts responsive solo s1 into shared s2 (0.72 to s2, 0.23 s1, 0.05 s0), and repeated inviting without solo engagement lapses shared sessions (0.56 s1, 0.24 s2, 0.20 s0 from s2).
- **Prior (`D`):** D=(0.68, 0.22, 0.10) starts mostly shallow single-player/utilitarian with meaningful uncertainty, reflecting the essay's early single-player single-medium AI entertainment and the possibility that some sessions already adapt or include friends.
- **Key tradeoff:** Efficient utility is habitual (E[u0]=0.54) and safe but keeps or drags sessions shallow; solo engagement is the entry move from shallow beliefs and the fallback that keeps a session responsive after friends lapse; inviting friends is the conversion move from responsive solo to shared co-creation, but is premature from shallow s0 and lapses under repeated inviting without solo engagement. The consumer must infer whether a session is shallow, responsive solo, or genuinely shared before allocating attention; u0 is a deliberately disfavored incumbent habit (never policy-argmax on the 231-point grid; policy argmax: u1 98, u2 133, u0 0).
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Shallow single-player state | The experience is generic, single-player, single-medium, or absent, so it delivers little immersion or story worth remembering; novelty sheen can make it look responsive. |
| 1 | Responsive solo experience | An AI-generated experience adapts to the consumer's choices and remembers prior interactions, producing an engaging but still solo experience. |
| 2 | Shared immersive experience | Friends or characters are present in the experience and co-create or change it together, combining what happens next with community and relationship. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Flat or utilitarian outcome | The activity feels like an efficient utility task or forgettable output with low fun, agency, or emotional pull; a bad solo session can also feel flat (A[o0\|s1]=0.26) though a shared session rarely does (A[o0\|s2]=0.02). |
| 1 | Engaging adaptive experience | The experience visibly responds to choices and memory, making the consumer care what happens next even though it remains mostly solo; shallow novelty can imitate this (A[o1\|s0]=0.28) and shared sessions can still read this way (A[o1\|s2]=0.28). |
| 2 | Shared story worth remembering | The experience is fun and socially shared, with friends present and a story or community worth returning to. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Use efficient utility | Spend the session on an outcome-maxxing or productivity task instead of an immersive experience; keeps or drags sessions shallow. |
| 1 | Engage solo AI experience | Enter a single-player AI-generated game, story, or character interaction and iterate with it alone; lifts shallow sessions into responsive solo play and can sustain a responsive solo experience when friends lapse. |
| 2 | Invite friends to co-create | Bring friends into an AI-generated experience so they are present and can create and change it together; converts responsive solo play into shared co-creation, but is premature from shallow sessions and lapses under repeated inviting without engagement. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Alex Immerman's claim that after a period of AI outcomemaxxing, consumers in 2027 will demand experiencemaxxing: fun, status, community, agency, healthier bodies, longer lives, and stories worth remembering. The essay points to early single-player, single-medium AI entertainment from products like Character.AI, ElevenLabs, and Suno, notes that immersive experiences have been lacking, and highlights enabling capabilities—better reasoning, memory, computer use, faster image/voice/video models including real-time video, and capable affordable open-weight models—that let games generate worlds around choices, stories remember prior interactions and adapt, characters from a series join a game or live conversation, and friends co-create and change the experience. It predicts a breakout consumer platform built around immersive AI-generated experiences where people return because they care what happens next, their friends are present, and it is fun. The model compresses a consumer's session allocation among utility work, a solo AI experience, and inviting friends to co-create over shallow, responsive-solo, and shared-immersive states; it abstracts away genres, pricing, platform distribution, network effects, moderation, and long-run habit formation.

### Modeling choices

- The decision maker is a consumer allocating attention across a session because the essay shifts the consumer question from efficiency to experience depth and social presence.
- The three hidden states track experience depth (shallow single-player/utilitarian, responsive solo, shared immersive) because the essay's progression is from generic utility to adaptive memory-driven experiences to shared co-creation.
- The three observations separate flat/utilitarian outcomes, engaging adaptive experiences, and shared stories worth remembering, with novelty mimicking adaptivity and bad solo sessions feeling flat.
- The three actions are use efficient utility, engage a solo AI experience, and invite friends to co-create, matching the essay's contrast between outcomemaxxing, single-player AI entertainment, and friends-present shared experiences.
- C values shared stories most and flat utility least while keeping utility only mildly negative, reflecting that utility is safe but less alive; D starts mostly shallow with some early glimpses; E leans toward utility and solo habits; horizon 12 covers engagement and social-conversion cycles.

### Parameter rationale

- The A entries are authored illustrative priors: shallow sessions look adaptive through novelty at 0.28, bad solo sessions feel flat at 0.26, shared sessions read as shared story at 0.70 but still as adaptive solo play at 0.28 and rarely flat at 0.02. These encode the essay's subjective experience ambiguity and are not fitted engagement parameters.
- The B entries are authored illustrative priors: utility keeps or drags sessions shallow (0.86 s0; 0.52 s1 to s0), solo engagement lifts shallow sessions (0.56 to s1) and sustains shared sessions as a responsive solo fallback (0.56 s1, 0.34 s2 from s2), inviting friends converts responsive solo strongly into shared co-creation (0.72 to s2 from s1, 0.23 s1, 0.05 s0), is premature from s0 (0.50 s0), and lapses when repeated without solo engagement (0.56 s1 from s2). These are hand-authored mechanism priors, not measured behavioral transition rates.
- C=(-1.4, 1.0, 2.2), D=(0.68, 0.22, 0.10), and E=(0.54, 0.31, 0.15) are authored priors reflecting hedonic stakes, the shallow baseline of early single-player use, and the utility/solo habit; they are illustrative, not estimated from consumer panels.
- The horizon of 12 and gamma of 16 are POMDP interface conventions; the essay's broad list of human goods is compressed into a single experience-depth ordering rather than modeled separately.

### Empirical anchors

- Session length, return frequency, and replay/continuation rates for AI experiences compared with utilitarian task sessions, measured from product telemetry.
- Share of sessions that include friends or other participants and repeat engagement after social features are introduced, which could test the conversion and lapse dynamics.
- Self-reported fun, agency, memorability, and parasocial attachment after adaptive multi-session experiences, correlated with whether users return because they care what happens next.
- Willingness to pay or time spent across single-medium, single-player novelty versus persistent, cross-medium, socially shared AI experiences.

### Rival explanations

- A content-and-production-quality account says breakout entertainment depends mainly on storytelling craft, IP, or production budgets rather than interactive memory or social presence; the model abstracts away content quality and genres.
- A novelty-cycle account says early AI entertainment churn is driven by shallow gimmicks and that social features will not change retention unless core fun is high; the model separates shallow and responsive solo states but cannot fully separate novelty from genuine adaptivity.
- A business-model and distribution account says platform bundling, pricing, device reach, or network effects determine which consumer products win; the model treats inviting friends as an individual action and ignores platform-level network effects and distribution.

### Policy reading

The model's contingent policy implies that a consumer should start with solo engagement while a session is shallow, invite friends once responsive solo depth is established, return to solo engagement when a shared session lapses, and treat efficient utility as a fallback rather than the goal. For builders, it suggests investing in memory, adaptivity, and shared co-creation features that convert solo responsiveness into shared stories. These implications depend on the authored conversion and lapse rates; they break down if social presence overwhelms content quality, if utility use is fully satisfying for many users, or if platform distribution rather than experience design drives retention.

### Revision conditions

- If telemetry shows that inviting friends early works as well as after solo responsiveness is established, the premature-invite penalty and s1 conversion sequence should be revised.
- If shared sessions rarely lapse into solo play when repeatedly invited, the erosion transition from s2 under u2 should be weakened.
- If hedonic value and retention are driven mainly by a single dimension such as community or story memory rather than a three-level depth hierarchy, the three states should be expanded or re-factored.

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
- The model compresses fun, status, community, agency, healthier bodies, longer lives, and memorable stories into three hidden states and three observation classes, and treats inviting friends as an action one consumer can take, ignoring network effects, platform design, and multi-user coordination complexity.
- Matrix entries are explicit illustrative priors chosen to encode the essay's qualitative mechanism; they are not estimates fitted to consumer engagement data. Novelty-sheen false adaptivity (A[o1|s0]=0.28), flat solo sessions (A[o0|s1]=0.26), and shared sessions still reading as adaptive solo play (A[o1|s2]=0.28) are illustrative confusions.
- Efficient utility (u0) is a deliberately disfavored incumbent outcomemaxxing habit in this illustrative model and is never policy-argmax on the 231-point grid; seeds 0-4 pass thresholds at horizon 12 and gamma 16.
- The model does not represent pricing, platform catalogs, or long-run habit formation; t=0/t=1 worked values are generated from the committed matrices under evidence/worked_examples/M37.json and the manuscript table.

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
