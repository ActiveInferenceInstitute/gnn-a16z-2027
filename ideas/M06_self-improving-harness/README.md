<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M06 — AI applications will become self-improving harnesses

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M06` |
| Number | 6 |
| GNN model name | Self-Improving Harness |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | The Company That Learns |
| Title | AI applications will become self-improving harnesses |
| Contributors | Fabrizio Serafini |
| Contributor team | Apps |
| Source heading | Fabrizio Serafini, Apps: AI applications will become self-improving harnesses |
| Source | [source anchor](https://www.a16z.news/i/229501557/fabrizio-serafini-apps-ai-applications-will-become-self-improving-harnesses) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Idea and request

### Thesis

In 2027 a new kind of AI application will emerge—the self-improving harness—a combination of agents, tools, and evals that both completes a workflow and improves how that workflow gets done over time.

### Request or prediction

Serafini expects AI applications to become self-improving harnesses that turn failures into regression tests and new evals, turn successes into reusable methods, and test any change against a live eval set before adopting it, becoming more accurate, faster, and cheaper to run.

### Source excerpt

> Failures become regression tests and new evals. Successes become reusable methods.

Source: [Fabrizio Serafini, Apps: AI applications will become self-improving harnesses](https://www.a16z.news/i/229501557/fabrizio-serafini-apps-ai-applications-will-become-self-improving-harnesses) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Most current AI applications rely on prompts, skill files, and fixed logic that cannot learn from experience, so the same mistakes repeat and improvements require manual updates.
2. A self-improving harness combines agents, tools, and evals to perform two jobs: complete a workflow and improve how that workflow gets done over time.
3. Failures become regression tests and new evals, while successes become reusable methods.
4. Any proposed change is tested against a live eval set before being adopted, so accepted changes accumulate rather than regress.
5. Reliability improves and cost per task falls, making more work feasible to automate and expanding both what the application can do and the market it serves.

### Bottleneck

Building a trustworthy live eval loop and feedback capture that converts workflow outcomes into regression tests, reusable methods, and eval-gated changes instead of repeating mistakes or depending on manual updates.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** AI application team or harness controller choosing how to handle the next workflow execution and its improvement feedback.
- **Preference (`C`):** C favors a compounding self-improving application: o2 (compounding improvement) is preferred to o1 (eval-gated improvement), which is preferred to o0 (repeated failure and stagnation).
- **Dynamics (`B`):** B makes fixed execution keep a fixed-logic application stuck and lets an improving harness drift back without maintenance, makes capturing failures and successes move fixed-logic applications strongly into eval-gated learning, and makes eval-gated adoption move learning harnesses strongly into compounding improvement; compounding systems tend to persist under every action.
- **Prior (`D`):** D starts mostly in the fixed-logic application state because today most AI applications rely on prompts, skill files, and fixed logic that cannot learn from experience.
- **Key tradeoff:** Spending effort on evals, regression tests, reusable methods, and eval-gated adoption versus simply executing the workflow with fixed prompts and logic.
- **Horizon:** 20 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Fixed-logic application | Application runs on prompts, skill files, and fixed workflow logic; mistakes repeat and improvements depend on manual updates. |
| 1 | Eval-gated learning harness | Outcomes are captured as regression tests, new evals, and reusable methods, and candidate changes are tested against a live eval set before adoption. |
| 2 | Compounding system of intelligence | The harness reliably improves accuracy, speed, and cost per task over time, making more work feasible to automate and expanding its market. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Repeated failure and stagnation | The same mistakes recur, manual intervention is needed, and reliability or cost per task is not improving. |
| 1 | Eval-gated improvement | New regression tests, evals, and reusable methods are adopted after passing the live eval set, yielding measurable but not yet compounding gains. |
| 2 | Compounding improvement | Accuracy rises and cost per task falls over time, so additional work becomes feasible to automate and the served market expands. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Execute with fixed harness | Complete the workflow using current prompts, skill files, and fixed logic without capturing new learning. |
| 1 | Capture failures and successes | Convert failures into regression tests and new evals, and turn successes into reusable methods. |
| 2 | Eval-gate and adopt a change | Test a proposed harness change against the live eval set and adopt it only if it passes. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `workflow_execution_outcome` | `outcome` | Observed success, failure, accuracy, latency, and cost of each workflow execution as feedback to the harness. |
| `live_eval_set_signal` | `evidence` | Current regression tests and live eval set pass or fail results used to gate candidate changes. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `harness_improvement_action` | `option` | Chosen action (fixed execution, capture evals and methods, or eval-gated adoption) that workflow and eval models can treat as an observation. |
| `harness_maturity_state` | `state` | Inferred maturity stage of the self-improving harness passed to workflow automation and market-expansion models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Over time the application becomes more accurate, faster, and cheaper to run as failures become regression tests and new evals, successes become reusable methods, and eval-gated changes are adopted to expand feasible automation.
- **Failure signal:** Mistakes repeat, improvements still depend on manual updates, candidate changes are adopted without passing a live eval set or never adopted, and reliability and cost per task stagnate.
- **Observable metrics:**
  - repeated-mistake rate and regression test coverage
  - accuracy on the live eval set
  - cost and latency per completed task
  - share of harness changes adopted after passing evals
  - share of workflow tasks feasible to automate

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical application-performance model or a forecast for any specific enterprise workflow.
- It collapses the two jobs (complete a workflow and improve how it gets done) and the three feedback mechanisms into three actions and a single maturity ladder.
- It assumes the live eval set faithfully represents production quality; eval overfitting, gaming, and distribution shift are not modeled.
- Accuracy, speed, and cost are combined into one preferred observation class rather than tracked as separate outcomes; matrix entries and the 20-step horizon are illustrative priors, not fitted telemetry.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M06/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
