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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.321839, 0.448276, 0.229885)
\qquad \text{(M14.1)}
$$

**M14.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.56, 0.26, 0.18)
\qquad \text{(M14.2)}
$$

**M14.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.3, 0.25, 2.4)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.48, 0.28, 0.24)
\qquad \text{(M14.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Trace-trained progress” (index 1, C = +0.250); the prior is `D = (0.5600, 0.2600, 0.1800)` and the posterior after that observation is `q0 = (0.3218, 0.4483, 0.2299)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.123. Values are copied from [`evidence/worked_examples/M14.json`](../../evidence/worked_examples/M14.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Model nature only | (0.455, 0.285, 0.261) | (0.356, 0.340, 0.305) | -0.002 | +0.090 | +0.088 | 0.480 | 0.0323 | yes (max \|Δ\| = 1.22e-07) |
| u1 — Collect and train on expert traces | (0.130, 0.603, 0.267) | (0.258, 0.456, 0.287) | +0.209 | +0.055 | +0.265 | 0.280 | 0.3184 | yes (max \|Δ\| = 9.07e-08) |
| **u2 — Run closed-loop R&D** (selected) | (0.291, 0.251, 0.458) | (0.291, 0.371, 0.338) | +0.236 | +0.083 | +0.319 | 0.240 | 0.6492 | yes (max \|Δ\| = 2.28e-08) |

Highest policy probability at t = 0: u2 — Run closed-loop R&D, `q(π=u2) = 0.6492`, with EU = +0.236, IG = +0.083, and neg-EFE = +0.319 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Run closed-loop R&D (matches highest-probability action: yes). Max |Δneg-EFE| = 1.22e-07; max |Δq(π)| = 9.07e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Run closed-loop R&D”) and observation `o0` (“Physical bottleneck”), the predicted next state is `p1 = (0.2908, 0.2510, 0.4582)`, the unnormalized update is `(0.1570, 0.0602, 0.0733)`, and the posterior is `q1 = (0.5404, 0.2073, 0.2523)`. PyMDP's committed `simulation.beliefs[1]` is `(0.5404, 0.2073, 0.2523)`, with maximum absolute error 7.65e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

An R&D platform lead sees only noisy signs of how far the platform has climbed from modeling nature (s[0]) to a trace-trained apprentice (s[1]) to a closed-loop R&D runner (s[2]). Physical-experiment bottlenecks, trace-trained progress, and outcome gains such as fab yields or shorter drug cycles are imperfect clues: outcome gains can be confounded in s[0] (0.28), trace progress is noisy in every state (0.18/0.54/0.40), and even a closed-loop runner still hits physical bottlenecks (0.16) with only 0.44 outcome gains.

### Epistemic value

Trace collection, closed-loop experiments, and nature modeling produce different predicted outcome mixtures; expert traces and experimental feedback can separate process capability from benchmark progress, while confounded outcome gains and persistent physical bottlenecks keep all states uncertain. Exact information-gain rankings are recomputed from these matrices in evidence rather than assumed here.

### Pragmatic value

C = (-2.3, 0.25, 2.4) prefers R&D outcome gains o[2] over trace-trained progress o[1] over the physical bottleneck o[0]. Collecting and training on expert traces u[1] is the pragmatic entry move from nature-only s[0], closed-loop R&D u[2] is the pragmatic conversion move from s[1] to s[2], and nature-only modeling u[0] is the pragmatic consolidation move from s[2]; the habit prior E = (0.48, 0.28, 0.24) still tilts toward the familiar nature-modeling default but gives trace collection and closed-loop exploration meaningful weight.

### Policy reading

The intended investment path is traces first, then closed-loop runs, then nature-modeling consolidation at s[2], falling back to trace collection if capability decays; premature closed-loop R&D from s0 or repeated closed-loop runs without mechanism consolidation are the diagnostic failure modes. Exact seed-0 to seed-4 traces and t=0/t=1 worked values are generated in evidence/worked_examples/M14.json and the manuscript table.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Model nature only = 2; u1 Collect and train on expert traces = 3; u2 Run closed-loop R&D = 7 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.873 |
| Max single-action share | 0.583 |
| Preference gain | +0.061 |
| Mean chosen expected utility (EU) | 0.282 |
| Mean chosen information gain (IG) | 0.069 |
| Mean chosen neg-EFE | 0.351 |
| Policy entropy (normalized mean) | 0.680 |
| Belief entropy, initial → final | 0.967 → 0.685 (reduction +0.283) |
| EFE recomputation max abs error | 1.83e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.061 > 0); EFE-consistency check met (max |Δneg-EFE| 1.83e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.750 (met) | 0.583 (met) |
| Normalized action entropy | 0.512 | 0.873 |
| Preference gain (raw nats) | +0.742 | +0.061 |
| Mean chosen EU (raw nats) | 0.705 | 0.282 |
| Mean chosen IG | 0.257 | 0.069 |

Per-model analysis: [`evidence/active_inference/M14.json`](../../evidence/active_inference/M14.json). Recomputed from `evidence/models/M14/extracted.json`, `evidence/models/M14/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.873–0.981 (mean 0.938); preference gain +0.027–+0.486 (mean +0.175); max action share 0.417–0.583 (mean 0.467).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 2 / 3 / 7 | 3 | 0.873 | +0.061 | 0.583 | met |
| 1 | 2 / 5 / 5 | 3 | 0.936 | +0.027 | 0.417 | met |
| 2 | 4 / 3 / 5 | 3 | 0.981 | +0.240 | 0.417 | met |
| 3 | 4 / 3 / 5 | 3 | 0.981 | +0.061 | 0.417 | met |
| 4 | 4 / 2 / 6 | 3 | 0.921 | +0.486 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Model nature only | u1 — Collect and train on expert traces | u2 — Run closed-loop R&D |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 42 (18.2%) | 95 (41.1%) | 94 (40.7%) |
| Best-IG grid points | 153 | 0 | 78 |
| Observed seed-0 action counts | 2 | 3 | 7 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.948); grid-optimal actions: u0 (Model nature only), u1 (Collect and train on expert traces), u2 (Run closed-loop R&D); observed seed-0 actions: u0 (Model nature only), u1 (Collect and train on expert traces), u2 (Run closed-loop R&D); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.212 | 0.013 | -0.199 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.716 | 0.549 | -0.166 |
| Preference range `max C - min C` (raw nats) | 3.500 | 4.700 | +1.200 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Recorded criteria were not met under 2 of 7 seed-0 one-factor perturbations:

- `a_mix_uniform_0.2`: lost `preference_gain` (action counts `3 / 4 / 5`, distinct actions 3, max share 0.417, preference gain -0.200).
- `d_mix_uniform_0.3`: lost `preference_gain` (action counts `2 / 3 / 7`, distinct actions 3, max share 0.583, preference gain -0.014).

The other 5 perturbation(s) preserved the recorded criteria. This is a selected one-factor fragility screen, not a global sensitivity analysis or posterior predictive check; see [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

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
- **Preference (`C`):** C = (-2.3, 0.25, 2.4) favors R&D outcome gains: o[2] (R&D outcome gains) is most preferred, o[1] (trace-trained progress) next, and o[0] (physical bottleneck) least preferred.
- **Dynamics (`B`):** B encodes a sequence with a consolidation reversal. Modeling nature only u[0] traps nature-only s[0] (next s0=0.84, s1=0.10, s2=0.06), erodes trace training from s[1] (s0=0.36, s1=0.44, s2=0.20), but consolidates closed-loop s[2] by converting fresh loop outcomes into physical mechanism understanding (s2=0.66, s1=0.24, s0=0.10). Collecting expert traces u[1] opens s[0] toward s[1] (s1=0.64, s0=0.22, s2=0.14), sustains s[1] (s1=0.64, s2=0.28, s0=0.08), and harvests traces from s[2] while cooling the loop (s2=0.42, s1=0.48, s0=0.10). Closed-loop R&D u[2] stalls from s[0] (s0=0.72, s1=0.20, s2=0.08), converts s[1] strongly to s[2] (s2=0.78, s1=0.16, s0=0.06), and erodes s[2] when repeated without new hypotheses or modeling (s2=0.36, s1=0.50, s0=0.14).
- **Prior (`D`):** D = (0.56, 0.26, 0.18) starts mostly in nature-only modeling with a substantial trace-trained tail, reflecting the essay's observation that modeling nature is the default and expert R&D-trace collection has begun but remains a smaller stage.
- **Key tradeoff:** Expert R&D traces are costlier to collect than natural-world data, and closed-loop R&D stalls without process knowledge or erodes without fresh mechanisms; modeling nature is a trap from the start but a consolidation move once loop outcomes generate new physical-world understanding.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Nature-only modeling | Model predicts natural objects such as proteins, materials, or cells but lacks expert R&D process knowledge, leaving slow physical experiments as the bottleneck. |
| 1 | Trace-trained R&D apprentice | Model has learned from long sequences of expert work and feedback and can interpret results and propose useful next steps, though the loop is not yet self-sustaining. |
| 2 | Closed-loop R&D runner | Model runs iterative R&D programs with experimental outcomes and expert grading feeding back, generating outcome gains and new mechanistic data. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Physical bottleneck | Experiments are slow and expensive and model predictions do not yet translate into faster R&D outcomes. |
| 1 | Trace-trained progress | Model shows better judgment on expert R&D sequences and uses experimental feedback effectively, though benchmarks can overstate loop capability. |
| 2 | R&D outcome gains | Measurable outcome gains such as higher semiconductor fab yields or shorter drug discovery cycles, plus new mechanistic data; can be confounded by unrelated process work. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Model nature only | Train foundation models on natural-world data such as proteins, materials, and cells; traps nature-only modeling and erodes trace-trained skills, but consolidates mechanism understanding once a closed loop exists. |
| 1 | Collect and train on expert traces | Gather R&D traces from electronic lab notebooks, instrument logs, and simulation records with expert grading, and train on them; costly entry move that builds the apprentice. |
| 2 | Run closed-loop R&D | Deploy the model in iterative R&D programs and feed experimental outcomes back into training; converts a trace-trained apprentice into a closed-loop runner but stalls without process knowledge and erodes if repeated without new modeling. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Lisha Li's argument to model the scientist, not just the science: AI for science has focused on modeling nature such as proteins, materials, and cells, but that path is bottlenecked by slow, expensive experiments that limit data collection and verification. The complementary path is to collect traces of how expert scientists work through long iterative R&D programs, from advanced manufacturing to drug development, using simulations, experiments, interpretations, and reasons for changing course recorded in electronic lab notebooks, process and instrument logs, and simulation records. Like coding, gains should come from training on long expert-work sequences with experimental outcomes as direct feedback and expert grading expanding usable data; 2027 payoff would appear as higher semiconductor fab yields and shorter drug discovery cycles, with more productive R&D feeding physical-world understanding. The model abstracts data-collection cost, grading protocols, and lab modalities into a three-stage investment problem.

### Modeling choices

- Decision maker: an R&D platform or AI-for-science lead allocating investment among modeling nature, collecting and training on expert traces, and running closed-loop R&D, matching the essay's strategic choice between nature modeling and scientist modeling.
- States s[0..2]: nature-only modeling, trace-trained R&D apprentice, and closed-loop R&D runner, because the essay describes a progression from benchmark/nature models to process-aware models to feedback-running R&D systems.
- Observations o[0..2]: physical-experiment bottleneck, trace-trained progress, and R&D outcome gains such as fab yields or shorter drug cycles, the essay's own categories of signal.
- Actions u[0..2]: model nature only, collect/train on expert traces, and run closed-loop R&D, covering the complementary investments while leaving specific architectures and lab automation implicit.
- Preference and priors: C ranks outcome gains above trace progress above bottleneck; D starts mostly nature-only with a trace-trained tail; E tilts toward nature modeling but now gives trace collection and closed-loop exploration meaningful weight rather than a pure status-quo habit.
- Horizon 12: long enough for trace collection, closed-loop conversion, and consolidation to sequence while remaining a coarse investment-stage model.

### Parameter rationale

- A is an authored illustrative likelihood: outcome gains are heavily confounded in s0 (o[2] 0.28 vs o[1] 0.18), trace progress is noisy across states (0.18/0.54/0.40), even a closed-loop runner hits physical bottlenecks (o[0] 0.16 in s2), and confirmed outcome gains appear at o[2] 0.44; these are qualitative noise priors, never fitted estimates.
- B encodes a sequence with a reversal: trace collection opens s0 to s1, closed-loop R&D converts s1 to s2 but stalls from s0 and erodes s2 without new hypotheses, while nature-only modeling traps s0, erodes trace capability from s1, and consolidates s2 by turning loop outcomes into mechanistic understanding.
- C = (-2.3, 0.25, 2.4), D = (0.56, 0.26, 0.18), and E = (0.48, 0.28, 0.24) are authored stakes and priors for lab bottlenecks, the current default mix, and realistic actor enthusiasm, not estimated ROI or fitted behavioral weights.
- The observation confounding and consolidation reversal are deliberately illustrative: they encode claims about physical bottlenecks and feedback loops, not econometric estimates of R&D productivity.

### Empirical anchors

- Volume, coverage, and expert-graded quality of R&D traces collected from electronic lab notebooks, instrument logs, and simulation records.
- Model performance on held-out expert R&D task sequences and whether trace-trained models outperform nature-only baselines on interpretation and next-step judgment.
- Downstream outcomes such as semiconductor fab yield, drug discovery cycle time, experiment success rates, and how often experimental feedback changes the next proposed step.
- Cost and time to collect traces and expert grades, plus whether closed-loop programs generate new mechanistic datasets that improve physical-world prediction.

### Rival explanations

- Scaling nature models, active learning, or domain simulators with better experiment design could capture most R&D gains without modeling scientist process traces; the model cannot separate process-trace value from generic model scale.
- Gains in fab yield or drug timelines may come from lab automation, robotics, or improved assays rather than better expert judgment models; physical bottlenecks and automation are compressed into observation noise and transitions.
- Expert traces may be too sparse, proprietary, or biased by how experts document work; the model assumes traces capture usable judgment once collected and does not model missing-data bias.
- Closed-loop degradation in s2 may reflect organizational habits or incentive misalignment rather than a need for nature-modeling consolidation; the B reversal is one interpretation of the feedback loop.

### Policy reading

For research institutions and AI-for-science funders, the model implies investing in the unglamorous infrastructure of expert-trace capture, expert grading, and experimental feedback loops, sequencing trace collection before closed-loop deployment and using nature modeling to consolidate mechanisms once loop outcomes accumulate. It also implies not mistaking confounded outcome gains or benchmark progress for genuine R&D capability, and not letting a nature-only default persist indefinitely. These implications break down when proprietary data cannot be shared, when experiments are too slow for closed-loop iteration, or when expert work is too tacit to log; the POMDP is an investment heuristic, not a productivity forecast.

### Revision conditions

- Ablation studies showing that expert process traces add no measurable value over nature-model scaling or outcome-only feedback should shrink the role of u[1] and revise the state progression.
- Empirical lab studies quantifying how trace collection and expert grading change R&D outcomes, time-to-cycle, or failure rates should replace the illustrative A probabilities and C stakes.
- If data rights, privacy, or competitive secrecy prevent trace pooling, the model should add explicit data-access and incentive states rather than assuming trace collection is merely costly.
- If automation or robotic labs absorb the physical bottleneck, the s0/s1/s2 distinction and the s2 bottleneck observation should be redesigned around data quality and hypothesis generation.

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

- Platform stages, readouts, and investments here are illustrative 3x3x3 POMDP parameters designed from the essay's R&D-trace argument, not empirical estimates of lab productivity or a forecast of fab yields and drug timelines.
- Scaling laws, data-collection costs, and experiment design are omitted; the scientist-science feedback loop appears only as the s2-consolidating u0 slice and the trace/loop transitions, not as a separate physical-world model.
- Priors and likelihoods encode qualitative claims about trace collection, closed-loop feedback, confounded outcome gains, and bottlenecked nature modeling; they are not fitted to semiconductor, clinical, or laboratory data.
- In this v5 refinement, A, B, C, D, and E are hand-set illustrative priors: outcome gains can be confounded in s0, physical bottlenecks persist in s2, and nature modeling has a specific consolidation role at s2 rather than being globally good or bad; recorded evidence covers generated rollouts and worked examples.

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
