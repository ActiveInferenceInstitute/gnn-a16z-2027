<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M31 — Build with them, not for them

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M31` |
| Number | 31 |
| GNN model name | Design-Partner Discovery Loop |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | The New Founder Class |
| Title | Build with them, not for them |
| Contributors | Marcus Segal |
| Contributor team | Speedrun |
| Source heading | Build with them, not for them |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--13) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prescription` |
| Call to builders | yes |

## Idea and request

### Thesis

AI makes it cheap enough to ship a working prototype in a weekend that founders should sign design partners or pilots first and write code second, letting a real customer shape the product from the first commit. Building alongside committed partners compresses the feedback loop, supplies real workflow evidence, and produces the earliest signs of product-market pull.

### Request or prediction

Segal describes and recommends flipping the old build-first, sell-second playbook: founders sign design partners or paid pilots first, co-build a working prototype with a real customer, treat partner conversations as the cheapest market test, and aim for three to five committed partners with agreed success metrics that unlock paid contracts.

### Source excerpt

> More and more of the founders we see in Speedrun sign design partners or pilots first and write code second. The customer shapes the product from the first commit.

Source: [Build with them, not for them](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--13) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. AI lowers the cost of shipping a working prototype to a weekend, so a founder can co-build with a real prospective customer instead of guessing at an MVP first.
2. Signing design partners or paid pilots first gives the founder real documents, edge cases, workflows, and data that shape the product from the first commit, while the founder stays keeper of the product vision and treats feedback as evidence rather than instructions.
3. Hours-long feedback loops, where a partner flags a bug in the morning and an agent-assisted team ships a fix by dinner, turn partner evidence into improvements faster than a whiteboard can.
4. Design partners and paid pilots double as sales references, making a pre-seed or seed round easier to raise than a thin demo and a deck alone.
5. Pitching a prototype or free pilot to many prospects tests demand cheaply; partners who bring peers, expand usage, or fight to keep the product are the earliest signs of product-market fit.

### Bottleneck

Knowing what to build has become the hard part: the founder must pick three to five committed partners, agree up front on success metrics that unlock a paid contract, stay keeper of the product vision while treating feedback as evidence rather than instructions, and avoid the four design-partner risks—the loudest partner quietly taking over the roadmap, one-off custom work leaving a tool nobody else wants, friendly partners who never sign a contract, and a Fortune 500 partner whose procurement cycle and security review can eat a quarter or two.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Founder of a pre-seed or seed-stage startup choosing how to run the next cycle of the design-partner discovery loop.
- **Preference (`C`):** C favors validated pull: o2 (paid pull and expansion) is most preferred, o1 (partner engagement) next, and o0 (thin or no sign-up) least, consistent with C=(-2.4, 0.3, 2.1).
- **Dynamics (`B`):** B makes whiteboard building conservative and prone to stay in or regress toward speculative build, co-building with a design partner shift probability mass into partner-shaped learning, and testing paid pull convert partner engagement into validated pull; validated pull decays toward earlier states under sustained solo building.
- **Prior (`D`):** D starts skeptical, placing most initial mass on the speculative-build state because the founder begins without a committed design partner or real customer evidence.
- **Key tradeoff:** Shipping fast alongside a partner yields real evidence and references but risks letting one loud partner capture the roadmap or creating one-off custom work, while whiteboard-only building avoids those dependencies but risks months spent on a product nobody wants.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Speculative build | The product is built on the founder's whiteboard assumptions with no committed design partner or real workflow evidence yet. |
| 1 | Partner-shaped learning | A committed design partner is using a working prototype and feeding real documents, edge cases, and workflow evidence back into fast iterations. |
| 2 | Validated pull | Partners pay, expand usage, bring peers, or ask to roll out across their company, the earliest signs of product-market fit. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Thin or no sign-up | Prospects decline a pilot or offer only polite, uncommitted feedback, signaling weak demand that the founder needs to investigate. |
| 1 | Partner engagement | A partner shares real documents, edge cases, and data, flags bugs, and iterates through an hours-long feedback loop. |
| 2 | Paid pull and expansion | A partner signs a paid contract, expands usage, refers peers, or asks to roll the product out across the company. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Build from the whiteboard | Keep building a speculative MVP on the founder's own assumptions before finding a committed customer. |
| 1 | Co-build with a design partner | Recruit committed design partners and ship a working prototype and daily fixes alongside their real workflow. |
| 2 | Test paid pull | Pitch a prototype or free pilot to many prospects and convert committed partners against agreed success metrics into paid contracts and rollout. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `partner_workflow_evidence` | `evidence` | Upstream signals of partner usage, real documents, edge cases, bug reports, and workflow pain that update beliefs about product evidence. |
| `prospect_demand_signal` | `market` | Observable response from prospects such as pilot sign-ups, declines, paid commitments, or rollout requests that this model treats as observations of demand. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `partner_loop_action` | `option` | The chosen loop action (whiteboard build, co-build with a partner, or test paid pull) as a three-level decision signal for downstream product and go-to-market models. |
| `pull_evidence_signal` | `evidence` | Belief-updated indicator of validated pull (paid contract, expansion, peer referrals) that downstream fundraising or hiring models can consume. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, founders running a design-partner-first loop would show faster time to a working prototype, higher conversion from partner or pilot to paid contract, and earlier product-market-fit signals than founders who build first and sell second.
- **Failure signal:** Founders following the loop would spend months on one-off custom work without paid conversion, remain dependent on a single loud partner, or show no better outcomes than build-first teams.
- **Observable metrics:**
  - time from first partner conversation to working prototype
  - number of committed design partners signed before writing core code
  - conversion rate from design partner or free pilot to paid contract
  - days from partner bug report to shipped fix
  - rate of partner-driven usage expansion or peer referrals

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of whether design-partner-first building outperforms other approaches.
- The model collapses the founder's many levers (recruiting partners, scoping pilots, pricing, saying no, and protecting the roadmap) into three actions and three latent states.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to startup or product-discovery data.
- The essay's four design-partner risks—the loudest partner quietly taking over the roadmap, one-off custom work leaving a tool nobody else wants, friendly partners who give generous feedback but never sign a contract, and a Fortune 500 partner whose procurement cycle and security review can eat a quarter or two—are represented only indirectly as transition and observation uncertainty.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M31/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
