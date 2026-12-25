<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M34 — Revenue is the new pre-seed

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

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

## Figure

![Model 34 (M34) — Traction-First Seed Screen](../../manuscript/figures/models/M34.png)

[Figure file](../../manuscript/figures/models/M34.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

A seed investor's screening agent cannot directly observe whether a company is only a proxy match built on name, school, employer, or introduction, has verified traction measurable from billing, bank, cap table, and product usage, or has earned a traction-backed meeting or check; proxy signals and traction readouts are noisy (o0, o1, o2), so the basis of the screen must be inferred.

### Epistemic value

Verifying traction numbers (u1) reads revenue, cash, ownership, and usage from company systems, producing evidence whose outcomes separate proxy appearance from real traction and commitment; information gain IG(u)=I(S';O) rewards verification that sharpens belief about what the numbers actually support.

### Pragmatic value

C=(-2.5, 0.6, 2.4) prefers a traction-backed meeting or check (o2) over verified traction numbers (o1) and penalizes proxy signals only (o0); verification moves proxy matches into verified traction, committing converts verified traction into a traction-backed meeting or check, and continued verification sustains commitment, whereas repeated commitment without fresh verification erodes back toward verified traction and proxy screening stays opaque.

### Policy reading

The policy should follow the traction-first screen: from an unverified proxy match it chooses verification (u1) rather than proxy screening (u0) or premature commitment (u2); once verified traction is inferred it shifts to committing to a meeting or early check (u2); once a traction-backed commitment is established it returns to re-verifying numbers (u1), switching back to commitment (u2) when verification decays toward verified traction. Proxy-only screening (u0) should rarely be selected because proxies leave the company unmeasured.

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
- **Dynamics (`B`):** B encodes the screening path: proxy screening (u0) keeps or regresses the company toward the unverified proxy state; verification (u1) moves an unverified proxy match strongly into verified traction (0.78) and sustains a traction-backed commitment (0.54) while partly renewing verified traction (0.42); committing to a meeting or check (u2) stalls from an unverified state (0.70 back to s0), converts verified traction into a traction-backed commitment (0.80), and, when pressed again without fresh verification, erodes back toward verified traction (0.55).
- **Prior (`D`):** D=(0.76, 0.17, 0.07) starts with most mass on the unverified proxy state and meaningful uncertainty, reflecting the essay's account of today's seed screen as name-, school-, employer-, and intro-driven.
- **Key tradeoff:** Legacy proxy screening is cheap and works when a company cannot yet be measured, while verification and numbers-based ranking cost effort but reduce reliance on introductions; committing to a meeting before traction is verified stalls or spends attention on a company the numbers would not support, and repeated commitments without fresh verification erode the traction-backed commitment back to verified traction.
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
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims and were re-parameterized in the v2 Active Inference refinement so that screening actions depend on inferred verification status; they are not estimates fitted to venture return or fundraising data.
- The essay's anecdotal observations—unnamed growth charts drawing DMs and traction blurbs moving intro rates at Speedrun—are cited as motivation, not treated as fitted parameters.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 2 of 3 |
| Action counts (u0 / u1 / u2) | 0 / 8 / 6 |
| Normalized action entropy | 0.622 |
| Max single-action share | 0.571 |
| Preference gain | +1.253 |
| Mean chosen expected utility (EU) | 0.906 |
| Mean chosen information gain (IG) | 0.256 |
| Policy entropy (normalized mean) | 0.083 |
| Belief entropy, initial → final | 0.195 → 0.402 (reduction -0.207) |
| EFE recomputation max abs error | 1.93e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 2 distinct actions, gates FAIL → v2: 2 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M34.json`](../../evidence/active_inference/M34.json). Recomputed from `evidence/models/M34/extracted.json`, `evidence/models/M34/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M34/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M34/simulation.json`
- Model evidence summary: `evidence/models/M34/summary.json`
- Active-inference analysis: `evidence/active_inference/M34.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
