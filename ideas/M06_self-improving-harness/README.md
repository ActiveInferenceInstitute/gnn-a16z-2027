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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.938503, 0.0534759, 0.00802139)
\qquad \text{(M06.1)}
$$

**M06.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.72, 0.2, 0.08)
\qquad \text{(M06.2)}
$$

**M06.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-1.35, 0.12, 1.18)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.38, 0.32, 0.3)
\qquad \text{(M06.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Repeated failure and stagnation” (index 0, C = -1.350); the prior is `D = (0.7200, 0.2000, 0.0800)` and the posterior after that observation is `q0 = (0.9385, 0.0535, 0.0080)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.593. Values are copied from [`evidence/worked_examples/M06.json`](../../evidence/worked_examples/M06.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Execute workflow with current harness | (0.796, 0.143, 0.060) | (0.648, 0.224, 0.129) | -0.696 | +0.184 | -0.512 | 0.380 | 6.41e-05 | yes (max \|Δ\| = 8.70e-08) |
| **u1 — Capture failures and successes** (selected) | (0.325, 0.595, 0.080) | (0.354, 0.391, 0.255) | -0.129 | +0.231 | +0.102 | 0.320 | 0.9998 | yes (max \|Δ\| = 1.27e-07) |
| u2 — Eval-gate and adopt a change | (0.775, 0.151, 0.074) | (0.633, 0.227, 0.140) | -0.662 | +0.202 | -0.460 | 0.300 | 1.16e-04 | yes (max \|Δ\| = 1.78e-07) |

Highest policy probability at t = 0: u1 — Capture failures and successes, `q(π=u1) = 0.9998`, with EU = -0.129, IG = +0.231, and neg-EFE = +0.102 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Capture failures and successes (matches highest-probability action: yes). Max |Δneg-EFE| = 1.78e-07; max |Δq(π)| = 5.17e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Capture failures and successes”) and observation `o0` (“Repeated failure and stagnation”), the predicted next state is `p1 = (0.3251, 0.5953, 0.0796)`, the unnormalized update is `(0.2536, 0.0952, 0.0048)`, and the posterior is `q1 = (0.7171, 0.2694, 0.0135)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7171, 0.2694, 0.0135)`, with maximum absolute error 6.88e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The controller never sees harness maturity directly: workflow outcomes are noisy, a manual fix can mimic an eval-gated gain, and eval-gated improvements can resemble compounding gains, so beliefs over fixed-logic, eval-gated, and compounding stages must be updated from workflow results before choosing execution, capture, or adoption.

### Epistemic value

Capture is the information-best action when fixed logic is believed (pure s0 IG 0.226 vs 0.158 adoption and 0.148 execution), because it separates stagnation from real eval-gated learning. Over the simplex adoption is the most frequent IG-maximal action (143 of 231 points; execution 82; capture 6), and at pure s2 adoption carries the most raw IG (0.227 vs 0.188 capture and 0.158 execution), though execution is chosen there on EU (0.589 vs 0.515 capture).

### Pragmatic value

C = (-1.35, 0.12, 1.18) places compounding improvement above eval-gated improvement and repeated failure at the bottom. Pure-state EU identifies capture in s0 (-0.159 vs -0.736 execution and -0.760 adoption), eval-gated adoption in s1 (0.489 vs 0.301 capture and 0.241 execution), and execution in s2 (0.589 vs 0.515 capture and 0.392 adoption). Seed-0 preference gain is +0.982.

### Policy reading

Intended behavior is capture-first from fixed logic, eval-gated adoption from a live eval harness, and execution once compounding is believed; regression risk in B keeps adoption from being selected blindly at maturity. All three actions are EFE-optimal on non-empty belief regions (grid counts u0=30, u1=140, u2=61 of 231; pure-state posterior probabilities 1.000 for capture at s0, 0.915 for adoption at s1, 0.660 for execution at s2 versus 0.273 capture). The observed seed-0 rollout of 20 steps took execute 11 times, capture 5 times, and adopt 4 times along [1,1,2,0,0,1,1,2,0,0,1,2,0,0,0,0,0,2,0,0]; capture and adoption appear where the belief leaves maturity, so the trajectory is belief-driven rather than mechanical alternation.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 20 steps |
| Action counts (seed 0) | u0 Execute workflow with current harness = 11; u1 Capture failures and successes = 5; u2 Eval-gate and adopt a change = 4 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.908 |
| Max single-action share | 0.550 |
| Preference gain | +0.982 |
| Mean chosen expected utility (EU) | 0.372 |
| Mean chosen information gain (IG) | 0.214 |
| Mean chosen neg-EFE | 0.586 |
| Policy entropy (normalized mean) | 0.673 |
| Belief entropy, initial → final | 0.232 → 0.419 (reduction -0.187) |
| EFE recomputation max abs error | 1.78e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.550 ≤ 0.8); preference-gain check met (PG +0.982 > 0); EFE-consistency check met (max |Δneg-EFE| 1.78e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.550 (met) |
| Normalized action entropy | 0.000 | 0.908 |
| Preference gain (raw nats) | +1.794 | +0.982 |
| Mean chosen EU (raw nats) | 1.202 | 0.372 |
| Mean chosen IG | 0.174 | 0.214 |

Per-model analysis: [`evidence/active_inference/M06.json`](../../evidence/active_inference/M06.json). Recomputed from `evidence/models/M06/extracted.json`, `evidence/models/M06/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.750–0.991 (mean 0.912); preference gain +0.843–+1.402 (mean +1.011); max action share 0.400–0.600 (mean 0.490).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 11 / 5 / 4 | 3 | 0.908 | +0.982 | 0.550 | met |
| 1 | 8 / 6 / 6 | 3 | 0.991 | +0.876 | 0.400 | met |
| 2 | 9 / 4 / 7 | 3 | 0.955 | +0.949 | 0.450 | met |
| 3 | 7 / 4 / 9 | 3 | 0.955 | +0.843 | 0.450 | met |
| 4 | 12 / 1 / 7 | 3 | 0.750 | +1.402 | 0.600 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Execute workflow with current harness | u1 — Capture failures and successes | u2 — Eval-gate and adopt a change |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 36 (15.6%) | 137 (59.3%) | 58 (25.1%) |
| Best-IG grid points | 82 | 6 | 143 |
| Observed seed-0 action counts | 11 | 5 | 4 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.862); grid-optimal actions: u0 (Execute workflow with current harness), u1 (Capture failures and successes), u2 (Eval-gate and adopt a change); observed seed-0 actions: u0 (Execute workflow with current harness), u1 (Capture failures and successes), u2 (Eval-gate and adopt a change); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.408 | 0.388 | -0.020 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.728 | 0.681 | -0.047 |
| Preference range `max C - min C` (raw nats) | 4.400 | 2.530 | -1.870 |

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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** AI application team or harness controller choosing how to handle the next workflow execution and its improvement feedback.
- **Preference (`C`):** C = (-1.35, 0.12, 1.18) favors a compounding self-improving application: o2 (compounding improvement) is preferred to o1 (eval-gated improvement), which is preferred to o0 (repeated failure and stagnation).
- **Dynamics (`B`):** B makes plain execution lock in fixed logic from s0 (s0 0.84; s1 0.12, s2 0.06) while harvesting a compounding harness at s2 (s2 0.72; s1 0.22, s0 0.06). Capturing failures and successes moves a fixed-logic application into eval-gated learning (s1 0.60 from s0; s0 0.34, s2 0.06), strengthens an eval harness (s1 0.56, s2 0.34, s0 0.10 from s1), and supports compounding at s2 (s2 0.64, s1 0.28, s0 0.08). Eval-gated adoption stalls without evals (s0 0.82 from s0), converts a learning harness into compounding improvement (s2 0.60 from s1; s1 0.32, s0 0.08), and at s2 carries regression risk when changes are adopted without fresh evidence (s1 0.36, s0 0.12, s2 0.52).
- **Prior (`D`):** D = (0.72, 0.20, 0.08) starts mostly in the fixed-logic application state because today most AI applications rely on prompts, skill files, and fixed logic, with residual uncertainty about informal learning so observation can still redirect the policy.
- **Key tradeoff:** Spending effort capturing failures and successes as regression tests, new evals, and reusable methods and eval-gating each change, versus simply executing the workflow with the current harness; improvement compounds only when capture and eval-gated adoption precede execution at maturity.
- **Horizon:** 20 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Fixed-logic application | Application runs on prompts, skill files, and fixed workflow logic; mistakes repeat and improvements depend on manual updates. |
| 1 | Eval-gated learning harness | Outcomes are captured as regression tests, new evals, and reusable methods, and candidate changes are tested against a live eval set before adoption. |
| 2 | Compounding system of intelligence | The harness reliably improves accuracy, speed, and cost per task over time, making more work feasible to automate and expanding its market. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Repeated failure and stagnation | The same mistakes recur, manual intervention is needed, and reliability or cost per task is not improving. |
| 1 | Eval-gated improvement | New regression tests, evals, and reusable methods are adopted after passing the live eval set, yielding measurable but not yet compounding gains. |
| 2 | Compounding improvement | Accuracy rises and cost per task falls over time, so additional work becomes feasible to automate and the served market expands. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Execute workflow with current harness | Complete the workflow using the current harness (prompts, tools, reusable methods) without changing it; in a compounding harness this maintains reliable, low-cost execution. |
| 1 | Capture failures and successes | Convert failures into regression tests and new evals, and turn successes into reusable methods. |
| 2 | Eval-gate and adopt a change | Test a proposed harness change against the live eval set and adopt it only if it passes. |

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
- It assumes the live eval set faithfully represents production quality; eval overfitting, gaming, and distribution shift are not modeled.
- Accuracy, speed, and cost are combined into one preferred observation class rather than tracked as separate outcomes; matrix entries and the 20-step horizon are illustrative priors, not fitted telemetry.
- This v3 remediation makes execution, feedback capture, and eval-gated adoption state-contingent and verified across seeds 0-4 (all pass the recorded criteria; seed-0 action counts u0=11, u1=5, u2=4), but noisy outcomes can leave belief entropy high or rising on individual seeds and the action mix varies by seed.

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
