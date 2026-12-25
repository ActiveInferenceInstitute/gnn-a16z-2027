<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M04 — The next killer model use case is physical design

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M04` |
| Number | 4 |
| GNN model name | Physical Design Verification Loop |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Intelligence Gets Physical |
| Title | The next killer model use case is physical design |
| Contributors | Shangda Xu |
| Contributor team | Growth |
| Source heading | Shangda Xu, Growth: The next killer model use case is physical design |
| Source | [source anchor](https://www.a16z.news/i/229501557/shangda-xu-growth-the-next-killer-model-use-case-is-physical-design) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 4 (M04) — Physical Design Verification Loop](../../manuscript/figures/models/M04.png)

[Figure file](../../manuscript/figures/models/M04.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The design agent cannot directly know whether a design is truly verified or merely passing digital checks: observations are verification failures, digital checks pass, or physical test confirmation, and physical non-determinism keeps the stage uncertain until the relevant evidence actually arrives.

### Epistemic value

The AI edit-and-check loop is the informative action while failure modes are unknown, because its outcome separates a design with rule-level errors from one that only lacks physics; expected state information gain is what keeps cheap digital iteration ahead of premature fabrication in s0.

### Pragmatic value

C ranks o2 above o1 above o0, so expected utility rewards physical confirmation: build-measure-test converts a digitally verified design into a validated prototype, and once validated the calibrated world model preserves that state at lower information cost than another build.

### Policy reading

Expect edit-and-check CAD loops while the design is unverified or failures dominate, build-measure-test once digital checks pass and fabrication is warranted, and simulation-led iteration at the validated frontier with a soft tail of re-verification builds; the visible signature is a switch in action when the inferred verification stage changes.

## Idea and request

### Thesis

In 2027, electrical and mechanical engineering will get the fast edit-check-retry loop that made coding LLMs' first killer use case, limited by the slower, costlier, and less deterministic physical world.

### Request or prediction

Xu predicts AI-assisted physical design loops will let engineers explore far more design options by editing designs, running spelled-out CAD and electrical checks in seconds, and retrying, with better simulation catching problems before costly builds.

### Source excerpt

> AI can edit a design, run those checks, and try again, letting engineers explore options they’d never have had time to consider.

Source: [Shangda Xu, Growth: The next killer model use case is physical design](https://www.a16z.news/i/229501557/shangda-xu-growth-the-next-killer-model-use-case-is-physical-design) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Coding had abundant training code and could test and retry in seconds, enabling a fast LLM improvement loop.
2. CAD and chip layouts are verifiable when design rules are spelled out, such as alignment, collision, and fixed dimensions.
3. AI can edit a design, run those checks, and try again, letting engineers explore options they would never have had time to consider.
4. The physical world is less deterministic and closer-to-product verification requires slow, costly build-measure-test loops with human expertise.
5. Better simulation and world models catch problems such as an overheating board before building, lowering the cost of reaching a working prototype and making small-batch products viable.

### Bottleneck

The physical world is less deterministic than software—the same file on the same machine can produce slightly different parts—and verification grows slower, costlier, and more expert-dependent closer to a finished product.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Physical-design engineer or AI design agent choosing which verification step to take next in the edit-check-test loop for an electrical or mechanical design.
- **Preference (`C`):** C = (-1.15, 0.14, 1.15) ranks o2 (physical test confirms) above o1 (digital checks pass) above o0 (verification failures), so pragmatic value rewards a design that survives real-world test rather than one that only passes digital checks.
- **Dynamics (`B`):** B makes the AI edit-and-check CAD loop the lever that resolves rule failures and moves an unverified design to digitally verified (0.66), while simulation (0.89 on s0) or physical build-measure-test (0.86 on s0) before the rules are right mostly burns effort in place. From s1 physical build-measure-test converts digital verification into physical validation (0.53) and simulation only partially does (0.37); at s2 the calibrated world model holds the validated frontier (0.69), while repeated builds mostly re-verify (0.60) with drift back to digital checks, and the CAD loop adds little (0.38 on s2).
- **Prior (`D`):** D = (0.66, 0.26, 0.08) starts mostly unverified before the edit-check-test loop has run, with meaningful mass on digitally verified designs so the first observations decide whether to edit, simulate, or build.
- **Key tradeoff:** Spending fast, cheap AI edit-and-check and simulation cycles to filter defects and avoid wasteful physical builds (high expected information gain while failure modes are unclear) versus committing to slow, costly, non-deterministic build-measure-test loops that are the only route to physical validation.
- **Horizon:** 14 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unverified design | Design has unresolved rule violations, collisions, timing, or thermal risks and would likely fail if built. |
| 1 | Digitally verified design | Spelled-out CAD and electrical rules and simulation checks pass, bringing the design close to a working prototype while physical uncertainty remains. |
| 2 | Physically validated prototype | Real-world build, measurement, and test confirm a working prototype robust to physical non-determinism, and a calibrated physical baseline exists for further iteration. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Verification failures | Rule checks or simulations flag defects such as misalignment, collisions, timing violations, or overheating risk. |
| 1 | Digital checks pass | The design satisfies spelled-out CAD and electrical rules and simulation predicts working behavior, though it has not been built. |
| 2 | Physical test confirms | Real-world build and measurement confirm that the prototype works as designed. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Run AI edit-and-check CAD loop | Have AI edit the design and rerun spelled-out geometric or electrical rule checks in seconds, then try again. |
| 1 | Run simulation and world model | Use better simulation or world models to predict physical behavior and catch problems like an overheating board before building. |
| 2 | Build, measure, and test | Commit to the slow, costly physical loop with real parts, measurements, and human expertise. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `cad_rule_check_result` | `evidence` | Results of spelled-out electrical and mechanical CAD checks such as timing, alignment, collision, and dimension rules. |
| `simulation_prediction_signal` | `information` | Predictions from simulation or world models about physical behavior such as thermal risk before a prototype is built. |
| `physical_test_measurement` | `evidence` | Measurements returned from real-world build and test of a physical prototype. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `design_iteration_action` | `option` | Chosen next loop action (AI edit-and-check, simulation, or physical build/test) that prototype and manufacturing models can treat as an observation. |
| `design_verification_stage` | `state` | Inferred verification stage of the design passed to downstream tooling and prototype-economics models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** AI edit-check and simulation loops explore many more design options at low cost, catch defects before fabrication, and reduce physical build-test cycles needed to reach a working prototype so small-batch products become viable.
- **Failure signal:** Physical non-determinism and verification gaps hide defects until expensive real-world builds, so physical loops stay slow and costly and prototype economics do not improve.
- **Observable metrics:**
  - time from design edit to verified rule check
  - number of physical build-test cycles per working prototype
  - cost to reach a working prototype
  - defect escape rate from digital checks and simulation to physical build
  - number of design options explored per engineer-hour

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical design-productivity model or a forecast for any engineering domain.
- It collapses electrical and mechanical design, CAD rule checks, simulation, and physical testing into three actions and three observation classes.
- Physical non-determinism and expensive human expertise appear only as noisy observation and transition probabilities, not as explicit physical-process models.
- Matrix entries and the 14-step horizon are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to engineering workflow data.
- The v2 Active Inference refinement makes edit-and-check, simulation, and physical build-test actions state-contingent and adds an explicit pragmatic/epistemic decomposition; probabilities remain illustrative priors designed to show belief-contingent switching, not fitted engineering data.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 3 of 3 |
| Action counts (u0 / u1 / u2) | 5 / 5 / 4 |
| Normalized action entropy | 0.995 |
| Max single-action share | 0.357 |
| Preference gain | +0.540 |
| Mean chosen expected utility (EU) | 0.282 |
| Mean chosen information gain (IG) | 0.374 |
| Policy entropy (normalized mean) | 0.593 |
| Belief entropy, initial → final | 0.238 → 0.247 (reduction -0.009) |
| EFE recomputation max abs error | 2.19e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 3 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M04.json`](../../evidence/active_inference/M04.json). Recomputed from `evidence/models/M04/extracted.json`, `evidence/models/M04/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M04/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M04/simulation.json`
- Model evidence summary: `evidence/models/M04/summary.json`
- Active-inference analysis: `evidence/active_inference/M04.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
