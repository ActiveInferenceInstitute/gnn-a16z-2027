<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M46 — We’re entering the fourth age of orality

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
| Code | `M46` |
| Number | 46 |
| GNN model name | Voice-to-Writing Thought Loop |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | We’re entering the fourth age of orality |
| Contributors | Tim Sullivan |
| Contributor team | Frontier |
| Source heading | We’re entering the fourth age of orality |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--29) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 46 (M46) — Voice-to-Writing Thought Loop: six-panel evidence figure](../../manuscript/figures/models/M46.png)

**Model 46 (M46) — Voice-to-Writing Thought Loop.** Six-panel evidence figure for the Big Idea “We’re entering the fourth age of orality” (Tim Sullivan; What We Buy, Watch, and Play), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M46/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_thought_form(3: spoken_thought/machine_mediated_writing/analytically_distanced_writing) × s_literate_discipline(2: oral_additive_habit/literate_stepback_habit); o0–o5 = joint observations over o_form_signal(3: oral_signal/machine_mediated_signal/analytical_signal) × o_literacy_clue(2: redundant_looping_cue/structured_distance_cue); u0 = Dictate freely; u1 = Let the machine compose; u2 = Step back and edit. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M46.png) · [vector PDF](../../manuscript/figures/models_pdf/M46.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M46/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M46/simulation.json`. Numbers (M46.1)–(M46.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M46

These equations instantiate the shared family definitions for **M46: Voice-to-Writing Thought Loop** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_thought_form (Thought form, 3 levels)`; `s_literate_discipline (Literate discipline, 2 levels)`; `o_form_signal (Form signal, 3 levels)`; `o_literacy_clue (Literacy clue, 2 levels)`; `u_0 = Dictate freely`; `u_1 = Let the machine compose`; `u_2 = Step back and edit`

**M46.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Dictate freely`, `Let the machine compose`, and `Step back and edit`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.350484, 0.419502, 0.102231, 0.0791706, 0.0429372, 0.00567561)
\qquad \text{(M46.1)}
$$

**M46.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.3944, 0.2856, 0.116, 0.084, 0.0696, 0.0504)
\qquad \text{(M46.2)}
$$

**M46.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.6, -0.1, -0.6, 1.9, 1.3, 3.8)
\qquad \text{(M46.3)}
$$

**M46.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M46.4)}
$$

**M46.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.42, 0.36, 0.22)
\qquad \text{(M46.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “oral_signal × structured_distance_cue” (index 1, C = -0.100); the prior is `D = (0.3944, 0.2856, 0.1160, 0.0840, 0.0696, 0.0504)` and the posterior after that observation is `q0 = (0.3505, 0.4195, 0.1022, 0.0792, 0.0429, 0.0057)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.180. Values are copied from [`evidence/worked_examples/M46.json`](../../evidence/worked_examples/M46.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Dictate freely | (0.293, 0.327, 0.125, 0.128, 0.070, 0.058) | (0.277, 0.167, 0.193, 0.173, 0.077, 0.113) | +0.005 | +0.218 | +0.224 | 0.420 | 4.56e-05 | yes (max \|Δ\| = 4.48e-08) |
| u1 — Let the machine compose | (0.111, 0.108, 0.300, 0.290, 0.098, 0.093) | (0.177, 0.141, 0.212, 0.248, 0.071, 0.150) | +0.533 | +0.255 | +0.788 | 0.360 | 0.3251 | yes (max \|Δ\| = 1.24e-06) |
| **u2 — Step back and edit** (selected) | (0.147, 0.302, 0.112, 0.217, 0.079, 0.143) | (0.199, 0.154, 0.174, 0.209, 0.077, 0.187) | +0.567 | +0.297 | +0.864 | 0.220 | 0.6748 | yes (max \|Δ\| = 1.26e-06) |

Highest policy probability at t = 0: u2 — Step back and edit, `q(π=u2) = 0.6748`, with EU = +0.567, IG = +0.297, and neg-EFE = +0.864 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Step back and edit (matches highest-probability action: yes). Max |Δneg-EFE| = 2.11e-07; max |Δq(π)| = 1.26e-06 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Step back and edit”) and observation `o0` (“oral_signal × redundant_looping_cue”), the predicted next state is `p1 = (0.1474, 0.3021, 0.1119, 0.2166, 0.0792, 0.1427)`, the unnormalized update is `(0.0759, 0.0786, 0.0242, 0.0143, 0.0063, 0.0002)`, and the posterior is `q1 = (0.3806, 0.3939, 0.1212, 0.0717, 0.0315, 0.0011)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3806, 0.3939, 0.1212, 0.0717, 0.0315, 0.0011)`, with maximum absolute error 2.17e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The thinker cannot observe s_thought_form (spoken/machine-mediated/analytical) or s_literate_discipline (oral habit/literate habit); it must infer both from noisy form signals and literacy clues where transcripts look composed, machine composition sounds spontaneous, and analytical writing retains conversational cadence.

### Epistemic value

Information gain comes from moves that expose thought form and discipline: composing or editing produces oral/mediated/analytical signals that distinguish looping speech, formulaic mediation, and genuine distance, while free dictation tests whether literate habit survives talking.

### Pragmatic value

C rewards analytical signals and structured distance; composing converts spoken thought into mediation, editing converts mediation into analytical distance, and free dictation sustains analytical distance from literate states while looping raw speech from spoken/oral states.

### Policy reading

The policy implies a literate voice-first thinker should compose from raw speech, step back to edit when mediation dominates, and dictate freely once analytical distance and literate habit exist, preserving structure through the machine rather than treating transcription as the whole task. Tool builders should support step-back editing and analytical cues in voice workflows. These implications break down if composition scaffolds rather than erodes analytical distance, if voice is primarily speed/accessibility convenience, or if listening comprehension differs materially from writing.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Dictate freely = 3; u1 Let the machine compose = 0; u2 Step back and edit = 9 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.512 |
| Max single-action share | 0.750 |
| Preference gain | +1.213 |
| Mean chosen expected utility (EU) | 1.354 |
| Mean chosen information gain (IG) | 0.343 |
| Mean chosen neg-EFE | 1.697 |
| Policy entropy (normalized mean) | 0.169 |
| Belief entropy, initial → final | 0.742 → 0.894 (reduction -0.151) |
| EFE recomputation max abs error | 2.85e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.750 ≤ 0.8); preference-gain check met (PG +1.213 > 0); EFE-consistency check met (max |Δneg-EFE| 2.85e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.750 (met) |
| Normalized action entropy | 0.000 | 0.512 |
| Preference gain (raw nats) | +0.632 | +1.213 |
| Mean chosen EU (raw nats) | 0.799 | 1.354 |
| Mean chosen IG | 0.180 | 0.343 |

Per-model analysis: [`evidence/active_inference/M46.json`](../../evidence/active_inference/M46.json). Recomputed from `evidence/models/M46/extracted.json`, `evidence/models/M46/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.400); normalized action entropy 0.512–0.750 (mean 0.623); preference gain +0.797–+3.088 (mean +1.700); max action share 0.583–0.750 (mean 0.683).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 3 / 0 / 9 | 2 | 0.512 | +1.213 | 0.750 | met |
| 1 | 5 / 0 / 7 | 2 | 0.618 | +2.072 | 0.583 | met |
| 2 | 3 / 1 / 8 | 3 | 0.750 | +1.330 | 0.667 | met |
| 3 | 2 / 1 / 9 | 3 | 0.657 | +0.797 | 0.750 | met |
| 4 | 8 / 0 / 4 | 2 | 0.579 | +3.088 | 0.667 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Dictate freely | u1 — Let the machine compose | u2 — Step back and edit |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 18 (7.8%) | 7 (3.0%) | 206 (89.2%) |
| Best-IG grid points | 45 | 3 | 183 |
| Observed seed-0 action counts | 3 | 0 | 9 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.370); grid-optimal actions: u0 (Dictate freely), u1 (Let the machine compose), u2 (Step back and edit); observed seed-0 actions: u0 (Dictate freely), u2 (Step back and edit); unused in seed 0: u1 (Let the machine compose); grid-optimal actions never observed (unexercised key actions): u1 (Let the machine compose); observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 2 of 3 actions in its seed-0 rollout; the unused action is policy-optimal on part of the belief simplex but unexercised at seed 0, while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.191 | 0.190 | -0.002 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.787 | 0.618 | -0.170 |
| Preference range `max C - min C` (raw nats) | 3.300 | 6.400 | +3.100 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

In 2027 we enter the fourth age of orality: speech becomes writing through the machine, more thinking happens out loud, and the old worry about losing writing's analytical distance returns.

### Request or prediction

The essay predicts that people will increasingly prompt and write by voice, think out loud, and listen more, while the machine composes from the written record and produces fresh performances.

### Source excerpt

> Where the third era of orality was writing that behaved like speech, in this fourth era, speech becomes writing, by way of the machine.

Source: [We’re entering the fourth age of orality](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--29) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Voice interfaces and AI models make speaking a normal way to prompt and write, reducing the need to discipline thought into literate shape first.
2. Dictation is additive, redundant, and looping, like the oral traits Ong described, and the models handle that speech without minding.
3. The machine absorbs the written record and composes from formulas, making each answer a fresh performance like the bards of primary orality.
4. Listening grows too, as research papers become podcasts and audiobooks are "read," moving writing and reading inside the machine.
5. More thinking happens out loud, reviving the worry that written discipline's analytical distance will fade, though literate minds can stay literate when they talk.

### Bottleneck

Preserving the analytical distance that writing demands while thinking out loud through machine-mediated speech; the essay frames this as an old worry returning rather than a settled loss.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** An illustrative voice-first writer or thinker chooses how to dictate, compose with the machine, or step back and edit.
- **Preference (`C`, modality log-preferences):** C_form_signal=(-1.6, 0.4, 2.3) ranks analytical_signal over machine_mediated_signal over oral_signal; C_literacy_clue=(-1.0, 1.5) ranks structured_distance_cue over redundant_looping_cue.
- **Dynamics (`B`, factor transitions):** B_thought_form (size 3): dictate u0 loops spoken thought 0.72, re-oralizes machine-mediated writing toward spoken 0.34/mediated 0.50 and sustains analytical distance 0.76 (Milton); compose u1 converts spoken to machine-mediated 0.60, sustains mediation 0.58 with some structure 0.26, and flattens analytical to mediation 0.48 (analytical holds 0.42); edit u2 stalls raw speech 0.56, converts mediation to analytical 0.58 and over-edits analytical toward mediation 0.42 (analytical holds 0.50). B_literate_discipline (size 2): dictate preserves literate habit from literate 0.78 and adds some 0.24 from oral; compose sustains both with 0.56 literate hold and adds 0.42; edit consolidates literate habit 0.82 from literate and adds 0.50 from oral.
- **Prior (`D`, factor priors):** D_thought_form=(0.68, 0.20, 0.12) starts mostly in spoken thought because more prompting and writing happen by voice; D_literate_discipline=(0.58, 0.42) starts mostly oral habit but keeps substantial literate potential, yielding joint prior concentrated on spoken/oral states.
- **Habit (`E`, action prior):** E=(0.42, 0.36, 0.22) favors dictating freely and letting the machine compose over stepping back to edit, reflecting voice-first habits.
- **Key tradeoff:** Thinking out loud and letting the machine compose fresh performances is easy but loops oral speech or flattens analytical voice; stepping back to edit builds literate distance but over-editing re-flattens finished work, while a literate mind can sustain distance even while dictating.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_thought_form` | Thought form | 3 | spoken_thought / machine_mediated_writing / analytically_distanced_writing | Form of thought/output: additive looping spoken thought, machine-mediated writing composed from written records/formulas, or analytically distanced literate writing. |
| 1 | `s_literate_discipline` | Literate discipline | 2 | oral_additive_habit / literate_stepback_habit | Whether cognitive habit leans toward additive oral looping or the literate step-back discipline writing cultivates, which can survive talking (Milton). |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_form_signal` | Form signal | 3 | oral_signal / machine_mediated_signal / analytical_signal | Observed form signal: oral looping speech, formulaic machine-mediated performance, or analytical structured distance. |
| 1 | `o_literacy_clue` | Literacy clue | 2 | redundant_looping_cue / structured_distance_cue | Observed literacy cue: redundant looping/additive speech versus structured step-back distance and crystalline precision. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Ong primary and secondary orality | `institution` | Ong contrasts primary orality without writing (Homer's formulaic bards) with secondary orality of radio, TV, and phone that still rests on print; tertiary orality is computer-mediated text like instant messaging. | Mapped to s_thought_form spoken_thought vs machine_mediated_writing and s_literate_discipline oral vs literate habit; historical transition is compressed into short loop. |
| Additive looping dictation | `observation_signal` | Dictation is additive, redundant, and looping like oral traits; models do not mind the transcripts, and people prompt and write more by voice. | Encoded in A_form_signal oral_signal likelihoods and A_literacy_clue redundant_looping_cue; dictate action u0 loops spoken_thought. |
| Fresh formulaic performance | `state_mechanism` | The machine absorbs the written record and composes from formulas, so every answer is a fresh performance like the bards of primary orality. | Mapped to machine_mediated_writing level of s_thought_form and machine_mediated_signal in o_form_signal; compose action u1 sustains mediation. |
| Analytical distance | `resource` | Writing's great gift is stepping back from thought to make it sharper and more crystalline; the essay worries voice-first machine writing may erode this discipline. | Mapped to analytically_distanced_writing level and s_literate_discipline literate habit; C_form_signal and C_literacy_clue reward analytical/structured readouts. |
| Listening shift | `instrument` | People listen more, turning research papers into podcasts or "reading" audiobooks, moving reading and writing inside the machine. | Not a separate state factor; represented as machine-mediated performance in s_thought_form and action u1 compose, with listening as an alternative reading of machine_mediated_signal. |
| Milton literate-dictation exception | `feedback` | Milton dictated Paradise Lost; literate minds stay literate when they talk, so free dictation can sustain analytical distance once established. | Encoded in B_thought_form u0 dictated from analytical state (holds analytical 0.76) and B_literate_discipline u0 from literate habit (literate holds 0.78). |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Dictate freely | Speak or prompt out loud; loops raw spoken thought, re-oralizes machine-mediated writing, but sustains analytical distance for a literate mind as in Milton's dictation. |
| 1 | Let the machine compose | Let the model transcribe/compose or turn text into audio; converts speech into machine-mediated fresh performance but flattens analytical voice toward formula. |
| 2 | Step back and edit | Apply writing's analytical discipline to shape speech into crystalline writing; converts machine-mediated writing to analytical distance but over-editing re-flattens finished work. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

The essay draws on Ong's primary orality (Homer's bards using stock phrases) and secondary orality (radio/TV/phone speech resting on print), notes 1990s tertiary orality of computer-mediated text, and argues 2027 enters a fourth age where speech becomes writing by way of the machine. Dictation is additive, redundant, and looping; people think out loud and listen more (papers as podcasts, audiobooks); machines absorb the written record and compose fresh formulaic performances; the old worry about losing writing's analytical distance returns, though Milton dictated Paradise Lost and literate minds stay literate when talking. The factored model separates thought form from literate discipline and form signals from literacy clues, compresses four oralities and listening into two factors, and omits long historical change and direct cognitive measures.

### Modeling choices

- Decision maker is an illustrative voice-first writer/thinker standing in for the essay's "we" because the essay is a cultural prediction with no named actor.
- Exactly two state factors separate form (s_thought_form: spoken_thought/machine_mediated_writing/analytically_distanced_writing) from cognitive habit (s_literate_discipline: oral_additive_habit/literate_stepback_habit), giving 6 joint states that capture the Milton exception where literate habit preserves analytical form while speaking.
- Two observation modalities separate form signal (o_form_signal: oral_signal/machine_mediated_signal/analytical_signal) from literacy clue (o_literacy_clue: redundant_looping_cue/structured_distance_cue), with A conditionals depending on both factors.
- Three actions dictate freely, let the machine compose, and step back and edit directly encode the essay's modes; B encodes looping speech, formulaic composition, over-compose/over-edit flattening, and literate dictation sustaining distance.
- C ranks analytical form and structured distance highest; D starts spoken/oral with literate potential; E encodes voice-first habit; 12 steps capture a short thought loop rather than centuries of orality change.

### Parameter rationale

- A_form_signal and A_literacy_clue are authored illustrative priors, never fitted: spoken/oral emits oral 0.66 and looping cue 0.78; machine/literate emits mediated 0.64 and structured cue 0.70; analytical/literate emits analytical 0.86 and structured cue 0.92; machine/oral sounds oral 0.36.
- B_thought_form and B_literate_discipline are authored illustrative priors: dictate loops spoken 0.72 but sustains analytical from analytical 0.76; compose converts spoken to mediated 0.60 and flattens analytical to mediated 0.48; edit converts mediated to analytical 0.58 and over-edits analytical to mediated 0.42; literate habit holds 0.78 under dictate and 0.82 under edit, with dictation adding literate 0.24 from oral.
- C_form_signal=(-1.6,0.4,2.3) and C_literacy_clue=(-1.0,1.5) encode the valuation of analytical distance and structured discipline; D spoken/oral priors encode voice-first starting point; E=(0.42,0.36,0.22) encodes dictate/compose habit; all illustrative rather than estimated.
- The 12-step horizon is an authored convenience for a short prompt-dictate-compose-edit loop; it does not model long historical shifts, listening hours, or cognitive skill development.

### Empirical anchors

- Share of prompting and writing done by voice versus typed input, and how voice-first workflows change revision and editing frequency.
- Measured analytical structure, coherence, or reflection in voice-derived versus typed texts with and without machine composition or editing support.
- Consumption of audio formats (papers as podcasts, audiobooks) and comprehension/retention relative to reading.
- Transcript redundancy/looping measures, time spent in step-back editing, and subjective analytical distance or planning quality in voice-first workflows.

### Rival explanations

- Voice may be mainly an input modality while thinking and editing remain silent text, so a two-factor cognitive loop overstates change; the model observes output form rather than internal cognition.
- Machine composition could scaffold analytical distance through summaries, outlines, or fact-checking rather than flattening it; the model currently assumes compose pulls analytical states toward mediation.
- Tertiary text orality may persist, or voice adoption may be driven by speed and accessibility rather than a new oral age; the model compresses long cultural history into short episodes.

### Policy reading

The policy implies a literate voice-first thinker should compose from raw speech, step back to edit when mediation dominates, and dictate freely once analytical distance and literate habit exist, preserving structure through the machine rather than treating transcription as the whole task. Tool builders should support step-back editing and analytical cues in voice workflows. These implications break down if composition scaffolds rather than erodes analytical distance, if voice is primarily speed/accessibility convenience, or if listening comprehension differs materially from writing.

### Revision conditions

- If comparative studies show voice-derived texts match or exceed typed analytical quality with model support, revise A/B or allow compose to support analytical states.
- If users mainly speak prompts and silently edit or read afterward, restructure states/actions around mixed multimodal workflows.
- If listening/audio consumption dominates writing practice, add a listening/comprehension factor or observation.
- If Ong's orality categories map poorly onto AI writing workflows, revise theoretical framing and factor semantics.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `voice_input_signal` | `information` | Upstream observation of spoken prompts, dictation, or voice-first thought entering the machine. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |
| `listening_mode_signal` | `attention` | Observation of whether material is being converted to audio and consumed by listening. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `thought_mode_action` | `option` | The chosen thought-loop action (dictate, let the machine compose, or step back and edit) that downstream models can treat as an observation. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |
| `analytical_distance_signal` | `outcome` | A signal of whether the output retains analytical distance and literate structure. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, voice-first AI use grows alongside sustained or improved analytical quality in written output, with people listening and speaking more without losing step-back discipline.
- **Failure signal:** If tested, voice-first and machine-mediated writing produces looping, additive output without analytical distance, or written reflection declines.
- **Observable metrics:**
  - share of writing done by voice or dictation
  - reported or measured analytical distance in outputs
  - time spent listening to papers or audio
  - frequency of step-back editing or revision
  - volume of voice prompts

## Assumptions and limits

- This is an illustrative factored categorical POMDP with exactly two state factors (joint states 6) and two observation modalities (joint observations 6), not a 3x3x3 model; it is a coarse formalization, not an empirical forecast or test of the thesis.
- Matrix entries are explicit authored illustrative priors chosen to encode the source's qualitative mechanisms and stakes, not fitted or estimated parameters from field data.
- The two-factor structure compresses several real mechanisms into levels and custom_elements; omitted feedback loops, institutions, and strategic actors are documented in custom_elements and scholarship.rival_explanations.
- All reported seed-0 rollout traces, action counts, preference gains, and multi-seed diagnostics come from seeded illustrative simulations of this model, not empirical measurements.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M46/extracted.json`](../../evidence/models/M46/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M46/simulation.json`](../../evidence/models/M46/simulation.json)
- Model evidence summary: [`evidence/models/M46/summary.json`](../../evidence/models/M46/summary.json)
- Active-inference analysis: [`evidence/active_inference/M46.json`](../../evidence/active_inference/M46.json)
- Worked two-step example: [`evidence/worked_examples/M46.json`](../../evidence/worked_examples/M46.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
