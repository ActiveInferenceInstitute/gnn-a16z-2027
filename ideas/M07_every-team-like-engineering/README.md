<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M07 — Every team operates like engineering

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M07` |
| Number | 7 |
| GNN model name | Goal-to-Experiment Business Loop |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | The Company That Learns |
| Title | Every team operates like engineering |
| Contributors | Seema Amble |
| Contributor team | Apps |
| Source heading | Seema Amble, Apps: Every team operates like engineering |
| Source | [source anchor](https://www.a16z.news/i/229501557/seema-amble-apps-every-team-operates-like-engineering) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Idea and request

### Thesis

Companies will reorganize work so agents take a messy business goal and run the change-measure-decide loop that coding agents already demonstrate across marketing, onboarding, pricing, claims, and other measurable teams, and a system connecting a business goal to experiments, live rollouts, and a decision record will be needed.

### Request or prediction

Seema Amble predicts that every team will increasingly operate like engineering as agents act across a team's tools to pursue measurable goals, and points builders to the missing system that connects a business goal to simulations, live rollouts, and a record of which decisions worked.

### Source excerpt

> A system needs to exist that connects a business goal to experiments, live rollouts, and a record of which decisions worked.

Source: [Seema Amble, Apps: Every team operates like engineering](https://www.a16z.news/i/229501557/seema-amble-apps-every-team-operates-like-engineering) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Coding agents established the template: an agent makes a change, runs it, measures the result, and uses that result to decide what to try next.
2. Agents act across the tools a team uses and observe how a decision turned out, while falling model costs unlock simulations at scale.
3. An agent given a measurable goal tests campaigns or options against simulated buyers, then runs the most promising ones with a small live audience.
4. The gap between predicted and actual outcomes shapes where the next dollar goes, while environments calibrated against real outcomes keep the loop honest.
5. Because pilots that once took months can be tried far more often, the contribution expects teams to try roughly 1000x more ideas.

### Bottleneck

Turning a business goal into an operational loop requires places for agents to experiment, environments kept calibrated against real outcomes, control over which experiments reach customers, and an audit trail of what the agent tried and why; the approach starts where outcomes are measurable and enough history exists to build a believable simulation.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An experiment-orchestrating agent, or the business experiment system guiding it, that pursues a measurable business goal and chooses how to spend the next unit of effort.
- **Preference (`C`):** C favors validated progress toward the business goal: o2 (validated goal progress) is preferred to o1 (promising but unconfirmed signal), which is preferred to o0 (prediction-reality gap).
- **Dynamics (`B`):** B makes simulated experiments strong at exploring from the off-target state but weak at final validation, makes a small live pilot the main path from promising candidate to validated outcome, and makes premature scaling from an unvalidated state likely to waste budget and regress.
- **Prior (`D`):** D places most mass on the off-target and uncalibrated state because a new business goal begins with untested hypotheses and simulations that are not yet trusted.
- **Key tradeoff:** Spending cheap simulated iterations to search broadly versus paying for live pilots and full rollouts that can actually validate a move against real customer outcomes.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Off-target and uncalibrated | The agent's hypotheses are unvalidated and the simulation may diverge from real buyer or customer outcomes. |
| 1 | Promising candidate under live test | A candidate move has emerged from simulation and is being tested with a small live audience while predicted and actual results remain uncertain. |
| 2 | Validated outcome | A decision has been shown to move the business goal under calibrated real-world measurement and is ready to scale. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Prediction-reality gap | Measured results miss the goal and simulation predictions diverge from what actually happened. |
| 1 | Promising but unconfirmed signal | Simulation or a small live pilot shows partial lift toward the goal without enough evidence to commit. |
| 2 | Validated goal progress | A live, calibrated measurement shows the move closes the gap to the stated business goal. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Simulate candidates | Run many cheap experiments against simulated buyers or calibrated environments to search the option space. |
| 1 | Run small live pilot | Test the most promising candidate with a limited live audience and compare predicted with actual outcomes. |
| 2 | Scale validated move | Roll the proven decision out to customers and record what was tried and why. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `business_goal_signal` | `outcome` | Measured progress toward the business goal, such as qualified leads, onboarding time, or churn, that the agent treats as an observation. |
| `simulation_calibration_signal` | `evidence` | Evidence on how closely simulated or predicted experiment results match live outcomes, used to judge whether a candidate is validated. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `experiment_allocation_decision` | `option` | Three-level signal (simulate, small live pilot, scale) describing how the agent will spend the next unit of experiment budget. |
| `experiment_audit_record` | `evidence` | Record of what the agent tried, which experiment reached customers, and why, usable downstream for auditing and learning. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Agents given a measurable business goal try many more experiments per unit budget, calibrate predictions against live outcomes, and reach the goal faster with a usable decision audit trail.
- **Failure signal:** Simulations stay uncalibrated, live rollouts miss the target or expose customers to failed experiments, or organizations cannot connect goals to experiments and records of what was tried.
- **Observable metrics:**
  - number of experiments tried per unit budget
  - gap between predicted and realized experiment outcomes
  - measured progress toward the stated business goal
  - share of live rollouts preceded by a recorded decision rationale

## Assumptions and limits

- This is a coarse 3x3x3 illustrative categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of the thesis.
- The essay's preconditions (measurable outcomes, enough history for a believable simulation, and more options than anyone has time to try) are assumed rather than modeled.
- Matrix entries are hand-set illustrative priors, not fitted parameters, and the model collapses diverse business functions and experiment types into three hidden states, three observation classes, and three actions.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M07/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
