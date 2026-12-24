<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M12 — Agents close the gap between people who should know each other

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M12` |
| Number | 12 |
| GNN model name | Mutual-Consent Introduction Agent |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | The Company That Learns |
| Title | Agents close the gap between people who should know each other |
| Contributors | Erik Torenberg |
| Contributor team | New Media |
| Source heading | Erik Torenberg, New Media: Agents close the gap between people who should know each other |
| Source | [source anchor](https://www.a16z.news/i/229501557/erik-torenberg-new-media-agents-close-the-gap-between-people-who-should-know-each-other) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Idea and request

### Thesis

Personal agents given a standing job of finding people and opportunities worth knowing will close the gap between people who should know each other by privately comparing what each side wants agent to agent and bringing an introduction only when both sides would say yes.

### Request or prediction

Erik Torenberg predicts that in 2027 personal agents will run introductions agent to agent, privately comparing both sides' goals and extending an intro only on a mutual yes, and that winning products will run quietly in the background, learn from every yes and no, start small and invite-only, and be built around strong community values.

### Source excerpt

> The better version we’ll see in 2027 runs agent to agent: mine talks to yours first, privately, compares what each of us wants, and only brings us the intro when both sides would say yes.

Source: [Erik Torenberg, New Media: Agents close the gap between people who should know each other](https://www.a16z.news/i/229501557/erik-torenberg-new-media-agents-close-the-gap-between-people-who-should-know-each-other) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Your personal agent already knows what you are working on, what you care about, and who you have been trying to reach, so it can spot overlaps that feeds and search boxes cannot surface.
2. Attention is scarce and crude request tools such as follows, DMs, and cold outbound increasingly fail, making permission to connect the harder problem.
3. One agent talks privately to the other agent, comparing what each person wants before either person is contacted.
4. The introduction is brought to both people only when both sides would say yes.
5. The system learns from every yes and no and earns trust one good introduction at a time.

### Bottleneck

Permission and mutual consent to make the connection under scarce attention: privately checking whether both sides would say yes before surfacing an introduction, and earning enough trust that the agent's outreach is not treated as noise.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A personal introduction agent, for one side of a potential match or the brokering layer coordinating both, deciding how to advance a potential introduction.
- **Preference (`C`):** C favors mutual consent: o2 (mutual yes) is preferred to o1 (one-sided or uncertain signal), which is preferred to o0 (no overlap or decline).
- **Dynamics (`B`):** B makes broad scanning the main route from unsurfaced overlap to an identified match, makes private agent-to-agent comparison the strongest route from identified overlap to confirmed mutual consent, and makes making an introduction early, without confirmed consent, likely to be declined and regress toward no overlap, while introductions with mutual consent persist.
- **Prior (`D`):** D starts with most mass on the unsurfaced-overlap state, reflecting the claim that most people who should know each other have not met and that discovery usually depends on luck.
- **Key tradeoff:** Scanning broadly and making introductions quickly to capture opportunities versus doing private agent-to-agent consent checks and withholding the intro unless both sides would say yes, protecting scarce attention and trust.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Overlap unsurfaced | Two people who may benefit from knowing each other have not been matched, or their goals do not actually overlap. |
| 1 | Overlap identified, consent unconfirmed | A promising overlap in goals, work, or interests has been spotted, but whether both sides would say yes is not yet known. |
| 2 | Mutual consent confirmed | Both people's agents have confirmed that each side would welcome the introduction, so the intro can be made. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | No overlap or decline | Goals and context do not overlap meaningfully, or one side declines the connection. |
| 1 | One-sided or uncertain signal | A promising overlap appears but only one side's interest is known or consent is still unclear. |
| 2 | Mutual yes | Both agents privately confirm that their people want to know each other and would welcome the intro. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Scan for overlaps | Run the standing background job that looks across work context and networks for people and opportunities worth knowing. |
| 1 | Compare privately agent-to-agent | Have my agent talk to yours first and privately compare what each person wants and cares about. |
| 2 | Make the introduction | Bring the intro to both people once both sides would say yes, and learn from the outcome. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `personal_context_profile` | `information` | What a person is working on, what they care about, and who they have been trying to reach, supplied by their personal agent. |
| `consent_signal` | `trust` | Private agent-to-agent signal of whether each side wants the connection and would say yes to an introduction. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `introduction_decision` | `option` | Three-level decision signal (scan for overlaps, compare privately agent-to-agent, make the introduction) shared with the other person's agent and downstream scheduling tools. |
| `consent_outcome` | `outcome` | Record of whether both sides said yes and how the introduction was received, used to learn from every yes and no. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Agent-to-agent introductions produce more accepted, high-quality connections per unit of attention than feeds or cold outreach, with mutual consent confirmed before either person is contacted.
- **Failure signal:** Introductions arrive without mutual consent and feel like noisy outreach, decline rates stay high, or agents cannot surface overlaps beyond existing networks.
- **Observable metrics:**
  - share of proposed introductions accepted by both sides
  - number of successful introductions per person per period
  - decline rate and attention cost per introduction
  - diversity of matches beyond existing contacts

## Assumptions and limits

- This is a coarse 3x3x3 illustrative categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of the thesis.
- The model assumes both people have agents that know enough context and can speak privately; adoption, privacy, and data-sharing constraints are not modeled.
- Trust and community values such as invite-only launches and strong community norms are folded into observation probabilities rather than modeled as separate hidden states.
- Matrix entries are hand-set illustrative priors, not measured introduction or consent rates.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M12/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
