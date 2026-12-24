<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M33 — The fundraise becomes a function call

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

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
- **Preference (`C`):** C favors a cleared round: o2 (terms and bidders) is most preferred, o1 (qualified investor engagement) next, and o0 (silence or slow pipeline) least, consistent with C=(-2.8, 0.5, 2.3).
- **Dynamics (`B`):** B encodes how market actions move the round: manual outreach (u0) is slow and drifts back toward silence, the permissioned call (u1) shifts probability mass into match-in-progress and onward to a cleared round, and public listing (u2) generates some engagement but leaks the for-sale signal and erodes the private-match state more than a permissioned call.
- **Prior (`D`):** D starts with most mass on the unmatched state, reflecting the manual list-and-email starting point of a seed round before any matching call exists.
- **Key tradeoff:** A public listing maximizes exposure but signals that the company is visibly for sale, whereas the permissioned call keeps the raise private and verified at the cost of relying on a matching layer that must still be built; manual outreach avoids both but stays slow.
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
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to fundraising or venture data.
- The Demo Day prototype figures cited in the essay (roughly 2K investors, 9K+ introductions, and 80 companies) describe the author's event and are not encoded as model parameters.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M33/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
