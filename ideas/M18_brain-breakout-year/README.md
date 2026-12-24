<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M18 — The brain’s breakout year

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M18` |
| Number | 18 |
| GNN model name | Brain-Interface Translation Cycle |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Life, Reengineered |
| Title | The brain’s breakout year |
| Contributors | Zak Doric |
| Contributor team | Bio + Health |
| Source heading | Zak Doric, Bio + Health: The brain’s breakout year |
| Source | [source anchor](https://www.a16z.news/i/229501557/zak-doric-bio-health-the-brains-breakout-year) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Idea and request

### Thesis

In 2027 advances in AI, neural interfaces, and drug delivery will open the brain's fortress, producing a wave of companies and products that expand the ability to understand, treat, and interact with the brain across genetic medicines, brain shuttles, invasive and noninvasive BCIs.

### Request or prediction

Predicts a 2027 wave of new companies and products built around an expanding ability to understand, treat, and interact with the brain, including shuttled medicines entering or advancing through clinical trials, chronic BCI implants reaching more people, and progress toward consumer noninvasive interfaces.

### Source excerpt

> In 2027, we expect a wave of new companies and products built around an expanding ability to understand, treat, and interact with the brain.

Source: [Zak Doric, Bio + Health: The brain’s breakout year](https://www.a16z.news/i/229501557/zak-doric-bio-health-the-brains-breakout-year) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Advances in AI, neural interfaces, and drug delivery lower the barriers that have made the brain a fortress.
2. Brain shuttles could replace risky spinal taps or neurosurgery with simple injections, moving shuttled genetic medicines into clinical trials for Alzheimer's and other neurodegenerative diseases.
3. Chronic BCI implants in human studies help people with paralysis and generate high-resolution brain data that can resolve fundamental neuroscience questions and reveal new therapeutic targets.
4. Better AI models and scaling laws improve noninvasive EEG and MEG decoding, opening consumer applications such as telepathy and silent-speech interfaces.

### Bottleneck

Access to the brain remains risky and technically hard: bypassing the blood-brain barrier has required spinal taps or neurosurgery, implants must reach more people to generate data, and noninvasive decoding has long faced skepticism about how much neural information can be read outside the skull.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A neurotechnology company or brain-interface developer deciding which modality of the brain translation cycle to advance.
- **Preference (`C`):** C favors scaled translation: o2 (scaled translation) is most preferred, o1 (early human evidence) next, and o0 (access barrier) least preferred.
- **Dynamics (`B`):** B encodes action-conditioned progress along the translation cycle: advancing brain-delivery medicine moves s0 strongly to s1; advancing invasive BCI implants moves s1 strongly to s2 through high-resolution data; advancing noninvasive interfaces moves s0 to s1 and s1 toward s2, with s2 sticky under all actions.
- **Prior (`D`):** D starts mostly in the fortress-closed state, reflecting the essay's premise that the brain has been hard to access and treat.
- **Key tradeoff:** Concentrating investment in one modality (delivery medicine, invasive implants, or noninvasive interfaces) versus the long, risky path from early human evidence to scaled translation and discovery.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Fortress closed | Brain access is limited, delivery requires risky procedures, implants are early, and noninvasive decoding is doubted. |
| 1 | Early human evidence | A modality shows human evidence of target engagement, chronic implants are in human studies, or better AI improves decoding. |
| 2 | Scaled translation | A growing wave of products and high-volume human brain data unlocks fundamental discoveries and restored function. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Access barrier | Brain remains a fortress with risky delivery, early implants, or skeptical noninvasive decoding. |
| 1 | Early human evidence | First human target engagement, chronic implants in human studies, or improved AI decoding. |
| 2 | Scaled translation | Growing clinical or consumer adoption and high-volume brain data unlocking discoveries and restored function. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Advance brain-delivery medicine | Develop brain shuttles, chemogenetics, and genetic medicines that reach the brain less invasively. |
| 1 | Advance invasive BCI implants | Bring chronic implants into more human studies to restore function and collect high-resolution brain data. |
| 2 | Advance noninvasive interfaces | Improve EEG and MEG decoding, silent-speech, and consumer telepathy systems with better AI models. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `brain_access_evidence` | `evidence` | Human evidence of target engagement, implant safety, or decoding performance across brain-interface modalities. |
| `neural_data_stream` | `information` | High-resolution human brain recordings and clinical trial observations generated as interfaces reach more people. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `brain_modality_investment` | `option` | The chosen modality to advance (delivery medicine, invasive BCI, or noninvasive interface) that downstream neurotech models can treat as an observation. |
| `translation_maturity_stage` | `state` | The inferred stage of the brain translation cycle (fortress closed, early human evidence, or scaled translation). |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** In 2027 a growing wave of shuttled medicines enters or advances through trials, chronic implants reach more people, noninvasive decoding improves, and new brain data yields discoveries or restored function.
- **Failure signal:** Brain access remains risky and early, shuttled medicines stall in trials, implants do not scale, or noninvasive decoding fails to deliver consumer applications.
- **Observable metrics:**
  - number of shuttled medicines entering or advancing through clinical trials
  - number of people with chronic BCI implants
  - noninvasive decoding accuracy for EEG, MEG, and silent speech
  - volume of high-resolution human brain data collected

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the essay's translation-cycle logic; it is not an empirical forecast of neurotechnology adoption or a test of the thesis.
- The model collapses drug delivery, chemogenetics, invasive BCIs, noninvasive decoding, and neuroscience discovery into three states and three actions.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to clinical, neural, or market data.
- Company names, the 2026 Nobel Prize, and specific trial expectations in the essay are not represented numerically in the model.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M18/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
