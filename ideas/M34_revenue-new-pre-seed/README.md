<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M34 — Revenue is the new pre-seed

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M34` |
| Number | 34 |
| GNN model name | Traction-First Seed Screen |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | The New Founder Class |
| Title | Revenue is the new pre-seed |
| Contributors | Jacqueline Young |
| Contributor team | Speedrun |
| Source heading | Revenue is the new pre-seed |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--16) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Idea and request

### Thesis

The pre-revenue seed round is disappearing: the median AI company now has paying customers before it raises, and seed rounds become pricing events on revenue. Once revenue, cash, ownership, and usage are verifiably readable from company systems, legacy proxies such as name, school, last employer, and warm introduction lose force and the first screen becomes traction only.

### Request or prediction

Young predicts that in 2027 the seed round becomes a pricing event on revenue, with the first screen run by agents on verified numbers and the founder's name appearing only when an investor commits to a meeting; pre-revenue companies move to angels, Speedrun, and compute credits, with a team track verified from the repository rather than the resume.

### Source excerpt

> In 2027 the first screen is traction only: the founder’s agent assembles the pitch from verified numbers, the investors’ agents rank thousands of them against their theses, and the name appears when an investor commits to a meeting.

Source: [Revenue is the new pre-seed](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--16) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. AI companies increasingly have paying customers before raising, while capital before revenue shifts to angels, Speedrun, and compute credits, shrinking the pre-revenue seed round.
2. Revenue reads from the billing system, cash from the bank, ownership from the cap table, and usage from the product, so a company's core traction becomes machine-verifiable.
3. Once the number is verifiable, proxy signals such as name, school, last employer, and who sent the introduction—the cheapest guess at a company nobody could yet measure—are worth less.
4. Founder agents assemble pitches from verified numbers and investor agents rank thousands of companies against their theses, revealing the founder's name only when an investor commits to a meeting.
5. Traction-only cuts both ways: founders choose investors by what those investors have verifiably done for companies like theirs, so the record matters more than the brand while investors still back people when the numbers earn the meeting.

### Bottleneck

Making traction genuinely verifiable—reading revenue from billing, cash from the bank, ownership from the cap table, and usage from the product—and building the agent-driven ranking and meeting-commitment layer so that proxy signals are no longer needed for the first screen, including a repository-verified team track for pre-revenue companies.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A seed investor's screening agent choosing how to evaluate a company at the first screen: screen on legacy proxies, verify traction numbers, or commit to a meeting or early check.
- **Preference (`C`):** C favors traction-backed advancement: o2 (traction-backed meeting or check) is most preferred, o1 (verified traction numbers) next, and o0 (proxy signals only) least, consistent with C=(-2.5, 0.6, 2.4).
- **Dynamics (`B`):** B encodes the screening path: proxy screening (u0) keeps or regresses the company in the unverified proxy state, verification (u1) moves probability mass into verified traction, and committing to a meeting or check (u2) converts verified traction into a traction-backed commitment, whereas committing from an unverified state rarely produces one.
- **Prior (`D`):** D starts with most mass on the unverified proxy state, reflecting the essay's account of today's seed screen as name-, school-, employer-, and intro-driven.
- **Key tradeoff:** Legacy proxy screening is cheap and works when a company cannot yet be measured, while verification and numbers-based ranking cost effort but reduce reliance on introductions; committing to a meeting before traction is verified risks spending attention on a company the numbers would not support.
- **Horizon:** 14 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unverified proxy match | The company is being evaluated through name, school, last employer, or warm introduction with no verifiable traction numbers yet. |
| 1 | Verified traction | Revenue, cash, ownership, and usage are measured from billing, bank, cap table, and product systems, and the company can be ranked against theses on numbers. |
| 2 | Traction-backed commitment | An investor commits to a meeting or earlier first check on the strength of verified numbers, or a repository-verified team track for pre-revenue companies, and the founder's name is revealed. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Proxy signals only | A name, school, last employer, warm introduction, or unverified pitch with no machine-verifiable traction. |
| 1 | Verified traction numbers | Revenue from billing, cash from the bank, ownership from the cap table, and usage from the product—the hard number an introduction cannot fake. |
| 2 | Traction-backed meeting or check | An investor commits to a meeting or first check, the founder's name appears, and verified numbers or repository-verified team evidence earned the meeting. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Screen on proxies | Rank or filter companies on name, school, last employer, and who sent the introduction. |
| 1 | Verify traction numbers | Read revenue, cash, ownership, and usage from company systems, have the founder's agent assemble the pitch from verified numbers, and rank against the thesis. |
| 2 | Commit to a meeting or early check | Reveal the founder's name and advance the company to a meeting or earlier first check where price pays for risk. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `verified_traction_metrics` | `evidence` | Machine-verifiable revenue from billing, cash from the bank, ownership from the cap table, and usage from the product. |
| `proxy_and_intro_signal` | `information` | Legacy proxy signals such as name, school, last employer, and who sent the introduction. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `first_screen_decision` | `option` | The chosen screen action (proxies, verify numbers, or commit to a meeting or check) for downstream diligence and pricing models. |
| `traction_rank_outcome` | `outcome` | Whether a company reached verified traction or a traction-backed meeting or check, as an observation for portfolio and fund models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, seed investors who screen first on verified traction would select better-performing companies than proxy-based screens, and founders would increasingly raise with paying customers and verifiable metrics attached.
- **Failure signal:** Proxy signals and warm introductions would continue to predict seed outcomes as well as or better than verified traction, or founders with paying customers would still raise primarily through introductions.
- **Observable metrics:**
  - share of seed rounds raised by companies with paying customers or verified revenue
  - share of first screens based on verified numbers versus name, school, employer, or introduction
  - conversion from verified traction to a committed meeting or term sheet
  - predictive power of verified traction versus proxy signals for subsequent company outcomes
  - time and cost for a founder agent to assemble a verified pitch

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP formalizing the decision structure of the essay; it is not an empirical forecasting model or an investment model.
- The model collapses the essay's multiple data sources and both sides of the market (founder agents and investor agents) into three screening actions and three latent states.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to venture return or fundraising data.
- The essay's anecdotal observations—unnamed growth charts drawing DMs and traction blurbs moving intro rates at Speedrun—are cited as motivation, not treated as fitted parameters.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M34/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
