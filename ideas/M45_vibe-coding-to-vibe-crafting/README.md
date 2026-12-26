<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M45 — We move from vibe-coding to vibe-crafting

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
| Code | `M45` |
| Number | 45 |
| GNN model name | Taste-Details Craft Loop |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | We move from vibe-coding to vibe-crafting |
| Contributors | Robert Hackett |
| Contributor team | Frontier |
| Source heading | We move from vibe-coding to vibe-crafting |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--28) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 45 (M45) — Taste-Details Craft Loop: six-panel evidence figure](../../manuscript/figures/models/M45.png)

**Model 45 (M45) — Taste-Details Craft Loop.** Six-panel evidence figure for the Big Idea “We move from vibe-coding to vibe-crafting” (Robert Hackett; What We Buy, Watch, and Play), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M45/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Default AI output; s1 = Details in progress; s2 = Crafted work; o0 = Slop signal; o1 = Iteration signal; o2 = Finished craft signal; u0 = Accept and ship current draft; u1 = Push model out of default; u2 = Carve and finish details. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M45.png) · [vector PDF](../../manuscript/figures/models_pdf/M45.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M45/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M45/simulation.json`. Numbers (M45.1)–(M45.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M45

These equations instantiate the shared family definitions for **M45: Taste-Details Craft Loop** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Default AI output`; `s_1 = Details in progress`; `s_2 = Crafted work`; `o_0 = Slop signal`; `o_1 = Iteration signal`; `o_2 = Finished craft signal`; `u_0 = Accept and ship current draft`; `u_1 = Push model out of default`; `u_2 = Carve and finish details`

**M45.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Accept and ship current draft`, `Push model out of default`, and `Carve and finish details`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.513002, 0.43026, 0.0567376)
\qquad \text{(M45.1)}
$$

**M45.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.62, 0.26, 0.12)
\qquad \text{(M45.2)}
$$

**M45.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.15, 0.3, 2.55)
\qquad \text{(M45.3)}
$$

**M45.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M45.4)}
$$

**M45.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.48, 0.3, 0.22)
\qquad \text{(M45.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Iteration signal” (index 1, C = +0.300); the prior is `D = (0.6200, 0.2600, 0.1200)` and the posterior after that observation is `q0 = (0.5130, 0.4303, 0.0567)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.251. Values are copied from [`evidence/worked_examples/M45.json`](../../evidence/worked_examples/M45.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Accept and ship current draft | (0.599, 0.251, 0.150) | (0.421, 0.332, 0.247) | -0.174 | +0.188 | +0.014 | 0.480 | 6.52e-05 | yes (max \|Δ\| = 1.16e-07) |
| u1 — Push model out of default | (0.339, 0.492, 0.169) | (0.318, 0.397, 0.284) | +0.160 | +0.189 | +0.348 | 0.300 | 0.0086 | yes (max \|Δ\| = 2.95e-08) |
| **u2 — Carve and finish details** (selected) | (0.380, 0.285, 0.335) | (0.304, 0.320, 0.376) | +0.402 | +0.262 | +0.664 | 0.220 | 0.9913 | yes (max \|Δ\| = 4.51e-08) |

Highest policy probability at t = 0: u2 — Carve and finish details, `q(π=u2) = 0.9913`, with EU = +0.402, IG = +0.262, and neg-EFE = +0.664 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Carve and finish details (matches highest-probability action: yes). Max |Δneg-EFE| = 1.16e-07; max |Δq(π)| = 5.76e-09 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Carve and finish details”) and observation `o0` (“Slop signal”), the predicted next state is `p1 = (0.3798, 0.2851, 0.3351)`, the unnormalized update is `(0.2279, 0.0627, 0.0134)`, and the posterior is `q1 = (0.7496, 0.2063, 0.0441)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7496, 0.2063, 0.0441)`, with maximum absolute error 1.95e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The maker cannot directly observe whether a draft is still default AI output s0, has details in progress s1, or is genuinely crafted work s2, and must infer the stage from noisy slop o0, iteration o1, and finished-craft o2 signals. The stage is uncertain because model polish can fake iteration or finish, awkward mid-push drafts can look like slop, and crafted work can retain an occasional machine tell.

### Epistemic value

Information gain comes from actions that reveal the draft's true stage: pushing exposes whether default polish hides generic choices, carving tests whether details can actually be finished, and shipping/consumer exposure reveals residual machine tells. Because finishing craft emits a cleaner o2 signal, careful probing helps avoid over-carving a finished piece or shipping slop.

### Pragmatic value

C=(-2.15, 0.3, 2.55) prefers finished craft o2 over iteration o1 over slop o0 with sharper stakes. Pushing (u1) moves default output s0 into details in progress s1 (0.52), carving (u2) converts s1 into crafted work s2 (0.58), and accepting and shipping (u0) ships crafted work s2 (0.56) while starting the next default draft (0.32).

### Policy reading

Design intent: push the model out of its default register when belief favors default output s0, carve and finish details when belief favors details in progress s1, and accept and ship once crafted work s2 is believed, backing off when pushing thrashes or carving over-works a finished piece. Observed seed-0 illustrative rollout: observations 102220012001 and actions [2,1,2,0,0,1,2,2,0,1,2,2] with counts u0/ship=3, u1/push=3, u2/carve=6 (max single-action share 0.500, preference gain 0.280); all seeds 0-4 pass thresholds in the v5 matrices.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Accept and ship current draft = 3; u1 Push model out of default = 3; u2 Carve and finish details = 6 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.946 |
| Max single-action share | 0.500 |
| Preference gain | +0.280 |
| Mean chosen expected utility (EU) | 0.411 |
| Mean chosen information gain (IG) | 0.243 |
| Mean chosen neg-EFE | 0.654 |
| Policy entropy (normalized mean) | 0.312 |
| Belief entropy, initial → final | 0.790 → 0.910 (reduction -0.120) |
| EFE recomputation max abs error | 1.58e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +0.280 > 0); EFE-consistency check met (max |Δneg-EFE| 1.58e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.833 (not met) | 0.500 (met) |
| Normalized action entropy | 0.410 | 0.946 |
| Preference gain (raw nats) | +1.090 | +0.280 |
| Mean chosen EU (raw nats) | 0.970 | 0.411 |
| Mean chosen IG | 0.210 | 0.243 |

Per-model analysis: [`evidence/active_inference/M45.json`](../../evidence/active_inference/M45.json). Recomputed from `evidence/models/M45/extracted.json`, `evidence/models/M45/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.618–0.946 (mean 0.852); preference gain +0.093–+1.864 (mean +0.682); max action share 0.500–0.583 (mean 0.550).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 3 / 3 / 6 | 3 | 0.946 | +0.280 | 0.500 | met |
| 1 | 3 / 2 / 7 | 3 | 0.873 | +0.468 | 0.583 | met |
| 2 | 3 / 3 / 6 | 3 | 0.946 | +0.093 | 0.500 | met |
| 3 | 3 / 2 / 7 | 3 | 0.873 | +0.705 | 0.583 | met |
| 4 | 5 / 0 / 7 | 2 | 0.618 | +1.864 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Accept and ship current draft | u1 — Push model out of default | u2 — Carve and finish details |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 27 (11.7%) | 61 (26.4%) | 143 (61.9%) |
| Best-IG grid points | 125 | 4 | 102 |
| Observed seed-0 action counts | 3 | 3 | 6 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.819); grid-optimal actions: u0 (Accept and ship current draft), u1 (Push model out of default), u2 (Carve and finish details); observed seed-0 actions: u0 (Accept and ship current draft), u1 (Push model out of default), u2 (Carve and finish details); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.227 | 0.060 | -0.167 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.681 | 0.545 | -0.136 |
| Preference range `max C - min C` (raw nats) | 4.800 | 4.700 | -0.100 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

In 2027 AI-assisted creation moves from vibe-coding to vibe-crafting: better models and more skilled users let amateurs sweat the details and produce works that seem tasteful, intentional, and professional.

### Request or prediction

The essay predicts that most people will encounter extraordinary AI-made works in 2027, as creators push models out of their default register and carve out intricate, irreplicable works.

### Source excerpt

> “Vibecoding” gave amateurs a way to make software without mastering the technical details. “Vibecrafting” will let them sweat the details and make exactly whatever it is they have in mind, even in fields where they previously had little-to-no experience.

Source: [We move from vibe-coding to vibe-crafting](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--28) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Better models make AI output harder to dismiss as slop and raise the ceiling of what a first draft can be.
2. More people learn to push models out of their averaged-out default register, the generic voice that sands off the edges.
3. Creators sweat the details, adding careful choices and personal quirks that read as discernment and intention rather than machine tells.
4. The resulting works feel crafted and professional, so audiences notice taste instead of the odd details that give away the machine.
5. Creative output expands across software, writing, art, film, music, games, and physical goods such as devices, apparel, furniture, and instruments.

### Bottleneck

The averaged-out default register of the models and the determination required to push past it; accepting the first output leaves creators stuck with generic aesthetic sameness.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An illustrative AI-assisted maker deciding how to move a draft out of the model's default AI register and into a crafted work, choosing whether to accept and ship, push the model out of default, or carve and finish details.
- **Preference (`C`):** C=(-2.15, 0.3, 2.55) favors o2 finished craft over o1 iteration over o0 slop, with sharper stakes matching the essay's premium on extraordinary, tasteful, professional works and aversion to generic slop.
- **Dynamics (`B`):** B encodes specific craft-loop mechanisms with backfires. Accepting and shipping (u0) locks default output in s0 (0.78, s1 0.14, s2 0.08), freezes half-finished drafts into slop (s0 0.42, s1 0.40, s2 0.18), and ships crafted work s2 (0.56) while starting the next default draft (s0 0.32, s1 0.12). Pushing the model out of default (u1) moves default s0 into details in progress s1 (0.52, s0 0.36, s2 0.12), thrashes an in-progress draft across stages from s1 (s0 0.34, s1 0.46, s2 0.20), and over-pushes crafted s2 back toward s1 (0.48, s2 0.38, s0 0.14). Carving and finishing details (u2) is ineffective on a generic base from s0 (0.66 stays s0, s1 0.24, s2 0.10), converts details in progress s1 into crafted work s2 (0.58, s1 0.30, s0 0.08), and over-carves crafted s2 into s1 (0.62, s2 0.30, s0 0.12).
- **Prior (`D`):** D=(0.62, 0.26, 0.12) starts mostly in the model's default output register s0 because AI-assisted creation begins from the averaged-out voice that craft must push past, while leaving room for in-progress and crafted states that must be inferred from tells, quirks, and finish.
- **Key tradeoff:** The determination to push models out of their averaged-out register and hand-finish details versus accepting and shipping the current draft or over-working a piece; pushing is needed from default output but thrashes progress and over-pushes finished work, while carving finishes progress but cannot rescue a generic base and over-carves a crafted piece.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Default AI output | The draft sits in the model's averaged-out default register with a generic, roboticized sheen, even if surface polish mimics refinement. |
| 1 | Details in progress | The maker is pushing the model out of its default register and iterating on specific details, adding deliberate choices and personal quirks. |
| 2 | Crafted work | The work is intricate and irreplicable, with careful details and personal quirks that read to audiences as discernment and intention rather than machine tells. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Slop signal | The output shows machine tells, aesthetic sameness, generic default choices, or an awkward mid-push draft. |
| 1 | Iteration signal | The draft shows emerging deliberate choices and partial refinement, though early finish can look more complete than it is. |
| 2 | Finished craft signal | The work reads as tasteful, intentional, and finished to a professional standard, with personal quirks rather than machine tells. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Accept and ship current draft | Accept the draft as it stands and ship it; locks generic output in slop, freezes a half-finished draft, and on crafted work ships the piece while starting the next default draft. |
| 1 | Push model out of default | Use better prompting and iteration to push the model past its averaged-out register; moves default output into details in progress but repeated pushing thrashes and over-pushes finished work. |
| 2 | Carve and finish details | Hand-finish the work with careful choices and personal quirks until it is lapidary; converts details in progress into crafted work but merely polishes a generic base or over-carves a finished piece. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

The essay predicts that in 2027 most people will encounter AI-made works they consider extraordinary, and that vibecrafting—sweating details to make exactly what one has in mind even in unfamiliar fields, producing work assumed to be professional—will move creation beyond vibecoding. Two trends enable this: better models whose output is harder to dismiss as slop, and users who learn to push models out of the averaged-out default register with its uncanny, roboticized sheen, carving intricate, irreplicable gemstones through lapidary attention to careful choices and personal quirks rather than old machine tells like six fingers. The model formalizes an illustrative maker choosing to accept and ship, push out of default, or carve and finish details under hidden draft stage; it folds the two enabling trends into priors/transitions, compresses all creative domains into one maker, and omits audience evaluation, collaboration, and tool-learning dynamics.

### Modeling choices

- Decision maker is an illustrative AI-assisted maker, standing in for the broad population of amateurs and professionals creating across software, writing, art, film, music, games, and physical goods.
- States default AI output, details in progress, and crafted work mirror the essay's movement from averaged-out register through sweating details to lapidary, irreplicable work; three states are the minimum to separate push, carve, and ship.
- Observations slop, iteration, and finished craft are asymmetric because polished default output can imitate iteration or finish, mid-push drafts can look like slop, and crafted pieces can retain a stray machine tell.
- Actions accept/ship, push out of default, and carve details are the essay's craft-loop moves; B encodes shipping lock-in, pushing conversion/thrash/over-push, and carving conversion/over-carve.
- C=(-2.15, 0.30, 2.55) sharpens slop aversion and finished-craft payoff while giving visible iteration small positive value; D starts mostly default, E carries shipping habit, and 12 steps allow several revision cycles.

### Parameter rationale

- A entries are authored illustrative priors, never fitted or estimated: default output s0 reads slop o0 0.60, iteration o1 0.28, finished craft o2 0.12; details in progress s1 reads o0 0.22, o1 0.56, o2 0.22; crafted s2 reads o0 0.04, o1 0.16, o2 0.80.
- B mechanisms are authored illustrative priors: ship u0 locks s0 .78 (s1 .14, s2 .08), freezes s1 to s0 .42/s1 .40/s2 .18, and ships s2 .56 while starting next draft s0 .32/s1 .12; push u1 moves s0 to s1 .52 (s0 .36, s2 .12), thrashes s1 to s1 .46/s0 .34/s2 .20, and over-pushes s2 to s1 .48/s2 .38/s0 .14; carve u2 stalls s0 .66, converts s1 to s2 .58 (s1 .30, s0 .08), and over-carves s2 to s1 .62/s2 .30/s0 .12.
- C=(-2.15, 0.30, 2.55) magnitudes are authored to make slop clearly costly and finished craft strongly rewarding while treating visible iteration as mildly positive; D=(0.62, 0.26, 0.12) encodes default-register start; E=(0.48, 0.30, 0.22) encodes shipping habit; all illustrative rather than estimated.
- The 12-step horizon is an authored convenience for several push-carve-ship iterations; it does not model skill acquisition, model capability improvements, or audience feedback loops.

### Empirical anchors

- Blind audience ratings of taste, intentionality, professionalism, and 'crafted versus slop' for drafts at different revision stages and tool skill levels.
- Revision iteration counts, editing time, and frequency of deliberate personal quirks or discernible choices versus machine tells in released works.
- Rates of rework, rejection, or over-polishing when creators continue pushing or carving after audience-perceived finish, testing B over-action backfires.
- Whether base model improvements raise default-output ratings enough that less user carving is needed, and how tool skill changes the push/carve conversion probabilities.

### Rival explanations

- Apparent craft may be social signaling, status, or model branding rather than discernible quality; blind audience ratings cannot fully separate signaling from craft, and the model lacks audience/social context.
- Better base models may raise default output quality so much that user pushing/carving is unnecessary; the model currently forces default output toward craft only via push and carve.
- Audiences may embrace slopcore or intentionally stylized AI slop, making slop a preferred niche rather than low-preference outcome; model C fixes slop below iteration and craft.

### Policy reading

The policy implies that creators should push out of the default register when a draft is generic, invest carving effort when details are in progress, and ship once crafted rather than over-pushing or over-carving, while avoiding the easy habit of shipping defaults. For tool builders this supports features that expose default sameness and help users add personal quirks and finish. These implications break down if base models make defaults read as crafted, if audiences reward intentional slopcore, if taste is socially or expert-mediated beyond the individual maker, or if perceived quality does not track iterative effort.

### Revision conditions

- If blind audience experiments show default outputs rated as crafted without user carving, revise A/C or allow default output to reach s2 through model improvement.
- If iteration does not correlate with perceived quality or over-polishing is common, revise B/C and the push/carve backfire probabilities.
- If expert communities, critics, or audiences dominate evaluation, add audience/critique state rather than only maker-side stage.
- If tool skill improves slowly or varies widely across domains, add a skill state or domain-specific transition parameters instead of one generic maker loop.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `model_output_draft_signal` | `information` | Observation of the AI draft's current quality and whether machine tells or default-register voice are present. |
| `tool_skill_signal` | `capability` | Observation of the creator's skill at working with models to push past the default aesthetic. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `craft_iteration_action` | `option` | The chosen craft-loop move (accept and ship, push, or carve and finish) that can be passed downstream as a signal of revision effort. |
| `work_taste_signal` | `outcome` | An outcome signal of whether the work carries intentional taste and personal quirks rather than slop. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, AI-assisted creators who iterate and hand-finish details produce works rated as tasteful, intentional, and professional at higher rates than those who accept default outputs.
- **Failure signal:** If tested, AI outputs remain dominated by generic slop and machine tells, and effortful iteration does not yield works audiences perceive as crafted.
- **Observable metrics:**
  - share of AI-made works rated as tasteful or professional by audiences
  - number of revision iterations before shipping a work
  - rate of user-reported personal quirks or intentional choices
  - audience detection of machine tells versus discernment

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP, revised in v4/v5 to make the craft loop's pushing, carving, and shipping moves state-contingent with over-push and over-carve backfires and sharper craft stakes; it is not an empirical forecast or a test of the thesis.
- The model compresses vibe-crafting into one three-state draft loop and folds the essay's two enabling trends (better models and better user skill) into the prior and transition priors rather than modeling them separately.
- Matrix entries are illustrative priors chosen to encode the qualitative craft loop, not measured ratings of taste or craft quality; the source's examples across software, writing, art, film, music, games, and physical goods are represented by a single generic maker.
- The model does not include audience evaluation, distribution, or collaborative craft; slopcore and intentional stylistic choices are simplified into the observation readouts.
- The v5.0.0 enrichment sharpens C stakes to reflect slop aversion and finished-craft value and adds a structured scholarship rationale; all reported rollout diagnostics come from seeded illustrative runs and are not empirical measurements.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M45/extracted.json`](../../evidence/models/M45/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M45/simulation.json`](../../evidence/models/M45/simulation.json)
- Model evidence summary: [`evidence/models/M45/summary.json`](../../evidence/models/M45/summary.json)
- Active-inference analysis: [`evidence/active_inference/M45.json`](../../evidence/active_inference/M45.json)
- Worked two-step example: [`evidence/worked_examples/M45.json`](../../evidence/worked_examples/M45.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
