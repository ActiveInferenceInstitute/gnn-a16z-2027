<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M08 — In 2027, enterprises will take back ownership of their intelligence

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M08` |
| Number | 8 |
| GNN model name | Sovereign Enterprise Reward Model |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | The Company That Learns |
| Title | In 2027, enterprises will take back ownership of their intelligence |
| Contributors | Angela Strange, James da Costa |
| Contributor team | Apps |
| Source heading | Angela Strange & James da Costa, Apps: In 2027, enterprises will take back ownership of their intelligence |
| Source | [source anchor](https://www.a16z.news/i/229501557/angela-strange-and-james-da-costa-apps-in-2027-enterprises-will-take-back-ownership-of-their-intelligence) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Idea and request

### Thesis

Enterprises will take back ownership of their intelligence by turning proprietary data and employee judgment into reward models and specialized open-weight models, often with vertical AI partners, to protect their data moat, lower inference cost, and improve performance on real tasks.

### Request or prediction

Angela Strange and James da Costa predict that in 2027 enterprises will use proprietary data and expert-defined success rubrics to build their own specialized models, and that vertical AI companies will fill the gap for enterprises that lack the in-house expertise to build company labs alone.

### Source excerpt

> It has something no lab can replicate — material for a reward model on their data.

Source: [Angela Strange & James da Costa, Apps: In 2027, enterprises will take back ownership of their intelligence](https://www.a16z.news/i/229501557/angela-strange-and-james-da-costa-apps-in-2027-enterprises-will-take-back-ownership-of-their-intelligence) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Enterprises hold proprietary data such as decades of claims, decisions, and case judgment that AI labs cannot replicate.
2. With open-weight models, past decisions become training tasks and employees act as experts who define success rubrics.
3. The resulting enterprise reward model and specialized model are tested on the company's own book of business and optimized for its workflows.
4. Specialization protects the data moat, lowers inference cost per completed task, and improves accuracy, reliability, and speed on real tasks.
5. Where internal expertise is missing, vertical AI partners help make data AI-ready, train proprietary models, and put those models to work.

### Bottleneck

Enterprises often lack access to key data and well-defined success rubrics for the work, and most lack the in-house expertise or talent to build company labs, so many need partners to get data AI-ready, train proprietary models, and deploy them.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An enterprise AI lead, working with a vertical AI partner, deciding how to build and deploy intelligence on the company's proprietary data.
- **Preference (`C`):** C favors defensible specialized performance: o2 (defensible performance) is preferred to o1 (specialization gains emerging), which is preferred to o0 (data and rubric gap).
- **Dynamics (`B`):** B makes sharing data or renting generic AI likely to keep or return the enterprise to the generic moat-exposed state, makes building a proprietary reward model the main path into calibration, and makes production deployment the strongest path from calibration to sovereign specialized intelligence; premature deployment from the generic state yields only modest gains.
- **Prior (`D`):** D starts heavily on the generic and moat-exposed state, reflecting the premise that enterprises have abundant intelligence available yet still struggle because agents lack key data and well-defined success rubrics.
- **Key tradeoff:** Renting generic intelligence quickly by sharing data with an AI lab versus investing in proprietary data preparation, employee-defined rubrics, and a specialized model that keeps the moat and lowers cost.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Generic and moat-exposed | Proprietary data is not AI-ready or is shared with an AI lab, success rubrics are undefined, and generic agents perform poorly where the work matters. |
| 1 | Proprietary reward model in calibration | Past decisions are being turned into training tasks, employees are defining success rubrics, and the specialized model is being tested on the company's own book of business. |
| 2 | Sovereign specialized intelligence | A proprietary model is deployed on company workflows with the data moat protected, lower inference cost, and measured gains on real tasks. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Data and rubric gap | Agents lack access to key data or a well-defined success rubric, and generic models miss the company's quality bar. |
| 1 | Specialization gains emerging | Internal evaluation on the company's own tasks shows the proprietary model improving against expert-defined rubrics. |
| 2 | Defensible performance | The specialized model delivers better accuracy, reliability, speed, and cost per completed task on the company's book of business while keeping the data advantage. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Share data or rent generic AI | Send proprietary data to an AI lab or rely on a generic model, gaining capability quickly but eroding the data moat and rubric control. |
| 1 | Build proprietary reward model | Turn past decisions into training tasks, have employees define success rubrics, and train or tune a specialized model with a vertical partner. |
| 2 | Deploy and refine in production | Put the specialized model to work on company workflows and measure performance and cost on real tasks while keeping feedback in-house. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `proprietary_data_readiness` | `state` | Assessment of how AI-ready the enterprise's proprietary data and employee-defined success rubrics are. |
| `task_performance_signal` | `outcome` | Measured accuracy, reliability, speed, and cost per completed task on the company's own book of business. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `intelligence_ownership_decision` | `option` | Three-level signal (share data or rent, build proprietary reward model, deploy in production) for downstream enterprise AI planning models. |
| `enterprise_reward_signal` | `information` | Enterprise-specific reward or rubric signal that downstream agent models can consume to align behavior with company quality standards. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Enterprises that build reward models on proprietary data show better accuracy, reliability, speed, and lower inference cost per completed task on their own workflows while keeping data and rubrics in-house.
- **Failure signal:** Enterprises share data with labs without gaining durable performance or a moat, or remain stuck because data is never made AI-ready and success rubrics are never defined.
- **Observable metrics:**
  - share of proprietary data made AI-ready
  - performance on company tasks against expert-defined rubrics
  - inference cost per completed task
  - retention of proprietary data and feedback in-house

## Assumptions and limits

- This is a coarse 3x3x3 illustrative categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of the thesis.
- The essay names insurance, legal, compliance, and payments as illustrative verticals; the model abstracts away industry differences and the make-versus- partner choice.
- Matrix entries are hand-set illustrative priors designed around the essay's claims about data moats, rubrics, and specialization, not fitted to any enterprise dataset or benchmark.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M08/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
