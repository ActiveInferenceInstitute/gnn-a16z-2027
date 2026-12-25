<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M44 — New media gets old (and that’s a good thing)

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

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

## Figure

![Model 44 (M44) — Media-Cycle Position Tracker](../../manuscript/figures/models/M44.png)

[Figure file](../../manuscript/figures/models/M44.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The cycle position of a format is hidden: it may be emerging (s0), at its apex (s1), or democratized and renewed (s2), and the operator only sees noisy novelty, saturation, and renewal signals (o0/o1/o2). The position is uncertain because timeline ubiquity, explainers, and familiarity arrive after the cycle has already turned, so observation is a lagging and noisy likelihood.

### Epistemic value

Observations o0/o1/o2 and the state-contingent transitions B[u] resolve which cycle position holds. Expected state information gain IG(u) = I(S';O) makes probing moves such as explaining and democratizing attractive when the belief is split between apex saturation and renewal, and reduces uncertainty as the cycle turn becomes observable.

### Pragmatic value

C favors o2 (democratization and renewal) over o1 (apex saturation) over o0 (novelty), with log-preference values (-1.5, 0.1, 1.9). Riding (u0) moves an emerging format toward the apex, explaining and democratizing (u1) turns apex saturation into renewed accessibility, and recycling and pioneering (u2) sustains the democratized-and-renewed state and occasionally starts the next cycle.

### Policy reading

The policy should read as a state-contingent cycle: ride the current format (u0) when belief favors the emerging state s0, explain and democratize (u1) when belief favors apex saturation s1, and recycle and pioneer (u2) when belief favors democratized renewal s2. When the cycle turns back to a new emerging format, the policy should switch to riding again; when the position is ambiguous, information gain should keep the explanatory probe in play rather than collapsing onto a single action.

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
- **Dynamics (`B`):** B is stage-matched to the cycle. Riding (u0) is best from the emerging state (s0), moving a format toward the apex (s1) with probability 0.55 and holding apex saturation with 0.82 from s1. Explaining and democratizing (u1) is the strongest route from the apex to democratized-and-renewed (s2) at 0.55, while staying emerging with 0.70 from s0. Recycling and pioneering (u2) best sustains democratization and renewal (0.80 at s2) and occasionally turns the cycle into a new emerging format (0.17 to s0), but is mostly ineffective at s0 and s1. Democratized formats can drift back to saturation under u0 (0.30) or u1 (0.45).
- **Prior (`D`):** D places most mass on the apex state because the essay predicts that 2027 marks the apex of the current new media cycle.
- **Key tradeoff:** Exploiting the current format at its apex versus spending effort explaining and democratizing it or recycling and pioneering the next cycle; the model also trades immediate cycle gains against information gained by probing whether the apex has already turned.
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

- This is a coarse 3x3x3 categorical POMDP, refined in the v2 Active Inference pass to make cycle moves state-contingent; it is not an empirical forecast or a test of the thesis.
- The media cycle is compressed to three states and three actions; historical examples such as New Journalism and repeated pivots to video are not modeled separately.
- The preference ordering treats democratization and renewal as preferred to apex saturation and novelty, following the essay's claim that getting old is good.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to media-audience data.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 3 of 3 |
| Action counts (u0 / u1 / u2) | 2 / 5 / 5 |
| Normalized action entropy | 0.936 |
| Max single-action share | 0.417 |
| Preference gain | +0.217 |
| Mean chosen expected utility (EU) | 0.496 |
| Mean chosen information gain (IG) | 0.310 |
| Policy entropy (normalized mean) | 0.368 |
| Belief entropy, initial → final | 0.423 → 0.540 (reduction -0.117) |
| EFE recomputation max abs error | 1.70e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 2 distinct actions, gates FAIL → v2: 3 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M44.json`](../../evidence/active_inference/M44.json). Recomputed from `evidence/models/M44/extracted.json`, `evidence/models/M44/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M44/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M44/simulation.json`
- Model evidence summary: `evidence/models/M44/summary.json`
- Active-inference analysis: `evidence/active_inference/M44.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
