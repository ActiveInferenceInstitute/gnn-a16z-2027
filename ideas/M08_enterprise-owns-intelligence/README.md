<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M08 — In 2027, enterprises will take back ownership of their intelligence

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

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

## Figure

![Model 8 (M08) — Sovereign Enterprise Reward Model](../../manuscript/figures/models/M08.png)

[Figure file](../../manuscript/figures/models/M08.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The enterprise AI lead must infer whether the company is still generic and moat-exposed (s[0]), has a proprietary reward model in calibration (s[1]), or has achieved sovereign specialized intelligence (s[2]), observing only noisy signals: a data and rubric gap (o[0]), specialization gains emerging (o[1]), or defensible performance (o[2]). Internal evaluation on the firm's own tasks is uncertain, so the true state of defensibility cannot be read directly.

### Epistemic value

Building the reward model and testing it on the company's own book of business resolve whether apparent gains are real specialization or just a generic baseline. Information gain IG(u)=I(S';O) rewards evaluations and deployments whose observations separate s[0], s[1], and s[2], so the agent does not confuse calibration signals with defensible performance.

### Pragmatic value

C prefers defensible performance o[2] to emerging gains o[1] and a data and rubric gap o[0]. Building the reward model u[1] moves generic s[0] into calibration s[1], production deployment u[2] moves s[1] into sovereign s[2] and preserves it, while sharing data or renting generic AI u[0] preserves or restores the moat-exposed state.

### Policy reading

A reader should expect the policy to build the proprietary reward model while the belief is concentrated on generic s[0], then switch to deploy-and-refine once calibration s[1] or sovereignty s[2] becomes credible, and return to building if the belief slips back toward generic. Rent-or-share u[0] should remain unpursued because it never moves the system toward preferred observations.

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
- **Preference (`C`):** C = (-2.3, -0.1, 2.2) favors defensible specialized performance: o[2] (defensible performance) is most preferred, o[1] (specialization gains emerging) is intermediate, and o[0] (data and rubric gap) is least preferred.
- **Dynamics (`B`):** B makes sharing data or renting generic AI u[0] keep or return the enterprise to the generic moat-exposed state s[0] (0.90 from s[0]) and erode calibration and sovereign intelligence. Building a proprietary reward model u[1] is the main path from generic s[0] into calibration s[1] (0.47) and can advance calibration toward s[2] (0.30), but it disturbs s[2]. Deploying and refining in production u[2] is premature from s[0] (0.78 stays s[0]), is the strongest path from calibration s[1] to sovereign intelligence s[2] (0.45), and strongly maintains s[2] (0.84).
- **Prior (`D`):** D = (0.67, 0.21, 0.12) starts heavily on the generic and moat-exposed state s[0], reflecting the premise that enterprises have abundant intelligence available yet still struggle because agents lack key data and well-defined success rubrics, while leaving uncertainty over calibration and sovereignty.
- **Key tradeoff:** Renting generic intelligence quickly by sharing data with an AI lab versus investing in proprietary data preparation, employee-defined rubrics, and a specialized model that keeps the moat and lowers cost as calibration progresses into production.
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
- In this v2 Active Inference refinement, A, B, C, D, and E were redesigned so building, production deployment, and renting have state-contingent suitability; the entries remain hand-set illustrative priors designed around the essay's claims about data moats, rubrics, and specialization, not fitted to any enterprise dataset or benchmark.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 2 of 3 |
| Action counts (u0 / u1 / u2) | 0 / 4 / 8 |
| Normalized action entropy | 0.579 |
| Max single-action share | 0.667 |
| Preference gain | +0.737 |
| Mean chosen expected utility (EU) | 0.229 |
| Mean chosen information gain (IG) | 0.307 |
| Policy entropy (normalized mean) | 0.036 |
| Belief entropy, initial → final | 0.246 → 0.464 (reduction -0.218) |
| EFE recomputation max abs error | 3.21e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 2 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M08.json`](../../evidence/active_inference/M08.json). Recomputed from `evidence/models/M08/extracted.json`, `evidence/models/M08/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M08/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M08/simulation.json`
- Model evidence summary: `evidence/models/M08/summary.json`
- Active-inference analysis: `evidence/active_inference/M08.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
