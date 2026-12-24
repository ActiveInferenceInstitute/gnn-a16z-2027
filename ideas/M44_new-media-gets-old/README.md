<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M44 — New media gets old (and that’s a good thing)

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M44` |
| Number | 44 |
| GNN model name | Media-Cycle Position Tracker |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | New media gets old (and that’s a good thing) |
| Contributors | Elena Burger |
| Contributor team | New Media |
| Source heading | New media gets old (and that’s a good thing) |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--27) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Idea and request

### Thesis

Media moves through cycles like finance or fashion: new media gets old when its mythologies die and its tools are democratized, and 2027 will mark the apex of the current new media cycle.

### Request or prediction

The essay predicts that 2027 will mark the apex of the current new media cycle, after which the cycle turns, the old becomes new again, and everyone figures out what comes next.

### Source excerpt

> The takeaway is that media, like finance, real estate, politics, and fashion, is subject to cycles. 2027 will mark the apex of the current new media cycle.

Source: [New media gets old (and that’s a good thing)](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--27) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. New media formats spread across timelines and become familiar as explainers and how-to guides teach people how to make them.
2. Familiarity kills the mythologies around a format, making it feel old and democratized rather than sacred or ivory-tower.
3. Getting old is good because it means the format is more accessible and less exclusive, even though it also means saturation.
4. Media history cycles through saturation and revival, as with repeated pivots to video and older forms such as New Journalism.
5. The current new media cycle reaches its apex in 2027, and the next turn is left for people to discover.

### Bottleneck

Reading the cycle position correctly and deciding how to act as the current new media format reaches its apex and saturates; the essay deliberately leaves what comes next open.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A media creator or strategy lead choosing a cycle move for a format as it matures.
- **Preference (`C`):** C favors o2 (democratization and renewal) over o1 (apex saturation) over o0 (novelty), with log-preference values (-1.5, 0.1, 1.9), consistent with the essay's claim that getting old is a good thing.
- **Dynamics (`B`):** B lets riding the current format hold the apex, while explaining and democratizing and recycling and pioneering both move an apex format toward the democratized-and-renewed state; recycling and pioneering moves renewal back toward an emerging format.
- **Prior (`D`):** D places most mass on the apex state because the essay predicts that 2027 marks the apex of the current new media cycle.
- **Key tradeoff:** Exploiting the current format at its apex versus spending effort explaining it or recycling and pioneering the next cycle before the turn is clear.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Emerging format | A format is still new and scarce, surrounded by myth and not yet mainstream. |
| 1 | Cycle apex | The format is at the top of the current new media cycle, saturated and widely imitated. |
| 2 | Democratized and renewed | The format's mythologies are dead and it is accessible; old formats are recycled or a new cycle forms. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Novelty signal | The format appears scarce, sacred, or ivory-tower, with little imitation. |
| 1 | Apex saturation signal | The format is everywhere on the timeline and appears in explainers and how-to guides. |
| 2 | Democratization and renewal signal | The format feels familiar and accessible, and old or recycled forms are becoming new again. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Ride the current format | Keep exploiting the current new-media format and its familiar playbook. |
| 1 | Explain and democratize | Publish explainers and how-to guides that make the format more accessible and familiar to more people. |
| 2 | Recycle and pioneer | Revive an old form or build a next-cycle format, as everything old becomes new again. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `media_format_saturation_signal` | `attention` | Observation of how ubiquitous a media format is on timelines and in explainers, indicating cycle saturation. |
| `format_renewal_signal` | `information` | Observation of format familiarity, democratization, and old-format revival that marks a cycle turn. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `media_cycle_action` | `option` | A signal of whether the media operator rides the current format, explains and democratizes it, or recycles and pioneers a next-cycle format. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, the current new media format shows apex saturation by 2027, followed by measurable democratization and evidence that old or recycled formats re-enter the cycle.
- **Failure signal:** If tested, the current new media format keeps growing without saturation or cycle turn after 2027, or its maturation does not coincide with greater accessibility.
- **Observable metrics:**
  - share of new-media creators using a given format
  - volume of explainers and how-to guides for the format
  - timeline ubiquity or mentions of the format
  - rate of revival of prior media formats
  - audience familiarity or access with the format

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of the thesis.
- The media cycle is compressed to three states and three actions; historical examples such as New Journalism and repeated pivots to video are not modeled separately.
- The preference ordering treats democratization and renewal as preferred to apex saturation and novelty, following the essay's claim that getting old is good.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to media-audience data.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M44/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
