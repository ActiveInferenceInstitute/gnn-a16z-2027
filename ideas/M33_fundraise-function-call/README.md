<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M33 — The fundraise becomes a function call

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M33` |
| Number | 33 |
| GNN model name | Permissioned Seed-Round Matching |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | The New Founder Class |
| Title | The fundraise becomes a function call |
| Contributors | Andrew Lee |
| Contributor team | Speedrun |
| Source heading | The fundraise becomes a function call |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--15) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 33 (M33) — Permissioned Seed-Round Matching](../../manuscript/figures/models/M33.png)

[Figure file](../../manuscript/figures/models/M33.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The founder cannot directly observe whether the round is unmatched and invisible to matching capital, in a private permissioned match with verified information, or answered by terms and bidders; silence, qualified engagement, and bids are noisy and delayed market readouts (o0, o1, o2), so the round's stage must be inferred before choosing a route to market.

### Epistemic value

Invoking the permissioned call (u1) and observing qualified investor responses reveal whether verification and staging are actually producing investor attention or only silence; information gain IG(u)=I(S';O) rewards actions whose outcomes clarify whether the round is truly unmatched, in a verified match, or clearing with terms and bidders.

### Pragmatic value

C=(-2.6, 0.4, 2.2) prefers terms and bidders (o2) over qualified investor engagement (o1) and penalizes silence or a slow pipeline (o0); public listing (u2) can quickly create engagement from an unmatched state but leaks the for-sale signal and erodes a private match, while the permissioned call (u1) converts qualified engagement into terms and renews staging toward the next piece, and manual list-building (u0) keeps or regresses toward silence.

### Policy reading

The policy should switch with inferred round stage: when belief is strongly unmatched it may use public listing (u2) as a fast discover tactic to break into attention, but that leakage immediately gives way to the permissioned call (u1) once qualified engagement is inferred; the call then dominates through staging and clearing, and when a milestone resets the next stage toward unmatched the policy can briefly return to public exposure before renewing with the permissioned call. Manual list-building (u0) should rarely be selected because it stays slow and silent.

## Idea and request

### Thesis

In 2027 a seed round becomes a private, verified, permissioned function call: the founder states what she has and what she needs, and matching capital answers, replacing three months of manual list-building and email. Unlike a public listing, the call is invisible to everyone else, so founders are not visibly for sale and investors compete on judging well rather than hearing first.

### Request or prediction

Lee predicts that founders will raise seed rounds the way they spin up a server—state what you have, state what you need, and capital answers—through a private, verified, permissioned call that joins investor agents and founder agents, with a discover-verify-stage-close workflow, Demo Day no longer the only day, and a company that hits its milestone on Tuesday receiving bidders on Wednesday.

### Source excerpt

> A founder will raise a seed round the way she spins up a server: state what you have, state what you need, and capital answers.

Source: [The fundraise becomes a function call](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--15) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Investors already ask for an API rather than a deck and founders want a protocol their agents can call, so the missing piece is the call that joins them.
2. Discover: the investor describes the company she wants in a sentence and agents find it in repos, hiring pages, and customer reviews before any database does.
3. Verify: the founder connects billing, bank, and cap table once, and nobody asks whether the number is true.
4. Stage: a first believer, a seed lead, and a multistage fund see the same company the same day and each take the piece they are built for.
5. Close: a standard term sheet, a SAFE that chases its own signature, and a person who signs clear the round, while the call stays private, verified, and permissioned so the company is never visibly for sale.

### Bottleneck

Building the private, verified, and permissioned call that joins founder agents and investor agents through discover, verify, stage, and close without turning the round into a public listing, where being visibly for sale is a bad signal and the missing layer is the call itself.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Founder of a seed-stage company choosing how to bring her round to market: manual outreach, a private permissioned matching call, or a public listing.
- **Preference (`C`):** C favors a cleared round: o2 (terms and bidders) is most preferred, o1 (qualified investor engagement) next, and o0 (silence or slow pipeline) least, consistent with C=(-2.6, 0.4, 2.2).
- **Dynamics (`B`):** B encodes the round's staging cycle: working the manual list (u0) keeps or regresses toward silence and an unmatched round; invoking the permissioned call (u1) moves an unmatched round into a permissioned match (0.62) and converts a match in progress into terms and bidders (0.57), and after capital answers at a milestone it renews the next stage by returning mass to unmatched (0.45) and match in progress (0.30) while sustaining cleared terms (0.25); public listing (u2) rapidly turns an unmatched round into qualified engagement (0.74) but leaks the for-sale signal, eroding a private match (0.32 toward unmatched) and cleared terms (0.50 toward unmatched).
- **Prior (`D`):** D=(0.86, 0.10, 0.04) starts with most mass on the unmatched state and meaningful uncertainty, reflecting the manual list-and-email starting point of a seed round before any matching call exists.
- **Key tradeoff:** A public listing produces fast qualified engagement from an unmatched round but signals that the company is visibly for sale and erodes a private match, whereas the permissioned call keeps the raise private and verified and converts engagement into terms at the cost of relying on a matching layer that must still be built; manual outreach avoids both but stays slow and silent.
- **Horizon:** 8 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unmatched round | The round is not in front of matching capital; the founder is manually building lists and waiting on emails or is invisible to investors. |
| 1 | Permissioned match in progress | Verified company information reaches matching investors through the private call; discovery, verification, and staging unfold without public exposure. |
| 2 | Capital answers at the milestone | Matching investors bid or sign standard terms when the company hits its milestone, clearing the round. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Silence or slow pipeline | Few or no responses arrive and the manual process drags on with no verified match. |
| 1 | Qualified investor engagement | Relevant investors examine the same verified company, request diligence, or stage into first-believer or lead conversations. |
| 2 | Terms and bidders | Bidders respond, a standard term sheet or self-signing SAFE appears, and the round clears. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Work the manual list | Build an investor list, send a hundred emails, and wait months for the round to be decided. |
| 1 | Invoke the permissioned call | State what the company has and needs through a private, verified, permissioned matching call that only relevant investors see. |
| 2 | List publicly for sale | Expose the raise to an open market or public listing where anyone can see the company is for sale. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `verified_company_state` | `evidence` | Verified company facts from billing, bank, cap table, repository, hiring pages, and customer reviews that feed matching. |
| `investor_thesis_query` | `market` | An investor's stated description of the company she wants and the capital she can deploy, expressed as a callable query. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `permissioned_round_call` | `option` | The founder's chosen route to market (manual outreach, permissioned call, or public listing) as a three-level action signal for downstream fundraising models. |
| `verified_match_outcome` | `outcome` | Whether the round is unmatched, in permissioned matching, or cleared with terms and bidders, as an observation for cap-table or pricing models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, founders using a permissioned matching call would reach qualified investors and signed terms faster than manual outreach without the negative signal of a public listing, and match quality would predict round outcomes better than speed of access.
- **Failure signal:** Permissioned calls would produce slower or lower-quality matches than manual outreach or public listings, or founders would still need to be visibly for sale to attract capital.
- **Observable metrics:**
  - time from initiating a raise to qualified investor conversations and signed terms
  - share of round introductions from a permissioned call versus manual outreach or public listing
  - investor conversion rate from seeing the verified company to committing a meeting or term sheet
  - number of bidders or term sheets responding within days of a milestone
  - leakage rate of confidential raise information

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast of fundraising outcomes.
- The model collapses the essay's discover, verify, stage, and close workflow into three actions and three latent states and does not model individual investor agents.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims and were re-parameterized in the v2 Active Inference refinement so that the chosen route depends on the inferred stage of the round; they are not estimates fitted to fundraising or venture data.
- The Demo Day prototype figures cited in the essay (roughly 2K investors, 9K+ introductions, and 80 companies) describe the author's event and are not encoded as model parameters.
- The v2 Active Inference refinement makes action appropriateness state-contingent and adds explicit expected utility and information-gain equations; all matrix entries remain illustrative, and a cleared round is modeled as decaying under sustained public exposure to encode the essay's claim that being visibly for sale is a bad signal.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 2 of 3 |
| Action counts (u0 / u1 / u2) | 0 / 6 / 2 |
| Normalized action entropy | 0.512 |
| Max single-action share | 0.750 |
| Preference gain | +1.079 |
| Mean chosen expected utility (EU) | 0.226 |
| Mean chosen information gain (IG) | 0.321 |
| Policy entropy (normalized mean) | 0.033 |
| Belief entropy, initial → final | 0.118 → 0.593 (reduction -0.475) |
| EFE recomputation max abs error | 4.95e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 2 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M33.json`](../../evidence/active_inference/M33.json). Recomputed from `evidence/models/M33/extracted.json`, `evidence/models/M33/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M33/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M33/simulation.json`
- Model evidence summary: `evidence/models/M33/summary.json`
- Active-inference analysis: `evidence/active_inference/M33.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
