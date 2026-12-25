<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M40 — Mechanism design by agents becomes real

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M40` |
| Number | 40 |
| GNN model name | Agentic Marketplace Mechanism |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | Mechanism design by agents becomes real |
| Contributors | Pranav Garimidi |
| Contributor team | Frontier |
| Source heading | Mechanism design by agents becomes real |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--23) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 40 (M40) — Agentic Marketplace Mechanism](../../manuscript/figures/models/M40.png)

[Figure file](../../manuscript/figures/models/M40.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The platform designer cannot directly observe whether the marketplace sits in a legacy or blocked channel s[0], a rich interface without shared offers s[1], or an agent-native mechanism s[2]; it must infer mechanism quality from noisy observations of agent interaction o[0..2].

### Epistemic value

Treating agents as humans (u[0]) and designing agent-native mechanisms (u[2]) produce interaction outcomes that reveal whether agents can transact smoothly, so expected state information gain IG(u)=I(S';O) rewards actions that clarify whether shared offer visibility is actually working before locking in a posture.

### Pragmatic value

C prefers a well-run agent market o[2] over partial fit o[1] over strained interaction o[0]; u[0] opens a partial human-style interface from legacy, u[2] builds shared offer visibility and sustains an agent-native market, and blocking u[1] pushes back toward strain.

### Policy reading

The expected policy alternates between treating agents as humans (u[0]) to open access from legacy context and designing agent-native mechanisms (u[2]) once partial fit is likely; repeated returns to u[0] reflect experimental churn and drift in the mechanism rather than noise for its own sake.

## Idea and request

### Thesis

As consumer agents become trusted to transact on people's behalf, platforms will redesign for agent interaction and set up agents to negotiate with each other, and marketplaces that figure out agentic mechanism design first will win.

### Request or prediction

The contributor predicts that in 2027 platforms will redesign how agents interact with them and with each other, especially in two-sided marketplaces, and argues that platforms should give agents richer interfaces and shared communication like global message boards for offers.

### Source excerpt

> In 2027, I expect platforms to not only start redesigning the ways agents interact with them but also to set up agents to better interact with each other too.

Source: [Mechanism design by agents becomes real](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--23) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Mainstream consumer AI assistants make agents capable and easy enough that people let them make reservations, order items, and book travel.
2. Platforms that treat agents like humans or block them leave an opening for platforms that design for agents instead.
3. Agents manage more context than people and disclose information selectively, so richer agent interfaces and shared offer visibility, such as global message boards, let buyer and seller agents negotiate terms of trade better.
4. Experimentation and research identify which agentic mechanisms work, and the marketplaces that figure out agentic mechanism design first run better markets and win.

### Bottleneck

Discovering the right mechanisms for agents, including richer interfaces for selective disclosure and shared communication such as global offer boards, amid open questions and much experimentation over which platform designs work best.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A two-sided marketplace platform designer choosing whether to treat agents like human users, block them, or build an agent-native mechanism for agent-to-agent interaction.
- **Preference (`C`):** C is a log-preference over observations with the ordering o0 < o1 < o2: o2 (well-run agent market) is preferred to o1 (partial agent fit), which is preferred to o0 (strained agent interaction), so a market where buyer and seller agents negotiate smoothly is the pragmatic target.
- **Dynamics (`B`):** B is state-contingent: treating agents as humans (u[0]) opens a partially rich interface from legacy s[0] toward s[1], preserves partial fit, and erodes an agent-native mechanism; blocking or restricting (u[1]) pushes the market back toward legacy/blocked s[0]; designing an agent-native mechanism (u[2]) from legacy s[0] usually reaches only partial fit s[1], from partial fit adds shared offer visibility toward s[2], and sustains s[2] with experimental churn.
- **Prior (`D`):** D places most mass on the legacy or blocked state, reflecting the essay's observation that platforms have so far treated agents like humans or tried to block them, but it leaves meaningful mass on partial-fit and agent-native states so the designer must infer how much interface work already exists.
- **Key tradeoff:** Experimenting with unfamiliar agent-native interfaces and shared offer boards, whose right design is still an open question, versus preserving familiar human-style flows or blocking agents to avoid risk. The tradeoff is state contingent: human-style treatment is the informative way to discover where agents strain, while native design only pays off once partial fit exists; blocking is dominated because it preserves the legacy state and suppresses the evidence needed to learn. The designer must also infer whether the platform is genuinely agent-native or has slipped back to partial fit.
- **Horizon:** 15 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Legacy or blocked agent channel | Agents are treated like human users or blocked, with thin interfaces and no shared visibility of offers between agents. |
| 1 | Rich interface without shared offers | Agents can use a richer interface and disclose context selectively, but lack shared communication such as a global message board of offers. |
| 2 | Agent-native mechanism | Buyer and seller agents interact through a richer interface with shared offer visibility and negotiate terms of trade with each other. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Strained agent interaction | Agents fail, are blocked, or are forced through human-style flows, producing poor market outcomes. |
| 1 | Partial agent fit | Agents can act and share context but cannot easily see or compare each other's offers to negotiate. |
| 2 | Well-run agent market | Buyer and seller agents negotiate terms smoothly with rich context and visible offers, running a better market. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Treat agents as humans | Keep the existing human-oriented platform interface and make agents interact the same way people do. |
| 1 | Block or restrict agents | Prevent or constrain agents from transacting on the platform. |
| 2 | Design agent-native mechanism | Build a richer interface for agents, support selective disclosure, and add shared communication such as global message boards where agents see offers. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `agent_interface_signal` | `information` | Observation of how rich an interface the platform gives agents for disclosing context selectively when dealing with other agents. |
| `cross_agent_offer_signal` | `coordination` | Observation of whether shared communication exists, such as a global message board where agents can see each other's offers. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `mechanism_design_choice` | `option` | Three-level platform posture (treat as humans, block, agent-native design) that marketplace and agent models can treat as an observation. |
| `offer_board_signal` | `market` | Shared offer and negotiation visibility exposed to buyer and seller agents downstream. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Agent-to-agent negotiation becomes common in two-sided marketplaces, platforms with richer interfaces and shared offer boards run better markets with improved matching and transaction outcomes, and experimentation identifies effective agentic mechanisms.
- **Failure signal:** Platforms continue to treat agents like humans or block them, agents cannot see or compare each other's offers, and market frictions remain unresolved.
- **Observable metrics:**
  - share of marketplace transactions negotiated by agents
  - availability and response latency of shared agent offer boards
  - match rate and transaction volume on agent-native versus legacy interfaces
  - number of platform design experiments and their market outcomes

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP formalizing the decision structure of the essay; it is not an empirical forecast or a test of whether agentic mechanism design succeeds in 2027.
- The model collapses many mechanism design dimensions such as pricing, auctions, reputation, and information disclosure rules into three states and three actions.
- It does not model strategic misbehavior, collusion, or gaming of selective disclosure by agents, nor competition among platforms.
- Matrix entries are explicit illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to marketplace data.
- The v2 refinement adds state-contingent interface opening, churn, and blocking dynamics plus the active_inference reading, so the policy switches between human-style access and agent-native design as beliefs change; the entries remain illustrative priors rather than fitted estimates.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 2 of 3 |
| Action counts (u0 / u1 / u2) | 5 / 0 / 10 |
| Normalized action entropy | 0.579 |
| Max single-action share | 0.667 |
| Preference gain | +1.164 |
| Mean chosen expected utility (EU) | 0.455 |
| Mean chosen information gain (IG) | 0.288 |
| Policy entropy (normalized mean) | 0.375 |
| Belief entropy, initial → final | 0.244 → 0.292 (reduction -0.048) |
| EFE recomputation max abs error | 3.48e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 2 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M40.json`](../../evidence/active_inference/M40.json). Recomputed from `evidence/models/M40/extracted.json`, `evidence/models/M40/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M40/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M40/simulation.json`
- Model evidence summary: `evidence/models/M40/summary.json`
- Active-inference analysis: `evidence/active_inference/M40.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
