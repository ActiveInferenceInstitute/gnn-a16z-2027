<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M06 — AI applications will become self-improving harnesses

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
| Code | `M06` |
| Number | 6 |
| GNN model name | Self-Improving Harness |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | The Company That Learns |
| Title | AI applications will become self-improving harnesses |
| Contributors | Fabrizio Serafini |
| Contributor team | Apps |
| Source heading | Fabrizio Serafini, Apps: AI applications will become self-improving harnesses |
| Source | [source anchor](https://www.a16z.news/i/229501557/fabrizio-serafini-apps-ai-applications-will-become-self-improving-harnesses) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 6 (M06) — Self-Improving Harness: six-panel evidence figure](../../manuscript/figures/models/M06.png)

**Model 6 (M06) — Self-Improving Harness.** Six-panel evidence figure for the Big Idea “AI applications will become self-improving harnesses” (Fabrizio Serafini; The Company That Learns), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M06/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 3 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (4 action slices u0–u3; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_harness_maturity(3: fixed_logic_app/eval_gated_harness/compounding_intelligence) × s_eval_and_method_asset(4: thin_evals_ad_hoc/thin_evals_reusable/live_evals_ad_hoc/live_evals_reusable); o0–o11 = joint observations over o_workflow_outcome(3: repeated_failure/eval_gated_improvement/compounding_improvement) × o_eval_gate_signal(2: eval_stale_or_overfit/live_eval_set_passes) × o_cost_latency_signal(2: cost_latency_high/cost_per_task_falling); u0 = Execute current harness; u1 = Capture failures as regression tests; u2 = Capture successes as reusable methods; u3 = Eval-gate and adopt change. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M06.png) · [vector PDF](../../manuscript/figures/models_pdf/M06.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M06/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M06/simulation.json`. Numbers (M06.1)–(M06.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M06

These equations instantiate the shared family definitions for **M06: Self-Improving Harness** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_harness_maturity (Harness maturity, 3 levels)`; `s_eval_and_method_asset (Eval and method asset, 4 levels)`; `o_workflow_outcome (Workflow outcome, 3 levels)`; `o_eval_gate_signal (Eval gate signal, 2 levels)`; `o_cost_latency_signal (Cost and latency signal, 2 levels)`; `u_0 = Execute current harness`; `u_1 = Capture failures as regression tests`; `u_2 = Capture successes as reusable methods`; `u_3 = Eval-gate and adopt change`

**M06.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 4 actions are `Execute current harness`, `Capture failures as regression tests`, `Capture successes as reusable methods`, and `Eval-gate and adopt change`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.3077, 0.1116, 0.04896, \ldots, 0.005509, 0.001027) \;[12 entries]
\qquad \text{(M06.1)}
$$

**M06.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.1999, 0.08568, 0.09408, \ldots, 0.04928, 0.02112) \;[12 entries]
\qquad \text{(M06.2)}
$$

**M06.3 Expected utility.**

The log-preference vector $C$ ranks the 12 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{11} q_u(o)\,C[o], \qquad C = (-1.97, -1.48, -1.47, -0.98, -0.22, 0.27, 0.28, 0.77, 1.38, 1.87, 1.88, 2.37)
\qquad \text{(M06.3)}
$$

**M06.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{11} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M06.4)}
$$

**M06.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{3} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.34, 0.2, 0.18, 0.28)
\qquad \text{(M06.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o4` — “eval_gated_improvement × eval_stale_or_overfit × cost_latency_high” (index 4, C = -0.220); the prior is `D = (0.1999, 0.0857, 0.0941, 0.0403, 0.1714, 0.0734, 0.0806, 0.0346, 0.1047, 0.0449, 0.0493, 0.0211)` and the posterior after that observation is `q0 = (0.3077, 0.1116, 0.0490, 0.0148, 0.2983, 0.0929, 0.0290, 0.0065, 0.0659, 0.0177, 0.0055, 0.0010)` (`simulation.beliefs[0]`). Prior-predictive expected preference = 0.085. Values are copied from [`evidence/worked_examples/M06.json`](../../evidence/worked_examples/M06.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Execute current harness | (0.249, 0.108, 0.067, 0.028, 0.197, 0.080, 0.046, 0.017, 0.122, 0.048, 0.028, 0.010) | (0.205, 0.060, 0.069, 0.027, 0.153, 0.073, 0.063, 0.038, 0.112, 0.090, 0.056, 0.054) | -0.034 | +0.360 | +0.326 | 0.340 | 4.37e-05 | yes (max \|Δ\| = 1.24e-08) |
| **u1 — Capture failures as regression tests** (selected) | (0.034, 0.022, 0.090, 0.059, 0.090, 0.059, 0.236, 0.152, 0.044, 0.028, 0.114, 0.071) | (0.063, 0.028, 0.080, 0.047, 0.074, 0.050, 0.117, 0.099, 0.073, 0.070, 0.138, 0.161) | +0.650 | +0.334 | +0.984 | 0.200 | 0.9534 | yes (max \|Δ\| = 8.80e-08) |
| u2 — Capture successes as reusable methods | (0.038, 0.131, 0.016, 0.056, 0.079, 0.272, 0.033, 0.111, 0.043, 0.147, 0.017, 0.057) | (0.105, 0.051, 0.053, 0.034, 0.117, 0.086, 0.072, 0.066, 0.111, 0.119, 0.081, 0.105) | +0.450 | +0.349 | +0.799 | 0.180 | 0.0446 | yes (max \|Δ\| = 6.54e-08) |
| u3 — Eval-gate and adopt change | (0.183, 0.107, 0.074, 0.041, 0.121, 0.066, 0.044, 0.023, 0.164, 0.088, 0.058, 0.030) | (0.170, 0.056, 0.070, 0.031, 0.127, 0.070, 0.063, 0.045, 0.111, 0.109, 0.068, 0.081) | +0.168 | +0.410 | +0.578 | 0.280 | 0.0020 | yes (max \|Δ\| = 1.35e-07) |

Highest policy probability at t = 0: u1 — Capture failures as regression tests, `q(π=u1) = 0.9534`, with EU = +0.650, IG = +0.334, and neg-EFE = +0.984 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Capture failures as regression tests (matches highest-probability action: yes). Max |Δneg-EFE| = 1.35e-07; max |Δq(π)| = 7.18e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Capture failures as regression tests”) and observation `o0` (“repeated_failure × eval_stale_or_overfit × cost_latency_high”), the predicted next state is `p1 = (0.0337, 0.0225, 0.0900, 0.0594, 0.0899, 0.0585, 0.2364, 0.1522, 0.0442, 0.0279, 0.1141, 0.0712)`, the unnormalized update is `(0.0167, 0.0085, 0.0126, 0.0053, 0.0080, 0.0034, 0.0036, 0.0011, 0.0018, 0.0006, 0.0007, 0.0002)`, and the posterior is `q1 = (0.2668, 0.1360, 0.2013, 0.0848, 0.1281, 0.0548, 0.0581, 0.0178, 0.0284, 0.0102, 0.0109, 0.0027)`. PyMDP's committed `simulation.beliefs[1]` is `(0.2668, 0.1360, 0.2013, 0.0848, 0.1281, 0.0548, 0.0581, 0.0178, 0.0284, 0.0102, 0.0109, 0.0027)`, with maximum absolute error 4.14e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The controller never sees harness maturity, eval asset, or method reuse directly: manual patches make fixed-logic apps emit eval-gated improvement, selective eval gains make eval-gated harnesses emit compounding improvement 0.42 in o_workflow_outcome, and distribution shift makes compounding systems emit stagnation 0.10. Joint belief spans 12 combinations of s_harness_maturity and s_eval_and_method_asset.

### Epistemic value

Capturing failures tests the eval asset, capturing successes tests method reuse, and eval-gated adoption tests whether eval-gated learning truly compounds; o_eval_gate_signal and o_cost_latency_signal help separate stale-eval artifacts from real compounding improvement. Exact IG/EU values are generated in evidence, not hard-coded here.

### Pragmatic value

C_workflow_outcome=(-1.70,0.05,1.65), C_eval_gate_signal=(-0.12,0.38), and C_cost_latency_signal=(-0.15,0.34) sum across modalities; compounding improvement with a live eval set and falling cost/latency is most preferred. Exact decompositions are generated in evidence.

### Policy reading

Contingent policy should capture failures as regression tests and successes as reusable methods when fixed logic dominates, eval-gate and adopt changes once a live eval harness exists, and execute the compounding harness at maturity; capture alone is not enough and stale-eval adoption risks regression. Exact seed traces and metrics belong to generated evidence.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 17 variables, 20 connections; horizon 20 steps |
| Action counts (seed 0) | u0 Execute current harness = 5; u1 Capture failures as regression tests = 5; u2 Capture successes as reusable methods = 6; u3 Eval-gate and adopt change = 4 |
| Distinct actions (of 4, descriptive) | 4 |
| Normalized action entropy | 0.993 |
| Max single-action share | 0.300 |
| Preference gain | +1.078 |
| Mean chosen expected utility (EU) | 1.016 |
| Mean chosen information gain (IG) | 0.278 |
| Mean chosen neg-EFE | 1.295 |
| Policy entropy (normalized mean) | 0.793 |
| Belief entropy, initial → final | 0.733 → 0.678 (reduction +0.055) |
| EFE recomputation max abs error | 3.85e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.300 ≤ 0.8); preference-gain check met (PG +1.078 > 0); EFE-consistency check met (max |Δneg-EFE| 3.85e-07 ≤ 0.01); distinct-actions descriptive = 4/4 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 4) | 1 | 4 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.300 (met) |
| Normalized action entropy | 0.000 | 0.993 |
| Preference gain (raw nats) | +1.794 | +1.078 |
| Mean chosen EU (raw nats) | 1.202 | 1.016 |
| Mean chosen IG | 0.174 | 0.278 |

Per-model analysis: [`evidence/active_inference/M06.json`](../../evidence/active_inference/M06.json). Recomputed from `evidence/models/M06/extracted.json`, `evidence/models/M06/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 4–4 (mean 4.000); normalized action entropy 0.870–0.993 (mean 0.940); preference gain +0.728–+1.559 (mean +1.066); max action share 0.300–0.400 (mean 0.370).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 5 / 5 / 6 / 4 | 4 | 0.993 | +1.078 | 0.300 | met |
| 1 | 4 / 7 / 6 / 3 | 4 | 0.963 | +1.012 | 0.350 | met |
| 2 | 3 / 8 / 5 / 4 | 4 | 0.952 | +0.954 | 0.400 | met |
| 3 | 2 / 8 / 4 / 6 | 4 | 0.923 | +0.728 | 0.400 | met |
| 4 | 7 / 1 / 8 / 4 | 4 | 0.870 | +1.559 | 0.400 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Execute current harness | u1 — Capture failures as regression tests | u2 — Capture successes as reusable methods | u3 — Eval-gate and adopt change |
| --- | ---: | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 3 (1.3%) | 162 (70.1%) | 56 (24.2%) | 10 (4.3%) |
| Best-IG grid points | 80 | 13 | 9 | 129 |
| Observed seed-0 action counts | 5 | 5 | 6 | 4 |

`n_optimal_actions = 4/4` (normalized simplex action entropy 0.566); grid-optimal actions: u0 (Execute current harness), u1 (Capture failures as regression tests), u2 (Capture successes as reusable methods), u3 (Eval-gate and adopt change); observed seed-0 actions: u0 (Execute current harness), u1 (Capture failures as regression tests), u2 (Capture successes as reusable methods), u3 (Eval-gate and adopt change); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.408 | 0.248 | -0.159 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.728 | 0.688 | -0.040 |
| Preference range `max C - min C` (raw nats) | 4.400 | 4.340 | -0.060 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

In 2027 a new kind of AI application will emerge—the self-improving harness—a combination of agents, tools, and evals that both completes a workflow and improves how that workflow gets done over time.

### Request or prediction

Serafini expects AI applications to become self-improving harnesses that turn failures into regression tests and new evals, turn successes into reusable methods, and test any change against a live eval set before adopting it, becoming more accurate, faster, and cheaper to run.

### Source excerpt

> Failures become regression tests and new evals. Successes become reusable methods.

Source: [Fabrizio Serafini, Apps: AI applications will become self-improving harnesses](https://www.a16z.news/i/229501557/fabrizio-serafini-apps-ai-applications-will-become-self-improving-harnesses) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Most current AI applications rely on prompts, skill files, and fixed logic that cannot learn from experience, so the same mistakes repeat and improvements require manual updates.
2. A self-improving harness combines agents, tools, and evals to perform two jobs: complete a workflow and improve how that workflow gets done over time.
3. Failures become regression tests and new evals, while successes become reusable methods.
4. Any proposed change is tested against a live eval set before being adopted, so accepted changes accumulate rather than regress.
5. Reliability improves and cost per task falls, making more work feasible to automate and expanding both what the application can do and the market it serves.

### Bottleneck

Building a trustworthy live eval loop and feedback capture that converts workflow outcomes into regression tests, reusable methods, and eval-gated changes instead of repeating mistakes or depending on manual updates.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** AI application team or harness controller choosing how to handle the next workflow execution and its improvement feedback.
- **Preference (`C`, modality log-preferences):** Joint preference sums modality log-preferences so a joint outcome is preferred according to the sum of its modality outcomes: C_workflow_outcome=(-1.7, 0.05, 1.65) ranks 0:repeated_failure < 1:eval_gated_improvement < 2:compounding_improvement; C_eval_gate_signal=(-0.12, 0.38) ranks 0:eval_stale_or_overfit < 1:live_eval_set_passes; C_cost_latency_signal=(-0.15, 0.34) ranks 0:cost_latency_high < 1:cost_per_task_falling. Contrasts across modalities encode the stakes of the situation.
- **Dynamics (`B`, factor transitions):** Executing with a fixed-logic harness locks in stagnation at low maturity and harvests compounding reliability at high maturity, capturing failures builds regression tests, capturing successes builds reusable methods, and eval-gated adoption converts an eval-gated harness into compounding improvement while risking regression when evals are stale. B_harness_maturity over ['fixed_logic_app', 'eval_gated_harness', 'compounding_intelligence']: u0 Execute current harness: fixed_logic_app->(0.80, 0.14, 0.06), eval_gated_harness->(0.14, 0.58, 0.28), compounding_intelligence->(0.06, 0.28, 0.66); u1 Capture failures as regression tests: fixed_logic_app->(0.34, 0.56, 0.10), eval_gated_harness->(0.08, 0.54, 0.38), compounding_intelligence->(0.08, 0.40, 0.52); u2 Capture successes as reusable methods: fixed_logic_app->(0.40, 0.50, 0.10), eval_gated_harness->(0.10, 0.52, 0.38), compounding_intelligence->(0.06, 0.34, 0.60); u3 Eval-gate and adopt change: fixed_logic_app->(0.76, 0.18, 0.06), eval_gated_harness->(0.06, 0.30, 0.64), compounding_intelligence->(0.14, 0.44, 0.42) B_eval_and_method_asset over ['thin_evals_ad_hoc', 'thin_evals_reusable', 'live_evals_ad_hoc', 'live_evals_reusable']: u0 Execute current harness: thin_evals_ad_hoc->(0.79, 0.09, 0.11, 0.01), thin_evals_reusable->(0.11, 0.77, 0.01, 0.11), live_evals_ad_hoc->(0.14, 0.02, 0.76, 0.08), live_evals_reusable->(0.02, 0.14, 0.10, 0.74); u1 Capture failures as regression tests: thin_evals_ad_hoc->(0.23, 0.07, 0.53, 0.17), thin_evals_reusable->(0.04, 0.26, 0.10, 0.60), live_evals_ad_hoc->(0.06, 0.02, 0.70, 0.22), live_evals_reusable->(0.01, 0.07, 0.13, 0.79); u2 Capture successes as reusable methods: thin_evals_ad_hoc->(0.22, 0.56, 0.06, 0.16), thin_evals_reusable->(0.05, 0.73, 0.01, 0.21), live_evals_ad_hoc->(0.03, 0.09, 0.25, 0.63), live_evals_reusable->(0.01, 0.11, 0.05, 0.83); u3 Eval-gate and adopt change: thin_evals_ad_hoc->(0.66, 0.14, 0.16, 0.04), thin_evals_reusable->(0.08, 0.72, 0.02, 0.18), live_evals_ad_hoc->(0.11, 0.03, 0.71, 0.15), live_evals_reusable->(0.01, 0.13, 0.09, 0.77)
- **Prior (`D`, factor priors):** The joint prior is the product of independent factor priors (renormalized if needed): D_harness_maturity=(0.42, 0.36, 0.22) over 0=fixed_logic_app, 1=eval_gated_harness, 2=compounding_intelligence; D_eval_and_method_asset=(0.476, 0.204, 0.224, 0.096) over 0=thin_evals_ad_hoc, 1=thin_evals_reusable, 2=live_evals_ad_hoc, 3=live_evals_reusable, representing the situation's starting point before any observations.
- **Habit (`E`, action prior):** E=(0.34, 0.2, 0.18, 0.28) is a non-uniform habit prior over actions u0=Execute current harness, u1=Capture failures as regression tests, u2=Capture successes as reusable methods, u3=Eval-gate and adopt change. Habit is execution- and adoption-biased: agents tend to run the current harness and push changes rather than patiently converting feedback into evals and reusable methods.
- **Key tradeoff:** Spending effort capturing failures as regression tests, successes as reusable methods, and eval-gating changes versus exploiting the current harness; capture alone does not adopt changes, and stale evals can make adoption regress.
- **Horizon:** 20 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_harness_maturity` | Harness maturity | 3 | fixed_logic_app / eval_gated_harness / compounding_intelligence | Whether the application is fixed logic, an eval-gated harness, or a compounding system. |
| 1 | `s_eval_and_method_asset` | Eval and method asset | 4 | thin_evals_ad_hoc / thin_evals_reusable / live_evals_ad_hoc / live_evals_reusable | Combined eval-asset and reusable-method maturity. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_workflow_outcome` | Workflow outcome | 3 | repeated_failure / eval_gated_improvement / compounding_improvement | Noisy workflow result where manual patches mimic learning and selective gains mimic compounding. |
| 1 | `o_eval_gate_signal` | Eval gate signal | 2 | eval_stale_or_overfit / live_eval_set_passes | Whether a live eval set validates candidate harness changes. |
| 2 | `o_cost_latency_signal` | Cost and latency signal | 2 | cost_latency_high / cost_per_task_falling | Whether accuracy, speed, and cost per completed task improve. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Two-job harness loop | `feedback` | A self-improving harness both completes the workflow and improves how the workflow gets done over time. | Alternation between action u0 and actions u1-u3 over s_harness_maturity. |
| Regression-test conversion | `action_lever` | Failures become regression tests and new evals that gate future changes. | Action u1 Capture failures as regression tests and state factor s_eval_and_method_asset. |
| Reusable-method capture | `action_lever` | Successes become reusable methods and skills rather than one-off traces. | Action u2 Capture successes as reusable methods and state factor s_eval_and_method_asset. |
| Live eval-set gate | `institution` | Any proposed change is tested against a live eval set before adoption. | Action u3 Eval-gate and adopt change and A_eval_gate_signal. |
| Stale-eval regression risk | `failure_mode` | Adopting changes when evals are stale can regress a compounding harness back toward eval-gated improvement. | B_harness_maturity u3 from compounding_intelligence sends probability mass to eval_gated_harness. |
| Cost-per-task threshold | `threshold` | Improving reliability and falling cost per task expand the work feasible to automate. | C_cost_latency_signal and A_cost_latency_signal. |
| Manual-patch false learning | `observation_signal` | Manual fixes can mimic eval-gated improvement in fixed-logic applications. | A_workflow_outcome emits eval_gated_improvement at fixed_logic_app combinations. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Execute current harness | Complete the workflow with the existing harness without changing it. |
| 1 | Capture failures as regression tests | Turn repeated failures into new regression tests and evals. |
| 2 | Capture successes as reusable methods | Turn successful workflow traces into reusable methods and skills. |
| 3 | Eval-gate and adopt change | Test a proposed harness change against the live eval set and adopt only if it passes. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Fabrizio Serafini's self-improving harness thesis: most AI applications rely on prompts, skill files, and fixed logic that cannot learn from experience, so mistakes repeat and manual updates are required; a self-improving harness combines agents, tools, and evals to both complete a workflow and improve how it is done, turning failures into regression tests and new evals, successes into reusable methods, and testing any change against a live eval set before adoption so reliability improves and cost per task falls, expanding feasible automation and market. It models a team/harness controller choosing execution, capture, or eval-gated adoption; it abstracts away model architecture, eval-set quality, and specific enterprise workflows. In v6 the model is a factored categorical POMDP with state factors s_harness_maturity (3 levels: fixed_logic_app, eval_gated_harness, compounding_intelligence), s_eval_and_method_asset (4 levels: thin_evals_ad_hoc, thin_evals_reusable, live_evals_ad_hoc, live_evals_reusable), observation modalities o_workflow_outcome (3 levels), o_eval_gate_signal (2 levels), o_cost_latency_signal (2 levels), and actions u0=Execute current harness, u1=Capture failures as regression tests, u2=Capture successes as reusable methods, u3=Eval-gate and adopt change.

### Modeling choices

- The decision maker is an AI application team or harness controller allocating effort between executing a workflow and improving the harness, matching the essay's two-job definition.
- Two state factors separate harness maturity (3) and a combined eval/method asset (4: thin/live evals crossed with ad-hoc/reusable methods), giving 12 joint states while preserving the difference between regression-test capture and reusable-method capture.
- Three modalities separate workflow outcome (3), eval-gate signal (2), and cost/latency signal (2) for 12 joint observations, allowing noisy outcome gains to be checked against eval and cost evidence.
- Four actions distinguish execution, capturing failures as regression tests, capturing successes as reusable methods, and eval-gated adoption because the essay describes distinct feedback conversions.
- C values compounding improvement over eval-gated gains and stagnation, D starts mixed because fixed logic coexists with manual patches, and E biases execution/adoption; the factored lens separates capture from adoption while omitting base-model upgrades and organizational review.

### Parameter rationale

- Observation confusions are authored illustrative priors: o_workflow_outcome maps state (0, 0) to (0.65, 0.28, 0.07) and state (2, 3) to (0.06, 0.18, 0.75); o_eval_gate_signal maps state (0, 0) to (0.88, 0.12) and state (2, 3) to (0.14, 0.86); o_cost_latency_signal maps state (0, 0) to (0.86, 0.14) and state (2, 3) to (0.26, 0.74). These A matrices define 3 conditionally independent modalities across 2 factors and are hand-set, never fitted or estimated numbers.
- Transition mechanisms are hand-authored: B_harness_maturity action 0 sends level0->(0.80, 0.14, 0.06) and level2->(0.06, 0.28, 0.66), action 1 sends level0->(0.34, 0.56, 0.10) and level2->(0.08, 0.40, 0.52); B_eval_and_method_asset action 0 sends level0->(0.79, 0.09, 0.11, 0.01) and level3->(0.02, 0.14, 0.10, 0.74), action 1 sends level0->(0.23, 0.07, 0.53, 0.17) and level3->(0.01, 0.07, 0.13, 0.79). Each controlled B tensor uses action slices with rows next state and columns previous state and is an illustrative prior, not estimated data.
- Preference stakes use C_workflow_outcome=(-1.7, 0.05, 1.65) C_eval_gate_signal=(-0.12, 0.38) C_cost_latency_signal=(-0.15, 0.34); D_harness_maturity=(0.42, 0.36, 0.22) D_eval_and_method_asset=(0.476, 0.204, 0.224, 0.096); E=(0.34, 0.2, 0.18, 0.28). These are authored illustrative log-preferences, priors, and habits, not fitted numbers.
- The factored model has 2 state factors (12 joint states), 3 observation modalities (12 joint observations), 4 actions, and horizon 20; the 3x3x3 flat lens is intentionally replaced to expose cross-factor mechanisms, while still being an illustrative coarse model, not an empirical forecast.

### Empirical anchors

- Repeated-mistake rate and regression-test coverage per workflow, anchoring the s0 stagnation and capture u1 mechanism.
- Share of candidate harness changes adopted only after passing a live eval set and subsequent regression rate, testing the u2 gating and stale-eval risk.
- Accuracy, latency, and cost per completed task over successive releases, calibrating compounding improvement and C stakes.
- Eval-set drift between offline tests and production outcomes, measuring the false-positive risk in A and the regression risk at s2.

### Rival explanations

- Most applications may improve mainly through base-model upgrades and prompt/tool changes rather than self-generated evals and reusable methods, making the harness mechanism secondary.
- Eval optimization can overfit to the live eval set, producing apparent compounding while degrading on real work, which the model only partially captures through noisy observations.
- Organizational incentives and review processes, rather than technical eval gating, may determine whether feedback becomes adopted change.

### Policy reading

The model implies a two-job harness policy: execute reliably while capturing failures and successes into evals and methods, and adopt changes only through live eval gating so learning compounds rather than regressing. It warns that capture without adoption stalls improvement and that adoption with stale evals can break a compounding system. These implications break down when the eval set is unrepresentative, when workflow outcomes are sparse or slow, or when base-model upgrades dominate application improvement.

### Revision conditions

- If production telemetry shows eval-gated changes frequently regress despite passing live evals, increase A false positives and s2 adoption regression in B.
- If reusable methods matter more than new regression tests, split capture into separate methods and evals states or actions.
- If base-model upgrades dominate application improvement, reduce the policy value of self-capture and reframe the states around integration quality.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `workflow_execution_outcome` | `outcome` | Observed success, failure, accuracy, latency, and cost of each workflow execution as feedback to the harness. |
| `live_eval_set_signal` | `evidence` | Current regression tests and live eval set pass or fail results used to gate candidate changes. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `harness_improvement_action` | `option` | Chosen action (fixed execution, capture evals and methods, or eval-gated adoption) that workflow and eval models can treat as an observation. |
| `harness_maturity_state` | `state` | Inferred maturity stage of the self-improving harness passed to workflow automation and market-expansion models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Over time the application becomes more accurate, faster, and cheaper to run as failures become regression tests and new evals, successes become reusable methods, and eval-gated changes are adopted to expand feasible automation.
- **Failure signal:** Mistakes repeat, improvements still depend on manual updates, candidate changes are adopted without passing a live eval set or never adopted, and reliability and cost per task stagnate.
- **Observable metrics:**
  - repeated-mistake rate and regression test coverage
  - accuracy on the live eval set
  - cost and latency per completed task
  - share of harness changes adopted after passing evals
  - share of workflow tasks feasible to automate

## Assumptions and limits

- This is a coarse illustrative factored categorical POMDP (schema 2.0, 12 joint states, 12 joint observations, 4 actions), not a 3x3x3 model, an empirical forecast, or a test of the thesis.
- All observation likelihoods, transition probabilities, preferences, priors, habits, and horizon values are hand-set illustrative priors chosen to encode the essay's qualitative mechanisms; they are not fitted or estimated from field data.
- State factors and observation modalities are conditionally independent given the action and joint state by construction (product A and B), which simplifies real-world correlations and omits detailed institutional, financial, and technical constraints.
- Simulation behavior (distinct actions, preference gain, and seed traces) diagnoses the authored matrices under a horizon-1 PyMDP policy with gamma=16 and is not evidence of real-world efficacy; exact traces and metrics belong to generated evidence.
- Custom elements describe domain mechanisms narratively and map them to factors, modalities, actions, or parameters; they are not extra latent variables in the numerical model.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M06/extracted.json`](../../evidence/models/M06/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M06/simulation.json`](../../evidence/models/M06/simulation.json)
- Model evidence summary: [`evidence/models/M06/summary.json`](../../evidence/models/M06/summary.json)
- Active-inference analysis: [`evidence/active_inference/M06.json`](../../evidence/active_inference/M06.json)
- Worked two-step example: [`evidence/worked_examples/M06.json`](../../evidence/worked_examples/M06.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
