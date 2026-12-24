<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M17 — The physical AI revolution

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M17` |
| Number | 17 |
| GNN model name | Hospital Physical-AI Task Router |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Life, Reengineered |
| Title | The physical AI revolution |
| Contributors | Eva Steinman, Daisy Wolf |
| Contributor team | Bio + Health |
| Source heading | Eva Steinman & Daisy Wolf, Bio + Health: The physical AI revolution |
| Source | [source anchor](https://www.a16z.news/i/229501557/eva-steinman-and-daisy-wolf-bio-health-the-physical-ai-revolution) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | yes |

## Idea and request

### Thesis

General-purpose robot models and cheaper hardware are making many hands-on clinical and behind-the-scenes hospital tasks automatable for the first time; even partial automation creates real value by relieving expensive, hard-to-staff roles and giving physicians back hours for judgment and care.

### Request or prediction

Predicts that in 2027 physical AI will spread across the hands-on tasks that determine how much care a health system can deliver, and invites builders working on physical AI for healthcare, in or out of the operating room, to get in touch.

### Source excerpt

> In 2027, we expect physical AI to spread across the many hands-on tasks that quietly determine how much care a health system can deliver.

Source: [Eva Steinman & Daisy Wolf, Bio + Health: The physical AI revolution](https://www.a16z.news/i/229501557/eva-steinman-and-daisy-wolf-bio-health-the-physical-ai-revolution) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Medical knowledge is easier to access than ever, but someone still has to deliver care through many small hands-on clinical and behind-the-scenes tasks.
2. Those tasks together determine how many patients a health system and doctor can actually see, and the roles are expensive and incredibly hard to staff.
3. General-purpose robot models and cheaper hardware make many of these tasks automatable for the first time.
4. Even partial automation creates real value, gives physicians back hours for judgment and care only they can provide, and expands the supply of medicine.

### Bottleneck

The hands-on tasks are numerous and varied across clinical and behind-the-scenes settings, and the roles are expensive and hard to staff; automation must work reliably enough in practice to return physician hours and expand care supply.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A hospital operations leader or task router deciding whether to keep a hands-on care task human-only, deploy partial physical AI, or scale physical AI across tasks.
- **Preference (`C`):** C favors expanded care supply: o2 (expanded care supply) is most preferred, o1 (partial automation value) next, and o0 (staffing constraint) least preferred.
- **Dynamics (`B`):** B encodes action-conditioned automation progress: keeping tasks human-only holds s0; deploying partial physical AI moves s0 to s1 and can reach s2; scaling across tasks moves s1 strongly to s2 and makes s2 sticky.
- **Prior (`D`):** D starts mostly in the human-only bottleneck state, reflecting the essay's starting point that care still depends on scarce hands-on staff.
- **Key tradeoff:** Deploying physical AI into varied hands-on tasks before it is fully reliable versus staying with human-only staffing that is expensive and hard to staff and caps care supply.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Human-only bottleneck | Hands-on tasks are performed entirely by scarce, expensive staff and constrain how many patients the system can see. |
| 1 | Partial physical-AI assistance | General-purpose robot models and cheaper hardware automate part of a task alongside staff, returning hours to physicians. |
| 2 | Scaled physical-AI task coverage | Physical AI spreads across clinical and behind-the-scenes tasks, expanding the supply of care. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Staffing constraint | Tasks are expensive and hard to staff and automation is absent or not yet viable. |
| 1 | Partial automation value | Physical AI handles part of a task, creating real value and freeing physician hours. |
| 2 | Expanded care supply | Scaled automation across tasks lets the health system and doctors see more patients. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Keep human-only | Continue staffing the task entirely with humans. |
| 1 | Deploy partial physical AI | Automate part of a hands-on task with general-purpose robot models and cheaper hardware. |
| 2 | Scale across tasks | Expand physical AI across clinical and behind-the-scenes tasks. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `task_automation_readiness` | `capability` | Observed readiness of general-purpose robot models and hardware for a given hands-on clinical or behind-the-scenes task. |
| `staffing_constraint_signal` | `resource` | Observed staffing cost and shortage pressure for hands-on roles that physical AI could relieve. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `physical_ai_routing_decision` | `option` | The chosen routing decision (human-only, partial physical AI, or scale across tasks) that downstream staffing and capacity models can treat as an observation. |
| `care_capacity_signal` | `outcome` | The expected effect on physician hours returned and patients seen per health system. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Physical AI spreads across hands-on clinical and behind-the-scenes tasks in 2027, even partial automation returns physician hours, and health systems can see more patients.
- **Failure signal:** Physical AI deployments fail to work reliably in hands-on tasks or do not relieve staffing constraints or expand care supply.
- **Observable metrics:**
  - number of hands-on tasks with physical AI deployed
  - physician hours returned per week
  - patients seen per health system or doctor
  - cost and staffing gap for automated roles

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the essay's task-automation logic; it is not an empirical forecast of hospital robotics adoption or a test of the thesis.
- The model collapses many clinical and behind-the-scenes tasks, robot capability, hardware cost, and staffing constraints into three states and three actions.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to hospital operations or robotics data.
- The essay's invitation to builders is represented as a call to action, not as an additional modeled agent.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M17/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
