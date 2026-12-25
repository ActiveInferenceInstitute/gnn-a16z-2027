<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M16 — Phase ∞: The science + services convergence

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M16` |
| Number | 16 |
| GNN model name | Phase-Infinity Evidence Loop |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Life, Reengineered |
| Title | Phase ∞: The science + services convergence |
| Contributors | Julie Yoo |
| Contributor team | Bio + Health |
| Source heading | Julie Yoo, Bio + Health: Phase ∞: The science + services convergence |
| Source | [source anchor](https://www.a16z.news/i/229501557/julie-yoo-bio-health-phase-the-science-services-convergence) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 16 (M16) — Phase-Infinity Evidence Loop](../../manuscript/figures/models/M16.png)

[Figure file](../../manuscript/figures/models/M16.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The company leader cannot directly observe how much real-world performance visibility or evidence infrastructure the organization has; blind handoffs, real-world signals, and validated real-world evidence are noisy readouts of which stage of the science-services loop the company occupies.

### Epistemic value

Mining continuous health data and direct-to-patient channels produces observations that clarify whether real-world signal can support sound study design, and the information-gain term rewards data-mining steps that reduce uncertainty before a costly Phase ∞ bridge is built.

### Pragmatic value

C ranks validated real-world evidence above real-world signal and above blind handoff; mining real-world data first, then embedding research participation in everyday care, and then continuing to mine fresh signal is what generates durable validated evidence.

### Policy reading

The expected policy mines real-world data while the company is siloed, builds the Phase ∞ bridge once real-world signal is captured, then keeps mining new data to sustain validated evidence; because staying siloed erodes visibility, it should never be chosen. A policy stuck in siloed handoff, or one that builds the bridge before any signal appears, would show it is not tracking evidence quality.

## Idea and request

### Thesis

In 2027 healthcare companies will cross the boundary between science and services, plugging scientific inquiry into continuous real-world health data so that care delivery becomes a perpetual evidence-generation machine for validating products and discovering new breakthroughs.

### Request or prediction

Predicts that in 2027 companies will collapse the distance between medical product development and real-world care delivery, turning the care delivery system into perpetual evidence-generation infrastructure, and argues the defining companies will productize the bridge between science and services.

### Source excerpt

> The defining healthcare companies of the next decade won’t choose between science and services - they’ll productize the bridge between the two.

Source: [Julie Yoo, Bio + Health: Phase ∞: The science + services convergence](https://www.a16z.news/i/229501557/julie-yoo-bio-health-phase-the-science-services-convergence) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Today product companies hand approved interventions to a care delivery system they cannot see into, losing visibility into real-world performance while rich real-world data goes unexploited.
2. Infinite Healthcare expands research capacity, consumers generate continuous high-resolution health signal, and direct-to-patient channels connect historically siloed manufacturers, patients, and clinicians.
3. Plugging scientific inquiry into those data streams creates a feedback loop that tests product hypotheses in the real world beyond narrow trial conditions, with appropriate consent, security, and privacy.
4. With validated measures, clear endpoints, and sound study design, research participation becomes built into everyday care (Phase ∞), making the services layer durable infrastructure for discovery and validation.

### Bottleneck

Turning continuous real-world health data into valid evidence requires validated measures, clear endpoints, sound study design, and appropriate consent, security, and privacy protections; clinical trial throughput is also a major bottleneck.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A healthcare product or services company leader deciding whether to stay siloed, mine real-world data, or productize the Phase ∞ bridge between science and services.
- **Preference (`C`):** C favors validated real-world evidence: o2 (validated real-world evidence) is most preferred, o1 (real-world signal) next, and o0 (blind handoff) least preferred.
- **Dynamics (`B`):** B encodes action-conditioned movement around the evidence loop: staying siloed lets visibility decay back to s0; mining real-world data moves s0 to s1 and keeps a running s2 loop fed with fresh signal; building the Phase ∞ bridge moves s1 strongly to s2 but yields little validated evidence from a siloed s0 and decays from s2 without new data. The siloed handoff is therefore a dominated status quo rather than a competing strategy.
- **Prior (`D`):** D starts mostly in the siloed-handoff state, reflecting the essay's description of today's product companies losing sight of real-world performance.
- **Key tradeoff:** Investing in the data, validated measures, endpoints, and partnerships needed to build the Phase ∞ bridge versus keeping the familiar siloed product handoff and leaving real-world evidence unexploited; once continuous health data exist, the siloed handoff loses visibility faster than it preserves focus.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Siloed handoff | Product is developed and handed to care delivery with no visibility into real-world performance and unexploited real-world data. |
| 1 | Real-world signal captured | Continuous health data and direct-to-patient channels are being mined for product hypotheses and real-world performance. |
| 2 | Perpetual evidence-generation machine | Research participation is built into everyday care with validated measures and endpoints, making care delivery discovery and validation infrastructure. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Blind handoff | Real-world product performance is invisible and real-world data points remain unexploited. |
| 1 | Real-world signal | Continuous health data or direct-to-patient channels surface novel insights or product hypotheses. |
| 2 | Validated real-world evidence | Validated measures and clear endpoints produce durable evidence that validates products and identifies new breakthroughs. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Keep siloed handoff | Develop the intervention and hand it off without visibility into real-world care. |
| 1 | Mine real-world data | Plug scientific inquiry into continuous health data streams with appropriate consent, security, and privacy. |
| 2 | Build Phase ∞ bridge | Productize the bridge between science and services by embedding research participation in everyday care. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `real_world_health_signal` | `information` | Continuous high-resolution health data from consumers, monitoring devices, biomarker tracking, and care interactions. |
| `trial_and_care_evidence` | `evidence` | Validated measures, endpoints, and study results from trials and care delivery that indicate evidence quality. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `evidence_loop_stage` | `state` | The inferred position in the science-services evidence loop (siloed, signal captured, or perpetual evidence) for downstream discovery models. |
| `phase_infinity_bridge_action` | `option` | The chosen bridge action (stay siloed, mine data, or build the Phase ∞ bridge) that downstream care and product models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Companies cross the science-services boundary and generate validated real-world evidence that both confirms product performance and surfaces new product hypotheses, with research participation embedded in everyday care.
- **Failure signal:** Product companies remain blind to real-world performance, real-world data stays unexploited, or evidence fails to meet validated measures, clear endpoints, and sound study design.
- **Observable metrics:**
  - share of products with real-world performance visibility after approval
  - number of validated real-world evidence studies embedded in care
  - real-world data volume and consent coverage
  - new product hypotheses generated from care data

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the essay's evidence-loop logic; it is not an empirical forecast of healthcare market structure or a test of the thesis. Its v2 refinement makes action suitability state-contingent, so the simulated policy switches between data mining and bridge-building as beliefs change, while the siloed handoff remains a deliberately dominated status quo.
- The model compresses clinical trial throughput, consumer data streams, direct-to-patient channels, and evidence governance into three states and three actions.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to clinical or market data.
- Consent, security, and privacy constraints are treated as background requirements rather than explicit states or actions.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 2 of 3 |
| Action counts (u0 / u1 / u2) | 0 / 6 / 6 |
| Normalized action entropy | 0.631 |
| Max single-action share | 0.500 |
| Preference gain | +0.747 |
| Mean chosen expected utility (EU) | 0.704 |
| Mean chosen information gain (IG) | 0.411 |
| Policy entropy (normalized mean) | 0.202 |
| Belief entropy, initial → final | 0.636 → 0.355 (reduction +0.281) |
| EFE recomputation max abs error | 2.00e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 2 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M16.json`](../../evidence/active_inference/M16.json). Recomputed from `evidence/models/M16/extracted.json`, `evidence/models/M16/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M16/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M16/simulation.json`
- Model evidence summary: `evidence/models/M16/summary.json`
- Active-inference analysis: `evidence/active_inference/M16.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
