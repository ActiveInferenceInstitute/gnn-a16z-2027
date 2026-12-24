<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M42 — AI will bring the rest of the offline world online

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M42` |
| Number | 42 |
| GNN model name | Conversational Offline Marketplace |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | AI will bring the rest of the offline world online |
| Contributors | Kenan Saleh |
| Contributor team | Speedrun |
| Source heading | AI will bring the rest of the offline world online |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--25) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Idea and request

### Thesis

AI can bring the large part of the economy that never moved online into digital marketplaces by using the communication channels every offline business already has, such as email, SMS, and phone, instead of requiring new software adoption.

### Request or prediction

The contributor predicts that in 2027 AI agents will take customer requests, contact vendors over existing channels, clarify details, compare quotes, and coordinate purchases, opening AI-enabled marketplaces whose supply extends far beyond formally onboarded businesses.

### Source excerpt

> In 2027, AI will use these existing channels to bring the rest of the economy online. An agent will take a request, contact vendors over email, SMS, or phone, clarify the details, compare quotes, and coordinate a purchase.

Source: [AI will bring the rest of the offline world online](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--25) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Prior internet marketplaces made fragmented supply discoverable and comparable only by onboarding sellers, creating listings, and moving transactions onto a new platform, which much of the economy never did.
2. Prices, availability, and transactions for local vendors live in conversations, emails, and text threads, and every business already has a phone number or email address as a universal API.
3. An AI agent takes a customer request, contacts vendors over email, SMS, or phone, clarifies details, compares quotes, and coordinates a purchase while vendors use tools they already use.
4. Customers gain access to goods and services that previously took hours of legwork, creating AI-enabled marketplaces whose supply includes businesses that never formally onboarded.

### Bottleneck

Coordinating messy, multi-channel conversations with offline vendors over email, SMS, or phone, clarifying details and comparing quotes, without requiring those vendors to adopt new software.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An AI procurement agent acting for a customer, choosing whether to require formal vendor onboarding, contact vendors on their existing channels, or coordinate the purchase using the vendors' existing tools.
- **Preference (`C`):** C favors a completed offline purchase: o2 (purchase completed with offline vendor) is preferred to o1 (quote and availability gathered), which is preferred to o0 (unlisted or stalled response).
- **Dynamics (`B`):** B encodes that requiring formal onboarding leaves offline vendors stuck in the unlisted state, contacting vendors over existing channels moves the request into conversational quoting and comparison, and coordinating the purchase moves a gathered quote with high probability to a completed transaction while closing on an uncontacted vendor often stalls.
- **Prior (`D`):** D starts mostly in the offline unlisted state, reflecting the essay's claim that a huge part of the economy never made the transition to online onboarding and listings.
- **Key tradeoff:** Requiring vendors to onboard onto new software for a clean listing versus using their existing email, SMS, and phone channels to move quickly with messier conversational data.
- **Horizon:** 14 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Offline unlisted supply | A local vendor is discoverable through a website or contact information, but prices and availability live in conversations and no quote or listing exists. |
| 1 | Conversational quote in progress | Details, prices, and availability are being clarified and compared across vendor email, SMS, or phone conversations. |
| 2 | Coordinated offline purchase | A vendor is selected and the purchase or booking is coordinated using the tools the vendor already uses. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unlisted or stalled response | Supply cannot be discovered or compared, or vendors give little response, leaving the transaction stuck in legwork and follow-up. |
| 1 | Quote and availability gathered | A vendor responds over an existing channel with price and availability details that allow comparison. |
| 2 | Purchase completed with offline vendor | The agent coordinates a purchase or booking with a local vendor that never had to adopt new software. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Require formal onboarding | Ask the vendor to join a platform, create a listing, and adopt new software before the transaction can proceed. |
| 1 | Contact on existing channels | Reach vendors over email, SMS, or phone to clarify details and compare quotes and availability. |
| 2 | Coordinate purchase | Close the transaction and coordinate the purchase with the chosen vendor using the tools they already use. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `vendor_channel_signal` | `information` | Observation of vendor responses, prices, and availability arriving over email, SMS, or phone conversations. |
| `request_details_signal` | `state` | Observation of the customer's request details and the clarifications needed to compare quotes and coordinate a purchase. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `vendor_engagement_choice` | `option` | Three-level engagement decision (require onboarding, contact vendors, coordinate purchase) that marketplace models can treat as an observation. |
| `offline_quote_signal` | `market` | Gathered quotes and availability from offline vendors exposed to downstream commerce and pricing models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Customers complete purchases from local offline vendors such as caterers, roofers, and mechanics through an agent over existing channels without vendors adopting new software, saving hours of legwork and expanding marketplace supply beyond onboarded businesses.
- **Failure signal:** Vendors do not respond or transactions still require customer calls, texts, emails, and follow-up, so onboarding remains necessary and AI-enabled marketplaces cannot extend supply beyond listed businesses.
- **Observable metrics:**
  - time from customer request to coordinated purchase
  - share of completed purchases with vendors that never formally onboarded
  - vendor response rate and quote completeness over email, SMS, and phone
  - customer legwork hours saved per transaction

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP formalizing the decision structure of the essay; it is not an empirical forecast or a test of whether AI brings the offline economy online in 2027.
- The model collapses email, SMS, and phone conversations and vendor behavior into three hidden states and three actions.
- It abstracts away payments, trust, scheduling conflicts, disputes, regulation, and vendors' willingness to respond to agents.
- Matrix entries are explicit illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to local-commerce data.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M42/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
