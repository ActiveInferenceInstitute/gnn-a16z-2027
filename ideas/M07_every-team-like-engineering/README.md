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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.420168, 0.485714, 0.0941176)
\qquad \text{(M07.1)}
$$

**M07.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.5, 0.34, 0.16)
\qquad \text{(M07.2)}
$$

**M07.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.1, -0.25, 2.3)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.46, 0.32, 0.22)
\qquad \text{(M07.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Promising but unconfirmed signal” (index 1, C = -0.250); the prior is `D = (0.5000, 0.3400, 0.1600)` and the posterior after that observation is `q0 = (0.4202, 0.4857, 0.0941)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.531. Values are copied from [`evidence/worked_examples/M07.json`](../../evidence/worked_examples/M07.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Simulate candidates | (0.220, 0.553, 0.227) | (0.274, 0.528, 0.198) | -0.251 | +0.175 | -0.076 | 0.460 | 0.0301 | yes (max \|Δ\| = 8.92e-08) |
| **u1 — Run small live pilot** (selected) | (0.300, 0.323, 0.377) | (0.277, 0.445, 0.277) | -0.056 | +0.218 | +0.162 | 0.320 | 0.9445 | yes (max \|Δ\| = 3.25e-08) |
| u2 — Scale validated move | (0.407, 0.295, 0.298) | (0.321, 0.447, 0.233) | -0.250 | +0.209 | -0.041 | 0.220 | 0.0254 | yes (max \|Δ\| = 1.60e-07) |

Highest policy probability at t = 0: u1 — Run small live pilot, `q(π=u1) = 0.9445`, with EU = -0.056, IG = +0.218, and neg-EFE = +0.162 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Run small live pilot (matches highest-probability action: yes). Max |Δneg-EFE| = 1.60e-07; max |Δq(π)| = 6.62e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Run small live pilot”) and observation `o0` (“Prediction-reality gap”), the predicted next state is `p1 = (0.3004, 0.3229, 0.3767)`, the unnormalized update is `(0.1622, 0.0775, 0.0377)`, and the posterior is `q1 = (0.5848, 0.2794, 0.1358)`. PyMDP's committed `simulation.beliefs[1]` is `(0.5848, 0.2794, 0.1358)`, with maximum absolute error 4.81e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The experiment-orchestrating agent must infer whether the business goal is off-target and uncalibrated (s0), has a promising candidate under live test (s1), or has a validated outcome (s2), but it observes only noisy evidence: simulations make s0 emit promising o1 0.40, small live pilots make s1 emit promising o1 0.68 with gap o0 0.24 and only o2 0.08, and s2 still emits o1 0.28 and o0 0.10.

### Epistemic value

Simulation from uncalibrated states generates broad evidence about candidate quality but is not calibrated against live buyers; small live pilots compare predicted with actual outcomes and are informative about whether a promising signal reflects real progress. Exact IG, EU, neg-EFE, and t=0/t=1 worked values are generated from the committed matrices in evidence/worked_examples/M07.json and evidence, not hard-coded here.

### Pragmatic value

C = (-2.10, -0.25, 2.30) prefers validated goal progress o2 to a promising unconfirmed signal o1 and a prediction-reality gap o0. The transition design makes simulation the expected-utility leader from pure s0 with broader option search after the v5 refinement (s1 0.64), small live pilot from promising s1, and scaling from validated s2; exact decompositions are generated in evidence/worked_examples/M07.json and evidence.

### Policy reading

Design intent is at prior D to search with simulation or pilot a promising candidate, shift to a small live pilot once s1 is credible, and scale with a decision record once s2 is credible; drift out of s2 returns the loop to testing or simulation when evidence regresses. The default seed-0 rollout exercises live pilot u1 and scaling u2 rather than simulation u0, while all five seeds 0-4 pass the recorded thresholds; exact traces and metrics are generated in evidence, not hand-coded here.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Simulate candidates = 0; u1 Run small live pilot = 6; u2 Scale validated move = 6 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.631 |
| Max single-action share | 0.500 |
| Preference gain | +0.515 |
| Mean chosen expected utility (EU) | 0.157 |
| Mean chosen information gain (IG) | 0.199 |
| Mean chosen neg-EFE | 0.355 |
| Policy entropy (normalized mean) | 0.383 |
| Belief entropy, initial → final | 0.853 → 0.991 (reduction -0.137) |
| EFE recomputation max abs error | 1.90e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +0.515 > 0); EFE-consistency check met (max |Δneg-EFE| 1.90e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 2 |
| Max single-action share (behavioral criterion) | 0.583 (met) | 0.500 (met) |
| Normalized action entropy | 0.618 | 0.631 |
| Preference gain (raw nats) | +1.189 | +0.515 |
| Mean chosen EU (raw nats) | 0.812 | 0.157 |
| Mean chosen IG | 0.232 | 0.199 |

Per-model analysis: [`evidence/active_inference/M07.json`](../../evidence/active_inference/M07.json). Recomputed from `evidence/models/M07/extracted.json`, `evidence/models/M07/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.400); normalized action entropy 0.512–0.836 (mean 0.673); preference gain +0.515–+1.402 (mean +0.974); max action share 0.500–0.750 (mean 0.600).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 6 / 6 | 2 | 0.631 | +0.515 | 0.500 | met |
| 1 | 0 / 4 / 8 | 2 | 0.579 | +1.248 | 0.667 | met |
| 2 | 1 / 4 / 7 | 3 | 0.808 | +0.881 | 0.583 | met |
| 3 | 1 / 5 / 6 | 3 | 0.836 | +0.823 | 0.500 | met |
| 4 | 0 / 3 / 9 | 2 | 0.512 | +1.402 | 0.750 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Simulate candidates | u1 — Run small live pilot | u2 — Scale validated move |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 31 (13.4%) | 110 (47.6%) | 90 (39.0%) |
| Best-IG grid points | 21 | 69 | 141 |
| Observed seed-0 action counts | 0 | 6 | 6 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.901); grid-optimal actions: u0 (Simulate candidates), u1 (Run small live pilot), u2 (Scale validated move); observed seed-0 actions: u1 (Run small live pilot), u2 (Scale validated move); unused in seed 0: u0 (Simulate candidates); grid-optimal actions never observed (unexercised key actions): u0 (Simulate candidates); observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is policy-optimal on part of the belief simplex but unexercised at seed 0, while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.264 | 0.117 | -0.147 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.714 | 0.513 | -0.201 |
| Preference range `max C - min C` (raw nats) | 4.500 | 4.400 | -0.100 |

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
- **Preference (`C`):** C = (-2.10, -0.25, 2.30) favors validated progress toward the business goal: o2 (validated goal progress) is most preferred, o1 (promising but unconfirmed signal) is mildly negative because it is unconfirmed, and o0 (prediction-reality gap) is least preferred.
- **Dynamics (`B`):** Simulation u0 is the broad search move from off-target s0 (s1 0.64, s0 0.26, s2 0.10 after the v5 refinement), narrows candidates uncalibrated from s1 (s1 0.50, s2 0.30, s0 0.20), and drifts validated momentum from s2 (s1 0.44, s2 0.42, s0 0.14). Small live pilot u1 is weak from uncalibrated s0 (s0 0.60, s1 0.30, s2 0.10), validates from s1 (s2 0.60, s1 0.32, s0 0.08), and exposes customers if repeated at s2 (s1 0.44, s2 0.46, s0 0.10). Scaling u2 is premature from s0 (s0 0.72) and s1 (s2 0.40, s1 0.40, s0 0.20), and holds validated s2 (s2 0.74, s1 0.18, s0 0.08).
- **Prior (`D`):** D = (0.50, 0.34, 0.16) places half the mass on off-target uncalibrated hypotheses, with substantial mass already on a promising candidate under live test and smaller mass on a validated outcome.
- **Key tradeoff:** Spending cheap simulated iterations to search broadly, paying for small live pilots that validate a candidate against real outcomes, and avoiding premature scaling or redundant re-testing once an outcome is validated; calibration drift keeps the loop from locking permanently.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Off-target and uncalibrated | Hypotheses are unvalidated and simulations may diverge from real buyers; cheap simulated promising signals make s0 emit o1 0.40 while true gap o2 is rare (0.06). |
| 1 | Promising candidate under live test | A candidate has emerged from simulation and is tested with a small live audience; small live audiences mostly emit promising signal o1 0.68 with gap o0 0.24 and rare apparent validation o2 0.08. |
| 2 | Validated outcome | A decision has been shown to move the business goal under calibrated measurement and is ready to scale; o2 emits 0.62 with o1 0.28 and o0 0.10. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Prediction-reality gap | Measured results miss the goal and simulation diverges from reality; most likely at s0 (0.54) but still possible at s1 (0.24) and s2 (0.10) under drift. |
| 1 | Promising but unconfirmed signal | Simulation or small live pilot shows partial lift without enough evidence; least diagnostic readout, emitted by s0 0.40, s1 0.68, and s2 0.28. |
| 2 | Validated goal progress | A calibrated live measurement closes the gap to the business goal; strongest at s2 (0.62) and only rarely mimicked by early live success at s1 (0.08). |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Simulate candidates | Run many cheap experiments against simulated buyers or calibrated environments; broadens option search from off-target s0 (s1 0.64 after the v5 refinement), narrows candidates uncalibrated from s1, and drifts validated momentum if overused at s2. |
| 1 | Run small live pilot | Test the most promising candidate with a limited live audience and compare predicted with actual outcomes; costly and noisy from s0, validates from s1 (s2 0.60), and disturbs a validated rollout at s2 (s1 0.44, s2 0.46). |
| 2 | Scale validated move | Roll the proven decision out to customers and record what was tried and why; premature from s0 (s0 0.72), risks budget/customers from s1, and holds validated progress at s2 (s2 0.74, s1 0.18). |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Seema Amble's every-team-like-engineering thesis: agents take messy measurable business goals (for example 20% more qualified leads on the same budget) and run the change-run-measure-decide loop across tools, using cheap simulations at scale, small live audiences for promising candidates, and calibration against real outcomes; the gap between predicted and actual results shapes the next dollar, and needed infrastructure connects goals to experiments, live rollouts, customer exposure control, and an audit record of what was tried and why. It models an experiment-orchestrating agent choosing simulation, small live pilot, or scaling; it abstracts away specific team functions, budget constraints, and organizational adoption.

### Modeling choices

- The decision maker is an experiment-orchestrating agent or experiment system spending the next unit of effort toward a measurable business goal, matching the essay's change-measure-decide loop.
- States are off-target/uncalibrated, promising candidate under live test, and validated outcome, compressing the essay's simulation-to-live-rollout-to-scale pipeline.
- Observations are prediction-reality gap, promising unconfirmed signal, and validated goal progress, with optimism-prone overlaps because simulations and small pilots look promising.
- Actions are simulate candidates, small live pilot, and scale validated move, matching the essay's simulated-buyer tests, limited live audience, and rollout with decision record.
- C strongly values validated progress over promising signals and gaps; D spreads across uncalibrated hypotheses and live candidates; E tilts toward cheap simulation as the low-cost habit.

### Parameter rationale

- A lets s0 emit promising o1 0.40 and s1 emit promising o1 0.68 with only o2 0.08, while s2 emits o2 0.62 with o1 0.28 and o0 0.10; these are authored illustrative priors reflecting optimistic simulation and noisy small live audiences.
- B makes simulation from s0 search more broadly (s1 0.64, s0 0.26, s2 0.10) after our v5 refinement, small live pilot convert s1 to s2 (0.60), and scaling hold s2 (0.74) while re-piloting or over-simulating disturbs validated momentum; all are hand-set illustrative values.
- C=(-2.10,-0.25,2.30), D=(0.50,0.34,0.16), E=(0.46,0.32,0.22), and horizon 12 are illustrative priors encoding goal-gap penalties, mixed initial uncertainty, and cheap-simulation habit; none are fitted numbers.
- The 3x3x3 lens makes the tension between cheap search and calibrated live validation explicit, but it is not an empirical model of marketing lift, churn, or experiment ROI.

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

The model recommends spending effort on simulation when the goal is off-target and candidates are uncalibrated, moving to a small live pilot once a promising candidate emerges under test, and scaling with a recorded decision once progress is validated; it warns that re-piloting validated moves or over-simulating exposes customers and delays progress. This breaks down when simulations are badly miscalibrated, when live tests cannot isolate causal effects, or when customer or regulatory exposure limits safe experimentation.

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

- This is a coarse 3x3x3 illustrative categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of the thesis.
- The essay's preconditions (measurable outcomes, enough history for a believable simulation, and more options than anyone has time to try) are assumed rather than modeled.
- In this v5.0.0 scholarship-enrichment pass A, B, C, D, and E are hand-set illustrative priors designed for this loop, not fitted parameters; the model collapses diverse business functions and experiment types into three states, observations, and actions.
- The recorded robustness checks cover seeds 0-4 at horizon 12 under a sharp gamma=16 horizon-1 policy; they do not establish stability under longer horizons, other policies, or real experiment noise.
- The promising-signal readout o1 is intentionally optimism-prone across stages, and simulation from off-target states now searches more broadly; the default seed-0 rollout uses two actions while all five seeds pass.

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
