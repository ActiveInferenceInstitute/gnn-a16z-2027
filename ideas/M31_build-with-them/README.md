<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M31 — Build with them, not for them

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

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

## Figure

![Model 31 (M31) — Design-Partner Discovery Loop](../../manuscript/figures/models/M31.png)

[Figure file](../../manuscript/figures/models/M31.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The founder cannot directly observe whether the product is still a whiteboard guess, is being shaped by a committed design partner's real workflow, or has reached validated pull with paid contracts and expansion; partner and prospect responses are noisy, delayed signals (o0, o1, o2), so the evidence position must be inferred before choosing the next loop action.

### Epistemic value

Co-building with a design partner (u1) produces real documents, edge cases, bug reports, and fast iteration evidence whose outcomes separate speculative, partner-shaped, and validated states; the expected state information gain IG(u)=I(S';O) rewards actions that reduce uncertainty about which evidence position the loop is actually in.

### Pragmatic value

C=(-2.4, 0.3, 2.1) prefers paid pull and expansion (o2) over partner engagement (o1) and penalizes thin or no sign-up (o0); co-building moves mass from speculative build into partner-shaped learning, testing paid pull converts partner engagement into validated pull, and co-building sustains validated pull, whereas whiteboard building stays or regresses toward speculative build.

### Policy reading

The policy should read as a state-contingent discovery loop: when belief is dominated by speculative build the founder co-builds with a design partner (u1); once partner engagement is established the policy shifts to testing paid pull (u2) against agreed success metrics; once validated pull is established it largely returns to co-building (u1) to sustain the loop, switching back to paid-pull testing (u2) when evidence decays toward partner-shaped learning. Whiteboard-only building (u0) should rarely be selected because it keeps the loop stuck in low-preference speculation.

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
- **Dynamics (`B`):** B makes whiteboard building (u0) conservative and prone to stay in or regress toward speculative build; co-building with a design partner (u1) shifts speculative build strongly into partner-shaped learning (0.78) and sustains validated pull (0.54) while partly renewing partner-shaped learning (0.42); testing paid pull (u2) stalls from speculative build (0.70 back to s0), converts partner-shaped learning into validated pull (0.80), and, when pressed again on already validated pull, erodes back toward partner-shaped learning (0.55).
- **Prior (`D`):** D=(0.68, 0.22, 0.10) starts skeptical, placing most initial mass on the speculative-build state with meaningful uncertainty because the founder begins without a committed design partner or real customer evidence.
- **Key tradeoff:** Shipping fast alongside a partner yields real evidence and references and co-building sustains validated pull, but repeated paid-pull conversion can overrun the partner loop and erode validated pull back into partner-shaped learning; whiteboard-only building avoids those dependencies but stays stuck in speculative build and risks months spent on a product nobody wants.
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
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims and were re-parameterized in the v2 Active Inference refinement so that the chosen loop action is contingent on the inferred evidence position; they are not estimates fitted to startup or product-discovery data.
- The essay's four design-partner risks—the loudest partner quietly taking over the roadmap, one-off custom work leaving a tool nobody else wants, friendly partners who give generous feedback but never sign a contract, and a Fortune 500 partner whose procurement cycle and security review can eat a quarter or two—are represented only indirectly as transition and observation uncertainty.
- The v2 Active Inference refinement makes action appropriateness state-contingent rather than globally ranked and adds explicit expected utility and information-gain equations; all entries remain illustrative, and validated pull is assumed to decay unless sustained by partner contact or pitching, a simplifying assumption about churn and attention.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 2 of 3 |
| Action counts (u0 / u1 / u2) | 0 / 6 / 6 |
| Normalized action entropy | 0.631 |
| Max single-action share | 0.500 |
| Preference gain | +0.601 |
| Mean chosen expected utility (EU) | 0.653 |
| Mean chosen information gain (IG) | 0.257 |
| Policy entropy (normalized mean) | 0.081 |
| Belief entropy, initial → final | 0.256 → 0.392 (reduction -0.136) |
| EFE recomputation max abs error | 2.97e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 2 distinct actions, gates FAIL → v2: 2 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M31.json`](../../evidence/active_inference/M31.json). Recomputed from `evidence/models/M31/extracted.json`, `evidence/models/M31/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M31/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M31/simulation.json`
- Model evidence summary: `evidence/models/M31/summary.json`
- Active-inference analysis: `evidence/active_inference/M31.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
