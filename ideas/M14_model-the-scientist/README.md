<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M14 — Model the scientist, not just the science: AI learns to do R&D

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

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

![Model 14 (M14) — Scientist-Trace R&D Learner](../../manuscript/figures/models/M14.png)

[Figure file](../../manuscript/figures/models/M14.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The platform cannot directly observe whether its model is merely modeling nature, has become a trace-trained R&D apprentice, or is genuinely running closed-loop R&D; it must infer capability stage from noisy progress signals such as physical bottlenecks, expert-trace gains, and R&D outcomes.

### Epistemic value

Trace collection and closed-loop runs produce observations that distinguish nature-only behavior from real R&D judgment, and the information-gain term rewards the investment whose readout most reduces uncertainty about the capability stage, so the platform explores before committing to a costly loop.

### Pragmatic value

C ranks R&D outcome gains above trace-trained progress and above the physical bottleneck; actions reach them by investing in expert-trace data early and then closing the loop with experiments so outcomes compound.

### Policy reading

The expected policy collects expert traces while the platform is near nature-only, shifts into closed-loop R&D once trace-trained capability is evident, then alternates nature modeling and loop runs to consolidate the closed-loop state, returning to trace collection when capability decays. A trajectory stuck in nature-only modeling, or one that runs the loop before traces exist, would show the inference is failing.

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
- **Preference (`C`):** C favors R&D outcome gains: o2 (R&D outcome gains) is most preferred, o1 (trace-trained progress) next, and o0 (physical bottleneck) least preferred.
- **Dynamics (`B`):** B encodes action-conditioned movement along the R&D learning path with one deliberate reversal: modeling nature alone holds s0 and lets trace-trained capability decay, but it consolidates s2 because it turns fresh closed-loop outcomes into better physical models; collecting and training on expert traces moves s0 to s1 and sustains s1 as expert grading arrives; closed-loop R&D moves s1 strongly to s2, barely advances from s0, and erodes s2 when repeated without new modeling.
- **Prior (`D`):** D starts mostly in the nature-only state with some trace activity, reflecting the essay's observation that modeling nature is the natural default and R&D-trace collection has only begun.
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

- This is a coarse 3x3x3 categorical POMDP that formalizes the essay's R&D-learning logic; it is not an empirical forecast of AI R&D performance or a test of the thesis. Its v2 refinement makes action suitability state-contingent, so the simulated policy moves among trace collection, closed-loop R&D, and nature-modeling consolidation as beliefs about capability change.
- The model compresses a rich data-collection and training pipeline into three states and three actions and does not represent scaling laws, data cost, or experiment design explicitly.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to lab, fab, or clinical data.
- The feedback loop between modeling the scientist and modeling the science is represented only as a sticky high-capability state, not as a separate physical-world model.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 3 of 3 |
| Action counts (u0 / u1 / u2) | 5 / 3 / 4 |
| Normalized action entropy | 0.981 |
| Max single-action share | 0.417 |
| Preference gain | +0.704 |
| Mean chosen expected utility (EU) | 0.655 |
| Mean chosen information gain (IG) | 0.401 |
| Policy entropy (normalized mean) | 0.302 |
| Belief entropy, initial → final | 0.598 → 0.304 (reduction +0.294) |
| EFE recomputation max abs error | 1.88e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 2 distinct actions, gates PASS → v2: 3 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M14.json`](../../evidence/active_inference/M14.json). Recomputed from `evidence/models/M14/extracted.json`, `evidence/models/M14/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M14/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M14/simulation.json`
- Model evidence summary: `evidence/models/M14/summary.json`
- Active-inference analysis: `evidence/active_inference/M14.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
