<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M17 — The physical AI revolution

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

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

## Figure

![Model 17 (M17) — Hospital Physical-AI Task Router](../../manuscript/figures/models/M17.png)

[Figure file](../../manuscript/figures/models/M17.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The hospital operations leader cannot directly observe how automatable each hands-on task currently is; staffing constraints, partial automation value, and expanded care supply are noisy signals of whether a task is human-only, partially assisted, or scaled across tasks.

### Epistemic value

Deploying partial physical AI generates observations about robot reliability and staffing relief, and the information-gain term rewards partial deployments that most clearly reveal whether a task is ready to scale across clinical and behind-the-scenes settings.

### Pragmatic value

C ranks expanded care supply above partial automation value and above staffing constraints; actions achieve it by deploying partial physical AI to return physician hours and then scaling tasks once reliability is demonstrated.

### Policy reading

The expected policy deploys partial physical AI from the human-only bottleneck, scales across tasks once partial automation value is observed, then returns to partial deployment to sustain coverage and reliability; keeping every task human-only is a dominated fallback. A trajectory that never leaves human-only staffing despite staffing pressure, or scales immediately without partial evidence, would indicate poor state inference.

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
- **Dynamics (`B`):** B encodes action-conditioned automation progress: keeping tasks human-only holds s0 but collapses partial and scaled coverage; deploying partial physical AI moves s0 to s1 and is also what sustains s2 with a human in the loop; scaling across tasks moves s1 strongly to s2 but delivers little value from a human-only start and degrades s2 when it outruns oversight.
- **Prior (`D`):** D starts mostly in the human-only bottleneck state, reflecting the essay's starting point that care still depends on scarce hands-on staff.
- **Key tradeoff:** Deploying physical AI into varied hands-on tasks before it is fully reliable versus staying with human-only staffing that is expensive and hard to staff and caps care supply; partial deployment is both the entry move and the maintenance move, while human-only routing remains a dominated fallback.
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

- This is a coarse 3x3x3 categorical POMDP that formalizes the essay's task-automation logic; it is not an empirical forecast of hospital robotics adoption or a test of the thesis. Its v2 refinement makes action suitability state-contingent, so the simulated policy switches between partial deployment and scaling as beliefs change, while human-only routing remains a deliberately dominated fallback.
- The model collapses many clinical and behind-the-scenes tasks, robot capability, hardware cost, and staffing constraints into three states and three actions.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to hospital operations or robotics data.
- The essay's invitation to builders is represented as a call to action, not as an additional modeled agent.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 2 of 3 |
| Action counts (u0 / u1 / u2) | 0 / 7 / 5 |
| Normalized action entropy | 0.618 |
| Max single-action share | 0.583 |
| Preference gain | +0.767 |
| Mean chosen expected utility (EU) | 0.661 |
| Mean chosen information gain (IG) | 0.409 |
| Policy entropy (normalized mean) | 0.191 |
| Belief entropy, initial → final | 0.637 → 0.321 (reduction +0.316) |
| EFE recomputation max abs error | 1.57e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 2 distinct actions, gates PASS → v2: 2 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M17.json`](../../evidence/active_inference/M17.json). Recomputed from `evidence/models/M17/extracted.json`, `evidence/models/M17/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M17/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M17/simulation.json`
- Model evidence summary: `evidence/models/M17/summary.json`
- Active-inference analysis: `evidence/active_inference/M17.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
