<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M02 — Superhuman hardware engineering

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
| Code | `M02` |
| Number | 2 |
| GNN model name | Atoms-in-the-Loop Hardware Studio |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Intelligence Gets Physical |
| Title | Superhuman hardware engineering |
| Contributors | Christian Keil |
| Contributor team | American Dynamism |
| Source heading | Christian Keil, American Dynamism: Superhuman hardware engineering |
| Source | [source anchor](https://www.a16z.news/i/229501557/christian-keil-american-dynamism-superhuman-hardware-engineering) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 2 (M02) — Atoms-in-the-Loop Hardware Studio: six-panel evidence figure](../../manuscript/figures/models/M02.png)

**Model 2 (M02) — Atoms-in-the-Loop Hardware Studio.** Six-panel evidence figure for the Big Idea “Superhuman hardware engineering” (Christian Keil; Intelligence Gets Physical), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M02/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 3 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (4 action slices u0–u3; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_loop_closure(3: decoupled_design/partial_loop/tight_atoms_loop) × s_data_and_process_base(4: sparse_tacit/sparse_codified/rich_tacit/rich_codified); o0–o11 = joint observations over o_physical_readout(3: lossy_feedback/partial_closure_readout/tight_feedback) × o_data_richness(2: sparse_noisy_data/dense_reusable_data) × o_supply_vendor_signal(2: vendor_bottleneck/supply_ready); u0 = Improve simulation and world models; u1 = Build physical test pipeline; u2 = Codify technician process knowledge; u3 = Expand manufacturing and supply capacity. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M02.png) · [vector PDF](../../manuscript/figures/models_pdf/M02.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M02/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M02/simulation.json`. Numbers (M02.1)–(M02.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M02

These equations instantiate the shared family definitions for **M02: Atoms-in-the-Loop Hardware Studio** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_loop_closure (Loop closure, 3 levels)`; `s_data_and_process_base (Data, supply, and process base, 4 levels)`; `o_physical_readout (Physical readout, 3 levels)`; `o_data_richness (Data richness, 2 levels)`; `o_supply_vendor_signal (Supply and vendor signal, 2 levels)`; `u_0 = Improve simulation and world models`; `u_1 = Build physical test pipeline`; `u_2 = Codify technician process knowledge`; `u_3 = Expand manufacturing and supply capacity`

**M02.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 4 actions are `Improve simulation and world models`, `Build physical test pipeline`, `Codify technician process knowledge`, and `Expand manufacturing and supply capacity`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.06531, 0.07182, 0.4967, \ldots, 0.00831, 0.002718) \;[12 entries]
\qquad \text{(M02.1)}
$$

**M02.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.381, 0.1074, 0.1338, \ldots, 0.02028, 0.00572) \;[12 entries]
\qquad \text{(M02.2)}
$$

**M02.3 Expected utility.**

The log-preference vector $C$ ranks the 12 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{11} q_u(o)\,C[o], \qquad C = (-2.2, -1.65, -1.6, -1.05, -0.3, 0.25, 0.3, 0.85, 1.5, 2.05, 2.1, 2.65)
\qquad \text{(M02.3)}
$$

**M02.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{11} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M02.4)}
$$

**M02.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{3} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.38, 0.28, 0.18, 0.16)
\qquad \text{(M02.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o3` — “lossy_feedback × dense_reusable_data × supply_ready” (index 3, C = -1.050); the prior is `D = (0.3810, 0.1074, 0.1338, 0.0378, 0.1385, 0.0391, 0.0487, 0.0137, 0.0577, 0.0163, 0.0203, 0.0057)` and the posterior after that observation is `q0 = (0.0653, 0.0718, 0.4967, 0.1991, 0.0204, 0.0173, 0.0822, 0.0305, 0.0036, 0.0022, 0.0083, 0.0027)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.705. Values are copied from [`evidence/worked_examples/M02.json`](../../evidence/worked_examples/M02.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Improve simulation and world models | (0.168, 0.095, 0.275, 0.113, 0.063, 0.035, 0.097, 0.039, 0.033, 0.018, 0.046, 0.018) | (0.182, 0.088, 0.106, 0.147, 0.085, 0.044, 0.063, 0.091, 0.049, 0.030, 0.043, 0.071) | -0.375 | +0.415 | +0.040 | 0.380 | 3.18e-04 | yes (max \|Δ\| = 1.71e-07) |
| **u1 — Build physical test pipeline** (selected) | (0.026, 0.018, 0.203, 0.109, 0.036, 0.025, 0.276, 0.148, 0.013, 0.009, 0.090, 0.048) | (0.063, 0.058, 0.093, 0.162, 0.048, 0.046, 0.090, 0.165, 0.031, 0.036, 0.068, 0.142) | +0.254 | +0.308 | +0.562 | 0.280 | 0.9923 | yes (max \|Δ\| = 8.82e-08) |
| u2 — Codify technician process knowledge | (0.039, 0.163, 0.106, 0.386, 0.012, 0.049, 0.028, 0.103, 0.008, 0.031, 0.017, 0.060) | (0.117, 0.098, 0.093, 0.210, 0.053, 0.047, 0.052, 0.124, 0.032, 0.033, 0.037, 0.103) | -0.206 | +0.380 | +0.174 | 0.180 | 0.0013 | yes (max \|Δ\| = 1.02e-07) |
| u3 — Expand manufacturing and supply capacity | (0.053, 0.037, 0.332, 0.179, 0.023, 0.016, 0.138, 0.074, 0.014, 0.010, 0.080, 0.042) | (0.090, 0.079, 0.112, 0.195, 0.046, 0.043, 0.072, 0.131, 0.030, 0.032, 0.054, 0.115) | -0.056 | +0.334 | +0.278 | 0.160 | 0.0060 | yes (max \|Δ\| = 2.07e-08) |

Highest policy probability at t = 0: u1 — Build physical test pipeline, `q(π=u1) = 0.9923`, with EU = +0.254, IG = +0.308, and neg-EFE = +0.562 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Build physical test pipeline (matches highest-probability action: yes). Max |Δneg-EFE| = 1.71e-07; max |Δq(π)| = 5.34e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Build physical test pipeline”) and observation `o0` (“lossy_feedback × sparse_noisy_data × vendor_bottleneck”), the predicted next state is `p1 = (0.0262, 0.0180, 0.2026, 0.1090, 0.0364, 0.0249, 0.2759, 0.1481, 0.0128, 0.0086, 0.0898, 0.0476)`, the unnormalized update is `(0.0148, 0.0068, 0.0170, 0.0033, 0.0085, 0.0036, 0.0062, 0.0009, 0.0007, 0.0003, 0.0003, 0.0000)`, and the posterior is `q1 = (0.2363, 0.1090, 0.2720, 0.0533, 0.1361, 0.0580, 0.0984, 0.0147, 0.0117, 0.0043, 0.0055, 0.0006)`. PyMDP's committed `simulation.beliefs[1]` is `(0.2363, 0.1090, 0.2720, 0.0533, 0.1361, 0.0580, 0.0984, 0.0147, 0.0117, 0.0043, 0.0055, 0.0006)`, with maximum absolute error 8.43e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The studio lead cannot see loop closure, data/supply richness, or codification directly: physical feedback arrives late and lossy, partial closure emits lossy readouts 0.36 of the time in o_physical_readout, o_data_richness is noisy about test-data reuse, and vendor bottlenecks can masquerade as design failures. Joint belief spans 12 combinations of s_loop_closure and s_data_and_process_base.

### Epistemic value

Physical test and simulation actions spread joint beliefs across loop and data/supply factors; calibrated simulation from partial closure is informative about whether existing physical evidence can tighten the loop, while codification tests whether tacit knowledge is actually reusable. Exact IG/EU values are generated in evidence from the committed matrices, not hard-coded here.

### Pragmatic value

C_physical_readout=(-1.85,0.05,1.85), C_data_richness=(-0.15,0.45), and C_supply_vendor_signal=(-0.20,0.35) sum across modalities; tight physical feedback with rich reusable data and ready supply is strongly preferred, while lossy feedback is costly. Exact decompositions are generated in evidence.

### Policy reading

Contingent policy should build the physical test pipeline when design is decoupled from atoms, use calibrated simulation when partial closure supplies physical data, codify technician knowledge once processes are repeatable, and expand supply capacity to remove bottlenecks; over-simulation at tight closure and premature codification or supply expansion are risky. Exact seed traces and metrics belong to generated evidence.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 17 variables, 20 connections; horizon 14 steps |
| Action counts (seed 0) | u0 Improve simulation and world models = 0; u1 Build physical test pipeline = 5; u2 Codify technician process knowledge = 4; u3 Expand manufacturing and supply capacity = 5 |
| Distinct actions (of 4, descriptive) | 3 |
| Normalized action entropy | 0.789 |
| Max single-action share | 0.357 |
| Preference gain | +1.398 |
| Mean chosen expected utility (EU) | 0.849 |
| Mean chosen information gain (IG) | 0.346 |
| Mean chosen neg-EFE | 1.195 |
| Policy entropy (normalized mean) | 0.590 |
| Belief entropy, initial → final | 0.639 → 0.431 (reduction +0.208) |
| EFE recomputation max abs error | 3.68e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.357 ≤ 0.8); preference-gain check met (PG +1.398 > 0); EFE-consistency check met (max |Δneg-EFE| 3.68e-07 ≤ 0.01); distinct-actions descriptive = 3/4 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 4) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.357 (met) |
| Normalized action entropy | 0.000 | 0.789 |
| Preference gain (raw nats) | +1.589 | +1.398 |
| Mean chosen EU (raw nats) | 1.108 | 0.849 |
| Mean chosen IG | 0.175 | 0.346 |

Per-model analysis: [`evidence/active_inference/M02.json`](../../evidence/active_inference/M02.json). Recomputed from `evidence/models/M02/extracted.json`, `evidence/models/M02/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.632–0.789 (mean 0.753); preference gain +1.333–+2.515 (mean +1.653); max action share 0.357–0.571 (mean 0.429).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 5 / 4 / 5 | 3 | 0.789 | +1.398 | 0.357 | met |
| 1 | 0 / 5 / 5 / 4 | 3 | 0.789 | +1.644 | 0.357 | met |
| 2 | 0 / 4 / 6 / 4 | 3 | 0.778 | +1.376 | 0.429 | met |
| 3 | 0 / 4 / 6 / 4 | 3 | 0.778 | +1.333 | 0.429 | met |
| 4 | 0 / 1 / 5 / 8 | 3 | 0.632 | +2.515 | 0.571 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Improve simulation and world models | u1 — Build physical test pipeline | u2 — Codify technician process knowledge | u3 — Expand manufacturing and supply capacity |
| --- | ---: | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 196 (84.8%) | 12 (5.2%) | 23 (10.0%) |
| Best-IG grid points | 84 | 7 | 113 | 27 |
| Observed seed-0 action counts | 0 | 5 | 4 | 5 |

`n_optimal_actions = 3/4` (normalized simplex action entropy 0.377); grid-optimal actions: u1 (Build physical test pipeline), u2 (Codify technician process knowledge), u3 (Expand manufacturing and supply capacity); observed seed-0 actions: u1 (Build physical test pipeline), u2 (Codify technician process knowledge), u3 (Expand manufacturing and supply capacity); unused in seed 0: u0 (Improve simulation and world models); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 3 of 4 actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.318 | 0.288 | -0.030 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.722 | 0.629 | -0.093 |
| Preference range `max C - min C` (raw nats) | 5.000 | 4.850 | -0.150 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Frontier models are getting good at hardware design, but the binding challenge is the lossy interface between bits and atoms; whoever closes the tightest design-build-test-iterate loop with atoms in the loop captures material abundance.

### Request or prediction

Keil predicts frontier AI will reach into the physical world and argues that builders need better simulation tools, greater manufacturing and supply-chain capacity, and data pipelines that capture technician process knowledge to close the hardware iteration loop.

### Source excerpt

> Whoever builds the tightest design, build, test, iterate loop, with atoms in the loops, wins — and brings about material abundance, just as the current frontier models brought about digital abundance in 2026.

Source: [Christian Keil, American Dynamism: Superhuman hardware engineering](https://www.a16z.news/i/229501557/christian-keil-american-dynamism-superhuman-hardware-engineering) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Frontier models make hardware design cheaper and faster, but design is only the easy first step.
2. Writing changes from bits to atoms is hard because parts must be procured, custom components manufactured, assemblies brought together, vendors navigated, and all of it done at scale.
3. Reading measurements back into a computer is also hard because the physical world is non-uniform and changing, data is sparse and expensive, processes take time, and customer preferences are qualitative.
4. Better simulation, manufacturing and supply-chain capacity, and data pipelines that capture master-technician process knowledge tighten the loop between digital design and physical evidence.
5. The team that closes the tightest design-build-test-iterate loop with atoms in the loop turns physical iteration into compounding learning and unlocks material abundance.

### Bottleneck

The lossy, slow, and expensive interface between bits and atoms: sparse and costly measurement data, non-uniform physical processes, vendor and manufacturing friction, and tacit process knowledge held only by master technicians.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** Hardware studio engineering lead choosing where to invest the next iteration to tighten the design-build-test-iterate loop with atoms in the loop.
- **Preference (`C`, modality log-preferences):** Joint preference sums modality log-preferences so a joint outcome is preferred according to the sum of its modality outcomes: C_physical_readout=(-1.85, 0.05, 1.85) ranks 0:lossy_feedback < 1:partial_closure_readout < 2:tight_feedback; C_data_richness=(-0.15, 0.45) ranks 0:sparse_noisy_data < 1:dense_reusable_data; C_supply_vendor_signal=(-0.2, 0.35) ranks 0:vendor_bottleneck < 1:supply_ready. Contrasts across modalities encode the stakes of the situation.
- **Dynamics (`B`, factor transitions):** Physical test pipelines put atoms in the loop, calibrated simulation amplifies existing physical evidence from partial closure, codifying technician knowledge and expanding supply capacity make closure repeatable, and over-simulating at maturity drifts from non-uniform atoms. B_loop_closure over ['decoupled_design', 'partial_loop', 'tight_atoms_loop']: u0 Improve simulation and world models: decoupled_design->(0.76, 0.20, 0.04), partial_loop->(0.10, 0.40, 0.50), tight_atoms_loop->(0.14, 0.44, 0.42); u1 Build physical test pipeline: decoupled_design->(0.40, 0.50, 0.10), partial_loop->(0.14, 0.42, 0.44), tight_atoms_loop->(0.10, 0.34, 0.56); u2 Codify technician process knowledge: decoupled_design->(0.82, 0.14, 0.04), partial_loop->(0.06, 0.46, 0.48), tight_atoms_loop->(0.08, 0.34, 0.58); u3 Expand manufacturing and supply capacity: decoupled_design->(0.70, 0.22, 0.08), partial_loop->(0.12, 0.42, 0.46), tight_atoms_loop->(0.06, 0.32, 0.62) B_data_and_process_base over ['sparse_tacit', 'sparse_codified', 'rich_tacit', 'rich_codified']: u0 Improve simulation and world models: sparse_tacit->(0.87, 0.05, 0.08, 0.00), sparse_codified->(0.11, 0.81, 0.01, 0.07), rich_tacit->(0.28, 0.01, 0.67, 0.04), rich_codified->(0.04, 0.26, 0.08, 0.62); u1 Build physical test pipeline: sparse_tacit->(0.30, 0.04, 0.58, 0.08), sparse_codified->(0.05, 0.29, 0.10, 0.56), rich_tacit->(0.07, 0.01, 0.81, 0.11), rich_codified->(0.01, 0.07, 0.14, 0.78); u2 Codify technician process knowledge: sparse_tacit->(0.24, 0.61, 0.04, 0.11), sparse_codified->(0.05, 0.80, 0.01, 0.14), rich_tacit->(0.05, 0.13, 0.23, 0.59), rich_codified->(0.01, 0.17, 0.05, 0.77); u3 Expand manufacturing and supply capacity: sparse_tacit->(0.36, 0.04, 0.54, 0.06), sparse_codified->(0.04, 0.36, 0.06, 0.54), rich_tacit->(0.09, 0.01, 0.81, 0.09), rich_codified->(0.01, 0.09, 0.09, 0.81)
- **Prior (`D`, factor priors):** The joint prior is the product of independent factor priors (renormalized if needed): D_loop_closure=(0.66, 0.24, 0.1) over 0=decoupled_design, 1=partial_loop, 2=tight_atoms_loop; D_data_and_process_base=(0.5772, 0.1628, 0.2028, 0.0572) over 0=sparse_tacit, 1=sparse_codified, 2=rich_tacit, 3=rich_codified, representing the situation's starting point before any observations.
- **Habit (`E`, action prior):** E=(0.38, 0.28, 0.18, 0.16) is a non-uniform habit prior over actions u0=Improve simulation and world models, u1=Build physical test pipeline, u2=Codify technician process knowledge, u3=Expand manufacturing and supply capacity. Habit tilts toward simulation because digital tools are cheaper and more familiar than vendor, procurement, and physical test work.
- **Key tradeoff:** Paying for physical test infrastructure to create atoms-in-the-loop evidence versus using calibrated simulation to amplify partial closure, codifying tacit technician knowledge, and expanding supply capacity; each lever has distinct drift or build-variance failure modes.
- **Horizon:** 14 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_loop_closure` | Loop closure | 3 | decoupled_design / partial_loop / tight_atoms_loop | How tightly design, build, test, and iterate are closed with physical atoms. |
| 1 | `s_data_and_process_base` | Data, supply, and process base | 4 | sparse_tacit / sparse_codified / rich_tacit / rich_codified | Combined availability of test/supply data and codification of technician process knowledge. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_physical_readout` | Physical readout | 3 | lossy_feedback / partial_closure_readout / tight_feedback | Late lossy readout of build-measure-test closure. |
| 1 | `o_data_richness` | Data richness | 2 | sparse_noisy_data / dense_reusable_data | Whether measurements and process data are dense and reusable. |
| 2 | `o_supply_vendor_signal` | Supply and vendor signal | 2 | vendor_bottleneck / supply_ready | Whether vendor friction and manufacturing capacity bottleneck the loop. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Lossy bits-to-atoms interface | `state_mechanism` | Writing changes into parts and reading sparse, non-uniform measurements back into computers is slow and lossy. | A_physical_readout confusion and B_loop_closure partial/slip transitions. |
| Physical test pipeline | `action_lever` | Procuring parts, building assemblies, and instrumenting tests puts atoms into the design loop. | Action u1 and B_loop_closure/B_data_and_process_base transitions from decoupled states. |
| Master-technician tacit knowledge | `resource` | Process knowledge held only by master technicians must be captured in reusable data pipelines. | State factor s_data_and_process_base and action u2 plus B_data_and_process_base transitions. |
| Simulation amplifier | `feedback` | Calibrated simulation and world models amplify existing physical evidence once a partial loop exists. | B_loop_closure under u0 moves partial_loop strongly to tight_atoms_loop. |
| Vendor/procurement bottleneck | `constraint` | Compatible-part procurement, custom manufacturing, vendor navigation, and supply throughput constrain builds. | B_data_and_process_base under u3 and A_supply_vendor_signal. |
| Build variance | `failure_mode` | Real-world non-uniformity and changing processes make physical tests noisy and occasionally regress tight loops. | B_loop_closure u1 slip from tight_atoms_loop and A_physical_readout failure leakage. |
| Atoms-in-the-loop win condition | `threshold` | Whoever builds the tightest design-build-test-iterate loop with atoms in it captures material abundance. | s_loop_closure tight_atoms_loop and high C_physical_readout weight. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Improve simulation and world models | Invest in digital simulation calibrated by existing physical evidence. |
| 1 | Build physical test pipeline | Procure parts, assemble tests, and measure real-world behavior faster. |
| 2 | Codify technician process knowledge | Capture master-technician know-how in reusable data pipelines. |
| 3 | Expand manufacturing and supply capacity | Grow supply-chain and manufacturing throughput around the studio. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Christian Keil's claim that frontier models make hardware design easier but the binding constraint is the lossy bits-to-atoms interface: procuring compatible parts, manufacturing custom components, assembling complex systems, navigating vendors at scale, and reading sparse, expensive, non-uniform, time-delayed or qualitative physical measurements back into computers. It models a studio lead choosing simulation/world models, a physical test pipeline, or process-knowledge and supply-chain codification; it abstracts away specific vendor networks, part lead times, technician training, and product-market fit. In v6 the model is a factored categorical POMDP with state factors s_loop_closure (3 levels: decoupled_design, partial_loop, tight_atoms_loop), s_data_and_process_base (4 levels: sparse_tacit, sparse_codified, rich_tacit, rich_codified), observation modalities o_physical_readout (3 levels), o_data_richness (2 levels), o_supply_vendor_signal (2 levels), and actions u0=Improve simulation and world models, u1=Build physical test pipeline, u2=Codify technician process knowledge, u3=Expand manufacturing and supply capacity.

### Modeling choices

- The decision maker is a hardware studio engineering lead choosing among simulation, physical test infrastructure, codification, and supply expansion, matching the essay's loop-closure prescription.
- Two state factors separate loop closure (3) and a combined data/supply/process-codification base (4: sparse/rich crossed with tacit/codified), giving 12 joint states while preserving why physical data and process knowledge are distinct constraints.
- Three modalities separate physical readout (3), data richness (2), and vendor-supply signal (2) for 12 joint observations so noisy tests and supply friction can be distinguished from closure.
- Four actions distinguish simulation, physical test pipeline, codifying technician knowledge, and expanding manufacturing capacity because the essay names each as a different constraint on the loop.
- C weights tight physical feedback, D starts mostly decoupled, and E tilts toward simulation; the factored lens exposes cross-factor dependencies, while it omits specific vendor networks, part lead times, and product-market fit.

### Parameter rationale

- Observation confusions are authored illustrative priors: o_physical_readout maps state (0, 0) to (0.74, 0.20, 0.06) and state (2, 3) to (0.05, 0.20, 0.75); o_data_richness maps state (0, 0) to (0.88, 0.12) and state (2, 3) to (0.12, 0.88); o_supply_vendor_signal maps state (0, 0) to (0.86, 0.14) and state (2, 3) to (0.14, 0.86). These A matrices define 3 conditionally independent modalities across 2 factors and are hand-set, never fitted or estimated numbers.
- Transition mechanisms are hand-authored: B_loop_closure action 0 sends level0->(0.76, 0.20, 0.04) and level2->(0.14, 0.44, 0.42), action 1 sends level0->(0.40, 0.50, 0.10) and level2->(0.10, 0.34, 0.56); B_data_and_process_base action 0 sends level0->(0.87, 0.05, 0.08, 0.00) and level3->(0.04, 0.26, 0.08, 0.62), action 1 sends level0->(0.30, 0.04, 0.58, 0.08) and level3->(0.01, 0.07, 0.14, 0.78). Each controlled B tensor uses action slices with rows next state and columns previous state and is an illustrative prior, not estimated data.
- Preference stakes use C_physical_readout=(-1.85, 0.05, 1.85) C_data_richness=(-0.15, 0.45) C_supply_vendor_signal=(-0.2, 0.35); D_loop_closure=(0.66, 0.24, 0.1) D_data_and_process_base=(0.5772, 0.1628, 0.2028, 0.0572); E=(0.38, 0.28, 0.18, 0.16). These are authored illustrative log-preferences, priors, and habits, not fitted numbers.
- The factored model has 2 state factors (12 joint states), 3 observation modalities (12 joint observations), 4 actions, and horizon 14; the 3x3x3 flat lens is intentionally replaced to expose cross-factor mechanisms, while still being an illustrative coarse model, not an empirical forecast.

### Empirical anchors

- Iteration cycle time and cost from design edit to verified physical test, which could calibrate the B transitions and horizon.
- Share of builds that pass first physical test and rate of test failures returning usable measurement data, which inform A misclassification and u1 transition probabilities.
- Coverage of test data and master-technician process knowledge captured in reusable pipelines, which could validate the codification u2 mechanism.
- Supplier lead times, compatible-part availability, and custom-component yield measured across builds, anchoring the bits-to-atoms friction assumed in B.

### Rival explanations

- Tighter design-build-test loops may come mainly from modular off-the-shelf hardware and supplier ecosystems rather than in-studio test pipelines or codified technician knowledge.
- Simulation may substitute for physical testing faster than the model allows, especially where physics models are mature and physical variance is small.
- Organizational integration (vendor management, procurement, cross-functional teams) rather than technical loop closure may be the true bottleneck.

### Policy reading

The model implies investing in physical test infrastructure to put atoms in the loop, using calibrated simulation to turn partial physical evidence into tighter closure, codifying technician knowledge to make the loop repeatable, and expanding supply capacity where vendor friction binds. It cautions against over-simulation at maturity and premature codification or supply expansion. These implications weaken if simulation fidelity substitutes for physical testing, if supplier ecosystems supply reusable test data, or if organizational integration dominates technical closure.

### Revision conditions

- If empirical loop studies show simulation alone reliably closes physical feedback gaps, revise the B simulation-drift and physical-test-entry assumptions.
- If partial closure is observationally easy to identify in real test logs, reduce the A overlap between o0, o1, and o2.
- If supply-chain capacity is the dominant bottleneck across many hardware sectors, reweight or split u2 and revise the D prior.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `design_candidate_signal` | `information` | AI-generated hardware design, simulation result, or proposed design change observed as the current digital design state. |
| `physical_test_feedback` | `evidence` | Build outcomes, measurement data, vendor constraints, and supply-chain throughput observed from the physical side of the loop. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `loop_closure_investment` | `option` | Three-level investment choice (simulation, physical test pipeline, or process codification) that downstream factory and supply models can treat as an observation. |
| `loop_closure_stage` | `state` | Inferred stage of the design-build-test-iterate loop passed to manufacturing, supply-chain, and robotics models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Design-build-test-iterate cycle time and cost fall while physical builds succeed more often, because rich test data, simulation, and captured process knowledge feed back into design at scale.
- **Failure signal:** Design tools improve but physical iteration remains slow and lossy, measurement data stays sparse, process knowledge remains tacit with master technicians, and loop closure stalls.
- **Observable metrics:**
  - iteration cycle time from design change to verified physical test
  - cost per physical build and test iteration
  - share of test measurements captured in reusable data pipelines
  - first-pass physical build success rate
  - share of master-technician process knowledge documented

## Assumptions and limits

- This is a coarse illustrative factored categorical POMDP (schema 2.0, 12 joint states, 12 joint observations, 4 actions), not a 3x3x3 model, an empirical forecast, or a test of the thesis.
- All observation likelihoods, transition probabilities, preferences, priors, habits, and horizon values are hand-set illustrative priors chosen to encode the essay's qualitative mechanisms; they are not fitted or estimated from field data.
- State factors and observation modalities are conditionally independent given the action and joint state by construction (product A and B), which simplifies real-world correlations and omits detailed institutional, financial, and technical constraints.
- Simulation behavior (distinct actions, preference gain, and seed traces) diagnoses the authored matrices under a horizon-1 PyMDP policy with gamma=16 and is not evidence of real-world efficacy; exact traces and metrics belong to generated evidence.
- Custom elements describe domain mechanisms narratively and map them to factors, modalities, actions, or parameters; they are not extra latent variables in the numerical model.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M02/extracted.json`](../../evidence/models/M02/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M02/simulation.json`](../../evidence/models/M02/simulation.json)
- Model evidence summary: [`evidence/models/M02/summary.json`](../../evidence/models/M02/summary.json)
- Active-inference analysis: [`evidence/active_inference/M02.json`](../../evidence/active_inference/M02.json)
- Worked two-step example: [`evidence/worked_examples/M02.json`](../../evidence/worked_examples/M02.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
