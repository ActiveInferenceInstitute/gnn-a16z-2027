<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M20 — AI-assisted mathematical modeling

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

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
- **Dynamics (`B`):** B makes hand-formulation slow and experience-bound, AI generation moves ill-posed formulations quickly into promising candidates, and stress-testing converts promising candidates into balanced models; balanced models tend to persist under every action.
- **Prior (`D`):** D starts mostly on the ill-posed or bloated state with some promising candidates, reflecting the essay's premise that formulation begins with trial and error.
- **Key tradeoff:** Iterating quickly through many AI-generated formalizations versus spending human experience and stress tests to confirm that a candidate is both tractable and sharp.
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
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims about tractability, sharpness, and trial and error, not estimates fitted to research data.
- The model does not capture the specific mathematical techniques or the division of labor between human researchers and AI tools beyond the three coarse actions.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M20/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
