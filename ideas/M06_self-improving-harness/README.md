<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M06 — AI applications will become self-improving harnesses

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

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

## Figure

![Model 6 (M06) — Self-Improving Harness](../../manuscript/figures/models/M06.png)

[Figure file](../../manuscript/figures/models/M06.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The harness controller cannot directly observe whether an application is still a fixed-logic script, an eval-gated learning harness, or a compounding system; observations are repeated failure and stagnation, eval-gated improvement, or compounding improvement, and noisy workflow outcomes make the true maturity stage uncertain.

### Epistemic value

Capturing failures and successes as regression tests, new evals, and reusable methods generates the evidence that distinguishes stagnation from genuine learning, so capture actions carry high expected state information gain I(S';O) when harness maturity is ambiguous; eval-gated changes resolve whether improvements hold on the live eval set.

### Pragmatic value

C = (-1.30, 0.10, 1.15) prefers compounding improvement over eval-gated improvement over repeated failure. Eval-gated adoption converts an eval-gated harness into a compounding system, and executing with the current harness harvests that compounding state; fixed execution in an early state yields the least preferred observation.

### Policy reading

Expect feedback capture to dominate while the application is fixed-logic or its maturity is ambiguous, eval-gated adoption once a live eval harness exists, and plain harness execution at maturity with a residual adoption share, because adoption stays within a small expected-free-energy margin of execution; capture and adoption should return when observations show stagnation or regression.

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
- **Preference (`C`):** C = (-1.30, 0.10, 1.15) favors a compounding self-improving application: o2 (compounding improvement) is preferred to o1 (eval-gated improvement), which is preferred to o0 (repeated failure and stagnation).
- **Dynamics (`B`):** B makes executing with the current harness keep a fixed-logic application stuck (0.88 on s0) while harvesting a compounding system at maturity (0.76 on s2); capturing failures and successes moves a fixed-logic application into eval-gated learning (0.65) and is only maintenance once evals exist; eval-gated adoption stalls from fixed logic (0.86 on s0), converts a learning harness into compounding improvement (0.54 from s1), and at s2 still carries regression risk (0.35 back to eval-gated learning) because changes adopted without fresh evidence destabilize.
- **Prior (`D`):** D = (0.75, 0.18, 0.07) starts mostly in the fixed-logic application state because today most AI applications rely on prompts, skill files, and fixed logic, with residual uncertainty about informal learning so observation can still redirect the policy.
- **Key tradeoff:** Spending effort capturing failures and successes as regression tests, new evals, and reusable methods and eval-gating each change, versus simply executing the workflow with the current harness; improvement compounds only when capture and eval-gated adoption precede execution at maturity.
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
| 0 | Execute workflow with current harness | Complete the workflow using the current harness (prompts, tools, reusable methods) without changing it; in a compounding harness this maintains reliable, low-cost execution. |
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
- This v2 Active Inference refinement makes execution, feedback capture, and eval-gated adoption state-contingent and adds an explicit pragmatic/epistemic decomposition; probabilities remain illustrative priors designed to show belief-contingent switching, not fitted application telemetry.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 3 of 3 |
| Action counts (u0 / u1 / u2) | 12 / 4 / 4 |
| Normalized action entropy | 0.865 |
| Max single-action share | 0.600 |
| Preference gain | +0.798 |
| Mean chosen expected utility (EU) | 0.293 |
| Mean chosen information gain (IG) | 0.314 |
| Policy entropy (normalized mean) | 0.446 |
| Belief entropy, initial → final | 0.191 → 0.196 (reduction -0.005) |
| EFE recomputation max abs error | 2.36e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 3 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M06.json`](../../evidence/active_inference/M06.json). Recomputed from `evidence/models/M06/extracted.json`, `evidence/models/M06/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M06/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M06/simulation.json`
- Model evidence summary: `evidence/models/M06/summary.json`
- Active-inference analysis: `evidence/active_inference/M06.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
