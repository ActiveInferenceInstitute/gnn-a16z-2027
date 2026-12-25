<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M42 — AI will bring the rest of the offline world online

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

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

## Figure

![Model 42 (M42) — Conversational Offline Marketplace](../../manuscript/figures/models/M42.png)

[Figure file](../../manuscript/figures/models/M42.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The procurement agent cannot directly observe whether a local vendor is offline-unlisted s[0], mid-conversation on a quote s[1], or ready for a coordinated purchase s[2]; it must infer transaction progress from noisy responses o[0..2] arriving over email, SMS, and phone.

### Epistemic value

Contacting vendors on existing channels (u[1]) reveals prices and availability, and coordinating a purchase (u[2]) reveals whether the vendor will close without formal onboarding, so expected state information gain IG(u)=I(S';O) rewards actions that clarify quote completeness and vendor responsiveness.

### Pragmatic value

C prefers purchase completed with an offline vendor o[2] over quote and availability gathered o[1] over unlisted or stalled response o[0]; u[1] moves unlisted supply into conversational quoting, u[2] converts gathered quotes into purchases, and requiring onboarding u[0] leaves vendors stalled.

### Policy reading

The expected trajectory alternates between contacting vendors (u[1]) when quotes are missing or incomplete and coordinating purchases (u[2]) when a quote is likely gathered; returns to contacting after a completed purchase represent new customer requests rather than a single dominant action.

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
- **Preference (`C`):** C is a log-preference over observations with the ordering o0 < o1 < o2: o2 (purchase completed with offline vendor) is preferred to o1 (quote and availability gathered), which is preferred to o0 (unlisted or stalled response), so a coordinated purchase with a vendor that never onboarded is the pragmatic target.
- **Dynamics (`B`):** B is state-contingent: requiring formal onboarding (u[0]) leaves offline vendors stalled in unlisted s[0] or partially stuck; contacting vendors on existing channels (u[1]) moves unlisted s[0] into conversational quoting s[1], clarifies s[1], and can begin a fresh request from a completed purchase; coordinating the purchase (u[2]) stalls from unlisted s[0], converts a gathered quote s[1] to completed s[2] only partially with follow-up remaining, and repeats or extends a coordinated purchase.
- **Prior (`D`):** D places most mass on the offline unlisted state, reflecting the essay's claim that a huge part of the economy never made the transition to online onboarding and listings, but it leaves meaningful mass on in-progress quotes and coordinated purchases so the agent must infer how far a transaction has actually progressed.
- **Key tradeoff:** Requiring vendors to onboard onto new software for a clean listing versus using their existing email, SMS, and phone channels to move quickly with messier conversational data. The tradeoff is state contingent: contacting existing channels is the informative way to learn price and availability, while coordinating only pays off once a quote has actually been gathered. The agent must also infer when a conversational quote is complete enough to coordinate a purchase rather than contact another vendor.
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
- The v2 refinement adds state-contingent channel contact, quote-to-purchase partial conversion, and reset dynamics plus the active_inference reading, so the policy switches between contacting and coordinating as beliefs change; the entries remain illustrative priors rather than fitted estimates.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 2 of 3 |
| Action counts (u0 / u1 / u2) | 0 / 10 / 4 |
| Normalized action entropy | 0.545 |
| Max single-action share | 0.714 |
| Preference gain | +1.019 |
| Mean chosen expected utility (EU) | 0.733 |
| Mean chosen information gain (IG) | 0.270 |
| Policy entropy (normalized mean) | 0.205 |
| Belief entropy, initial → final | 0.195 → 0.574 (reduction -0.380) |
| EFE recomputation max abs error | 2.41e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 2 distinct actions, gates FAIL → v2: 2 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M42.json`](../../evidence/active_inference/M42.json). Recomputed from `evidence/models/M42/extracted.json`, `evidence/models/M42/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M42/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M42/simulation.json`
- Model evidence summary: `evidence/models/M42/summary.json`
- Active-inference analysis: `evidence/active_inference/M42.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
