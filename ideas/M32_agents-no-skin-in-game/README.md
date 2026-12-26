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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.632452, 0.338046, 0.0295022)
\qquad \text{(M32.1)}
$$

**M32.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.63, 0.25, 0.12)
\qquad \text{(M32.2)}
$$

**M32.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.9, 0.6, 2.6)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.58, 0.29, 0.13)
\qquad \text{(M32.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Trusted objection raised” (index 1, C = +0.600); the prior is `D = (0.6300, 0.2500, 0.1200)` and the posterior after that observation is `q0 = (0.6325, 0.3380, 0.0295)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.279. Values are copied from [`evidence/worked_examples/M32.json`](../../evidence/worked_examples/M32.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Ask the agent | (0.659, 0.276, 0.065) | (0.364, 0.513, 0.124) | -0.425 | +0.149 | -0.276 | 0.580 | 8.77e-08 | yes (max \|Δ\| = 1.03e-07) |
| u1 — Consult an accountable counterpart | (0.264, 0.582, 0.154) | (0.238, 0.532, 0.231) | +0.229 | +0.216 | +0.445 | 0.290 | 0.0045 | yes (max \|Δ\| = 1.20e-07) |
| **u2 — Bind a counterpart into the outcome** (selected) | (0.385, 0.268, 0.347) | (0.239, 0.407, 0.354) | +0.473 | +0.360 | +0.833 | 0.130 | 0.9955 | yes (max \|Δ\| = 1.14e-07) |

Highest policy probability at t = 0: u2 — Bind a counterpart into the outcome, `q(π=u2) = 0.9955`, with EU = +0.473, IG = +0.360, and neg-EFE = +0.833 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Bind a counterpart into the outcome (matches highest-probability action: yes). Max |Δneg-EFE| = 1.20e-07; max |Δq(π)| = 5.52e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Bind a counterpart into the outcome”) and observation `o0` (“Stake-free agreement or avoidance”), the predicted next state is `p1 = (0.3848, 0.2681, 0.3471)`, the unnormalized update is `(0.1808, 0.0509, 0.0069)`, and the posterior is `q1 = (0.7575, 0.2134, 0.0291)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7575, 0.2134, 0.0291)`, with maximum absolute error 3.63e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The solo founder cannot directly observe whether an assumption remains unchecked and avoidant (s0), whether a trusted counterpart has engaged a live objection (s1), or whether a shared-consequence commitment is in place (s2). Agent challenges can sound like trusted objections (o1 is emitted 0.49 of the time from s0), shared commitments mostly read as shared decisions but still surface disagreement (o1 0.12, o0 0.02 from s2), and lenient readouts are noisy, so accountability status must be inferred before deciding whether to ask the agent, consult, or bind.

### Epistemic value

Actions have genuinely different information profiles. Over the 231-point grid at gamma 16, policy argmax splits u0 24, u1 80, u2 127; mean IG is 0.281 for u0, 0.275 for u1, 0.324 for u2; IG-maximal counts are u0 94, u1 1, u2 136. At the prior D the policy posterior is (0.000, 0.082, 0.918).

### Pragmatic value

C=(-2.9, 0.6, 2.6) prefers shared decisions with stakes (o2) over trusted objections (o1) and punishes stake-free agreement or avoidance (o0). Consulting (u1) converts unchecked assumptions into challenge (0.56 to s1 from s0) and renews candor from commitment (0.55 s2), binding (u2) converts an engaged challenge into shared commitment (0.72 to s2 from s1), and asking the agent (u0) is pragmatic mainly inside an already shared commitment where it preserves s2 (0.65), while outside s2 it leaves the founder in avoidance or erodes challenge.

### Policy reading

Design intent: consult an accountable counterpart (u1) while the assumption is unchecked or accountability is uncertain, bind the counterpart (u2) once a live challenge is inferred, use the agent (u0) for cheap execution while shared commitment holds, and return to consultation (u1) when commitment needs renewal. All three actions are policy-optimal on regions of the 231-point grid (u1 80, u2 127, u0 24). On seed 0 the realized action sequence is [2,2,0,0,0,2,2,0,0,2], counts u0=5, u1=0, u2=5 (max share 0.500, preference gain +1.179, mean chosen IG 0.342, observation trace 1022201221); switches respond to noisy agreement, objection, and shared-decision readouts rather than a fixed ladder.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 10 steps |
| Action counts (seed 0) | u0 Ask the agent = 5; u1 Consult an accountable counterpart = 0; u2 Bind a counterpart into the outcome = 5 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.631 |
| Max single-action share | 0.500 |
| Preference gain | +1.179 |
| Mean chosen expected utility (EU) | 0.951 |
| Mean chosen information gain (IG) | 0.342 |
| Mean chosen neg-EFE | 1.293 |
| Policy entropy (normalized mean) | 0.190 |
| Belief entropy, initial → final | 0.692 → 0.881 (reduction -0.189) |
| EFE recomputation max abs error | 3.51e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +1.179 > 0); EFE-consistency check met (max |Δneg-EFE| 3.51e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.500 (met) |
| Normalized action entropy | 0.000 | 0.631 |
| Preference gain (raw nats) | +1.374 | +1.179 |
| Mean chosen EU (raw nats) | 1.122 | 0.951 |
| Mean chosen IG | 0.266 | 0.342 |

Per-model analysis: [`evidence/active_inference/M32.json`](../../evidence/active_inference/M32.json). Recomputed from `evidence/models/M32/extracted.json`, `evidence/models/M32/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.200); normalized action entropy 0.455–0.817 (mean 0.626); preference gain +0.929–+2.279 (mean +1.349); max action share 0.500–0.800 (mean 0.620).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 5 / 0 / 5 | 2 | 0.631 | +1.179 | 0.500 | met |
| 1 | 2 / 0 / 8 | 2 | 0.455 | +0.929 | 0.800 | met |
| 2 | 6 / 0 / 4 | 2 | 0.613 | +1.029 | 0.600 | met |
| 3 | 4 / 0 / 6 | 2 | 0.613 | +1.329 | 0.600 | met |
| 4 | 6 / 1 / 3 | 3 | 0.817 | +2.279 | 0.600 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Ask the agent | u1 — Consult an accountable counterpart | u2 — Bind a counterpart into the outcome |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 24 (10.4%) | 80 (34.6%) | 127 (55.0%) |
| Best-IG grid points | 94 | 1 | 136 |
| Observed seed-0 action counts | 5 | 0 | 5 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.848); grid-optimal actions: u0 (Ask the agent), u1 (Consult an accountable counterpart), u2 (Bind a counterpart into the outcome); observed seed-0 actions: u0 (Ask the agent), u2 (Bind a counterpart into the outcome); unused in seed 0: u1 (Consult an accountable counterpart); grid-optimal actions never observed (unexercised key actions): u1 (Consult an accountable counterpart); observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is policy-optimal on part of the belief simplex but unexercised at seed 0, while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.286 | 0.214 | -0.072 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.776 | 0.700 | -0.075 |
| Preference range `max C - min C` (raw nats) | 4.800 | 5.500 | +0.700 |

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
- **Preference (`C`):** C=(-2.9, 0.6, 2.6) ranks a shared decision with stakes (o2) far above a trusted objection (o1) and heavily penalizes stake-free agreement or avoidance (o0): o0 < o1 < o2. The large negative o0 term reflects the essay's warning that an untested assumption can become a working product in a weekend.
- **Dynamics (`B`):** B is not a single escalation ladder. Asking the agent (u0) preserves shared commitment from s2 (0.65 staying s2, 0.27 to s1, 0.08 to s0), stays unchecked from s0 (0.75, with 0.22 slipping to challenge when an agent catches a real technical flaw), and erodes an accountable challenge from s1 (0.54 back to s0, 0.38 s1, 0.08 s2). Consulting an accountable counterpart (u1) moves s0 to challenge (0.56 to s1, 0.09 to s2), deepens s1 (0.64 s1, 0.24 s2), and renews candor from s2 (0.39 to s1, 0.55 staying s2, 0.06 s0). Binding a counterpart (u2) stalls from s0 (0.58 s0), converts an engaged challenge into shared commitment from s1 (0.72 to s2, 0.24 s1), and erodes shared commitment under repeated binding from s2 (0.55 to s1, 0.30 s2, 0.15 s0).
- **Prior (`D`):** D=(0.63, 0.25, 0.12) starts mostly on the unchecked-assumption state with meaningful uncertainty, reflecting a solo founder whose default is agent execution but who may already have advisory relationships or a rare shared-consequence commitment.
- **Key tradeoff:** Agent-only execution is fast and frictionless but carries no stake: asking the agent (u0) rationalizes unchecked assumptions (s0) and erodes live challenges (s1), yet it is the cheapest way to execute inside an existing shared commitment (s2). Consulting a counterpart (u1) is the main way to surface and renew accountable challenge, while binding (u2) converts a live challenge into shared stakes at the risk of stalling from s0 and eroding shared commitment if repeated from s2. Because agent-style challenges can mimic trusted objections and shared commitments still show disagreement, the founder must infer accountability status rather than rely on the surface tone of advice.
- **Horizon:** 10 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unchecked assumption | An untested belief, avoidance pattern, or self-justified pivot—such as polishing the product to dodge customer calls—is going unchallenged while agents supply execution and stake-free feedback. |
| 1 | Accountable challenge engaged | A trusted human counterpart (an involved investor, close founder peer, or early hire with meaningful equity) has examined the assumption and is actively willing to object, though the founder may still ignore or rationalize the challenge. |
| 2 | Shared-consequence commitment | Founder and counterpart jointly own the checked decision and its outcome, with meaningful equity, shared commitments, and room to disagree locked in so both live with the consequences. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Stake-free agreement or avoidance | Agents validate or challenge without consequence, or the founder avoids the uncomfortable evidence; stake-free agreement and avoidance look productive but carry no shared stake. |
| 1 | Trusted objection raised | A person who shares the consequences questions the assumption or calls out avoidance; agents can imitate the sound of this objection (A[o1\|s0]=0.49), so an o1 readout is not proof of accountability. |
| 2 | Shared decision with stakes | The counterpart shares ownership of the decision and its outcome, and the checked assumption is acted on or revised with real stakes; disagreement can still surface inside this state (A[o1\|s2]=0.12). |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Ask the agent | Delegate technical stress-testing, drafting, or verification to an AI agent; cheap and fast, but it carries no stake. In this model it is the pragmatic execution move inside an already shared commitment (s2), while rationalizing avoidance (s0) and eroding human challenge (s1). |
| 1 | Consult an accountable counterpart | Bring the assumption to someone whose judgment the founder trusts and who will question the answer; surfaces objections from unchecked assumptions, deepens live challenges, and renews candor after commitment. |
| 2 | Bind a counterpart into the outcome | Give a trusted counterpart real stakes and room to disagree through meaningful equity or shared commitments; converts an engaged challenge into shared-consequence commitment, but premature binding without candor stalls and repeated binding erodes commitment. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Emily Bennett's argument that as AI agents absorb coding, outbound, and financial modeling, the cofounder's scarce contribution shifts from complementary skills to independent judgment, accountability, and shared consequences. The source says an agent can challenge a founder's thinking but has no stake in whether it is heard, while a counterpart notices avoidance (such as polishing the product to dodge customer calls), questions a self-justified pivot, and lives with the outcome; it names involved investors, close founder peers, and early hires with meaningful equity and room to disagree as accountability relationships. The model captures that decision situation as a solo founder choosing among asking an agent, consulting an accountable counterpart, and binding shared stakes. It abstracts away legal entity design, the different governance roles of investors versus peers versus employees, counterpart quality and matching, and the content of the decision being checked.

### Modeling choices

- The decision maker is a solo founder because the essay contrasts abundant agent execution with the enduring need for independent human judgment and someone who shares consequences.
- The three hidden states track accountability regime (unchecked assumption, accountable challenge engaged, shared-consequence commitment) rather than task progress, because the essay's core distinction is whether anyone with a stake is checking the founder's reasoning.
- The three observations (stake-free agreement/avoidance, trusted objection, shared decision with stakes) reflect the essay's warning that agent challenges can sound like objections, so surface feedback does not reveal whether the challenger has skin in the game.
- The three actions (ask the agent, consult a counterpart, bind shared stakes) mirror the essay's concrete menu: cheap AI execution/feedback, trusted human judgment, and equity or shared commitments with room to disagree.
- C ranks shared decisions above trusted objections above stake-free agreement/avoidance to represent the essay's claim that skin in the game and follow-through matter more than frictionless validation; D starts mostly unchecked because agent-first solo building is the baseline; E tilts toward asking the agent because it is always available and habitual.

### Parameter rationale

- The asymmetric likelihood entries are authored illustrative priors: unchecked assumptions emit objection-like agent challenges with probability 0.49 and shared commitments still show disagreement at 0.12, encoding the source's point that tone is a misleading proxy for accountability. These numbers are not fitted or estimated from founder data.
- The transition probabilities are authored illustrative priors: asking the agent preserves shared commitment (0.65 to s2) but rationalizes unchecked states (0.75 s0 with only 0.22 slipping to challenge), consulting surfaces or renews challenge (0.56 s0 to s1; 0.55 s2), and binding converts engaged challenge to shared commitment (0.72 s1 to s2) while over-binding erodes it (0.55 s2 to s1). They encode qualitative side effects, reversals, and state-dependent utility, not measured transition rates.
- C=(-2.9, 0.6, 2.6), D=(0.63, 0.25, 0.12), and E=(0.58, 0.29, 0.13) are authored priors that represent the essay's stakes (avoiding an unchecked weekend-build assumption matters most), its default solo execution starting point, and the habit of asking the always-available agent first; none is an estimated parameter.
- The horizon of 10 and gamma of 16 are modeling conventions for a one-step-horizon categorical POMDP demonstration, chosen to let accountability regimes and recurring failure modes interact; they are not claims about how many weeks a founder decision takes.

### Empirical anchors

- Founder decision logs or CRM/interview records measuring how often a stated assumption is revisited after agent-only feedback versus after a trusted human objection, and whether avoidance behavior (skipped customer calls, delayed pivots) is corrected.
- Equity and governance records for early hires or advisors with meaningful ownership and explicit room to disagree, paired with retention and decision-reversal outcomes.
- Coding-agent, outbound, and financial-model transcripts scored for whether challenges carry follow-up consequences, testing the predicted gap between cheap agent objections and accountable human objections.
- Post-mortems or board/investor review records classifying whether a failed pivot was flagged by a counterpart before a product was built, which could calibrate the unchecked-assumption and challenge states.

### Rival explanations

- A pure information-processing account says agents already provide sufficient technical challenge and the cofounder's value is simply extra bandwidth or complementary taste; this model cannot distinguish accountability effects from skill or attention effects because counterpart quality and task content are abstracted.
- A principal-agent account treats binding equity as the main mechanism and consultation as cheap talk; the model allows consultation to be informative and renewing on its own, so it cannot separate trust-based candor from formal incentive alignment.
- A founder-psychology account attributes avoidance to individual traits rather than the presence of stake-free agents; the fixed state space does not include founder personality or stress, so observational data would be needed to separate these explanations.

### Policy reading

The contingent policy implies that a solo founder should not treat agent feedback as accountability: consult a counterpart when the assumption is unchecked or accountability is uncertain, bind shared stakes once a genuine challenge is engaged, and use agents mainly for cheap execution inside an already shared commitment while returning to consultation to renew candor. For institutional design, it suggests pairing heavy agent use with deliberate human review that carries consequences. These implications assume the 0.49 objection-mimicry and 0.75 rationalization entries are roughly right; they break down if agent challenges are actually as reliable as human ones, if binding equity creates lock-in without candor, or if counterpart quality dominates frequency of consultation.

### Revision conditions

- If systematic founder logs show that agent-only challenges are acted on as often as counterpart objections, the claim that stake-free feedback is ignored or rationalized should be weakened and the A and B entries revised.
- If equity-backed counterparts in practice avoid hard objections because of cap-table or relationship incentives, the binding transition from s1 to s2 and its low erosion rate should be revised downward.
- If direct measures of counterpart judgment quality predict decisions far better than accountability status, the three-state abstraction should be replaced or augmented with a counterpart-quality dimension.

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
- The model compresses varied accountability relationships (cofounder, involved investor, founder peer, early equity-holding hire) into one consult action and one bind action over three latent states, and does not represent the quality of a counterpart's judgment or the content of the decision.
- Matrix entries are illustrative priors encoding the essay's qualitative reasoning; they are not estimates fitted to founder or startup outcome data. The asymmetric likelihood (A[o1|s0]=0.49 false objection noise; A[o1|s2]=0.12 residual disagreement) is an illustrative modeling choice.
- Asking the agent (u0) is not a universal dummy foil: it preserves shared commitment in s2 and is used on the seed-0 rollout and in 24 of 231 grid beliefs, but its domain role is cheap execution inside existing accountability rather than a substitute for skin in the game; shared-consequence commitment is modeled as fragile under repeated binding.
- Results are checked on seeds 0-4 at horizon 10 and gamma 16; the seed-0 trajectory is one illustrative draw, not a unique optimum. Exact t=0 policy and t=1 belief-update values are generated from the committed matrices in evidence/worked_examples/M32.json and the manuscript table.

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
