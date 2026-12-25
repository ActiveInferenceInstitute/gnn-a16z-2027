<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M12 — Agents close the gap between people who should know each other

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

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

## Figure

![Model 12 (M12) — Mutual-Consent Introduction Agent](../../manuscript/figures/models/M12.png)

[Figure file](../../manuscript/figures/models/M12.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The introduction agent must infer whether an overlap is still unsurfaced (s[0]), has been identified while consent remains unconfirmed (s[1]), or has confirmed mutual consent (s[2]), observing only noisy signals: no overlap or decline (o[0]), a one-sided or uncertain signal (o[1]), or a mutual yes (o[2]). A promising overlap in context does not show whether the other person would actually welcome an introduction.

### Epistemic value

Scanning and private agent-to-agent comparison produce observations that separate true mutual interest from a one-sided or uncertain signal. Information gain IG(u)=I(S';O) rewards private comparisons that resolve consent uncertainty and discourages premature introductions that generate only decline evidence.

### Pragmatic value

C prefers a mutual yes o[2] over a one-sided signal o[1] and no overlap or decline o[0]. Scanning u[0] moves unsurfaced s[0] to identified overlap s[1], private comparison u[1] moves s[1] to confirmed mutual consent s[2], and making the introduction u[2] maintains s[2] while early introductions regress.

### Policy reading

A reader should expect the agent to scan while belief is concentrated on unsurfaced overlap s[0], switch to private agent-to-agent comparison once an overlap is identified in s[1], and make the introduction only once mutual consent s[2] is credible, returning to comparison if consent becomes uncertain again. Premature introductions or scanning at every step would indicate the agent is not conditioning on inferred consent.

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
- **Preference (`C`):** C = (-2.3, 0.1, 2.3) favors mutual consent: o[2] (mutual yes) is most preferred, o[1] (one-sided or uncertain signal) is intermediate, and o[0] (no overlap or decline) is least preferred.
- **Dynamics (`B`):** B makes broad scanning u[0] the strongest route from unsurfaced overlap s[0] to an identified match s[1] (0.58) and keeps s[1] under review (0.60), though it erodes confirmed consent s[2]. Private agent-to-agent comparison u[1] is modest from s[0] (0.40 to s[1]) but is the strongest route from identified overlap s[1] to confirmed mutual consent s[2] (0.62), while disturbing s[2]. Making the introduction u[2] early from s[0] or s[1] risks decline and regresses (0.40 from s[1] to s[0]), but strongly maintains mutual consent s[2] (0.87).
- **Prior (`D`):** D = (0.66, 0.22, 0.12) starts with most mass on the unsurfaced-overlap state s[0], reflecting the claim that most people who should know each other have not met and that discovery usually depends on luck, while retaining uncertainty over identified overlap and consent.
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
- In this v2 Active Inference refinement, A, B, C, D, and E were redesigned so scanning, private comparison, and introduction-making have state-contingent suitability; the matrix entries remain hand-set illustrative priors, not measured introduction or consent rates.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 3 of 3 |
| Action counts (u0 / u1 / u2) | 3 / 3 / 6 |
| Normalized action entropy | 0.946 |
| Max single-action share | 0.500 |
| Preference gain | +1.115 |
| Mean chosen expected utility (EU) | 0.578 |
| Mean chosen information gain (IG) | 0.328 |
| Policy entropy (normalized mean) | 0.269 |
| Belief entropy, initial → final | 0.233 → 0.814 (reduction -0.581) |
| EFE recomputation max abs error | 2.54e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 3 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M12.json`](../../evidence/active_inference/M12.json). Recomputed from `evidence/models/M12/extracted.json`, `evidence/models/M12/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M12/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M12/simulation.json`
- Model evidence summary: `evidence/models/M12/summary.json`
- Active-inference analysis: `evidence/active_inference/M12.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
