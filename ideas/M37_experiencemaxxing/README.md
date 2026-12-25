<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M37 — Experiencemaxxing

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M37` |
| Number | 37 |
| GNN model name | Experience-Seeking Consumer Choice |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | Experiencemaxxing |
| Contributors | Alex Immerman |
| Contributor team | Growth |
| Source heading | Experiencemaxxing |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--20) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 37 (M37) — Experience-Seeking Consumer Choice](../../manuscript/figures/models/M37.png)

[Figure file](../../manuscript/figures/models/M37.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The consumer cannot directly observe whether the current session is a shallow utility task, a responsive solo experience, or a genuinely shared immersive experience; engagement, adaptivity, and social presence are noisy signals, so experience depth has to be inferred from what the session returns.

### Epistemic value

Solo AI engagement is the informative action: it reveals whether the experience responds to choices and remembers prior interactions, giving its policy the largest expected state information gain while depth is uncertain. Inviting friends yields little new evidence about responsiveness and becomes epistemic only after a solo session has already shown adaptive behavior.

### Pragmatic value

C ranks a shared story worth remembering above an engaging adaptive experience and both above a flat utilitarian outcome. Solo engagement moves the consumer from shallow toward responsive experience, and inviting friends converts a responsive solo experience into the shared state that C most prefers.

### Policy reading

Read the rollout as a consumer who opens with solo engagement while experience depth is uncertain, switches to inviting friends once the session looks responsive, and returns to solo engagement if a shared session decays. A policy that ignored the inferred state and repeated one globally safest action would not be doing the Active Inference this model describes.

## Idea and request

### Thesis

After a phase in which AI was used mainly to maximize outcomes and efficiency, consumers in 2027 will demand AI products that deliver immersive, fun, social, and memorable experiences.

### Request or prediction

The contributor predicts that 2027 will produce a breakout consumer platform built around immersive, AI-generated experiences that people return to because they care what happens next, because their friends are there, and because it is fun.

### Source excerpt

> AI has been about outcomemaxxing. In 2027, consumers will demand experiencemaxxing.

Source: [Experiencemaxxing](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--20) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. AI capabilities such as better reasoning, memory, computer use, and faster image, voice, and video models make ambitious interactive consumer experiences feasible.
2. Games can generate worlds around players' choices while stories remember what happened last time and adapt as people participate.
3. Characters and friends can join the same experience and co-create or change it together, adding relationship context that single-player, single-medium products lacked.
4. People return because they care what happens next and because friends are present, turning immersive experiences into a breakout consumer platform.

### Bottleneck

Making experiences that are genuinely immersive and social rather than single-player and confined to one medium, so that consumers get fun, status, community, agency, and stories worth remembering instead of only efficiency.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A consumer choosing how to spend their next block of attention and participation among efficient utility work, solo AI experiences, and shared AI experiences.
- **Preference (`C`):** C is a log-preference over observations that favors shared story-worthy experiences with the ordering o0 < o1 < o2: o2 (shared story worth remembering) is preferred to o1 (engaging adaptive experience), which is preferred to o0 (flat or utilitarian outcome).
- **Dynamics (`B`):** B encodes a state-contingent progression. Efficient utility use keeps the experience shallow or pulls it back toward shallow. Solo AI engagement raises the chance of a responsive solo experience and, once the experience is already responsive, can tip it toward a shared one. Inviting friends pays off mainly from the responsive state, where it consolidates a shared immersive experience; inviting from the shallow state is usually premature and leaves the session shallow. Shared sessions mostly persist, with occasional slippage back to solo engagement when the group's attention lapses.
- **Prior (`D`):** D places most mass on the shallow single-player state, reflecting the contributor's observation that early AI entertainment has been largely single-player, focused on one medium, and less immersive than desired, but it leaves meaningful mass on responsive and shared states so experience depth must be inferred from noisy engagement rather than assumed.
- **Key tradeoff:** Spending attention on a familiar efficient utility task versus investing time and social effort in a solo or shared experience whose payoffs are state contingent: solo engagement is the informative way to test whether an experience can become responsive, while inviting friends only compounds value once that responsiveness exists and otherwise risks a premature, forgettable session.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Shallow single-player state | The experience is generic, single-player, single-medium, or absent, so it delivers little immersion or story worth remembering. |
| 1 | Responsive solo experience | An AI-generated experience adapts to the consumer's choices and remembers prior interactions, producing an engaging but still solo experience. |
| 2 | Shared immersive experience | Friends or characters are present in the experience and co-create or change it together, combining what happens next with community and relationship. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Flat or utilitarian outcome | The activity feels like an efficient utility task or forgettable output with low fun, agency, or emotional pull. |
| 1 | Engaging adaptive experience | The experience visibly responds to choices and memory, making the consumer care what happens next even though it remains mostly solo. |
| 2 | Shared story worth remembering | The experience is fun and socially shared, with friends present and a story or community worth returning to. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Use efficient utility | Spend the session on an outcome-maxxing or productivity task instead of an immersive experience. |
| 1 | Engage solo AI experience | Enter a single-player AI-generated game, story, or character interaction and iterate with it alone. |
| 2 | Invite friends to co-create | Bring friends into an AI-generated experience so they are present and can create and change it together. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `experience_engagement_signal` | `attention` | Observation of consumer engagement, return, and replay signals indicating whether an AI experience is immersive enough to keep attention. |
| `social_presence_signal` | `coordination` | Observation of whether friends are present and participating in the same experience or can be invited to co-create it. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `experience_mode_choice` | `attention` | Three-level consumer choice (utility task, solo experience, shared experience) that media and consumer-product models can treat as an observation. |
| `shared_experience_signal` | `coordination` | Signal that an experience is socially shared and co-created, useful to downstream social, community, and creator-platform models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Consumers shift time and spending from utility tasks and single-player novelty toward immersive AI experiences with memory and friends present, and return because they care what happens next and because their friends are there.
- **Failure signal:** Consumer AI remains dominated by efficiency use cases or single-player, single-medium novelty with high churn, and shared immersive experiences fail to attract sustained return visits.
- **Observable metrics:**
  - share of consumer AI time spent in immersive versus utility experiences
  - return rate and session frequency for AI-generated experiences
  - share of experience sessions that include friends or other participants
  - willingness to pay for immersive AI entertainment products

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP formalizing the decision structure of the essay; it is not an empirical forecast or a test of whether a breakout consumer platform appears in 2027.
- The model compresses fun, status, community, agency, healthier bodies, longer lives, and memorable stories into three hidden states and three observation classes.
- Inviting friends is treated as an action one consumer can take, ignoring network effects, platform design, and multi-user coordination complexity.
- Matrix entries are explicit illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to consumer engagement data.
- The v2 refinement adds state-contingent solo-to-shared progression plus the active_inference reading, so the policy switches between solo engagement and shared co-creation as beliefs change; the entries remain illustrative priors rather than fitted estimates.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 2 of 3 |
| Action counts (u0 / u1 / u2) | 0 / 9 / 3 |
| Normalized action entropy | 0.512 |
| Max single-action share | 0.750 |
| Preference gain | +0.780 |
| Mean chosen expected utility (EU) | 0.615 |
| Mean chosen information gain (IG) | 0.232 |
| Policy entropy (normalized mean) | 0.253 |
| Belief entropy, initial → final | 0.195 → 0.716 (reduction -0.521) |
| EFE recomputation max abs error | 1.48e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 2 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M37.json`](../../evidence/active_inference/M37.json). Recomputed from `evidence/models/M37/extracted.json`, `evidence/models/M37/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M37/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M37/simulation.json`
- Model evidence summary: `evidence/models/M37/summary.json`
- Active-inference analysis: `evidence/active_inference/M37.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
