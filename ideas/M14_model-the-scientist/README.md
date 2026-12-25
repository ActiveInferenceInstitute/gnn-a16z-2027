<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M14 — Model the scientist, not just the science: AI learns to do R&D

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

**Model 14 (M14) — Scientist-Trace R&D Learner.** Six-panel evidence figure for the Big Idea “Model the scientist, not just the science: AI learns to do R&D” (Lisha Li; Life, Reengineered), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M14/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Nature-only modeling; s1 = Trace-trained R&D apprentice; s2 = Closed-loop R&D runner; o0 = Physical bottleneck; o1 = Trace-trained progress; o2 = R&D outcome gains; u0 = Model nature only; u1 = Collect and train on expert traces; u2 = Run closed-loop R&D. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M14.png) · [vector PDF](../../manuscript/figures/models_pdf/M14.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M14/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M14/simulation.json`. Numbers (M14.1)–(M14.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M14

These equations instantiate the shared family definitions for **M14: Scientist-Trace R&D Learner** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Nature-only modeling`; `s_1 = Trace-trained R&D apprentice`; `s_2 = Closed-loop R&D runner`; `o_0 = Physical bottleneck`; `o_1 = Trace-trained progress`; `o_2 = R&D outcome gains`; `u_0 = Model nature only`; `u_1 = Collect and train on expert traces`; `u_2 = Run closed-loop R&D`

**M14.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Model nature only`, `Collect and train on expert traces`, and `Run closed-loop R&D`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.13089, 0.774869, 0.0942408)
\qquad \text{(M14.1)}
$$

**M14.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.5, 0.32, 0.18)
\qquad \text{(M14.2)}
$$

**M14.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2, 0.15, 2.25)
\qquad \text{(M14.3)}
$$

**M14.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M14.4)}
$$

**M14.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.4, 0.34, 0.26)
\qquad \text{(M14.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Trace-trained progress” (index 1, C = +0.150); the prior is `D = (0.5000, 0.3200, 0.1800)` and the posterior after that observation is `q0 = (0.1309, 0.7749, 0.0942)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.525. Values are copied from [`evidence/worked_examples/M14.json`](../../evidence/worked_examples/M14.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Model nature only | (0.332, 0.496, 0.172) | (0.375, 0.421, 0.204) | -0.229 | +0.455 | +0.226 | 0.400 | 6.82e-08 | yes (max \|Δ\| = 3.56e-08) |
| u1 — Collect and train on expert traces | (0.120, 0.679, 0.202) | (0.211, 0.544, 0.245) | +0.211 | +0.327 | +0.539 | 0.340 | 8.65e-06 | yes (max \|Δ\| = 7.26e-08) |
| **u2 — Run closed-loop R&D** (selected) | (0.147, 0.211, 0.642) | (0.188, 0.271, 0.542) | +0.883 | +0.401 | +1.284 | 0.260 | 1.0000 | yes (max \|Δ\| = 2.28e-08) |

Highest policy probability at t = 0: u2 — Run closed-loop R&D, `q(π=u2) = 1.0000`, with EU = +0.883, IG = +0.401, and neg-EFE = +1.284 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Run closed-loop R&D (matches highest-probability action: yes). Max |Δneg-EFE| = 7.26e-08; max |Δq(π)| = 2.09e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Run closed-loop R&D”) and observation `o0` (“Physical bottleneck”), the predicted next state is `p1 = (0.1474, 0.2109, 0.6417)`, the unnormalized update is `(0.1327, 0.0295, 0.0257)`, and the posterior is `q1 = (0.7062, 0.1571, 0.1366)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7062, 0.1571, 0.1366)`, with maximum absolute error 5.58e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

An R&D platform lead sees only noisy signs of how far the platform has climbed from modeling nature to a trace-trained apprentice to a closed-loop R&D runner. A physical-experiment bottleneck, trace-trained progress, and concrete outcome gains such as fab yields or shorter drug cycles are imperfect clues to capability stage, and the prior starts in nature-only modeling.

### Epistemic value

Trace collection is the informative probe at a pure nature-only belief, where its IG is 0.376 against 0.300 for closed-loop R&D and 0.199 for nature modeling, but that advantage is local: it wins on only 6 of 231 grid points, all near s0. Elsewhere the epistemic term favors closed-loop R&D (115 points, grid mean IG 0.469) and nature modeling (110 points, mean 0.455) because their predicted-outcome spreads separate more capability stages; at prior D closed-loop R&D actually has the higher IG (0.536) even though trace collection wins pragmatically.

### Pragmatic value

R&D outcome gains dominate C = (-2.0, 0.15, 2.25). Trace collection is the pragmatic entry move at D, with EU 0.094 (against -0.140 for closed-loop R&D and -0.548 for nature modeling) and 0.831 policy mass, because it opens the route from s0 to s1. Closed-loop R&D pays off at pure s1 (EU 1.309) and nature modeling consolidates pure s2 (EU 1.377), giving each investment a region of EFE optimality.

### Policy reading

The intended investment path is traces first, then closed-loop runs, then nature-modeling consolidation at s2, with a fallback to trace collection if capability decays. Seed 0 does not simply follow the prior mode: its first action is u2 after the opening observation shifts the belief, and its 12-step trace 2-1-0-2-0-1-1-2-0-0-1-2 splits evenly as u0=4, u1=4, u2=4 with mean chosen EU 0.770 and IG 0.336. All three investments are exercised; a platform frozen in nature-only modeling, or running closed-loop R&D before any trace capability exists, would be the diagnostic failure.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Model nature only = 4; u1 Collect and train on expert traces = 4; u2 Run closed-loop R&D = 4 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 1.000 |
| Max single-action share | 0.333 |
| Preference gain | +0.659 |
| Mean chosen expected utility (EU) | 0.770 |
| Mean chosen information gain (IG) | 0.336 |
| Mean chosen neg-EFE | 1.106 |
| Policy entropy (normalized mean) | 0.111 |
| Belief entropy, initial → final | 0.625 → 0.379 (reduction +0.246) |
| EFE recomputation max abs error | 2.06e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.333 ≤ 0.8); preference-gain check met (PG +0.659 > 0); EFE-consistency check met (max |Δneg-EFE| 2.06e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.750 (met) | 0.333 (met) |
| Normalized action entropy | 0.512 | 1.000 |
| Preference gain (raw nats) | +0.742 | +0.659 |
| Mean chosen EU (raw nats) | 0.705 | 0.770 |
| Mean chosen IG | 0.257 | 0.336 |

Per-model analysis: [`evidence/active_inference/M14.json`](../../evidence/active_inference/M14.json). Recomputed from `evidence/models/M14/extracted.json`, `evidence/models/M14/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.618–1.000 (mean 0.881); preference gain +0.659–+1.900 (mean +1.121); max action share 0.333–0.583 (mean 0.483).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 4 / 4 / 4 | 3 | 1.000 | +0.659 | 0.333 | met |
| 1 | 6 / 2 / 4 | 3 | 0.921 | +1.367 | 0.500 | met |
| 2 | 3 / 3 / 6 | 3 | 0.946 | +0.663 | 0.500 | met |
| 3 | 4 / 2 / 6 | 3 | 0.921 | +1.017 | 0.500 | met |
| 4 | 7 / 0 / 5 | 2 | 0.618 | +1.900 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Model nature only | u1 — Collect and train on expert traces | u2 — Run closed-loop R&D |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 48 (20.8%) | 88 (38.1%) | 95 (41.1%) |
| Best-IG grid points | 110 | 6 | 115 |
| Observed seed-0 action counts | 4 | 4 | 4 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.964); grid-optimal actions: u0 (Model nature only), u1 (Collect and train on expert traces), u2 (Run closed-loop R&D); observed seed-0 actions: u0 (Model nature only), u1 (Collect and train on expert traces), u2 (Run closed-loop R&D); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.212 | 0.155 | -0.057 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.716 | 0.652 | -0.064 |
| Preference range `max C - min C` (raw nats) | 3.500 | 4.250 | +0.750 |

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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An R&D platform or AI-for-science lead choosing how to invest in modeling nature versus collecting expert R&D traces and running closed-loop experimental programs.
- **Preference (`C`):** C = (-2.0, 0.15, 2.25) favors R&D outcome gains: o2 (R&D outcome gains) is most preferred, o1 (trace-trained progress) next, and o0 (physical bottleneck) least preferred.
- **Dynamics (`B`):** B has one deliberate reversal. u0 model nature only traps s0 (stays s0 0.86) and lets trace-trained s1 decay toward s0 (0.28), but consolidates s2 (stays s2 0.81) by turning fresh loop outcomes into better physical-world models. u1 collect traces moves s0 into s1 (0.62) and sustains s1 (0.72), with weaker support at s2 (0.42 to s1). u2 closed-loop R&D stalls from s0 (stays s0 0.76), converts s1 strongly to s2 (0.78), and erodes s2 when repeated without new modeling (s1 0.48, s2 0.34).
- **Prior (`D`):** D = (0.50, 0.32, 0.18) starts mostly in nature-only modeling with a substantial trace-trained tail, reflecting the essay's observation that modeling nature is the default and expert R&D-trace collection has begun but remains a minority stage.
- **Key tradeoff:** Paying the higher cost of collecting expert R&D traces and running feedback-rich programs versus staying with cheaper nature-modeling data that remains bottlenecked by slow physical experiments; modeling nature is only a consolidating move once the loop is running, so the sequence of investments matters as much as their cost.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Nature-only modeling | Model predicts natural objects such as proteins, materials, or cells but lacks expert R&D process knowledge, leaving experiments as the bottleneck. |
| 1 | Trace-trained R&D apprentice | Model has learned from long sequences of expert work and feedback and can interpret results and propose next steps. |
| 2 | Closed-loop R&D runner | Model runs iterative R&D programs with experimental outcomes and expert grading feeding back, accelerating discovery and physical-world understanding. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Physical bottleneck | Experiments are slow and expensive and model predictions do not yet translate into faster R&D outcomes. |
| 1 | Trace-trained progress | Model shows better judgment on expert R&D sequences and uses experimental feedback effectively. |
| 2 | R&D outcome gains | Measurable improvements such as higher semiconductor fab yields or shorter drug discovery cycles, plus new mechanistic data. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Model nature only | Train foundation models on natural-world data such as proteins, materials, and cells. |
| 1 | Collect and train on expert traces | Gather R&D traces from notebooks, instrument logs, and simulation records with expert grading and train on them. |
| 2 | Run closed-loop R&D | Deploy the model in iterative R&D programs and feed experimental outcomes back into training. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `expert_rnd_trace_stream` | `information` | Observations from electronic lab notebooks, process and instrument logs, and simulation records capturing expert R&D work. |
| `experimental_outcome_feedback` | `evidence` | Experimental results and expert grading that provide direct feedback on model-proposed R&D steps. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `rnd_capability_stage` | `capability` | The inferred R&D capability stage (nature-only, trace-trained, or closed-loop) that downstream lab and discovery models can consume. |
| `rnd_investment_choice` | `option` | The chosen investment action (model nature, collect traces, or run closed-loop R&D) that downstream data and experiment planners can treat as an observation. |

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

- Platform stages, readouts, and investments here are illustrative 3x3x3 POMDP parameters designed from the essay's R&D-trace argument, not empirical estimates of lab productivity or a forecast of fab yields and drug timelines; all seeds 0-4 pass the recorded checks.
- Scaling laws, data-collection costs, and experiment design are omitted; the scientist-science feedback loop appears only as the s2-consolidating u0 slice, not as a separate physical-world model.
- Priors and likelihoods encode qualitative claims about trace collection, closed-loop feedback, and bottlenecked nature modeling; they are not fitted to semiconductor, clinical, or laboratory data.
- Trace collection is not claimed as a global IG leader: it is IG-maximal only at pure s0 and 6 grid points near s0, while closed-loop runs and nature modeling lead across most of the simplex; a seed starting at high capability can skip trace collection entirely, which is a state-contingent outcome rather than a defect.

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
