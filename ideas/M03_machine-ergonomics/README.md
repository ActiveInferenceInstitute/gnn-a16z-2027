<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M03 — Machine ergonomics

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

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

## Figure

![Model 3 (M03) — Machine-Ergonomic Factory Retrofitter](../../manuscript/figures/models/M03.png)

[Figure file](../../manuscript/figures/models/M03.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The operations lead cannot directly observe machine-ergonomic readiness: retrofit work lands unevenly, technician productivity is a noisy readout, and sensor coverage can look good while process knowledge stays tacit, so the belief over s0/s1/s2 must be inferred before the next phase of capital is committed.

### Epistemic value

Instrumentation is the informative action while the plant looks legacy: its outcome reveals how much of the process is already machine-readable, so expected state information gain keeps data collection ahead of premature cell redesign or encoding.

### Pragmatic value

C ranks o2 above o1 above o0, so expected utility rewards the levers that move the plant toward cellular, machine-ergonomic readiness: teaming redesign from s1 and encoded production logic from s2, while redesign in a legacy plant buys friction.

### Policy reading

Expect an instrumentation-led policy while s0 dominates the belief, a switch to teaming redesign once the plant is instrumented, and an encoding-led policy with a substantial teaming tail at s2, because redesign remains within a small expected-free energy margin of encoding but carries the risk of disturbing working cells.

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
- **Preference (`C`):** C = (-1.20, 0.08, 1.08) ranks o2 (machine-ergonomic readiness) above o1 (partial instrumentation and teaming) above o0 (human-centric friction), so pragmatic value rewards a plant that machines can actually work in, not merely one that is wired.
- **Dynamics (`B`):** B makes instrumentation the only lever that reliably leaves s0 (0.63 into s1), while redesigning cells (0.85 on s0) or encoding production logic (0.88 on s0) before data exists mostly leaves the legacy plant unchanged. From s1 teaming redesign reaches s2 with 0.53 and encoding with 0.38; at s2 encoded production logic holds readiness with 0.78, teaming redesign with 0.53 (it can disturb working cells), and instrumentation with only 0.35.
- **Prior (`D`):** D = (0.75, 0.19, 0.06) starts mostly in the human-ergonomic legacy state because existing factories, tools, and hardware were built around human use rather than modern production logic.
- **Key tradeoff:** Instrumenting for data now (cheap, high expected information gain while readiness is unknown) versus redesigning cells and encoding production logic (higher expected utility once instrumentation exists) versus waiting for robot models to mature before paying for retrofits that may be obsolete.
- **Horizon:** 16 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Human-ergonomic legacy plant | Layout, tools, and sensor coverage are designed around human operators, process knowledge is tacit, and little production data is machine-readable. |
| 1 | Instrumented human-machine teaming plant | Sensors, cameras, and cellular modules make production data machine-readable, and layouts and technician workflows are being rebuilt into human-machine teams. |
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
- The v2 Active Inference refinement makes the retrofit policy readiness-contingent (instrument, then redesign, then encode); its rollout statistics describe that illustrative decision architecture rather than measured plant behavior.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 3 of 3 |
| Action counts (u0 / u1 / u2) | 4 / 3 / 9 |
| Normalized action entropy | 0.896 |
| Max single-action share | 0.562 |
| Preference gain | +0.567 |
| Mean chosen expected utility (EU) | 0.218 |
| Mean chosen information gain (IG) | 0.295 |
| Policy entropy (normalized mean) | 0.538 |
| Belief entropy, initial → final | 0.206 → 0.202 (reduction +0.004) |
| EFE recomputation max abs error | 2.74e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 3 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M03.json`](../../evidence/active_inference/M03.json). Recomputed from `evidence/models/M03/extracted.json`, `evidence/models/M03/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M03/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M03/simulation.json`
- Model evidence summary: `evidence/models/M03/summary.json`
- Active-inference analysis: `evidence/active_inference/M03.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
