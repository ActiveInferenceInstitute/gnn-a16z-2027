<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M14 — Model the scientist, not just the science: AI learns to do R&D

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
| Code | `M14` |
| Number | 14 |
| GNN model name | Scientist-Trace R&D Learner |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Life, Reengineered |
| Title | Model the scientist, not just the science: AI learns to do R&D |
| Contributors | Lisha Li |
| Contributor team | Infra |
| Source heading | Lisha Li, Infra: Model the scientist, not just the science: AI learns to do R&D |
| Source | [source anchor](https://www.a16z.news/i/229501557/lisha-li-infra-model-the-scientist-not-just-the-science-ai-learns-to-do-r-and-d) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 14 (M14) — Scientist-Trace R&D Learner: six-panel evidence figure](../../manuscript/figures/models/M14.png)

**Model 14 (M14) — Scientist-Trace R&D Learner.** Six-panel evidence figure for the Big Idea “Model the scientist, not just the science: AI learns to do R&D” (Lisha Li; Life, Reengineered), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M14/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (4 action slices u0–u3; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_capability(3: nature_only/trace_apprentice/closed_loop) × s_lab_feedback(2: bottlenecked_lab/feedback_rich_program); o0–o5 = joint observations over o_outcome(3: physical_bottleneck/trace_progress/outcome_gain) × o_instrumentation(2: sparse_logs/rich_traces); u0 = Model nature only; u1 = Collect expert traces; u2 = Run closed-loop R&D; u3 = Instrument lab and grade traces. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M14.png) · [vector PDF](../../manuscript/figures/models_pdf/M14.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M14/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M14/simulation.json`. Numbers (M14.1)–(M14.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M14

These equations instantiate the shared family definitions for **M14: Scientist-Trace R&D Learner** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_capability (R&D model capability, 3 levels)`; `s_lab_feedback (Lab feedback environment, 2 levels)`; `o_outcome (R&D outcome readout, 3 levels)`; `o_instrumentation (Lab instrumentation signal, 2 levels)`; `u_0 = Model nature only`; `u_1 = Collect expert traces`; `u_2 = Run closed-loop R&D`; `u_3 = Instrument lab and grade traces`

**M14.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 4 actions are `Model nature only`, `Collect expert traces`, `Run closed-loop R&D`, and `Instrument lab and grade traces`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.269289, 0.288523, 0.18754, 0.0686531, 0.162294, 0.0237001)
\qquad \text{(M14.1)}
$$

**M14.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.392, 0.168, 0.182, 0.078, 0.126, 0.054)
\qquad \text{(M14.2)}
$$

**M14.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.9, -1.85, -0.35, 0.7, 1.8, 2.85)
\qquad \text{(M14.3)}
$$

**M14.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M14.4)}
$$

**M14.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{3} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.46, 0.26, 0.18, 0.1)
\qquad \text{(M14.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “physical_bottleneck × rich_traces” (index 1, C = -1.850); the prior is `D = (0.3920, 0.1680, 0.1820, 0.0780, 0.1260, 0.0540)` and the posterior after that observation is `q0 = (0.2693, 0.2885, 0.1875, 0.0687, 0.1623, 0.0237)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.766. Values are copied from [`evidence/worked_examples/M14.json`](../../evidence/worked_examples/M14.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Model nature only | (0.343, 0.235, 0.148, 0.080, 0.132, 0.062) | (0.324, 0.178, 0.144, 0.151, 0.082, 0.121) | -0.723 | +0.236 | -0.486 | 0.460 | 4.90e-07 | yes (max \|Δ\| = 6.16e-08) |
| **u1 — Collect expert traces** (selected) | (0.068, 0.125, 0.210, 0.364, 0.090, 0.143) | (0.137, 0.164, 0.126, 0.276, 0.069, 0.228) | +0.224 | +0.232 | +0.456 | 0.260 | 0.9756 | yes (max \|Δ\| = 1.54e-07) |
| u2 — Run closed-loop R&D | (0.184, 0.257, 0.118, 0.136, 0.149, 0.156) | (0.236, 0.179, 0.125, 0.182, 0.078, 0.199) | -0.221 | +0.283 | +0.062 | 0.180 | 0.0012 | yes (max \|Δ\| = 4.92e-08) |
| u3 — Instrument lab and grade traces | (0.073, 0.347, 0.072, 0.302, 0.042, 0.164) | (0.180, 0.187, 0.112, 0.232, 0.067, 0.223) | +0.013 | +0.269 | +0.282 | 0.100 | 0.0232 | yes (max \|Δ\| = 1.59e-07) |

Highest policy probability at t = 0: u1 — Collect expert traces, `q(π=u1) = 0.9756`, with EU = +0.224, IG = +0.232, and neg-EFE = +0.456 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Collect expert traces (matches highest-probability action: yes). Max |Δneg-EFE| = 1.59e-07; max |Δq(π)| = 9.11e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Collect expert traces”) and observation `o0` (“physical_bottleneck × sparse_logs”), the predicted next state is `p1 = (0.0684, 0.1245, 0.2100, 0.3640, 0.0902, 0.1429)`, the unnormalized update is `(0.0414, 0.0389, 0.0309, 0.0118, 0.0130, 0.0009)`, and the posterior is `q1 = (0.3024, 0.2839, 0.2259, 0.0862, 0.0949, 0.0067)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3024, 0.2839, 0.2259, 0.0862, 0.0949, 0.0067)`, with maximum absolute error 2.74e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The R&D lead must infer the joint state of s_capability (nature_only, trace_apprentice, closed_loop) and s_lab_feedback (bottlenecked_lab, feedback_rich_program) from o_outcome (physical_bottleneck, trace_progress, outcome_gain) and o_instrumentation (sparse_logs, rich_traces). Outcome gains can be confounded in nature-only states, and even closed-loop runners hit bottlenecks when feedback is poor.

### Epistemic value

Trace collection, lab instrumentation, and closed-loop runs produce different factor mixtures: instrumentation probes lab feedback and trace richness, trace collection separates apprentice capability, and closed-loop trials test conversion when feedback is rich. Exact modality information gain is recomputed from the factored matrices in evidence rather than assumed.

### Pragmatic value

C_outcome = (-2.3, 0.25, 2.4) and C_instrumentation = (-0.6, 0.45) reward outcome gains and rich traces while penalizing bottlenecks and sparse logs. Trace collection is pragmatic from nature-only capability, instrumentation builds the feedback environment, closed-loop runs convert trace_apprentice when feedback is rich, and nature modeling consolidates closed_loop; E = (0.46, 0.26, 0.18, 0.10) favors nature modeling.

### Policy reading

The intended investment path builds lab instrumentation and expert traces first, runs closed-loop R&D when apprentice capability and feedback are credible, and consolidates mechanisms with nature modeling once loops generate new data, falling back to trace collection if capability decays. Premature closed-loop R&D from nature-only or repeated loops without feedback are diagnostic failures; exact seed traces and worked values are generated in evidence/worked_examples/M14.json and the manuscript table.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Model nature only = 0; u1 Collect expert traces = 5; u2 Run closed-loop R&D = 4; u3 Instrument lab and grade traces = 3 |
| Distinct actions (of 4, descriptive) | 3 |
| Normalized action entropy | 0.777 |
| Max single-action share | 0.417 |
| Preference gain | +0.858 |
| Mean chosen expected utility (EU) | 0.605 |
| Mean chosen information gain (IG) | 0.247 |
| Mean chosen neg-EFE | 0.853 |
| Policy entropy (normalized mean) | 0.223 |
| Belief entropy, initial → final | 0.889 → 0.677 (reduction +0.212) |
| EFE recomputation max abs error | 2.66e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.417 ≤ 0.8); preference-gain check met (PG +0.858 > 0); EFE-consistency check met (max |Δneg-EFE| 2.66e-07 ≤ 0.01); distinct-actions descriptive = 3/4 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 4) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.750 (met) | 0.417 (met) |
| Normalized action entropy | 0.512 | 0.777 |
| Preference gain (raw nats) | +0.742 | +0.858 |
| Mean chosen EU (raw nats) | 0.705 | 0.605 |
| Mean chosen IG | 0.257 | 0.247 |

Per-model analysis: [`evidence/active_inference/M14.json`](../../evidence/active_inference/M14.json). Recomputed from `evidence/models/M14/extracted.json`, `evidence/models/M14/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.640–0.792 (mean 0.720); preference gain +0.716–+2.453 (mean +1.396); max action share 0.333–0.583 (mean 0.483).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 5 / 4 / 3 | 3 | 0.777 | +0.858 | 0.417 | met |
| 1 | 0 / 1 / 4 / 7 | 3 | 0.640 | +1.849 | 0.583 | met |
| 2 | 0 / 3 / 3 / 6 | 3 | 0.750 | +1.103 | 0.500 | met |
| 3 | 0 / 4 / 4 / 4 | 3 | 0.792 | +0.716 | 0.333 | met |
| 4 | 0 / 1 / 4 / 7 | 3 | 0.640 | +2.453 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Model nature only | u1 — Collect expert traces | u2 — Run closed-loop R&D | u3 — Instrument lab and grade traces |
| --- | ---: | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 120 (51.9%) | 38 (16.5%) | 73 (31.6%) |
| Best-IG grid points | 42 | 3 | 154 | 32 |
| Observed seed-0 action counts | 0 | 5 | 4 | 3 |

`n_optimal_actions = 3/4` (normalized simplex action entropy 0.722); grid-optimal actions: u1 (Collect expert traces), u2 (Run closed-loop R&D), u3 (Instrument lab and grade traces); observed seed-0 actions: u1 (Collect expert traces), u2 (Run closed-loop R&D), u3 (Instrument lab and grade traces); unused in seed 0: u0 (Model nature only); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 3 of 4 actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.212 | 0.149 | -0.063 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.716 | 0.610 | -0.106 |
| Preference range `max C - min C` (raw nats) | 3.500 | 5.750 | +2.250 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

AI for science should complement modeling nature with models trained on traces of how expert scientists actually run iterative R&D, because those traces capture expert judgment and experimental outcomes provide direct feedback, making frontier models substantially better at running R&D.

### Request or prediction

Predicts that in 2027 frontier models will get substantially better at running R&D, with gains showing up in higher semiconductor fab yields and shorter drug discovery cycles, and argues for collecting and training on long sequences of expert R&D traces.

### Source excerpt

> There’s a complementary path: model the scientist, not just the science. Breakthroughs come out of long, iterative R&D programs, from advanced manufacturing to drug development.

Source: [Lisha Li, Infra: Model the scientist, not just the science: AI learns to do R&D](https://www.a16z.news/i/229501557/lisha-li-infra-model-the-scientist-not-just-the-science-ai-learns-to-do-r-and-d) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Modeling nature alone is bottlenecked by slow, expensive physical experiments that limit data collection and verification speed.
2. Expert R&D work leaves traces in electronic lab notebooks, process and instrument logs, and simulation records that capture how scientists interpret results and change course.
3. Training models on long sequences of expert work and feedback, as in coding, teaches expert judgment, while experimental outcomes provide direct feedback and expert grading expands usable data.
4. Better R&D-performing models shorten drug discovery cycles and raise fab yields, and the resulting productive R&D generates more data that deepens physical-world models in a reinforcing loop.

### Bottleneck

Collecting expert R&D traces is costlier than collecting code, and the physical world still limits how fast experiments and verification can run.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** An R&D platform or AI-for-science lead choosing among nature-only modeling, expert-trace collection, closed-loop R&D, and lab instrumentation/expert grading.
- **Preference (`C`, modality log-preferences):** C_outcome = (-2.3, 0.25, 2.4) ranks outcome_gain above trace_progress above physical_bottleneck, and C_instrumentation = (-0.6, 0.45) penalizes sparse logs and rewards rich traces; composed C sums both modality vectors.
- **Dynamics (`B`, factor transitions):** B_capability (4 action slices of 3x3) and B_lab_feedback (4 slices of 2x2) encode a sequence with consolidation and feedback dependencies. Model nature u[0] traps nature_only (0.84), erodes trace->nature (0.34), and consolidates closed_loop (0.62) while neglecting lab feedback (rich->bottlenecked 0.40); trace collection u[1] opens nature->trace (0.60) and supports feedback-rich programs (0.54); closed-loop u[2] stalls from nature (0.70), converts trace->closed (0.74), and erodes closed without new modeling (closed->trace 0.46); instrumentation u[3] deepens trace_apprentice (0.66), supports closed_loop (0.54), and builds feedback-rich programs best (bottlenecked->rich 0.76).
- **Prior (`D`, factor priors):** D_capability = (0.56, 0.26, 0.18) starts mostly in nature-only modeling with a trace-trained tail, and D_lab_feedback = (0.70, 0.30) starts mostly bottlenecked, matching the current default and the slower physical feedback loop.
- **Habit (`E`, action prior):** E = (0.46, 0.26, 0.18, 0.10) over Model nature only, Collect expert traces, Run closed-loop R&D, and Instrument lab and grade traces favors familiar nature modeling while giving trace/closed-loop work meaningful but smaller habit weight.
- **Key tradeoff:** Expert traces and instrumentation are costlier than natural-world data and physical experiments remain slow, but closed-loop R&D stalls without process knowledge and erodes without new modeling; nature modeling traps early capability yet consolidates mechanisms once loop outcomes accumulate.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_capability` | R&D model capability | 3 | nature_only / trace_apprentice / closed_loop | Whether the model is nature-only, a trace-trained R&D apprentice, or a closed-loop R&D runner. |
| 1 | `s_lab_feedback` | Lab feedback environment | 2 | bottlenecked_lab / feedback_rich_program | Whether physical experiments are bottlenecked with sparse feedback or run in a feedback-rich R&D program with logged outcomes. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_outcome` | R&D outcome readout | 3 | physical_bottleneck / trace_progress / outcome_gain | Observed readout: physical-experiment bottleneck, trace-trained progress, or R&D outcome gains such as fab yields or shorter drug cycles. |
| 1 | `o_instrumentation` | Lab instrumentation signal | 2 | sparse_logs / rich_traces | Observed instrumentation/trace stream: sparse notebook or instrument logs versus rich expert trace and outcome logs. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Expert trace corpus | `resource` | Long sequences of expert R&D work from notebooks, process logs, and simulations used to train process judgment. | State factor s_capability=trace_apprentice, observation o_instrumentation=rich_traces, and action u[1] Collect expert traces. |
| Electronic lab notebook log | `instrument` | Recorded experiments, instrument runs, interpretations, and course changes that make expert work trainable. | o_instrumentation sparse_logs/rich_traces and lab-feedback transitions in B_lab_feedback. |
| Expert grading queue | `feedback` | Human expert grading of model-proposed R&D steps that expands usable training data and feedback signal. | Action u[3] Instrument lab and grade traces improving B_lab_feedback and B_capability slices. |
| Physical experiment bottleneck | `constraint` | Slow, expensive experiments limit how much data can be collected and how quickly results can be verified. | State s_lab_feedback=bottlenecked_lab and o_outcome=physical_bottleneck readouts. |
| Fab yield and drug-cycle endpoint | `threshold` | Concrete R&D outcome gains such as higher semiconductor fab yields or shorter drug discovery cycles. | o_outcome=outcome_gain and C_outcome stakes (2.4). |
| Scientist-science feedback loop | `feedback` | More productive R&D generates data that uncovers mechanisms and deepens physical-world models, while better models accelerate R&D. | Joint closed_loop + feedback_rich_program states, B_capability u[2]/u[0] consolidation, and B_lab_feedback transitions. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Model nature only | Train foundation models on natural-world data such as proteins, materials, and cells; traps nature-only work and erodes trace skills but consolidates mechanisms once a loop runs. |
| 1 | Collect expert traces | Gather expert R&D traces from notebooks, instrument logs, and simulation records with expert grading and train on them. |
| 2 | Run closed-loop R&D | Deploy the model in iterative R&D programs and feed experimental outcomes back into training; converts apprentices but stalls without process knowledge and erodes without new modeling. |
| 3 | Instrument lab and grade traces | Fund lab instrumentation, logging, and expert grading so feedback-rich traces accumulate and the apprentice deepens. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Lisha Li's argument to model the scientist, not just the science: AI for science has focused on modeling nature such as proteins, materials, and cells, but that path is bottlenecked by slow, expensive experiments limiting data and verification. The complementary path collects traces of how expert scientists work through long iterative R&D programs, from advanced manufacturing to drug development, using simulations, experiments, interpretations, and reasons for changing course recorded in electronic lab notebooks, process and instrument logs, and simulation records. Like coding, training on long expert-work sequences with experimental outcomes as direct feedback and expert grading expanding usable data should improve R&D, showing up in fab yields and shorter drug cycles and creating a feedback loop where more productive R&D deepens physical understanding. The factored model separates model capability from lab feedback richness and abstracts specific architectures, data costs, and lab modalities.

### Modeling choices

- Decision maker is an R&D platform or AI-for-science lead choosing among nature modeling, expert-trace collection, closed-loop R&D, and lab instrumentation/expert grading.
- State factors separate s_capability (nature_only, trace_apprentice, closed_loop) from s_lab_feedback (bottlenecked_lab, feedback_rich_program), because the same model capability performs differently when experimental feedback is slow or rich.
- Observation modalities separate o_outcome (physical_bottleneck, trace_progress, outcome_gain) from o_instrumentation (sparse_logs, rich_traces), because outcome gains can be confounded while log richness is a different noisy signal.
- Four actions cover the essay's nature-modeling, trace-collection, closed-loop, and expert-grading/instrumentation mechanisms.
- C_outcome and C_instrumentation reward outcome gains and rich traces; D_capability starts nature-only and D_lab_feedback bottlenecked; E favors nature modeling; horizon 12 lets trace, instrumentation, and loop effects sequence.
- Factoring capability from lab feedback makes explicit why closed-loop R&D needs both process knowledge and feedback-rich experiments, and why instrumentation is a distinct investment; it remains a coarse stage model.

### Parameter rationale

- A_outcome and A_instrumentation are authored illustrative priors, never fitted estimates: outcome gains are confounded at 0.10-0.14 in nature-only states, closed_loop/feedback_rich reaches 0.76 outcome gains, while closed_loop/bottlenecked drops to 0.32.
- B_capability and B_lab_feedback encode mechanisms: nature modeling traps nature_only 0.84 but consolidates closed_loop 0.62; trace collection opens nature->trace 0.60; closed-loop converts trace->closed 0.74 but stalls from nature 0.70 and erodes closed->trace 0.46; instrumentation builds feedback-rich programs 0.76 and deepens trace 0.66.
- C_outcome = (-2.3, 0.25, 2.4) and C_instrumentation = (-0.6, 0.45) are authored stakes reflecting bottleneck costs and outcome/trace value, not measured ROI.
- D_capability = (0.56, 0.26, 0.18), D_lab_feedback = (0.70, 0.30), and E = (0.46, 0.26, 0.18, 0.10) are authored starting and habit priors, not fitted lab-productivity distributions; all numbers are qualitative illustrations.

### Empirical anchors

- Volume, coverage, and expert-graded quality of traces collected from electronic lab notebooks, instrument logs, and simulation records, and richness of feedback logs.
- Held-out expert R&D task performance and whether trace-trained models outperform nature-only baselines on interpretation and next-step judgment.
- Downstream outcomes such as semiconductor fab yield, drug discovery cycle time, experiment success rates, and whether experimental feedback changes the next proposed step.
- Cost/time of trace collection and expert grading, and whether closed-loop programs produce new mechanistic datasets improving physical-world prediction.

### Rival explanations

- Scaling nature models, active learning, or domain simulators with better experiment design could deliver most gains without process traces; the model cannot separate trace value from generic model scale.
- Fab-yield or drug-timeline gains may come from lab automation, robotics, or improved assays rather than expert-judgment models.
- Expert traces may be sparse, proprietary, or biased by documentation habits; the model assumes collected traces and logs contain usable judgment.
- Closed-loop degradation may reflect organizational habits or incentives rather than a need for nature-modeling consolidation; the B reversal is one interpretation.

### Policy reading

For research institutions and AI-for-science funders, the factored model implies investing in unglamorous infrastructure—instrumented labs, expert-trace capture, and expert grading—before or alongside closed-loop deployment, and using nature modeling to consolidate mechanisms once loop outcomes accumulate. It also implies not mistaking confounded outcome gains or rich logs for genuine R&D capability. These implications break down when proprietary data cannot be shared, experiments are too slow for closed-loop iteration, or expert work is too tacit to log; the POMDP is an investment heuristic, not a productivity forecast.

### Revision conditions

- Ablation studies showing expert process traces add no measurable value over nature-model scaling or outcome-only feedback should shrink u[1] and revise the capability factor.
- Empirical lab studies quantifying how trace collection, lab instrumentation, and expert grading change R&D outcomes or cycle time should replace illustrative A/B/C values.
- If data rights, privacy, or competitive secrecy prevent trace pooling, add explicit data-access and incentive factors rather than assuming trace collection is merely costly.
- If automation or robotic labs absorb the physical bottleneck, redesign the lab_feedback factor around data quality and hypothesis generation.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `expert_rnd_trace_stream` | `information` | Observation of o_instrumentation and o_outcome: expert R&D traces from notebooks, instrument logs, and simulation records plus experimental outcome feedback. |
| `experimental_outcome_feedback` | `evidence` | Observation of experimental results and expert grading that provide direct feedback on model-proposed R&D steps, mapped to o_outcome trace/outcome levels. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `rnd_capability_stage` | `capability` | Inferred capability and lab feedback states (nature-only, trace-trained, closed-loop; bottlenecked vs feedback-rich) that downstream lab and discovery models can consume. |
| `rnd_investment_choice` | `option` | Chosen investment action among Model nature only, Collect expert traces, Run closed-loop R&D, and Instrument lab and grade traces that downstream data and experiment planners can treat as observations. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Frontier models trained on expert R&D traces show measurable gains in running R&D programs, such as higher semiconductor fab yields or shorter drug discovery cycles, and those gains compound as experimental feedback accumulates.
- **Failure signal:** Models trained on R&D traces fail to outperform nature-only models on real R&D outcomes, or trace collection stays too costly and sparse to improve expert judgment.
- **Observable metrics:**
  - semiconductor fab yield
  - drug discovery cycle time
  - volume and coverage of expert R&D traces collected
  - model performance on expert-graded R&D tasks

## Assumptions and limits

- This is an illustrative factored categorical POMDP with two state factors (3x2 joint states) and two observation modalities (3x2 joint observations); it is not an empirical forecast, not a 3x3x3 model, and not a test of the thesis.
- Factorized transitions assume model capability and lab feedback environment evolve conditionally independently given action; real lab automation, data rights, and organizational coupling are richer.
- Scaling laws, data-collection costs, and experiment design are compressed into four actions and two factors; the scientist-science feedback loop appears only through factor transitions and observations.
- All A/B/C/D/E values are authored illustrative priors, not fitted semiconductor, clinical, or laboratory data; recorded evidence covers generated rollouts and worked examples.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M14/extracted.json`](../../evidence/models/M14/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M14/simulation.json`](../../evidence/models/M14/simulation.json)
- Model evidence summary: [`evidence/models/M14/summary.json`](../../evidence/models/M14/summary.json)
- Active-inference analysis: [`evidence/active_inference/M14.json`](../../evidence/active_inference/M14.json)
- Worked two-step example: [`evidence/worked_examples/M14.json`](../../evidence/worked_examples/M14.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
