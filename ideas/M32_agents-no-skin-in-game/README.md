<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M32 — Your agents don’t have skin in the game

> **Generated file (v3 catalog).** This page is generated from [`section.yaml`](section.yaml),
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml), and committed
> v3 evidence under [`evidence/`](../../evidence/) by `scripts/build_repo.py`, including
> auto-numbered instantiated equations, a worked two-step example, the Active Inference
> reading, and v3 robustness/state-contingency/scale-free diagnostics. Do not edit it by hand:
> edit `section.yaml` (and `model.gnn.md` for GNN matrices), regenerate evidence, then rerun
> the builder.

[Ideas catalog](../README.md) · [Formalisms](../../docs/formalisms.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Robustness](../../docs/robustness_analysis.md) · [State contingency](../../docs/state_contingency_analysis.md) · [Visualization](../../docs/visualization.md) · [Claims and limits](../../docs/claims_and_limits.md)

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

## Figure

![Model 32 (M32) — Accountable-Cofounder Escalation: six-panel evidence figure](../../manuscript/figures/models/M32.png)

**Model 32 (M32) — Accountable-Cofounder Escalation.** Six-panel evidence figure for the Big Idea “Your agents don’t have skin in the game” (Emily Bennett; The New Founder Class), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M32/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Unchecked assumption; s1 = Accountable challenge engaged; s2 = Shared-consequence commitment; o0 = Stake-free agreement or avoidance; o1 = Trusted objection raised; o2 = Shared decision with stakes; u0 = Ask the agent; u1 = Consult an accountable counterpart; u2 = Bind a counterpart into the outcome. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M32.png) · [vector PDF](../../manuscript/figures/models_pdf/M32.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M32/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M32/simulation.json`. Numbers (M32.1)–(M32.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M32

These equations instantiate the shared family definitions for **M32: Accountable-Cofounder Escalation** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Unchecked assumption`; `s_1 = Accountable challenge engaged`; `s_2 = Shared-consequence commitment`; `o_0 = Stake-free agreement or avoidance`; `o_1 = Trusted objection raised`; `o_2 = Shared decision with stakes`; `u_0 = Ask the agent`; `u_1 = Consult an accountable counterpart`; `u_2 = Bind a counterpart into the outcome`

**M32.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Ask the agent`, `Consult an accountable counterpart`, and `Bind a counterpart into the outcome`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.903199, 0.0873929, 0.00940832)
\qquad \text{(M32.1)}
$$

**M32.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.72, 0.19, 0.09)
\qquad \text{(M32.2)}
$$

**M32.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.6, 0.4, 2.2)
\qquad \text{(M32.3)}
$$

**M32.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M32.4)}
$$

**M32.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.55, 0.3, 0.15)
\qquad \text{(M32.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Stake-free agreement or avoidance” (index 0, C = -2.600); the prior is `D = (0.7200, 0.1900, 0.0900)` and the posterior after that observation is `q0 = (0.9032, 0.0874, 0.0094)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.737. Values are copied from [`evidence/worked_examples/M32.json`](../../evidence/worked_examples/M32.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Ask the agent | (0.793, 0.139, 0.069) | (0.510, 0.341, 0.150) | -0.859 | +0.104 | -0.756 | 0.550 | 1.25e-07 | yes (max \|Δ\| = 1.04e-08) |
| **u1 — Consult an accountable counterpart** (selected) | (0.242, 0.518, 0.240) | (0.271, 0.454, 0.275) | +0.082 | +0.193 | +0.276 | 0.300 | 0.9993 | yes (max \|Δ\| = 8.01e-08) |
| u2 — Bind a counterpart into the outcome | (0.543, 0.250, 0.207) | (0.391, 0.370, 0.239) | -0.343 | +0.205 | -0.138 | 0.150 | 6.69e-04 | yes (max \|Δ\| = 1.12e-07) |

Highest policy probability at t = 0: u1 — Consult an accountable counterpart, `q(π=u1) = 0.9993`, with EU = +0.082, IG = +0.193, and neg-EFE = +0.276 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Consult an accountable counterpart (matches highest-probability action: yes). Max |Δneg-EFE| = 1.12e-07; max |Δq(π)| = 1.87e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Consult an accountable counterpart”) and observation `o0` (“Stake-free agreement or avoidance”), the predicted next state is `p1 = (0.2418, 0.5179, 0.2403)`, the unnormalized update is `(0.1451, 0.1139, 0.0120)`, and the posterior is `q1 = (0.5353, 0.4204, 0.0443)`. PyMDP's committed `simulation.beliefs[1]` is `(0.5353, 0.4204, 0.0443)`, with maximum absolute error 1.41e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The solo founder cannot directly observe whether an assumption remains unchecked and avoidant, has been examined by an accountable counterpart willing to object, or has become a shared-consequence commitment; agent agreement and counterpart responses are noisy signals (o0, o1, o2), so accountability status must be inferred before deciding how to pressure-test the decision.

### Epistemic value

Consulting an accountable counterpart (u1) has the highest mean state information gain over the 21x21 belief simplex (mean IG 0.207) and is IG-maximal at pure unchecked and accountable-challenge states and in 103/231 grid beliefs, because its spread transitions keep predicted state mass across states A distinguishes. Binding (u2) is slightly more informative at the skeptical prior D (IG 0.231 vs 0.205) and on 98/231 grid beliefs because it separates stalled, converted, and eroded outcomes, but u1 wins at D on pragmatic EU. Asking the agent (u0) is IG-optimal on 30/231 grid beliefs but never EFE-optimal.

### Pragmatic value

C=(-2.6, 0.4, 2.2) prefers a shared decision with stakes (o2) over a trusted objection (o1) and penalizes stake-free agreement or avoidance (o0). Consulting moves unchecked assumptions into accountable challenge, binding converts challenge into shared-consequence commitment, and consultation sustains commitment when repeated binding would erode it; asking the agent keeps or regresses the founder toward unchecked assumptions.

### Policy reading

When accountability status is uncertain or already jointly owned, the intended move is consulting a counterpart (u1); once a trusted challenge is inferred, the intended move is binding that counterpart into shared consequences (u2), with agent-only prompting (u0) kept as a dominated foil. On seed 0 the realized sequence was [1,2,1,1,1,2,1,2,1,2] (six u1 and four u2, max share 0.600, policy entropy 0.17), and the switches follow noisy observations rather than a preset alternation; u0 was never chosen and is EFE-dominated on the 231-point grid. Seeds 0-4 all keep the largest action share at or below 0.600.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 10 steps |
| Action counts (seed 0) | u0 Ask the agent = 0; u1 Consult an accountable counterpart = 6; u2 Bind a counterpart into the outcome = 4 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.613 |
| Max single-action share | 0.600 |
| Preference gain | +0.657 |
| Mean chosen expected utility (EU) | 0.619 |
| Mean chosen information gain (IG) | 0.196 |
| Mean chosen neg-EFE | 0.815 |
| Policy entropy (normalized mean) | 0.171 |
| Belief entropy, initial → final | 0.318 → 0.733 (reduction -0.415) |
| EFE recomputation max abs error | 2.18e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.600 ≤ 0.8); preference-gain check met (PG +0.657 > 0); EFE-consistency check met (max |Δneg-EFE| 2.18e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.600 (met) |
| Normalized action entropy | 0.000 | 0.613 |
| Preference gain (raw nats) | +1.374 | +0.657 |
| Mean chosen EU (raw nats) | 1.122 | 0.619 |
| Mean chosen IG | 0.266 | 0.196 |

Per-model analysis: [`evidence/active_inference/M32.json`](../../evidence/active_inference/M32.json). Recomputed from `evidence/models/M32/extracted.json`, `evidence/models/M32/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.613–0.631 (mean 0.616); preference gain +0.657–+2.217 (mean +1.413); max action share 0.500–0.600 (mean 0.580).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 6 / 4 | 2 | 0.613 | +0.657 | 0.600 | met |
| 1 | 0 / 5 / 5 | 2 | 0.631 | +1.737 | 0.500 | met |
| 2 | 0 / 4 / 6 | 2 | 0.613 | +1.077 | 0.600 | met |
| 3 | 0 / 4 / 6 | 2 | 0.613 | +1.377 | 0.600 | met |
| 4 | 0 / 6 / 4 | 2 | 0.613 | +2.217 | 0.600 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Ask the agent | u1 — Consult an accountable counterpart | u2 — Bind a counterpart into the outcome |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 153 (66.2%) | 78 (33.8%) |
| Best-IG grid points | 30 | 103 | 98 |
| Observed seed-0 action counts | 0 | 6 | 4 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.582); grid-optimal actions: u1 (Consult an accountable counterpart), u2 (Bind a counterpart into the outcome); observed seed-0 actions: u1 (Consult an accountable counterpart), u2 (Bind a counterpart into the outcome); unused in seed 0: u0 (Ask the agent); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.286 | 0.137 | -0.149 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.776 | 0.671 | -0.105 |
| Preference range `max C - min C` (raw nats) | 4.800 | 4.800 | 0.000 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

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
- **Preference (`C`):** C=(-2.6, 0.4, 2.2) ranks a shared decision with stakes (o2) above a trusted objection (o1) and penalizes stake-free agreement or avoidance (o0): o0 < o1 < o2.
- **Dynamics (`B`):** B makes asking the agent (u0) keep unchecked assumptions at s0 (0.83) and erode challenge or commitment back toward s0 (0.45 and 0.39). Consulting an accountable counterpart (u1) uses spread, probe-like transitions: from s0 it moves 0.53 to challenge with nonzero mass on every state, from s1 it deepens or sustains challenge/commitment (0.41 each), and from s2 it sustains shared commitment (0.61) while renewing challenge (0.36). Binding a counterpart into the outcome (u2) stalls from s0 (0.60 back to s0), converts challenge to shared commitment (0.79 to s2), and repeated binding erodes commitment back to challenge (0.71 to s1).
- **Prior (`D`):** D=(0.72, 0.19, 0.09) places most initial mass on the unchecked-assumption state with meaningful uncertainty, reflecting that execution agents are the default and no accountable counterpart has yet been engaged.
- **Key tradeoff:** Agent-only execution is fast and frictionless but supplies stake-free agreement and never builds accountability; consulting a counterpart yields the highest mean information gain and surfaces objections, while binding converts a real challenge into shared consequences. Repeated binding without renewed consultation erodes commitment back into mere challenge, and asking the agent (u0) is a deliberate EFE-dominated foil (0/231 grid beliefs).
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
| 0 | Ask the agent | Delegate the judgment to an AI agent that can write code, run outbound, model finances, or challenge the founder, but has no stake in whether it is heard; an illustrative dominated foil. |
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
- Matrix entries are illustrative priors that encode the essay's qualitative reasoning and were re-authored in v3 with model-specific A/B dynamics and v2 Active Inference terms; they are not estimates fitted to founder or startup outcome data.
- Asking the agent (u0) is a deliberate illustrative foil: it is never EFE-optimal on the 21x21 belief simplex and is not selected on the seed-0 rollout. The model treats skin in the game as a single escalation dimension and does not represent the quality of a counterpart's judgment or the content of the decision being checked.
- Results are checked on seeds 0-4 at horizon 10 and gamma 16; the seed-0 trajectory shown here is one illustrative draw, not a unique optimum, and shared-consequence commitment is modeled as decaying under repeated binding pressure to reflect the fragility of candid accountability relationships.
- On seed 0 the posterior belief entropy rises from 0.32 to 0.73 (and varies across seeds 0-4) because observations are noisy and the horizon-1 policy maximizes immediate EU+IG without planning to reduce future uncertainty; this is a side effect of the epistemic term and observation noise, not evidence of accumulating learning.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M32/extracted.json`](../../evidence/models/M32/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M32/simulation.json`](../../evidence/models/M32/simulation.json)
- Model evidence summary: [`evidence/models/M32/summary.json`](../../evidence/models/M32/summary.json)
- Active-inference analysis: [`evidence/active_inference/M32.json`](../../evidence/active_inference/M32.json)
- Worked two-step example: [`evidence/worked_examples/M32.json`](../../evidence/worked_examples/M32.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
