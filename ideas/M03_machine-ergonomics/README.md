<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M03 — Machine ergonomics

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
| Code | `M03` |
| Number | 3 |
| GNN model name | Machine-Ergonomic Factory Retrofitter |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Intelligence Gets Physical |
| Title | Machine ergonomics |
| Contributors | Will Bitsky |
| Contributor team | American Dynamism |
| Source heading | Will Bitsky, American Dynamism: Machine ergonomics |
| Source | [source anchor](https://www.a16z.news/i/229501557/will-bitsky-american-dynamism-machine-ergonomics) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 3 (M03) — Machine-Ergonomic Factory Retrofitter: six-panel evidence figure](../../manuscript/figures/models/M03.png)

**Model 3 (M03) — Machine-Ergonomic Factory Retrofitter.** Six-panel evidence figure for the Big Idea “Machine ergonomics” (Will Bitsky; Intelligence Gets Physical), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M03/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 3 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (4 action slices u0–u3; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_plant_layout(3: human_ergonomic_legacy/instrumented_teaming_cells/cellular_composable_plant) × s_process_and_sensor_base(4: tacit_poor_sensors/tacit_rl_sensors/embodied_poor_sensors/embodied_rl_sensors); o0–o11 = joint observations over o_friction_readout(3: human_centric_friction/partial_teaming_signal/machine_ergonomic_readiness) × o_telemetry_coverage(2: sensor_blind_spots/machine_readable_data) × o_technician_safety(2: strain_and_safety_risk/productivity_and_safety_gain); u0 = Instrument RL/simulation sensors; u1 = Pilot human-machine teaming cells; u2 = Encode production logic; u3 = Modularize cell interfaces. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M03.png) · [vector PDF](../../manuscript/figures/models_pdf/M03.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M03/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M03/simulation.json`. Numbers (M03.1)–(M03.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M03

These equations instantiate the shared family definitions for **M03: Machine-Ergonomic Factory Retrofitter** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_plant_layout (Plant layout, 3 levels)`; `s_process_and_sensor_base (Process and sensor base, 4 levels)`; `o_friction_readout (Plant friction readout, 3 levels)`; `o_telemetry_coverage (Telemetry coverage, 2 levels)`; `o_technician_safety (Technician productivity and safety, 2 levels)`; `u_0 = Instrument RL/simulation sensors`; `u_1 = Pilot human-machine teaming cells`; `u_2 = Encode production logic`; `u_3 = Modularize cell interfaces`

**M03.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 4 actions are `Instrument RL/simulation sensors`, `Pilot human-machine teaming cells`, `Encode production logic`, and `Modularize cell interfaces`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.3082, 0.04388, 0.1053, \ldots, 0.02476, 0.001206) \;[12 entries]
\qquad \text{(M03.1)}
$$

**M03.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.2923, 0.1253, 0.1137, \ldots, 0.02352, 0.01008) \;[12 entries]
\qquad \text{(M03.2)}
$$

**M03.3 Expected utility.**

The log-preference vector $C$ ranks the 12 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{11} q_u(o)\,C[o], \qquad C = (-2, -1.5, -1.35, -0.85, -0.1, 0.4, 0.55, 1.05, 1.15, 1.65, 1.8, 2.3)
\qquad \text{(M03.3)}
$$

**M03.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{11} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M03.4)}
$$

**M03.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{3} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.24, 0.3, 0.18, 0.28)
\qquad \text{(M03.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o4` — “partial_teaming_signal × sensor_blind_spots × strain_and_safety_risk” (index 4, C = -0.100); the prior is `D = (0.2923, 0.1253, 0.1137, 0.0487, 0.1512, 0.0648, 0.0588, 0.0252, 0.0605, 0.0259, 0.0235, 0.0101)` and the posterior after that observation is `q0 = (0.3082, 0.0439, 0.1053, 0.0117, 0.2984, 0.0224, 0.0883, 0.0038, 0.0855, 0.0066, 0.0248, 0.0012)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.424. Values are copied from [`evidence/worked_examples/M03.json`](../../evidence/worked_examples/M03.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Instrument RL/simulation sensors** (selected) | (0.061, 0.134, 0.026, 0.057, 0.111, 0.240, 0.047, 0.100, 0.051, 0.109, 0.021, 0.044) | (0.092, 0.044, 0.102, 0.075, 0.077, 0.063, 0.113, 0.134, 0.052, 0.048, 0.087, 0.113) | +0.323 | +0.375 | +0.698 | 0.240 | 0.9961 | yes (max \|Δ\| = 1.00e-07) |
| u1 — Pilot human-machine teaming cells | (0.194, 0.055, 0.100, 0.027, 0.177, 0.045, 0.088, 0.021, 0.160, 0.038, 0.078, 0.017) | (0.197, 0.072, 0.070, 0.038, 0.133, 0.091, 0.063, 0.059, 0.096, 0.077, 0.050, 0.053) | -0.059 | +0.386 | +0.327 | 0.300 | 0.0033 | yes (max \|Δ\| = 5.50e-08) |
| u2 — Encode production logic | (0.089, 0.021, 0.281, 0.064, 0.058, 0.011, 0.180, 0.034, 0.054, 0.010, 0.167, 0.030) | (0.210, 0.084, 0.079, 0.045, 0.120, 0.088, 0.059, 0.057, 0.085, 0.074, 0.046, 0.052) | -0.152 | +0.373 | +0.221 | 0.180 | 3.59e-04 | yes (max \|Δ\| = 2.27e-07) |
| u3 — Modularize cell interfaces | (0.230, 0.081, 0.118, 0.039, 0.161, 0.051, 0.079, 0.023, 0.113, 0.034, 0.054, 0.016) | (0.226, 0.079, 0.086, 0.046, 0.125, 0.080, 0.064, 0.058, 0.080, 0.062, 0.046, 0.048) | -0.222 | +0.401 | +0.179 | 0.280 | 2.84e-04 | yes (max \|Δ\| = 4.40e-08) |

Highest policy probability at t = 0: u0 — Instrument RL/simulation sensors, `q(π=u0) = 0.9961`, with EU = +0.323, IG = +0.375, and neg-EFE = +0.698 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Instrument RL/simulation sensors (matches highest-probability action: yes). Max |Δneg-EFE| = 2.27e-07; max |Δq(π)| = 8.09e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Instrument RL/simulation sensors”) and observation `o0` (“human_centric_friction × sensor_blind_spots × strain_and_safety_risk”), the predicted next state is `p1 = (0.0606, 0.1336, 0.0262, 0.0568, 0.1108, 0.2401, 0.0469, 0.0999, 0.0510, 0.1087, 0.0211, 0.0443)`, the unnormalized update is `(0.0340, 0.0196, 0.0117, 0.0052, 0.0117, 0.0035, 0.0034, 0.0006, 0.0016, 0.0006, 0.0005, 0.0001)`, and the posterior is `q1 = (0.3683, 0.2120, 0.1266, 0.0559, 0.1262, 0.0376, 0.0368, 0.0063, 0.0178, 0.0061, 0.0053, 0.0011)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3683, 0.2120, 0.1266, 0.0559, 0.1262, 0.0376, 0.0368, 0.0063, 0.0178, 0.0061, 0.0053, 0.0011)`, with maximum absolute error 2.59e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

Readiness is latent and confusable: partial teaming emits readiness o2 0.42 in o_friction_readout while mature plant still emits partial-teaming o1 0.28; sensor coverage can be high while process knowledge stays tacit, and technician safety signals lag teaming changes. Joint belief spans 12 combinations of s_plant_layout and s_process_and_sensor_base.

### Epistemic value

Instrumentation, teaming pilots, production-logic encoding, and modular interface work change different state factors, so observations carry information about which prerequisite is actually missing; sensor and safety modalities help separate telemetry coverage from embodied process logic. Exact IG/EU values are generated in evidence, not hard-coded here.

### Pragmatic value

C_friction_readout=(-1.65,0.25,1.50), C_telemetry_coverage=(-0.20,0.45), and C_technician_safety=(-0.15,0.35) sum across modalities; machine-ergonomic readiness with machine-readable data and technician gains is preferred. Exact decompositions are generated in evidence.

### Policy reading

Contingent policy should instrument legacy or poorly sensed plants first, pilot teaming cells when instrumentation exists, encode production logic when processes are captured, and modularize interfaces to sustain cellular readiness; re-instrumenting sensors or redesigning layouts at mature cells risks disruption. Exact seed traces and metrics belong to generated evidence.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 17 variables, 20 connections; horizon 16 steps |
| Action counts (seed 0) | u0 Instrument RL/simulation sensors = 5; u1 Pilot human-machine teaming cells = 2; u2 Encode production logic = 9; u3 Modularize cell interfaces = 0 |
| Distinct actions (of 4, descriptive) | 3 |
| Normalized action entropy | 0.683 |
| Max single-action share | 0.562 |
| Preference gain | +1.149 |
| Mean chosen expected utility (EU) | 0.686 |
| Mean chosen information gain (IG) | 0.301 |
| Mean chosen neg-EFE | 0.987 |
| Policy entropy (normalized mean) | 0.675 |
| Belief entropy, initial → final | 0.730 → 0.518 (reduction +0.212) |
| EFE recomputation max abs error | 3.32e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.562 ≤ 0.8); preference-gain check met (PG +1.149 > 0); EFE-consistency check met (max |Δneg-EFE| 3.32e-07 ≤ 0.01); distinct-actions descriptive = 3/4 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 4) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.562 (met) |
| Normalized action entropy | 0.000 | 0.683 |
| Preference gain (raw nats) | +1.319 | +1.149 |
| Mean chosen EU (raw nats) | 1.135 | 0.686 |
| Mean chosen IG | 0.181 | 0.301 |

Per-model analysis: [`evidence/active_inference/M03.json`](../../evidence/active_inference/M03.json). Recomputed from `evidence/models/M03/extracted.json`, `evidence/models/M03/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.531–0.773 (mean 0.698); preference gain +0.683–+1.799 (mean +1.213); max action share 0.438–0.750 (mean 0.525).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 5 / 2 / 9 / 0 | 3 | 0.683 | +1.149 | 0.562 | met |
| 1 | 5 / 4 / 7 / 0 | 3 | 0.773 | +1.324 | 0.438 | met |
| 2 | 6 / 3 / 7 / 0 | 3 | 0.753 | +1.108 | 0.438 | met |
| 3 | 7 / 3 / 6 / 0 | 3 | 0.753 | +0.683 | 0.438 | met |
| 4 | 2 / 2 / 12 / 0 | 3 | 0.531 | +1.799 | 0.750 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Instrument RL/simulation sensors | u1 — Pilot human-machine teaming cells | u2 — Encode production logic | u3 — Modularize cell interfaces |
| --- | ---: | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 204 (88.3%) | 9 (3.9%) | 13 (5.6%) | 5 (2.2%) |
| Best-IG grid points | 19 | 63 | 42 | 107 |
| Observed seed-0 action counts | 5 | 2 | 9 | 0 |

`n_optimal_actions = 4/4` (normalized simplex action entropy 0.347); grid-optimal actions: u0 (Instrument RL/simulation sensors), u1 (Pilot human-machine teaming cells), u2 (Encode production logic), u3 (Modularize cell interfaces); observed seed-0 actions: u0 (Instrument RL/simulation sensors), u1 (Pilot human-machine teaming cells), u2 (Encode production logic); unused in seed 0: u3 (Modularize cell interfaces); grid-optimal actions never observed (unexercised key actions): u3 (Modularize cell interfaces); observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 3 of 4 actions in its seed-0 rollout; the unused action is policy-optimal on part of the belief simplex but unexercised at seed 0, while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.293 | 0.267 | -0.026 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.697 | 0.625 | -0.072 |
| Preference range `max C - min C` (raw nats) | 4.500 | 4.300 | -0.200 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Just as software was overhauled for agentic use in 2026, physical manufacturing infrastructure will be retrofitted in 2027 for intelligent machines—encoding production logic and process knowledge into the factory itself.

### Request or prediction

Bitsky predicts 2027 will bring the rise of machine ergonomics: an overhaul of factories, tools, and hardware for data collection, model training, and fleet management, designed for human-machine teaming and cellular, composable production in anticipation of robotic automation.

### Source excerpt

> Just as computational logic is etched into silicon, production logic needs to be encoded into the factory itself. Process knowledge needs to be embodied.

Source: [Will Bitsky, American Dynamism: Machine ergonomics](https://www.a16z.news/i/229501557/will-bitsky-american-dynamism-machine-ergonomics) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. The digital world relaxed human-centric ergonomic constraints in 2026 to retrofit developer tools, data infrastructure, and applications for agents.
2. The same shift now reaches manufacturing and supply chains, where infrastructure built around human ergonomics is ill-suited to intelligent machines.
3. Factories are overhauled for data collection, model training, and fleet management, with sensor and camera placement optimized for RL and simulation.
4. Production logic is encoded into the factory and process knowledge is embodied in cellular, composable production cells and human-machine teams.
5. Technicians gain productivity and safety alongside machines, preparing the ground for robotic automation that arrives later rather than overnight.

### Bottleneck

Automation comes last: robot models and deployment motions take time to improve, so the binding constraint is retrofitting factories, tools, and hardware for data collection, model training, and fleet management before robots can be deployed.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** Factory operations lead choosing which retrofitting lever to apply next to make a plant ready for intelligent machines and eventual robotic automation.
- **Preference (`C`, modality log-preferences):** Joint preference sums modality log-preferences so a joint outcome is preferred according to the sum of its modality outcomes: C_friction_readout=(-1.65, 0.25, 1.5) ranks 0:human_centric_friction < 1:partial_teaming_signal < 2:machine_ergonomic_readiness; C_telemetry_coverage=(-0.2, 0.45) ranks 0:sensor_blind_spots < 1:machine_readable_data; C_technician_safety=(-0.15, 0.35) ranks 0:strain_and_safety_risk < 1:productivity_and_safety_gain. Contrasts across modalities encode the stakes of the situation.
- **Dynamics (`B`, factor transitions):** RL/simulation sensor placement makes legacy plants legible and tightens partial teaming, teaming cell pilots convert instrumentation into cellular layout, process knowledge encoding embodies production logic, and modular cell interfaces hold composability while re-instrumenting or redesigning mature cells causes disruption. B_plant_layout over ['human_ergonomic_legacy', 'instrumented_teaming_cells', 'cellular_composable_plant']: u0 Instrument RL/simulation sensors: human_ergonomic_legacy->(0.42, 0.48, 0.10), instrumented_teaming_cells->(0.16, 0.54, 0.30), cellular_composable_plant->(0.12, 0.42, 0.46); u1 Pilot human-machine teaming cells: human_ergonomic_legacy->(0.68, 0.26, 0.06), instrumented_teaming_cells->(0.08, 0.38, 0.54), cellular_composable_plant->(0.20, 0.44, 0.36); u2 Encode production logic: human_ergonomic_legacy->(0.84, 0.13, 0.03), instrumented_teaming_cells->(0.12, 0.42, 0.46), cellular_composable_plant->(0.10, 0.42, 0.48); u3 Modularize cell interfaces: human_ergonomic_legacy->(0.78, 0.18, 0.04), instrumented_teaming_cells->(0.22, 0.46, 0.32), cellular_composable_plant->(0.10, 0.34, 0.56) B_process_and_sensor_base over ['tacit_poor_sensors', 'tacit_rl_sensors', 'embodied_poor_sensors', 'embodied_rl_sensors']: u0 Instrument RL/simulation sensors: tacit_poor_sensors->(0.29, 0.57, 0.05, 0.09), tacit_rl_sensors->(0.07, 0.79, 0.01, 0.13), embodied_poor_sensors->(0.07, 0.13, 0.27, 0.53), embodied_rl_sensors->(0.02, 0.18, 0.06, 0.74); u1 Pilot human-machine teaming cells: tacit_poor_sensors->(0.71, 0.11, 0.15, 0.03), tacit_rl_sensors->(0.13, 0.69, 0.03, 0.15), embodied_poor_sensors->(0.15, 0.03, 0.71, 0.11), embodied_rl_sensors->(0.03, 0.15, 0.13, 0.69); u2 Encode production logic: tacit_poor_sensors->(0.27, 0.03, 0.63, 0.07), tacit_rl_sensors->(0.04, 0.26, 0.08, 0.62), embodied_poor_sensors->(0.05, 0.01, 0.85, 0.09), embodied_rl_sensors->(0.01, 0.05, 0.11, 0.83); u3 Modularize cell interfaces: tacit_poor_sensors->(0.69, 0.15, 0.13, 0.03), tacit_rl_sensors->(0.08, 0.76, 0.02, 0.14), embodied_poor_sensors->(0.10, 0.02, 0.72, 0.16), embodied_rl_sensors->(0.01, 0.11, 0.09, 0.79)
- **Prior (`D`, factor priors):** The joint prior is the product of independent factor priors (renormalized if needed): D_plant_layout=(0.58, 0.3, 0.12) over 0=human_ergonomic_legacy, 1=instrumented_teaming_cells, 2=cellular_composable_plant; D_process_and_sensor_base=(0.504, 0.216, 0.196, 0.084) over 0=tacit_poor_sensors, 1=tacit_rl_sensors, 2=embodied_poor_sensors, 3=embodied_rl_sensors, representing the situation's starting point before any observations.
- **Habit (`E`, action prior):** E=(0.24, 0.3, 0.18, 0.28) is a non-uniform habit prior over actions u0=Instrument RL/simulation sensors, u1=Pilot human-machine teaming cells, u2=Encode production logic, u3=Modularize cell interfaces. Habit tilts toward teaming cell pilots and modular interfaces because human-machine collaboration and composable cells are the visible retrofit story.
- **Key tradeoff:** Retrofitting for machine ergonomics requires instrumentation, human-machine teaming cells, embodied process logic, and modular interfaces in a sequence where automation comes last; each lever can disturb mature cells or waste effort before prerequisites exist.
- **Horizon:** 16 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_plant_layout` | Plant layout | 3 | human_ergonomic_legacy / instrumented_teaming_cells / cellular_composable_plant | Retrofit stage of the plant from human-ergonomic legacy to composable cellular layout. |
| 1 | `s_process_and_sensor_base` | Process and sensor base | 4 | tacit_poor_sensors / tacit_rl_sensors / embodied_poor_sensors / embodied_rl_sensors | Combined state of process-knowledge embodiment and RL/simulation sensor readiness. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_friction_readout` | Plant friction readout | 3 | human_centric_friction / partial_teaming_signal / machine_ergonomic_readiness | Noisy plant readout conflating partial teaming with full readiness. |
| 1 | `o_telemetry_coverage` | Telemetry coverage | 2 | sensor_blind_spots / machine_readable_data | Whether plant data are machine-readable for RL and training. |
| 2 | `o_technician_safety` | Technician productivity and safety | 2 | strain_and_safety_risk / productivity_and_safety_gain | Observed human-machine teaming effect on technicians. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Automation-comes-last sequencing | `constraint` | Robotic automation is deferred until factories have data collection, teaming, and model/fleet infrastructure in place. | C and B_plant_layout prioritize instrumentation and teaming transitions before mature cellular readiness. |
| RL-ready sensor grid | `instrument` | Sensor and camera placement is optimized for RL, simulation, and fleet data while protecting IP. | State factor s_process_and_sensor_base and action u0 Instrument RL/simulation sensors. |
| Tacit process knowledge | `resource` | Process knowledge held by technicians must become machine-readable and embodied before production logic can be encoded. | State factor s_process_and_sensor_base and action u2 Encode production logic. |
| Human-machine teaming cell | `action_lever` | A pilot cell redesigns technician-machine collaboration to raise productivity and safety. | Action u1 Pilot human-machine teaming cells and A_technician_safety signal. |
| Cellular composable module | `state_mechanism` | Manufacturing becomes cellular and extensible like software through standardized interfaces. | s_plant_layout cellular_composable_plant level and action u3 Modularize cell interfaces. |
| IP-protected camera placement | `constraint` | Data collection must protect intellectual property while enabling model training and simulation. | A_telemetry_coverage and B_process_and_sensor_base transitions. |
| Technician productivity and safety | `feedback` | Human-machine teaming should raise technician productivity while improving safety. | Observation modality o_technician_safety and C_technician_safety. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Instrument RL/simulation sensors | Overhaul sensor and camera placement for model training and simulation while protecting IP. |
| 1 | Pilot human-machine teaming cells | Redesign a production cell around technician-machine collaboration and safety. |
| 2 | Encode production logic | Embody captured process knowledge and fleet-management logic into the factory. |
| 3 | Modularize cell interfaces | Standardize composable interfaces so manufacturing cells can be reconfigured like software. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Will Bitsky's machine-ergonomics thesis: after software was retrofitted for agents in 2026, factories, tools, and hardware must be retrofitted for intelligent machines through sensor/camera data collection for RL and simulation, human-machine teaming, cellular and composable layouts, embodied process knowledge, and production logic encoded into the factory; automation comes last, and v1 factories mix craftsmanship and brute force. It models a factory operations lead choosing instrumentation, teaming redesign, or production-logic encoding; it abstracts away specific cell layouts, robot embodiments, labor relations, IP-security regimes, and capital constraints. In v6 the model is a factored categorical POMDP with state factors s_plant_layout (3 levels: human_ergonomic_legacy, instrumented_teaming_cells, cellular_composable_plant), s_process_and_sensor_base (4 levels: tacit_poor_sensors, tacit_rl_sensors, embodied_poor_sensors, embodied_rl_sensors), observation modalities o_friction_readout (3 levels), o_telemetry_coverage (2 levels), o_technician_safety (2 levels), and actions u0=Instrument RL/simulation sensors, u1=Pilot human-machine teaming cells, u2=Encode production logic, u3=Modularize cell interfaces.

### Modeling choices

- The decision maker is a factory operations lead choosing one retrofit lever at a time, matching the essay's prescription for plants, tools, and hardware designed around intelligent machines.
- Two state factors separate plant layout (3) and a combined process/sensor base (4: tacit/embodied knowledge crossed with poor/RL-ready sensors), giving 12 joint states while preserving prerequisites for teaming and encoding.
- Three modalities separate friction readout (3), telemetry coverage (2), and technician productivity/safety (2) for 12 joint observations, reflecting how sensor coverage can look good while process knowledge stays tacit.
- Four actions distinguish RL/simulation sensor instrumentation, human-machine teaming cell pilots, production-logic encoding, and modular cell interface work because the essay names these distinct retrofit levers.
- C values machine-ergonomic readiness over partial teaming and friction, D starts mostly legacy, and E tilts toward teaming/interface work; the factored lens captures sequencing and disruption risks that a flat ladder misses.

### Parameter rationale

- Observation confusions are authored illustrative priors: o_friction_readout maps state (0, 0) to (0.78, 0.17, 0.05) and state (2, 3) to (0.06, 0.34, 0.60); o_telemetry_coverage maps state (0, 0) to (0.88, 0.12) and state (2, 3) to (0.12, 0.88); o_technician_safety maps state (0, 0) to (0.82, 0.18) and state (2, 3) to (0.34, 0.66). These A matrices define 3 conditionally independent modalities across 2 factors and are hand-set, never fitted or estimated numbers.
- Transition mechanisms are hand-authored: B_plant_layout action 0 sends level0->(0.42, 0.48, 0.10) and level2->(0.12, 0.42, 0.46), action 1 sends level0->(0.68, 0.26, 0.06) and level2->(0.20, 0.44, 0.36); B_process_and_sensor_base action 0 sends level0->(0.29, 0.57, 0.05, 0.09) and level3->(0.02, 0.18, 0.06, 0.74), action 1 sends level0->(0.71, 0.11, 0.15, 0.03) and level3->(0.03, 0.15, 0.13, 0.69). Each controlled B tensor uses action slices with rows next state and columns previous state and is an illustrative prior, not estimated data.
- Preference stakes use C_friction_readout=(-1.65, 0.25, 1.5) C_telemetry_coverage=(-0.2, 0.45) C_technician_safety=(-0.15, 0.35); D_plant_layout=(0.58, 0.3, 0.12) D_process_and_sensor_base=(0.504, 0.216, 0.196, 0.084); E=(0.24, 0.3, 0.18, 0.28). These are authored illustrative log-preferences, priors, and habits, not fitted numbers.
- The factored model has 2 state factors (12 joint states), 3 observation modalities (12 joint observations), 4 actions, and horizon 16; the 3x3x3 flat lens is intentionally replaced to expose cross-factor mechanisms, while still being an illustrative coarse model, not an empirical forecast.

### Empirical anchors

- Share of production steps with machine-readable sensor/camera coverage and process data usable for RL or simulation, calibrating the instrumentation transition.
- Module reuse and reconfiguration time for cellular production cells, anchoring the teaming/cellular-readiness mechanism in B.
- Technician productivity, safety incident rates, and human-machine handoff measures, testing the essay's claim that teaming raises productivity and safety.
- Time and cost to onboard a robot policy or fleet-management workflow, measuring readiness and maturity transitions.

### Rival explanations

- Robot capability improvements may let plants automate without full machine-ergonomic retrofit, making the data-collection and teaming sequencing less binding.
- Human-centric lean manufacturing may remain more flexible than cellular composable cells for high-mix low-volume production, reversing the preference ordering.
- Worker resistance and IP-protection choices around cameras may slow instrumentation more than the model's transition probabilities imply.

### Policy reading

The model implies sequencing retrofits: install RL/simulation sensor grids in legacy plants, pilot human-machine teaming cells once instrumentation exists, encode captured production logic to embody process knowledge, and modularize cell interfaces to hold cellular composability. It warns that reworking sensors or redesigning mature cells can disturb operations. These implications break down when robots arrive faster than expected, when IP or privacy rules restrict sensor placement, or when tacit knowledge resists codification without losing flexibility.

### Revision conditions

- If factories retrofit sensors and cellular layouts simultaneously rather than sequentially, collapse or restructure the s1 intermediate state and revise B.
- If data collection for RL receives little use because robot policies are trained elsewhere, reduce the epistemic/pragmatic value of u0 and revise the prior.
- If disruption at mature cells proves smaller than modeled, raise the B self-loop for redesign/instrumentation at s2.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `factory_data_readiness` | `information` | Observed availability of machine-readable sensor, camera, and process data from the plant, treated as evidence of instrumentation progress. |
| `robot_deployment_maturity` | `capability` | Observed maturity of robot models and deployment motions, indicating how much factory retrofitting must lead eventual automation. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `retrofit_action_signal` | `option` | Chosen plant retrofit lever (instrumentation, human-machine teaming, or encoded production logic) that robotics and workforce models can treat as an observation. |
| `factory_readiness_state` | `state` | Inferred machine-ergonomic readiness stage passed to robotics, supply-chain, and workforce-planning models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Factories show more machine-readable process data, cellular and composable layouts, and human-machine teaming that raises technician productivity and safety while preparing data and fleet infrastructure for later robot deployment.
- **Failure signal:** Retrofits leave process knowledge tacit and layouts human-centric, collected data is unusable for RL or training, or automation is forced before data, model, and fleet infrastructure are ready.
- **Observable metrics:**
  - share of production steps instrumented for machine-readable data
  - share of process knowledge documented and encoded into factory systems
  - technician productivity and safety incident rates
  - time and cost to onboard a robot policy in the plant
  - modularity and reusability of production cells

## Assumptions and limits

- This is a coarse illustrative factored categorical POMDP (schema 2.0, 12 joint states, 12 joint observations, 4 actions), not a 3x3x3 model, an empirical forecast, or a test of the thesis.
- All observation likelihoods, transition probabilities, preferences, priors, habits, and horizon values are hand-set illustrative priors chosen to encode the essay's qualitative mechanisms; they are not fitted or estimated from field data.
- State factors and observation modalities are conditionally independent given the action and joint state by construction (product A and B), which simplifies real-world correlations and omits detailed institutional, financial, and technical constraints.
- Simulation behavior (distinct actions, preference gain, and seed traces) diagnoses the authored matrices under a horizon-1 PyMDP policy with gamma=16 and is not evidence of real-world efficacy; exact traces and metrics belong to generated evidence.
- Custom elements describe domain mechanisms narratively and map them to factors, modalities, actions, or parameters; they are not extra latent variables in the numerical model.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M03/extracted.json`](../../evidence/models/M03/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M03/simulation.json`](../../evidence/models/M03/simulation.json)
- Model evidence summary: [`evidence/models/M03/summary.json`](../../evidence/models/M03/summary.json)
- Active-inference analysis: [`evidence/active_inference/M03.json`](../../evidence/active_inference/M03.json)
- Worked two-step example: [`evidence/worked_examples/M03.json`](../../evidence/worked_examples/M03.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
