<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M07 — Every team operates like engineering

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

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

## Figure

![Model 7 (M07) — Goal-to-Experiment Business Loop](../../manuscript/figures/models/M07.png)

[Figure file](../../manuscript/figures/models/M07.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The agent must infer whether the business goal is actually off-target and uncalibrated (s[0]), has a promising candidate under live test (s[1]), or has a validated outcome (s[2]), but it observes only noisy experiment evidence: a prediction-reality gap (o[0]), an unconfirmed signal (o[1]), or validated progress (o[2]). Simulation and partial pilots make this state genuinely uncertain because predicted and actual outcomes can diverge.

### Epistemic value

Simulating many candidates and running a limited live pilot resolve the ambiguity between uncalibrated hypotheses and genuine lift. Information gain IG(u)=I(S';O) rewards probes that produce observations separating s[0], s[1], and s[2], so the agent keeps testing when the evidence is ambiguous rather than trusting a stale prediction.

### Pragmatic value

C prefers validated goal progress o[2] to a promising unconfirmed signal o[1] and a prediction-reality gap o[0]. Simulation moves s[0] toward s[1], a live pilot moves s[1] toward s[2], and scaling u[2] preserves s[2], while premature scaling from s[0] or s[1] is likely to waste budget and regress.

### Policy reading

A reader should expect a state-contingent loop: simulation while the belief is concentrated on uncalibrated s[0], live piloting once belief shifts to promising s[1], and scaling once s[2] is credible, with occasional returns to simulation when a validated state is disturbed or uncertainty rises. A single action chosen at every timestep would indicate the belief is not driving policy.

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
- **Preference (`C`):** C = (-2.2, -0.1, 2.2) favors validated progress toward the business goal: o[2] (validated goal progress) is most preferred, o[1] (promising but unconfirmed signal) is intermediate, and o[0] (prediction-reality gap) is least preferred.
- **Dynamics (`B`):** B makes simulation u[0] the strong probe from off-target s[0] toward promising candidate s[1] (0.78) and keeps a live candidate in s[1] (0.70), but it disturbs a validated outcome s[2] (only 0.35 stay). A small live pilot u[1] is weak from uncalibrated s[0] (0.55 stays s[0]) but strongly validates from s[1] (0.77 to s[2]) while disturbing s[2]. Scaling u[2] is premature from s[0]/s[1] and most often regresses or leaves them unvalidated, but strongly maintains validated s[2] (0.85).
- **Prior (`D`):** D = (0.66, 0.22, 0.12) places most mass on the off-target and uncalibrated state s[0] because a new business goal begins with untested hypotheses and simulations that are not yet trusted, while retaining meaningful uncertainty over s[1] and s[2].
- **Key tradeoff:** Spending cheap simulated iterations to search broadly, versus paying for live pilots that validate a candidate, versus avoiding unnecessary simulation or premature scaling once an outcome is validated.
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
- In this v2 Active Inference refinement, A, B, C, D, and E were redesigned so that simulation, piloting, and scaling have state-contingent suitability; the entries remain hand-set illustrative priors, not fitted parameters, and the model collapses diverse business functions and experiment types into three hidden states, three observation classes, and three actions.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 3 of 3 |
| Action counts (u0 / u1 / u2) | 3 / 5 / 4 |
| Normalized action entropy | 0.981 |
| Max single-action share | 0.417 |
| Preference gain | +0.690 |
| Mean chosen expected utility (EU) | 0.586 |
| Mean chosen information gain (IG) | 0.277 |
| Policy entropy (normalized mean) | 0.109 |
| Belief entropy, initial → final | 0.246 → 0.355 (reduction -0.109) |
| EFE recomputation max abs error | 2.77e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 2 distinct actions, gates PASS → v2: 3 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M07.json`](../../evidence/active_inference/M07.json). Recomputed from `evidence/models/M07/extracted.json`, `evidence/models/M07/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M07/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M07/simulation.json`
- Model evidence summary: `evidence/models/M07/summary.json`
- Active-inference analysis: `evidence/active_inference/M07.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
