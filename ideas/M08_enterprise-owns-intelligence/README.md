<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M08 — In 2027, enterprises will take back ownership of their intelligence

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

**Model 8 (M08) — Sovereign Enterprise Reward Model.** Six-panel evidence figure for the Big Idea “In 2027, enterprises will take back ownership of their intelligence” (Angela Strange, James da Costa; The Company That Learns), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M08/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Generic and moat-exposed; s1 = Data and rubrics AI-ready, reward model calibrating; s2 = Sovereign specialized intelligence; o0 = Data and rubric gap; o1 = Specialization gains emerging; o2 = Defensible performance; u0 = Make data and rubrics AI-ready; u1 = Train proprietary reward model; u2 = Deploy and refine in production. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M08.png) · [vector PDF](../../manuscript/figures/models_pdf/M08.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M08/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M08/simulation.json`. Numbers (M08.1)–(M08.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M08

These equations instantiate the shared family definitions for **M08: Sovereign Enterprise Reward Model** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Generic and moat-exposed`; `s_1 = Data and rubrics AI-ready, reward model calibrating`; `s_2 = Sovereign specialized intelligence`; `o_0 = Data and rubric gap`; `o_1 = Specialization gains emerging`; `o_2 = Defensible performance`; `u_0 = Make data and rubrics AI-ready`; `u_1 = Train proprietary reward model`; `u_2 = Deploy and refine in production`

**M08.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Make data and rubrics AI-ready`, `Train proprietary reward model`, and `Deploy and refine in production`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.911591, 0.0792403, 0.0091683)
\qquad \text{(M08.1)}
$$

**M08.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.64, 0.22, 0.14)
\qquad \text{(M08.2)}
$$

**M08.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.4, -0.3, 2.5)
\qquad \text{(M08.3)}
$$

**M08.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M08.4)}
$$

**M08.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.36, 0.36, 0.28)
\qquad \text{(M08.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Data and rubric gap” (index 0, C = -2.400); the prior is `D = (0.6400, 0.2200, 0.1400)` and the posterior after that observation is `q0 = (0.9116, 0.0792, 0.0092)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -1.111. Values are copied from [`evidence/worked_examples/M08.json`](../../evidence/worked_examples/M08.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Make data and rubrics AI-ready** (selected) | (0.235, 0.646, 0.118) | (0.352, 0.446, 0.202) | -0.473 | +0.291 | -0.182 | 0.360 | 0.9988 | yes (max \|Δ\| = 4.77e-08) |
| u1 — Train proprietary reward model | (0.522, 0.362, 0.116) | (0.538, 0.295, 0.166) | -0.966 | +0.361 | -0.605 | 0.360 | 0.0011 | yes (max \|Δ\| = 6.80e-08) |
| u2 — Deploy and refine in production | (0.616, 0.292, 0.092) | (0.604, 0.257, 0.139) | -1.179 | +0.331 | -0.848 | 0.280 | 1.81e-05 | yes (max \|Δ\| = 2.51e-07) |

Highest policy probability at t = 0: u0 — Make data and rubrics AI-ready, `q(π=u0) = 0.9988`, with EU = -0.473, IG = +0.291, and neg-EFE = -0.182 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Make data and rubrics AI-ready (matches highest-probability action: yes). Max |Δneg-EFE| = 2.51e-07; max |Δq(π)| = 4.36e-09 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Make data and rubrics AI-ready”) and observation `o0` (“Data and rubric gap”), the predicted next state is `p1 = (0.2354, 0.6463, 0.1182)`, the unnormalized update is `(0.2048, 0.1422, 0.0047)`, and the posterior is `q1 = (0.5823, 0.4043, 0.0134)`. PyMDP's committed `simulation.beliefs[1]` is `(0.5823, 0.4043, 0.0134)`, with maximum absolute error 5.39e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The enterprise AI lead must infer whether the company is still generic and moat-exposed (s[0]), has proprietary data and rubrics AI-ready with a reward model in calibration (s[1]), or has achieved sovereign specialized intelligence (s[2]), observing only noisy signals: a data and rubric gap (o[0]), specialization gains emerging (o[1]), or defensible performance (o[2]). Evaluation on the firm's own tasks is uncertain, so the true state of defensibility cannot be read directly.

### Epistemic value

All three levers generate evidence about the next state, and in these matrices deployment and refinement u[2] has the widest predicted-state spread and is information-gain-maximal on most of the simplex (174 of 231 grid beliefs; mean IG 0.424 vs 0.373 for data preparation u[0] and 0.418 for training u[1]). Data preparation u[0] has the lowest mean IG and is chosen from s[0] for pragmatic reasons, not because it is the most informative evaluation; training u[1] carries intermediate IG (0.37 at s[1]) with the highest EU there.

### Pragmatic value

C = (-2.4, -0.3, 2.5) prefers defensible performance o[2] to emerging gains o[1] and a data and rubric gap o[0]. Making data and rubrics AI-ready u[0] has the highest expected utility from generic s[0] (-0.52 vs -1.11 for training and -1.33 for deployment), training u[1] from calibration s[1] (+0.59 vs +0.34 for deployment), and production deployment u[2] from sovereign s[2] (+0.40), while premature deployment wastes effort from s[0] and s[1].

### Policy reading

Design intent: at prior D the policy puts about 0.92 probability on making data and rubrics AI-ready u[0], shifts to training u[1] once s[1] is credible, and shifts to production deployment u[2] once s[2] is credible, with drift out of s[2] (0.36 to s[1], 0.18 to s[0]) and out of s[1] (0.18 to s[0]) returning stale builds to earlier stages. Observed seed-0 rollout: the trace opens with u[0], exercises all three actions (counts [5,2,5], maximum share 0.42), and alternates as observations move belief between stages. Across seeds 0-4 every rollout passes the criteria with maximum share between 0.42 and 0.58; actions follow the sharp policy argmax, so switching tracks inferred state rather than an action-sampling schedule.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Make data and rubrics AI-ready = 5; u1 Train proprietary reward model = 2; u2 Deploy and refine in production = 5 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.936 |
| Max single-action share | 0.417 |
| Preference gain | +1.103 |
| Mean chosen expected utility (EU) | 0.085 |
| Mean chosen information gain (IG) | 0.372 |
| Mean chosen neg-EFE | 0.457 |
| Policy entropy (normalized mean) | 0.372 |
| Belief entropy, initial → final | 0.299 → 0.387 (reduction -0.088) |
| EFE recomputation max abs error | 2.51e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.417 ≤ 0.8); preference-gain check met (PG +1.103 > 0); EFE-consistency check met (max |Δneg-EFE| 2.51e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.417 (met) |
| Normalized action entropy | 0.000 | 0.936 |
| Preference gain (raw nats) | +1.012 | +1.103 |
| Mean chosen EU (raw nats) | 1.050 | 0.085 |
| Mean chosen IG | 0.219 | 0.372 |

Per-model analysis: [`evidence/active_inference/M08.json`](../../evidence/active_inference/M08.json). Recomputed from `evidence/models/M08/extracted.json`, `evidence/models/M08/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.808–0.981 (mean 0.904); preference gain +0.578–+2.269 (mean +1.184); max action share 0.417–0.583 (mean 0.500).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 5 / 2 / 5 | 3 | 0.936 | +1.103 | 0.417 | met |
| 1 | 2 / 7 / 3 | 3 | 0.873 | +1.161 | 0.583 | met |
| 2 | 4 / 6 / 2 | 3 | 0.921 | +0.578 | 0.500 | met |
| 3 | 4 / 5 / 3 | 3 | 0.981 | +0.811 | 0.417 | met |
| 4 | 1 / 4 / 7 | 3 | 0.808 | +2.269 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Make data and rubrics AI-ready | u1 — Train proprietary reward model | u2 — Deploy and refine in production |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 79 (34.2%) | 94 (40.7%) | 58 (25.1%) |
| Best-IG grid points | 18 | 39 | 174 |
| Observed seed-0 action counts | 5 | 2 | 5 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.983); grid-optimal actions: u0 (Make data and rubrics AI-ready), u1 (Train proprietary reward model), u2 (Deploy and refine in production); observed seed-0 actions: u0 (Make data and rubrics AI-ready), u1 (Train proprietary reward model), u2 (Deploy and refine in production); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.211 | 0.225 | +0.014 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.739 | 0.507 | -0.232 |
| Preference range `max C - min C` (raw nats) | 4.800 | 4.900 | +0.100 |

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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An enterprise AI lead, working with a vertical AI partner, deciding how to make proprietary data and employee judgment AI-ready, train a proprietary reward model, and deploy specialized intelligence on the company's workflows.
- **Preference (`C`):** C = (-2.4, -0.3, 2.5) favors defensible specialized performance: o[2] (defensible performance) is most preferred, o[1] (specialization gains emerging) is intermediate, and o[0] (data and rubric gap) is least preferred.
- **Dynamics (`B`):** Making data and rubrics AI-ready u[0] is the strongest path from generic s[0] into calibration s[1] (0.66 from s[0]), keeps calibration supplied from s[1] (0.52 stays s[1]) and can refresh toward s[2] (0.30), while leaving residual drift out of s[2] (0.38 to s[1], 0.26 to s[0]). Training the reward model u[1] is weak without AI-ready data from s[0] (0.56 stays s[0]), is the strongest calibration-to-sovereignty path from s[1] to s[2] (0.50), and disturbs s[2] (0.42 to s[1]). Deploying and refining in production u[2] is premature from s[0] (0.66 stays s[0]), gives partial progress from s[1] (0.42 to s[2], 0.42 stays s[1]), and is strongest at maintaining sovereign s[2] (0.46) while data and rubric staleness drift it back.
- **Prior (`D`):** D = (0.64, 0.22, 0.14) starts heavily on the generic and moat-exposed state s[0], reflecting the premise that enterprises have abundant intelligence available yet still struggle because agents lack key data and well-defined success rubrics, while leaving uncertainty over calibration and sovereignty.
- **Key tradeoff:** Investing first in AI-ready proprietary data and employee-defined rubrics versus training a reward model and then deploying and refining specialized intelligence on real workflows, where each stage pays off only after the previous one and stale data or rubrics force returns.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Generic and moat-exposed | Proprietary data is not AI-ready, success rubrics are undefined, and generic models perform poorly where the work matters while the data advantage leaks or sits unused. |
| 1 | Data and rubrics AI-ready, reward model calibrating | Past decisions have been turned into training tasks, employees have defined success rubrics, and the proprietary reward model is being trained and tested on the company's own book of business. |
| 2 | Sovereign specialized intelligence | A proprietary model is deployed on company workflows with the data moat protected, lower inference cost, and measured gains on real tasks. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Data and rubric gap | Agents lack access to key data or a well-defined success rubric, and generic models miss the company's quality bar. |
| 1 | Specialization gains emerging | Internal evaluation on the company's own tasks shows the proprietary model improving against expert-defined rubrics. |
| 2 | Defensible performance | The specialized model delivers better accuracy, reliability, speed, and cost per completed task on the company's book of business while keeping the data advantage. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Make data and rubrics AI-ready | Turn decades of proprietary decisions into training tasks and have employees define success rubrics, often with a vertical AI partner, so the data is ready for a proprietary model. |
| 1 | Train proprietary reward model | Train or tune an open-weight specialized reward model on the AI-ready data and rubrics, testing it against the company's own tasks. |
| 2 | Deploy and refine in production | Put the specialized model to work on company workflows and measure performance and cost on real tasks while keeping feedback in-house. |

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

- This is a coarse 3x3x3 illustrative categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of the thesis.
- The essay names insurance, legal, compliance, and payments as illustrative verticals; the model abstracts away industry differences and folds make-versus-partner into the data-preparation and training actions.
- In this v3 remediation, A, B, C, D, and E are hand-set illustrative priors designed around the essay's claims about data moats, rubrics, and specialization, not fitted to any enterprise dataset or benchmark; sharing data with a lab is treated as a thesis risk rather than one of the three modeled levers.
- The recorded robustness checks cover seeds 0-4 at horizon 12 under a sharp gamma=16 horizon-1 policy; they do not establish stability under longer horizons, other policies, or real enterprise evaluation noise.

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
