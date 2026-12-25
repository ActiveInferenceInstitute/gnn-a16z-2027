<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M07 — Every team operates like engineering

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
| Code | `M07` |
| Number | 7 |
| GNN model name | Goal-to-Experiment Business Loop |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | The Company That Learns |
| Title | Every team operates like engineering |
| Contributors | Seema Amble |
| Contributor team | Apps |
| Source heading | Seema Amble, Apps: Every team operates like engineering |
| Source | [source anchor](https://www.a16z.news/i/229501557/seema-amble-apps-every-team-operates-like-engineering) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 7 (M07) — Goal-to-Experiment Business Loop: six-panel evidence figure](../../manuscript/figures/models/M07.png)

**Model 7 (M07) — Goal-to-Experiment Business Loop.** Six-panel evidence figure for the Big Idea “Every team operates like engineering” (Seema Amble; The Company That Learns), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M07/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Off-target and uncalibrated; s1 = Promising candidate under live test; s2 = Validated outcome; o0 = Prediction-reality gap; o1 = Promising but unconfirmed signal; o2 = Validated goal progress; u0 = Simulate candidates; u1 = Run small live pilot; u2 = Scale validated move. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M07.png) · [vector PDF](../../manuscript/figures/models_pdf/M07.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M07/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M07/simulation.json`. Numbers (M07.1)–(M07.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M07

These equations instantiate the shared family definitions for **M07: Goal-to-Experiment Business Loop** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Off-target and uncalibrated`; `s_1 = Promising candidate under live test`; `s_2 = Validated outcome`; `o_0 = Prediction-reality gap`; `o_1 = Promising but unconfirmed signal`; `o_2 = Validated goal progress`; `u_0 = Simulate candidates`; `u_1 = Run small live pilot`; `u_2 = Scale validated move`

**M07.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Simulate candidates`, `Run small live pilot`, and `Scale validated move`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.365465, 0.532594, 0.101942)
\qquad \text{(M07.1)}
$$

**M07.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.62, 0.24, 0.14)
\qquad \text{(M07.2)}
$$

**M07.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.2, -0.1, 2.4)
\qquad \text{(M07.3)}
$$

**M07.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M07.4)}
$$

**M07.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.42, 0.34, 0.24)
\qquad \text{(M07.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Promising but unconfirmed signal” (index 1, C = -0.100); the prior is `D = (0.6200, 0.2400, 0.1400)` and the posterior after that observation is `q0 = (0.3655, 0.5326, 0.1019)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.719. Values are copied from [`evidence/worked_examples/M07.json`](../../evidence/worked_examples/M07.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Simulate candidates | (0.248, 0.507, 0.245) | (0.292, 0.418, 0.290) | +0.011 | +0.281 | +0.292 | 0.420 | 0.0922 | yes (max \|Δ\| = 2.28e-07) |
| **u1 — Run small live pilot** (selected) | (0.276, 0.383, 0.341) | (0.296, 0.364, 0.340) | +0.130 | +0.318 | +0.448 | 0.340 | 0.9013 | yes (max \|Δ\| = 2.00e-07) |
| u2 — Scale validated move | (0.380, 0.359, 0.261) | (0.367, 0.349, 0.284) | -0.160 | +0.321 | +0.162 | 0.240 | 0.0065 | yes (max \|Δ\| = 1.01e-07) |

Highest policy probability at t = 0: u1 — Run small live pilot, `q(π=u1) = 0.9013`, with EU = +0.130, IG = +0.318, and neg-EFE = +0.448 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Run small live pilot (matches highest-probability action: yes). Max |Δneg-EFE| = 1.14e-07; max |Δq(π)| = 2.28e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Run small live pilot”) and observation `o0` (“Prediction-reality gap”), the predicted next state is `p1 = (0.2764, 0.3828, 0.3408)`, the unnormalized update is `(0.2100, 0.0689, 0.0170)`, and the posterior is `q1 = (0.7096, 0.2328, 0.0576)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7096, 0.2328, 0.0576)`, with maximum absolute error 7.17e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The experiment-orchestrating agent must infer whether the business goal is still off-target and uncalibrated (s[0]), has a promising candidate under live test (s[1]), or has a validated outcome (s[2]), but it observes only noisy experiment evidence: a prediction-reality gap (o[0]), a promising unconfirmed signal (o[1]), or validated goal progress (o[2]). Simulated and live results can diverge, so the true validation state is uncertain.

### Epistemic value

All three actions produce noisy evidence that can sharpen the belief, but in these matrices scaling u[2] has the widest predicted-state spread and is the information-gain-maximal action on most of the belief simplex (164 of 231 grid beliefs; mean IG 0.311 vs 0.286 for simulation u[0] and 0.302 for pilot u[1]). At pure s[0], pilot u[1] has marginally higher IG than simulation u[0] (0.24 vs 0.22), so the early simulation choice is pragmatic rather than an information-maximizing probe; IG is a modest secondary term.

### Pragmatic value

C = (-2.2, -0.1, 2.4) prefers validated goal progress o[2] to a promising unconfirmed signal o[1] and a prediction-reality gap o[0]. Simulation u[0] has the highest expected utility from uncalibrated s[0] (-0.19 vs -0.67 for pilot and -0.88 for scaling), live pilot u[1] from promising s[1] (+0.66), and scaling u[2] from validated s[2] (+0.47), while premature scaling or live testing from s[0] is costly.

### Policy reading

Design intent: at prior D the policy puts about 0.86 probability on simulation u[0], shifts to live pilot u[1] once s[1] is credible, and shifts to scaling u[2] once s[2] is credible; drift out of s[2] (0.36 to s[1], 0.18 to s[0]) returns the loop to earlier actions when evidence regresses. Observed seed-0 rollout: the first observation shifts belief toward s[1], so the trace opens with u[1] rather than u[0] and exercises all three actions (counts [4,5,3], maximum single-action share 0.42). Across seeds 0-4 every rollout passes the recorded criteria with maximum share between 0.42 and 0.58 and all three actions used in every seed; the horizon-1 policy selects the sharp argmax, so switching tracks belief changes rather than action sampling.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Simulate candidates = 4; u1 Run small live pilot = 5; u2 Scale validated move = 3 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.981 |
| Max single-action share | 0.417 |
| Preference gain | +0.753 |
| Mean chosen expected utility (EU) | 0.226 |
| Mean chosen information gain (IG) | 0.286 |
| Mean chosen neg-EFE | 0.513 |
| Policy entropy (normalized mean) | 0.320 |
| Belief entropy, initial → final | 0.852 → 0.563 (reduction +0.290) |
| EFE recomputation max abs error | 1.86e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.417 ≤ 0.8); preference-gain check met (PG +0.753 > 0); EFE-consistency check met (max |Δneg-EFE| 1.86e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.583 (met) | 0.417 (met) |
| Normalized action entropy | 0.618 | 0.981 |
| Preference gain (raw nats) | +1.189 | +0.753 |
| Mean chosen EU (raw nats) | 0.812 | 0.226 |
| Mean chosen IG | 0.232 | 0.286 |

Per-model analysis: [`evidence/active_inference/M07.json`](../../evidence/active_inference/M07.json). Recomputed from `evidence/models/M07/extracted.json`, `evidence/models/M07/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.808–0.981 (mean 0.903); preference gain +0.511–+1.694 (mean +0.963); max action share 0.417–0.583 (mean 0.517).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 4 / 5 / 3 | 3 | 0.981 | +0.753 | 0.417 | met |
| 1 | 2 / 7 / 3 | 3 | 0.873 | +1.311 | 0.583 | met |
| 2 | 3 / 7 / 2 | 3 | 0.873 | +0.511 | 0.583 | met |
| 3 | 4 / 5 / 3 | 3 | 0.981 | +0.544 | 0.417 | met |
| 4 | 1 / 7 / 4 | 3 | 0.808 | +1.694 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Simulate candidates | u1 — Run small live pilot | u2 — Scale validated move |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 70 (30.3%) | 117 (50.6%) | 44 (19.0%) |
| Best-IG grid points | 24 | 43 | 164 |
| Observed seed-0 action counts | 4 | 5 | 3 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.930); grid-optimal actions: u0 (Simulate candidates), u1 (Run small live pilot), u2 (Scale validated move); observed seed-0 actions: u0 (Simulate candidates), u1 (Run small live pilot), u2 (Scale validated move); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.264 | 0.164 | -0.101 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.714 | 0.527 | -0.186 |
| Preference range `max C - min C` (raw nats) | 4.500 | 4.600 | +0.100 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Companies will reorganize work so agents take a messy business goal and run the change-measure-decide loop that coding agents already demonstrate across marketing, onboarding, pricing, claims, and other measurable teams, and a system connecting a business goal to experiments, live rollouts, and a decision record will be needed.

### Request or prediction

Seema Amble predicts that every team will increasingly operate like engineering as agents act across a team's tools to pursue measurable goals, and points builders to the missing system that connects a business goal to simulations, live rollouts, and a record of which decisions worked.

### Source excerpt

> A system needs to exist that connects a business goal to experiments, live rollouts, and a record of which decisions worked.

Source: [Seema Amble, Apps: Every team operates like engineering](https://www.a16z.news/i/229501557/seema-amble-apps-every-team-operates-like-engineering) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Coding agents established the template: an agent makes a change, runs it, measures the result, and uses that result to decide what to try next.
2. Agents act across the tools a team uses and observe how a decision turned out, while falling model costs unlock simulations at scale.
3. An agent given a measurable goal tests campaigns or options against simulated buyers, then runs the most promising ones with a small live audience.
4. The gap between predicted and actual outcomes shapes where the next dollar goes, while environments calibrated against real outcomes keep the loop honest.
5. Because pilots that once took months can be tried far more often, the contribution expects teams to try roughly 1000x more ideas.

### Bottleneck

Turning a business goal into an operational loop requires places for agents to experiment, environments kept calibrated against real outcomes, control over which experiments reach customers, and an audit trail of what the agent tried and why; the approach starts where outcomes are measurable and enough history exists to build a believable simulation.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An experiment-orchestrating agent, or the business experiment system guiding it, that pursues a measurable business goal and chooses how to spend the next unit of effort.
- **Preference (`C`):** C = (-2.2, -0.1, 2.4) favors validated progress toward the business goal: o[2] (validated goal progress) is most preferred, o[1] (promising but unconfirmed signal) is intermediate, and o[0] (prediction-reality gap) is least preferred.
- **Dynamics (`B`):** Simulation u[0] is the strongest search move from off-target s[0] toward promising s[1] (0.64 from s[0]) and can narrow a candidate from s[1] toward s[2] (0.32), while disturbing a validated s[2] (0.36 to s[0], 0.38 to s[1]). A small live pilot u[1] is weak from uncalibrated s[0] (0.52 stays s[0]) but is the strongest validation move from s[1] to s[2] (0.52) and disturbs s[2] (0.44 to s[1]). Scaling u[2] is premature from s[0] (0.64 stays s[0]) and s[1] (0.24 to s[0], 0.40 to s[1], 0.36 to s[2]), and is strongest at maintaining validated s[2] (0.46) while buyer drift and calibration gaps still return it toward s[1] (0.36) or s[0] (0.18).
- **Prior (`D`):** D = (0.62, 0.24, 0.14) places most mass on the off-target and uncalibrated state s[0] because a new business goal begins with untested hypotheses and simulations that are not yet trusted, while retaining meaningful uncertainty over s[1] and s[2].
- **Key tradeoff:** Spending cheap simulated iterations to search broadly, versus paying for live pilots that validate a candidate, versus avoiding premature scaling or unnecessary re-testing once an outcome is validated; drift out of s[2] keeps the experiment loop alive instead of locking into one action.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Off-target and uncalibrated | The agent's hypotheses are unvalidated and the simulation may diverge from real buyer or customer outcomes. |
| 1 | Promising candidate under live test | A candidate move has emerged from simulation and is being tested with a small live audience while predicted and actual results remain uncertain. |
| 2 | Validated outcome | A decision has been shown to move the business goal under calibrated real-world measurement and is ready to scale. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Prediction-reality gap | Measured results miss the goal and simulation predictions diverge from what actually happened. |
| 1 | Promising but unconfirmed signal | Simulation or a small live pilot shows partial lift toward the goal without enough evidence to commit. |
| 2 | Validated goal progress | A live, calibrated measurement shows the move closes the gap to the stated business goal. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Simulate candidates | Run many cheap experiments against simulated buyers or calibrated environments to search the option space before live exposure. |
| 1 | Run small live pilot | Test the most promising candidate with a limited live audience and compare predicted with actual outcomes. |
| 2 | Scale validated move | Roll the proven decision out to customers and record what was tried and why. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `business_goal_signal` | `outcome` | Measured progress toward the business goal, such as qualified leads, onboarding time, or churn, that the agent treats as an observation. |
| `simulation_calibration_signal` | `evidence` | Evidence on how closely simulated or predicted experiment results match live outcomes, used to judge whether a candidate is validated. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `experiment_allocation_decision` | `option` | Three-level signal (simulate, small live pilot, scale) describing how the agent will spend the next unit of experiment budget. |
| `experiment_audit_record` | `evidence` | Record of what the agent tried, which experiment reached customers, and why, usable downstream for auditing and learning. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Agents given a measurable business goal try many more experiments per unit budget, calibrate predictions against live outcomes, and reach the goal faster with a usable decision audit trail.
- **Failure signal:** Simulations stay uncalibrated, live rollouts miss the target or expose customers to failed experiments, or organizations cannot connect goals to experiments and records of what was tried.
- **Observable metrics:**
  - number of experiments tried per unit budget
  - gap between predicted and realized experiment outcomes
  - measured progress toward the stated business goal
  - share of live rollouts preceded by a recorded decision rationale

## Assumptions and limits

- This is a coarse 3x3x3 illustrative categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of the thesis.
- The essay's preconditions (measurable outcomes, enough history for a believable simulation, and more options than anyone has time to try) are assumed rather than modeled.
- In this v3 remediation, A, B, C, D, and E are hand-set illustrative priors designed for this loop, not fitted parameters; the model collapses diverse business functions and experiment types into three hidden states, three observation classes, and three actions.
- The recorded robustness checks cover seeds 0-4 at horizon 12 under a sharp gamma=16 horizon-1 policy; they do not establish stability under longer horizons, other policies, or real experiment noise.
- Scaling u[2] is information-gain-maximal over much of the belief simplex in these matrices, but early selection of simulation u[0] is driven by expected utility rather than by u[0] being the most informative probe.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M07/extracted.json`](../../evidence/models/M07/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M07/simulation.json`](../../evidence/models/M07/simulation.json)
- Model evidence summary: [`evidence/models/M07/summary.json`](../../evidence/models/M07/summary.json)
- Active-inference analysis: [`evidence/active_inference/M07.json`](../../evidence/active_inference/M07.json)
- Worked two-step example: [`evidence/worked_examples/M07.json`](../../evidence/worked_examples/M07.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
