<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M04 — The next killer model use case is physical design

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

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
- **Preference (`C`):** C favors a verified, working design: o2 (physical test confirms) is preferred to o1 (digital checks pass), which is preferred to o0 (verification failures).
- **Dynamics (`B`):** B makes the AI edit-and-check loop move unverified designs strongly to digitally verified and rarely straight to physical validation, makes simulation improve digital verification and some robustness, and makes physical build-measure-test move digitally verified designs strongly to physically validated while wasting iterations if started from an unverified design; validated prototypes persist.
- **Prior (`D`):** D starts mostly unverified with some digitally verified designs and few validated prototypes, reflecting an early design before the loop has run.
- **Key tradeoff:** Spending fast, cheap digital edit-and-check and simulation iterations to filter defects versus committing to slow, costly, and nondeterministic physical builds and tests with human expertise.
- **Horizon:** 10 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unverified design | Design has unresolved rule violations, collisions, timing, or thermal risks and would likely fail if built. |
| 1 | Digitally verified design | Spelled-out CAD and electrical rules and simulation checks pass, bringing the design close to a working prototype while physical uncertainty remains. |
| 2 | Physically validated prototype | Real-world build, measurement, and test confirm a working prototype robust to physical non-determinism. |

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
- Matrix entries and the 10-step horizon are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to engineering workflow data.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M04/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
