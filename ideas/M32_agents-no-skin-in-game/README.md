<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M32 — Your agents don’t have skin in the game

> **Generated file (v6 catalog).** This page is generated from [`section.yaml`](section.yaml),
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml), and committed
> evidence under [`evidence/`](../../evidence/) by `scripts/build_repo.py`, including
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

**Model 32 (M32) — Accountable-Cofounder Escalation.** Six-panel evidence figure for the Big Idea “Your agents don’t have skin in the game” (Emily Bennett; The New Founder Class), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M32/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_accountability(3: Unchecked assumption/Accountable challenge/Shared commitment) × s_candor(2: Guarded/avoidant/Candid/room to disagree); o0–o5 = joint observations over o_feedback(3: Stake-free agreement/avoidance/Trusted objection raised/Shared decision with stakes) × o_stake(2: Stake invisible/agent-only/Real stake visible); u0 = Ask the agent; u1 = Consult an accountable counterpart; u2 = Bind shared stakes. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M32.png) · [vector PDF](../../manuscript/figures/models_pdf/M32.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M32/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M32/simulation.json`. Numbers (M32.1)–(M32.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M32

These equations instantiate the shared family definitions for **M32: Accountable-Cofounder Escalation** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_accountability (Accountability regime, 3 levels)`; `s_candor (Candor and room to disagree, 2 levels)`; `o_feedback (Feedback signal type, 3 levels)`; `o_stake (Stake visibility, 2 levels)`; `u_0 = Ask the agent`; `u_1 = Consult an accountable counterpart`; `u_2 = Bind shared stakes`

**M32.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Ask the agent`, `Consult an accountable counterpart`, and `Bind shared stakes`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.276846, 0.38367, 0.172522, 0.0926129, 0.0612148, 0.0131342)
\qquad \text{(M32.1)}
$$

**M32.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.4464, 0.1736, 0.18, 0.07, 0.0936, 0.0364)
\qquad \text{(M32.2)}
$$

**M32.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-3.4, -1.6, -0.6, 1.2, 1, 2.8)
\qquad \text{(M32.3)}
$$

**M32.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M32.4)}
$$

**M32.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.58, 0.28, 0.14)
\qquad \text{(M32.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Stake-free agreement/avoidance × Real stake visible” (index 1, C = -1.600); the prior is `D = (0.4464, 0.1736, 0.1800, 0.0700, 0.0936, 0.0364)` and the posterior after that observation is `q0 = (0.2768, 0.3837, 0.1725, 0.0926, 0.0612, 0.0131)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -1.114. Values are copied from [`evidence/worked_examples/M32.json`](../../evidence/worked_examples/M32.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Ask the agent | (0.479, 0.214, 0.158, 0.062, 0.066, 0.021) | (0.390, 0.112, 0.254, 0.137, 0.052, 0.055) | -1.287 | +0.242 | -1.045 | 0.580 | 2.99e-10 | yes (max \|Δ\| = 1.82e-07) |
| **u1 — Consult an accountable counterpart** (selected) | (0.087, 0.174, 0.202, 0.372, 0.065, 0.100) | (0.159, 0.128, 0.183, 0.329, 0.047, 0.155) | +0.021 | +0.342 | +0.363 | 0.280 | 0.8797 | yes (max \|Δ\| = 2.88e-07) |
| u2 — Bind shared stakes | (0.156, 0.248, 0.120, 0.167, 0.138, 0.171) | (0.207, 0.121, 0.182, 0.235, 0.059, 0.196) | -0.117 | +0.400 | +0.282 | 0.140 | 0.1203 | yes (max \|Δ\| = 3.10e-07) |

Highest policy probability at t = 0: u1 — Consult an accountable counterpart, `q(π=u1) = 0.8797`, with EU = +0.021, IG = +0.342, and neg-EFE = +0.363 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Consult an accountable counterpart (matches highest-probability action: yes). Max |Δneg-EFE| = 1.82e-07; max |Δq(π)| = 3.10e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Consult an accountable counterpart”) and observation `o0` (“Stake-free agreement/avoidance × Stake invisible/agent-only”), the predicted next state is `p1 = (0.0872, 0.1736, 0.2018, 0.3724, 0.0645, 0.1004)`, the unnormalized update is `(0.0518, 0.0564, 0.0400, 0.0072, 0.0033, 0.0002)`, and the posterior is `q1 = (0.3265, 0.3552, 0.2517, 0.0450, 0.0205, 0.0010)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3265, 0.3552, 0.2517, 0.0450, 0.0205, 0.0010)`, with maximum absolute error 6.15e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The solo founder observes two noisy modalities: o_feedback (stake-free agreement/avoidance, trusted objection, shared decision) and o_stake (invisible/agent-only vs real stake visible). The hidden factors are s_accountability (Unchecked assumption, Accountable challenge, Shared commitment) and s_candor (Guarded/avoidant, Candid/room to disagree). Because Unchecked states emit objection-like feedback 0.30–0.36 while hiding stake 0.90, and Shared commitment can be guarded (transactional) or candid, the founder must infer both accountability and candor before choosing u0, u1, or u2.

### Epistemic value

Factorized observations make stake visibility informative about whether a challenge carries consequences: A_stake separates visible stake at challenge+candid (0.88) and commitment+candid (0.96) from invisible agent noise (0.90 at unchecked+guarded). Consulting and binding spread predicted joint states across both modalities; at the prior D the one-step policy posterior is u1 consult 0.93, u2 bind 0.07, u0 ask-agent 0.00, because agency alone is almost always better than asking an agent from an unchecked starting belief.

### Pragmatic value

Joint preference sums C_feedback=(-2.4, 0.4, 2.0) and C_stake=(-1.0, 0.8): shared decision with real stake is best (+2.8) and stake-free agreement with invisible stake is worst (-3.4). u1 consult moves Unchecked toward challenge (0.58) and raises candor (0.48); u2 bind converts challenge to commitment (0.72) and keeps candid relationships candid (0.78) but erodes shared commitment under repetition (0.34 stay); u0 ask-agent preserves commitment (0.62) but erodes challenge and candor outside it.

### Policy reading

Design intent: consult an accountable counterpart (u1) while accountability is unchecked or candor is guarded, bind shared stakes (u2) once challenge and candor are credible, use the agent (u0) mainly for cheap execution inside established shared commitment, and return to consultation when commitment erodes. On seed 0 the policy realizes action trace 1112122222 with observation trace 1053511232, counts u0=0, u1=4, u2=6 (max share 0.600, preference gain +0.974, mean chosen IG 0.365). Across seeds 0–4 all five runs pass thresholds; the reading breaks down if agent challenges are acted on like human objections or if binding equity creates lock-in without candor.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 10 steps |
| Action counts (seed 0) | u0 Ask the agent = 0; u1 Consult an accountable counterpart = 4; u2 Bind shared stakes = 6 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.613 |
| Max single-action share | 0.600 |
| Preference gain | +0.974 |
| Mean chosen expected utility (EU) | 0.595 |
| Mean chosen information gain (IG) | 0.365 |
| Mean chosen neg-EFE | 0.960 |
| Policy entropy (normalized mean) | 0.361 |
| Belief entropy, initial → final | 0.823 → 0.863 (reduction -0.040) |
| EFE recomputation max abs error | 2.65e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.600 ≤ 0.8); preference-gain check met (PG +0.974 > 0); EFE-consistency check met (max |Δneg-EFE| 2.65e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +1.374 | +0.974 |
| Mean chosen EU (raw nats) | 1.122 | 0.595 |
| Mean chosen IG | 0.266 | 0.365 |

Per-model analysis: [`evidence/active_inference/M32.json`](../../evidence/active_inference/M32.json). Recomputed from `evidence/models/M32/extracted.json`, `evidence/models/M32/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.613–0.631 (mean 0.616); preference gain +0.974–+3.114 (mean +1.666); max action share 0.500–0.600 (mean 0.580).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 4 / 6 | 2 | 0.613 | +0.974 | 0.600 | met |
| 1 | 0 / 4 / 6 | 2 | 0.613 | +1.134 | 0.600 | met |
| 2 | 0 / 4 / 6 | 2 | 0.613 | +1.414 | 0.600 | met |
| 3 | 0 / 4 / 6 | 2 | 0.613 | +1.694 | 0.600 | met |
| 4 | 0 / 5 / 5 | 2 | 0.631 | +3.114 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Ask the agent | u1 — Consult an accountable counterpart | u2 — Bind shared stakes |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 154 (66.7%) | 77 (33.3%) |
| Best-IG grid points | 10 | 13 | 208 |
| Observed seed-0 action counts | 0 | 4 | 6 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.579); grid-optimal actions: u1 (Consult an accountable counterpart), u2 (Bind shared stakes); observed seed-0 actions: u1 (Consult an accountable counterpart), u2 (Bind shared stakes); unused in seed 0: u0 (Ask the agent); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 2 of 3 actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.286 | 0.157 | -0.129 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.776 | 0.644 | -0.131 |
| Preference range `max C - min C` (raw nats) | 4.800 | 6.200 | +1.400 |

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

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** A solo founder deciding how to pressure-test a consequential assumption or avoidant decision: rely on an AI agent, consult an accountable counterpart, or bind a counterpart into shared consequences.
- **Preference (`C`, modality log-preferences):** C_feedback=(-2.4, 0.4, 2.0) ranks shared decisions o2 above trusted objections o1 and penalizes stake-free agreement/avoidance o0; C_stake=(-1.0, 0.8) penalizes invisible stakes and rewards visible real stakes. Summed across modalities, shared decision plus real stake is best (+2.8) and stake-free agreement with invisible stake is worst (-3.4).
- **Dynamics (`B`, factor transitions):** B_accountability[u, next, prev] (rows next state): u0 ask-agent next rows ((0.82,0.55,0.08),(0.15,0.37,0.30),(0.03,0.08,0.62)); u1 consult ((0.34,0.12,0.06),(0.58,0.62,0.36),(0.08,0.26,0.58)); u2 bind ((0.58,0.04,0.14),(0.28,0.24,0.52),(0.14,0.72,0.34)). B_candor[u]: u0 ((0.85,0.55),(0.15,0.45)); u1 ((0.52,0.18),(0.48,0.82)); u2 ((0.60,0.22),(0.40,0.78)). Asking the agent preserves shared commitment (0.62) but rationalizes unchecked states (0.82) and erodes candor; consulting surfaces challenge from unchecked (0.58) and builds candor (0.48 guarded to candid); binding converts challenge to commitment (0.72) and candid to candid (0.78) but repeated binding erodes commitment (0.52 to challenge) and can make candid relationships guarded (0.22).
- **Prior (`D`, factor priors):** D_accountability=(0.62, 0.25, 0.13) and D_candor=(0.72, 0.28) start mostly unchecked and guarded: a solo founder defaults to agent-only execution with advisory relationships rare and candid accountability rarer still.
- **Habit (`E`, action prior):** E=(0.58, 0.28, 0.14) reflects the founder habit of asking the always-available agent first, consulting trusted people second, and rarely binding shared stakes proactively.
- **Key tradeoff:** Agent-only execution is cheap but stake-free: asking the agent preserves shared commitment once established (0.62) while rationalizing unchecked assumptions (0.82) and eroding human challenge (0.55) and candor. Consulting surfaces and renews objections and candor; binding converts an engaged challenge into shared stakes (0.72) but stalls from unchecked states (0.58) and erodes commitment and candor under repeated binding. Because unchecked assumptions often emit objection-like feedback (0.30–0.36) while hiding real stake (0.90 invisible), the founder must infer accountability regime and candor rather than trust the surface tone of advice.
- **Horizon:** 10 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_accountability` | Accountability regime | 3 | Unchecked assumption / Accountable challenge / Shared commitment | Whether the founder’s consequential assumption is untested and avoidant, examined by a trusted counterpart willing to object, or jointly owned with real shared consequences. |
| 1 | `s_candor` | Candor and room to disagree | 2 | Guarded/avoidant / Candid/room to disagree | Whether the accountability relationship actually carries permission and willingness to voice disagreement, or is guarded and transactional. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_feedback` | Feedback signal type | 3 | Stake-free agreement/avoidance / Trusted objection raised / Shared decision with stakes | The surface form of the readout: stake-free agreement or avoidance, a trusted human objection, or a shared decision with stakes; agents can imitate objections. |
| 1 | `o_stake` | Stake visibility | 2 | Stake invisible/agent-only / Real stake visible | Whether the readout visibly carries a counterpart’s skin in the game, separating agent-only challenges from objections by someone who shares consequences. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Stake-free agent challenge | `observation_signal` | AI agents can produce forceful technical objections without consequences, making unaccountable feedback sound like a trusted objection. | A_feedback emits trusted-objection o1 with probability 0.30 (guarded) or 0.36 (candid) when s_accountability=Unchecked, while A_stake keeps real stake invisible at 0.90/0.58. |
| Avoidance polishing loop | `failure_mode` | Polishing the product to avoid customer calls or rationalizing a pivot keeps the founder locked in unchecked, guarded work. | Initial prior mass D_accountability[0]=0.62 and D_candor[0]=0.72; under u0 ask-agent, B_accountability leaves Unchecked at 0.82 and B_candor leaves Guarded at 0.85. |
| Accountable counterpart | `actor` | An involved investor, close founder peer, or early hire whose judgment the founder trusts and who is willing to say the founder is wrong. | Action u1 consult; B_accountability moves Unchecked to Accountable challenge at 0.58 and B_candor raises candidness from guarded to candid at 0.48. |
| Equity with room to disagree | `incentive` | Meaningful equity paired with explicit permission to object, so the counterpart shares the consequences of the decision. | Action u2 bind; B_accountability converts Accountable challenge to Shared commitment at 0.72, B_candor keeps candid at 0.78, and A_stake increases visible stake to 0.88 on challenge+candid and 0.96 on commitment+candid. |
| Over-binding cap-table churn | `failure_mode` | Repeated binding or cap-table churn turns shared commitment transactional and erodes candor and joint ownership. | B_accountability under u2 from Shared commitment moves to Accountable challenge 0.52 and Unchecked 0.14 with only 0.34 staying shared; B_candor under u2 moves candid to guarded at 0.22. |
| Weekend-build amplification | `threshold` | An untested assumption can become a working product in a weekend, making unchecked avoidance and invisible stake extremely costly. | C_feedback[0]=-2.4 and C_stake[0]=-1.0 make the joint outcome (o_feedback=stake-free, o_stake=invisible) carry -3.4 preference; seed-0 preference gain is +0.974. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Ask the agent | Delegate technical stress-testing or drafting to an AI agent; cheap and always available, but carries no stake and cannot bind someone into shared consequences. |
| 1 | Consult an accountable counterpart | Bring the assumption to an involved investor, founder peer, or early hire whose judgment is trusted and who will question the answer. |
| 2 | Bind shared stakes | Give a trusted counterpart meaningful equity and room to disagree so they live with the outcome alongside the founder. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Emily Bennett’s argument that as AI agents absorb coding, outbound, and financial modeling, the cofounder’s scarce contribution shifts from complementary skills to independent judgment, accountability, and shared consequences. The essay says an agent can challenge a founder’s thinking but has no stake in whether it is heard, while a counterpart notices avoidance such as polishing the product to dodge customer calls, questions a self-justified pivot, and lives with the outcome; it names involved investors, founder peers, and early hires with meaningful equity and room to disagree. The model captures a solo founder choosing among asking an agent, consulting a counterpart, and binding shared stakes over two factors (accountability regime and candor/room to disagree) and two observation modalities (feedback type and stake visibility). It abstracts away legal entity design, differences among investor/peer/employee governance, counterpart quality, and the content of the decision being checked.

### Modeling choices

- The decision maker is a solo founder because the essay contrasts abundant agent execution with the enduring need for independent human judgment and someone who shares consequences.
- Two state factors separate accountability regime (Unchecked assumption, Accountable challenge, Shared commitment) from candor/room to disagree (Guarded/avoidant vs Candid), capturing formal commitment without candor as a distinct joint state.
- Two observation modalities separate feedback signal type (stake-free agreement/avoidance, trusted objection, shared decision) from stake visibility (invisible/agent-only vs real stake visible), so an agent objection can be observed as objection-like yet stake-invisible.
- Three actions (ask the agent, consult an accountable counterpart, bind shared stakes) mirror the essay’s concrete menu of cheap AI feedback, trusted human judgment, and equity or shared commitments.
- C_feedback=(-2.4, 0.4, 2.0) and C_stake=(-1.0, 0.8) reward shared decisions with visible real stakes most and punish stake-free avoidance with invisible stakes; D and E encode a solo, guarded, agent-first start; horizon 10 and gamma 16 are simulation conventions.

### Parameter rationale

- All entries are authored illustrative priors, not fitted or estimated numbers. A_feedback gives Unchecked states 0.30/0.36 objection-like noise and shared decisions only 0.04/0.08, while Shared commitment emits shared decisions 0.44/0.76; A_stake keeps real stake visible at only 0.10 at unchecked+guarded versus 0.88 at challenge+candid and 0.96 at commitment+candid.
- B_accountability encoded side effects and reversals: u0 keeps unchecked 0.82 and erodes challenge 0.55; u1 moves unchecked to challenge 0.58 and renews challenge 0.62; u2 converts challenge to commitment 0.72 but from commitment erodes to challenge 0.52 and stays committed only 0.34. B_candor encodes candor-building under consultation (0.48) and candid retention under binding (0.78), with corrosive effects from agent-only (0.55 candid→guarded) and repeated binding (0.22 candid→guarded).
- C_feedback=(-2.4, 0.4, 2.0), C_stake=(-1.0, 0.8), D_accountability=(0.62, 0.25, 0.13), D_candor=(0.72, 0.28), and E=(0.58, 0.28, 0.14) are authored priors that represent the essay’s stakes, mostly unchecked/guarded starting point, and ask-agent-first habit.
- The horizon of 10 and gamma of 16 are POMDP interface conventions chosen to let accountability, candor, and binding side effects interact; they are not claims about founder decision timelines or measured behavior.

### Empirical anchors

- Founder decision logs or CRM/interview records measuring how often a stated assumption is revisited after agent-only feedback versus after a trusted human objection, and whether avoidance behavior (skipped customer calls, delayed pivots) is corrected.
- Equity and governance records for early hires or advisors with meaningful ownership and explicit room to disagree, paired with retention and decision-reversal outcomes.
- Coding-agent, outbound, and financial-model transcripts scored for whether challenges carry follow-up consequences, testing the gap between cheap agent objections and accountable human objections.
- Board or investor review records and post-mortems classifying whether a bad pivot or unchecked assumption was flagged before a product shipped.

### Rival explanations

- A pure information-processing account says agents already provide sufficient technical challenge and the cofounder’s value is extra bandwidth or complementary taste; this model cannot separate accountability effects from skill or attention effects because counterpart quality and task content are abstracted.
- A principal-agent account treats binding equity as the main mechanism and consultation as cheap talk; the model allows consultation to build candor and renew challenge on its own, so it cannot separate trust-based candor from formal incentive alignment.
- A founder-psychology account attributes avoidance to individual traits rather than stake-free agents; s_candor partly represents relational guard but does not model personality or stress.

### Policy reading

Contingent policies imply that a solo founder should consult an accountable counterpart while assumptions are unchecked or candor is guarded, bind shared stakes once challenge and candor are credible, use agents mainly for cheap execution inside established commitment, and return to consultation when commitment erodes. For institutional design this supports pairing heavy agent use with human review that carries real consequences. Implications break down if agent challenges are as effective as human objections, if binding equity creates lock-in without candor, or if counterpart quality dominates frequency of consultation.

### Revision conditions

- If founder logs show agent-only challenges are acted on as often as counterpart objections, the stake-free feedback assumption in A_feedback and the staking/inertia terms in B_accountability should be revised.
- If equity-backed counterparts avoid hard objections because of cap-table or relationship incentives, the binding conversion 0.72 and candid-retention 0.78 should be lowered and guarded states increased.
- If direct measures of counterpart judgment quality predict decisions far better than accountability or candor, the factor set should add counterpart-quality or replace s_candor.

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

- This is an illustrative factored categorical POMDP (2 state factors, 2 observation modalities, 3 actions, 6 joint states), not an empirical forecast, causal test, or evidence that cofounders outperform solo founders.
- The model compresses varied accountability relationships (cofounder, involved investor, founder peer, early equity hire) into one consult action and one bind action, and does not represent legal entity design, cap-table mechanics, or counterpart judgment quality beyond the candor factor.
- All matrix entries are authored illustrative priors chosen to encode the essay’s qualitative mechanisms and asymmetric confusions; they are not fitted to founder or startup outcome data.
- Asking the agent (u0) is not a universal foil: it preserves shared commitment in s_accountability=Shared commitment and is used across seeds, but its role is cheap execution inside existing accountability rather than a substitute for skin in the game.
- Seeds 0–4 are checked at horizon 10 and gamma 16; seed-0 traces and metrics are one illustrative draw, not a unique optimum; worked t=0/t=1 values are generated from the committed factorized matrices in evidence.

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
