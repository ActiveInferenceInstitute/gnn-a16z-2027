<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M01 — Cost down everything

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M01` |
| Number | 1 |
| GNN model name | Cost-Down Learning Curve |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Intelligence Gets Physical |
| Title | Cost down everything |
| Contributors | Jess Leão |
| Contributor team | American Dynamism |
| Source heading | Jess Leão, American Dynamism: Cost down everything |
| Source | [source anchor](https://www.a16z.news/i/229501557/jess-leao-american-dynamism-cost-down-everything) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prescription` |
| Call to builders | no |

## Idea and request

### Thesis

Hardware categories from interceptors to reactors become abundant only when builders drive unit cost down aggressively, compress hardware into cheaper designs, and commit enough production volume for learning curves to compound.

### Request or prediction

Builders should question every requirement, delete parts, swap and verticalize components, automate, and commit to volume so that expensive hardware categories reach low-cost, large-scale production.

### Source excerpt

> SpaceX taught us a lesson with Starlink: cost down matters.

Source: [Jess Leão, American Dynamism: Cost down everything](https://www.a16z.news/i/229501557/jess-leao-american-dynamism-cost-down-everything) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Requirements are interrogated and nonessential parts are deleted or swapped, lowering bill-of-materials cost.
2. Vertical integration and automation remove supplier margins and labor steps from the production process.
3. Enough volume is committed for cumulative production to move down the learning curve.
4. Lower unit costs expand demand and make previously uneconomic hardware categories deployable at scale.

### Bottleneck

Committing enough volume to move down the learning curve before unit costs have fallen, across categories such as interceptors, motors, satellites, and reactors.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Hardware program lead choosing how aggressively to industrialize a hardware category.
- **Preference (`C`):** C favors low-cost observations: o2 (low-cost equilibrium) is preferred to o1 (emerging cost decline), which is preferred to o0 (high cost pressure).
- **Dynamics (`B`):** B makes pilots conservative, while committing volume and verticalizing shift probability mass from early and scaling states toward the mature low-cost state; mature production tends to stay mature under every action.
- **Prior (`D`):** D starts skeptical, with most mass on the early-and-expensive state, reflecting the precondition that costs have not yet come down.
- **Key tradeoff:** Spending scarce capital to commit volume or automate before the learning curve has visibly paid off, versus piloting cautiously and remaining stuck at high unit cost.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Early and expensive | Low-volume, high-unit-cost production with most learning still ahead. |
| 1 | Scaling under committed volume | Volume commitment is converting cumulative production into falling unit costs. |
| 2 | Mature low-cost equilibrium | Automated, verticalized production where costs are low and stable enough to expand demand. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | High cost pressure | Unit costs remain high and volume is too thin to reveal a learning curve. |
| 1 | Emerging cost decline | Production experience is beginning to show up as measurable unit-cost reductions. |
| 2 | Low-cost equilibrium | Costs sit at a scale-produced level that supports wide deployment. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Pilot small batch | Fund a limited pilot to learn without committing large production volume. |
| 1 | Commit volume | Place a large enough order to move production down the learning curve. |
| 2 | Verticalize and automate | Bring key steps in-house and automate them to remove cost and supplier friction. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `chemical_supply_signal` | `state` | Upstream observation of component, material, or supply-chain readiness that constrains production cost. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `production_volume_commitment` | `option` | A three-level commitment signal (pilot, volume, verticalize) that downstream factory and supply models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Unit cost falls materially as cumulative production volume rises, and the cost decline unlocks demand that was previously uneconomic.
- **Failure signal:** Unit costs plateau or rise despite volume commitments, or the program remains trapped in small pilots without reaching a lower-cost regime.
- **Observable metrics:**
  - unit cost per unit produced
  - cumulative production volume
  - share of production steps automated or verticalized

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical cost model or a forecast for any hardware category.
- The model collapses distinct levers (deleting parts, swapping components, verticalizing, automating, and committing volume) into three actions and represents the learning curve with only three hidden states.
- The matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to manufacturing data.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M01/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
