<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M01 — Cost down everything

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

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

## Figure

![Model 1 (M01) — Cost-Down Learning Curve](../../manuscript/figures/models/M01.png)

[Figure file](../../manuscript/figures/models/M01.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The program lead never observes its learning-curve stage directly: cost readouts are noisy, and an apparent decline can reflect either a proven learning rate or a transient supplier or mix effect, so the belief over s0/s1/s2 must be inferred from repeated cost observations before capital is committed.

### Epistemic value

The pilot is the high-information action: its outcome separates an unproven from a proven learning rate, so expected state information gain is largest while s0 remains plausible and the model pays for a small batch to learn before scaling.

### Pragmatic value

C ranks o2 above o1 above o0, so expected utility rewards actions that move the program into the mature low-cost state; committing volume and verticalizing score highest once scaling is believed, and piloting loses value at maturity.

### Policy reading

Expect piloting to dominate while s0 is believed, commitment to take over when s1 dominates, and a soft automation-first mix at s2 in which commit-volume keeps roughly a quarter to a third of the policy mass because its expected free energy stays within a small margin of verticalizing; the policy should switch as the belief changes, not on a fixed schedule.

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
- **Preference (`C`):** C = (-1.28, 0.02, 1.01) ranks o2 (low-cost equilibrium) above o1 (emerging cost decline) above o0 (high cost pressure), so pragmatic value rewards genuinely low unit cost rather than merely a visible decline.
- **Dynamics (`B`):** B makes the pilot the only action that reliably leaves s0: from s0 the pilot moves to s1 with probability 0.65, whereas committing volume (0.86 on s0) or verticalizing (0.88 on s0) before the learning rate is proven mostly leaves the program where it is. From s1, committing volume reaches s2 with 0.58 and verticalizing with 0.38; at s2 verticalizing holds the mature state with 0.77 while committing volume holds it with 0.56 and a pilot at scale is mostly wasted (0.18 on s0, 0.45 on s1, 0.37 on s2), so the mature policy concentrates on automation but keeps sampling volume commitment.
- **Prior (`D`):** D = (0.79, 0.16, 0.05) starts the program near the early-and-expensive stage while leaving enough uncertainty about whether the learning rate is already proven for belief updating to change the chosen action.
- **Key tradeoff:** Paying a cheap pilot to learn whether a learning rate exists (high expected state information gain) versus committing capital or automation early to try to move down the curve faster (higher expected utility if the rate is real, stranded cost if not).
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Early and expensive | Low-volume, high-unit-cost production with an unproven learning rate and most learning still ahead. |
| 1 | Learning rate proven, volume scaling | A pilot or first production run has demonstrated a measurable learning rate, and committed volume is converting cumulative output into falling unit costs. |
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
| 0 | Pilot small batch | Fund a limited pilot whose main payoff is proving whether a learning rate exists, without committing large production volume. |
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
- The v2 Active Inference refinement makes the policy state-contingent (pilot while early, commit while scaling, a soft mix at maturity); its rollout statistics describe this illustrative decision architecture, not measured industry behavior.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 3 of 3 |
| Action counts (u0 / u1 / u2) | 4 / 2 / 6 |
| Normalized action entropy | 0.921 |
| Max single-action share | 0.500 |
| Preference gain | +0.369 |
| Mean chosen expected utility (EU) | 0.102 |
| Mean chosen information gain (IG) | 0.334 |
| Policy entropy (normalized mean) | 0.504 |
| Belief entropy, initial → final | 0.160 → 0.703 (reduction -0.544) |
| EFE recomputation max abs error | 1.32e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 3 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M01.json`](../../evidence/active_inference/M01.json). Recomputed from `evidence/models/M01/extracted.json`, `evidence/models/M01/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M01/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M01/simulation.json`
- Model evidence summary: `evidence/models/M01/summary.json`
- Active-inference analysis: `evidence/active_inference/M01.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
