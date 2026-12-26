<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M07 — Every team operates like engineering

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

**Model 7 (M07) — Goal-to-Experiment Business Loop.** Six-panel evidence figure for the Big Idea “Every team operates like engineering” (Seema Amble; The Company That Learns), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M07/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 3 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (4 action slices u0–u3; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_validation_state(3: off_target_uncalibrated/promising_live_test/validated_outcome) × s_calibration_and_option_space(4: miscalibrated_familiar/miscalibrated_unexplored/calibrated_familiar/calibrated_unexplored); o0–o11 = joint observations over o_goal_progress(3: prediction_reality_gap/promising_unconfirmed_lift/validated_goal_progress) × o_calibration_signal(2: sim_live_divergence/calibrated_prediction) × o_experiment_breadth(2: few_options_tried/broad_option_exploration); u0 = Simulate candidates; u1 = Calibrate environment with live audit; u2 = Run small live pilot; u3 = Scale validated move with audit record. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M07.png) · [vector PDF](../../manuscript/figures/models_pdf/M07.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M07/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M07/simulation.json`. Numbers (M07.1)–(M07.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M07

These equations instantiate the shared family definitions for **M07: Goal-to-Experiment Business Loop** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_validation_state (Validation state, 3 levels)`; `s_calibration_and_option_space (Calibration and option space, 4 levels)`; `o_goal_progress (Goal progress readout, 3 levels)`; `o_calibration_signal (Calibration signal, 2 levels)`; `o_experiment_breadth (Experiment breadth signal, 2 levels)`; `u_0 = Simulate candidates`; `u_1 = Calibrate environment with live audit`; `u_2 = Run small live pilot`; `u_3 = Scale validated move with audit record`

**M07.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 4 actions are `Simulate candidates`, `Calibrate environment with live audit`, `Run small live pilot`, and `Scale validated move with audit record`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.4112, 0.06337, 0.07408, \ldots, 0.008464, 0.0007712) \;[12 entries]
\qquad \text{(M07.1)}
$$

**M07.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.2028, 0.1044, 0.114, \ldots, 0.04039, 0.02081) \;[12 entries]
\qquad \text{(M07.2)}
$$

**M07.3 Expected utility.**

The log-preference vector $C$ ranks the 12 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{11} q_u(o)\,C[o], \qquad C = (-2.35, -2.03, -1.85, -1.53, -0.5, -0.18, -2.77556e-17, 0.32, 2.1, 2.42, 2.6, 2.92)
\qquad \text{(M07.3)}
$$

**M07.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{11} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M07.4)}
$$

**M07.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{3} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.3, 0.12, 0.26, 0.32)
\qquad \text{(M07.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o4` — “promising_unconfirmed_lift × sim_live_divergence × few_options_tried” (index 4, C = -0.500); the prior is `D = (0.2028, 0.1044, 0.1140, 0.0588, 0.1478, 0.0762, 0.0832, 0.0428, 0.0718, 0.0370, 0.0404, 0.0208)` and the posterior after that observation is `q0 = (0.4112, 0.0634, 0.0741, 0.0082, 0.2784, 0.0287, 0.0329, 0.0018, 0.0806, 0.0116, 0.0085, 0.0008)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.171. Values are copied from [`evidence/worked_examples/M07.json`](../../evidence/worked_examples/M07.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Simulate candidates | (0.040, 0.121, 0.019, 0.058, 0.091, 0.280, 0.044, 0.134, 0.036, 0.109, 0.017, 0.051) | (0.062, 0.105, 0.033, 0.072, 0.084, 0.157, 0.052, 0.127, 0.059, 0.105, 0.044, 0.100) | +0.222 | +0.439 | +0.661 | 0.300 | 0.1025 | yes (max \|Δ\| = 3.94e-07) |
| **u1 — Calibrate environment with live audit** (selected) | (0.046, 0.019, 0.169, 0.069, 0.064, 0.026, 0.232, 0.092, 0.044, 0.018, 0.159, 0.063) | (0.063, 0.034, 0.099, 0.068, 0.082, 0.048, 0.151, 0.114, 0.064, 0.035, 0.142, 0.101) | +0.367 | +0.446 | +0.813 | 0.120 | 0.4652 | yes (max \|Δ\| = 1.24e-07) |
| u2 — Run small live pilot | (0.107, 0.067, 0.115, 0.071, 0.101, 0.062, 0.106, 0.064, 0.096, 0.057, 0.098, 0.057) | (0.095, 0.059, 0.072, 0.059, 0.114, 0.078, 0.103, 0.093, 0.088, 0.057, 0.099, 0.084) | +0.217 | +0.542 | +0.759 | 0.260 | 0.4298 | yes (max \|Δ\| = 2.94e-07) |
| u3 — Scale validated move with audit record | (0.209, 0.096, 0.120, 0.054, 0.124, 0.055, 0.068, 0.029, 0.111, 0.049, 0.059, 0.025) | (0.141, 0.072, 0.071, 0.048, 0.152, 0.085, 0.091, 0.067, 0.097, 0.052, 0.073, 0.051) | -0.086 | +0.510 | +0.424 | 0.320 | 0.0025 | yes (max \|Δ\| = 1.93e-07) |

Highest policy probability at t = 0: u1 — Calibrate environment with live audit, `q(π=u1) = 0.4652`, with EU = +0.367, IG = +0.446, and neg-EFE = +0.813 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Calibrate environment with live audit (matches highest-probability action: yes). Max |Δneg-EFE| = 1.93e-07; max |Δq(π)| = 3.94e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Calibrate environment with live audit”) and observation `o0` (“prediction_reality_gap × sim_live_divergence × few_options_tried”), the predicted next state is `p1 = (0.0457, 0.0190, 0.1692, 0.0694, 0.0637, 0.0256, 0.2316, 0.0922, 0.0444, 0.0177, 0.1591, 0.0625)`, the unnormalized update is `(0.0181, 0.0020, 0.0176, 0.0014, 0.0107, 0.0008, 0.0067, 0.0003, 0.0034, 0.0003, 0.0019, 0.0001)`, and the posterior is `q1 = (0.2865, 0.0322, 0.2781, 0.0221, 0.1686, 0.0123, 0.1054, 0.0040, 0.0540, 0.0054, 0.0295, 0.0019)`. PyMDP's committed `simulation.beliefs[1]` is `(0.2865, 0.0322, 0.2781, 0.0221, 0.1686, 0.0123, 0.1054, 0.0040, 0.0540, 0.0054, 0.0295, 0.0019)`, with maximum absolute error 7.61e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The orchestrating agent cannot see validation state, simulation calibration, or explored option space directly: simulations emit promising signals 0.40 at uncalibrated states, small live pilots emit promising signals 0.68 with validated progress only 0.08, and calibrated environments still vary. Joint belief spans 12 combinations of s_validation_state and s_calibration_and_option_space.

### Epistemic value

Simulation explores option space, live audits test calibration against real outcomes, and small live pilots test whether promising signals validate; goal-progress, calibration, and breadth modalities provide complementary evidence about what is actually known. Exact IG/EU values are generated in evidence, not hard-coded here.

### Pragmatic value

C_goal_progress=(-2.10,-0.25,2.35), C_calibration_signal=(-0.15,0.35), and C_experiment_breadth=(-0.10,0.22) sum across modalities; validated goal progress from a calibrated environment is strongly preferred. Exact decompositions are generated in evidence.

### Policy reading

Contingent policy should simulate candidates when off-target to broaden option space, calibrate environments with live audits to reduce prediction-reality gaps, run small live pilots on promising candidates, and scale validated moves with an audit record; over-simulation and re-piloting validated moves waste customer exposure. Exact seed traces and metrics belong to generated evidence.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 17 variables, 20 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Simulate candidates = 1; u1 Calibrate environment with live audit = 4; u2 Run small live pilot = 7; u3 Scale validated move with audit record = 0 |
| Distinct actions (of 4, descriptive) | 3 |
| Normalized action entropy | 0.640 |
| Max single-action share | 0.583 |
| Preference gain | +0.536 |
| Mean chosen expected utility (EU) | 0.814 |
| Mean chosen information gain (IG) | 0.405 |
| Mean chosen neg-EFE | 1.219 |
| Policy entropy (normalized mean) | 0.665 |
| Belief entropy, initial → final | 0.666 → 0.685 (reduction -0.019) |
| EFE recomputation max abs error | 3.20e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.536 > 0); EFE-consistency check met (max |Δneg-EFE| 3.20e-07 ≤ 0.01); distinct-actions descriptive = 3/4 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 4) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.583 (met) | 0.583 (met) |
| Normalized action entropy | 0.618 | 0.640 |
| Preference gain (raw nats) | +1.189 | +0.536 |
| Mean chosen EU (raw nats) | 0.812 | 0.814 |
| Mean chosen IG | 0.232 | 0.405 |

Per-model analysis: [`evidence/active_inference/M07.json`](../../evidence/active_inference/M07.json). Recomputed from `evidence/models/M07/extracted.json`, `evidence/models/M07/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.200); normalized action entropy 0.490–0.640 (mean 0.520); preference gain +0.536–+1.913 (mean +1.066); max action share 0.583–0.583 (mean 0.583).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 1 / 4 / 7 / 0 | 3 | 0.640 | +0.536 | 0.583 | met |
| 1 | 0 / 5 / 7 / 0 | 2 | 0.490 | +1.298 | 0.583 | met |
| 2 | 0 / 5 / 7 / 0 | 2 | 0.490 | +0.732 | 0.583 | met |
| 3 | 0 / 7 / 5 / 0 | 2 | 0.490 | +0.853 | 0.583 | met |
| 4 | 0 / 7 / 5 / 0 | 2 | 0.490 | +1.913 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Simulate candidates | u1 — Calibrate environment with live audit | u2 — Run small live pilot | u3 — Scale validated move with audit record |
| --- | ---: | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 9 (3.9%) | 140 (60.6%) | 82 (35.5%) | 0 (0.0%) |
| Best-IG grid points | 14 | 0 | 40 | 177 |
| Observed seed-0 action counts | 1 | 4 | 7 | 0 |

`n_optimal_actions = 3/4` (normalized simplex action entropy 0.575); grid-optimal actions: u0 (Simulate candidates), u1 (Calibrate environment with live audit), u2 (Run small live pilot); observed seed-0 actions: u0 (Simulate candidates), u1 (Calibrate environment with live audit), u2 (Run small live pilot); unused in seed 0: u3 (Scale validated move with audit record); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 3 of 4 actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.264 | 0.102 | -0.162 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.714 | 0.600 | -0.113 |
| Preference range `max C - min C` (raw nats) | 4.500 | 5.270 | +0.770 |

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

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** An experiment-orchestrating agent, or the business experiment system guiding it, that pursues a measurable business goal and chooses how to spend the next unit of effort.
- **Preference (`C`, modality log-preferences):** Joint preference sums modality log-preferences so a joint outcome is preferred according to the sum of its modality outcomes: C_goal_progress=(-2.1, -0.25, 2.35) ranks 0:prediction_reality_gap < 1:promising_unconfirmed_lift < 2:validated_goal_progress; C_calibration_signal=(-0.15, 0.35) ranks 0:sim_live_divergence < 1:calibrated_prediction; C_experiment_breadth=(-0.1, 0.22) ranks 0:few_options_tried < 1:broad_option_exploration. Contrasts across modalities encode the stakes of the situation.
- **Dynamics (`B`, factor transitions):** Simulation searches the option space from off-target states, live audits keep simulated environments calibrated, small live pilots validate promising candidates under customer exposure limits, and scaling a validated move records the decision while calibration drift pulls it back toward testing or simulation. B_validation_state over ['off_target_uncalibrated', 'promising_live_test', 'validated_outcome']: u0 Simulate candidates: off_target_uncalibrated->(0.28, 0.60, 0.12), promising_live_test->(0.20, 0.50, 0.30), validated_outcome->(0.14, 0.44, 0.42); u1 Calibrate environment with live audit: off_target_uncalibrated->(0.46, 0.40, 0.14), promising_live_test->(0.12, 0.48, 0.40), validated_outcome->(0.06, 0.26, 0.68); u2 Run small live pilot: off_target_uncalibrated->(0.58, 0.32, 0.10), promising_live_test->(0.08, 0.32, 0.60), validated_outcome->(0.10, 0.44, 0.46); u3 Scale validated move with audit record: off_target_uncalibrated->(0.72, 0.20, 0.08), promising_live_test->(0.20, 0.40, 0.40), validated_outcome->(0.10, 0.28, 0.62) B_calibration_and_option_space over ['miscalibrated_familiar', 'miscalibrated_unexplored', 'calibrated_familiar', 'calibrated_unexplored']: u0 Simulate candidates: miscalibrated_familiar->(0.19, 0.55, 0.07, 0.19), miscalibrated_unexplored->(0.10, 0.64, 0.04, 0.22), calibrated_familiar->(0.06, 0.18, 0.20, 0.56), calibrated_unexplored->(0.03, 0.21, 0.11, 0.65); u1 Calibrate environment with live audit: miscalibrated_familiar->(0.19, 0.05, 0.59, 0.17), miscalibrated_unexplored->(0.05, 0.19, 0.15, 0.61), calibrated_familiar->(0.04, 0.01, 0.74, 0.21), calibrated_unexplored->(0.01, 0.04, 0.19, 0.76); u2 Run small live pilot: miscalibrated_familiar->(0.37, 0.17, 0.31, 0.15), miscalibrated_unexplored->(0.10, 0.44, 0.08, 0.38), calibrated_familiar->(0.10, 0.04, 0.58, 0.28), calibrated_unexplored->(0.03, 0.11, 0.15, 0.71); u3 Scale validated move with audit record: miscalibrated_familiar->(0.55, 0.17, 0.21, 0.07), miscalibrated_unexplored->(0.12, 0.60, 0.04, 0.24), calibrated_familiar->(0.09, 0.03, 0.67, 0.21), calibrated_unexplored->(0.02, 0.10, 0.14, 0.74)
- **Prior (`D`, factor priors):** The joint prior is the product of independent factor priors (renormalized if needed): D_validation_state=(0.48, 0.35, 0.17) over 0=off_target_uncalibrated, 1=promising_live_test, 2=validated_outcome; D_calibration_and_option_space=(0.4224, 0.2176, 0.2376, 0.1224) over 0=miscalibrated_familiar, 1=miscalibrated_unexplored, 2=calibrated_familiar, 3=calibrated_unexplored, representing the situation's starting point before any observations.
- **Habit (`E`, action prior):** E=(0.3, 0.12, 0.26, 0.32) is a non-uniform habit prior over actions u0=Simulate candidates, u1=Calibrate environment with live audit, u2=Run small live pilot, u3=Scale validated move with audit record. Habit tilts toward simulation and scaling, reflecting an agent that prefers cheap search and confident rollout over slow calibration and small live audits.
- **Key tradeoff:** Cheap simulated search and broader option exploration versus costly live pilots and customer exposure, plus calibrating environments against real outcomes and scaling only validated decisions with an audit record.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_validation_state` | Validation state | 3 | off_target_uncalibrated / promising_live_test / validated_outcome | Whether the business goal is off-target, has a promising candidate under live test, or has a validated outcome. |
| 1 | `s_calibration_and_option_space` | Calibration and option space | 4 | miscalibrated_familiar / miscalibrated_unexplored / calibrated_familiar / calibrated_unexplored | Combined simulation-calibration quality and explored option-space breadth. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_goal_progress` | Goal progress readout | 3 | prediction_reality_gap / promising_unconfirmed_lift / validated_goal_progress | Noisy experiment readout where simulations and small pilots look promising. |
| 1 | `o_calibration_signal` | Calibration signal | 2 | sim_live_divergence / calibrated_prediction | Whether predicted experiment outcomes match live results. |
| 2 | `o_experiment_breadth` | Experiment breadth signal | 2 | few_options_tried / broad_option_exploration | Whether the loop is exploring many options rather than a narrow familiar set. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Simulated-buyer environment | `instrument` | Simulations and environments must be calibrated against real outcomes to be believable. | State factor s_calibration_and_option_space and A_calibration_signal. |
| Prediction-reality gap feedback | `feedback` | The gap between predicted and actual outcomes shapes where the next dollar goes. | Observation modality o_goal_progress prediction_reality_gap level and action u1 Calibrate environment. |
| Small live audience pilot | `action_lever` | Promising candidates are tested with a small live audience before scaling. | Action u2 Run small live pilot and B_validation_state transitions. |
| Unpitched winning move | `state_mechanism` | The winning move can be something nobody would have pitched, such as cutting the biggest channel entirely. | State factor s_calibration_and_option_space and action u0 Simulate candidates. |
| Customer exposure control | `constraint` | Systems must manage which experiments reach customers and keep exposure limited. | Risk in B_validation_state under u2/u3 and high preference for validated goal progress. |
| Decision audit trail | `institution` | The system records what the agent tried and why so decisions can be audited and learned from. | Action u3 Scale validated move with audit record and observation/action semantics. |
| Measurable-goal precondition | `threshold` | The approach starts where outcomes can be scored and enough history exists to build a believable simulation. | Prior D over validation state and goal-progress observation modality. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Simulate candidates | Run many cheap experiments against simulated buyers or calibrated environments. |
| 1 | Calibrate environment with live audit | Compare simulated predictions with live outcomes and keep environments calibrated. |
| 2 | Run small live pilot | Expose the most promising candidate to a small live audience and compare prediction with reality. |
| 3 | Scale validated move with audit record | Roll the proven move out to customers and record what was tried and why. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Seema Amble's every-team-like-engineering thesis: agents take messy measurable business goals (for example 20% more qualified leads on the same budget) and run the change-run-measure-decide loop across tools, using cheap simulations at scale, small live audiences for promising candidates, and calibration against real outcomes; the gap between predicted and actual results shapes the next dollar, and needed infrastructure connects goals to experiments, live rollouts, customer exposure control, and an audit record of what was tried and why. It models an experiment-orchestrating agent choosing simulation, small live pilot, or scaling; it abstracts away specific team functions, budget constraints, and organizational adoption. In v6 the model is a factored categorical POMDP with state factors s_validation_state (3 levels: off_target_uncalibrated, promising_live_test, validated_outcome), s_calibration_and_option_space (4 levels: miscalibrated_familiar, miscalibrated_unexplored, calibrated_familiar, calibrated_unexplored), observation modalities o_goal_progress (3 levels), o_calibration_signal (2 levels), o_experiment_breadth (2 levels), and actions u0=Simulate candidates, u1=Calibrate environment with live audit, u2=Run small live pilot, u3=Scale validated move with audit record.

### Modeling choices

- The decision maker is an experiment-orchestrating agent or experiment system spending the next unit of effort toward a measurable business goal.
- Two state factors separate validation state (3) and a combined calibration/option-space base (4: miscalibrated/calibrated simulations crossed with familiar/unexplored options), giving 12 joint states while keeping calibration and option breadth visible.
- Three modalities separate goal-progress readout (3), calibration signal (2), and experiment breadth (2) for 12 joint observations so optimistic simulated lift can be separated from calibrated validation.
- Four actions distinguish simulation, live-audit calibration, small live pilots, and scaling with an audit record because the essay connects goals to simulations, calibrated environments, live rollouts, and decision records.
- C strongly values validated progress over promising signals and gaps, D starts mixed across hypotheses and candidates, and E tilts toward simulation/scaling; the factored lens exposes calibration and exploration dynamics omitted by a single ladder.

### Parameter rationale

- Observation confusions are authored illustrative priors: o_goal_progress maps state (0, 0) to (0.52, 0.41, 0.07) and state (2, 3) to (0.07, 0.22, 0.71); o_calibration_signal maps state (0, 0) to (0.88, 0.12) and state (2, 3) to (0.13, 0.87); o_experiment_breadth maps state (0, 0) to (0.86, 0.14) and state (2, 3) to (0.20, 0.80). These A matrices define 3 conditionally independent modalities across 2 factors and are hand-set, never fitted or estimated numbers.
- Transition mechanisms are hand-authored: B_validation_state action 0 sends level0->(0.28, 0.60, 0.12) and level2->(0.14, 0.44, 0.42), action 1 sends level0->(0.46, 0.40, 0.14) and level2->(0.06, 0.26, 0.68); B_calibration_and_option_space action 0 sends level0->(0.19, 0.55, 0.07, 0.19) and level3->(0.03, 0.21, 0.11, 0.65), action 1 sends level0->(0.19, 0.05, 0.59, 0.17) and level3->(0.01, 0.04, 0.19, 0.76). Each controlled B tensor uses action slices with rows next state and columns previous state and is an illustrative prior, not estimated data.
- Preference stakes use C_goal_progress=(-2.1, -0.25, 2.35) C_calibration_signal=(-0.15, 0.35) C_experiment_breadth=(-0.1, 0.22); D_validation_state=(0.48, 0.35, 0.17) D_calibration_and_option_space=(0.4224, 0.2176, 0.2376, 0.1224); E=(0.3, 0.12, 0.26, 0.32). These are authored illustrative log-preferences, priors, and habits, not fitted numbers.
- The factored model has 2 state factors (12 joint states), 3 observation modalities (12 joint observations), 4 actions, and horizon 12; the 3x3x3 flat lens is intentionally replaced to expose cross-factor mechanisms, while still being an illustrative coarse model, not an empirical forecast.

### Empirical anchors

- Gap between simulated and realized experiment outcomes on held-out live tests, calibrating the A o1 ambiguity and simulation mechanism.
- Number of experiments tried per unit budget and decision latency from goal to rollout, testing the essay's claim that agent loops expand experimentation.
- Measured progress toward the business goal against a pre-experiment baseline and control audience, anchoring validated progress.
- Share of live experiments preceded by a recorded rationale and calibration-monitoring review, measuring audit and environment-calibration practices.

### Rival explanations

- Human experimentation teams using standard A/B testing and analytics may achieve the same loop without agent orchestration, with the agent mainly lowering execution cost.
- Simulations may remain too miscalibrated for business decisions, making live pilots the only trustworthy evidence and invalidating cheap simulation search.
- Organizational decision rights and incentives, rather than better experimentation tooling, may limit whether teams try more ideas or act on measured gaps.

### Policy reading

The model implies spending cheap effort on broad simulation when the goal is off-target, calibrating environments against live outcomes, moving promising candidates into small live pilots, and scaling only validated moves with a recorded rationale. It breaks down when simulations are badly miscalibrated, when live tests cannot isolate causal effects, or when customer or regulatory exposure limits safe experimentation.

### Revision conditions

- If calibration studies show simulated buyer tests poorly predict live outcomes, lower simulation informativeness and strengthen the live-pilot requirement.
- If large live pilots rather than small pilots drive most validated learning, revise the B transition for u1 and the distinction between s1 and s2.
- If audit trails materially improve later decisions beyond the calibration mechanism, add a memory-like state or revise C to value record-keeping.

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

- This is a coarse illustrative factored categorical POMDP (schema 2.0, 12 joint states, 12 joint observations, 4 actions), not a 3x3x3 model, an empirical forecast, or a test of the thesis.
- All observation likelihoods, transition probabilities, preferences, priors, habits, and horizon values are hand-set illustrative priors chosen to encode the essay's qualitative mechanisms; they are not fitted or estimated from field data.
- State factors and observation modalities are conditionally independent given the action and joint state by construction (product A and B), which simplifies real-world correlations and omits detailed institutional, financial, and technical constraints.
- Simulation behavior (distinct actions, preference gain, and seed traces) diagnoses the authored matrices under a horizon-1 PyMDP policy with gamma=16 and is not evidence of real-world efficacy; exact traces and metrics belong to generated evidence.
- Custom elements describe domain mechanisms narratively and map them to factors, modalities, actions, or parameters; they are not extra latent variables in the numerical model.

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
