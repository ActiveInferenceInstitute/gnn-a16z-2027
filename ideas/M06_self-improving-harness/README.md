<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M06 — AI applications will become self-improving harnesses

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

**Model 6 (M06) — Self-Improving Harness.** Six-panel evidence figure for the Big Idea “AI applications will become self-improving harnesses” (Fabrizio Serafini; The Company That Learns), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M06/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Fixed-logic application; s1 = Eval-gated learning harness; s2 = Compounding system of intelligence; o0 = Repeated failure and stagnation; o1 = Eval-gated improvement; o2 = Compounding improvement; u0 = Execute workflow with current harness; u1 = Capture failures and successes; u2 = Eval-gate and adopt a change. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M06.png) · [vector PDF](../../manuscript/figures/models_pdf/M06.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M06/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M06/simulation.json`. Numbers (M06.1)–(M06.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M06

These equations instantiate the shared family definitions for **M06: Self-Improving Harness** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Fixed-logic application`; `s_1 = Eval-gated learning harness`; `s_2 = Compounding system of intelligence`; `o_0 = Repeated failure and stagnation`; `o_1 = Eval-gated improvement`; `o_2 = Compounding improvement`; `u_0 = Execute workflow with current harness`; `u_1 = Capture failures and successes`; `u_2 = Eval-gate and adopt a change`

**M06.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Execute workflow with current harness`, `Capture failures and successes`, and `Eval-gate and adopt a change`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.378378, 0.486486, 0.135135)
\qquad \text{(M06.1)}
$$

**M06.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.44, 0.36, 0.2)
\qquad \text{(M06.2)}
$$

**M06.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-1.6, 0.05, 1.45)
\qquad \text{(M06.3)}
$$

**M06.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M06.4)}
$$

**M06.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.4, 0.32, 0.28)
\qquad \text{(M06.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Eval-gated improvement” (index 1, C = +0.050); the prior is `D = (0.4400, 0.3600, 0.2000)` and the posterior after that observation is `q0 = (0.3784, 0.4865, 0.1351)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.106. Values are copied from [`evidence/worked_examples/M06.json`](../../evidence/worked_examples/M06.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Execute workflow with current harness | (0.382, 0.376, 0.243) | (0.329, 0.326, 0.346) | -0.008 | +0.217 | +0.208 | 0.400 | 0.0277 | yes (max \|Δ\| = 3.27e-08) |
| **u1 — Capture failures and successes** (selected) | (0.178, 0.534, 0.288) | (0.221, 0.348, 0.431) | +0.288 | +0.149 | +0.437 | 0.320 | 0.8642 | yes (max \|Δ\| = 1.75e-07) |
| u2 — Eval-gate and adopt a change | (0.345, 0.293, 0.362) | (0.305, 0.305, 0.390) | +0.092 | +0.224 | +0.316 | 0.280 | 0.1081 | yes (max \|Δ\| = 7.40e-08) |

Highest policy probability at t = 0: u1 — Capture failures and successes, `q(π=u1) = 0.8642`, with EU = +0.288, IG = +0.149, and neg-EFE = +0.437 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Capture failures and successes (matches highest-probability action: yes). Max |Δneg-EFE| = 5.12e-08; max |Δq(π)| = 1.75e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Capture failures and successes”) and observation `o0` (“Repeated failure and stagnation”), the predicted next state is `p1 = (0.1784, 0.5335, 0.2881)`, the unnormalized update is `(0.1177, 0.0747, 0.0288)`, and the posterior is `q1 = (0.5322, 0.3376, 0.1302)`. PyMDP's committed `simulation.beliefs[1]` is `(0.5322, 0.3376, 0.1302)`, with maximum absolute error 2.95e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The controller never sees harness maturity directly: manual patches make fixed logic emit eval-gated improvement (o1 0.28), selective eval-gated gains make s1 emit compounding improvement (o2 0.42), and distribution shift makes compounding s2 emit stagnation (o0 0.10). Belief over fixed-logic, eval-gated, and compounding stages must be inferred from noisy workflow outcomes.

### Epistemic value

Capturing outcomes from fixed logic generates evidence about whether failures become regression tests and successes become reusable methods, while eval-gated adoption from an eval harness tests whether gains truly compound. Because s1 can emit o2 and s0 can emit o1, repeated outcomes and action effects carry information about real maturity. Exact IG, EU, neg-EFE, and t=0/t=1 worked values are generated from the committed matrices in evidence/worked_examples/M06.json and evidence, not hard-coded here.

### Pragmatic value

C = (-1.60, 0.05, 1.45) places compounding improvement above eval-gated improvement and repeated failure at the bottom. The transition design makes capturing feedback the expected-utility leader from pure s0, eval-gated adoption from s1, and execution from compounding s2; exact decompositions are generated in evidence/worked_examples/M06.json and evidence.

### Policy reading

Intended behavior is capture-first from fixed logic, eval-gated adoption from a live eval harness, and execution once compounding is believed; regression risk from stale evals keeps adoption from being selected blindly at s2. On the default seed-0 rollout u0 and u1 are exercised while adoption u2 remains a narrow s1-region option and is not taken; all seeds 0-4 still pass the recorded thresholds, with seed 1 at the 0.80 single-action-share boundary. Exact traces and metrics are generated in evidence, not hand-coded here.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 20 steps |
| Action counts (seed 0) | u0 Execute workflow with current harness = 5; u1 Capture failures and successes = 15; u2 Eval-gate and adopt a change = 0 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.512 |
| Max single-action share | 0.750 |
| Preference gain | +0.596 |
| Mean chosen expected utility (EU) | 0.415 |
| Mean chosen information gain (IG) | 0.124 |
| Mean chosen neg-EFE | 0.538 |
| Policy entropy (normalized mean) | 0.788 |
| Belief entropy, initial → final | 0.900 → 0.645 (reduction +0.255) |
| EFE recomputation max abs error | 2.31e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.750 ≤ 0.8); preference-gain check met (PG +0.596 > 0); EFE-consistency check met (max |Δneg-EFE| 2.31e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.750 (met) |
| Normalized action entropy | 0.000 | 0.512 |
| Preference gain (raw nats) | +1.794 | +0.596 |
| Mean chosen EU (raw nats) | 1.202 | 0.415 |
| Mean chosen IG | 0.174 | 0.124 |

Per-model analysis: [`evidence/active_inference/M06.json`](../../evidence/active_inference/M06.json). Recomputed from `evidence/models/M06/extracted.json`, `evidence/models/M06/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.600); normalized action entropy 0.512–0.750 (mean 0.635); preference gain +0.526–+0.971 (mean +0.674); max action share 0.550–0.800 (mean 0.680).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 5 / 15 / 0 | 2 | 0.512 | +0.596 | 0.750 | met |
| 1 | 3 / 16 / 1 | 3 | 0.558 | +0.526 | 0.800 | met |
| 2 | 7 / 12 / 1 | 3 | 0.750 | +0.666 | 0.600 | met |
| 3 | 4 / 14 / 2 | 3 | 0.730 | +0.609 | 0.700 | met |
| 4 | 9 / 11 / 0 | 2 | 0.626 | +0.971 | 0.550 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Execute workflow with current harness | u1 — Capture failures and successes | u2 — Eval-gate and adopt a change |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 17 (7.4%) | 189 (81.8%) | 25 (10.8%) |
| Best-IG grid points | 105 | 3 | 123 |
| Observed seed-0 action counts | 5 | 15 | 0 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.543); grid-optimal actions: u0 (Execute workflow with current harness), u1 (Capture failures and successes), u2 (Eval-gate and adopt a change); observed seed-0 actions: u0 (Execute workflow with current harness), u1 (Capture failures and successes); unused in seed 0: u2 (Eval-gate and adopt a change); grid-optimal actions never observed (unexercised key actions): u2 (Eval-gate and adopt a change); observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is policy-optimal on part of the belief simplex but unexercised at seed 0, while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.408 | 0.196 | -0.212 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.728 | 0.661 | -0.067 |
| Preference range `max C - min C` (raw nats) | 4.400 | 3.050 | -1.350 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Recorded criteria were not met under 3 of 7 seed-0 one-factor perturbations:

- `a_mix_uniform_0.2`: lost `distinct_actions`, `max_action_share` (action counts `0 / 20 / 0`, distinct actions 1, max share 1.000, preference gain +0.442).
- `c_scale_1.5`: lost `distinct_actions`, `max_action_share` (action counts `0 / 20 / 0`, distinct actions 1, max share 1.000, preference gain +0.894).
- `gamma_32`: lost `max_action_share` (action counts `0 / 18 / 2`, distinct actions 2, max share 0.900, preference gain +0.596).

The other 4 perturbation(s) preserved the recorded criteria. This is a selected one-factor fragility screen, not a global sensitivity analysis or posterior predictive check; see [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** AI application team or harness controller choosing how to handle the next workflow execution and its improvement feedback.
- **Preference (`C`):** C = (-1.60, 0.05, 1.45) favors a compounding self-improving application: o2 (compounding improvement) is preferred to o1 (eval-gated improvement), which is preferred to o0 (repeated failure and stagnation).
- **Dynamics (`B`):** B makes plain execution lock in fixed logic from s0 (s0 0.80, s1 0.14, s2 0.06), give modest harvest from s1 (s1 0.58, s2 0.28), and harvest compounding from s2 (s2 0.62, s1 0.30, s0 0.08). Capturing feedback u1 moves fixed logic into eval-gated learning (s1 0.58, s0 0.34, s2 0.08), strengthens an eval harness (s1 0.54, s2 0.38), and supports compounding at s2 (s2 0.54, s1 0.38). Eval-gated adoption u2 stalls without evals at s0 (s0 0.76), converts s1 into compounding (s2 0.58, s1 0.34), and at s2 risks regression when evals are stale (s1 0.44, s2 0.42, s0 0.14).
- **Prior (`D`):** D = (0.44, 0.36, 0.20) starts deliberately mixed: fixed logic still dominates many applications, while manual patches and informal learning create plausible partial progress and a smaller chance of a compounding harness.
- **Key tradeoff:** Spending effort capturing failures and successes as regression tests, evals, and reusable methods and eval-gating each change, versus simply executing the workflow; improvement compounds only when capture and eval-gated adoption precede execution at maturity, and adoption with stale evals can regress.
- **Horizon:** 20 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Fixed-logic application | Application runs on prompts, skill files, and fixed workflow logic; mistakes repeat and manual patches only temporarily mimic eval-gated gains (o1 0.28). |
| 1 | Eval-gated learning harness | Outcomes are captured as regression tests, evals, and reusable methods, and candidate changes are eval-gated before adoption; selective gains can look compounding (o2 0.42). |
| 2 | Compounding system of intelligence | The harness reliably improves accuracy, speed, and cost per task over time, expanding feasible automation; distribution shift can still surface stagnation (o0 0.10) or partial gains (o1 0.22). |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Repeated failure and stagnation | Same mistakes recur and manual intervention is needed; most likely at s0 (0.66) but still possible at s2 (0.10) under distribution shift. |
| 1 | Eval-gated improvement | New regression tests, evals, and reusable methods yield measurable gains; s1 emits it 0.44 but manual fixes at s0 mimic it 0.28. |
| 2 | Compounding improvement | Accuracy rises and cost per task falls over time; strongest at s2 (0.68), but selective eval-gated gains at s1 can look compounding (0.42). |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Execute workflow with current harness | Complete the workflow using the current harness without changing it; locks in fixed logic at s0, gives modest harvest at s1, and harvests compounding reliability at s2. |
| 1 | Capture failures and successes | Convert failures into regression tests and new evals, and successes into reusable methods; route out of fixed logic, strengthens a learning harness, and supports compounding without adopting changes. |
| 2 | Eval-gate and adopt a change | Test a proposed harness change against the live eval set and adopt only if it passes; stalls without evals at s0, converts s1 into compounding, and carries regression risk with stale evals at s2. |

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

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical application-performance model or a forecast for any specific enterprise workflow.
- It collapses the two jobs (complete a workflow and improve how it gets done) and the three feedback mechanisms into three actions and a single maturity ladder.
- It assumes the live eval set faithfully represents production quality; eval overfitting, gaming, and distribution shift appear only as noisy observations and stale-eval regression risk in B, not as explicit mechanisms.
- Accuracy, speed, and cost are combined into one preferred observation class; matrix entries and the 20-step horizon are illustrative priors, not fitted telemetry.
- This v4.0.0 redesign makes outcome readouts false-positive prone and adds stale-eval regression risk; all seeds 0-4 pass, but seed-0 uses only execution and capture (adoption u2 is not selected) and seed 1 sits at the 0.80 share boundary.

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
