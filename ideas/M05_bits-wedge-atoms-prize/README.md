<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M05 — Bits are the wedge, atoms are the prize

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
| Code | `M05` |
| Number | 5 |
| GNN model name | Bits-to-Atoms Crossing |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Intelligence Gets Physical |
| Title | Bits are the wedge, atoms are the prize |
| Contributors | Troy Kirwin |
| Contributor team | Speedrun |
| Source heading | Troy Kirwin, Speedrun: Bits are the wedge, atoms are the prize |
| Source | [source anchor](https://www.a16z.news/i/229501557/troy-kirwin-speedrun-bits-are-the-wedge-atoms-are-the-prize) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 5 (M05) — Bits-to-Atoms Crossing: six-panel evidence figure](../../manuscript/figures/models/M05.png)

**Model 5 (M05) — Bits-to-Atoms Crossing.** Six-panel evidence figure for the Big Idea “Bits are the wedge, atoms are the prize” (Troy Kirwin; Intelligence Gets Physical), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M05/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 3 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (4 action slices u0–u3; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_crossing_stage(3: bits_only_wedge/assisted_atoms_deployment/owned_autonomous_operations) × s_vertical_os_and_stack(4: thin_os_fragile_stack/thin_os_catalog_stack/owned_os_fragile_stack/owned_os_catalog_stack); o0–o11 = joint observations over o_field_readout(3: bits_only_traction/partial_autonomy_footage/autonomous_physical_work) × o_customer_trust(2: low_vertical_trust/embedded_distribution_trust) × o_stack_integration(2: integration_burden_high/catalog_stack_ready); u0 = Deepen vertical OS; u1 = Deploy glasses and teleoperation; u2 = Build footage training pipeline; u3 = Deploy owned autonomous fleet. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M05.png) · [vector PDF](../../manuscript/figures/models_pdf/M05.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M05/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M05/simulation.json`. Numbers (M05.1)–(M05.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M05

These equations instantiate the shared family definitions for **M05: Bits-to-Atoms Crossing** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_crossing_stage (Crossing stage, 3 levels)`; `s_vertical_os_and_stack (Vertical OS and hardware stack, 4 levels)`; `o_field_readout (Field crossing readout, 3 levels)`; `o_customer_trust (Customer and vertical trust, 2 levels)`; `o_stack_integration (Stack integration signal, 2 levels)`; `u_0 = Deepen vertical OS`; `u_1 = Deploy glasses and teleoperation`; `u_2 = Build footage training pipeline`; `u_3 = Deploy owned autonomous fleet`

**M05.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 4 actions are `Deepen vertical OS`, `Deploy glasses and teleoperation`, `Build footage training pipeline`, and `Deploy owned autonomous fleet`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.2851, 0.04504, 0.4535, \ldots, 0.006792, 0.000412) \;[12 entries]
\qquad \text{(M05.1)}
$$

**M05.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.2857, 0.1111, 0.1751, \ldots, 0.02736, 0.01064) \;[12 entries]
\qquad \text{(M05.2)}
$$

**M05.3 Expected utility.**

The log-preference vector $C$ ranks the 12 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{11} q_u(o)\,C[o], \qquad C = (-1.6, -1.1, -1.1, -0.6, -0.2, 0.3, 0.3, 0.8, 1.1, 1.6, 1.6, 2.1)
\qquad \text{(M05.3)}
$$

**M05.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{11} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M05.4)}
$$

**M05.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{3} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.34, 0.26, 0.14, 0.26)
\qquad \text{(M05.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o2` — “bits_only_traction × embedded_distribution_trust × integration_burden_high” (index 2, C = -1.100); the prior is `D = (0.2857, 0.1111, 0.1751, 0.0681, 0.1161, 0.0451, 0.0711, 0.0277, 0.0446, 0.0174, 0.0274, 0.0106)` and the posterior after that observation is `q0 = (0.2851, 0.0450, 0.4535, 0.0487, 0.0665, 0.0078, 0.0725, 0.0055, 0.0075, 0.0007, 0.0068, 0.0004)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.367. Values are copied from [`evidence/worked_examples/M05.json`](../../evidence/worked_examples/M05.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Deepen vertical OS | (0.100, 0.027, 0.448, 0.116, 0.035, 0.009, 0.149, 0.037, 0.012, 0.003, 0.051, 0.012) | (0.174, 0.067, 0.207, 0.097, 0.084, 0.037, 0.117, 0.063, 0.036, 0.018, 0.061, 0.038) | -0.311 | +0.335 | +0.024 | 0.340 | 0.0014 | yes (max \|Δ\| = 2.05e-07) |
| **u1 — Deploy glasses and teleoperation** (selected) | (0.098, 0.027, 0.137, 0.034, 0.186, 0.051, 0.255, 0.063, 0.054, 0.014, 0.065, 0.016) | (0.140, 0.050, 0.120, 0.057, 0.123, 0.052, 0.131, 0.071, 0.074, 0.036, 0.090, 0.055) | +0.039 | +0.380 | +0.419 | 0.260 | 0.5789 | yes (max \|Δ\| = 7.05e-07) |
| u2 — Build footage training pipeline | (0.109, 0.030, 0.176, 0.044, 0.138, 0.038, 0.218, 0.054, 0.065, 0.017, 0.089, 0.021) | (0.145, 0.052, 0.128, 0.060, 0.113, 0.048, 0.125, 0.068, 0.073, 0.036, 0.094, 0.058) | +0.028 | +0.409 | +0.437 | 0.140 | 0.4144 | yes (max \|Δ\| = 6.31e-07) |
| u3 — Deploy owned autonomous fleet | (0.225, 0.062, 0.285, 0.071, 0.074, 0.020, 0.087, 0.021, 0.061, 0.016, 0.064, 0.015) | (0.216, 0.072, 0.161, 0.070, 0.107, 0.041, 0.096, 0.049, 0.058, 0.027, 0.065, 0.038) | -0.296 | +0.422 | +0.126 | 0.260 | 0.0054 | yes (max \|Δ\| = 1.51e-07) |

Highest policy probability at t = 0: u1 — Deploy glasses and teleoperation, `q(π=u1) = 0.5789`, with EU = +0.039, IG = +0.380, and neg-EFE = +0.419 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Deploy glasses and teleoperation (matches highest-probability action: yes). Max |Δneg-EFE| = 3.28e-07; max |Δq(π)| = 7.05e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Deploy glasses and teleoperation”) and observation `o0` (“bits_only_traction × low_vertical_trust × integration_burden_high”), the predicted next state is `p1 = (0.0976, 0.0269, 0.1372, 0.0343, 0.1860, 0.0508, 0.2552, 0.0633, 0.0537, 0.0140, 0.0654, 0.0156)`, the unnormalized update is `(0.0519, 0.0046, 0.0290, 0.0017, 0.0332, 0.0023, 0.0135, 0.0005, 0.0023, 0.0001, 0.0007, 0.0000)`, and the posterior is `q1 = (0.3713, 0.0329, 0.2076, 0.0121, 0.2370, 0.0163, 0.0964, 0.0038, 0.0167, 0.0009, 0.0049, 0.0001)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3713, 0.0329, 0.2076, 0.0121, 0.2370, 0.0163, 0.0964, 0.0038, 0.0167, 0.0009, 0.0049, 0.0001)`, with maximum absolute error 4.30e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The founder cannot directly observe crossing stage, vertical OS strength, or external stack maturity: assisted glasses footage still shows humans working and emits bits-only traction 0.22 in o_field_readout, partial demos look autonomous 0.24, mature operations still emit partial-autonomy footage 0.28, and stack readiness depends on an uncontrolled hardware factor. Joint belief spans 12 combinations of s_crossing_stage and s_vertical_os_and_stack.

### Epistemic value

Glasses/teleoperation, footage pipeline, and fleet deployment change different factors, so joint observations reveal whether the team is actually crossing into atoms or merely accumulating bits traction; customer trust and stack-integration modalities test whether distribution and external hardware readiness support crossing. Exact IG/EU values are generated in evidence, not hard-coded here.

### Pragmatic value

C_field_readout=(-1.25,0.15,1.45), C_customer_trust=(-0.15,0.35), and C_stack_integration=(-0.20,0.30) sum across modalities; owned autonomous physical work with embedded trust and a ready stack is most preferred. Exact decompositions are generated in evidence.

### Policy reading

Contingent policy should deepen the vertical OS selectively, deploy glasses and teleoperation from a bits-only wedge, build the footage training pipeline once assistance is generating field data, and deploy an owned autonomous fleet when crossing and stack readiness justify it; jumping straight to fleets stalls and over-deepening bits risks lock-in. Exact seed traces and metrics belong to generated evidence.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 17 variables, 20 connections; horizon 18 steps |
| Action counts (seed 0) | u0 Deepen vertical OS = 9; u1 Deploy glasses and teleoperation = 1; u2 Build footage training pipeline = 8; u3 Deploy owned autonomous fleet = 0 |
| Distinct actions (of 4, descriptive) | 3 |
| Normalized action entropy | 0.626 |
| Max single-action share | 0.500 |
| Preference gain | +1.028 |
| Mean chosen expected utility (EU) | 0.727 |
| Mean chosen information gain (IG) | 0.366 |
| Mean chosen neg-EFE | 1.093 |
| Policy entropy (normalized mean) | 0.776 |
| Belief entropy, initial → final | 0.611 → 0.779 (reduction -0.168) |
| EFE recomputation max abs error | 3.75e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +1.028 > 0); EFE-consistency check met (max |Δneg-EFE| 3.75e-07 ≤ 0.01); distinct-actions descriptive = 3/4 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 4) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.944 (not met) | 0.500 (met) |
| Normalized action entropy | 0.195 | 0.626 |
| Preference gain (raw nats) | +1.639 | +1.028 |
| Mean chosen EU (raw nats) | 1.323 | 0.727 |
| Mean chosen IG | 0.142 | 0.366 |

Per-model analysis: [`evidence/active_inference/M05.json`](../../evidence/active_inference/M05.json). Recomputed from `evidence/models/M05/extracted.json`, `evidence/models/M05/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.600); normalized action entropy 0.426–0.626 (mean 0.553); preference gain +0.912–+1.717 (mean +1.226); max action share 0.500–0.722 (mean 0.589).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 9 / 1 / 8 / 0 | 3 | 0.626 | +1.028 | 0.500 | met |
| 1 | 7 / 0 / 11 / 0 | 2 | 0.482 | +1.295 | 0.611 | met |
| 2 | 10 / 1 / 7 / 0 | 3 | 0.616 | +1.178 | 0.556 | met |
| 3 | 7 / 1 / 10 / 0 | 3 | 0.616 | +0.912 | 0.556 | met |
| 4 | 13 / 0 / 5 / 0 | 2 | 0.426 | +1.717 | 0.722 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Deepen vertical OS | u1 — Deploy glasses and teleoperation | u2 — Build footage training pipeline | u3 — Deploy owned autonomous fleet |
| --- | ---: | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 25 (10.8%) | 10 (4.3%) | 189 (81.8%) | 7 (3.0%) |
| Best-IG grid points | 23 | 13 | 10 | 185 |
| Observed seed-0 action counts | 9 | 1 | 8 | 0 |

`n_optimal_actions = 4/4` (normalized simplex action entropy 0.467); grid-optimal actions: u0 (Deepen vertical OS), u1 (Deploy glasses and teleoperation), u2 (Build footage training pipeline), u3 (Deploy owned autonomous fleet); observed seed-0 actions: u0 (Deepen vertical OS), u1 (Deploy glasses and teleoperation), u2 (Build footage training pipeline); unused in seed 0: u3 (Deploy owned autonomous fleet); grid-optimal actions never observed (unexercised key actions): u3 (Deploy owned autonomous fleet); observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 3 of 4 actions in its seed-0 rollout; the unused action is policy-optimal on part of the belief simplex but unexercised at seed 0, while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.390 | 0.278 | -0.112 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.744 | 0.629 | -0.115 |
| Preference range `max C - min C` (raw nats) | 4.200 | 3.700 | -0.500 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

In 2027, leading software founding teams will cross from bits into atoms, using software ownership of a vertical as the wedge and newly off-the-shelf hardware, robotic foundation models, and teleoperation to deploy machines without a hardware co-founder.

### Request or prediction

Kirwin predicts the strongest software teams will cross into the physical world in 2027 as robotic foundation models turn manipulation into an API, hardware becomes a catalog item, and teleoperation lets teams ship partial autonomy and improve weekly, starting with AI wearable glasses that guide frontline workers and collect training data.

### Source excerpt

> In 2027, the strongest software founding teams will start crossing the chasm into the physical world.

Source: [Troy Kirwin, Speedrun: Bits are the wedge, atoms are the prize](https://www.a16z.news/i/229501557/troy-kirwin-speedrun-bits-are-the-wedge-atoms-are-the-prize) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Software-native outsider founders already own the operating system of niche vertical businesses in bits—order flow, bill of parts, customer communications—plus distribution and trust.
2. Robotic foundation models turn manipulation into an API, off-the-shelf arms, quadrupeds, mobile bases, and humanoids become catalog items, and teleoperation lets teams ship at partial autonomy and improve weekly.
3. The stack removes the controls engineer, motion-planning PhD, and systems integrator, leaving perception, orchestration, integration, and distribution as software and operations work.
4. AI wearable glasses with real-time voice and vision become the first physical glimpse, guiding frontline workers while every hour of footage trains the robot that eventually does the job.
5. Vertical startups progress from selling software to selling knowledge work to owning and deploying the machines that do physical work.

### Bottleneck

Bits-to-atoms is the rarest trick in tech because it demands a different specialization: a team that can ship code is not inherently a team that can ship hardware, run a factory, or manage a fleet, and most earlier attempts failed.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** Software-native founder in a niche vertical choosing the next step in crossing from bits into physical operations.
- **Preference (`C`, modality log-preferences):** Joint preference sums modality log-preferences so a joint outcome is preferred according to the sum of its modality outcomes: C_field_readout=(-1.25, 0.15, 1.45) ranks 0:bits_only_traction < 1:partial_autonomy_footage < 2:autonomous_physical_work; C_customer_trust=(-0.15, 0.35) ranks 0:low_vertical_trust < 1:embedded_distribution_trust; C_stack_integration=(-0.2, 0.3) ranks 0:integration_burden_high < 1:catalog_stack_ready. Contrasts across modalities encode the stakes of the situation.
- **Dynamics (`B`, factor transitions):** Deepening the vertical operating system strengthens distribution and control but stays sticky in a bits-only wedge; glasses and teleoperation create assisted deployment and frontline footage; a footage training pipeline and owned autonomous fleet convert assisted data into autonomous operations, while the external hardware stack is an uncontrolled maturity factor. B_crossing_stage over ['bits_only_wedge', 'assisted_atoms_deployment', 'owned_autonomous_operations']: u0 Deepen vertical OS: bits_only_wedge->(0.80, 0.16, 0.04), assisted_atoms_deployment->(0.16, 0.62, 0.22), owned_autonomous_operations->(0.04, 0.20, 0.76); u1 Deploy glasses and teleoperation: bits_only_wedge->(0.34, 0.58, 0.08), assisted_atoms_deployment->(0.08, 0.44, 0.48), owned_autonomous_operations->(0.06, 0.36, 0.58); u2 Build footage training pipeline: bits_only_wedge->(0.42, 0.48, 0.10), assisted_atoms_deployment->(0.06, 0.30, 0.64), owned_autonomous_operations->(0.04, 0.20, 0.76); u3 Deploy owned autonomous fleet: bits_only_wedge->(0.76, 0.18, 0.06), assisted_atoms_deployment->(0.06, 0.32, 0.62), owned_autonomous_operations->(0.08, 0.24, 0.68) B_vertical_os_and_stack over ['thin_os_fragile_stack', 'thin_os_catalog_stack', 'owned_os_fragile_stack', 'owned_os_catalog_stack']: u0 Deepen vertical OS: thin_os_fragile_stack->(0.29, 0.05, 0.57, 0.09), thin_os_catalog_stack->(0.09, 0.25, 0.17, 0.49), owned_os_fragile_stack->(0.07, 0.01, 0.79, 0.13), owned_os_catalog_stack->(0.02, 0.06, 0.24, 0.68); u1 Deploy glasses and teleoperation: thin_os_fragile_stack->(0.72, 0.12, 0.14, 0.02), thin_os_catalog_stack->(0.22, 0.62, 0.04, 0.12), owned_os_fragile_stack->(0.12, 0.02, 0.74, 0.12), owned_os_catalog_stack->(0.04, 0.10, 0.22, 0.64); u2 Build footage training pipeline: thin_os_fragile_stack->(0.71, 0.11, 0.15, 0.03), thin_os_catalog_stack->(0.21, 0.61, 0.05, 0.13), owned_os_fragile_stack->(0.09, 0.01, 0.77, 0.13), owned_os_catalog_stack->(0.03, 0.07, 0.23, 0.67); u3 Deploy owned autonomous fleet: thin_os_fragile_stack->(0.76, 0.12, 0.10, 0.02), thin_os_catalog_stack->(0.23, 0.65, 0.03, 0.09), owned_os_fragile_stack->(0.14, 0.02, 0.72, 0.12), owned_os_catalog_stack->(0.04, 0.12, 0.22, 0.62)
- **Prior (`D`, factor priors):** The joint prior is the product of independent factor priors (renormalized if needed): D_crossing_stage=(0.64, 0.26, 0.1) over 0=bits_only_wedge, 1=assisted_atoms_deployment, 2=owned_autonomous_operations; D_vertical_os_and_stack=(0.4464, 0.1736, 0.2736, 0.1064) over 0=thin_os_fragile_stack, 1=thin_os_catalog_stack, 2=owned_os_fragile_stack, 3=owned_os_catalog_stack, representing the situation's starting point before any observations.
- **Habit (`E`, action prior):** E=(0.34, 0.26, 0.14, 0.26) is a non-uniform habit prior over actions u0=Deepen vertical OS, u1=Deploy glasses and teleoperation, u2=Build footage training pipeline, u3=Deploy owned autonomous fleet. Habit leans toward deepening the vertical OS and deploying owned fleets, reflecting a software-native founder's instinct to ship software and own orchestration.
- **Key tradeoff:** Using vertical software ownership as a wedge while crossing into physical operations with glasses, teleoperation, footage pipelines, and owned fleets; premature fleets stall in bits-only teams and teleoperation persists at maturity.
- **Horizon:** 18 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_crossing_stage` | Crossing stage | 3 | bits_only_wedge / assisted_atoms_deployment / owned_autonomous_operations | How far the vertical team has crossed from bits-only software into owned physical operations. |
| 1 | `s_vertical_os_and_stack` | Vertical OS and hardware stack | 4 | thin_os_fragile_stack / thin_os_catalog_stack / owned_os_fragile_stack / owned_os_catalog_stack | Combined vertical operating-system strength and external catalog robotics-stack maturity (the vertical OS is action-conditioned; stack maturity persists as an exogenous component). |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_field_readout` | Field crossing readout | 3 | bits_only_traction / partial_autonomy_footage / autonomous_physical_work | Noisy field readout where glasses footage still shows humans working and autonomy keeps edge-case teleop. |
| 1 | `o_customer_trust` | Customer and vertical trust | 2 | low_vertical_trust / embedded_distribution_trust | Whether the team has embedded distribution and trust in the vertical. |
| 2 | `o_stack_integration` | Stack integration signal | 2 | integration_burden_high / catalog_stack_ready | Whether off-the-shelf hardware and robot foundation models make deployment ready. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Vertical OS wedge | `resource` | Ownership of order flow, bill of parts, customer communications, and distribution trust is the software-side wedge. | State factor s_vertical_os_and_stack and action u0 Deepen vertical OS. |
| Glasses footage data engine | `feedback` | Every hour of glasses and teleoperation footage trains the robot that eventually does the work. | Actions u1 Deploy glasses and teleoperation and u2 Build footage training pipeline, with B_crossing_stage conversion. |
| Catalog robotics stack | `state_mechanism` | Off-the-shelf arms, quadrupeds, mobile bases, humanoids, and robotic foundation models lower integration burden externally. | Uncontrolled factor s_vertical_os_and_stack with fixed B_vertical_os_and_stack and A_stack_integration_signal. |
| Teleoperation partial autonomy | `action_lever` | Teams ship at partial autonomy with teleoperation and improve weekly while collecting data. | Action u1 Deploy glasses and teleoperation and B_crossing_stage transitions from bits_only_wedge. |
| Forward-deployed vertical trust | `institution` | Applied AI teams in food distribution, truck repair, med spas, and dealerships already own distribution and trust. | A_customer_trust signal and prior D on s_vertical_os_and_stack. |
| Crossing failure mode | `failure_mode` | Earlier software teams that crossed into kitchens or logistics failed and paid for it when they lacked hardware/operations specialization. | B_crossing_stage stall risk under premature fleet action and low integration. |
| Owned autonomous fleet | `threshold` | The prize is owning and deploying machines that perform physical work rather than only selling software or partial pilots. | s_crossing_stage owned_autonomous_operations and action u3 Deploy owned autonomous fleet. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Deepen vertical OS | Strengthen ownership of order flow, parts, customer communication, and distribution. |
| 1 | Deploy glasses and teleoperation | Ship AI glasses and teleoperated machines at partial autonomy to guide frontline workers. |
| 2 | Build footage training pipeline | Turn every hour of glasses and teleoperation footage into robot training data. |
| 3 | Deploy owned autonomous fleet | Commit to owned machines that perform physical work with software orchestration. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Troy Kirwin's bits-to-atoms crossing thesis: software-native teams already own vertical operating systems, distribution, and trust, while robotic foundation models, off-the-shelf arms/quadrupeds/mobile bases/humanoids, and teleoperation lower the hardware barrier; AI wearable glasses guiding frontline workers create footage that trains machines, and successful teams progress from software to knowledge work to owning/deploying machines that do physical work. It models a founder choosing bits-OS deepening, glasses/teleoperation, or autonomous fleet; it abstracts away capital intensity, vertical heterogeneity, regulation, and specific hardware embodiments. In v6 the model is a factored categorical POMDP with state factors s_crossing_stage (3 levels: bits_only_wedge, assisted_atoms_deployment, owned_autonomous_operations), s_vertical_os_and_stack (4 levels: thin_os_fragile_stack, thin_os_catalog_stack, owned_os_fragile_stack, owned_os_catalog_stack), observation modalities o_field_readout (3 levels), o_customer_trust (2 levels), o_stack_integration (2 levels), and actions u0=Deepen vertical OS, u1=Deploy glasses and teleoperation, u2=Build footage training pipeline, u3=Deploy owned autonomous fleet.

### Modeling choices

- The decision maker is a software-native vertical founder choosing the next crossing step into physical operations, matching the essay's bits-to-atoms prediction.
- Two state factors separate crossing stage (3) and a combined vertical-OS/hardware-stack base (4: thin/owned OS crossed with fragile/catalog stack), giving 12 joint states while keeping external hardware maturity explicit.
- Three modalities separate field crossing readout (3), customer trust (2), and stack integration signal (2) for 12 joint observations so footage with humans can be distinguished from genuine autonomy.
- Four actions distinguish deepening the vertical OS, deploying glasses/teleoperation, building a footage training pipeline, and deploying an owned autonomous fleet because the essay describes distinct wedge, data-engine, and prize steps.
- C values autonomous physical work over partial autonomy and bits-only traction, D starts mostly bits-only, and E reflects software/fleet shipping habits; the factored lens separates the software wedge from physical deployment while omitting capital and regulation.

### Parameter rationale

- Observation confusions are authored illustrative priors: o_field_readout maps state (0, 0) to (0.74, 0.22, 0.04) and state (2, 3) to (0.05, 0.23, 0.72); o_customer_trust maps state (0, 0) to (0.80, 0.20) and state (2, 3) to (0.20, 0.80); o_stack_integration maps state (0, 0) to (0.90, 0.10) and state (2, 3) to (0.14, 0.86). These A matrices define 3 conditionally independent modalities across 2 factors and are hand-set, never fitted or estimated numbers.
- Transition mechanisms are hand-authored: B_crossing_stage action 0 sends level0->(0.80, 0.16, 0.04) and level2->(0.04, 0.20, 0.76), action 1 sends level0->(0.34, 0.58, 0.08) and level2->(0.06, 0.36, 0.58); B_vertical_os_and_stack action 0 sends level0->(0.29, 0.05, 0.57, 0.09) and level3->(0.02, 0.06, 0.24, 0.68), action 1 sends level0->(0.72, 0.12, 0.14, 0.02) and level3->(0.04, 0.10, 0.22, 0.64). Each controlled B tensor uses action slices with rows next state and columns previous state and is an illustrative prior, not estimated data.
- Preference stakes use C_field_readout=(-1.25, 0.15, 1.45) C_customer_trust=(-0.15, 0.35) C_stack_integration=(-0.2, 0.3); D_crossing_stage=(0.64, 0.26, 0.1) D_vertical_os_and_stack=(0.4464, 0.1736, 0.2736, 0.1064); E=(0.34, 0.26, 0.14, 0.26). These are authored illustrative log-preferences, priors, and habits, not fitted numbers.
- The factored model has 2 state factors (12 joint states), 3 observation modalities (12 joint observations), 4 actions, and horizon 18; the 3x3x3 flat lens is intentionally replaced to expose cross-factor mechanisms, while still being an illustrative coarse model, not an empirical forecast.

### Empirical anchors

- Share of vertical software teams with any physical deployment and time from bits-only product to first deployed machines, calibrating u1 transition and D.
- Hours of glasses and teleoperation footage collected per week and conversion into autonomous task success, anchoring the footage-as-training-data mechanism in B.
- Share of physical operations executed under partial versus full autonomy and frequency of edge-case teleoperation, testing the A confusion structure.
- Use of off-the-shelf hardware versus custom builds and controls-engineering headcount, measuring the claimed integration-burden reduction.

### Rival explanations

- Hardware specialists and systems integrators may retain a durable advantage because physical deployment, liability, and fleet maintenance remain harder than software orchestration.
- Software teams may license or partner rather than own autonomous fleets, making bits-OS ownership a durable complement rather than a late-stage hold lever.
- Vertical distribution and trust may be less transferable to physical operations than the essay assumes, especially where frontline labor relations matter.

### Policy reading

The model implies crossing through assisted deployment: use glasses and teleoperation to create frontline footage, build the training pipeline to convert footage into autonomy, and deploy owned fleets once evidence and external stack readiness support it, while keeping the vertical OS as the wedge and orchestration layer. It warns that premature fleet deployment stalls and that software-only deepening locks in the wedge. These implications break down if third-party fleets capture physical operations, if footage does not transfer to control, or if capital and regulation block owned deployments.

### Revision conditions

- If software-native teams routinely buy autonomous fleets from hardware vendors rather than owning operations, revise the u2 ownership mechanism and states.
- If glasses footage proves non-transferable to autonomous control, weaken the u1 s1->s2 conversion and epistemic value.
- If bits-OS ownership creates only minor orchestration advantage at s2, lower the u0 s2 hold probability and revise the late-stage rotation.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `vertical_os_strength` | `information` | Observed ownership of the vertical's software operating system, order flow, customer communications, and distribution trust. |
| `autonomy_stack_readiness` | `capability` | Observed maturity of robotic foundation models, catalog hardware, teleoperation tooling, and AI wearable glasses available to the team. |
| `field_footage_signal` | `evidence` | Hours of glasses and teleoperation footage plus deployment outcomes available as training data for eventual autonomous machines. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `crossing_action_signal` | `option` | Chosen crossing step (deepen bits OS, deploy glasses/teleop, or deploy autonomous fleet) that robotics and fleet models can treat as an observation. |
| `crossing_stage_state` | `state` | Inferred bits-to-atoms crossing stage passed to robotics, hardware, and vertical-software models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Software-native teams with vertical distribution and trust deploy glasses, teleoperation, and then owned autonomous machines in the field without needing a hardware co-founder, while footage converts into improving autonomous performance.
- **Failure signal:** Software teams remain stuck in bits or stall in partial-autonomy pilots, unable to ship hardware, run a factory, or manage a fleet, repeating earlier failed crossings.
- **Observable metrics:**
  - share of vertical software teams with physical deployments
  - time from bits-only product to first deployed machines
  - hours of glasses and teleoperation footage collected
  - share of physical operations executed at partial or full autonomy
  - share of deployments using off-the-shelf hardware versus custom builds

## Assumptions and limits

- This is a coarse illustrative factored categorical POMDP (schema 2.0, 12 joint states, 12 joint observations, 4 actions), not a 3x3x3 model, an empirical forecast, or a test of the thesis.
- All observation likelihoods, transition probabilities, preferences, priors, habits, and horizon values are hand-set illustrative priors chosen to encode the essay's qualitative mechanisms; they are not fitted or estimated from field data.
- State factors and observation modalities are conditionally independent given the action and joint state by construction (product A and B), which simplifies real-world correlations and omits detailed institutional, financial, and technical constraints.
- Simulation behavior (distinct actions, preference gain, and seed traces) diagnoses the authored matrices under a horizon-1 PyMDP policy with gamma=16 and is not evidence of real-world efficacy; exact traces and metrics belong to generated evidence.
- Custom elements describe domain mechanisms narratively and map them to factors, modalities, actions, or parameters; they are not extra latent variables in the numerical model.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M05/extracted.json`](../../evidence/models/M05/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M05/simulation.json`](../../evidence/models/M05/simulation.json)
- Model evidence summary: [`evidence/models/M05/summary.json`](../../evidence/models/M05/summary.json)
- Active-inference analysis: [`evidence/active_inference/M05.json`](../../evidence/active_inference/M05.json)
- Worked two-step example: [`evidence/worked_examples/M05.json`](../../evidence/worked_examples/M05.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
