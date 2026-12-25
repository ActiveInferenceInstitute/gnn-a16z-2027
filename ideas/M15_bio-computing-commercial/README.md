<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M15 — We’ll see early commercial applications of bio-computing

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M15` |
| Number | 15 |
| GNN model name | Bio-Computing Validation Gate |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Life, Reengineered |
| Title | We’ll see early commercial applications of bio-computing |
| Contributors | Guy Wuollet |
| Contributor team | Frontier |
| Source heading | Guy Wuollet, Frontier: We’ll see early commercial applications of bio-computing |
| Source | [source anchor](https://www.a16z.news/i/229501557/guy-wuollet-frontier-well-see-early-commercial-applications-of-bio-computing) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 15 (M15) — Bio-Computing Validation Gate](../../manuscript/figures/models/M15.png)

[Figure file](../../manuscript/figures/models/M15.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The venture lead cannot directly see whether a neuron-on-chip platform is a fragile tissue demo, a viable large-scale assay, or a commercial architecture; viability failures, validation signals, and commercial traction are noisy indicators that must be integrated to estimate maturity.

### Epistemic value

Sustaining cultures and running validation assays generate the observations that separate fragile tissue from genuinely viable cultures, and the information-gain term rewards the step that most clearly reveals whether microfluidics, bio-manufacturing, and tissue viability are mature enough to merit scaling.

### Pragmatic value

C ranks commercial traction above validation signal and above viability failure; sustaining cultures builds the viable assay, scaling converts it into a commercial architecture, and validation contracts are what keep commercial traction alive.

### Policy reading

The expected policy sustains and stabilizes cultures while the platform is fragile, scales once a viable large-scale assay is evident, then validates in drug discovery and testing to keep commercial traction, returning to culture work when viability decays. Repeated premature scaling from a fragile state, or permanent maintenance without any scale-up, would indicate the model is ignoring its belief about tissue maturity.

## Idea and request

### Thesis

Advances in AI and tissue engineering are making bio-computing, growing neurons on chips as an alternative to silicon transistors, real enough for first commercial traction in 2027, starting with drug discovery and testing while microfluidics and bio-manufacturing mature.

### Request or prediction

Predicts that in 2027 bio-computing will see its first commercial traction, with initial applications in drug discovery and testing enabled by tissue samples in excess of 100M neurons, and that a transistor-supplanting architecture could follow in the decade to come.

### Source excerpt

> Similarly, in 2027, I expect we’ll see bio-computing’s first commercial traction.

Source: [Guy Wuollet, Frontier: We’ll see early commercial applications of bio-computing](https://www.a16z.news/i/229501557/guy-wuollet-frontier-well-see-early-commercial-applications-of-bio-computing) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Living neurons compute data in place without the compute-memory separation of silicon and are vastly more energy efficient, making them an attractive alternative to transistors.
2. Advances in AI accelerate adjacent fields and, like the earlier inflection in neural nets, could move bio-computing from decades of theory to scale quickly.
3. Companies claiming to grow tissue samples in silico in excess of 100M neurons suggest initial commercial applications in drug discovery and testing.
4. Progress in microfluidics to prevent tissue oxidation and in bio-manufacturing would keep living tissue viable long enough to validate commercial use, with a new computing architecture as the long-run prize.

### Bottleneck

Living things die: keeping neuron cultures viable at scale requires advances in microfluidics to prevent tissue oxidation and in bio-manufacturing, and the technology must prove commercial value before it can supplant silicon.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A bio-computing platform or venture lead deciding whether to sustain and stabilize cultures, validate in drug discovery, or scale toward a new computing architecture.
- **Preference (`C`):** C favors commercial validation: o2 (commercial traction) is most preferred, o1 (validation signal) next, and o0 (viability failure) least preferred.
- **Dynamics (`B`):** B encodes action-conditioned viability and traction: sustaining and stabilizing cultures moves a fragile s0 demo toward a viable s1 assay and can hold s1, but maintenance alone cannot keep a commercial architecture alive; validating in drug discovery and testing is premature from s0, sustains s1, and is what keeps s2 alive through contracts and revenue; scaling toward a new architecture moves s1 strongly to s2, mostly fails from a fragile s0 base, and erodes s2 when repeated without culture maintenance.
- **Prior (`D`):** D starts mostly in the fragile tissue-demo state, reflecting the essay's warning that living things die and that bio-computing is only now approaching first commercial traction.
- **Key tradeoff:** Investing in microfluidics and bio-manufacturing to keep fragile tissue alive, and in drug-discovery validation, versus scaling toward a transistor-supplanting architecture before viability is proven; the silicon fallback is an outside option rather than a modeled action because it is dominated once cultures can be sustained.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Fragile tissue demo | Neurons grow on chips but cultures are short-lived and microfluidics and bio-manufacturing are immature. |
| 1 | Viable large-scale assay | Tissue samples exceeding 100M neurons remain viable long enough to serve drug discovery and testing. |
| 2 | Commercial bio-computing architecture | Bio-computing achieves commercial traction and a credible path to a new computing architecture. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Viability failure | Tissue dies or oxidation and manufacturing limits prevent sustained operation. |
| 1 | Validation signal | Viable neuron cultures produce useful assay results and early commercial traction in drug discovery and testing. |
| 2 | Commercial traction | Demonstrated commercial deployment or credible progress toward a transistor-supplanting architecture. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Sustain and stabilize cultures | Invest in microfluidics and bio-manufacturing to keep neuron cultures alive and mature fragile demos into viable assays, with silicon as the outside option. |
| 1 | Validate in drug discovery and testing | Advance neuron-on-chip tissue assays into drug discovery and testing applications. |
| 2 | Scale toward new architecture | Invest in scaling bio-computing toward a general transistor-supplanting architecture. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `tissue_viability_signal` | `state` | Observed neuron culture viability and microfluidic or bio-manufacturing performance mapped to observations o0, o1, and o2. |
| `bio_compute_validation_result` | `evidence` | Assay or drug-discovery validation results indicating whether bio-computing delivers commercial value. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `biocompute_gate_decision` | `option` | The chosen gate decision (sustain cultures, validate, or scale) that downstream venture and lab models can treat as an observation. |
| `biocompute_maturity_stage` | `capability` | The inferred maturity stage of the bio-computing platform for downstream discovery and hardware models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Bio-computing platforms show first commercial traction in 2027, with viable large-scale neuron cultures used in drug discovery and testing and credible progress toward broader computing applications.
- **Failure signal:** Tissue viability remains too short-lived or microfluidics and bio-manufacturing fail to scale, leaving bio-computing without commercial applications.
- **Observable metrics:**
  - maximum viable neuron count per culture
  - tissue viability duration
  - number of commercial drug discovery or testing validations
  - energy efficiency relative to silicon compute

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the essay's validation-gate decision; it is not an empirical forecast of bio-computing viability or market adoption. Its v2 refinement makes action suitability state-contingent, so the simulated policy switches among sustaining cultures, validation, and scaling as beliefs about maturity change.
- The model collapses microfluidics, bio-manufacturing, tissue viability, and commercial adoption into three states and three actions and does not model the 80-year history or the 100M-neuron claim quantitatively.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to biological or commercial data.
- The transistor-supplanting architecture is represented as a high-maturity state, not as a distinct technology roadmap.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 3 of 3 |
| Action counts (u0 / u1 / u2) | 3 / 5 / 4 |
| Normalized action entropy | 0.981 |
| Max single-action share | 0.417 |
| Preference gain | +0.899 |
| Mean chosen expected utility (EU) | 0.792 |
| Mean chosen information gain (IG) | 0.482 |
| Policy entropy (normalized mean) | 0.237 |
| Belief entropy, initial → final | 0.475 → 0.201 (reduction +0.274) |
| EFE recomputation max abs error | 1.68e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 2 distinct actions, gates PASS → v2: 3 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M15.json`](../../evidence/active_inference/M15.json). Recomputed from `evidence/models/M15/extracted.json`, `evidence/models/M15/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M15/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M15/simulation.json`
- Model evidence summary: `evidence/models/M15/summary.json`
- Active-inference analysis: `evidence/active_inference/M15.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
