<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M45 — We move from vibe-coding to vibe-crafting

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

**Model 45 (M45) — Taste-Details Craft Loop.** Six-panel evidence figure for the Big Idea “We move from vibe-coding to vibe-crafting” (Robert Hackett; What We Buy, Watch, and Play), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M45/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_draft_stage(3: default_register/details_in_progress/crafted_finish) × s_taste_signature(2: generic_machine_register/personal_discernment); o0–o5 = joint observations over o_craft_readout(3: slop_signal/iteration_signal/finished_craft_signal) × o_tell_clue(2: machine_tell_or_sameness/quirks_and_discernment); u0 = Accept and ship current draft; u1 = Push model out of default; u2 = Carve and finish details. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M45.png) · [vector PDF](../../manuscript/figures/models_pdf/M45.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M45/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M45/simulation.json`. Numbers (M45.1)–(M45.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M45

These equations instantiate the shared family definitions for **M45: Taste-Details Craft Loop** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_draft_stage (Draft stage, 3 levels)`; `s_taste_signature (Taste signature, 2 levels)`; `o_craft_readout (Craft readout, 3 levels)`; `o_tell_clue (Tell clue, 2 levels)`; `u_0 = Accept and ship current draft`; `u_1 = Push model out of default`; `u_2 = Carve and finish details`

**M45.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Accept and ship current draft`, `Push model out of default`, and `Carve and finish details`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.282936, 0.4553, 0.120063, 0.0927385, 0.0417233, 0.00723864)
\qquad \text{(M45.1)}
$$

**M45.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.3596, 0.2604, 0.1508, 0.1092, 0.0696, 0.0504)
\qquad \text{(M45.2)}
$$

**M45.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-3.2, -0.6, -0.8, 1.8, 1.4, 4)
\qquad \text{(M45.3)}
$$

**M45.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M45.4)}
$$

**M45.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.46, 0.3, 0.24)
\qquad \text{(M45.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “slop_signal × quirks_and_discernment” (index 1, C = -0.600); the prior is `D = (0.3596, 0.2604, 0.1508, 0.1092, 0.0696, 0.0504)` and the posterior after that observation is `q0 = (0.2829, 0.4553, 0.1201, 0.0927, 0.0417, 0.0072)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.640. Values are copied from [`evidence/worked_examples/M45.json`](../../evidence/worked_examples/M45.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Accept and ship current draft | (0.354, 0.323, 0.108, 0.089, 0.074, 0.053) | (0.364, 0.135, 0.193, 0.119, 0.087, 0.101) | -0.662 | +0.244 | -0.418 | 0.460 | 8.54e-07 | yes (max \|Δ\| = 9.64e-08) |
| **u1 — Push model out of default** (selected) | (0.125, 0.216, 0.194, 0.331, 0.052, 0.082) | (0.217, 0.122, 0.207, 0.213, 0.088, 0.153) | +0.180 | +0.273 | +0.453 | 0.300 | 0.6309 | yes (max \|Δ\| = 2.17e-07) |
| u2 — Carve and finish details | (0.146, 0.375, 0.087, 0.198, 0.061, 0.133) | (0.252, 0.136, 0.174, 0.167, 0.090, 0.180) | +0.119 | +0.314 | +0.434 | 0.240 | 0.3691 | yes (max \|Δ\| = 1.98e-07) |

Highest policy probability at t = 0: u1 — Push model out of default, `q(π=u1) = 0.6309`, with EU = +0.180, IG = +0.273, and neg-EFE = +0.453 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Push model out of default (matches highest-probability action: yes). Max |Δneg-EFE| = 2.17e-07; max |Δq(π)| = 1.98e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Push model out of default”) and observation `o0` (“slop_signal × machine_tell_or_sameness”), the predicted next state is `p1 = (0.1246, 0.2161, 0.1942, 0.3311, 0.0524, 0.0816)`, the unnormalized update is `(0.0772, 0.0726, 0.0462, 0.0170, 0.0044, 0.0001)`, and the posterior is `q1 = (0.3549, 0.3339, 0.2126, 0.0780, 0.0200, 0.0006)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3549, 0.3339, 0.2126, 0.0780, 0.0200, 0.0006)`, with maximum absolute error 8.99e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The maker cannot observe s_draft_stage (default/progress/crafted) or s_taste_signature (generic/personal); it must infer both from asymmetrically noisy craft readouts and tell clues where model polish fakes iteration or finish, awkward pushes look like slop, and personal quirks can be subtle.

### Epistemic value

Information gain comes from actions that test draft stage and authorship: pushing exposes hidden generic choices, carving tests whether personal quirks can be added, and the tell clues separate machine sameness from discernment.

### Pragmatic value

C sharply penalizes slop, mildly values iteration, and strongly rewards finished craft; personal discernment adds utility. Pushing moves default to progress and adds taste; carving converts progress into crafted personal work; shipping preserves crafted work while starting next draft.

### Policy reading

The policy implies creators should push out of default when a draft is generic, invest carving when details are in progress, and ship once crafted personal work is perceived rather than over-pushing or over-carving. Tool builders should expose default sameness and help users add personal quirks and finish. These implications break down if base models make defaults read as crafted, if slopcore is rewarded, if taste is expert/community-mediated beyond the maker, or if perceived quality does not track iterative effort.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Accept and ship current draft = 3; u1 Push model out of default = 2; u2 Carve and finish details = 7 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.873 |
| Max single-action share | 0.583 |
| Preference gain | +1.107 |
| Mean chosen expected utility (EU) | 0.712 |
| Mean chosen information gain (IG) | 0.347 |
| Mean chosen neg-EFE | 1.059 |
| Policy entropy (normalized mean) | 0.294 |
| Belief entropy, initial → final | 0.758 → 0.874 (reduction -0.116) |
| EFE recomputation max abs error | 4.11e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +1.107 > 0); EFE-consistency check met (max |Δneg-EFE| 4.11e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.833 (not met) | 0.583 (met) |
| Normalized action entropy | 0.410 | 0.873 |
| Preference gain (raw nats) | +1.090 | +1.107 |
| Mean chosen EU (raw nats) | 0.970 | 0.712 |
| Mean chosen IG | 0.210 | 0.347 |

Per-model analysis: [`evidence/active_inference/M45.json`](../../evidence/active_inference/M45.json). Recomputed from `evidence/models/M45/extracted.json`, `evidence/models/M45/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.750–0.873 (mean 0.841); preference gain +0.457–+3.090 (mean +1.577); max action share 0.500–0.667 (mean 0.583).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 3 / 2 / 7 | 3 | 0.873 | +1.107 | 0.583 | met |
| 1 | 3 / 1 / 8 | 3 | 0.750 | +2.107 | 0.667 | met |
| 2 | 3 / 2 / 7 | 3 | 0.873 | +0.457 | 0.583 | met |
| 3 | 2 / 3 / 7 | 3 | 0.873 | +1.124 | 0.583 | met |
| 4 | 6 / 1 / 5 | 3 | 0.836 | +3.090 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Accept and ship current draft | u1 — Push model out of default | u2 — Carve and finish details |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 12 (5.2%) | 53 (22.9%) | 166 (71.9%) |
| Best-IG grid points | 108 | 3 | 120 |
| Observed seed-0 action counts | 3 | 2 | 7 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.663); grid-optimal actions: u0 (Accept and ship current draft), u1 (Push model out of default), u2 (Carve and finish details); observed seed-0 actions: u0 (Accept and ship current draft), u1 (Push model out of default), u2 (Carve and finish details); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.227 | 0.154 | -0.073 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.681 | 0.543 | -0.138 |
| Preference range `max C - min C` (raw nats) | 4.800 | 7.200 | +2.400 |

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

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** An illustrative AI-assisted maker pushes, carves, and ships a draft toward crafted personal work.
- **Preference (`C`, modality log-preferences):** C_craft_readout=(-2.1, 0.3, 2.5) ranks finished_craft_signal over iteration_signal over slop_signal; C_tell_clue=(-1.1, 1.5) ranks quirks_and_discernment over machine_tell_or_sameness.
- **Dynamics (`B`, factor transitions):** B_draft_stage (size 3): ship u0 locks default 0.78, freezes progress to slop 0.42 and ships crafted while starting next draft (crafted holds 0.68, next default 0.24); push u1 moves default to progress 0.54 but thrashes progress (progress 0.48, default 0.32) and over-pushes crafted (progress 0.50, crafted 0.36); carve u2 stalls default 0.66, converts progress to crafted 0.52 and over-carves crafted to progress 0.64. B_taste_signature (size 2): ship mostly preserves generic or dilutes personal (generic 0.78/0.34), push adds personal discernment from generic 0.44 and strengthens personal 0.78, carve adds personal 0.54 from generic and strengthens personal 0.84.
- **Prior (`D`, factor priors):** D_draft_stage=(0.62, 0.26, 0.12) starts mostly in the default register because AI-assisted making begins with the model's averaged-out voice; D_taste_signature=(0.58, 0.42) starts mostly generic, making joint prior concentrate on default/generic slop.
- **Habit (`E`, action prior):** E=(0.46, 0.30, 0.24) carries the easy vibe-coding habit of accepting and shipping current drafts over pushing or carving.
- **Key tradeoff:** Pushing is needed to escape generic default output but thrashes in-progress drafts and over-pushes crafted work; carving converts progress into crafted, personal work but cannot rescue a generic base and over-carves finished pieces; shipping is right only when crafted finish and personal discernment align.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_draft_stage` | Draft stage | 3 | default_register / details_in_progress / crafted_finish | Where a draft sits in the craft loop: averaged-out default AI register, details being pushed and carved, or lapidary crafted finish. |
| 1 | `s_taste_signature` | Taste signature | 2 | generic_machine_register / personal_discernment | Whether the work still carries generic machine-register sameness or discernible personal quirks, careful choices, and taste. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_craft_readout` | Craft readout | 3 | slop_signal / iteration_signal / finished_craft_signal | Observed draft quality readout: slop/machine tells, partial iteration, or finished craft that reads as tasteful and professional. |
| 1 | `o_tell_clue` | Tell clue | 2 | machine_tell_or_sameness / quirks_and_discernment | Observed authorship clue: generic machine tell or aesthetic sameness versus personal quirks and discernible intentional choices. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Averaged-out default register | `state_mechanism` | Models have a default averaged-out voice with an uncanny, roboticized sheen that sands off edges and produces generic slop unless pushed. | Mapped to s_draft_stage default_register and s_taste_signature generic_machine_register; A_craft_readout/A_tell_clue mirror its slop signals. |
| Lapidary carving and faceting | `action_lever` | Creators sweat details and carve/facet works until intricate, irreplicable gemstones achieve lapidary perfection. | Action u2 carve and finish details in B_draft_stage/B_taste_signature, converting details_in_progress to crafted_finish and generic to personal. |
| Better base models | `resource` | Improving models make AI output harder to dismiss as slop and raise what a first draft can be, folded into initial priors rather than a separate time-varying factor. | Encoded in D_draft_stage=(0.62,0.26,0.12) and D_taste_signature=(0.58,0.42) baseline rather than dynamic improvement. |
| User tool skill and determination | `resource` | More people learn to push models past default register and produce intricate work even in unfamiliar domains; determination varies across creators. | Reflected in B_taste_signature transitions (push adds personal 0.44 from generic; carve adds 0.54) and E habit favoring shipping. |
| Personal quirks versus machine tells | `observation_signal` | Audiences stop looking for six-finger machine tells and notice careful choices and personal quirks reading as discernment and intention. | Mapped to s_taste_signature and o_tell_clue (machine_tell_or_sameness vs quirks_and_discernment) with C_tell_clue preference. |
| Slopcore niche | `failure_mode` | Intentional slopcore or stylized slop has its own charms, an alternative preference regime this model fixes below iteration and craft. | Not a separate factor; represented as an alternative reading of C_craft_readout ordering that would require revision. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Accept and ship current draft | Accept the draft as it stands and ship it; locks generic output in slop, freezes half-finished drafts, and ships crafted work while starting the next default draft. |
| 1 | Push model out of default | Use prompting and iteration to push the model past its averaged-out register; moves default toward details in progress and adds some personal specificity but thrashes progress and over-pushes finished work. |
| 2 | Carve and finish details | Hand-finish with careful choices and personal quirks; converts details in progress into crafted work and strengthens taste signature but is ineffective on a generic base and over-carves finished work. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

The essay predicts 2027 brings extraordinary AI-made works as vibecrafting lets amateurs sweat details and make exactly what they have in mind even in unfamiliar fields, producing work assumed professional. Enabling trends are better models whose output is harder to dismiss as slop and more skilled users who push models out of the averaged-out default register with its uncanny roboticized sheen, carving intricate, irreplicable gemstones through lapidary attention to careful choices and personal quirks rather than old machine tells. The factored model separates draft stage from taste signature and craft readout from tell clues, compresses all creative domains into one maker, and folds model/skill trends into priors and transitions.

### Modeling choices

- Decision maker is an illustrative AI-assisted maker representing the broad amateur-to-professional creator population across software, writing, art, film, music, games, and physical goods.
- Exactly two state factors separate craft stage (s_draft_stage: default_register/details_in_progress/crafted_finish) from authorship (s_taste_signature: generic_machine_register/personal_discernment), giving 6 joint states and distinguishing polished generic output from personal craft.
- Two observation modalities separate quality readout (o_craft_readout: slop_signal/iteration_signal/finished_craft_signal) from authorship clue (o_tell_clue: machine_tell_or_sameness/quirks_and_discernment), with A conditionals depending on both factors.
- Three actions accept/ship, push out of default, and carve details are the essay's core craft-loop moves; B encodes push/carve conversion and over-action backfires on both factors.
- C sharply penalizes slop, mildly values iteration, strongly rewards finished craft and personal discernment; D starts default/generic; E encodes shipping habit; 12 steps allow several revision cycles but not skill learning.

### Parameter rationale

- A_craft_readout and A_tell_clue are authored illustrative priors, never fitted: default/generic reads slop 0.72 and machine tell 0.86; details/personal emits iteration 0.60 and quirks 0.68; crafted/personal emits finished craft 0.86 and quirks 0.92, while crafted/generic is only middling (finished craft 0.48).
- B_draft_stage and B_taste_signature are authored illustrative priors: ship locks default 0.78, freezes progress to slop 0.42 and holds crafted 0.68; push moves default to progress 0.54 but thrashes progress and over-pushes crafted (progress 0.50); carve stalls default 0.66, converts progress to crafted 0.52 and over-carves crafted to progress 0.64; taste personal rises under push/carve but dilutes under shipping/over-pushing.
- C_craft_readout=(-2.1,0.3,2.5) and C_tell_clue=(-1.1,1.5) encode slop aversion and craft/taste stakes; D default/generic priors encode the starting register; E=(0.46,0.30,0.24) encodes easy shipping habit; all illustrative rather than estimated.
- The 12-step horizon is an authored convenience for push-carve-ship cycles; it does not model skill acquisition, improving base models, or audience feedback loops.

### Empirical anchors

- Blind audience ratings of taste, intentionality, professionalism, and crafted-versus-slop for drafts at different revision stages and skill levels.
- Revision iteration counts, editing time, and frequency of personal quirks or discernible choices versus machine tells in released works.
- Rework/rejection rates when creators keep pushing or carving after audience-perceived finish, testing over-action backfires.
- Whether base model improvements raise default-output ratings enough that user pushing/carving is less necessary, and how tool skill shifts conversion.

### Rival explanations

- Apparent craft may be social signaling, status, or model branding rather than discernible quality; blind ratings cannot fully separate signaling from craft and the model lacks audience/social factors.
- Better base models may raise default quality so much that pushing/carving is unnecessary; the current model forces default outputs toward craft only via push and carve.
- Audiences may embrace slopcore or stylized AI slop as a preferred niche; model C fixes slop below iteration and craft.

### Policy reading

The policy implies creators should push out of default when a draft is generic, invest carving when details are in progress, and ship once crafted personal work is perceived rather than over-pushing or over-carving. Tool builders should expose default sameness and help users add personal quirks and finish. These implications break down if base models make defaults read as crafted, if slopcore is rewarded, if taste is expert/community-mediated beyond the maker, or if perceived quality does not track iterative effort.

### Revision conditions

- If blind audience experiments show default outputs rated as crafted without carving, revise A/C or allow default output to reach crafted_finish through model improvement.
- If iteration does not correlate with perceived quality or over-polishing is common, revise B/C and over-action backfires.
- If expert communities, critics, or audiences dominate evaluation, add audience/critique factors.
- If tool skill improves slowly or varies widely across domains, add a skill factor or domain-specific transitions.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `model_output_draft_signal` | `information` | Observation of the AI draft's current quality and whether machine tells or default-register voice are present. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |
| `tool_skill_signal` | `capability` | Observation of the creator's skill at working with models to push past the default aesthetic. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `craft_iteration_action` | `option` | The chosen craft-loop move (accept and ship, push, or carve and finish) that can be passed downstream as a signal of revision effort. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |
| `work_taste_signal` | `outcome` | An outcome signal of whether the work carries intentional taste and personal quirks rather than slop. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |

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

- This is an illustrative factored categorical POMDP with exactly two state factors (joint states 6) and two observation modalities (joint observations 6), not a 3x3x3 model; it is a coarse formalization, not an empirical forecast or test of the thesis.
- Matrix entries are explicit authored illustrative priors chosen to encode the source's qualitative mechanisms and stakes, not fitted or estimated parameters from field data.
- The two-factor structure compresses several real mechanisms into levels and custom_elements; omitted feedback loops, institutions, and strategic actors are documented in custom_elements and scholarship.rival_explanations.
- All reported seed-0 rollout traces, action counts, preference gains, and multi-seed diagnostics come from seeded illustrative simulations of this model, not empirical measurements.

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
