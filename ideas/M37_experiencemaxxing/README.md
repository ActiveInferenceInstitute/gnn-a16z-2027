<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M37 — Experiencemaxxing

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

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
- **Preference (`C`):** C favors shared story-worthy experiences: o2 (shared story worth remembering) is preferred to o1 (engaging adaptive experience), which is preferred to o0 (flat or utilitarian outcome).
- **Dynamics (`B`):** B encodes that efficient utility use keeps or pulls the experience toward the shallow state, solo immersive engagement builds the responsive solo state, and inviting friends shifts probability mass further into the shared immersive state; shared experiences tend to persist once friends are present.
- **Prior (`D`):** D starts mostly in the shallow single-player state, reflecting the contributor's observation that early AI entertainment has been largely single-player, focused on one medium, and less immersive than desired.
- **Key tradeoff:** Spending attention on a familiar efficient utility task versus investing time and social effort in an immersive solo or shared experience whose payoffs depend on memory, friends, and whether the experience actually becomes absorbing.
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

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M37/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
