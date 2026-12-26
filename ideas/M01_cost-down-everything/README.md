<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M01 — Cost down everything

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
| Code | `M01` |
| Number | 1 |
| GNN model name | Cost-Down Learning Curve |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Intelligence Gets Physical |
| Title | Cost down everything |
| Contributors | Jess Leão |
| Contributor team | American Dynamism |
| Source heading | Jess Leão, American Dynamism: Cost down everything |
| Source | [source anchor](https://www.a16z.news/i/229501557/jess-leao-american-dynamism-cost-down-everything) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prescription` |
| Call to builders | no |

## Figure

![Model 1 (M01) — Cost-Down Learning Curve: six-panel evidence figure](../../manuscript/figures/models/M01.png)

**Model 1 (M01) — Cost-Down Learning Curve.** Six-panel evidence figure for the Big Idea “Cost down everything” (Jess Leão; Intelligence Gets Physical), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M01/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 3 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (4 action slices u0–u3; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_cost_stage(3: early_expensive/scaling_proven/mature_low_cost) × s_scale_and_integration(4: thin_outsourced/thin_integrated/committed_outsourced/committed_integrated); o0–o11 = joint observations over o_cost_readout(3: high_cost_pressure/ambiguous_decline/low_cost_equilibrium) × o_learning_signal(2: noisy_unproven/measured_learning) × o_supply_margin(2: supplier_rent_paid/inhouse_margin_gain); u0 = Pilot and simplify; u1 = Commit volume; u2 = Verticalize supply; u3 = Automate floor. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M01.png) · [vector PDF](../../manuscript/figures/models_pdf/M01.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M01/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M01/simulation.json`. Numbers (M01.1)–(M01.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M01

These equations instantiate the shared family definitions for **M01: Cost-Down Learning Curve** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_cost_stage (Cost-down stage, 3 levels)`; `s_scale_and_integration (Scale and integration base, 4 levels)`; `o_cost_readout (Cost readout, 3 levels)`; `o_learning_signal (Learning signal, 2 levels)`; `o_supply_margin (Supply margin signal, 2 levels)`; `u_0 = Pilot and simplify`; `u_1 = Commit volume`; `u_2 = Verticalize supply`; `u_3 = Automate floor`

**M01.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 4 actions are `Pilot and simplify`, `Commit volume`, `Verticalize supply`, and `Automate floor`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.2759, 0.03446, 0.252, \ldots, 0.01956, 0.0008164) \;[12 entries]
\qquad \text{(M01.1)}
$$

**M01.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.286, 0.0715, 0.154, \ldots, 0.042, 0.0105) \;[12 entries]
\qquad \text{(M01.2)}
$$

**M01.3 Expected utility.**

The log-preference vector $C$ ranks the 12 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{11} q_u(o)\,C[o], \qquad C = (-2.75, -2.2, -2.2, -1.65, -0.4, 0.15, 0.15, 0.7, 2, 2.55, 2.55, 3.1)
\qquad \text{(M01.3)}
$$

**M01.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{11} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M01.4)}
$$

**M01.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{3} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.28, 0.34, 0.2, 0.18)
\qquad \text{(M01.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o2` — “high_cost_pressure × measured_learning × supplier_rent_paid” (index 2, C = -2.200); the prior is `D = (0.2860, 0.0715, 0.1540, 0.0385, 0.1560, 0.0390, 0.0840, 0.0210, 0.0780, 0.0195, 0.0420, 0.0105)` and the posterior after that observation is `q0 = (0.2759, 0.0345, 0.2520, 0.0216, 0.1991, 0.0164, 0.1289, 0.0083, 0.0408, 0.0022, 0.0196, 0.0008)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.683. Values are copied from [`evidence/worked_examples/M01.json`](../../evidence/worked_examples/M01.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Pilot and simplify | (0.166, 0.027, 0.124, 0.018, 0.248, 0.038, 0.176, 0.025, 0.094, 0.013, 0.061, 0.008) | (0.205, 0.051, 0.090, 0.027, 0.173, 0.046, 0.132, 0.043, 0.078, 0.025, 0.093, 0.037) | -0.359 | +0.337 | -0.022 | 0.280 | 7.01e-05 | yes (max \|Δ\| = 5.42e-08) |
| u1 — Commit volume | (0.040, 0.009, 0.283, 0.061, 0.032, 0.007, 0.218, 0.044, 0.034, 0.007, 0.223, 0.042) | (0.158, 0.051, 0.089, 0.034, 0.123, 0.043, 0.134, 0.055, 0.065, 0.026, 0.147, 0.074) | +0.021 | +0.417 | +0.438 | 0.340 | 0.1340 | yes (max \|Δ\| = 2.29e-07) |
| **u2 — Verticalize supply** (selected) | (0.048, 0.146, 0.045, 0.133, 0.048, 0.145, 0.042, 0.123, 0.039, 0.115, 0.030, 0.087) | (0.098, 0.117, 0.046, 0.067, 0.080, 0.106, 0.068, 0.109, 0.045, 0.069, 0.066, 0.128) | +0.158 | +0.429 | +0.588 | 0.200 | 0.8641 | yes (max \|Δ\| = 2.03e-07) |
| u3 — Automate floor | (0.123, 0.143, 0.109, 0.123, 0.076, 0.087, 0.059, 0.066, 0.060, 0.067, 0.042, 0.046) | (0.165, 0.116, 0.062, 0.056, 0.111, 0.089, 0.076, 0.075, 0.053, 0.049, 0.067, 0.080) | -0.255 | +0.464 | +0.209 | 0.180 | 0.0018 | yes (max \|Δ\| = 1.77e-07) |

Highest policy probability at t = 0: u2 — Verticalize supply, `q(π=u2) = 0.8641`, with EU = +0.158, IG = +0.429, and neg-EFE = +0.588 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Verticalize supply (matches highest-probability action: yes). Max |Δneg-EFE| = 1.77e-07; max |Δq(π)| = 2.29e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Verticalize supply”) and observation `o0` (“high_cost_pressure × noisy_unproven × supplier_rent_paid”), the predicted next state is `p1 = (0.0479, 0.1457, 0.0449, 0.1333, 0.0484, 0.1453, 0.0417, 0.1227, 0.0389, 0.1147, 0.0298, 0.0867)`, the unnormalized update is `(0.0259, 0.0221, 0.0166, 0.0116, 0.0088, 0.0062, 0.0029, 0.0015, 0.0016, 0.0008, 0.0003, 0.0001)`, and the posterior is `q1 = (0.2629, 0.2247, 0.1690, 0.1179, 0.0895, 0.0635, 0.0293, 0.0153, 0.0166, 0.0077, 0.0028, 0.0007)`. PyMDP's committed `simulation.beliefs[1]` is `(0.2629, 0.2247, 0.1690, 0.1179, 0.0895, 0.0635, 0.0293, 0.0153, 0.0166, 0.0077, 0.0028, 0.0007)`, with maximum absolute error 2.40e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The program lead cannot directly observe cost-down stage, volume commitment, or industrial integration; the emerging-decline readout in o_cost_readout is ambiguous across early, scaling, and mature states, o_learning_signal confuses pilot noise with measured learning, and supplier-margin signals lag verticalization. Joint belief over 12 combinations of s_cost_stage and s_scale_and_integration must be updated from three observation modalities.

### Epistemic value

Actions spread joint beliefs differently across cost-stage, volume, and integration factors; pilot-and-simplify probes learning and simplifies design, commit-volume tests whether volume actually reveals a learning rate, verticalize-supply exposes margin effects, and automate-floor reveals whether a mature base holds. Exact IG/EU decompositions and t=0/t=1 worked values are generated from the committed matrices in evidence, not hard-coded here.

### Pragmatic value

C_cost_readout=(-2.50,-0.15,2.25), C_learning_signal=(-0.10,0.45), and C_supply_margin=(-0.15,0.40) sum across modalities, so joint preference strongly values low-cost equilibrium with measured learning and in-house margin gains. Priors D and habit E are illustrative; exact numeric decompositions are in generated evidence.

### Policy reading

Contingent policy should pilot and simplify when early-expensive learning is unproven, commit volume when scaling is credible, verticalize when supplier rents dominate without maturity, and automate only when a mature integrated base exists; repeated piloting at scale erodes value. This is illustrative and breaks down when supplier markets are flexible or strategic urgency overrides learning-curve waits. Exact seed traces and metrics belong to generated evidence.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 17 variables, 20 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Pilot and simplify = 0; u1 Commit volume = 9; u2 Verticalize supply = 2; u3 Automate floor = 1 |
| Distinct actions (of 4, descriptive) | 3 |
| Normalized action entropy | 0.520 |
| Max single-action share | 0.750 |
| Preference gain | +1.037 |
| Mean chosen expected utility (EU) | 0.977 |
| Mean chosen information gain (IG) | 0.357 |
| Mean chosen neg-EFE | 1.334 |
| Policy entropy (normalized mean) | 0.503 |
| Belief entropy, initial → final | 0.733 → 0.746 (reduction -0.013) |
| EFE recomputation max abs error | 4.50e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.750 ≤ 0.8); preference-gain check met (PG +1.037 > 0); EFE-consistency check met (max |Δneg-EFE| 4.50e-07 ≤ 0.01); distinct-actions descriptive = 3/4 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 4) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.750 (met) |
| Normalized action entropy | 0.000 | 0.520 |
| Preference gain (raw nats) | +1.077 | +1.037 |
| Mean chosen EU (raw nats) | 1.038 | 0.977 |
| Mean chosen IG | 0.123 | 0.357 |

Per-model analysis: [`evidence/active_inference/M01.json`](../../evidence/active_inference/M01.json). Recomputed from `evidence/models/M01/extracted.json`, `evidence/models/M01/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.520–0.692 (mean 0.584); preference gain +1.037–+2.800 (mean +1.891); max action share 0.583–0.750 (mean 0.683).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 9 / 2 / 1 | 3 | 0.520 | +1.037 | 0.750 | met |
| 1 | 0 / 9 / 1 / 2 | 3 | 0.520 | +2.025 | 0.750 | met |
| 2 | 0 / 8 / 1 / 3 | 3 | 0.594 | +1.812 | 0.667 | met |
| 3 | 0 / 8 / 1 / 3 | 3 | 0.594 | +1.779 | 0.667 | met |
| 4 | 0 / 7 / 2 / 3 | 3 | 0.692 | +2.800 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Pilot and simplify | u1 — Commit volume | u2 — Verticalize supply | u3 — Automate floor |
| --- | ---: | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 2 (0.9%) | 187 (81.0%) | 39 (16.9%) | 3 (1.3%) |
| Best-IG grid points | 26 | 110 | 3 | 92 |
| Observed seed-0 action counts | 0 | 9 | 2 | 1 |

`n_optimal_actions = 4/4` (normalized simplex action entropy 0.410); grid-optimal actions: u0 (Pilot and simplify), u1 (Commit volume), u2 (Verticalize supply), u3 (Automate floor); observed seed-0 actions: u1 (Commit volume), u2 (Verticalize supply), u3 (Automate floor); unused in seed 0: u0 (Pilot and simplify); grid-optimal actions never observed (unexercised key actions): u0 (Pilot and simplify); observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 3 of 4 actions in its seed-0 rollout; the unused action is policy-optimal on part of the belief simplex but unexercised at seed 0, while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.269 | 0.177 | -0.092 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.759 | 0.637 | -0.122 |
| Preference range `max C - min C` (raw nats) | 4.000 | 5.850 | +1.850 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Recorded criteria were not met under 4 of 7 seed-0 one-factor perturbations:

- `a_mix_uniform_0.2`: lost `max_action_share` (action counts `0 / 10 / 2 / 0`, distinct actions 2, max share 0.833, preference gain +0.776).
- `b_mix_uniform_0.2`: lost `max_action_share` (action counts `0 / 10 / 2 / 0`, distinct actions 2, max share 0.833, preference gain +0.929).
- `c_scale_0.5`: lost `max_action_share` (action counts `0 / 11 / 1 / 0`, distinct actions 2, max share 0.917, preference gain +0.519).
- `gamma_8`: lost `max_action_share` (action counts `0 / 11 / 1 / 0`, distinct actions 2, max share 0.917, preference gain +1.037).

The other 3 perturbation(s) preserved the recorded criteria. This is a selected one-factor fragility screen, not a global sensitivity analysis or posterior predictive check; see [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Hardware categories from interceptors to reactors become abundant only when builders drive unit cost down aggressively, compress hardware into cheaper designs, and commit enough production volume for learning curves to compound.

### Request or prediction

Builders should question every requirement, delete parts, swap and verticalize components, automate, and commit to volume so that expensive hardware categories reach low-cost, large-scale production.

### Source excerpt

> SpaceX taught us a lesson with Starlink: cost down matters.

Source: [Jess Leão, American Dynamism: Cost down everything](https://www.a16z.news/i/229501557/jess-leao-american-dynamism-cost-down-everything) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Requirements are interrogated and nonessential parts are deleted or swapped, lowering bill-of-materials cost.
2. Vertical integration and automation remove supplier margins and labor steps from the production process.
3. Enough volume is committed for cumulative production to move down the learning curve.
4. Lower unit costs expand demand and make previously uneconomic hardware categories deployable at scale.

### Bottleneck

Committing enough volume to move down the learning curve before unit costs have fallen, across categories such as interceptors, motors, satellites, and reactors.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** Hardware program lead choosing how aggressively to industrialize a hardware category across piloting, volume commitment, and verticalization/automation.
- **Preference (`C`, modality log-preferences):** Joint preference sums modality log-preferences so a joint outcome is preferred according to the sum of its modality outcomes: C_cost_readout=(-2.5, -0.15, 2.25) ranks 0:high_cost_pressure < 1:ambiguous_decline < 2:low_cost_equilibrium; C_learning_signal=(-0.1, 0.45) ranks 0:noisy_unproven < 1:measured_learning; C_supply_margin=(-0.15, 0.4) ranks 0:supplier_rent_paid < 1:inhouse_margin_gain. Contrasts across modalities encode the stakes of the situation.
- **Dynamics (`B`, factor transitions):** Pilot-and-simplify proves a learning rate and simplifies the design, committing volume moves cumulative output down the learning curve, verticalizing removes supplier rents, and premature automation locks in an unproven design; repeated pilots without committed volume erode scale. B_cost_stage over ['early_expensive', 'scaling_proven', 'mature_low_cost']: u0 Pilot and simplify: early_expensive->(0.46, 0.46, 0.08), scaling_proven->(0.18, 0.56, 0.26), mature_low_cost->(0.06, 0.34, 0.60); u1 Commit volume: early_expensive->(0.62, 0.30, 0.08), scaling_proven->(0.08, 0.32, 0.60), mature_low_cost->(0.05, 0.20, 0.75); u2 Verticalize supply: early_expensive->(0.56, 0.34, 0.10), scaling_proven->(0.12, 0.42, 0.46), mature_low_cost->(0.04, 0.18, 0.78); u3 Automate floor: early_expensive->(0.74, 0.20, 0.06), scaling_proven->(0.18, 0.46, 0.36), mature_low_cost->(0.04, 0.14, 0.82) B_scale_and_integration over ['thin_outsourced', 'thin_integrated', 'committed_outsourced', 'committed_integrated']: u0 Pilot and simplify: thin_outsourced->(0.77, 0.05, 0.17, 0.01), thin_integrated->(0.08, 0.74, 0.02, 0.16), committed_outsourced->(0.26, 0.02, 0.68, 0.04), committed_integrated->(0.03, 0.25, 0.07, 0.65); u1 Commit volume: thin_outsourced->(0.16, 0.02, 0.74, 0.08), thin_integrated->(0.01, 0.17, 0.06, 0.76), committed_outsourced->(0.05, 0.01, 0.85, 0.09), committed_integrated->(0.00, 0.06, 0.07, 0.87); u2 Verticalize supply: thin_outsourced->(0.23, 0.63, 0.04, 0.10), thin_integrated->(0.04, 0.82, 0.01, 0.13), committed_outsourced->(0.03, 0.09, 0.24, 0.64), committed_integrated->(0.01, 0.11, 0.04, 0.84); u3 Automate floor: thin_outsourced->(0.45, 0.45, 0.05, 0.05), thin_integrated->(0.11, 0.79, 0.01, 0.09), committed_outsourced->(0.05, 0.05, 0.45, 0.45), committed_integrated->(0.01, 0.09, 0.11, 0.79)
- **Prior (`D`, factor priors):** The joint prior is the product of independent factor priors (renormalized if needed): D_cost_stage=(0.55, 0.3, 0.15) over 0=early_expensive, 1=scaling_proven, 2=mature_low_cost; D_scale_and_integration=(0.52, 0.13, 0.28, 0.07) over 0=thin_outsourced, 1=thin_integrated, 2=committed_outsourced, 3=committed_integrated, representing the situation's starting point before any observations.
- **Habit (`E`, action prior):** E=(0.28, 0.34, 0.2, 0.18) is a non-uniform habit prior over actions u0=Pilot and simplify, u1=Commit volume, u2=Verticalize supply, u3=Automate floor. Habit leans toward volume commitment and piloting, reflecting the manufacturing culture that internalized volume-led learning curves while still needing proof.
- **Key tradeoff:** Cheap pilot proof and design simplification versus irreversible volume commitment, supplier verticalization, and automation timing; ambiguous cost-decline readouts can hide whether the learning rate is real.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_cost_stage` | Cost-down stage | 3 | early_expensive / scaling_proven / mature_low_cost | Program position on the cost-down learning curve. |
| 1 | `s_scale_and_integration` | Scale and integration base | 4 | thin_outsourced / thin_integrated / committed_outsourced / committed_integrated | Combined volume commitment and industrial integration state: thin or committed volume crossed with outsourced or integrated/automated production. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_cost_readout` | Cost readout | 3 | high_cost_pressure / ambiguous_decline / low_cost_equilibrium | Noisy unit-cost trajectory readout with ambiguous decline. |
| 1 | `o_learning_signal` | Learning signal | 2 | noisy_unproven / measured_learning | Whether production experience yields a measurable learning rate. |
| 2 | `o_supply_margin` | Supply margin signal | 2 | supplier_rent_paid / inhouse_margin_gain | Whether supplier rents or in-house integration drive margin. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Learning-rate threshold | `threshold` | Cumulative production volume must cross a threshold before unit cost visibly declines; below it pilots look inconclusive. | Encoded in B_cost_stage transitions to mature_low_cost and the B_learning_signal readout. |
| Delete-and-swap simplification | `action_lever` | Questioning requirements and deleting or swapping components lowers bill-of-materials cost before automation. | Maps to action u0 Pilot and simplify and its B_cost_stage/B_scale_and_integration transitions. |
| Volume commitment irreversibility | `constraint` | Large production orders lock capital and supplier tooling; premature volume cannot be recalled cheaply if the learning rate is unproven. | B_scale_and_integration moves thin_volume to committed_volume under u1 while B_cost_stage u1 from early_expensive retains high stay probability. |
| Supplier-rent elimination | `incentive` | Verticalization removes supplier margins and exposes in-house margin gains. | B_scale_and_integration under u2 and the B_supply_margin observation signal. |
| Transient supplier/mix distortion | `observation_signal` | Temporary supplier pricing or product-mix shifts can mimic a durable cost decline. | A_cost_readout emits ambiguous_decline across many state combinations. |
| Defense cost asymmetry | `failure_mode` | Expensive interceptors fired at cheap drones illustrate the strategic penalty of high unit cost. | Large negative C_cost_readout weight on high_cost_pressure and prior mass on early_expensive. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Pilot and simplify | Run a small proof batch while questioning requirements and deleting/swapping parts. |
| 1 | Commit volume | Place a large enough order for cumulative learning to cut cost. |
| 2 | Verticalize supply | Bring key supplier steps in-house to remove supplier margins. |
| 3 | Automate floor | Automate production steps once the design and volume base justify it. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Jess Leão's cost-down prescription: Starlink terminals falling from $3,000 to a $599 unsubsidized price, battery-pack cost declines, the Ukraine interceptor-versus-drone cost asymmetry, and the playbook of questioning requirements, deleting/swapping parts, verticalizing, automating, and committing enough volume for the learning curve. It models a program lead choosing among a cheap pilot, volume commitment, and verticalization/automation under ambiguous cost readouts; it abstracts away specific hardware categories, supplier contracts, design-for-manufacture steps, and aggregate demand feedback. In v6 the model is a factored categorical POMDP with state factors s_cost_stage (3 levels: early_expensive, scaling_proven, mature_low_cost), s_scale_and_integration (4 levels: thin_outsourced, thin_integrated, committed_outsourced, committed_integrated), observation modalities o_cost_readout (3 levels), o_learning_signal (2 levels), o_supply_margin (2 levels), and actions u0=Pilot and simplify, u1=Commit volume, u2=Verticalize supply, u3=Automate floor.

### Modeling choices

- The decision maker is a hardware program lead allocating the next industrialization move because the essay prescribes a builder playbook across cost-down levers.
- Two state factors separate cost-down stage (3) and a combined scale-and-integration base (4: thin/committed volume crossed with outsourced/integrated base), giving 12 joint states without exceeding the 2-factor renderer limit while preserving volume/integration interactions.
- Three observation modalities separate cost readout (3), learning signal (2), and supply margin (2), yielding 12 joint observations so ambiguous decline and supplier-margin signals can conflict.
- Four actions distinguish pilot-and-simplify, commit-volume, verticalize-supply, and automate-floor because the essay treats design simplification, volume, verticalization, and automation as distinct levers with different timing.
- C adds modality log-preferences with heavy cost pressure penalties, D is a product of factor priors, and E is a non-uniform habit prior over four actions; the factored lens makes side effects and cross-factor readouts explicit, though it omits detailed manufacturing process models.

### Parameter rationale

- Observation confusions are authored illustrative priors: o_cost_readout maps state (0, 0) to (0.71, 0.25, 0.04) and state (2, 3) to (0.04, 0.19, 0.77); o_learning_signal maps state (0, 0) to (0.87, 0.13) and state (2, 3) to (0.11, 0.89); o_supply_margin maps state (0, 0) to (0.88, 0.12) and state (2, 3) to (0.18, 0.82). These A matrices define 3 conditionally independent modalities across 2 factors and are hand-set, never fitted or estimated numbers.
- Transition mechanisms are hand-authored: B_cost_stage action 0 sends level0->(0.46, 0.46, 0.08) and level2->(0.06, 0.34, 0.60), action 1 sends level0->(0.62, 0.30, 0.08) and level2->(0.05, 0.20, 0.75); B_scale_and_integration action 0 sends level0->(0.77, 0.05, 0.17, 0.01) and level3->(0.03, 0.25, 0.07, 0.65), action 1 sends level0->(0.16, 0.02, 0.74, 0.08) and level3->(0.00, 0.06, 0.07, 0.87). Each controlled B tensor uses action slices with rows next state and columns previous state and is an illustrative prior, not estimated data.
- Preference stakes use C_cost_readout=(-2.5, -0.15, 2.25) C_learning_signal=(-0.1, 0.45) C_supply_margin=(-0.15, 0.4); D_cost_stage=(0.55, 0.3, 0.15) D_scale_and_integration=(0.52, 0.13, 0.28, 0.07); E=(0.28, 0.34, 0.2, 0.18). These are authored illustrative log-preferences, priors, and habits, not fitted numbers.
- The factored model has 2 state factors (12 joint states), 3 observation modalities (12 joint observations), 4 actions, and horizon 12; the 3x3x3 flat lens is intentionally replaced to expose cross-factor mechanisms, while still being an illustrative coarse model, not an empirical forecast.

### Empirical anchors

- Unit cost per unit and cumulative production volume by program quarter, allowing learning-curve slopes to be estimated against the model's s0/s1/s2 ordering.
- Bill-of-materials composition and supplier-mix changes, which could distinguish a transient o1 cost decline from a durable learning-rate improvement.
- Capital committed to production tooling and automation, plus utilization and changeover cost, measuring lock-in and reversal risks in B.
- Cost readout decomposition (material, labor, overhead, pricing/mix) to test how often o1 is ambiguous across early, scaling, and mature stages.

### Rival explanations

- Cost declines may be driven mainly by exogenous commodity prices or foreign supply competition rather than learning-by-doing and committed volume.
- Vertical integration and automation may raise fixed cost and reduce flexibility so much that they dominate volume learning in some hardware categories.
- A firm may rationally choose to buy from suppliers rather than own volume commitments, a strategy the three-lever action set cannot represent.

### Policy reading

The model recommends a staged but non-monotone cost-down policy: probe and simplify when early-expensive, commit volume once learning is credible, verticalize to capture supplier margins, and automate only at maturity. It warns that ambiguous cost-decline signals and premature automation can lock in an expensive design. Implications break down under flexible supplier contracting, exogenous commodity swings, or defense urgency that justifies capacity before costs fall.

### Revision conditions

- If empirical cost decompositions show emerging declines are rarely informative or are explained by commodity cycles, revise the A confusions and the value of pilot probes.
- If volume commitments fail to produce learning-curve slopes in some hardware categories, revise the B scaling mechanism and the prior over learning rates.
- If automation often improves flexibility rather than locking in bad designs, revise the B automation backfire structure and the C stakes.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `chemical_supply_signal` | `state` | Upstream observation of component, material, or supply-chain readiness that constrains production cost. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `production_volume_commitment` | `option` | A three-level commitment signal (pilot, volume, verticalize) that downstream factory and supply models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Unit cost falls materially as cumulative production volume rises, and the cost decline unlocks demand that was previously uneconomic.
- **Failure signal:** Unit costs plateau or rise despite volume commitments, or the program remains trapped in small pilots without reaching a lower-cost regime.
- **Observable metrics:**
  - unit cost per unit produced
  - cumulative production volume
  - share of production steps automated or verticalized

## Assumptions and limits

- This is a coarse illustrative factored categorical POMDP (schema 2.0, 12 joint states, 12 joint observations, 4 actions), not a 3x3x3 model, an empirical forecast, or a test of the thesis.
- All observation likelihoods, transition probabilities, preferences, priors, habits, and horizon values are hand-set illustrative priors chosen to encode the essay's qualitative mechanisms; they are not fitted or estimated from field data.
- State factors and observation modalities are conditionally independent given the action and joint state by construction (product A and B), which simplifies real-world correlations and omits detailed institutional, financial, and technical constraints.
- Simulation behavior (distinct actions, preference gain, and seed traces) diagnoses the authored matrices under a horizon-1 PyMDP policy with gamma=16 and is not evidence of real-world efficacy; exact traces and metrics belong to generated evidence.
- Custom elements describe domain mechanisms narratively and map them to factors, modalities, actions, or parameters; they are not extra latent variables in the numerical model.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M01/extracted.json`](../../evidence/models/M01/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M01/simulation.json`](../../evidence/models/M01/simulation.json)
- Model evidence summary: [`evidence/models/M01/summary.json`](../../evidence/models/M01/summary.json)
- Active-inference analysis: [`evidence/active_inference/M01.json`](../../evidence/active_inference/M01.json)
- Worked two-step example: [`evidence/worked_examples/M01.json`](../../evidence/worked_examples/M01.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
