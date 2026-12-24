<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M13 — A swarm will be useful only at the frontier

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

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
- **Dynamics (`B`):** B encodes action-conditioned progress: a single agent mostly holds routine tasks in s0 but barely moves s1 or s2; a small swarm converts s1 to s0 and makes some progress on s2; a large swarm converts s2 toward s1 and s0 while adding overhead on already routine s0 tasks.
- **Prior (`D`):** D puts most mass on routine and near-frontier tasks (s0 and s1), reflecting the essay's claim that for most tasks today a single agent is the better choice and frontier tasks are the exception.
- **Key tradeoff:** Paying swarm coordination cost and latency to crack tasks a single agent cannot finish versus defaulting to a single agent and leaving frontier problems unsolved, or over-provisioning swarms on routine work.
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

- This is a coarse 3x3x3 categorical POMDP that formalizes the essay's allocation logic; it is not an empirical forecast of agent performance or swarm economics.
- The model reduces task difficulty to three states and collapses swarm size, coordination protocol, and model generation into three actions and a fixed transition structure.
- Matrix entries are illustrative priors encoding the essay's qualitative claims, not estimates fitted to benchmark data such as the cited SQL-library bug-fixing test.
- The essay's specific benchmark and agent-count anecdotes are not represented numerically, and the model does not test whether the predictions hold.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M13/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
