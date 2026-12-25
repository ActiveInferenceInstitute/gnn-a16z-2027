<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M20 — AI-assisted mathematical modeling

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M20` |
| Number | 20 |
| GNN model name | Model-Formulation Search Loop |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Life, Reengineered |
| Title | AI-assisted mathematical modeling |
| Contributors | Tim Roughgarden |
| Contributor team | Frontier |
| Source heading | Tim Roughgarden, Frontier: AI-assisted mathematical modeling |
| Source | [source anchor](https://www.a16z.news/i/229501557/tim-roughgarden-frontier-ai-assisted-mathematical-modeling) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 20 (M20) — Model-Formulation Search Loop](../../manuscript/figures/models/M20.png)

[Figure file](../../manuscript/figures/models/M20.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The modeling lead must infer the true quality of the current formulation: whether it is ill-posed or bloated, a promising candidate, or a balanced model that is both tractable and yields sharp prescriptions. Evaluation feedback is noisy and partial, so the quality of the formulation is not directly observed.

### Epistemic value

AI-generated alternatives and stress tests produce evaluation feedback that separates weak formalizations from promising ones and promising ones from balanced models; expected state information gain favors probing actions whose feedback sharpens the belief about tractability and sharpness.

### Pragmatic value

C prefers tractable and sharp formulations (o2) over partial promise (o1) over intractable or uninformative ones (o0). AI generation moves ill-posed attempts to promising candidates, stress-testing moves candidates to balanced models, and hand-formulation consolidates a balanced model.

### Policy reading

The policy should switch with formulation quality: generate AI alternatives while the model is ill-posed, stress-test once a candidate looks promising, and refine by hand once it is balanced, re-entering generation or stress-testing if the belief in a balanced model slips.

## Idea and request

### Thesis

AI will accelerate the part of mathematical research that formulates models of real-world problems, letting researchers iterate quickly through many candidate formalizations while human experience still guides the search for a model that is both tractable and sharp.

### Request or prediction

Roughgarden predicts that AI tools will speed up the journey from mathematics to practical impact by rapidly generating and testing alternative formalizations of real-world problems for technology and economic decisions.

### Source excerpt

> A good mathematical model balances tractability with sharp prescriptions, retaining only the most salient features of the problem while suppressing second-order details.

Source: [Tim Roughgarden, Frontier: AI-assisted mathematical modeling](https://www.a16z.news/i/229501557/tim-roughgarden-frontier-ai-assisted-mathematical-modeling) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. A useful applied model keeps only the most salient features of a problem while suppressing second-order details.
2. Formulating such a model normally takes experience and a large amount of trial and error.
3. Humans supply the experience while AI tools iterate quickly through many different ways of formalizing the problem.
4. Faster iteration finds a formulation that balances tractability with sharp prescriptions sooner, shortening the path from math to practical impact.

### Bottleneck

The hard part is finding the right balance between tractability and sharp prescriptions: a model that is easy to solve but misses salient features, or sharp but intractable, does not guide real-world decisions.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An applied mathematician or modeling lead working with AI tools to formulate a model of a real-world problem.
- **Preference (`C`):** C favors formulations that are tractable and sharp over partial promise over intractable or uninformative ones: o2 is preferred to o1, which is preferred to o0.
- **Dynamics (`B`):** B makes hand-formulation slow and experience-bound but best at consolidating a balanced model, AI generation moves ill-posed formulations quickly into promising candidates, and stress-testing converts promising candidates into balanced models while starting far weaker on ill-posed formulations; from a balanced model, AI generation can re-open promising candidates while hand-formulation and stress-testing preserve balance.
- **Prior (`D`):** D starts mostly on the ill-posed or bloated state with some promising candidates, reflecting the essay's premise that formulation begins with trial and error.
- **Key tradeoff:** Iterating quickly through many AI-generated formalizations versus spending human experience and stress tests to confirm that a candidate is both tractable and sharp, then hand-refining once the model is balanced.
- **Horizon:** 10 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Ill-posed or bloated formulation | The current formulation retains too much detail, is intractable, or yields no sharp prescription. |
| 1 | Promising candidate formulation | The formulation captures salient features and is being iterated for tractability and sharpness. |
| 2 | Balanced model | The formulation is tractable and yields sharp prescriptions ready to guide a real-world decision or technology. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Intractable or uninformative | The formulation cannot be solved usefully or produces no sharp prescription. |
| 1 | Partial promise | The formulation is tractable but misses salient features, or is sharp but still hard to solve. |
| 2 | Tractable and sharp | The formulation balances tractability with sharp prescriptions and retains the salient features. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Hand-formulate from experience | Rely on human experience to write or revise a formulation directly. |
| 1 | AI-generate alternatives | Use AI tools to iterate quickly through many candidate formalizations of the problem. |
| 2 | Stress-test against the problem | Check whether a candidate retains salient features and yields usable prescriptions for the real-world decision. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `problem_specification_signal` | `information` | Upstream description of the real-world problem and the salient features a model must retain. |
| `formulation_feedback_signal` | `evidence` | Upstream observation of tractability, solvability, or prescription sharpness for a candidate formalization. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `candidate_formalization` | `option` | A candidate mathematical formulation that downstream analysis or decision models can evaluate and refine. |
| `tractability_sharpness_tradeoff` | `state` | A signal summarizing where a formulation sits between intractable detail and sharp but oversimplified prescription. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** AI-assisted teams explore more candidate formalizations per unit time and reach tractable, sharp models that inform real-world technology or economic decisions faster than human-only trial and error.
- **Failure signal:** AI-generated formulations remain intractable, miss salient features, or require so much human repair that the time from problem to practical impact does not fall.
- **Observable metrics:**
  - number of candidate formalizations evaluated per unit time
  - time from problem statement to a tractable, sharp model
  - fraction of AI-generated formulations that survive stress-testing
  - share of real-world decisions informed by an AI-assisted formulation

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast of AI's effect on mathematical modeling productivity.
- The model represents formulation quality with only three hidden states and collapses human experience, AI iteration, and stress-testing into three actions.
- Matrix entries are illustrative priors chosen in the v2 Active Inference refinement to encode state-contingent formulation: AI generation produces promising candidates, stress-testing yields balanced models, and hand-formulation consolidates them; they are not estimates fitted to research data.
- The model does not capture the specific mathematical techniques or the division of labor between human researchers and AI tools beyond the three coarse actions.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 2 of 3 |
| Action counts (u0 / u1 / u2) | 4 / 0 / 6 |
| Normalized action entropy | 0.613 |
| Max single-action share | 0.600 |
| Preference gain | +1.190 |
| Mean chosen expected utility (EU) | 0.932 |
| Mean chosen information gain (IG) | 0.270 |
| Policy entropy (normalized mean) | 0.314 |
| Belief entropy, initial → final | 0.792 → 0.227 (reduction +0.564) |
| EFE recomputation max abs error | 1.53e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 2 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M20.json`](../../evidence/active_inference/M20.json). Recomputed from `evidence/models/M20/extracted.json`, `evidence/models/M20/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M20/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M20/simulation.json`
- Model evidence summary: `evidence/models/M20/summary.json`
- Active-inference analysis: `evidence/active_inference/M20.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
