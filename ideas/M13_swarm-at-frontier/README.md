<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M13 — A swarm will be useful only at the frontier

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M13` |
| Number | 13 |
| GNN model name | Frontier-Task Swarm Allocator |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | The Company That Learns |
| Title | A swarm will be useful only at the frontier |
| Contributors | Andrew Tretyakov |
| Contributor team | Frontier |
| Source heading | Andrew Tretyakov, Frontier: A swarm will be useful only at the frontier |
| Source | [source anchor](https://www.a16z.news/i/229501557/andrew-tretyakov-frontier-a-swarm-will-be-useful-only-at-the-frontier) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 13 (M13) — Frontier-Task Swarm Allocator](../../manuscript/figures/models/M13.png)

[Figure file](../../manuscript/figures/models/M13.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The orchestrator cannot directly observe where a task sits relative to the current model frontier; it must infer whether observed progress signals come from a routine task that a single agent solved cleanly, a near-frontier task yielding partial progress, or a frontier task causing repeated failures, under noisy readouts and shifting model generations.

### Epistemic value

Allocating a small or large team produces progress readouts that separate the three positions: the information-gain term rewards the allocation whose success or failure most sharply distinguishes routine, near-frontier, and frontier work, so a small team is tried before a large one while the belief is still spread.

### Pragmatic value

C ranks clean single-agent success above partial progress and above repeated failure; actions achieve this by matching allocation size to the inferred task state so that routine work stays on a single agent and coordinated swarms resolve near-frontier and frontier tasks.

### Policy reading

A genuine Active Inference policy re-sizes as belief moves along the ladder: a single agent while work looks routine, a small swarm when near-frontier progress appears, and a large swarm when repeated failure marks frontier work, then back down as work is resolved. A fixed allocation that ignores progress signals, or persistent single-agent lock-in on frontier failures, would indicate the model is not adapting.

## Idea and request

### Thesis

Teams of coordinating agents are worth their coordination cost only on tasks at the frontier of current model capability; as models improve, the just-right number of agents for any task falls, eventually to one, so swarms migrate to the hardest open problems.

### Request or prediction

Predicts that in 2027 the just-right number of agents for a given task will fall with each model generation and that swarms will move to problems current models find hardest, such as formal proofs and open research questions, while advising a single agent for most tasks today.

### Source excerpt

> They’ll move to the problems the current model finds hardest, like formal proofs and open research questions. A swarm will always be most useful at the frontier.

Source: [Andrew Tretyakov, Frontier: A swarm will be useful only at the frontier](https://www.a16z.news/i/229501557/andrew-tretyakov-frontier-a-swarm-will-be-useful-only-at-the-frontier) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. A single capable agent often beats a multi-agent swarm on quality, cost, and latency per task because coordination adds overhead.
2. Better models waste fewer attempts, so work that previously needed many agents fits into fewer hands, lowering the just-right swarm size each generation.
3. More capable models can also coordinate larger swarms, letting swarms attack harder problems such as formal proofs and open research questions.
4. As routine tasks fall within single-agent reach, swarms are pushed to the frontier where the current model struggles most.

### Bottleneck

Coordination overhead and per-task cost and latency of multi-agent teams versus the capability ceiling of a single agent; swarms only pay off when a task is hard enough that one agent cannot do it.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An engineering lead or orchestrator deciding how many agents to assign to a task.
- **Preference (`C`):** C favors efficient task resolution: o0 (clean single-agent success) is most preferred, o1 (partial progress or small-team gain) next, and o2 (repeated single-agent failure) least preferred.
- **Dynamics (`B`):** B encodes action-conditioned progress with a built-in frontier ladder: a single agent mostly sustains routine work in s0 but barely moves s1 or s2, so clearing routine work can expose the next, harder slice; a small swarm pulls near-frontier work back to s0 and makes partial progress on s2; a large swarm converts frontier work toward s1 and s0 but adds churn on routine s0 work and can confuse near-frontier s1 work. Each action is right-sized only for one inferred position.
- **Prior (`D`):** D spreads mass across all three positions (0.45 routine, 0.35 near-frontier, 0.20 frontier), with routine work the largest single share but enough near-frontier and frontier mass that the orchestrator must infer the position rather than assume it.
- **Key tradeoff:** Paying swarm coordination cost and latency to crack tasks a single agent cannot finish versus defaulting to a single agent and leaving frontier problems unsolved, or over-provisioning swarms on routine work; the right allocation depends on the inferred position, not on a fixed preference for larger teams.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Routine task | Task is within reliable single-agent capability, so a swarm would add coordination overhead without a quality gain. |
| 1 | Near-frontier task | Task is at the edge of single-agent ability, where a small coordinated team reduces failed attempts. |
| 2 | Frontier task | Task is beyond single-agent reach, such as a formal proof or open research question, and needs a large coordinated swarm. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Clean single-agent success | A single-agent attempt solves the task cheaply and quickly, indicating a routine task. |
| 1 | Partial progress or small-team gain | A single agent struggles while a small coordinated team makes measurable progress. |
| 2 | Repeated single-agent failure | Single-agent attempts stall, the signature of a frontier task. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Single agent | Assign one agent to the task for the lowest coordination cost and latency. |
| 1 | Small coordinated swarm | Assign a small team of coordinating agents to a near-frontier task. |
| 2 | Large coordinated swarm | Assign a large swarm with shared coordination to a frontier task. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `task_difficulty_signal` | `state` | Observed evidence of how far a task exceeds current single-agent capability, mapped to observations o0, o1, and o2. |
| `model_generation_capability` | `capability` | Upstream readout of the current model generation's capability, which shifts the task frontier and the just-right swarm size. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `swarm_size_allocation` | `coordination` | The chosen allocation (single agent, small swarm, or large swarm) that downstream orchestration and cost models can treat as an observation. |
| `frontier_task_flag` | `option` | Signal that a task has been classified as frontier work warranting coordinated multi-agent effort. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Across successive model generations, the chosen agent count per task falls while task completion quality and cost or latency hold or improve, and multi-agent allocations concentrate on tasks single agents fail.
- **Failure signal:** Swarms are routinely assigned to tasks a single agent solves faster and cheaper, or single-agent allocations persist on frontier tasks that coordinated teams could complete.
- **Observable metrics:**
  - agents assigned per task over successive model generations
  - task completion quality by allocation size
  - cost and latency per completed task
  - share of swarm deployments on tasks where single-agent attempts fail

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the essay's allocation logic; it is not an empirical forecast of agent performance or swarm economics. Its v2 refinement makes allocation suitability state-contingent, so the simulated policy switches among single-agent, small-swarm, and large-swarm allocations as beliefs about task difficulty change.
- The model reduces task difficulty to three states and collapses swarm size, coordination protocol, and model generation into three actions and a fixed transition structure.
- Matrix entries are illustrative priors encoding the essay's qualitative claims, not estimates fitted to benchmark data such as the cited SQL-library bug-fixing test.
- The essay's specific benchmark and agent-count anecdotes are not represented numerically, and the model does not test whether the predictions hold.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 3 of 3 |
| Action counts (u0 / u1 / u2) | 7 / 4 / 1 |
| Normalized action entropy | 0.808 |
| Max single-action share | 0.583 |
| Preference gain | +0.439 |
| Mean chosen expected utility (EU) | 0.937 |
| Mean chosen information gain (IG) | 0.305 |
| Policy entropy (normalized mean) | 0.219 |
| Belief entropy, initial → final | 0.553 → 0.145 (reduction +0.409) |
| EFE recomputation max abs error | 1.54e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 2 distinct actions, gates PASS → v2: 3 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M13.json`](../../evidence/active_inference/M13.json). Recomputed from `evidence/models/M13/extracted.json`, `evidence/models/M13/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M13/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M13/simulation.json`
- Model evidence summary: `evidence/models/M13/summary.json`
- Active-inference analysis: `evidence/active_inference/M13.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
