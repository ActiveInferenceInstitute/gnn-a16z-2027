<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M16 — Phase ∞: The science + services convergence

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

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
- **Dynamics (`B`):** B encodes action-conditioned movement around the evidence loop: staying siloed lets states decay back to s0; mining real-world data moves s0 to s1 and can reach s2; building the Phase ∞ bridge moves s1 strongly to s2 and makes s2 sticky.
- **Prior (`D`):** D starts mostly in the siloed-handoff state, reflecting the essay's description of today's product companies losing sight of real-world performance.
- **Key tradeoff:** Investing in the data, validated measures, endpoints, and partnerships needed to build the Phase ∞ bridge versus keeping the familiar siloed product handoff and leaving real-world evidence unexploited.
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

- This is a coarse 3x3x3 categorical POMDP that formalizes the essay's evidence-loop logic; it is not an empirical forecast of healthcare market structure or a test of the thesis.
- The model compresses clinical trial throughput, consumer data streams, direct-to-patient channels, and evidence governance into three states and three actions.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to clinical or market data.
- Consent, security, and privacy constraints are treated as background requirements rather than explicit states or actions.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M16/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
