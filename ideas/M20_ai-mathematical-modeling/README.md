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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.841176, 0.129412, 0.0294118)
\qquad \text{(M20.1)}
$$

**M20.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.66, 0.22, 0.12)
\qquad \text{(M20.2)}
$$

**M20.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.3, 0.2, 2.5)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.44, 0.37, 0.19)
\qquad \text{(M20.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Intractable or uninformative” (index 0, C = -2.300); the prior is `D = (0.6600, 0.2200, 0.1200)` and the posterior after that observation is `q0 = (0.8412, 0.1294, 0.0294)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.193. Values are copied from [`evidence/worked_examples/M20.json`](../../evidence/worked_examples/M20.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Hand-formulate from experience | (0.590, 0.264, 0.147) | (0.385, 0.327, 0.288) | -0.099 | +0.082 | -0.018 | 0.440 | 0.0019 | yes (max \|Δ\| = 6.43e-08) |
| **u1 — AI-generate alternatives** (selected) | (0.287, 0.462, 0.251) | (0.285, 0.363, 0.352) | +0.296 | +0.089 | +0.385 | 0.370 | 0.9939 | yes (max \|Δ\| = 6.90e-08) |
| u2 — Stress-test against the problem | (0.535, 0.279, 0.186) | (0.364, 0.330, 0.306) | -0.006 | +0.091 | +0.085 | 0.190 | 0.0042 | yes (max \|Δ\| = 3.09e-08) |

Highest policy probability at t = 0: u1 — AI-generate alternatives, `q(π=u1) = 0.9939`, with EU = +0.296, IG = +0.089, and neg-EFE = +0.385 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — AI-generate alternatives (matches highest-probability action: yes). Max |Δneg-EFE| = 6.43e-08; max |Δq(π)| = 6.90e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“AI-generate alternatives”) and observation `o0` (“Intractable or uninformative”), the predicted next state is `p1 = (0.2873, 0.4615, 0.2512)`, the unnormalized update is `(0.1494, 0.1108, 0.0251)`, and the posterior is `q1 = (0.5237, 0.3883, 0.0880)`. PyMDP's committed `simulation.beliefs[1]` is `(0.5237, 0.3883, 0.0880)`, with maximum absolute error 2.64e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The modeling lead must infer whether the current formulation is ill-posed or bloated s0, a promising candidate s1, or a balanced tractable-and-sharp model s2. Evaluation feedback is noisy because toy-case tractability can make a bloated formulation look sharp, sharp special cases can make a promising candidate look balanced, and stress tests can reveal oversimplification in an apparently balanced model.

### Epistemic value

AI generation (u1) is the broad probe from an ill-posed start because generated alternatives spread across ill-posed, promising, and balanced statuses; stress-testing (u2) is the decisive probe of whether a promising candidate retains salient features; hand-formulation (u0) provides little new information when the model is already balanced and preserves it. Exact IG values depend on the committed priors and are generated in evidence.

### Pragmatic value

C = (-2.3, 0.2, 2.5) prefers tractable and sharp formulations o2 over partial promise o1 over intractable or uninformative o0. AI generation moves s0 toward promising and balanced variants (s1 0.48, s2 0.22), stress-testing converts s1 to s2 (0.66), and hand-formulation consolidates s2 (0.76); AI churn from s2 disturbs a balanced model (s2 0.40), and stress-testing from s0 stays ill-posed (0.62).

### Policy reading

Design intent: generate AI alternatives (u1) when belief favors ill-posed s0, stress-test (u2) when belief favors a promising candidate s1, and hand-formulate (u0) to consolidate a balanced model s2; noisy tractability and sharpness observations move belief among states and switch the policy. Exact rollout traces and threshold metrics are generated by the evidence pipeline from the committed matrices.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 10 steps |
| Action counts (seed 0) | u0 Hand-formulate from experience = 6; u1 AI-generate alternatives = 3; u2 Stress-test against the problem = 1 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.817 |
| Max single-action share | 0.600 |
| Preference gain | +0.543 |
| Mean chosen expected utility (EU) | 0.649 |
| Mean chosen information gain (IG) | 0.092 |
| Mean chosen neg-EFE | 0.742 |
| Policy entropy (normalized mean) | 0.403 |
| Belief entropy, initial → final | 0.468 → 0.553 (reduction -0.085) |
| EFE recomputation max abs error | 1.11e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.600 ≤ 0.8); preference-gain check met (PG +0.543 > 0); EFE-consistency check met (max |Δneg-EFE| 1.11e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.600 (met) |
| Normalized action entropy | 0.000 | 0.817 |
| Preference gain (raw nats) | +1.107 | +0.543 |
| Mean chosen EU (raw nats) | 1.276 | 0.649 |
| Mean chosen IG | 0.184 | 0.092 |

Per-model analysis: [`evidence/active_inference/M20.json`](../../evidence/active_inference/M20.json). Recomputed from `evidence/models/M20/extracted.json`, `evidence/models/M20/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.556–0.817 (mean 0.730); preference gain +0.543–+1.293 (mean +0.851); max action share 0.600–0.700 (mean 0.660).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 6 / 3 / 1 | 3 | 0.817 | +0.543 | 0.600 | met |
| 1 | 7 / 3 / 0 | 2 | 0.556 | +1.273 | 0.700 | met |
| 2 | 6 / 3 / 1 | 3 | 0.817 | +0.563 | 0.600 | met |
| 3 | 7 / 2 / 1 | 3 | 0.730 | +0.583 | 0.700 | met |
| 4 | 7 / 2 / 1 | 3 | 0.730 | +1.293 | 0.700 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Hand-formulate from experience | u1 — AI-generate alternatives | u2 — Stress-test against the problem |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 94 (40.7%) | 71 (30.7%) | 66 (28.6%) |
| Best-IG grid points | 85 | 74 | 72 |
| Observed seed-0 action counts | 6 | 3 | 1 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.989); grid-optimal actions: u0 (Hand-formulate from experience), u1 (AI-generate alternatives), u2 (Stress-test against the problem); observed seed-0 actions: u0 (Hand-formulate from experience), u1 (AI-generate alternatives), u2 (Stress-test against the problem); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.221 | 0.113 | -0.108 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.755 | 0.614 | -0.141 |
| Preference range `max C - min C` (raw nats) | 5.000 | 4.800 | -0.200 |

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
- **Decision maker:** An applied mathematician or modeling lead working with AI tools to formulate a mathematical model of a real-world problem that balances tractability with sharp prescriptions.
- **Preference (`C`):** C = (-2.3, 0.2, 2.5) favors tractable and sharp formulations over partial promise over intractable or uninformative ones: o2 most preferred, o1 next, o0 least; magnitudes reflect the value of a model that guides real decisions and the cost of intractable or uninformative work.
- **Dynamics (`B`):** B encodes three formulation mechanisms. u0 hand-formulation is slow from ill-posed s0 (stays s0 0.68), refines promising s1 (s2 0.44, s1 0.44), and consolidates balanced s2 best (0.76). u1 AI generation is trial-and-error churn: from s0 it produces promising/balanced variants (s1 0.48, s2 0.22) alongside bloat (0.30); from s1 it quickly yields balanced candidates (0.42) but also bloat (0.22); from s2 churn disturbs the balanced model (s2 0.40, s1 0.38, s0 0.22). u2 stress-testing exposes ill-posedness from s0 (0.62 stays s0), converts promising s1 to balanced s2 (0.66), and can demote balanced s2 when oversimplification is exposed (s2 0.56, s1 0.32, s0 0.12).
- **Prior (`D`):** D = (0.66, 0.22, 0.12) starts mostly on the ill-posed or bloated state with smaller promising and balanced shares, reflecting the essay's premise that formulation begins with experience and trial and error.
- **Key tradeoff:** Iterating quickly with AI to explore many formalizations while avoiding churn that disturbs a balanced model, versus using human experience and stress tests to confirm that a candidate is simultaneously tractable and sharp; AI generation is strongest from an ill-posed start, stress-testing converts promising candidates, and hand-formulation consolidates balanced ones.
- **Horizon:** 10 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Ill-posed or bloated formulation | The formulation is ill-posed, retains too much second-order detail, is intractable, or yields no sharp prescription; toy-case tractability can still make it look promising. |
| 1 | Promising candidate formulation | The formulation captures salient features and is being iterated, but tractability or sharpness is not yet confirmed against the real-world problem. |
| 2 | Balanced model | The formulation balances tractability with sharp prescriptions and suppresses second-order details well enough to guide a real-world decision or technology; stress tests can still reveal oversimplification. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Intractable or uninformative | The formulation cannot be solved usefully or produces no sharp prescription. |
| 1 | Partial promise | The formulation is tractable but misses salient features, or is sharp but still hard to solve or only partially tested. |
| 2 | Tractable and sharp | The formulation appears tractable and sharp; can be falsely suggested by toy-case behavior in an ill-posed or bloated formulation and can still read as partial promise in a balanced model under stress tests. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Hand-formulate from experience | Rely on human experience to write or revise a formulation directly; slow from an ill-posed start but strong at consolidating a balanced model. |
| 1 | AI-generate alternatives | Use AI tools to iterate quickly through many candidate formalizations; broad and fast, but churning alternatives can disturb a balanced model and generate bloated variants. |
| 2 | Stress-test against the problem | Stress-test a candidate against the real-world problem to check salient-feature retention and usable prescriptions; converts promising candidates to balanced models but can expose oversimplification in balanced ones. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Tim Roughgarden's argument that AI will accelerate the part of mathematical research concerned with modeling real-world problems for technology or consequential economic decisions, not only solving open problems. A good mathematical model balances tractability with sharp prescriptions, retaining only the most salient features while suppressing second-order details; formulation normally requires experience and extensive trial and error, and AI tools now allow rapid iteration through many alternative formalizations, shortening the path from mathematics to practical impact. The model represents three formulation-quality states, three noisy evaluation readouts, and three actions (hand-formulate from experience, AI-generate alternatives, stress-test against the problem); it leaves out specific mathematical techniques, proof and derivation work, human-AI collaboration protocols, and domain validation data.

### Modeling choices

- An applied mathematician or modeling lead is the decision maker because the source emphasizes judgment about tractability, salient-feature retention, and sharpness in real-world modeling.
- Three hidden states capture formulation quality: ill-posed or bloated, promising candidate, and balanced tractable-and-sharp model, matching the essay's balance between suppressing detail and preserving prescriptions.
- Observations are intractable or uninformative, partial promise, and tractable and sharp; treating them as noisy readouts reflects the difficulty of judging a model before testing it against the real problem.
- Actions are hand-formulation from experience, AI generation of alternatives, and stress-testing, directly encoding the division of labor between human experience, fast AI iteration, and real-world validation.
- Preferences rank tractable and sharp models above partial promise above intractable ones; the prior starts mostly ill-posed, habit favors hand-formulation and AI novelty over stress-testing, and a ten-step horizon fits a rapid formulation loop.

### Parameter rationale

- A's illustrative priors encode toy-case false positives: bloated s0 can read as tractable and sharp on a toy case 0.20 or partially promising 0.28; promising s1 reads sharp 0.30 or intractable 0.24; balanced s2 still reads partial promise 0.28 under stress tests and occasionally intractable 0.10.
- B's authored mechanisms: hand-formulation stays ill-posed 0.68 from s0 but consolidates s2 0.76; AI generation churns s0 into s1 0.48 and s2 0.22 while keeping s0 0.30, yields s2 0.42 from s1 alongside bloat 0.22, and disturbs balanced s2 down to 0.40; stress-testing exposes s0 at 0.62 stays s0, converts s1 to s2 0.66, and can demote s2 to 0.56.
- C=(-2.3, 0.2, 2.5) values tractable sharpness over partial promise over intractability; D=(0.66, 0.22, 0.12) starts at an ill-posed or bloated formulation; E=(0.44, 0.37, 0.19) encodes habit toward human experience and AI novelty while underweighting stress-testing. All entries are hand-set illustrative priors, never fitted estimates.
- The 3x3x3 model is useful because it makes the essay's trial-and-error loop explicit and distinguishes generation, consolidation, and problem stress-testing without claiming to model mathematical proof search.

### Empirical anchors

- Number of candidate formalizations evaluated per unit time and the share that survive stress tests or real-world backtests.
- Time from problem statement to a formulation that experts rate as both tractable and sharply prescriptive for the target decision.
- Out-of-sample predictive or decision performance of models produced through AI-heavy versus human-heavy formulation workflows.
- Frequency and cost of toy-case sharpness that fails under real-world stress tests, measured through expert review or backtesting logs.

### Rival explanations

- AI may mainly accelerate mathematical solving and proof work rather than problem formulation, making formulation-speed gains secondary to symbolic or computational search.
- The binding constraint could be access to reliable real-world data and stress-testing oracles, not the number of candidate formalizations; the model would then need observation states for verification quality.
- AI-generated formulations might systematically overfit toy cases or benchmarks, so apparent tractability and sharpness would not translate into practical prescriptions; the model can only flag this risk through noisy A and backfire transitions.

### Policy reading

For modeling teams, the model implies using AI generation when a formulation is still ill-posed or bloated, reserving human experience to consolidate a balanced model, and stress-testing promising candidates against the real-world problem rather than letting AI churn disturb a working formulation. Institutions should reward models that survive real-world stress tests rather than those that look sharp on toy cases. Implications break down when a trustworthy stress-test oracle is unavailable, when AI generation quality is poor, or when stakeholder objectives cannot be summarized by a single tractability-sharpness preference ordering.

### Revision conditions

- Empirical comparisons showing AI-assisted formalization does not increase stress-test survival or decision quality should lower AI-generation transition benefits and revise E.
- Evidence that AI generation reliably improves consolidated models without disturbance would change B's s2 self-transition and remove the churn backfire.
- If toy-case false positives are rare or stress-testing rarely demotes balanced models, revise A and B's s2 stress-test effects; if measurement access dominates, add a verification-capacity state.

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

- Coarse 3x3x3 illustrative POMDP that formalizes the decision structure of the essay; it is not an empirical forecast of AI's effect on mathematical modeling productivity.
- The model represents formulation quality with only three hidden states and collapses human experience, AI iteration, and stress-testing into three actions; it does not capture specific mathematical techniques or the division of labor between human researchers and AI tools.
- Matrix entries (including C, D, E, toy-case tractability false positives, and AI-generation churn transitions) are hand-set illustrative priors authored for the v5 enriched redesign, not estimates fitted to research data.
- EU, IG, and EFE behavior and realized action use depend on these illustrative priors and are reported from generated evidence rather than asserted as empirical policy behavior.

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
