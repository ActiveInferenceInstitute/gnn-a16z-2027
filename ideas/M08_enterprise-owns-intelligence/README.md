<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M08 — In 2027, enterprises will take back ownership of their intelligence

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
| Code | `M08` |
| Number | 8 |
| GNN model name | Sovereign Enterprise Reward Model |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | The Company That Learns |
| Title | In 2027, enterprises will take back ownership of their intelligence |
| Contributors | Angela Strange, James da Costa |
| Contributor team | Apps |
| Source heading | Angela Strange & James da Costa, Apps: In 2027, enterprises will take back ownership of their intelligence |
| Source | [source anchor](https://www.a16z.news/i/229501557/angela-strange-and-james-da-costa-apps-in-2027-enterprises-will-take-back-ownership-of-their-intelligence) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 8 (M08) — Sovereign Enterprise Reward Model: six-panel evidence figure](../../manuscript/figures/models/M08.png)

**Model 8 (M08) — Sovereign Enterprise Reward Model.** Six-panel evidence figure for the Big Idea “In 2027, enterprises will take back ownership of their intelligence” (Angela Strange, James da Costa; The Company That Learns), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M08/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 3 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (4 action slices u0–u3; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_intelligence_sovereignty(3: generic_moat_exposed/data_rubric_ready_calibrating/sovereign_specialized_model) × s_data_and_partner_base(4: raw_in_house/raw_with_partner/ready_in_house/ready_with_partner); o0–o11 = joint observations over o_task_performance(3: data_rubric_gap/emerging_specialization_gains/defensible_performance) × o_rubric_fit_signal(2: rubric_overfit_risk/held_out_book_generalization) × o_economics_moat(2: inference_cost_high_or_data_leak/lower_cost_moat_protected); u0 = Curate data and employee rubrics; u1 = Engage vertical AI partner; u2 = Train proprietary reward model; u3 = Deploy and refine in-house. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M08.png) · [vector PDF](../../manuscript/figures/models_pdf/M08.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M08/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M08/simulation.json`. Numbers (M08.1)–(M08.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M08

These equations instantiate the shared family definitions for **M08: Sovereign Enterprise Reward Model** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_intelligence_sovereignty (Intelligence sovereignty, 3 levels)`; `s_data_and_partner_base (Data, rubric, and partner base, 4 levels)`; `o_task_performance (Task performance signal, 3 levels)`; `o_rubric_fit_signal (Rubric-fit signal, 2 levels)`; `o_economics_moat (Economics and moat signal, 2 levels)`; `u_0 = Curate data and employee rubrics`; `u_1 = Engage vertical AI partner`; `u_2 = Train proprietary reward model`; `u_3 = Deploy and refine in-house`

**M08.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 4 actions are `Curate data and employee rubrics`, `Engage vertical AI partner`, `Train proprietary reward model`, and `Deploy and refine in-house`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.3929, 0.146, 0.1026, \ldots, 0.003367, 0.0006279) \;[12 entries]
\qquad \text{(M08.1)}
$$

**M08.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.2495, 0.1069, 0.1285, \ldots, 0.03808, 0.01632) \;[12 entries]
\qquad \text{(M08.2)}
$$

**M08.3 Expected utility.**

The log-preference vector $C$ ranks the 12 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{11} q_u(o)\,C[o], \qquad C = (-2.67, -2.03, -2.12, -1.48, -0.57, 0.07, -0.02, 0.62, 2.08, 2.72, 2.63, 3.27)
\qquad \text{(M08.3)}
$$

**M08.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{11} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M08.4)}
$$

**M08.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{3} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.3, 0.16, 0.22, 0.32)
\qquad \text{(M08.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o4` — “emerging_specialization_gains × rubric_overfit_risk × inference_cost_high_or_data_leak” (index 4, C = -0.570); the prior is `D = (0.2495, 0.1069, 0.1285, 0.0551, 0.1386, 0.0594, 0.0714, 0.0306, 0.0739, 0.0317, 0.0381, 0.0163)` and the posterior after that observation is `q0 = (0.3929, 0.1460, 0.1026, 0.0334, 0.1806, 0.0606, 0.0310, 0.0081, 0.0314, 0.0094, 0.0034, 0.0006)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.305. Values are copied from [`evidence/worked_examples/M08.json`](../../evidence/worked_examples/M08.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Curate data and employee rubrics** (selected) | (0.038, 0.018, 0.124, 0.058, 0.093, 0.044, 0.297, 0.137, 0.032, 0.015, 0.099, 0.044) | (0.085, 0.044, 0.075, 0.056, 0.088, 0.063, 0.099, 0.100, 0.069, 0.075, 0.100, 0.147) | +0.548 | +0.254 | +0.802 | 0.300 | 0.7898 | yes (max \|Δ\| = 1.30e-07) |
| u1 — Engage vertical AI partner | (0.027, 0.107, 0.040, 0.154, 0.036, 0.138, 0.050, 0.194, 0.022, 0.085, 0.030, 0.116) | (0.103, 0.050, 0.077, 0.056, 0.093, 0.065, 0.089, 0.095, 0.063, 0.077, 0.083, 0.150) | +0.436 | +0.323 | +0.759 | 0.160 | 0.2101 | yes (max \|Δ\| = 1.55e-07) |
| u2 — Train proprietary reward model | (0.210, 0.117, 0.103, 0.055, 0.127, 0.069, 0.058, 0.030, 0.106, 0.056, 0.045, 0.023) | (0.198, 0.061, 0.075, 0.038, 0.142, 0.066, 0.069, 0.053, 0.081, 0.077, 0.059, 0.082) | -0.112 | +0.346 | +0.235 | 0.220 | 6.58e-05 | yes (max \|Δ\| = 2.42e-07) |
| u3 — Deploy and refine in-house | (0.231, 0.138, 0.109, 0.062, 0.124, 0.072, 0.054, 0.030, 0.083, 0.047, 0.033, 0.018) | (0.217, 0.065, 0.080, 0.039, 0.150, 0.065, 0.071, 0.050, 0.076, 0.067, 0.053, 0.069) | -0.286 | +0.330 | +0.043 | 0.320 | 4.48e-06 | yes (max \|Δ\| = 1.62e-07) |

Highest policy probability at t = 0: u0 — Curate data and employee rubrics, `q(π=u0) = 0.7898`, with EU = +0.548, IG = +0.254, and neg-EFE = +0.802 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Curate data and employee rubrics (matches highest-probability action: yes). Max |Δneg-EFE| = 2.42e-07; max |Δq(π)| = 1.51e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Curate data and employee rubrics”) and observation `o0` (“data_rubric_gap × rubric_overfit_risk × inference_cost_high_or_data_leak”), the predicted next state is `p1 = (0.0385, 0.0183, 0.1240, 0.0580, 0.0933, 0.0439, 0.2971, 0.1373, 0.0321, 0.0146, 0.0989, 0.0441)`, the unnormalized update is `(0.0185, 0.0067, 0.0252, 0.0079, 0.0105, 0.0034, 0.0093, 0.0023, 0.0007, 0.0002, 0.0004, 0.0001)`, and the posterior is `q1 = (0.2167, 0.0792, 0.2955, 0.0930, 0.1233, 0.0403, 0.1093, 0.0274, 0.0080, 0.0023, 0.0043, 0.0007)`. PyMDP's committed `simulation.beliefs[1]` is `(0.2167, 0.0792, 0.2955, 0.0930, 0.1233, 0.0403, 0.1093, 0.0274, 0.0080, 0.0023, 0.0043, 0.0007)`, with maximum absolute error 5.01e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The enterprise AI lead cannot see sovereignty, data/rubric readiness, or partner engagement directly: prompt-tuned generic models emit specialization gains 0.36, calibrating reward models emit defensible-looking performance 0.42 when evaluation shares the training rubric, and stale data or rubrics erode sovereignty. Joint belief spans 12 combinations of s_intelligence_sovereignty and s_data_and_partner_base.

### Epistemic value

Curating data and rubrics tests readiness, engaging a partner adds expertise, training tests whether calibration generalizes, and deployment tests economics in production; rubric-fit and economics/moat modalities separate true defensibility from rubric-fitting artifacts. Exact IG/EU values are generated in evidence, not hard-coded here.

### Pragmatic value

C_task_performance=(-2.30,-0.20,2.45), C_rubric_fit_signal=(-0.15,0.40), and C_economics_moat=(-0.22,0.42) sum across modalities; defensible performance that generalizes beyond the fitting rubric and lowers cost per task while protecting the moat is most preferred. Exact decompositions are generated in evidence.

### Policy reading

Contingent policy should curate proprietary data and employee rubrics from the generic state, engage a vertical partner when expertise is missing, train the proprietary reward model once calibration data exist, and deploy/refine in-house from sovereignty; training without readiness wastes effort and retraining can disturb deployed models. Exact seed traces and metrics belong to generated evidence.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 17 variables, 20 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Curate data and employee rubrics = 4; u1 Engage vertical AI partner = 5; u2 Train proprietary reward model = 0; u3 Deploy and refine in-house = 3 |
| Distinct actions (of 4, descriptive) | 3 |
| Normalized action entropy | 0.777 |
| Max single-action share | 0.417 |
| Preference gain | +1.008 |
| Mean chosen expected utility (EU) | 1.187 |
| Mean chosen information gain (IG) | 0.230 |
| Mean chosen neg-EFE | 1.417 |
| Policy entropy (normalized mean) | 0.584 |
| Belief entropy, initial → final | 0.723 → 0.793 (reduction -0.069) |
| EFE recomputation max abs error | 4.49e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.417 ≤ 0.8); preference-gain check met (PG +1.008 > 0); EFE-consistency check met (max |Δneg-EFE| 4.49e-07 ≤ 0.01); distinct-actions descriptive = 3/4 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 4) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.417 (met) |
| Normalized action entropy | 0.000 | 0.777 |
| Preference gain (raw nats) | +1.012 | +1.008 |
| Mean chosen EU (raw nats) | 1.050 | 1.187 |
| Mean chosen IG | 0.219 | 0.230 |

Per-model analysis: [`evidence/active_inference/M08.json`](../../evidence/active_inference/M08.json). Recomputed from `evidence/models/M08/extracted.json`, `evidence/models/M08/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.490–0.777 (mean 0.655); preference gain +0.909–+2.569 (mean +1.483); max action share 0.417–0.667 (mean 0.533).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 4 / 5 / 0 / 3 | 3 | 0.777 | +1.008 | 0.417 | met |
| 1 | 1 / 8 / 0 / 3 | 3 | 0.594 | +1.411 | 0.667 | met |
| 2 | 1 / 5 / 0 / 6 | 3 | 0.663 | +1.518 | 0.500 | met |
| 3 | 3 / 6 / 0 / 3 | 3 | 0.750 | +0.909 | 0.500 | met |
| 4 | 0 / 5 / 0 / 7 | 2 | 0.490 | +2.569 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Curate data and employee rubrics | u1 — Engage vertical AI partner | u2 — Train proprietary reward model | u3 — Deploy and refine in-house |
| --- | ---: | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 93 (40.3%) | 125 (54.1%) | 7 (3.0%) | 6 (2.6%) |
| Best-IG grid points | 0 | 19 | 43 | 169 |
| Observed seed-0 action counts | 4 | 5 | 0 | 3 |

`n_optimal_actions = 4/4` (normalized simplex action entropy 0.649); grid-optimal actions: u0 (Curate data and employee rubrics), u1 (Engage vertical AI partner), u2 (Train proprietary reward model), u3 (Deploy and refine in-house); observed seed-0 actions: u0 (Curate data and employee rubrics), u1 (Engage vertical AI partner), u3 (Deploy and refine in-house); unused in seed 0: u2 (Train proprietary reward model); grid-optimal actions never observed (unexercised key actions): u2 (Train proprietary reward model); observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 3 of 4 actions in its seed-0 rollout; the unused action is policy-optimal on part of the belief simplex but unexercised at seed 0, while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.211 | 0.170 | -0.041 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.739 | 0.649 | -0.090 |
| Preference range `max C - min C` (raw nats) | 4.800 | 5.940 | +1.140 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Enterprises will take back ownership of their intelligence by turning proprietary data and employee judgment into reward models and specialized open-weight models, often with vertical AI partners, to protect their data moat, lower inference cost, and improve performance on real tasks.

### Request or prediction

Angela Strange and James da Costa predict that in 2027 enterprises will use proprietary data and expert-defined success rubrics to build their own specialized models, and that vertical AI companies will fill the gap for enterprises that lack the in-house expertise to build company labs alone.

### Source excerpt

> It has something no lab can replicate — material for a reward model on their data.

Source: [Angela Strange & James da Costa, Apps: In 2027, enterprises will take back ownership of their intelligence](https://www.a16z.news/i/229501557/angela-strange-and-james-da-costa-apps-in-2027-enterprises-will-take-back-ownership-of-their-intelligence) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Enterprises hold proprietary data such as decades of claims, decisions, and case judgment that AI labs cannot replicate.
2. With open-weight models, past decisions become training tasks and employees act as experts who define success rubrics.
3. The resulting enterprise reward model and specialized model are tested on the company's own book of business and optimized for its workflows.
4. Specialization protects the data moat, lowers inference cost per completed task, and improves accuracy, reliability, and speed on real tasks.
5. Where internal expertise is missing, vertical AI partners help make data AI-ready, train proprietary models, and put those models to work.

### Bottleneck

Enterprises often lack access to key data and well-defined success rubrics for the work, and most lack the in-house expertise or talent to build company labs, so many need partners to get data AI-ready, train proprietary models, and deploy them.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** An enterprise AI lead, working with a vertical AI partner, deciding how to make proprietary data and employee judgment AI-ready, train a proprietary reward model, and deploy specialized intelligence on the company's workflows.
- **Preference (`C`, modality log-preferences):** Joint preference sums modality log-preferences so a joint outcome is preferred according to the sum of its modality outcomes: C_task_performance=(-2.3, -0.2, 2.45) ranks 0:data_rubric_gap < 1:emerging_specialization_gains < 2:defensible_performance; C_rubric_fit_signal=(-0.15, 0.4) ranks 0:rubric_overfit_risk < 1:held_out_book_generalization; C_economics_moat=(-0.22, 0.42) ranks 0:inference_cost_high_or_data_leak < 1:lower_cost_moat_protected. Contrasts across modalities encode the stakes of the situation.
- **Dynamics (`B`, factor transitions):** Curating proprietary decisions into training tasks and employee-defined rubrics moves a generic enterprise toward calibration, engaging a vertical partner fills expertise gaps, training a proprietary reward model converts calibration into sovereignty but disturbs deployed models when retrained, and in-house deployment/refinement holds sovereignty while stale data or rubrics pull it back. B_intelligence_sovereignty over ['generic_moat_exposed', 'data_rubric_ready_calibrating', 'sovereign_specialized_model']: u0 Curate data and employee rubrics: generic_moat_exposed->(0.30, 0.60, 0.10), data_rubric_ready_calibrating->(0.12, 0.54, 0.34), sovereign_specialized_model->(0.06, 0.34, 0.60); u1 Engage vertical AI partner: generic_moat_exposed->(0.44, 0.42, 0.14), data_rubric_ready_calibrating->(0.10, 0.44, 0.46), sovereign_specialized_model->(0.06, 0.26, 0.68); u2 Train proprietary reward model: generic_moat_exposed->(0.68, 0.24, 0.08), data_rubric_ready_calibrating->(0.08, 0.36, 0.56), sovereign_specialized_model->(0.10, 0.46, 0.44); u3 Deploy and refine in-house: generic_moat_exposed->(0.74, 0.20, 0.06), data_rubric_ready_calibrating->(0.14, 0.48, 0.38), sovereign_specialized_model->(0.04, 0.22, 0.74) B_data_and_partner_base over ['raw_in_house', 'raw_with_partner', 'ready_in_house', 'ready_with_partner']: u0 Curate data and employee rubrics: raw_in_house->(0.25, 0.03, 0.63, 0.09), raw_with_partner->(0.03, 0.25, 0.09, 0.63), ready_in_house->(0.05, 0.01, 0.83, 0.11), ready_with_partner->(0.01, 0.05, 0.11, 0.83); u1 Engage vertical AI partner: raw_in_house->(0.12, 0.36, 0.14, 0.38), raw_with_partner->(0.02, 0.46, 0.03, 0.49), ready_in_house->(0.03, 0.09, 0.23, 0.65), ready_with_partner->(0.01, 0.11, 0.04, 0.84); u2 Train proprietary reward model: raw_in_house->(0.67, 0.13, 0.17, 0.03), raw_with_partner->(0.08, 0.72, 0.02, 0.18), ready_in_house->(0.13, 0.03, 0.71, 0.13), ready_with_partner->(0.02, 0.14, 0.08, 0.76); u3 Deploy and refine in-house: raw_in_house->(0.67, 0.15, 0.15, 0.03), raw_with_partner->(0.08, 0.74, 0.02, 0.16), ready_in_house->(0.10, 0.02, 0.72, 0.16), ready_with_partner->(0.01, 0.11, 0.09, 0.79)
- **Prior (`D`, factor priors):** The joint prior is the product of independent factor priors (renormalized if needed): D_intelligence_sovereignty=(0.54, 0.3, 0.16) over 0=generic_moat_exposed, 1=data_rubric_ready_calibrating, 2=sovereign_specialized_model; D_data_and_partner_base=(0.462, 0.198, 0.238, 0.102) over 0=raw_in_house, 1=raw_with_partner, 2=ready_in_house, 3=ready_with_partner, representing the situation's starting point before any observations.
- **Habit (`E`, action prior):** E=(0.3, 0.16, 0.22, 0.32) is a non-uniform habit prior over actions u0=Curate data and employee rubrics, u1=Engage vertical AI partner, u2=Train proprietary reward model, u3=Deploy and refine in-house. Habit tilts toward in-house deployment and data/rubric work, reflecting an enterprise's instinct to deploy tools and clean data rather than share control with partners.
- **Key tradeoff:** Investing first in AI-ready proprietary data and employee-defined success rubrics versus enlisting a vertical partner, training a proprietary reward model, and deploying in-house; rubric overfitting can make calibration look defensible and retraining can disturb deployed models.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_intelligence_sovereignty` | Intelligence sovereignty | 3 | generic_moat_exposed / data_rubric_ready_calibrating / sovereign_specialized_model | Whether the enterprise relies on generic AI, has data/rubrics ready and a reward model calibrating, or owns specialized intelligence. |
| 1 | `s_data_and_partner_base` | Data, rubric, and partner base | 4 | raw_in_house / raw_with_partner / ready_in_house / ready_with_partner | Combined AI-ready data/rubric asset and vertical partner engagement. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_task_performance` | Task performance signal | 3 | data_rubric_gap / emerging_specialization_gains / defensible_performance | Noisy enterprise evaluation signal where prompt tuning and rubric overfitting look like specialization. |
| 1 | `o_rubric_fit_signal` | Rubric-fit signal | 2 | rubric_overfit_risk / held_out_book_generalization | Whether performance generalizes beyond the rubric it was calibrated on. |
| 2 | `o_economics_moat` | Economics and moat signal | 2 | inference_cost_high_or_data_leak / lower_cost_moat_protected | Whether specialization lowers inference cost and keeps proprietary feedback in-house. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Proprietary data moat | `resource` | Decades of claims, decisions, and case judgment are material no AI lab can replicate. | State factor s_data_and_partner_base and B_data_and_partner_base transitions. |
| Employee-defined success rubric | `instrument` | Employees act as experts defining success rubrics for their own workflows. | Action u0 Curate data and employee rubrics and A_rubric_fit_signal. |
| Enterprise reward model | `state_mechanism` | Past decisions become training tasks for a reward model on the company's own book of business. | Action u2 Train proprietary reward model and state factor s_intelligence_sovereignty. |
| Vertical AI partner | `actor` | Legal, compliance, and payments specialist partners fill in-house expertise and talent gaps. | State factor s_data_and_partner_base and action u1 Engage vertical AI partner. |
| Rubric overfitting risk | `failure_mode` | A calibrating reward model tested on the same rubric it fits can look like defensible performance. | A_task_performance emits defensible_performance at data_rubric_ready_calibrating combinations. |
| Data-sharing leak risk | `failure_mode` | Sharing proprietary data with AI labs without capturing value erodes the moat. | Low o_economics_moat state and negative C_economics_moat weight. |
| Inference cost per task | `threshold` | Specialization should lower inference cost per completed task through better reasoning and tool use. | o_economics_moat modality and C_economics_moat. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Curate data and employee rubrics | Turn past decisions into training tasks and have employees define success rubrics. |
| 1 | Engage vertical AI partner | Bring in a vertical partner such as legal, compliance, or payments specialists to fill expertise gaps. |
| 2 | Train proprietary reward model | Train or tune an open-weight specialized reward model on the company's own book of business. |
| 3 | Deploy and refine in-house | Put the specialized model to work on company workflows and keep feedback inside the enterprise. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Angela Strange and James da Costa's enterprise intelligence ownership thesis: enterprises struggle to get AI working where it matters because agents lack access to key data and well-defined success rubrics; proprietary data (such as decades of insurer claims, decisions, and case judgment) is material for an enterprise reward model on their data, and open-weight models let employees turn past decisions into training tasks, define success rubrics, and test models on the company's own book of business while protecting data moats, lowering inference cost, and improving accuracy, reliability, and speed—often with vertical AI partners filling expertise gaps in legal, compliance, or payments. It models an enterprise AI lead choosing data/rubric preparation, reward-model training, or deployment/refinement; it abstracts away industry-specific regulation, make-versus-partner contracting, and security controls. In v6 the model is a factored categorical POMDP with state factors s_intelligence_sovereignty (3 levels: generic_moat_exposed, data_rubric_ready_calibrating, sovereign_specialized_model), s_data_and_partner_base (4 levels: raw_in_house, raw_with_partner, ready_in_house, ready_with_partner), observation modalities o_task_performance (3 levels), o_rubric_fit_signal (2 levels), o_economics_moat (2 levels), and actions u0=Curate data and employee rubrics, u1=Engage vertical AI partner, u2=Train proprietary reward model, u3=Deploy and refine in-house.

### Modeling choices

- The decision maker is an enterprise AI lead working with a vertical partner on proprietary data, rubrics, reward-model training, and deployment.
- Two state factors separate intelligence sovereignty (3) and a combined data/rubric/partner base (4: raw/ready data crossed with in-house/partner expertise), giving 12 joint states while preserving partner contribution and overfitting risk.
- Three modalities separate task performance (3), rubric-fit/generalization (2), and economics/moat (2) for 12 joint observations, exposing rubric overfitting and moat leakage separately from performance claims.
- Four actions distinguish curating data/employee rubrics, engaging a vertical partner, training a proprietary reward model, and deploying/refining in-house because the essay names each as a distinct lever and partner gap.
- C strongly values defensible performance, D starts mostly generic/moat-exposed, and E tilts toward data preparation and deployment; the factored lens makes overfitting and partner contribution explicit while omitting regulation and contract design.

### Parameter rationale

- Observation confusions are authored illustrative priors: o_task_performance maps state (0, 0) to (0.63, 0.31, 0.05) and state (2, 3) to (0.05, 0.20, 0.75); o_rubric_fit_signal maps state (0, 0) to (0.88, 0.12) and state (2, 3) to (0.16, 0.84); o_economics_moat maps state (0, 0) to (0.86, 0.14) and state (2, 3) to (0.18, 0.82). These A matrices define 3 conditionally independent modalities across 2 factors and are hand-set, never fitted or estimated numbers.
- Transition mechanisms are hand-authored: B_intelligence_sovereignty action 0 sends level0->(0.30, 0.60, 0.10) and level2->(0.06, 0.34, 0.60), action 1 sends level0->(0.44, 0.42, 0.14) and level2->(0.06, 0.26, 0.68); B_data_and_partner_base action 0 sends level0->(0.25, 0.03, 0.63, 0.09) and level3->(0.01, 0.05, 0.11, 0.83), action 1 sends level0->(0.12, 0.36, 0.14, 0.38) and level3->(0.01, 0.11, 0.04, 0.84). Each controlled B tensor uses action slices with rows next state and columns previous state and is an illustrative prior, not estimated data.
- Preference stakes use C_task_performance=(-2.3, -0.2, 2.45) C_rubric_fit_signal=(-0.15, 0.4) C_economics_moat=(-0.22, 0.42); D_intelligence_sovereignty=(0.54, 0.3, 0.16) D_data_and_partner_base=(0.462, 0.198, 0.238, 0.102); E=(0.3, 0.16, 0.22, 0.32). These are authored illustrative log-preferences, priors, and habits, not fitted numbers.
- The factored model has 2 state factors (12 joint states), 3 observation modalities (12 joint observations), 4 actions, and horizon 12; the 3x3x3 flat lens is intentionally replaced to expose cross-factor mechanisms, while still being an illustrative coarse model, not an empirical forecast.

### Empirical anchors

- Share of proprietary decisions converted into training tasks and employee-defined rubrics with expert agreement, calibrating data/rubric readiness.
- Held-out performance on the company's own book of business versus rubric-fitting evaluations, measuring rubric overfitting and defensible performance.
- Inference cost, latency, accuracy, and reliability per completed task before and after specialization, anchoring the essay's cost and performance claims.
- Retention and access controls on proprietary data, feedback, and model weights, testing whether the data moat is preserved rather than leaked to labs.

### Rival explanations

- General-purpose frontier models with retrieval and prompt scaffolding may match specialized enterprise models on most tasks, making sovereign reward-model training unnecessary.
- Vertical AI partners may own the model and most value capture, leaving the enterprise with data but limited durable moat or reduced inference cost.
- Enterprise performance gains may come mainly from workflow integration and employee rubrics rather than reward-model training, shifting the binding constraint to process design.

### Policy reading

The model implies building sovereign intelligence in sequence: convert proprietary decisions into training tasks and employee-defined rubrics, engage vertical partners where in-house expertise is missing, train a proprietary reward model on the company's own book of business, and deploy/refine in-house while keeping feedback and data protected. It breaks down when rubric overfitting masquerades as defensibility, when partners capture the value, or when regulation blocks in-house model operation.

### Revision conditions

- If held-out evaluation shows rubric calibration generalizes reliably, reduce the A overfitting leak from s1 to o2 and increase training conversion.
- If vertical partners routinely host and own the specialized model, revise the ownership states and include partner-held intelligence as a distinct outcome.
- If data preparation takes much longer than model training across enterprises, lengthen the state/action timing or split u0 into data cleaning and rubric authoring.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `proprietary_data_readiness` | `state` | Assessment of how AI-ready the enterprise's proprietary data and employee-defined success rubrics are. |
| `task_performance_signal` | `outcome` | Measured accuracy, reliability, speed, and cost per completed task on the company's own book of business. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `intelligence_ownership_decision` | `option` | Three-level signal (make data and rubrics AI-ready, train proprietary reward model, deploy and refine in production) for downstream enterprise AI planning models. |
| `enterprise_reward_signal` | `information` | Enterprise-specific reward or rubric signal that downstream agent models can consume to align behavior with company quality standards. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Enterprises that build reward models on proprietary data show better accuracy, reliability, speed, and lower inference cost per completed task on their own workflows while keeping data and rubrics in-house.
- **Failure signal:** Enterprises share data with labs without gaining durable performance or a moat, or remain stuck because data is never made AI-ready and success rubrics are never defined.
- **Observable metrics:**
  - share of proprietary data made AI-ready
  - performance on company tasks against expert-defined rubrics
  - inference cost per completed task
  - retention of proprietary data and feedback in-house

## Assumptions and limits

- This is a coarse illustrative factored categorical POMDP (schema 2.0, 12 joint states, 12 joint observations, 4 actions), not a 3x3x3 model, an empirical forecast, or a test of the thesis.
- All observation likelihoods, transition probabilities, preferences, priors, habits, and horizon values are hand-set illustrative priors chosen to encode the essay's qualitative mechanisms; they are not fitted or estimated from field data.
- State factors and observation modalities are conditionally independent given the action and joint state by construction (product A and B), which simplifies real-world correlations and omits detailed institutional, financial, and technical constraints.
- Simulation behavior (distinct actions, preference gain, and seed traces) diagnoses the authored matrices under a horizon-1 PyMDP policy with gamma=16 and is not evidence of real-world efficacy; exact traces and metrics belong to generated evidence.
- Custom elements describe domain mechanisms narratively and map them to factors, modalities, actions, or parameters; they are not extra latent variables in the numerical model.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M08/extracted.json`](../../evidence/models/M08/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M08/simulation.json`](../../evidence/models/M08/simulation.json)
- Model evidence summary: [`evidence/models/M08/summary.json`](../../evidence/models/M08/summary.json)
- Active-inference analysis: [`evidence/active_inference/M08.json`](../../evidence/active_inference/M08.json)
- Worked two-step example: [`evidence/worked_examples/M08.json`](../../evidence/worked_examples/M08.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
