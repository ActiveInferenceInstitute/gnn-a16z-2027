<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M46 — We’re entering the fourth age of orality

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

**Model 46 (M46) — Voice-to-Writing Thought Loop.** Six-panel evidence figure for the Big Idea “We’re entering the fourth age of orality” (Tim Sullivan; What We Buy, Watch, and Play), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M46/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Spoken thought; s1 = Machine-mediated writing; s2 = Analytically distanced writing; o0 = Oral signal; o1 = Machine-mediated signal; o2 = Analytical signal; u0 = Dictate freely; u1 = Let the machine compose; u2 = Step back and edit. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M46.png) · [vector PDF](../../manuscript/figures/models_pdf/M46.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M46/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M46/simulation.json`. Numbers (M46.1)–(M46.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M46

These equations instantiate the shared family definitions for **M46: Voice-to-Writing Thought Loop** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Spoken thought`; `s_1 = Machine-mediated writing`; `s_2 = Analytically distanced writing`; `o_0 = Oral signal`; `o_1 = Machine-mediated signal`; `o_2 = Analytical signal`; `u_0 = Dictate freely`; `u_1 = Let the machine compose`; `u_2 = Step back and edit`

**M46.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Dictate freely`, `Let the machine compose`, and `Step back and edit`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.862782, 0.131579, 0.0056391)
\qquad \text{(M46.1)}
$$

**M46.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.68, 0.2, 0.12)
\qquad \text{(M46.2)}
$$

**M46.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-1.8, 0.4, 2.3)
\qquad \text{(M46.3)}
$$

**M46.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M46.4)}
$$

**M46.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.42, 0.36, 0.22)
\qquad \text{(M46.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Oral signal” (index 0, C = -1.800); the prior is `D = (0.6800, 0.2000, 0.1200)` and the posterior after that observation is `q0 = (0.8628, 0.1316, 0.0056)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.164. Values are copied from [`evidence/worked_examples/M46.json`](../../evidence/worked_examples/M46.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Dictate freely | (0.666, 0.239, 0.094) | (0.429, 0.395, 0.176) | -0.208 | +0.148 | -0.060 | 0.420 | 7.26e-04 | yes (max \|Δ\| = 6.43e-08) |
| **u1 — Let the machine compose** (selected) | (0.229, 0.597, 0.175) | (0.294, 0.488, 0.218) | +0.168 | +0.227 | +0.395 | 0.360 | 0.9050 | yes (max \|Δ\| = 1.34e-07) |
| u2 — Step back and edit | (0.494, 0.323, 0.183) | (0.361, 0.404, 0.235) | +0.052 | +0.232 | +0.285 | 0.220 | 0.0943 | yes (max \|Δ\| = 1.99e-07) |

Highest policy probability at t = 0: u1 — Let the machine compose, `q(π=u1) = 0.9050`, with EU = +0.168, IG = +0.227, and neg-EFE = +0.395 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Let the machine compose (matches highest-probability action: yes). Max |Δneg-EFE| = 8.74e-08; max |Δq(π)| = 1.99e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Let the machine compose”) and observation `o0` (“Oral signal”), the predicted next state is `p1 = (0.2287, 0.5967, 0.1746)`, the unnormalized update is `(0.1235, 0.1671, 0.0035)`, and the posterior is `q1 = (0.4200, 0.5682, 0.0119)`. PyMDP's committed `simulation.beliefs[1]` is `(0.4200, 0.5682, 0.0119)`, with maximum absolute error 5.72e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The thinker cannot directly observe whether thought is still raw spoken thought s0, machine-mediated writing s1, or analytically distanced writing s2, and must infer it from noisy oral o0, machine-mediated o1, and analytical o2 signals. The form is uncertain because spoken thought can transcribe as composed, machine composition sounds spontaneous like speech, and analytical writing can retain conversational cadence.

### Epistemic value

Information gain comes from actions that expose the thought's form: letting the machine compose or stepping back to edit produces outputs whose oral, mediated, or analytical signals reveal whether thought is still looping speech, formulaic mediation, or genuinely distanced, while free dictation tests whether analytical distance survives talking. The overlapping likelihoods mean probes are informative but never perfectly clean.

### Pragmatic value

C=(-1.8, 0.4, 2.3) prefers analytical signal o2 over machine-mediated o1 over oral o0. Letting the machine compose (u1) moves spoken thought s0 into machine-mediated writing s1 (0.60), stepping back and editing (u2) converts s1 into analytical distance s2 (0.58), and dictating freely (u0) sustains analytical distance from s2 (0.76) while looping raw speech from s0 (0.72).

### Policy reading

Design intent: let the machine compose when belief favors spoken thought s0, step back and edit when belief favors machine-mediated writing s1, and dictate freely once analytical distance s2 is established, returning to composition or editing when dictation, over-editing, or machine rewriting pulls the thought back toward mediation or speech. Observed seed-0 illustrative rollout: observations 001220112201 and actions [1,2,2,0,0,2,2,2,0,0,2,2] with counts u0/dictate=4, u1/compose=1, u2/edit=7 (max single-action share 0.583, preference gain 0.464); all seeds 0-4 pass thresholds in the v5 matrices.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Dictate freely = 4; u1 Let the machine compose = 1; u2 Step back and edit = 7 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.808 |
| Max single-action share | 0.583 |
| Preference gain | +0.464 |
| Mean chosen expected utility (EU) | 0.808 |
| Mean chosen information gain (IG) | 0.304 |
| Mean chosen neg-EFE | 1.112 |
| Policy entropy (normalized mean) | 0.061 |
| Belief entropy, initial → final | 0.385 → 0.871 (reduction -0.486) |
| EFE recomputation max abs error | 1.31e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.464 > 0); EFE-consistency check met (max |Δneg-EFE| 1.31e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +0.632 | +0.464 |
| Mean chosen EU (raw nats) | 0.799 | 0.808 |
| Mean chosen IG | 0.180 | 0.304 |

Per-model analysis: [`evidence/active_inference/M46.json`](../../evidence/active_inference/M46.json). Recomputed from `evidence/models/M46/extracted.json`, `evidence/models/M46/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.600); normalized action entropy 0.579–0.836 (mean 0.736); preference gain +0.464–+1.831 (mean +1.111); max action share 0.500–0.667 (mean 0.567).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 4 / 1 / 7 | 3 | 0.808 | +0.464 | 0.583 | met |
| 1 | 7 / 0 / 5 | 2 | 0.618 | +1.306 | 0.583 | met |
| 2 | 6 / 1 / 5 | 3 | 0.836 | +0.964 | 0.500 | met |
| 3 | 5 / 1 / 6 | 3 | 0.836 | +0.989 | 0.500 | met |
| 4 | 8 / 0 / 4 | 2 | 0.579 | +1.831 | 0.667 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Dictate freely | u1 — Let the machine compose | u2 — Step back and edit |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 69 (29.9%) | 31 (13.4%) | 131 (56.7%) |
| Best-IG grid points | 53 | 10 | 168 |
| Observed seed-0 action counts | 4 | 1 | 7 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.867); grid-optimal actions: u0 (Dictate freely), u1 (Let the machine compose), u2 (Step back and edit); observed seed-0 actions: u0 (Dictate freely), u1 (Let the machine compose), u2 (Step back and edit); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.191 | 0.113 | -0.078 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.787 | 0.636 | -0.151 |
| Preference range `max C - min C` (raw nats) | 3.300 | 4.100 | +0.800 |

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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An illustrative voice-first writer or thinker choosing how to dictate, let the machine compose, or step back and edit while working in the fourth age of orality. The essay is a cultural prediction about 'we' and names no individual decision maker; this actor is an illustrative stand-in for the people it describes.
- **Preference (`C`):** C=(-1.8, 0.4, 2.3) favors o2 analytical signal over o1 machine-mediated signal over o0 raw oral signal, reflecting the essay's attention to writing's analytical distance while valuing machine-mediated speech above unshaped oral looping.
- **Dynamics (`B`):** B is stage-matched to the thought loop with over-action backfires. Dictating freely (u0) loops raw spoken thought at s0 (0.72, s1 0.20, s2 0.08), re-oralizes machine-mediated writing from s1 (s0 0.34, s1 0.50, s2 0.16), and sustains analytical distance from s2 (0.76, s1 0.16, s0 0.08) as a literate mind stays literate when it talks (Milton). Letting the machine compose (u1) converts spoken thought s0 into machine-mediated writing s1 (0.60, s0 0.24, s2 0.16), sustains mediation from s1 (0.58, s2 0.26, s0 0.16), and flattens analytical s2 back toward mediation (s1 0.48, s2 0.42, s0 0.10). Stepping back and editing (u2) rarely creates distance from raw speech s0 (0.56 stays s0, s1 0.32, s2 0.12), converts machine-mediated writing s1 to analytical distance s2 (0.58, s1 0.34, s0 0.08), and over-edits analytical s2 toward mediation (s1 0.42, s2 0.50, s0 0.08).
- **Prior (`D`):** D=(0.68, 0.20, 0.12) starts mostly in spoken thought s0 because the essay observes that more prompting and writing happen by voice as speech becomes writing, while allowing machine-mediated and analytically distanced states that must be inferred.
- **Key tradeoff:** The ease of thinking out loud and letting the machine compose fresh performances versus the discipline of stepping back to edit and preserve writing's analytical distance; dictation loops raw speech and can re-oralize mediation, machine composition flattens analytical voice, and over-editing re-flattens finished work, while a literate mind can sustain distance even while dictating.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Spoken thought | Thought is spoken aloud in additive, redundant, looping speech without literate shaping, echoing Ong's description of oral cultures. |
| 1 | Machine-mediated writing | Speech is routed through the machine, which absorbs the written record and composes or transforms it into writing, audio, or a fresh formulaic performance. |
| 2 | Analytically distanced writing | Thought is stepped back from and shaped into sharper, more crystalline writing through literate discipline, as in the essay's Milton example. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Oral signal | The output is raw, looping speech or dictation with little structure, though a transcript can partly read as composed. |
| 1 | Machine-mediated signal | The output bears the machine's composition from the written record, sounding spontaneous like speech while remaining formulaic mediation. |
| 2 | Analytical signal | The output shows step-back distance, structure, and literate precision, though it can retain conversational cadence. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Dictate freely | Speak or prompt out loud; from raw spoken thought this loops orally, from machine-mediated writing it re-oralizes, but once analytical distance is established a literate mind can keep its structure while dictating, as the essay notes Milton did. |
| 1 | Let the machine compose | Use the model to transcribe, compose, or turn text into audio, producing a fresh performance each time; turns speech into machine-mediated writing but flattens an analytically distanced voice back toward formula. |
| 2 | Step back and edit | Apply writing's discipline and analytical distance to shape speech into crystalline writing; converts machine-mediated writing into analytical distance but over-editing re-flattens finished work. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

The essay draws on Walter Ong's Orality and Literacy to contrast primary orality (no writing; Homer's bards rebuilding performance from stock phrases and epithets) with secondary orality (radio, television, telephone speech resting on the apparatus of print), then notes 1990s claims of tertiary orality based on computer-mediated text such as instant messaging. It argues 2027 enters a fourth age where the third era's writing-behaving-like-speech flips into speech becoming writing by way of the machine: people prompt and write by voice, dictation is additive, redundant, and looping like oral traits, machines absorb the written record and compose fresh formulaic performances, people listen more to papers as podcasts or audiobooks, more thinking happens out loud, and the old worry returns that losing writing's discipline erodes analytical distance—though Milton dictated Paradise Lost and literate minds stay literate when they talk. The model formalizes an illustrative voice-first writer/thinker choosing dictate, machine compose, or step-back edit under hidden spoken, machine-mediated, or analytically distanced form; it compresses four oralities and listening behavior into three states and omits long historical change and direct measures of cognition.

### Modeling choices

- Decision maker is an illustrative voice-first writer or thinker standing in for the essay's 'we', because the essay is a cultural prediction with no named actor; the stand-in operationalizes mode choices.
- States spoken thought, machine-mediated writing, and analytically distanced writing capture the essay's oral-loop, machine-composition, and literate-distance contrast; three states are the minimum to represent the main modes and Milton caveat.
- Observations oral, machine-mediated, and analytical signals are asymmetric because transcripts look composed, machine composition sounds oral/spontaneous, and analytical writing can retain conversational cadence.
- Actions dictate freely, let the machine compose, and step back and edit directly match the essay's modes; B encodes oral looping, fresh formulaic composition, over-compose/over-edit flattening, and literate dictation sustaining distance.
- C ranks analytical signal over machine-mediated over oral signal to reflect the essay's valuation of analytical distance while valuing mediation over raw looping; D starts mostly spoken thought, E carries voice-first habit, and 12 steps capture short thought loops.

### Parameter rationale

- A entries are authored illustrative priors, never fitted or estimated: spoken thought s0 emits oral o0 0.54, transcript-like o1 0.34, structured o2 0.12; machine-mediated s1 emits oral-sounding o0 0.28, mediated o1 0.64, analytic-looking o2 0.08; analytical s2 emits o2 0.82, o1 0.16, o0 0.02 after the v5 refinement.
- B mechanisms are authored illustrative priors: dictate u0 loops s0 .72 (s1 .20, s2 .08), re-oralizes s1 to s0 .34/s1 .50/s2 .16, and sustains s2 .76 (s1 .16, s0 .08); compose u1 converts s0 to s1 .60 (s0 .24, s2 .16), sustains s1 .58 (s2 .26, s0 .16), and flattens s2 to s1 .48/s2 .42/s0 .10; edit u2 stalls s0 .56, converts s1 to s2 .58 (s1 .34, s0 .08), and over-edits s2 to s1 .42/s2 .50/s0 .08.
- C=(-1.8, 0.4, 2.3) magnitudes are authored to encode analytical distance as most preferred, machine mediation as moderately positive, and raw oral looping as negative; D=(0.68, 0.20, 0.12) encodes a voice-first start; E=(0.42, 0.36, 0.22) encodes dictate/compose habit; all illustrative rather than estimated.
- The 12-step horizon is an authored convenience for a short prompt-dictate-compose-edit loop; it does not model long historical shifts in orality, listening hours, or cognitive skill development.

### Empirical anchors

- Share of prompting and writing done by voice versus typed input, and how voice-first workflows change revision and editing frequency.
- Measured analytical structure, coherence, or reflection in voice-derived versus typed texts with and without machine composition or editing support, to test whether composing really flattens distance.
- Consumption of audio formats (papers as podcasts, audiobooks) and comprehension/retention relative to reading, to test the essay's listening shift.
- Transcript redundancy/looping measures, time spent in step-back editing, and subjective sense of analytical distance or planning quality in voice-first workflows.

### Rival explanations

- Voice may be mainly an input modality while thinking and editing remain silent text, so a three-state cognitive loop overstates change; the model observes output form rather than internal cognition.
- Machine composition could scaffold analytical distance through summaries, outlines, or fact-checking rather than flattening it; the model currently assumes compose pulls s2 toward mediation s1.
- Tertiary text orality may persist, or voice adoption may be driven by speed and accessibility rather than a new oral age; the model compresses long cultural history into short episodes.

### Policy reading

The policy implies that a literate voice-first thinker should compose when thought is raw speech, step back to edit when mediation dominates, and dictate freely once analytical distance exists, preserving literate structure through the machine rather than treating transcription as the whole task. For tool builders this argues for voice interfaces that expose and support step-back editing, structure, and listening/reading connections. These implications break down if machine composition scaffolds rather than erodes analytical distance, if voice adoption is purely a speed/accessibility convenience, if comprehension from listening differs materially from writing, or if educational and literate training changes the underlying transitions.

### Revision conditions

- If comparative studies show voice-derived texts match or exceed typed analytical quality when model composition/editing support is present, revise A/B or allow compose to support s2.
- If most users mainly speak prompts and silently edit or read afterwards, restructure states/actions around mixed multimodal workflows rather than one oral-literate loop.
- If listening/audio consumption dominates writing practice, add a listening/comprehension state or observation rather than folding it into machine mediation.
- If Ong's orality categories map poorly onto AI writing workflows, revise the theoretical framing and state space instead of forcing a three-state historical ladder.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `voice_input_signal` | `information` | Upstream observation of spoken prompts, dictation, or voice-first thought entering the machine. |
| `listening_mode_signal` | `attention` | Observation of whether material is being converted to audio and consumed by listening. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `thought_mode_action` | `option` | The chosen thought-loop action (dictate, let the machine compose, or step back and edit) that downstream models can treat as an observation. |
| `analytical_distance_signal` | `outcome` | A signal of whether the output retains analytical distance and literate structure. |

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

- This is a coarse 3x3x3 categorical POMDP, revised in v4/v5 to encode the fourth-age oral/literate loop with over-compose and over-edit backfires and sharper signal readouts; it is not an empirical forecast or a test of the thesis.
- The source essay is a cultural prediction about 'we' and society and names no individual decision maker; the writer or thinker is an illustrative stand-in used to operationalize the choice between speech, machine composition, and editing, not a claim about a specific person or product.
- The model compresses Ong's primary, secondary, and tertiary oralities, listening shifts such as podcasts and audiobooks, and the essay's historical examples into three states and three actions; it does not model a long historical transition.
- Preference ordering favors analytical distance, but the essay notes the worry is old and that Milton dictated Paradise Lost; free dictation sustains s2 from s2 while looping at s0, and the model does not settle that debate.
- The v5.0.0 enrichment sharpens A's oral versus machine-mediated readouts and adds a structured scholarship rationale; matrix entries remain illustrative priors and exact t=0/t=1 worked values are generated in evidence.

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
