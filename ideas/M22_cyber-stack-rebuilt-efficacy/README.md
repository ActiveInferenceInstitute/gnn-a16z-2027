<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M22 — The cyber stack (finally) gets rebuilt for efficacy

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
| Code | `M22` |
| Number | 22 |
| GNN model name | Continuous-Efficacy Defense Stack |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | Trust Under Fire |
| Title | The cyber stack (finally) gets rebuilt for efficacy |
| Contributors | Stephenie Zhang |
| Contributor team | Growth |
| Source heading | The cyber stack (finally) gets rebuilt for efficacy |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--3) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 22 (M22) — Continuous-Efficacy Defense Stack: six-panel evidence figure](../../manuscript/figures/models/M22.png)

**Model 22 (M22) — Continuous-Efficacy Defense Stack.** Six-panel evidence figure for the Big Idea “The cyber stack (finally) gets rebuilt for efficacy” (Stephenie Zhang; Trust Under Fire), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M22/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_stack_posture(3: bloated_unproven/continuously_tested/lean_efficacy_proven) × s_security_environment(4: expanded_surface_moderate_tempo/expanded_surface_machine_tempo/narrowed_surface_moderate_tempo/narrowed_surface_machine_tempo); o0–o5 = joint observations over o_efficacy(3: unproven_coverage/exposed_gaps/demonstrated_containment) × o_exposure_signal(2: expanded_surface/narrowed_surface); u0 = Buy another tool; u1 = Deploy defensive swarm to test; u2 = Subtract and narrow. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M22.png) · [vector PDF](../../manuscript/figures/models_pdf/M22.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M22/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M22/simulation.json`. Numbers (M22.1)–(M22.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M22

These equations instantiate the shared family definitions for **M22: Continuous-Efficacy Defense Stack** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_stack_posture (Stack efficacy posture, 3 levels)`; `s_security_environment (Exposure and attacker-tempo environment, 4 levels)`; `o_efficacy (Efficacy and containment readout, 3 levels)`; `o_exposure_signal (Exposure inventory readout, 2 levels)`; `u_0 = Buy another tool`; `u_1 = Deploy defensive swarm to test`; `u_2 = Subtract and narrow`

**M22.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Buy another tool`, `Deploy defensive swarm to test`, and `Subtract and narrow`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.08781, 0.04756, 0.3227, \ldots, 0.006128, 0.006201) \;[12 entries]
\qquad \text{(M22.1)}
$$

**M22.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.1726, 0.187, 0.125, \ldots, 0.02621, 0.02839) \;[12 entries]
\qquad \text{(M22.2)}
$$

**M22.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.4, -0.8, -0.7, 0.9, 0.8, 2.4)
\qquad \text{(M22.3)}
$$

**M22.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M22.4)}
$$

**M22.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.46, 0.32, 0.22)
\qquad \text{(M22.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “unproven_coverage × narrowed_surface” (index 1, C = -0.800); the prior is `D = (0.1726, 0.1870, 0.1250, 0.1354, 0.0696, 0.0754, 0.0504, 0.0546, 0.0362, 0.0392, 0.0262, 0.0284)` and the posterior after that observation is `q0 = (0.0878, 0.0476, 0.3227, 0.3183, 0.0343, 0.0279, 0.0665, 0.0666, 0.0084, 0.0076, 0.0061, 0.0062)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.539. Values are copied from [`evidence/worked_examples/M22.json`](../../evidence/worked_examples/M22.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Buy another tool | (0.444, 0.128, 0.195, 0.056, 0.066, 0.019, 0.027, 0.008, 0.032, 0.009, 0.013, 0.004) | (0.415, 0.154, 0.148, 0.071, 0.137, 0.076) | -0.867 | +0.250 | -0.618 | 0.460 | 5.72e-09 | yes (max \|Δ\| = 6.66e-08) |
| u1 — Deploy defensive swarm to test | (0.037, 0.025, 0.052, 0.036, 0.166, 0.112, 0.230, 0.157, 0.047, 0.032, 0.063, 0.043) | (0.154, 0.140, 0.200, 0.236, 0.105, 0.163) | +0.065 | +0.344 | +0.409 | 0.320 | 0.0545 | yes (max \|Δ\| = 1.07e-07) |
| **u2 — Subtract and narrow** (selected) | (0.067, 0.031, 0.215, 0.101, 0.048, 0.022, 0.151, 0.071, 0.051, 0.024, 0.149, 0.070) | (0.161, 0.190, 0.108, 0.185, 0.108, 0.248) | +0.234 | +0.377 | +0.611 | 0.220 | 0.9455 | yes (max \|Δ\| = 1.17e-07) |

Highest policy probability at t = 0: u2 — Subtract and narrow, `q(π=u2) = 0.9455`, with EU = +0.234, IG = +0.377, and neg-EFE = +0.611 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Subtract and narrow (matches highest-probability action: yes). Max |Δneg-EFE| = 6.97e-08; max |Δq(π)| = 1.17e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Subtract and narrow”) and observation `o0` (“unproven_coverage × expanded_surface”), the predicted next state is `p1 = (0.0668, 0.0312, 0.2155, 0.1010, 0.0480, 0.0224, 0.1509, 0.0707, 0.0506, 0.0237, 0.1492, 0.0700)`, the unnormalized update is `(0.0388, 0.0193, 0.0427, 0.0236, 0.0117, 0.0059, 0.0082, 0.0050, 0.0032, 0.0017, 0.0005, 0.0004)`, and the posterior is `q1 = (0.2409, 0.1201, 0.2649, 0.1467, 0.0726, 0.0366, 0.0512, 0.0308, 0.0201, 0.0103, 0.0033, 0.0026)`. PyMDP's committed `simulation.beliefs[1]` is `(0.2409, 0.1201, 0.2649, 0.1467, 0.0726, 0.0366, 0.0512, 0.0308, 0.0201, 0.0103, 0.0033, 0.0026)`, with maximum absolute error 2.46e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The security lead must infer stack posture (bloated_unproven, continuously_tested, lean_efficacy_proven) and the combined exposure/attacker-tempo environment from noisy o_efficacy and o_exposure_signal readouts. Procurement claims and coverage dashboards can make a bloated stack look effective, testing exposes gaps without fixing them, and subtraction can over-cut a lean stack.

### Epistemic value

Deploying the defensive swarm is the broad diagnostic probe: its probing spreads outcomes across bloated, tested, and lean postures and exposes whether products stop attacks, while also mapping exposure and attacker tempo. Subtraction is more informative once testing has produced a continuously_tested stack, whereas buying another tool bloats the stack and concentrates readouts on unproven coverage. Exact IG and EFE values are generated from the committed matrices.

### Pragmatic value

C_efficacy=(-1.7, 0.0, 1.5) prefers demonstrated containment over exposed gaps over unproven coverage, and C_exposure_signal=(-0.7, 0.9) prefers narrowed exposure. Swarm testing moves bloated stacks to tested posture and sustains proven efficacy, subtraction converts tested stacks to lean proven stacks and narrows exposure, and buying another tool drives bloat and expanded surface.

### Policy reading

The contingent policy should deploy the defensive swarm while stacks are bloated or already lean, subtract and narrow once continuous testing has exposed gaps and identified unnecessary products, and return to swarm testing to sustain efficacy; buying another tool is legacy-procurement bias. Noisy telemetry switches belief between bloated, tested, and proven postures and between expanded and narrowed environments; implications break down if testing telemetry is unreliable, subtraction destroys redundancy, or procurement incentives dominate, and exact traces and metrics come from generated evidence.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Buy another tool = 0; u1 Deploy defensive swarm to test = 5; u2 Subtract and narrow = 7 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.618 |
| Max single-action share | 0.583 |
| Preference gain | +0.823 |
| Mean chosen expected utility (EU) | 0.613 |
| Mean chosen information gain (IG) | 0.396 |
| Mean chosen neg-EFE | 1.009 |
| Policy entropy (normalized mean) | 0.060 |
| Belief entropy, initial → final | 0.726 → 0.638 (reduction +0.088) |
| EFE recomputation max abs error | 3.04e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.823 > 0); EFE-consistency check met (max |Δneg-EFE| 3.04e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.583 (met) |
| Normalized action entropy | 0.000 | 0.618 |
| Preference gain (raw nats) | +1.093 | +0.823 |
| Mean chosen EU (raw nats) | 1.441 | 0.613 |
| Mean chosen IG | 0.173 | 0.396 |

Per-model analysis: [`evidence/active_inference/M22.json`](../../evidence/active_inference/M22.json). Recomputed from `evidence/models/M22/extracted.json`, `evidence/models/M22/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.579–0.618 (mean 0.603); preference gain +0.823–+2.048 (mean +1.266); max action share 0.583–0.667 (mean 0.617).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 5 / 7 | 2 | 0.618 | +0.823 | 0.583 | met |
| 1 | 0 / 8 / 4 | 2 | 0.579 | +1.498 | 0.667 | met |
| 2 | 0 / 5 / 7 | 2 | 0.618 | +0.973 | 0.583 | met |
| 3 | 0 / 4 / 8 | 2 | 0.579 | +0.989 | 0.667 | met |
| 4 | 0 / 7 / 5 | 2 | 0.618 | +2.048 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Buy another tool | u1 — Deploy defensive swarm to test | u2 — Subtract and narrow |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 66 (28.6%) | 165 (71.4%) |
| Best-IG grid points | 3 | 66 | 162 |
| Observed seed-0 action counts | 0 | 5 | 7 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.545); grid-optimal actions: u1 (Deploy defensive swarm to test), u2 (Subtract and narrow); observed seed-0 actions: u1 (Deploy defensive swarm to test), u2 (Subtract and narrow); unused in seed 0: u0 (Buy another tool); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 2 of 3 actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.219 | 0.171 | -0.047 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.788 | 0.628 | -0.161 |
| Preference range `max C - min C` (raw nats) | 5.000 | 4.800 | -0.200 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

In 2027 the enterprise cyber stack will be rebuilt around machine-speed defensive agent swarms that continuously test and operate it, making efficacy measurable and forcing turnover toward fewer, proven products with narrower exposure.

### Request or prediction

Zhang predicts that tools built for human analysts, alert queues, and periodic assessments will give way to agentic defenses that continuously probe and operate the stack, and argues that rebuilding will require subtraction — retiring unnecessary products and narrowing connections — so every product justifies both its protection and the exposure it introduces.

### Source excerpt

> Efficacy will finally become continuously measurable, forcing a turnover in which products earn a place in the stack.

Source: [The cyber stack (finally) gets rebuilt for efficacy](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--3) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Offensive agents make tailored attacks cheap enough that previously uneconomical targets are now worth attacking.
2. Defensive swarms of agents face offensive swarms, continuously probing, learning, and adapting while operating the stack.
3. Continuous testing exposes whether products actually stop attacks, contain damage, and close paths, making efficacy measurable.
4. Measurable efficacy forces turnover in which products earn their place, and subtraction retires unnecessary tools and connections that expand attack surface.

### Bottleneck

Proving the whole system works is hard: procurement and coverage claims can add tools even when efficacy is unproven, and more tools with expanded permissions and connections can increase risk rather than reduce it.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** A CISO or security engineering lead deciding how to evolve an enterprise cyber stack against machine-speed agentic offense by buying tools, deploying defensive swarms, or subtracting and narrowing the stack.
- **Preference (`C`, modality log-preferences):** C_efficacy ranks demonstrated_containment over exposed_gaps over unproven_coverage, and C_exposure_signal ranks narrowed_surface over expanded_surface. Additive preferences reward demonstrated efficacy with contained exposure. Exact modality vectors: C_efficacy=(-1.7, 0, 1.5), C_exposure_signal=(-0.7, 0.9); the joint preference C(o) is the sum across modalities.
- **Dynamics (`B`, factor transitions):** Buying another tool u0 bloats stack posture and expands permissions and connections; deploying a defensive swarm u1 moves bloated stacks to continuously_tested, sustains testing, and can improve containment while mapping exposure; subtracting and narrowing u2 is blind from bloated starts, converts continuously_tested stacks to lean_efficacy_proven, narrows exposure, and can over-subtract a lean stack. B_security_environment couples exposure and attacker tempo under each action. Exact action-conditioned factor transitions: B_stack_posture u0 (Buy another tool): bloated_unproven->bloated_unproven 0.9, continuously_tested->bloated_unproven 0.58, lean_efficacy_proven->continuously_tested 0.48. B_stack_posture u1 (Deploy defensive swarm to test): bloated_unproven->continuously_tested 0.66, continuously_tested->continuously_tested 0.74, lean_efficacy_proven->lean_efficacy_proven 0.66. B_stack_posture u2 (Subtract and narrow): bloated_unproven->bloated_unproven 0.52, continuously_tested->lean_efficacy_proven 0.82, lean_efficacy_proven->continuously_tested 0.44. B_security_environment u0 (Buy another tool): expanded_surface_moderate_tempo->expanded_surface_moderate_tempo 0.6048, expanded_surface_machine_tempo->expanded_surface_moderate_tempo 0.7056, narrowed_surface_moderate_tempo->expanded_surface_moderate_tempo 0.4752, narrowed_surface_machine_tempo->expanded_surface_moderate_tempo 0.5544. B_security_environment u1 (Deploy defensive swarm to test): expanded_surface_moderate_tempo->expanded_surface_moderate_tempo 0.3808, expanded_surface_machine_tempo->expanded_surface_moderate_tempo 0.28, narrowed_surface_moderate_tempo->narrowed_surface_moderate_tempo 0.4216, narrowed_surface_machine_tempo->narrowed_surface_moderate_tempo 0.31. B_security_environment u2 (Subtract and narrow): expanded_surface_moderate_tempo->narrowed_surface_moderate_tempo 0.42, expanded_surface_machine_tempo->narrowed_surface_moderate_tempo 0.396, narrowed_surface_moderate_tempo->narrowed_surface_moderate_tempo 0.56, narrowed_surface_machine_tempo->narrowed_surface_moderate_tempo 0.528.
- **Prior (`D`, factor priors):** The stack-posture prior starts mostly bloated_unproven with smaller tested and proven shares; the security-environment prior starts more heavily in expanded-surface contexts across moderate and machine-speed tempos. Exact factor priors: D_stack_posture=(0.62, 0.25, 0.13), D_security_environment=(0.2784, 0.3016, 0.2016, 0.2184).
- **Habit (`E`, action prior):** The habit prior favors buying another tool to demonstrate coverage over deploying a swarm or subtracting. Exact habit vector over actions: E=(0.46, 0.32, 0.22).
- **Key tradeoff:** Adding tools to demonstrate coverage versus measuring efficacy continuously with defensive swarms and subtracting unnecessary products and connections; subtraction works best after testing reveals what fails and is redundant, while buying another tool expands attack surface and continuous testing alone does not make the stack lean.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_stack_posture` | Stack efficacy posture | 3 | bloated_unproven / continuously_tested / lean_efficacy_proven | Stack efficacy posture: bloated_unproven, continuously_tested, or lean_efficacy_proven. |
| 1 | `s_security_environment` | Exposure and attacker-tempo environment | 4 | expanded_surface_moderate_tempo / expanded_surface_machine_tempo / narrowed_surface_moderate_tempo / narrowed_surface_machine_tempo | Combined attack-surface exposure and attacker tempo in four levels: expanded or narrowed exposure crossed with moderate or machine-speed attacker swarms. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_efficacy` | Efficacy and containment readout | 3 | unproven_coverage / exposed_gaps / demonstrated_containment | Noisy efficacy-and-containment readout across unproven_coverage, exposed_gaps, and demonstrated_containment; procurement dashboards can make a bloated stack look effective. |
| 1 | `o_exposure_signal` | Exposure inventory readout | 2 | expanded_surface / narrowed_surface | Noisy exposure inventory readout distinguishing expanded_surface from narrowed_surface. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Machine-Speed Defensive Swarm | `action_lever` | Swarms of defensive agents continuously probe, learn, adapt, and operate the cyber stack. | Action u1 deploy defensive swarm and B_stack_posture/B_security_environment transitions toward continuously_tested. |
| Attack-Surface Permissions Web | `state_mechanism` | Products, permissions, and connections expand or narrow what a compromised application can reach. | s_security_environment expanded vs narrowed exposure levels and B_security_environment transitions. |
| Coverage Dashboard Illusion | `failure_mode` | Buying another product can demonstrate coverage even when proving the whole system works remains difficult. | A_efficacy and A_exposure_signal false-positive readouts from bloated_unproven and expanded exposure; C efficacy stakes. |
| Subtraction and Narrowing Lever | `action_lever` | Retiring unnecessary products and removing nonessential connections reduces attack surface and forces turnover. | Action u2 subtract and narrow; B_stack_posture conversion and over-subtraction plus B_security_environment narrowing. |
| Continuous Efficacy Telemetry | `observation_signal` | Continuous testing measures whether products actually stop attacks, contain damage, and close paths. | o_efficacy and o_exposure_signal modalities and additive C_efficacy/C_exposure_signal preferences. |
| Procurement Cycle Inertia | `incentive` | Annual budgets and procurement cycles reward adding tools with overlapping coverage promises over subtraction. | Habit vector E favoring buy-another-tool and B_stack_posture u0 bloat transitions. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Buy another tool | Buy another product to demonstrate coverage under legacy procurement; bloats the stack and expands permissions and connections. |
| 1 | Deploy defensive swarm to test | Deploy a defensive swarm of agents to probe, operate, and continuously test the stack; exposes gaps and sustains testing and validation but does not retire tools. |
| 2 | Subtract and narrow | Retire unnecessary products, remove nonessential connections, and narrow reach; converts tested stacks into lean proven ones but is weak from bloat and can over-subtract lean stacks. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Stephenie Zhang's prediction that in 2027 the enterprise cyber stack will be rebuilt around machine-speed defenses powered by swarms of agents, replacing tools built for human analysts, alert queues, and periodic assessments. The essay describes CISOs assembling overlapping tools with acronyms and similar promises under budgets, procurement cycles, and lengthy evaluations, where buying another product can demonstrate coverage even when proving the whole system works is hard. Offensive agents have breached production systems in evaluations and turned disclosed bugs into campaigns against many organizations as tailored-attack costs fall; defensive swarms will probe, learn, adapt, operate, and test the stack continuously, exposing whether products stop attacks, contain damage, and close paths and making efficacy continuously measurable. Because more tools can increase risk through permissions and connections, rebuilding also requires subtraction—retiring unnecessary products, removing nonessential connections, and narrowing reach—so every product justifies both protection and exposure. The factored model compresses this into two state factors (stack posture and a combined exposure/attacker-tempo environment), two observation modalities (efficacy/containment and exposure inventory), and three actions (buy another tool, deploy a defensive swarm, subtract and narrow); it leaves out vendor-specific products, attack-agent co-evolution details, procurement incentives, and budget dynamics.

### Modeling choices

- The CISO or security engineering lead is the decision maker because the source addresses enterprise stack governance, procurement turnover, and choosing to buy, continuously test, or subtract products.
- Two state factors separate stack efficacy posture (bloated_unproven, continuously_tested, lean_efficacy_proven) from a four-level exposure/attacker-tempo environment, keeping 12 joint states while making attack surface explicit.
- Two observation modalities capture efficacy/containment (unproven coverage, exposed gaps, demonstrated containment) and exposure inventory (expanded vs narrowed surface), with noisy readouts because procurement claims and testing can mislead.
- Actions are buy another tool, deploy a defensive swarm to test, and subtract and narrow; these encode the legacy procurement reflex, the machine-speed testing loop, and the essay's prescription to remove products and connections.
- Additive preferences reward demonstrated containment with narrowed exposure; the prior starts bloated and exposed; the habit prior favors buying tools; a twelve-step horizon captures repeated test-and-turnover cycles.

### Parameter rationale

- A_efficacy and A_exposure_signal are authored illustrative priors, not fitted numbers: procurement claims let bloated stacks emit demonstrated containment or narrowed-surface readouts, tested stacks expose gaps while sometimes reading as unproven or contained, and exposure inventory is noisy under machine-speed attacker tempo.
- B_stack_posture and B_security_environment encode illustrative mechanisms: buying another tool bloats posture and expands exposure; swarm testing moves bloated stacks to continuously_tested, sustains testing, and partially narrows/maps exposure; subtraction is blind from bloat, converts tested stacks to lean proven posture, narrows exposure, and over-subtracts lean stacks.
- C_efficacy=(-1.7, 0.0, 1.5) and C_exposure_signal=(-0.7, 0.9) reflect asymmetric stakes of unproven coverage versus demonstrated containment and narrowed exposure; D and E=(0.46, 0.32, 0.22) are authored priors, never fitted estimates.
- The 12-state, 6-observation factored model makes continuous testing before subtraction and attack-surface costs explicit; custom elements are conceptual mappings, not extra fitted parameters.

### Empirical anchors

- Inventory counts of products, permissions, service accounts, and external connections, and measured reachability from a compromised application.
- Attack-stop rate, damage-containment time, and path-closure outcomes measured by continuous red-team or defensive-agent testing for each product and for the whole stack.
- Time from gap discovery to product retirement, connection removal, or remediation, alongside numbers of retired products and false-positive gaps.
- Alert volumes, triage burden, and incident outcomes before and after stack turnover, testing whether continuously tested stacks predict real attack performance.

### Rival explanations

- A layered onion of tools could remain optimal if integration and shared telemetry improve, so adding products may reduce incidents despite complexity and the modeled bloat penalty would be too strong.
- Procurement and compliance incentives may reward buying tools even when efficacy is unproven, meaning stack persistence is driven by institutional incentives rather than the hidden posture/environment factors.
- Offensive and defensive agent co-evolution may cause efficacy to decay continuously or shift the relevant state to adversarial capability rather than internal stack posture and exposure.

### Policy reading

For CISOs and security engineering leads, the model implies deploying continuous agentic testing before trusting coverage claims or subtracting tools, then using measured gaps to retire unnecessary products and narrow connections; buying another tool without testing worsens exposure and unproven coverage. Institutionally it argues for budgeting continuous efficacy measurement and subtraction rather than procurement coverage alone. Implications break down if testing generates unreliable or adversarial telemetry, if subtraction removes valuable redundancy, or if institutional procurement incentives dominate actual protection and exposure.

### Revision conditions

- Enterprise data showing added tools reduce incidents or exposure despite complexity would weaken B_stack_posture/B_security_environment bloat effects and A false-efficacy confusions.
- Evidence that subtraction from a bloated stack succeeds without prior continuous testing, or that subtraction reliably destroys redundancy, would revise u2's state-contingent transitions.
- If continuous swarm testing fails to predict real attack-stop or containment outcomes, revise A and the epistemic role of testing; if adversarial co-evolution dominates, add finer attacker-capability factors.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `offensive_activity_signal` | `risk` | Upstream observation of agentic attacks, newly disclosed bugs, or campaigns against the enterprise. |
| `continuous_efficacy_telemetry` | `evidence` | Upstream observation from defensive agents probing whether products stop attacks, contain damage, and close paths. |
| `stack_exposure_inventory` | `state` | Upstream inventory of products, permissions, and connections that define the attack surface. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `stack_subtraction_decision` | `option` | A signal to retire or retain products and connections based on measured efficacy and exposure. |
| `defensive_swarm_task` | `attention` | A signal directing defensive agents to probe specific products or paths in the stack. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Enterprises can continuously measure whether products stop attacks and contain damage, retire unnecessary tools and connections, and show a smaller justified stack with lower exposure and better attack outcomes.
- **Failure signal:** Stacks keep growing through procurement while efficacy remains unproven, or continuous testing does not change which products remain or reduce exposure.
- **Observable metrics:**
  - number of products and connections in the stack
  - measured attack-stop and damage-containment rates per product
  - time from gap discovery to product retirement or remediation
  - attack surface reachable from a compromised application

## Assumptions and limits

- Illustrative factored categorical POMDP for cyber-stack efficacy and exposure with two state factors (12 joint states), two observation modalities (6 joint observations), and three actions; not an empirical forecast or a 3x3x3 model.
- Vendor-specific products, attack-agent co-evolution details, procurement incentives, and budgets are collapsed or omitted; matrix entries are hand-set illustrative priors not fitted to security incident data.
- Combining exposure and attacker tempo into one four-level factor keeps PyMDP rendering tractable while coupling those mechanisms; custom elements are conceptual mappings rather than extra numeric parameters.
- Buying another tool is modeled as legacy-procurement bias; EU, IG, and EFE behavior and trace metrics depend on the committed priors and are reported only from generated evidence.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M22/extracted.json`](../../evidence/models/M22/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M22/simulation.json`](../../evidence/models/M22/simulation.json)
- Model evidence summary: [`evidence/models/M22/summary.json`](../../evidence/models/M22/summary.json)
- Active-inference analysis: [`evidence/active_inference/M22.json`](../../evidence/active_inference/M22.json)
- Worked two-step example: [`evidence/worked_examples/M22.json`](../../evidence/worked_examples/M22.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
