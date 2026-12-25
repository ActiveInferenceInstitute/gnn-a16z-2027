<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M20 — AI-assisted mathematical modeling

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

**Model 20 (M20) — Model-Formulation Search Loop.** Six-panel evidence figure for the Big Idea “AI-assisted mathematical modeling” (Tim Roughgarden; Life, Reengineered), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M20/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Ill-posed or bloated formulation; s1 = Promising candidate formulation; s2 = Balanced model; o0 = Intractable or uninformative; o1 = Partial promise; o2 = Tractable and sharp; u0 = Hand-formulate from experience; u1 = AI-generate alternatives; u2 = Stress-test against the problem. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M20.png) · [vector PDF](../../manuscript/figures/models_pdf/M20.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M20/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M20/simulation.json`. Numbers (M20.1)–(M20.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M20

These equations instantiate the shared family definitions for **M20: Model-Formulation Search Loop** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Ill-posed or bloated formulation`; `s_1 = Promising candidate formulation`; `s_2 = Balanced model`; `o_0 = Intractable or uninformative`; `o_1 = Partial promise`; `o_2 = Tractable and sharp`; `u_0 = Hand-formulate from experience`; `u_1 = AI-generate alternatives`; `u_2 = Stress-test against the problem`

**M20.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Hand-formulate from experience`, `AI-generate alternatives`, and `Stress-test against the problem`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.889223, 0.0863687, 0.0244086)
\qquad \text{(M20.1)}
$$

**M20.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.64, 0.23, 0.13)
\qquad \text{(M20.2)}
$$

**M20.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.5, 0, 2.5)
\qquad \text{(M20.3)}
$$

**M20.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M20.4)}
$$

**M20.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.38, 0.34, 0.28)
\qquad \text{(M20.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Intractable or uninformative” (index 0, C = -2.500); the prior is `D = (0.6400, 0.2300, 0.1300)` and the posterior after that observation is `q0 = (0.8892, 0.0864, 0.0244)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.860. Values are copied from [`evidence/worked_examples/M20.json`](../../evidence/worked_examples/M20.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Hand-formulate from experience | (0.659, 0.239, 0.102) | (0.546, 0.283, 0.171) | -0.936 | +0.209 | -0.728 | 0.380 | 1.78e-08 | yes (max \|Δ\| = 1.19e-07) |
| **u1 — AI-generate alternatives** (selected) | (0.254, 0.400, 0.346) | (0.303, 0.349, 0.348) | +0.113 | +0.281 | +0.395 | 0.340 | 1.0000 | yes (max \|Δ\| = 1.57e-07) |
| u2 — Stress-test against the problem | (0.508, 0.291, 0.200) | (0.455, 0.304, 0.241) | -0.533 | +0.271 | -0.262 | 0.280 | 2.26e-05 | yes (max \|Δ\| = 3.38e-08) |

Highest policy probability at t = 0: u1 — AI-generate alternatives, `q(π=u1) = 1.0000`, with EU = +0.113, IG = +0.281, and neg-EFE = +0.395 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — AI-generate alternatives (matches highest-probability action: yes). Max |Δneg-EFE| = 1.57e-07; max |Δq(π)| = 1.23e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“AI-generate alternatives”) and observation `o0` (“Intractable or uninformative”), the predicted next state is `p1 = (0.2543, 0.4000, 0.3457)`, the unnormalized update is `(0.1882, 0.0800, 0.0346)`, and the posterior is `q1 = (0.6216, 0.2642, 0.1142)`. PyMDP's committed `simulation.beliefs[1]` is `(0.6216, 0.2642, 0.1142)`, with maximum absolute error 4.34e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The modeling lead must infer the true quality of the current formulation: whether it is ill-posed or bloated, a promising candidate, or a balanced model that is both tractable and yields sharp prescriptions. Evaluation feedback is noisy and partial, so formulation quality is never observed directly.

### Epistemic value

AI-generated alternatives (u1) have the highest expected state information gain at each pure formulation state (0.282 at s0, 0.272 at s1, 0.279 at s2) because the generated batch can land across ill-posed, promising, and balanced formalizations. On mixed beliefs the information advantage is flat and shared: over the 21x21 belief simplex mean IG is 0.278 for u0, 0.278 for u1, and 0.275 for u2, with u0 IG-maximal on 101 grid beliefs, u1 on 61, and u2 on 69. At the prior D, u2 has slightly higher IG (0.302 versus 0.280) but much lower expected utility, so generation wins at the prior through its combined pragmatic and epistemic score while stress-testing remains the more informative action on some candidate-heavy mixed beliefs.

### Pragmatic value

C=(-2.5, 0.0, 2.5) prefers tractable and sharp formulations (o2) over partial promise (o1) over intractable or uninformative ones (o0). AI generation moves an ill-posed attempt into a broader mix of promising and balanced variants, stress testing converts a promising candidate into a balanced model with probability 0.72, and hand-formulation consolidates a balanced model with probability 0.72.

### Policy reading

Design intent: generate AI alternatives at pure s0 (p=1.000), stress-test at pure s1 (p=1.000), and hand-formulate at pure s2 (p=0.991). The AI-generation action is not a foil and is not dominated: it is exercised on every seed 0-4 and on the seed-0 10-step rollout (u0=5, u1=4, u2=1; max share 0.50), with switching driven by observations that shift the belief between ill-posed, promising, and balanced formulations. Across seeds 0-4 all runs pass the recorded criteria with max share 0.50 and top-versus-second action policy margins of at least 0.52 on seed 0. Hand-formulation is the conservative consolidation choice at s2, not a shortcut.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 10 steps |
| Action counts (seed 0) | u0 Hand-formulate from experience = 5; u1 AI-generate alternatives = 4; u2 Stress-test against the problem = 1 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.859 |
| Max single-action share | 0.500 |
| Preference gain | +1.110 |
| Mean chosen expected utility (EU) | 0.526 |
| Mean chosen information gain (IG) | 0.254 |
| Mean chosen neg-EFE | 0.780 |
| Policy entropy (normalized mean) | 0.135 |
| Belief entropy, initial → final | 0.370 → 0.294 (reduction +0.076) |
| EFE recomputation max abs error | 1.57e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +1.110 > 0); EFE-consistency check met (max |Δneg-EFE| 1.57e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.500 (met) |
| Normalized action entropy | 0.000 | 0.859 |
| Preference gain (raw nats) | +1.107 | +1.110 |
| Mean chosen EU (raw nats) | 1.276 | 0.526 |
| Mean chosen IG | 0.184 | 0.254 |

Per-model analysis: [`evidence/active_inference/M20.json`](../../evidence/active_inference/M20.json). Recomputed from `evidence/models/M20/extracted.json`, `evidence/models/M20/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.859–0.937 (mean 0.890); preference gain +0.610–+2.110 (mean +1.310); max action share 0.500–0.500 (mean 0.500).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 5 / 4 / 1 | 3 | 0.859 | +1.110 | 0.500 | met |
| 1 | 5 / 4 / 1 | 3 | 0.859 | +1.360 | 0.500 | met |
| 2 | 2 / 3 / 5 | 3 | 0.937 | +0.610 | 0.500 | met |
| 3 | 5 / 3 / 2 | 3 | 0.937 | +1.360 | 0.500 | met |
| 4 | 5 / 1 / 4 | 3 | 0.859 | +2.110 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Hand-formulate from experience | u1 — AI-generate alternatives | u2 — Stress-test against the problem |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 38 (16.5%) | 77 (33.3%) | 116 (50.2%) |
| Best-IG grid points | 101 | 61 | 69 |
| Observed seed-0 action counts | 5 | 4 | 1 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.918); grid-optimal actions: u0 (Hand-formulate from experience), u1 (AI-generate alternatives), u2 (Stress-test against the problem); observed seed-0 actions: u0 (Hand-formulate from experience), u1 (AI-generate alternatives), u2 (Stress-test against the problem); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.221 | 0.222 | 0.000 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.755 | 0.605 | -0.150 |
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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An applied mathematician or modeling lead working with AI tools to formulate a model of a real-world problem.
- **Preference (`C`):** C=(-2.5, 0.0, 2.5) favors formulations that are tractable and sharp over partial promise over intractable or uninformative ones: o2 is preferred to o1, which is preferred to o0.
- **Dynamics (`B`):** B makes hand-formulation slow from an ill-posed start (column s0 stays s0 at 0.72) but best at consolidating a balanced model (column s2 keeps s2 at 0.72). AI generation spreads formalizations across all three quality statuses from every starting belief (columns s0=(0.26,0.40,0.34), s1=(0.20,0.40,0.40), s2=(0.24,0.40,0.36)), so it probes broadly while churning a balanced model. Stress-testing is weak on an ill-posed formulation (column s0 stays s0 at 0.56), converts a promising candidate into a balanced model (column s1 has s2=0.72), and confirms a balanced model less strongly than hand-formulation (column s2 has s2=0.56 with 0.26 leak to s1).
- **Prior (`D`):** D=(0.64, 0.23, 0.13) starts mostly on the ill-posed or bloated state with smaller mass on promising candidates and balanced models, reflecting the essay's premise that formulation begins with trial and error.
- **Key tradeoff:** Using AI to iterate quickly through many formalizations, whose evaluation feedback is broad but noisy, versus spending human experience and stress tests to confirm that a candidate is both tractable and sharp, then hand-refining once the model is balanced.
- **Horizon:** 10 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Ill-posed or bloated formulation | The current formulation retains too much detail, is intractable, or yields no sharp prescription. |
| 1 | Promising candidate formulation | The formulation captures salient features and is being iterated for tractability and sharpness. |
| 2 | Balanced model | The formulation is tractable and yields sharp prescriptions ready to guide a real-world decision or technology. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Intractable or uninformative | The formulation cannot be solved usefully or produces no sharp prescription. |
| 1 | Partial promise | The formulation is tractable but misses salient features, or is sharp but still hard to solve. |
| 2 | Tractable and sharp | The formulation balances tractability with sharp prescriptions and retains the salient features. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Hand-formulate from experience | Rely on human experience to write or revise a formulation directly. |
| 1 | AI-generate alternatives | Use AI tools to iterate quickly through many candidate formalizations of the problem. |
| 2 | Stress-test against the problem | Check whether a candidate retains salient features and yields usable prescriptions for the real-world decision. |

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

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast of AI's effect on mathematical modeling productivity.
- The model represents formulation quality with only three hidden states and collapses human experience, AI iteration, and stress-testing into three actions.
- Matrix entries (including C=(-2.5, 0.0, 2.5), D=(0.64, 0.23, 0.13), and the near-uniform AI-generation transition columns) are illustrative priors authored for the v2/v3 refinement; they are not estimates fitted to research data.
- All three actions are genuine alternatives (no intentionally dominated foil); the AI-generation action is exercised on seeds 0-4, and all five runs pass the recorded criteria, but these margins reflect the illustrative priors rather than empirical policy behavior.
- The model does not capture the specific mathematical techniques or the division of labor between human researchers and AI tools beyond the three coarse actions.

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
