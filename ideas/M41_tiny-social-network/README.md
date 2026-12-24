<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M41 — The rise of the tiny social network

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M41` |
| Number | 41 |
| GNN model name | Tiny-Network Trust Filter |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | The rise of the tiny social network |
| Contributors | Joshua Lu |
| Contributor team | Speedrun |
| Source heading | The rise of the tiny social network |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--24) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | yes |

## Idea and request

### Thesis

In 2027 a new wave of social products will be built around the handful of people who matter most, because relationship context and trust make content more valuable as AI-polished content becomes abundant.

### Request or prediction

The contributor predicts a new wave of social products for tiny networks of close friends and invites builders building for the five or fifteen people someone most wants to hear from to get in touch.

### Source excerpt

> As polished content becomes easier to produce, I expect people to place a greater premium on who chose to send them something, and why.

Source: [The rise of the tiny social network](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--24) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Social products have rewarded expanding reach, but sharing is moving toward a barbell between global entertainment feeds and a few close friends who know taste, history, and humor.
2. The same content means something different depending on the sender: a recommendation from a friend who knows your taste can settle plans in a way a stranger's post cannot.
3. As AI makes polished content abundant, people place a greater premium on who chose to send something and why, making trust, shared experience, and personal attention more valuable.
4. Products built around small trusted networks turn messages, inside jokes, and recommendations into decisions and meetups while keeping each person's network deliberately small.

### Bottleneck

Designing social products that capture the relationship context and trust of a deliberately small network and turn it into useful decisions, plans, and shared history, without reverting to reach-maximizing feeds.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A person, or a tiny-network product acting for them, deciding whether to broadcast for reach, consume the global feed, or share and act within a small trusted circle.
- **Preference (`C`):** C favors decisive signals from trusted relationships: o2 (decisive trusted signal) is preferred to o1 (useful information), which is preferred to o0 (attention-grabbing noise).
- **Dynamics (`B`):** B encodes that broadcasting for reach and scrolling the global feed pull context away from the trusted circle toward stranger or broad-audience states, while sharing within the tiny circle builds trusted-circle context and shared history that tends to persist.
- **Prior (`D`):** D starts mostly in stranger and acquaintance contexts, reflecting the past fifteen years in which social products rewarded expanding reach and feeds grew abundant.
- **Key tradeoff:** Pursuing broad reach and abundant global-feed content versus investing in a deliberately small trusted circle whose relationship context makes content more decisive and valuable.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Stranger or broadcast context | Content comes from a distant or unknown source or a global feed, with no relationship context and mainly competes for attention. |
| 1 | Ambiguous acquaintance context | Content comes from the sprawling middle of friends, acquaintances, and former coworkers whose taste and intent are not clearly known. |
| 2 | Trusted-circle context | Content comes from a few close friends who know the person's taste, history, and sense of humor, supplying trust and shared context. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Attention-grabbing noise | Polished content competes for attention or feels irrelevant, with low trust and no relational context. |
| 1 | Useful information | Content is informative, such as a recommendation or event listing, but does not carry enough relationship context to settle a decision. |
| 2 | Decisive trusted signal | A friend's recommendation, invitation, or inside joke settles plans or organizes a weekend because of who sent it. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Expand reach and broadcast | Optimize for more friends, followers, and views by sharing widely to a broad audience. |
| 1 | Scroll the global feed | Consume entertainment from creators you may never meet at the global-feed end of the barbell. |
| 2 | Share within tiny circle | Send and engage with content among the handful of close friends who matter most and know the person's taste and history. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `relationship_context_signal` | `trust` | Observation of whether a sender is a stranger, acquaintance, or close trusted friend with shared taste, history, and humor. |
| `content_abundance_signal` | `attention` | Observation of the volume of polished AI-generated content competing for attention in feeds. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `sharing_audience_choice` | `attention` | Three-level sharing or filtering choice (broadcast, global feed, tiny circle) that social product models can treat as an observation. |
| `trusted_circle_signal` | `trust` | Trusted-network membership and relationship context exposed to downstream recommendation and planning models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Social products built around small close networks attract sustained use, people place greater weight on who sent content, sharing shifts toward tiny circles, and shared recommendations or inside jokes turn into plans and decisions.
- **Failure signal:** Reach-driven global feeds remain dominant, tiny-network products fail to reach millions of users while keeping networks small, and sharing stays concentrated in broad audiences.
- **Observable metrics:**
  - share of shares sent to a small close-friend circle
  - retention and engagement of tiny-network social products
  - share of shared content that leads to a decision or meetup
  - response and acceptance rates for trusted-sender versus stranger content

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP formalizing the decision structure of the essay; it is not an empirical forecast or a test of whether tiny social networks succeed in 2027.
- The model compresses relationship strength, trust, and shared history into three hidden states and treats the tiny circle as fixed rather than forming dynamically across users.
- It abstracts away multi-user network effects, creator economics, moderation, and product design details.
- Matrix entries are explicit illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to social engagement data.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M41/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
