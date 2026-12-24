<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M43 — Research media as access

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M43` |
| Number | 43 |
| GNN model name | Lab-to-Media Distribution Funnel |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | Research media as access |
| Contributors | Steven Xiao |
| Contributor team | New Media |
| Source heading | Research media as access |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--26) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prescription` |
| Call to builders | no |

## Idea and request

### Thesis

Research media is an access business: demand for science communication is already proven, the prestige bar is low, and a media platform that gives labs a distribution platform can catch spinouts early, build talent relationships, and create brand goodwill.

### Request or prediction

The essay proposes that a media operator could build research media by going directly to labs and giving them a distribution platform for their research, as an extension of originals or as a collaboration with MTS, yielding spinout discovery, talent-scouting relationships, and brand goodwill.

### Source excerpt

> There’s a massive demand for good science communication and research media. PMF is there and YC is already entering the market with its Paper Club series (160k+ views).

Source: [Research media as access](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--26) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Demand for good science communication and research media is already large, with proof points such as YC's Paper Club series (160k+ views) and visible PMF.
2. Research labs have valuable research but lack the science-communication support and distribution platform to reach broad audiences.
3. The bar for prestige research media is low, so a credible format can go directly to labs and give them a distribution platform for their research, as an extension of originals or a collaboration with MTS.
4. That access helps catch spinouts early (for example, Tutor Intelligence out of MIT CSAIL and many spinouts from the Fluid Interfaces group at MIT Media Lab).
5. It also builds relationships early to scout emerging talent from BAIR, SAIL, the Baker Lab, and elsewhere, whether to fund them or place them at a portco, especially if the next big waves are in bio and physical AI; and it builds goodwill that attaches to the a16z brand.

### Bottleneck

Turning proven demand for research media into a repeatable format that gets labs to participate and actually gives their research distribution access, while the prestige media bar remains low and the strategic benefits (spinout discovery, talent scouting, and brand goodwill) require sustained lab access.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A research-media editor or platform lead deciding how to give a research lab a distribution platform.
- **Preference (`C`):** C favors o2 (strong demand proof) over o1 (early engagement) over o0 (weak demand signal), with log-preference values (-2.1, 0.4, 1.7).
- **Dynamics (`B`):** B makes direct lab outreach strongest at moving unmediated research into access in progress, while extending the originals format and collaborating with MTS offer distinct routes into realized distribution, with MTS collaboration highest from an engaged state; realized access is sticky under all actions.
- **Prior (`D`):** D is concentrated at s0 (unmediated research), reflecting the premise that labs need a platform to distribute their research.
- **Key tradeoff:** Spending editorial effort to go directly to labs and build an originals-format research offering versus borrowing reach through an MTS collaboration.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unmediated research | Research lab output exists but has no public media distribution or audience access. |
| 1 | Access in progress | The lab is engaged with the media platform and its research is being packaged for science communication and distribution. |
| 2 | Distribution access realized | The lab's research reaches a broad audience through the research-media platform. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Weak demand signal | Little audience engagement, awareness, or demand is visible for the lab's research. |
| 1 | Early engagement signal | Some audience traction or editorial progress is appearing around the research media piece. |
| 2 | Strong demand proof | Strong audience demand or a proof point like the large viewership cited in the essay. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Pitch labs directly | Go directly to research labs and offer them a distribution platform for their research. |
| 1 | Extend originals format | Produce a research-media piece as an extension of the originals format. |
| 2 | Collaborate with MTS | Use a collaboration with MTS to publish and distribute research media. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `research_lab_media_signal` | `information` | Upstream observation of research output readiness and willingness of a lab to participate in a media distribution platform. |
| `audience_demand_signal` | `attention` | Observation of audience demand and engagement for science communication and research media. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `media_distribution_action` | `option` | A three-way editorial decision signal (direct lab pitch, originals-format extension, or MTS collaboration) that downstream media models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, labs reached through direct research media show measurable gains in audience access and research distribution, and audience demand sustains the research-media format.
- **Failure signal:** If tested, research-media pieces fail to attract audiences, labs report no distribution gains, or the format cannot be sustained beyond one-off pieces.
- **Observable metrics:**
  - audience views or reach per research-media piece
  - number of labs given a direct distribution platform
  - share of research-media output produced through direct pitches, originals extension, or MTS collaboration
  - research distribution or communication gains reported by labs
  - spinouts caught early, talent-scouting relationships, and brand goodwill from lab access

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of the thesis.
- The model compresses the proposal into three media actions and three funnel states; the source's three benefits (spinout discovery, talent scouting, and brand goodwill) are not modeled as separate states, and the MTS collaboration is represented only as a distribution path.
- Matrix entries are illustrative priors chosen to encode qualitative claims, not estimates fitted to audience, viewership, or lab data.
- The 160k+ views cited in the source is a single example from the source, not a modeled measurement.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M43/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
