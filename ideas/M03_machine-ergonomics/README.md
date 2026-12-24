<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M03 — Machine ergonomics

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M03` |
| Number | 3 |
| GNN model name | Machine-Ergonomic Factory Retrofitter |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Intelligence Gets Physical |
| Title | Machine ergonomics |
| Contributors | Will Bitsky |
| Contributor team | American Dynamism |
| Source heading | Will Bitsky, American Dynamism: Machine ergonomics |
| Source | [source anchor](https://www.a16z.news/i/229501557/will-bitsky-american-dynamism-machine-ergonomics) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Idea and request

### Thesis

Just as software was overhauled for agentic use in 2026, physical manufacturing infrastructure will be retrofitted in 2027 for intelligent machines—encoding production logic and process knowledge into the factory itself.

### Request or prediction

Bitsky predicts 2027 will bring the rise of machine ergonomics: an overhaul of factories, tools, and hardware for data collection, model training, and fleet management, designed for human-machine teaming and cellular, composable production in anticipation of robotic automation.

### Source excerpt

> Just as computational logic is etched into silicon, production logic needs to be encoded into the factory itself. Process knowledge needs to be embodied.

Source: [Will Bitsky, American Dynamism: Machine ergonomics](https://www.a16z.news/i/229501557/will-bitsky-american-dynamism-machine-ergonomics) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. The digital world relaxed human-centric ergonomic constraints in 2026 to retrofit developer tools, data infrastructure, and applications for agents.
2. The same shift now reaches manufacturing and supply chains, where infrastructure built around human ergonomics is ill-suited to intelligent machines.
3. Factories are overhauled for data collection, model training, and fleet management, with sensor and camera placement optimized for RL and simulation.
4. Production logic is encoded into the factory and process knowledge is embodied in cellular, composable production cells and human-machine teams.
5. Technicians gain productivity and safety alongside machines, preparing the ground for robotic automation that arrives later rather than overnight.

### Bottleneck

Automation comes last: robot models and deployment motions take time to improve, so the binding constraint is retrofitting factories, tools, and hardware for data collection, model training, and fleet management before robots can be deployed.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Factory operations lead choosing which retrofitting lever to apply next to make a plant ready for intelligent machines and eventual robotic automation.
- **Preference (`C`):** C favors machine-ergonomic readiness: o2 (machine-ergonomic readiness) is preferred to o1 (partial instrumentation and teaming), which is preferred to o0 (human-centric friction).
- **Dynamics (`B`):** B makes instrumentation move a legacy plant strongly toward partial instrumentation, makes human-machine teaming redesign strengthen and extend teaming cells, and makes encoding production logic move an instrumented plant strongly into a machine-ergonomic cellular state; legacy plants are sticky and machine-ergonomic plants tend to persist under every action.
- **Prior (`D`):** D starts mostly in the human-ergonomic legacy state because existing factories, tools, and hardware were built around human use rather than modern production logic.
- **Key tradeoff:** Spending on data instrumentation, cell redesign, and process encoding now while robotic models and deployment motions are still maturing, rather than waiting or forcing automation prematurely before the factory is ready.
- **Horizon:** 16 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Human-ergonomic legacy plant | Layout, tools, and sensor coverage are designed around human operators, process knowledge is tacit, and little production data is machine-readable. |
| 1 | Instrumented human-machine teaming plant | Sensors, cameras, cellular modules, and technician workflows begin capturing process knowledge and encoding parts of production logic. |
| 2 | Machine-ergonomic cellular plant | Production logic is embodied in composable, extensible cells with data pipelines ready for RL, model training, and fleet management. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Human-centric friction | Process knowledge remains tacit with technicians, sensor coverage is poor, and layouts and tools still assume purely human ergonomics. |
| 1 | Partial instrumentation and teaming | Data collection and human-machine teaming are improving technician productivity and safety, and some process knowledge is becoming machine-readable. |
| 2 | Machine-ergonomic readiness | Cellular, composable production cells, RL-ready sensor placement, and fleet management pipelines make the plant ready for intelligent machines. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Instrument for data collection | Overhaul sensor and camera placement for RL and simulation, protecting IP while capturing machine-readable production data. |
| 1 | Redesign for human-machine teaming | Reconfigure layouts and tools into cellular, composable cells that empower technicians to raise productivity and safety alongside machines. |
| 2 | Encode production logic | Embody process knowledge into the factory itself and build model-training and fleet-management infrastructure for future robotic automation. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `factory_data_readiness` | `information` | Observed availability of machine-readable sensor, camera, and process data from the plant, treated as evidence of instrumentation progress. |
| `robot_deployment_maturity` | `capability` | Observed maturity of robot models and deployment motions, indicating how much factory retrofitting must lead eventual automation. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `retrofit_action_signal` | `option` | Chosen plant retrofit lever (instrumentation, human-machine teaming, or encoded production logic) that robotics and workforce models can treat as an observation. |
| `factory_readiness_state` | `state` | Inferred machine-ergonomic readiness stage passed to robotics, supply-chain, and workforce-planning models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Factories show more machine-readable process data, cellular and composable layouts, and human-machine teaming that raises technician productivity and safety while preparing data and fleet infrastructure for later robot deployment.
- **Failure signal:** Retrofits leave process knowledge tacit and layouts human-centric, collected data is unusable for RL or training, or automation is forced before data, model, and fleet infrastructure are ready.
- **Observable metrics:**
  - share of production steps instrumented for machine-readable data
  - share of process knowledge documented and encoded into factory systems
  - technician productivity and safety incident rates
  - time and cost to onboard a robot policy in the plant
  - modularity and reusability of production cells

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical factory model or a forecast for any manufacturing sector.
- It collapses overlapping retrofit levers—sensor placement, cellular layout, human-machine teaming, process encoding, and fleet management—into three actions and three hidden states.
- The readiness ladder is monotone, whereas the essay stresses that automation comes last and that v1 factories mix craftsmanship and brute force; state s2 represents machine-ergonomic readiness, not full autonomy.
- Matrix entries and the 16-step horizon are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to factory or labor data.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M03/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
