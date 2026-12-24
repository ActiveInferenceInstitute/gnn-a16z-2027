<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M32 — Your agents don’t have skin in the game

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M32` |
| Number | 32 |
| GNN model name | Accountable-Cofounder Escalation |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | The New Founder Class |
| Title | Your agents don’t have skin in the game |
| Contributors | Emily Bennett |
| Contributor team | Speedrun |
| Source heading | Your agents don’t have skin in the game |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--14) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | yes |

## Idea and request

### Thesis

As AI agents let a solo founder cover coding, outbound, and financial modeling, the value of a cofounder shifts from complementary skills to independent judgment, accountability, and someone who shares the consequences of the founder's decisions. Because agents have no stake in whether a founder listens, solo founders must deliberately cultivate people whose judgment they trust and whose objections they take seriously.

### Request or prediction

Bennett predicts that AI will not diminish the value of a cofounder but will shift what founders need from one toward independent judgment and shared accountability, and she asks founders building with someone they trust—and who is not afraid to tell them they are wrong—to get in touch.

### Source excerpt

> An agent can challenge your thinking, but it has no stake in whether you listen.

Source: [Your agents don’t have skin in the game](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--14) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Agents take over execution work such as writing code, running outbound, and building financial models, so one person can cover tasks that once required a team and more solo founders apply.
2. As agents close complementary skill gaps, independent judgment and accountability become the scarcer contribution a cofounder or trusted counterpart provides.
3. An agent can challenge a founder's thinking but has no stake in whether it is heard, so its objections are easy to ignore when the founder is polishing the product to avoid customer calls or rationalizing a pivot.
4. A counterpart who shares the consequences notices avoidance, questions the pivot the founder has already talked themselves into, and has to live with the outcome alongside the founder.
5. Solo founders therefore cultivate an involved investor, close founder peers, or an early hire with meaningful equity and room to disagree, turning solo execution into shared-consequence judgment.

### Bottleneck

Finding and keeping people who combine the judgment to challenge a founder with real skin in the game—an involved investor, close founder peers, or an early hire with meaningful equity and room to disagree—when agents can already supply cheap, stake-free agreement.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A solo founder deciding how to pressure-test a consequential assumption or avoidant decision: rely on an AI agent, consult an accountable counterpart, or bind a counterpart into shared consequences.
- **Preference (`C`):** C favors shared-consequence commitment: o2 (shared decision with stakes) is preferred to o1 (trusted objection raised), which is preferred to o0 (stake-free agreement or avoidance), consistent with C=(-2.6, 0.4, 2.2).
- **Dynamics (`B`):** B models an escalation ladder: asking the agent alone (u0) keeps the founder in, or erodes back toward, unchecked assumptions; consulting a counterpart (u1) shifts probability mass into accountable challenge; binding a counterpart into the outcome (u2) converts challenge into shared-consequence commitment and makes that state persist.
- **Prior (`D`):** D places most initial mass on the unchecked-assumption state, reflecting that execution agents are the default and no accountable counterpart has yet been engaged.
- **Key tradeoff:** Agent-only execution is fast and frictionless but supplies agreement with no stake, while escalation to an accountable human is slower and surfaces unwelcome objections—yet it is the mechanism that checks untested assumptions before they become products in a weekend.
- **Horizon:** 10 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unchecked assumption | An untested belief or avoidance pattern, such as polishing the product to dodge customer calls or a self-justified pivot, is going unchallenged while agents supply execution and feedback but no stake. |
| 1 | Accountable challenge engaged | A trusted human counterpart—an involved investor, close founder peer, or early hire with meaningful equity—has examined the assumption and is willing to object. |
| 2 | Shared-consequence commitment | Founder and counterpart jointly own the checked decision and its outcome, with real stakes and room to disagree locked in. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Stake-free agreement or avoidance | Agents validate or challenge without consequence while the founder keeps avoiding the uncomfortable evidence or decision. |
| 1 | Trusted objection raised | A person who shares the consequences questions the assumption, spots avoidance, or demands evidence for the pivot. |
| 2 | Shared decision with stakes | The counterpart shares ownership of the decision and its outcome, and the checked assumption is acted on or revised with real accountability. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Ask the agent | Delegate the judgment to an AI agent that can write code, run outbound, model finances, or challenge the founder, but has no stake in whether it is heard. |
| 1 | Consult an accountable counterpart | Bring the assumption to someone whose judgment the founder trusts and who will question the answer, such as an involved investor, founder peer, or early hire with equity. |
| 2 | Bind a counterpart into the outcome | Give a trusted counterpart real stakes and room to disagree, through meaningful equity or shared commitments, so they live with the consequences alongside the founder. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `agent_challenge_signal` | `information` | Challenges, code, financial models, or outbound drafts produced by AI agents that the founder can weigh but that carry no stake in the outcome. |
| `counterpart_objection_signal` | `trust` | Objections, questions, and evidence from a trusted human counterpart who shares the consequences of the founder's decision. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `escalation_level` | `option` | Which accountability level the founder chose (agent only, consult a counterpart, or bind shared consequences) as a three-level signal for downstream governance models. |
| `shared_commitment_signal` | `coordination` | Indicator that a counterpart holds meaningful equity or shared stakes and room to disagree, usable by team, cap-table, or cofounder-matching models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, solo founders who routinely escalate consequential assumptions to accountable counterparts would catch avoidant behavior and revise bad pivots earlier, producing better decisions and retention than agent-only founders.
- **Failure signal:** Agent-only founders would catch avoidance and bad assumptions just as well, or accountable counterparts would add little independent judgment beyond what agents already supply.
- **Observable metrics:**
  - rate at which founders act on agent-only challenges versus counterpart objections
  - time from an untested assumption to a checked decision before shipping
  - incidence of avoidance behaviors caught, such as skipped customer calls or self-justified pivots
  - equity granted to early hires with room to disagree
  - founder-reported trust and candor in accountability relationships

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP formalizing the decision structure of the essay; it is not an empirical forecast or evidence that cofounders outperform solo founders.
- The model compresses the varied accountability relationships (cofounder, involved investor, founder peer, early equity-holding hire) into one escalation action and three latent states.
- Matrix entries are illustrative priors that encode the essay's qualitative reasoning, not estimates fitted to founder or startup outcome data.
- The model treats skin in the game as a single escalation dimension and does not represent the quality of a counterpart's judgment or the content of the decision being checked.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M32/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
