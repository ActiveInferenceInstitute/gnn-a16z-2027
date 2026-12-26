<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M37 — Experiencemaxxing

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

**Model 37 (M37) — Experience-Seeking Consumer Choice.** Six-panel evidence figure for the Big Idea “Experiencemaxxing” (Alex Immerman; What We Buy, Watch, and Play), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M37/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_depth(3: Shallow/utilitarian/Responsive solo/Shared immersive) × s_persistence(2: Stateless novelty/Persistent memory/world); o0–o5 = joint observations over o_experience(3: Flat/utilitarian/Engaging adaptive/Shared story worth remembering) × o_continuity(2: One-off/forgettable/Memorable/return-worthy); u0 = Use efficient utility; u1 = Engage solo AI experience; u2 = Invite friends to co-create. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M37.png) · [vector PDF](../../manuscript/figures/models_pdf/M37.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M37/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M37/simulation.json`. Numbers (M37.1)–(M37.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M37

These equations instantiate the shared family definitions for **M37: Experience-Seeking Consumer Choice** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_depth (Experience depth, 3 levels)`; `s_persistence (Memory persistence, 2 levels)`; `o_experience (Experience outcome, 3 levels)`; `o_continuity (Continuity signal, 2 levels)`; `u_0 = Use efficient utility`; `u_1 = Engage solo AI experience`; `u_2 = Invite friends to co-create`

**M37.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Use efficient utility`, `Engage solo AI experience`, and `Invite friends to co-create`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.348656, 0.433883, 0.104144, 0.0648007, 0.0398464, 0.00867028)
\qquad \text{(M37.1)}
$$

**M37.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.4752, 0.1848, 0.1656, 0.0644, 0.0792, 0.0308)
\qquad \text{(M37.2)}
$$

**M37.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.4, -0.4, -0.1, 1.9, 1.2, 3.2)
\qquad \text{(M37.3)}
$$

**M37.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M37.4)}
$$

**M37.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.52, 0.32, 0.16)
\qquad \text{(M37.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Flat/utilitarian × Memorable/return-worthy” (index 1, C = -0.400); the prior is `D = (0.4752, 0.1848, 0.1656, 0.0644, 0.0792, 0.0308)` and the posterior after that observation is `q0 = (0.3487, 0.4339, 0.1041, 0.0648, 0.0398, 0.0087)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.421. Values are copied from [`evidence/worked_examples/M37.json`](../../evidence/worked_examples/M37.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Use efficient utility | (0.530, 0.248, 0.117, 0.048, 0.040, 0.017) | (0.411, 0.149, 0.208, 0.116, 0.063, 0.053) | -0.600 | +0.213 | -0.387 | 0.520 | 3.27e-10 | yes (max \|Δ\| = 1.29e-09) |
| **u1 — Engage solo AI experience** (selected) | (0.098, 0.177, 0.211, 0.362, 0.058, 0.094) | (0.163, 0.139, 0.186, 0.289, 0.062, 0.160) | +0.671 | +0.327 | +0.999 | 0.320 | 0.8622 | yes (max \|Δ\| = 9.83e-08) |
| u2 — Invite friends to co-create | (0.135, 0.273, 0.133, 0.261, 0.070, 0.128) | (0.191, 0.155, 0.166, 0.248, 0.066, 0.175) | +0.574 | +0.354 | +0.927 | 0.160 | 0.1378 | yes (max \|Δ\| = 1.12e-07) |

Highest policy probability at t = 0: u1 — Engage solo AI experience, `q(π=u1) = 0.8622`, with EU = +0.671, IG = +0.327, and neg-EFE = +0.999 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Engage solo AI experience (matches highest-probability action: yes). Max |Δneg-EFE| = 1.12e-07; max |Δq(π)| = 8.97e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Engage solo AI experience”) and observation `o0` (“Flat/utilitarian × One-off/forgettable”), the predicted next state is `p1 = (0.0983, 0.1773, 0.2108, 0.3618, 0.0582, 0.0937)`, the unnormalized update is `(0.0592, 0.0437, 0.0455, 0.0093, 0.0054, 0.0002)`, and the posterior is `q1 = (0.3623, 0.2676, 0.2789, 0.0567, 0.0331, 0.0014)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3623, 0.2676, 0.2789, 0.0567, 0.0331, 0.0014)`, with maximum absolute error 6.08e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The consumer observes o_experience (flat/utilitarian, engaging adaptive, shared story worth remembering) and o_continuity (one-off/forgettable vs memorable/return-worthy) while hidden factors are s_depth (Shallow/utilitarian, Responsive solo, Shared immersive) and s_persistence (Stateless novelty vs Persistent memory/world). Novelty makes shallow sessions emit adaptive 0.24–0.32 while forgettable 0.44–0.86, bad solo sessions feel flat 0.30, and shared sessions still read adaptive 0.34/0.18, so depth and persistence must be inferred jointly.

### Epistemic value

Two modalities separate adaptive engagement from persistence: A_experience separates flat (0.70 shallow+stateless) from shared story (0.78 shared+persistent), while A_continuity separates forgettable (0.58–0.86 stateless) from memorable (0.56–0.94 persistent). Solo and invite actions spread predictions across depth and persistence; at prior D the one-step policy posterior is u2 invite 0.61 and u1 solo 0.39, with utility 0.00.

### Pragmatic value

Joint preference sums C_experience=(-1.5, 0.8, 2.1) and C_continuity=(-0.9, 1.1): shared story plus memorable is best (+3.2), adaptive plus memorable +1.9, and flat plus forgettable worst (-2.4). u1 lifts shallow into responsive and builds persistence; u2 converts responsive into shared co-creation and builds persistence but lapses; u0 drags toward shallow and stateless.

### Policy reading

Design intent: probe with solo engagement (u1) while shallow or stateless, invite friends (u2) once responsive depth is established, return to solo engagement when shared sessions lapse, and treat utility (u0) as the outcomemaxxing habit. On seed 0 the policy realizes action trace 121212221222 with observation trace 105351125303, counts u0=0, u1=4, u2=8 (max share 0.667, preference gain +1.187, mean chosen IG 0.362). All seeds 0–4 pass; implications break down if social presence overwhelms content quality or platform distribution drives retention.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Use efficient utility = 0; u1 Engage solo AI experience = 4; u2 Invite friends to co-create = 8 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.579 |
| Max single-action share | 0.667 |
| Preference gain | +1.187 |
| Mean chosen expected utility (EU) | 1.222 |
| Mean chosen information gain (IG) | 0.362 |
| Mean chosen neg-EFE | 1.584 |
| Policy entropy (normalized mean) | 0.207 |
| Belief entropy, initial → final | 0.732 → 0.761 (reduction -0.029) |
| EFE recomputation max abs error | 3.42e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.667 ≤ 0.8); preference-gain check met (PG +1.187 > 0); EFE-consistency check met (max |Δneg-EFE| 3.42e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +0.924 | +1.187 |
| Mean chosen EU (raw nats) | 1.273 | 1.222 |
| Mean chosen IG | 0.283 | 0.362 |

Per-model analysis: [`evidence/active_inference/M37.json`](../../evidence/active_inference/M37.json). Recomputed from `evidence/models/M37/extracted.json`, `evidence/models/M37/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.512–0.618 (mean 0.568); preference gain +0.987–+2.446 (mean +1.579); max action share 0.583–0.750 (mean 0.667).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 4 / 8 | 2 | 0.579 | +1.187 | 0.667 | met |
| 1 | 0 / 3 / 9 | 2 | 0.512 | +1.821 | 0.750 | met |
| 2 | 0 / 5 / 7 | 2 | 0.618 | +1.454 | 0.583 | met |
| 3 | 0 / 3 / 9 | 2 | 0.512 | +0.987 | 0.750 | met |
| 4 | 0 / 5 / 7 | 2 | 0.618 | +2.446 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Use efficient utility | u1 — Engage solo AI experience | u2 — Invite friends to co-create |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 79 (34.2%) | 152 (65.8%) |
| Best-IG grid points | 1 | 5 | 225 |
| Observed seed-0 action counts | 0 | 4 | 8 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.585); grid-optimal actions: u1 (Engage solo AI experience), u2 (Invite friends to co-create); observed seed-0 actions: u1 (Engage solo AI experience), u2 (Invite friends to co-create); unused in seed 0: u0 (Use efficient utility); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 2 of 3 actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.205 | 0.212 | +0.007 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.727 | 0.647 | -0.080 |
| Preference range `max C - min C` (raw nats) | 4.500 | 5.600 | +1.100 |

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

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** A consumer choosing how to spend their next block of attention and participation among efficient utility work, solo AI experiences, and shared AI experiences.
- **Preference (`C`, modality log-preferences):** C_experience=(-1.5, 0.8, 2.1) ranks shared story worth remembering above engaging adaptive experience above flat/utilitarian; C_continuity=(-0.9, 1.1) favors memorable/return-worthy over one-off. Jointly, shared story plus memorable is best (+3.2), flat plus forgettable worst (-2.4).
- **Dynamics (`B`, factor transitions):** B_depth[u, next, prev] rows next: u0 utility ((0.86,0.52,0.36),(0.10,0.38,0.46),(0.04,0.10,0.18)); u1 solo ((0.32,0.12,0.10),(0.56,0.64,0.54),(0.12,0.24,0.36)); u2 invite ((0.50,0.05,0.18),(0.42,0.23,0.54),(0.08,0.72,0.28)). B_persistence[u]: u0 ((0.86,0.52),(0.14,0.48)); u1 ((0.56,0.18),(0.44,0.82)); u2 ((0.44,0.24),(0.56,0.76)). Utility keeps shallow 0.86 and drags responsive/shared; solo lifts shallow→responsive 0.56, consolidates responsive 0.64, and sustains shared as responsive fallback 0.54; inviting friends converts responsive→shared 0.72 but is premature from shallow 0.50 and lapses shared sessions under repetition to responsive 0.54/shallow 0.18. Persistence builds under solo (0.44 stateless→persistent) and inviting (0.56), and erodes under utility (persistent→stateless 0.52).
- **Prior (`D`, factor priors):** D_depth=(0.66, 0.23, 0.11) and D_persistence=(0.72, 0.28) start mostly shallow single-player/utilitarian and stateless, reflecting early single-player, single-medium AI entertainment with some glimpses of responsive or shared experiences.
- **Habit (`E`, action prior):** E=(0.52, 0.32, 0.16) leans toward efficient utility use and solo AI experiences after the outcomemaxxing phase, with inviting friends least habitual.
- **Key tradeoff:** Efficient utility is habitual (E 0.52) and safe but keeps or drags sessions shallow (0.86; responsive→shallow 0.52) and erodes persistence (persistent→stateless 0.52). Solo engagement lifts shallow into responsive (0.56) and builds persistent memory (0.44) but can pull shared sessions back toward responsive solo (0.54); inviting friends converts responsive solo into shared co-creation (0.72) and builds persistence (0.56) but is premature from shallow (0.50) and lapses shared sessions under repetition (0.54 responsive, 0.18 shallow). Novelty sheen makes shallow sessions look adaptive (A_experience adaptive 0.24/0.32) and shared sessions still read adaptive (0.34/0.18), so depth and persistence must be inferred jointly.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_depth` | Experience depth | 3 | Shallow/utilitarian / Responsive solo / Shared immersive | Whether the session is shallow or utilitarian, a responsive solo AI experience that adapts and remembers, or a shared immersive experience co-created with friends. |
| 1 | `s_persistence` | Memory persistence | 2 | Stateless novelty / Persistent memory/world | Whether the experience is a stateless one-off gimmick or a persistent world with memory and continuity that brings the consumer back. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_experience` | Experience outcome | 3 | Flat/utilitarian / Engaging adaptive / Shared story worth remembering | Observed experience readout: flat or utilitarian, engaging and adaptive, or a shared story worth remembering; novelty can make shallow sessions look adaptive. |
| 1 | `o_continuity` | Continuity signal | 2 | One-off/forgettable / Memorable/return-worthy | Whether the session feels one-off and forgettable or memorable and worth returning to. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Outcome-maxxing utility habit | `action_lever` | Efficient utility work is safe and habitual but keeps sessions shallow and forgettable rather than alive. | Action u0; B_depth keeps shallow 0.86 and pulls responsive→shallow 0.52; B_persistence persistent→stateless 0.52. |
| Responsive solo experience | `state_mechanism` | An AI-generated experience adapts to consumer choices and remembers prior interactions, making the consumer care what happens next. | Action u1 and state s_depth=Responsive solo; B_depth shallow→responsive 0.56; B_persistence stateless→persistent 0.44. |
| Shared co-creation invite | `action_lever` | Friends are present and co-create or change the experience together, combining what happens next with community. | Action u2; B_depth responsive→shared 0.72; A_experience shared story 0.50/0.78 from shared states; A_continuity memorable 0.42/0.94. |
| Memory persistence layer | `instrument` | Better memory, reasoning, and computer use let stories remember prior interactions and worlds persist across sessions. | State factor s_persistence; B_persistence builds persistent under u1 (0.44) and u2 (0.56) and retains persistent 0.82/0.76. |
| Friends-present return loop | `feedback` | People return because their friends are there and because they care what happens next; repeated inviting without engagement lapses shared sessions. | B_depth u2 from shared returns to responsive 0.54 and shallow 0.18 with only 0.28 staying shared; A_continuity memorable 0.94 at shared+persistent. |
| Novelty sheen | `observation_signal` | Early AI entertainment gimmicks can appear engaging and adaptive even when the session remains shallow and stateless. | A_experience emits engaging-adaptive 0.24 (stateless) and 0.32 (persistent) from shallow states, while A_continuity stays forgettable 0.86/0.44. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Use efficient utility | Spend the session on an outcome-maxxing or productivity task instead of an immersive experience; efficient and habitual but keeps sessions shallow. |
| 1 | Engage solo AI experience | Enter a single-player AI-generated game, story, or character interaction and iterate with it alone. |
| 2 | Invite friends to co-create | Bring friends into an AI-generated experience so they are present and can create and change it together. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Alex Immerman’s claim that after a period of AI outcomemaxxing, consumers in 2027 will demand experiencemaxxing: fun, status, community, agency, healthier bodies, longer lives, and stories worth remembering. The essay describes early single-player, single-medium AI entertainment from products like Character.AI, ElevenLabs, and Suno, notes immersive experiences have been lacking, and highlights enabling capabilities—better reasoning, memory, computer use, faster image/voice/video models including real-time video, and capable affordable open-weight models—that let games generate worlds around choices, stories remember prior interactions and adapt, characters from a series join a game or live conversation, and friends co-create and change the experience. It predicts a breakout consumer platform where people return because they care what happens next, friends are there, and it is fun. The factored model represents a consumer choosing utility, solo AI experience, or inviting friends over experience depth and persistence, with outcome and continuity modalities; it abstracts away genres, pricing, platform distribution, network effects, moderation, and long-run habit formation.

### Modeling choices

- The decision maker is a consumer allocating attention across sessions because the essay shifts the consumer question from efficiency to experience depth and social presence.
- Two state factors separate experience depth (Shallow/utilitarian, Responsive solo, Shared immersive) from memory persistence (Stateless novelty vs Persistent memory/world), reflecting the essay’s emphasis on memory and continuity as enablers of caring what happens next.
- Two observation modalities separate experience outcome (flat, adaptive, shared story) from continuity (forgettable vs memorable/return-worthy), so novelty sheen and forgettable sessions are distinguishable.
- Three actions—efficient utility, solo AI experience, invite friends to co-create—map the essay’s contrast among outcomemaxxing, single-player AI entertainment, and friends-present shared experiences.
- C_experience=(-1.5, 0.8, 2.1) and C_continuity=(-0.9, 1.1) reward shared memorable stories and mildly penalize utility; D starts shallow and stateless; E leans 0.52/0.32/0.16 toward utility and solo; horizon 12 covers engagement cycles.

### Parameter rationale

- All entries are authored illustrative priors, not fitted engagement parameters. A_experience lets shallow states emit adaptive 0.24/0.32 via novelty while flat 0.70/0.56; shared+persistent emits shared story 0.78; A_continuity separates forgettable 0.58–0.86 (stateless) from memorable 0.56–0.94 (persistent).
- B_depth encodes utility drag (shallow stay 0.86; responsive→shallow 0.52), solo lift and fallback (shallow→responsive 0.56; shared→responsive 0.54), and invite conversion (responsive→shared 0.72) with premature shallow failure (0.50) and repeated-invite lapse (shared→responsive 0.54, shallow 0.18). B_persistence encodes persistence-building under solo (0.44) and inviting (0.56) retention 0.82/0.76, and erosion under utility (0.52).
- C_experience=(-1.5, 0.8, 2.1), C_continuity=(-0.9, 1.1), D_depth=(0.66, 0.23, 0.11), D_persistence=(0.72, 0.28), and E=(0.52, 0.32, 0.16) are authored priors for hedonic stakes, shallow/stateless start, and utility/solo habit.
- Horizon 12 and gamma 16 are interface conventions; the essay’s broad list of human goods is compressed into experience depth and persistence rather than modeled separately.

### Empirical anchors

- Session length, return frequency, and replay/continuation rates for AI experiences compared with utilitarian task sessions, measured from product telemetry.
- Share of sessions that include friends or other participants and repeat engagement after social features are introduced, testing conversion and lapse dynamics.
- Self-reported fun, agency, memorability, and parasocial attachment after adaptive multi-session experiences, correlated with return because the consumer cares what happens next.
- Willingness to pay or time spent across single-medium single-player novelty versus persistent, cross-medium, socially shared AI experiences.

### Rival explanations

- A content-and-production-quality account says breakout entertainment depends mainly on storytelling craft, IP, or production budgets; content quality and genres are abstracted.
- A novelty-cycle account says early AI entertainment churn is driven by shallow gimmicks and social features will not change retention unless core fun is high; the model separates shallow and responsive states but cannot fully separate novelty from adaptivity.
- A business-model and distribution account says platform bundling, pricing, device reach, or network effects determine winners; inviting friends is treated as an individual action without platform-level network effects.

### Policy reading

Contingent policies imply consumers should start with solo engagement while shallow or stateless, invite friends once responsive depth is established, return to solo engagement when shared sessions lapse, and treat utility as fallback. For builders this supports memory, adaptivity, and shared co-creation that convert responsiveness into persistent shared stories. Implications break down if social presence overwhelms content quality, if utility is satisfying enough, or if platform distribution drives retention.

### Revision conditions

- If telemetry shows inviting friends early works as well as after solo responsiveness is established, revise the premature-invite penalty and s_depth conversion sequence.
- If shared sessions rarely lapse into responsive solo play when repeatedly invited, weaken the u2 erosion transition from Shared immersive.
- If retention is driven mainly by one dimension such as community or story memory rather than a depth-plus-persistence hierarchy, re-factor the state space.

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

- This is an illustrative factored categorical POMDP (2 state factors, 2 observation modalities, 3 actions, 6 joint states and 6 joint observations), not an empirical forecast or test of a breakout consumer platform.
- The model compresses fun, status, community, agency, health, longevity, and memorable stories into experience depth and persistence, and treats inviting friends as an individual action ignoring network effects and platform design.
- All matrix entries are authored illustrative priors encoding novelty sheen, flat sessions, memory building, and shared-session lapses; they are not fitted to consumer engagement data.
- Efficient utility (u0) is a disfavored outcomemaxxing habit; utility is not treated as harmful, only less alive than experience, and solo engagement remains a fallback rather than being replaced by inviting friends.
- Seeds 0–4 are checked at horizon 12 and gamma 16; seed-0 traces are one illustrative draw; worked t=0/t=1 values are generated from the committed factorized matrices in evidence.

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
