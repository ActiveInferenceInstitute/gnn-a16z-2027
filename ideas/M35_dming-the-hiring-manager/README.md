<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M35 — 2027 will be the year of “DMing the hiring manager"

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M35` |
| Number | 35 |
| GNN model name | Hiring-Manager Honeypot |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | The New Founder Class |
| Title | 2027 will be the year of “DMing the hiring manager" |
| Contributors | Katie Shwartz |
| Contributor team | Ecosystem Growth |
| Source heading | 2027 will be the year of “DMing the hiring manager" |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--17) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Idea and request

### Thesis

In 2027 hiring managers will stop staying behind the scenes and become the public face of their roles, acting as honeypots for top talent on social media and turning careers pages into human profiles. The best hires will come through DMs, group chats, and threads in an upside-down process that meets great people first and shapes roles around them.

### Request or prediction

Shwartz predicts that hiring managers will become public faces and honeypots for top talent on socials—especially X—pitching roles in new-media-native ways and inviting candidates to DM them, while hiring shifts to an upside-down, people-over-process approach centered on social conversations and careers pages that highlight the hiring manager and teammates.

### Source excerpt

> Their job will be to become a honeypot for top talent and make every opportunity at the company impossible to scroll past on socials (especially on X).

Source: [2027 will be the year of “DMing the hiring manager"](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--17) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Competition among frontier labs and startups for the same top 0.01% of engineers and operators makes conventional job descriptions and careers pages ineffective and floods pipelines with AI slop.
2. Hiring managers become the public face of their roles, pitching opportunities in a compelling, new-media-native way on socials so the company is impossible to scroll past.
3. Candidates who get excited respond by DMing the hiring manager personally, moving the first conversation into DMs, group chats, and threads.
4. An upside-down process meets great people first and shapes the role around them instead of opening a fixed role and searching for candidates to fill it.
5. Careers pages redesigned around the hiring manager's face, name, socials, and future teammates make the process more human and let candidates dig deeper.

### Bottleneck

Getting the attention of the top 0.01% of engineers and operators when AI-generated applications and conventional job descriptions are easy to ignore, and having the public presence and trust to convert that attention into direct, human conversations over DMs.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A hiring manager choosing how to show up to attract top talent: publish a conventional job description, become a public honeypot on socials, or run upside-down hiring through direct DMs.
- **Preference (`C`):** C favors direct candidate DMs: o2 (direct DM from a top candidate) is most preferred, o1 (top-talent attention) next, and o0 (AI slop and silence) least, consistent with C=(-2.3, 0.2, 2.6).
- **Dynamics (`B`):** B encodes the attention funnel: publishing a conventional JD (u0) keeps or regresses the role in the unseen state, becoming the public honeypot (u1) shifts probability mass into honeypot attention, and upside-down hiring through DMs (u2) converts attention into direct conversations and makes that state persist.
- **Prior (`D`):** D starts with most mass on the unseen state, reflecting the essay's starting point of companies writing JDs and updating careers pages while struggling to get top talent's attention.
- **Key tradeoff:** A conventional job description and careers page scale cheaply but are ignored and buried in AI slop, while becoming a public face and hiring upside-down through DMs and socials wins attention and fit at the cost of sustained public presence and shaping roles around people rather than fixed openings.
- **Horizon:** 16 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unseen by top talent | The role sits behind a conventional job description and careers page, unseen by top candidates and buried in AI slop applications. |
| 1 | Honeypot attention | The hiring manager is a visible public face whose new-media-native pitch makes the opportunity hard to scroll past and draws top-talent attention. |
| 2 | Upside-down hiring in progress | Top candidates DM the hiring manager directly over socials, and the role is shaped around the person rather than the person fitted to a fixed opening. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | AI slop and silence | Generic applications and AI-generated resumes arrive while top talent pays no attention. |
| 1 | Top-talent attention | Top engineers and operators notice, follow, and engage with the hiring manager's posts and opportunities on socials. |
| 2 | Direct DM from a top candidate | A top candidate DMs the hiring manager or joins a thread or group chat to talk about the role and how it could be shaped. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Publish a conventional JD | Stay behind the scenes: write a job description, update the careers page, and sift through resumes. |
| 1 | Become the public honeypot | Become the public face of the role, post new-media-native pitches on socials (especially X), and feature the hiring manager and teammates on careers pages. |
| 2 | Run upside-down hiring | Meet great people over DMs, group chats, and threads and shape the role around them instead of filling a fixed opening. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `candidate_attention_signal` | `attention` | Observable engagement from top candidates on socials—views, follows, thread replies, and DMs—treated as evidence of honeypot reach. |
| `inbound_application_quality` | `information` | Quality signal of inbound applications and resumes, separating AI slop from credible top-talent interest. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `hiring_show_action` | `option` | The chosen hiring approach (conventional JD, public honeypot, or upside-down DM hiring) as a three-level action signal for downstream talent and employer-brand models. |
| `dm_conversation_signal` | `coordination` | Presence and depth of direct conversations with top candidates over DMs, group chats, and threads. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, roles where hiring managers act as public honeypots and engage candidates directly over socials would show more top-talent DMs, higher offer acceptance, and better role-fit hires than conventional JD-and-resume pipelines.
- **Failure signal:** Top candidates would continue to respond mainly to conventional job postings or recruiters, or public hiring-manager content and DMs would produce fewer and lower-quality hires than traditional pipelines.
- **Observable metrics:**
  - number of direct DMs from qualified top-talent candidates per role
  - share of interviews and hires originating from socials versus job-board applications
  - engagement and reach of hiring-manager posts on X and other socials
  - share of roles shaped around a candidate rather than a pre-fixed opening
  - quality and relevance of inbound applications, slop versus top-talent

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast of hiring outcomes.
- The model compresses the essay's social media, DM, group chat, thread, and careers-page tactics into three actions and three latent states.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to recruiting or labor-market data.
- The model does not represent candidate quality beyond a three-state attention funnel and treats "the top 0.01% of engineers and operators" as the essay's descriptive phrase rather than a measured threshold.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M35/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
