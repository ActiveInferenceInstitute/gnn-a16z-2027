<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M20 — AI-assisted mathematical modeling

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
| Code | `M20` |
| Number | 20 |
| GNN model name | Model-Formulation Search Loop |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Life, Reengineered |
| Title | AI-assisted mathematical modeling |
| Contributors | Tim Roughgarden |
| Contributor team | Frontier |
| Source heading | Tim Roughgarden, Frontier: AI-assisted mathematical modeling |
| Source | [source anchor](https://www.a16z.news/i/229501557/tim-roughgarden-frontier-ai-assisted-mathematical-modeling) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 20 (M20) — Model-Formulation Search Loop: six-panel evidence figure](../../manuscript/figures/models/M20.png)

**Model 20 (M20) — Model-Formulation Search Loop.** Six-panel evidence figure for the Big Idea “AI-assisted mathematical modeling” (Tim Roughgarden; Life, Reengineered), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M20/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_formulation(3: ill_posed_bloated/promising_candidate/balanced_model) × s_quality_context(4: misses_salient_intractable/misses_salient_tractable/retains_salient_intractable/retains_salient_tractable); o0–o5 = joint observations over o_sharpness(3: uninformative_bloated/partial_prescription/sharp_prescription) × o_tractability_signal(2: intractable_expensive_signal/tractable_solvable_signal); u0 = Hand-formulate from experience; u1 = AI-generate alternatives; u2 = Stress-test against problem. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M20.png) · [vector PDF](../../manuscript/figures/models_pdf/M20.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M20/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M20/simulation.json`. Numbers (M20.1)–(M20.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M20

These equations instantiate the shared family definitions for **M20: Model-Formulation Search Loop** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_formulation (Formulation quality, 3 levels)`; `s_quality_context (Salience and tractability context, 4 levels)`; `o_sharpness (Prescription sharpness readout, 3 levels)`; `o_tractability_signal (Tractability evaluation readout, 2 levels)`; `u_0 = Hand-formulate from experience`; `u_1 = AI-generate alternatives`; `u_2 = Stress-test against problem`

**M20.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Hand-formulate from experience`, `AI-generate alternatives`, and `Stress-test against problem`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.3388, 0.2314, 0.2007, \ldots, 0.00115, 0.0002851) \;[12 entries]
\qquad \text{(M20.1)}
$$

**M20.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.2042, 0.167, 0.1478, \ldots, 0.02772, 0.02268) \;[12 entries]
\qquad \text{(M20.2)}
$$

**M20.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.6, -0.9, -0.7, 1, 0.7, 2.4)
\qquad \text{(M20.3)}
$$

**M20.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M20.4)}
$$

**M20.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.4, 0.36, 0.24)
\qquad \text{(M20.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “uninformative_bloated × intractable_expensive_signal” (index 0, C = -2.600); the prior is `D = (0.2042, 0.1670, 0.1478, 0.1210, 0.0766, 0.0626, 0.0554, 0.0454, 0.0383, 0.0313, 0.0277, 0.0227)` and the posterior after that observation is `q0 = (0.3388, 0.2314, 0.2007, 0.1344, 0.0370, 0.0225, 0.0176, 0.0100, 0.0043, 0.0018, 0.0012, 0.0003)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.623. Values are copied from [`evidence/worked_examples/M20.json`](../../evidence/worked_examples/M20.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Hand-formulate from experience | (0.225, 0.141, 0.172, 0.108, 0.084, 0.053, 0.064, 0.040, 0.040, 0.025, 0.030, 0.019) | (0.324, 0.101, 0.239, 0.121, 0.113, 0.102) | -0.654 | +0.196 | -0.459 | 0.400 | 1.04e-05 | yes (max \|Δ\| = 7.36e-09) |
| **u1 — AI-generate alternatives** (selected) | (0.062, 0.089, 0.058, 0.083, 0.100, 0.142, 0.093, 0.133, 0.051, 0.073, 0.048, 0.068) | (0.181, 0.095, 0.214, 0.190, 0.125, 0.195) | +0.040 | +0.225 | +0.265 | 0.360 | 0.9993 | yes (max \|Δ\| = 3.15e-08) |
| u2 — Stress-test against problem | (0.091, 0.095, 0.188, 0.195, 0.045, 0.046, 0.092, 0.095, 0.025, 0.026, 0.051, 0.052) | (0.271, 0.106, 0.218, 0.145, 0.121, 0.140) | -0.387 | +0.219 | -0.168 | 0.240 | 6.53e-04 | yes (max \|Δ\| = 6.97e-08) |

Highest policy probability at t = 0: u1 — AI-generate alternatives, `q(π=u1) = 0.9993`, with EU = +0.040, IG = +0.225, and neg-EFE = +0.265 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — AI-generate alternatives (matches highest-probability action: yes). Max |Δneg-EFE| = 6.97e-08; max |Δq(π)| = 3.15e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“AI-generate alternatives”) and observation `o0` (“uninformative_bloated × intractable_expensive_signal”), the predicted next state is `p1 = (0.0622, 0.0888, 0.0583, 0.0832, 0.0996, 0.1423, 0.0934, 0.1334, 0.0509, 0.0725, 0.0476, 0.0678)`, the unnormalized update is `(0.0328, 0.0391, 0.0252, 0.0294, 0.0153, 0.0163, 0.0094, 0.0094, 0.0018, 0.0013, 0.0006, 0.0003)`, and the posterior is `q1 = (0.1813, 0.2162, 0.1391, 0.1626, 0.0846, 0.0900, 0.0520, 0.0519, 0.0101, 0.0072, 0.0035, 0.0015)`. PyMDP's committed `simulation.beliefs[1]` is `(0.1813, 0.2162, 0.1391, 0.1626, 0.0846, 0.0900, 0.0520, 0.0519, 0.0101, 0.0072, 0.0035, 0.0015)`, with maximum absolute error 2.33e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The modeling lead must infer formulation quality (ill_posed_bloated, promising_candidate, balanced_model) and the salience/tractability context (misses or retains features crossed with intractable or tractable solvability) from noisy o_sharpness and o_tractability_signal readouts. Toy-case behavior makes bloated models look sharp and stress tests can reveal oversimplification.

### Epistemic value

AI generation is the broad probe from ill-posed states because generated alternatives span ill-posed, promising, and balanced formulations and vary salience/tractability; stress-testing is the decisive probe of whether a promising candidate retains salient features under real-world constraints; hand-formulation is informational mainly when consolidating. Exact IG and EFE values are generated from the committed matrices.

### Pragmatic value

C_sharpness=(-1.8, 0.1, 1.5) prefers sharp prescriptions over partial promise over uninformative bloat, and C_tractability_signal=(-0.8, 0.9) prefers tractable solvability. AI generation moves ill-posed formulations toward promising/balanced variants, stress-testing promotes promising candidates and can demote balanced ones, and hand-formulation consolidates balanced models.

### Policy reading

The contingent policy should generate AI alternatives when ill_posed_bloated and poor salience/tractability context dominate, stress-test promising candidates, and hand-formulate to consolidate balanced models; noisy evaluation signals switch belief among formulation and quality states. Implications break down when a trustworthy stress-test oracle is unavailable, AI generation quality is poor, or stakeholder objectives cannot be summarized by the additive sharpness-tractability preferences; exact traces and metrics come from generated evidence.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 10 steps |
| Action counts (seed 0) | u0 Hand-formulate from experience = 4; u1 AI-generate alternatives = 3; u2 Stress-test against problem = 3 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.991 |
| Max single-action share | 0.400 |
| Preference gain | +0.743 |
| Mean chosen expected utility (EU) | 0.461 |
| Mean chosen information gain (IG) | 0.234 |
| Mean chosen neg-EFE | 0.696 |
| Policy entropy (normalized mean) | 0.311 |
| Belief entropy, initial → final | 0.671 → 0.935 (reduction -0.264) |
| EFE recomputation max abs error | 2.81e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.400 ≤ 0.8); preference-gain check met (PG +0.743 > 0); EFE-consistency check met (max |Δneg-EFE| 2.81e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.400 (met) |
| Normalized action entropy | 0.000 | 0.991 |
| Preference gain (raw nats) | +1.107 | +0.743 |
| Mean chosen EU (raw nats) | 1.276 | 0.461 |
| Mean chosen IG | 0.184 | 0.234 |

Per-model analysis: [`evidence/active_inference/M20.json`](../../evidence/active_inference/M20.json). Recomputed from `evidence/models/M20/extracted.json`, `evidence/models/M20/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.556–0.991 (mean 0.848); preference gain +0.583–+2.263 (mean +1.059); max action share 0.400–0.700 (mean 0.540).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 4 / 3 / 3 | 3 | 0.991 | +0.743 | 0.400 | met |
| 1 | 1 / 3 / 6 | 3 | 0.817 | +0.583 | 0.600 | met |
| 2 | 3 / 2 / 5 | 3 | 0.937 | +0.963 | 0.500 | met |
| 3 | 5 / 2 / 3 | 3 | 0.937 | +0.743 | 0.500 | met |
| 4 | 7 / 0 / 3 | 2 | 0.556 | +2.263 | 0.700 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Hand-formulate from experience | u1 — AI-generate alternatives | u2 — Stress-test against problem |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 26 (11.3%) | 74 (32.0%) | 131 (56.7%) |
| Best-IG grid points | 80 | 47 | 104 |
| Observed seed-0 action counts | 4 | 3 | 3 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.849); grid-optimal actions: u0 (Hand-formulate from experience), u1 (AI-generate alternatives), u2 (Stress-test against problem); observed seed-0 actions: u0 (Hand-formulate from experience), u1 (AI-generate alternatives), u2 (Stress-test against problem); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.221 | 0.149 | -0.073 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.755 | 0.612 | -0.143 |
| Preference range `max C - min C` (raw nats) | 5.000 | 5.000 | 0.000 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

AI will accelerate the part of mathematical research that formulates models of real-world problems, letting researchers iterate quickly through many candidate formalizations while human experience still guides the search for a model that is both tractable and sharp.

### Request or prediction

Roughgarden predicts that AI tools will speed up the journey from mathematics to practical impact by rapidly generating and testing alternative formalizations of real-world problems for technology and economic decisions.

### Source excerpt

> A good mathematical model balances tractability with sharp prescriptions, retaining only the most salient features of the problem while suppressing second-order details.

Source: [Tim Roughgarden, Frontier: AI-assisted mathematical modeling](https://www.a16z.news/i/229501557/tim-roughgarden-frontier-ai-assisted-mathematical-modeling) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. A useful applied model keeps only the most salient features of a problem while suppressing second-order details.
2. Formulating such a model normally takes experience and a large amount of trial and error.
3. Humans supply the experience while AI tools iterate quickly through many different ways of formalizing the problem.
4. Faster iteration finds a formulation that balances tractability with sharp prescriptions sooner, shortening the path from math to practical impact.

### Bottleneck

The hard part is finding the right balance between tractability and sharp prescriptions: a model that is easy to solve but misses salient features, or sharp but intractable, does not guide real-world decisions.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** An applied mathematician or modeling lead working with AI tools to formulate a mathematical model of a real-world problem that balances tractability with sharp prescriptions.
- **Preference (`C`, modality log-preferences):** C_sharpness ranks sharp_prescription over partial_prescription over uninformative_bloated, and C_tractability_signal ranks tractable_solvable_signal over intractable_expensive_signal. Additive preferences reward models that are both tractable and sharp for real-world decisions. Exact modality vectors: C_sharpness=(-1.8, 0.1, 1.5), C_tractability_signal=(-0.8, 0.9); the joint preference C(o) is the sum across modalities.
- **Dynamics (`B`, factor transitions):** Hand-formulation u0 is slow from ill-posed starts but consolidates balanced models; AI generation u1 churns quickly through alternatives, helps from ill-posed states, and can disturb a balanced model; stress-testing u2 converts promising candidates toward balanced models but can demote an apparently balanced model when real-world testing exposes oversimplification. B_quality_context tracks salience retention and tractability under each action. Exact action-conditioned factor transitions: B_formulation u0 (Hand-formulate from experience): ill_posed_bloated->ill_posed_bloated 0.7, promising_candidate->promising_candidate 0.46, balanced_model->balanced_model 0.66. B_formulation u1 (AI-generate alternatives): ill_posed_bloated->promising_candidate 0.48, promising_candidate->balanced_model 0.42, balanced_model->balanced_model 0.4. B_formulation u2 (Stress-test against problem): ill_posed_bloated->ill_posed_bloated 0.62, promising_candidate->balanced_model 0.68, balanced_model->balanced_model 0.42. B_quality_context u0 (Hand-formulate from experience): misses_salient_intractable->misses_salient_intractable 0.4608, misses_salient_tractable->misses_salient_tractable 0.3456, retains_salient_intractable->retains_salient_intractable 0.4032, retains_salient_tractable->retains_salient_tractable 0.3024. B_quality_context u1 (AI-generate alternatives): misses_salient_intractable->misses_salient_tractable 0.3024, misses_salient_tractable->misses_salient_tractable 0.3696, retains_salient_intractable->retains_salient_tractable 0.3024, retains_salient_tractable->retains_salient_tractable 0.3696. B_quality_context u2 (Stress-test against problem): misses_salient_intractable->retains_salient_intractable 0.372, misses_salient_tractable->retains_salient_tractable 0.42, retains_salient_intractable->retains_salient_intractable 0.496, retains_salient_tractable->retains_salient_tractable 0.56.
- **Prior (`D`, factor priors):** The formulation prior starts mostly ill_posed_bloated with smaller promising and balanced shares; the quality-context prior starts more heavily in misses-salient and intractable states, reflecting trial-and-error beginnings. Exact factor priors: D_formulation=(0.64, 0.24, 0.12), D_quality_context=(0.319, 0.261, 0.231, 0.189).
- **Habit (`E`, action prior):** The habit prior leans toward hand-formulation and AI novelty over stress-testing against the real-world problem. Exact habit vector over actions: E=(0.4, 0.36, 0.24).
- **Key tradeoff:** Iterating quickly with AI to explore formalizations while avoiding churn that disturbs a balanced model, versus using human experience and real-world stress tests to confirm that a candidate retains salient features and is simultaneously tractable and sharply prescriptive.
- **Horizon:** 10 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_formulation` | Formulation quality | 3 | ill_posed_bloated / promising_candidate / balanced_model | Formulation quality: ill_posed_bloated, promising_candidate, or balanced_model that yields sharp prescriptions while remaining tractable. |
| 1 | `s_quality_context` | Salience and tractability context | 4 | misses_salient_intractable / misses_salient_tractable / retains_salient_intractable / retains_salient_tractable | Combined salience and tractability context in four levels: misses or retains salient features crossed with intractable or tractable solvability. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_sharpness` | Prescription sharpness readout | 3 | uninformative_bloated / partial_prescription / sharp_prescription | Noisy prescription-sharpness readout across uninformative_bloated, partial_prescription, and sharp_prescription; toy cases can make bloated formulations look sharp. |
| 1 | `o_tractability_signal` | Tractability evaluation readout | 2 | intractable_expensive_signal / tractable_solvable_signal | Noisy tractability evaluation readout distinguishing intractable_expensive_signal from tractable_solvable_signal. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Tractability-Sharpness Balance | `state_mechanism` | A good model keeps salient features and sharp prescriptions without becoming intractable or bloated. | s_quality_context levels, C_sharpness/C_tractability_signal vectors, and B_formulation/B_quality_context transitions. |
| Toy-Case Tractability Illusion | `failure_mode` | Bloated or ill-posed formulations can appear sharp or tractable on toy cases before real-world testing. | A_sharpness and A_tractability_signal false positives from ill_posed_bloated and misses/retains contexts. |
| Second-Order Detail Bloat | `constraint` | Keeping too much second-order detail makes a formulation intractable and obscures salient prescriptions. | s_quality_context misses_salient_intractable levels and B_quality_context transitions under AI generation and stress-testing. |
| Human Experience Consolidator | `action_lever` | Human mathematical experience guides formulation and consolidates a balanced tractable-sharp model. | Action u0 hand-formulate and B_formulation u0 transitions toward balanced_model. |
| AI Formalization Search Burst | `action_lever` | AI tools rapidly iterate through many candidate formalizations of a real-world problem. | Action u1 AI-generate alternatives and B_formulation u1/B_quality_context u1 trial-and-error transitions. |
| Real-World Stress-Test Oracle | `instrument` | Testing a candidate against the real-world problem reveals whether it retains salient features and yields usable prescriptions. | Action u2 stress-test, A_sharpness/A_tractability_signal, and B_quality_context u2 salience-checking transitions. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Hand-formulate from experience | Hand-formulate from human experience; slow from ill-posed starts but effective at consolidating balanced models and retaining salient features. |
| 1 | AI-generate alternatives | Use AI tools to generate many alternative formalizations quickly; broad exploration that can churn and disturb a balanced model or reintroduce bloat. |
| 2 | Stress-test against problem | Stress-test a candidate against the real-world problem to check salient-feature retention and usable prescriptions; can expose oversimplification and demote balanced models. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Tim Roughgarden's argument that AI will accelerate the part of mathematical research concerned with modeling real-world problems for technology or consequential economic decisions, not only solving open problems. A good mathematical model balances tractability with sharp prescriptions, retaining only the most salient features while suppressing second-order details; formulation normally requires experience and extensive trial and error, and AI tools allow rapid iteration through many alternative formalizations, shortening the path from mathematics to practical impact. The factored model uses two state factors (formulation quality and a combined salience/tractability quality context), two observation modalities (prescription sharpness and tractability evaluation), and three actions (hand-formulation, AI generation, stress-testing); it omits specific mathematical techniques, proof and derivation work, human-AI collaboration protocols, and domain validation data.

### Modeling choices

- An applied mathematician or modeling lead is the decision maker because the essay emphasizes judgment about tractability, salient-feature retention, and sharpness in real-world modeling.
- Two state factors separate formulation quality (ill-posed/bloated, promising, balanced) from a four-level salience/tractability context, yielding 12 joint states that make the essay's balance explicit while remaining renderable.
- Two observation modalities capture sharpness (uninformative/bloated, partial, sharp) and tractability (intractable/expensive vs tractable/solvable), with noisy readouts reflecting toy-case illusions and stress-test surprises.
- Actions are hand-formulation from experience, AI generation of alternatives, and stress-testing against the real-world problem, directly encoding human experience, fast iteration, and practical validation.
- Additive preferences reward sharp, tractable models; the prior starts ill-posed with poor quality context; the habit prior leans toward hand-formulation and AI novelty over stress-testing; a ten-step horizon fits rapid formulation loops.

### Parameter rationale

- A_sharpness and A_tractability_signal are authored illustrative priors, not fitted numbers: bloated formulations can appear sharp or tractable on toy cases, promising candidates can read sharp or intractable, and balanced models can still read partially promising under stress tests when salience or tractability is weak.
- B_formulation and B_quality_context encode illustrative mechanisms: hand-formulation is slow from ill-posed starts but consolidates balanced models; AI generation churns through alternatives and can disturb balanced models; stress-testing promotes promising candidates while demoting oversimplified ones and improves salience/tractability context when applicable.
- C_sharpness=(-1.8, 0.1, 1.5) and C_tractability_signal=(-0.8, 0.9) reflect asymmetric stakes of tractable sharp prescriptions versus intractable bloat; D and E=(0.40, 0.36, 0.24) are authored priors, never fitted estimates.
- The 12-state, 6-observation factored model makes trial-and-error and stress-test tradeoffs explicit; custom elements such as the toy-case illusion and stress-test oracle are conceptual mappings, not extra fitted mechanisms.

### Empirical anchors

- Number of candidate formalizations evaluated per unit time and the share that survive stress tests or real-world backtests.
- Time from problem statement to a formulation experts rate as both tractable and sharply prescriptive for the target decision.
- Out-of-sample predictive or decision performance of models produced through AI-heavy versus human-heavy formulation workflows.
- Frequency and cost of toy-case sharpness that fails under real-world stress tests, measured through expert review or backtesting logs.

### Rival explanations

- AI may mainly accelerate mathematical solving and proof work rather than problem formulation, making formulation-speed gains secondary to symbolic or computational search.
- The binding constraint could be access to reliable real-world data and stress-testing oracles, not the number of candidate formalizations; the model would then need a richer verification factor.
- AI-generated formulations might systematically overfit toy cases or benchmarks, so apparent tractability and sharpness would not translate into practical prescriptions; the model can only flag this risk through noisy A and backfire transitions.

### Policy reading

For modeling teams, the model implies using AI generation when formulation is ill-posed or poor in salience/tractability context, reserving human experience to consolidate balanced models, and stress-testing promising candidates against the real-world problem rather than letting AI churn disturb a working formulation. Institutions should reward models that survive real-world stress tests rather than toy-case sharpness. Implications break down when a trustworthy stress-test oracle is unavailable, AI generation quality is poor, or stakeholder objectives cannot be summarized by additive modality preferences.

### Revision conditions

- Empirical comparisons showing AI-assisted formalization does not increase stress-test survival or decision quality should lower AI-generation transition benefits and revise E.
- Evidence that AI generation reliably improves consolidated models without disturbance would change B_formulation/B_quality_context self-transitions and remove churn backfire.
- If toy-case false positives are rare or stress-testing rarely demotes balanced models, revise A and B stress-test effects; if measurement access dominates, add verification-capacity structure.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `problem_specification_signal` | `information` | Upstream description of the real-world problem and the salient features a model must retain. |
| `formulation_feedback_signal` | `evidence` | Upstream observation of tractability, solvability, or prescription sharpness for a candidate formalization. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `candidate_formalization` | `option` | A candidate mathematical formulation that downstream analysis or decision models can evaluate and refine. |
| `tractability_sharpness_tradeoff` | `state` | A signal summarizing where a formulation sits between intractable detail and sharp but oversimplified prescription. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** AI-assisted teams explore more candidate formalizations per unit time and reach tractable, sharp models that inform real-world technology or economic decisions faster than human-only trial and error.
- **Failure signal:** AI-generated formulations remain intractable, miss salient features, or require so much human repair that the time from problem to practical impact does not fall.
- **Observable metrics:**
  - number of candidate formalizations evaluated per unit time
  - time from problem statement to a tractable, sharp model
  - fraction of AI-generated formulations that survive stress-testing
  - share of real-world decisions informed by an AI-assisted formulation

## Assumptions and limits

- Illustrative factored categorical POMDP for mathematical model formulation with two state factors (12 joint states), two observation modalities (6 joint observations), and three actions; not an empirical forecast or a 3x3x3 model.
- Specific mathematical techniques, proof and derivation work, human-AI interaction protocols, and domain validation data are collapsed or omitted; matrix entries are hand-set illustrative priors not fitted to research data.
- Combining salience retention and tractability into one four-level factor keeps PyMDP rendering tractable but couples those mechanisms; custom elements are conceptual mappings rather than extra numeric parameters.
- EU, IG, and EFE behavior and trace metrics depend on the committed illustrative priors and are reported only from generated evidence.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M20/extracted.json`](../../evidence/models/M20/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M20/simulation.json`](../../evidence/models/M20/simulation.json)
- Model evidence summary: [`evidence/models/M20/summary.json`](../../evidence/models/M20/summary.json)
- Active-inference analysis: [`evidence/active_inference/M20.json`](../../evidence/active_inference/M20.json)
- Worked two-step example: [`evidence/worked_examples/M20.json`](../../evidence/worked_examples/M20.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
