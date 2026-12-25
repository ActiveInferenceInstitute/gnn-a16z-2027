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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.896739, 0.0939441, 0.00931677)
\qquad \text{(M46.1)}
$$

**M46.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.66, 0.22, 0.12)
\qquad \text{(M46.2)}
$$

**M46.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-1.9, 0.1, 1.9)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.4, 0.36, 0.24)
\qquad \text{(M46.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Oral signal” (index 0, C = -1.900); the prior is `D = (0.6600, 0.2200, 0.1200)` and the posterior after that observation is `q0 = (0.8967, 0.0939, 0.0093)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.623. Values are copied from [`evidence/worked_examples/M46.json`](../../evidence/worked_examples/M46.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Dictate freely | (0.728, 0.199, 0.073) | (0.556, 0.313, 0.131) | -0.777 | +0.184 | -0.593 | 0.400 | 5.41e-05 | yes (max \|Δ\| = 3.51e-07) |
| **u1 — Let the machine compose** (selected) | (0.277, 0.622, 0.101) | (0.335, 0.437, 0.228) | -0.159 | +0.187 | +0.028 | 0.360 | 0.9965 | yes (max \|Δ\| = 5.46e-08) |
| u2 — Step back and edit | (0.616, 0.252, 0.132) | (0.492, 0.322, 0.186) | -0.550 | +0.249 | -0.301 | 0.240 | 0.0035 | yes (max \|Δ\| = 1.49e-08) |

Highest policy probability at t = 0: u1 — Let the machine compose, `q(π=u1) = 0.9965`, with EU = -0.159, IG = +0.187, and neg-EFE = +0.028 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Let the machine compose (matches highest-probability action: yes). Max |Δneg-EFE| = 3.51e-07; max |Δq(π)| = 5.46e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Let the machine compose”) and observation `o0` (“Oral signal”), the predicted next state is `p1 = (0.2775, 0.6219, 0.1006)`, the unnormalized update is `(0.1942, 0.1368, 0.0040)`, and the posterior is `q1 = (0.5797, 0.4083, 0.0120)`. PyMDP's committed `simulation.beliefs[1]` is `(0.5797, 0.4083, 0.0120)`, with maximum absolute error 3.65e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The thinker cannot directly observe whether thought is still raw spoken thought (s0), machine-mediated writing (s1), or analytically distanced writing (s2), and must infer it from noisy oral (o0), machine-mediated (o1), and analytical (o2) signals. The form is uncertain because oral and machine-mediated signals are easily confused (spoken thought leaks into o1 and machine composition leaks into o0), while analytical signals arrive only after editing or sustained literate dictation.

### Epistemic value

Information gain is modest and secondary here. On a 21x21 simplex grid, free dictation u0 is IG-maximal on 126 beliefs and step-back editing u2 on 97, while letting the machine compose u1 is IG-maximal on only 8 (mean IG 0.29 for u0, 0.30 for u2, and 0.23 for u1). At the prior D=(0.66, 0.22, 0.12), IG is 0.320 for u2, 0.272 for u0, and 0.214 for u1. Composing from spoken thought is selected for pragmatic EU gain (moving o0 toward o1), not because composing is the highest-information action; information gain is a secondary term that keeps editing in play under ambiguity.

### Pragmatic value

C=(-1.9, 0.1, 1.9) prefers analytical signal o2 over machine-mediated o1 over oral o0. Letting the machine compose (u1) moves spoken thought s0 into machine-mediated writing s1 (0.62), stepping back and editing (u2) converts s1 into analytical distance s2 (0.58), and dictating freely (u0) sustains analytical distance from s2 (0.80), while free dictation from s0 loops orally (0.78). At pure hidden states the neg-EFE argmax is u1 at s0, u2 at s1, and u0 at s2.

### Policy reading

Design intent: let the machine compose (u1) when belief favors spoken thought s0, step back and edit (u2) when belief favors machine-mediated writing s1, and dictate freely (u0) once belief favors analytically distanced writing s2, switching back when dictation or over-editing slips toward s1 or s0. Observed seed-0 rollout: the trace is u1,u2,u0,u2,u0,u2,u1,u2,u0,u0,u2,u1 with counts u0/u1/u2 = 4/3/5, using all three actions and distinct from the craft-loop model. The policy starts with compose from the spoken-thought prior (p(u1)=0.847 at D), edits when machine-mediated signals appear, dictates freely when analytical signals establish s2, and returns to compose or edit after slips; preference gain is positive across seeds 0-4 (0.32 to 1.92).

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Dictate freely = 4; u1 Let the machine compose = 3; u2 Step back and edit = 5 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.981 |
| Max single-action share | 0.417 |
| Preference gain | +0.323 |
| Mean chosen expected utility (EU) | 0.386 |
| Mean chosen information gain (IG) | 0.258 |
| Mean chosen neg-EFE | 0.644 |
| Policy entropy (normalized mean) | 0.308 |
| Belief entropy, initial → final | 0.331 → 0.639 (reduction -0.308) |
| EFE recomputation max abs error | 3.51e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.417 ≤ 0.8); preference-gain check met (PG +0.323 > 0); EFE-consistency check met (max |Δneg-EFE| 3.51e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.417 (met) |
| Normalized action entropy | 0.000 | 0.981 |
| Preference gain (raw nats) | +0.632 | +0.323 |
| Mean chosen EU (raw nats) | 0.799 | 0.386 |
| Mean chosen IG | 0.180 | 0.258 |

Per-model analysis: [`evidence/active_inference/M46.json`](../../evidence/active_inference/M46.json). Recomputed from `evidence/models/M46/extracted.json`, `evidence/models/M46/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.618–0.981 (mean 0.841); preference gain +0.323–+1.923 (mean +1.130); max action share 0.417–0.583 (mean 0.483).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 4 / 3 / 5 | 3 | 0.981 | +0.323 | 0.417 | met |
| 1 | 5 / 1 / 6 | 3 | 0.836 | +1.140 | 0.500 | met |
| 2 | 5 / 2 / 5 | 3 | 0.936 | +0.973 | 0.417 | met |
| 3 | 6 / 1 / 5 | 3 | 0.836 | +1.290 | 0.500 | met |
| 4 | 7 / 0 / 5 | 2 | 0.618 | +1.923 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Dictate freely | u1 — Let the machine compose | u2 — Step back and edit |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 45 (19.5%) | 55 (23.8%) | 131 (56.7%) |
| Best-IG grid points | 126 | 8 | 97 |
| Observed seed-0 action counts | 4 | 3 | 5 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.894); grid-optimal actions: u0 (Dictate freely), u1 (Let the machine compose), u2 (Step back and edit); observed seed-0 actions: u0 (Dictate freely), u1 (Let the machine compose), u2 (Step back and edit); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.191 | 0.085 | -0.106 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.787 | 0.602 | -0.186 |
| Preference range `max C - min C` (raw nats) | 3.300 | 3.800 | +0.500 |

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
- **Preference (`C`):** C=(-1.9, 0.1, 1.9) favors o2 analytical signal over o1 machine-mediated signal over o0 raw oral signal, reflecting the essay's attention to writing's analytical distance.
- **Dynamics (`B`):** B is stage-matched to the thought loop. Dictating freely (u0) loops raw spoken thought at s0 (0.78), regresses from machine-mediated writing s1 toward speech (s0 0.30, s1 0.58, s2 0.12), and sustains analytical distance from s2 (0.80, with small slips to s1 0.15 and s0 0.05), as the essay notes Milton dictated Paradise Lost. Letting the machine compose (u1) converts spoken thought s0 into machine-mediated writing s1 with 0.62 (stays s0 0.30, s2 0.08), mostly holds mediation from s1 (0.66) while producing structure s2 (0.26), and pulls an analytical draft from s2 back toward machine mediation (s1 0.42, s2 0.48, s0 0.10). Stepping back and editing (u2) rarely creates analytical distance from raw speech s0 (stays s0 0.68), converts machine-mediated writing s1 to analytical distance s2 with 0.58 (s1 0.36, s0 0.06), and over-edits analytical work from s2 toward mediation (s1 0.32, s2 0.62, s0 0.06).
- **Prior (`D`):** D=(0.66, 0.22, 0.12) starts mostly in spoken thought s0 because the essay observes that more prompting and writing happen by voice as speech becomes writing.
- **Key tradeoff:** The ease of thinking out loud and letting the machine compose versus the discipline of stepping back to edit and preserve writing's analytical distance; the model also trades immediate analytical gains against modest information gain, while the essay's Milton point is encoded as free dictation sustaining s2 for a literate mind.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Spoken thought | Thought is spoken aloud in additive, redundant, looping speech without literate shaping. |
| 1 | Machine-mediated writing | Speech is routed through the machine, which composes and transforms it into writing or audio. |
| 2 | Analytically distanced writing | Thought is stepped back from and shaped into sharper, more crystalline writing. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Oral signal | The output is raw, looping speech or dictation with little structure. |
| 1 | Machine-mediated signal | The output bears the machine's composition from the written record, mixing speech and writing. |
| 2 | Analytical signal | The output shows step-back distance, structure, and literate precision. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Dictate freely | Speak or prompt out loud; from raw spoken thought this loops orally, but once analytical distance is established a literate mind can keep its structure while dictating, as the essay notes Milton did. |
| 1 | Let the machine compose | Use the model to transcribe, compose, or turn text into audio, producing a fresh performance each time. |
| 2 | Step back and edit | Apply writing's discipline and analytical distance to shape speech into crystalline writing. |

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

- This is a coarse 3x3x3 categorical POMDP, remediated in the v3 pass to make the thought loop state-contingent and narrative-aligned, including free dictation sustaining analytical distance for a literate mind; it is not an empirical forecast or a test of the thesis.
- The source essay is a cultural prediction about 'we' and society and names no individual decision maker; the writer or thinker is an illustrative stand-in used to operationalize the choice between speech, machine composition, and editing, not a claim about a specific person or product.
- The model compresses the essay's four oralities, Ong's history, and the listening shift into three states and three actions; it does not model a long historical transition.
- Preference ordering favors analytical distance, but the essay also notes that the worry is old and that Milton dictated Paradise Lost; free dictation sustains s2 from s2 while looping at s0, and the model does not settle that debate.
- Composing (u1) is selected primarily on pragmatic EU even though it is not the global information-gain maximizer; matrix entries are illustrative priors, not measured estimates of writing quality, and diagnostics come from seeded illustrative rollouts (seeds 0-4 checked), not empirical estimates.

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
