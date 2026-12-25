<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M41 — The rise of the tiny social network

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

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

## Figure

![Model 41 (M41) — Tiny-Network Trust Filter](../../manuscript/figures/models/M41.png)

[Figure file](../../manuscript/figures/models/M41.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The person or tiny-network product cannot directly see whether content sits in stranger/broadcast context s[0], ambiguous acquaintance context s[1], or trusted-circle context s[2]; it must infer relationship context from noisy observations o[0..2] where polished content makes noise and useful information hard to distinguish.

### Epistemic value

Scrolling the global feed (u[1]) can surface useful information that clarifies whether context is merely noisy or genuinely acquaintance-level, and sharing within the tiny circle (u[2]) reveals whether a trusted signal lands, so expected state information gain IG(u)=I(S';O) rewards actions that resolve relationship context.

### Pragmatic value

C prefers decisive trusted signal o[2] over useful information o[1] over attention-grabbing noise o[0]; u[1] filters the feed toward useful context, u[2] converts that context into trusted-circle decisions, and broadcasting u[0] pulls back toward stranger reach.

### Policy reading

The policy should alternate between scrolling and filtering the feed (u[1]) when context is stranger or ambiguous and sharing within the tiny circle (u[2]) once trusted context is likely; a rollout staying in one action would fail to show the barbell tradeoff between reach and trust.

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
- **Preference (`C`):** C is a log-preference over observations with the ordering o0 < o1 < o2: o2 (decisive trusted signal) is preferred to o1 (useful information), which is preferred to o0 (attention-grabbing noise), so content that settles plans because of who sent it is the pragmatic target.
- **Dynamics (`B`):** B is state-contingent: broadcasting for reach (u[0]) pulls context toward stranger/broadcast s[0]; scrolling the global feed (u[1]) surfaces useful information and acquaintances from s[0] toward s[1], holds s[1], and scatters a trusted circle; sharing within the tiny circle (u[2]) partially converts ambiguous s[1] and occasional stranger context into trusted-circle s[2], and sustains s[2] with drift as attention moves on.
- **Prior (`D`):** D places most mass on stranger and acquaintance contexts, reflecting the past fifteen years in which social products rewarded expanding reach and feeds grew abundant, but it leaves meaningful mass on trusted-circle context so trust must be inferred from who sent something and why.
- **Key tradeoff:** Pursuing broad reach and abundant global-feed content versus investing in a deliberately small trusted circle whose relationship context makes content more decisive and valuable. The tradeoff is state contingent: scrolling is the exploratory route that can reveal trusted context, while tiny-circle sharing only compounds value once that context exists; broadcasting preserves reach but keeps relationships thin. The person must also infer whether content has crossed from noisy stranger information into trusted-circle context.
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
- This v2 Active Inference refinement adds state-contingent feed filtering, tiny-circle trust building, and reach decay dynamics plus the active_inference reading so the policy switches between feed browsing and tiny-circle sharing as beliefs change; the entries remain illustrative priors rather than fitted estimates.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 2 of 3 |
| Action counts (u0 / u1 / u2) | 0 / 8 / 4 |
| Normalized action entropy | 0.579 |
| Max single-action share | 0.667 |
| Preference gain | +0.560 |
| Mean chosen expected utility (EU) | 0.639 |
| Mean chosen information gain (IG) | 0.268 |
| Policy entropy (normalized mean) | 0.171 |
| Belief entropy, initial → final | 0.795 → 0.659 (reduction +0.136) |
| EFE recomputation max abs error | 2.65e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 2 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M41.json`](../../evidence/active_inference/M41.json). Recomputed from `evidence/models/M41/extracted.json`, `evidence/models/M41/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M41/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M41/simulation.json`
- Model evidence summary: `evidence/models/M41/summary.json`
- Active-inference analysis: `evidence/active_inference/M41.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
