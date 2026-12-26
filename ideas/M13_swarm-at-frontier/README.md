<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M13 — A swarm will be useful only at the frontier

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
| Code | `M13` |
| Number | 13 |
| GNN model name | Frontier-Task Swarm Allocator |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | The Company That Learns |
| Title | A swarm will be useful only at the frontier |
| Contributors | Andrew Tretyakov |
| Contributor team | Frontier |
| Source heading | Andrew Tretyakov, Frontier: A swarm will be useful only at the frontier |
| Source | [source anchor](https://www.a16z.news/i/229501557/andrew-tretyakov-frontier-a-swarm-will-be-useful-only-at-the-frontier) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 13 (M13) — Frontier-Task Swarm Allocator: six-panel evidence figure](../../manuscript/figures/models/M13.png)

**Model 13 (M13) — Frontier-Task Swarm Allocator.** Six-panel evidence figure for the Big Idea “A swarm will be useful only at the frontier” (Andrew Tretyakov; The Company That Learns), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M13/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_difficulty(3: routine/near_frontier/frontier) × s_coordination(2: ad_hoc/shared_substrate); o0–o5 = joint observations over o_progress(3: clean_success/partial_progress/repeated_failure) × o_overhead(2: low_churn/high_churn); u0 = Single agent; u1 = Small swarm; u2 = Large swarm. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M13.png) · [vector PDF](../../manuscript/figures/models_pdf/M13.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M13/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M13/simulation.json`. Numbers (M13.1)–(M13.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M13

These equations instantiate the shared family definitions for **M13: Frontier-Task Swarm Allocator** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_difficulty (Task frontier position, 3 levels)`; `s_coordination (Coordination substrate, 2 levels)`; `o_progress (Task progress signal, 3 levels)`; `o_overhead (Coordination churn signal, 2 levels)`; `u_0 = Single agent`; `u_1 = Small swarm`; `u_2 = Large swarm`

**M13.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Single agent`, `Small swarm`, and `Large swarm`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.0251148, 0.00396875, 0.178594, 0.0409278, 0.564628, 0.186767)
\qquad \text{(M13.1)}
$$

**M13.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.072, 0.028, 0.1152, 0.0448, 0.5328, 0.2072)
\qquad \text{(M13.2)}
$$

**M13.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (1.6, 2.6, 0.25, 1.25, -2.15, -1.15)
\qquad \text{(M13.3)}
$$

**M13.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M13.4)}
$$

**M13.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.28, 0.32, 0.4)
\qquad \text{(M13.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o3` — “partial_progress × high_churn” (index 3, C = +1.250); the prior is `D = (0.0720, 0.0280, 0.1152, 0.0448, 0.5328, 0.2072)` and the posterior after that observation is `q0 = (0.0251, 0.0040, 0.1786, 0.0409, 0.5646, 0.1868)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.224. Values are copied from [`evidence/worked_examples/M13.json`](../../evidence/worked_examples/M13.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Single agent | (0.074, 0.015, 0.229, 0.047, 0.524, 0.111) | (0.093, 0.066, 0.170, 0.195, 0.189, 0.287) | -0.131 | +0.194 | +0.063 | 0.280 | 1.02e-06 | yes (max \|Δ\| = 1.31e-07) |
| u1 — Small swarm | (0.128, 0.117, 0.286, 0.272, 0.101, 0.096) | (0.227, 0.100, 0.249, 0.171, 0.133, 0.120) | +0.475 | +0.222 | +0.697 | 0.320 | 0.0299 | yes (max \|Δ\| = 4.73e-08) |
| **u2 — Large swarm** (selected) | (0.228, 0.212, 0.179, 0.163, 0.117, 0.101) | (0.309, 0.114, 0.207, 0.136, 0.121, 0.112) | +0.623 | +0.278 | +0.901 | 0.400 | 0.9701 | yes (max \|Δ\| = 2.94e-08) |

Highest policy probability at t = 0: u2 — Large swarm, `q(π=u2) = 0.9701`, with EU = +0.623, IG = +0.278, and neg-EFE = +0.901 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Large swarm (matches highest-probability action: yes). Max |Δneg-EFE| = 1.31e-07; max |Δq(π)| = 4.73e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Large swarm”) and observation `o0` (“clean_success × low_churn”), the predicted next state is `p1 = (0.2281, 0.2119, 0.1793, 0.1628, 0.1168, 0.1011)`, the unnormalized update is `(0.1149, 0.1389, 0.0179, 0.0308, 0.0020, 0.0045)`, and the posterior is `q1 = (0.3720, 0.4494, 0.0580, 0.0996, 0.0064, 0.0147)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3720, 0.4494, 0.0580, 0.0996, 0.0064, 0.0147)`, with maximum absolute error 5.58e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The allocator must infer the joint state of s_difficulty (routine, near_frontier, frontier) and s_coordination (ad_hoc, shared_substrate) from o_progress (clean_success, partial_progress, repeated_failure) and o_overhead (low_churn, high_churn). Clean success can occur by luck near the frontier, partial progress is noisy, and high churn can arise from routine ad hoc work or frontier over-provisioning.

### Epistemic value

Trying a team size and observing progress and churn separates routine, near-frontier, and frontier work and reveals whether shared coordination is active; exact modality information gain is recomputed from the factored matrices in evidence rather than assumed to favor one team size globally.

### Pragmatic value

C_progress = (2.1, 0.75, -1.65) and C_overhead = (-0.5, 0.5) reward clean low-churn resolution and penalize failure/churn. Single agent is pragmatic for routine work, small swarm for near-frontier work, and large swarm for coordinated frontier work; E = (0.28, 0.32, 0.40) tilts toward large swarms.

### Policy reading

The intended policy right-sizes the team as progress and churn readouts arrive: single agent for routine work, small swarm near the frontier, large swarm when failures mark frontier difficulty and coordination substrate supports it; over-provisioning routine work or leaving frontier tasks with a single agent are diagnostic failures. Exact seed traces and worked values are generated in evidence/worked_examples/M13.json and the manuscript table.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Single agent = 6; u1 Small swarm = 5; u2 Large swarm = 1 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.836 |
| Max single-action share | 0.500 |
| Preference gain | +0.995 |
| Mean chosen expected utility (EU) | 0.796 |
| Mean chosen information gain (IG) | 0.237 |
| Mean chosen neg-EFE | 1.033 |
| Policy entropy (normalized mean) | 0.271 |
| Belief entropy, initial → final | 0.664 → 0.527 (reduction +0.137) |
| EFE recomputation max abs error | 3.16e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +0.995 > 0); EFE-consistency check met (max |Δneg-EFE| 3.16e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.750 (met) | 0.500 (met) |
| Normalized action entropy | 0.512 | 0.836 |
| Preference gain (raw nats) | +0.759 | +0.995 |
| Mean chosen EU (raw nats) | 1.400 | 0.796 |
| Mean chosen IG | 0.219 | 0.237 |

Per-model analysis: [`evidence/active_inference/M13.json`](../../evidence/active_inference/M13.json). Recomputed from `evidence/models/M13/extracted.json`, `evidence/models/M13/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.618–0.836 (mean 0.751); preference gain +0.032–+1.924 (mean +0.950); max action share 0.500–0.750 (mean 0.583).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 6 / 5 / 1 | 3 | 0.836 | +0.995 | 0.500 | met |
| 1 | 5 / 6 / 1 | 3 | 0.836 | +0.603 | 0.500 | met |
| 2 | 7 / 4 / 1 | 3 | 0.808 | +1.924 | 0.583 | met |
| 3 | 5 / 7 / 0 | 2 | 0.618 | +1.195 | 0.583 | met |
| 4 | 2 / 9 / 1 | 3 | 0.657 | +0.032 | 0.750 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Single agent | u1 — Small swarm | u2 — Large swarm |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 8 (3.5%) | 191 (82.7%) | 32 (13.9%) |
| Best-IG grid points | 104 | 3 | 124 |
| Observed seed-0 action counts | 6 | 5 | 1 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.498); grid-optimal actions: u0 (Single agent), u1 (Small swarm), u2 (Large swarm); observed seed-0 actions: u0 (Single agent), u1 (Small swarm), u2 (Large swarm); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.200 | 0.209 | +0.010 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.816 | 0.620 | -0.195 |
| Preference range `max C - min C` (raw nats) | 3.800 | 4.750 | +0.950 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Teams of coordinating agents are worth their coordination cost only on tasks at the frontier of current model capability; as models improve, the just-right number of agents for any task falls, eventually to one, so swarms migrate to the hardest open problems.

### Request or prediction

Predicts that in 2027 the just-right number of agents for a given task will fall with each model generation and that swarms will move to problems current models find hardest, such as formal proofs and open research questions, while advising a single agent for most tasks today.

### Source excerpt

> They’ll move to the problems the current model finds hardest, like formal proofs and open research questions. A swarm will always be most useful at the frontier.

Source: [Andrew Tretyakov, Frontier: A swarm will be useful only at the frontier](https://www.a16z.news/i/229501557/andrew-tretyakov-frontier-a-swarm-will-be-useful-only-at-the-frontier) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. A single capable agent often beats a multi-agent swarm on quality, cost, and latency per task because coordination adds overhead.
2. Better models waste fewer attempts, so work that previously needed many agents fits into fewer hands, lowering the just-right swarm size each generation.
3. More capable models can also coordinate larger swarms, letting swarms attack harder problems such as formal proofs and open research questions.
4. As routine tasks fall within single-agent reach, swarms are pushed to the frontier where the current model struggles most.

### Bottleneck

Coordination overhead and per-task cost and latency of multi-agent teams versus the capability ceiling of a single agent; swarms only pay off when a task is hard enough that one agent cannot do it.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** An engineering lead or orchestrator deciding among a single agent, small coordinated swarm, and large coordinated swarm based on noisy evidence of task difficulty and coordination substrate.
- **Preference (`C`, modality log-preferences):** C_progress = (2.1, 0.75, -1.65) prefers clean_success over partial_progress over repeated_failure, and C_overhead = (-0.5, 0.5) prefers low_churn over high_churn; composed C sums both modality vectors.
- **Dynamics (`B`, factor transitions):** B_difficulty (3 action slices of 3x3) and B_coordination (3 slices of 2x2) encode right-sizing and over-provisioning side effects. Single agent u[0] solves routine (0.68) but stalls near-frontier (near 0.68) and frontier (0.80) and lets shared substrate decay (shared->shared 0.28); small swarm u[1] cracks near-frontier (routine 0.72) and makes partial progress on frontier (near 0.66) while supporting coordination (shared->shared 0.70); large swarm u[2] cracks frontier into routine/near (0.54/0.34) and strengthens shared substrate (shared->shared 0.86) but over-provisions routine work into frontier churn (routine->frontier 0.62).
- **Prior (`D`, factor priors):** D_difficulty = (0.10, 0.16, 0.74) weights frontier work heavily because the allocator is invoked when swarm deployment is under consideration, while D_coordination = (0.72, 0.28) starts mostly ad hoc; the joint prior is their product.
- **Habit (`E`, action prior):** E = (0.28, 0.32, 0.40) over Single agent, Small swarm, and Large swarm tilts toward the ambitious large swarm.
- **Key tradeoff:** Swarm coordination costs and churn pay off only when task difficulty and shared coordination make larger teams useful; a single agent avoids overhead but stalls at the frontier, while a large swarm cracks frontier work yet over-provisions routine tasks into churn.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_difficulty` | Task frontier position | 3 | routine / near_frontier / frontier | Whether the task is within reliable single-agent capability, at the edge of single-agent ability, or beyond single-agent reach (or pushed into churn by over-provisioning). |
| 1 | `s_coordination` | Coordination substrate | 2 | ad_hoc / shared_substrate | Whether the team has only ad hoc communication or a shared coordination substrate/blackboard that lets agents coordinate artifacts. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_progress` | Task progress signal | 3 | clean_success / partial_progress / repeated_failure | Observed progress readout: clean single-agent success, partial progress or small-team gain, or repeated single-agent failure. |
| 1 | `o_overhead` | Coordination churn signal | 2 | low_churn / high_churn | Observed coordination overhead: low-churn focused work or high-churn duplicated messages, artifacts, and coordination load. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Frontier task benchmark | `threshold` | Tasks near or beyond current single-agent capability where coordination quality and parallel attempts matter most. | State factor s_difficulty near_frontier/frontier and C_progress stakes. |
| Right-sized agent count | `action_lever` | Choosing single agent, small swarm, or large swarm to match the inferred frontier position. | Actions u[0..2] and their slices in B_difficulty and B_coordination. |
| Over-provisioning churn | `failure_mode` | Assigning a large swarm to routine work creates coordination load and turns easy work into a frontier-like quagmire. | B_difficulty slice u[2] (routine->frontier 0.62) and o_overhead high_churn readouts. |
| Shared coordination substrate | `institution` | A common database or blackboard where agents record progress and coordinate without duplicating work. | State factor s_coordination=shared_substrate and its action-conditioned B_coordination transitions. |
| Coordination overhead meter | `observation_signal` | Observed churn, duplicate messages, or artifact coordination load that signals mismatch between team size and task. | Observation modality o_overhead (low_churn/high_churn). |
| Model-generation downshift | `state_mechanism` | Better models need fewer agents per task and lower the just-right swarm size over generations. | Encoded in D_difficulty frontier-heavy prior and B_difficulty convergence rates where single/small actions resolve tasks; horizon permits reallocation. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Single agent | Assign one agent for the lowest coordination cost and latency; reliable on routine work, stalls near-frontier work, and cannot finish frontier work. |
| 1 | Small swarm | Assign a small coordinated team; right-sizes near-frontier work, makes partial progress on frontier work, and adds mild churn on routine work. |
| 2 | Large swarm | Assign a large coordinated swarm with shared coordination; cracks frontier work when coordinated but over-provisions routine and near-frontier work into churn. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Andrew Tretyakov's thesis that a swarm is most useful only at the frontier: individual agents often beat swarms on quality, cost, and latency, illustrated by an essay benchmark where a single newer agent fixed 96 planted bugs in a 92,000-line SQL library and shipped three releases in about half the time of eight older agents. Swarms keep growing in ambition, and more capable models both waste fewer attempts and coordinate larger teams, so the just-right number of agents per task falls with each generation and swarms move to formal proofs and open research problems. The factored model adds a coordination-substrate factor because the essay notes agents built shared coordination databases; it abstracts model generation, task coupling, and explicit dollar/latency costs.

### Modeling choices

- Decision maker is an engineering lead or orchestrator choosing single agent, small coordinated swarm, or large coordinated swarm, because the essay's practical question is agent-count allocation.
- State factors separate s_difficulty (routine, near_frontier, frontier) from s_coordination (ad_hoc, shared_substrate), because swarm value depends both on task hardness and on whether agents share coordination infrastructure.
- Observation modalities separate o_progress (clean_success, partial_progress, repeated_failure) from o_overhead (low_churn, high_churn), because progress is confounded by over-provisioning churn.
- Three actions (Single agent, Small swarm, Large swarm) capture team-size allocation while leaving protocol and cost terms implicit.
- C_progress and C_overhead reward clean low-churn outcomes; D_difficulty is frontier-heavy because the allocator is invoked for swarm consideration; D_coordination starts ad hoc; E tilts toward large swarms; horizon 12 allows reallocation.
- The two-factor decomposition makes over-provisioning churn and shared-substrate decay explicit rather than folding everything into one difficulty stage; it remains a coarse sizing heuristic.

### Parameter rationale

- A_progress and A_overhead are authored illustrative priors, never fitted estimates: frontier failure is 0.55-0.66 and partial progress 0.29-0.37, while routine shared work shows clean success 0.78 but ad hoc routine still high churn 0.30.
- B_difficulty and B_coordination encode side effects: single agent solves routine (0.68) but stalls frontier (0.80) and decays shared substrate (0.28); small swarm cracks near-frontier (0.72) and keeps shared substrate 0.70; large swarm cracks frontier (0.54) but over-provisions routine into frontier churn 0.62 and best sustains shared substrate 0.86.
- C_progress = (2.1, 0.75, -1.65) and C_overhead = (-0.5, 0.5) are authored stakes reflecting clean-resolution value and churn costs, not measured economic utilities.
- D_difficulty = (0.10, 0.16, 0.74), D_coordination = (0.72, 0.28), and E = (0.28, 0.32, 0.40) are authored starting and habit priors, not calibrated benchmark base rates; all probabilities are qualitative illustrations.

### Empirical anchors

- Task quality, wall-clock latency, and cost per completed task by team size across model generations, including single-agent versus multi-agent comparisons.
- Share of swarm deployments on tasks where single-agent attempts stall or fail, and reduction in right-sized agent count per model generation.
- Coordination overhead measures such as messages, stored artifacts, merge conflicts, or duplicated attempts, especially when over-provisioned on routine work.
- Frontier task outcomes on formal proofs or open research problems, including partial-progress quality and shared-database coordination use.

### Rival explanations

- Swarms may help broadly through parallel sampling, self-consistency, or independent verification rather than only at the frontier.
- A single stronger model with longer context, better tools, or retrieval may dominate coordinated teams and move the frontier itself faster; model generation is not explicit.
- Benchmark anecdotes may reflect decomposition, contamination, or coordination quality rather than a general law; the model treats them as motivation, not validation.
- Organizational incentives and hype may drive swarm adoption regardless of task position; E represents this only as an action bias.

### Policy reading

For engineering managers, the factored model implies right-sizing teams to inferred task difficulty and coordination substrate, defaulting to a single agent for routine work, using a small swarm near the frontier, and reserving large coordinated swarms for frontier work with shared coordination while watching for over-provisioning churn. It also implies tracking how right-size falls as models improve rather than locking in a swarm architecture. These implications break down under tightly coupled tasks, latency dominance, or missing cost terms; the factored POMDP is a decision heuristic, not a scaling law.

### Revision conditions

- Controlled scaling studies across model generations showing whether right-sized agent count falls and swarms remain frontier-specific should revise D, E, and B_difficulty/B_coordination.
- Evidence that swarms outperform single agents on routine tasks through verification or parallel sampling would widen the payoff structure beyond frontier specialization.
- Explicit cost/latency accounting or a model-capability factor should be added if field data show allocation is driven by budget/generation rather than inferred task position.
- If coordination protocols reduce churn enough that over-provisioning no longer hurts, recalibrate the large-swarm slice of B_difficulty and B_coordination.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `task_difficulty_signal` | `state` | Observation of o_progress and o_overhead: task difficulty signals, progress readouts, and coordination churn from swarm runs mapped to factor/modality levels. |
| `model_generation_capability` | `capability` | Observation of current model-generation capability that shifts the task frontier and right-sized swarm size over time. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `swarm_size_allocation` | `coordination` | Chosen allocation among Single agent, Small swarm, and Large swarm that downstream orchestration and cost models can treat as an action observation. |
| `frontier_task_flag` | `option` | Observed progress and overhead signals indicating whether a task is frontier work warranting coordinated multi-agent effort. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Across successive model generations, the chosen agent count per task falls while task completion quality and cost or latency hold or improve, and multi-agent allocations concentrate on tasks single agents fail.
- **Failure signal:** Swarms are routinely assigned to tasks a single agent solves faster and cheaper, or single-agent allocations persist on frontier tasks that coordinated teams could complete.
- **Observable metrics:**
  - agents assigned per task over successive model generations
  - task completion quality by allocation size
  - cost and latency per completed task
  - share of swarm deployments on tasks where single-agent attempts fail

## Assumptions and limits

- This is an illustrative factored categorical POMDP with two state factors (3x2 joint states) and two observation modalities (3x2 joint observations); it is not an empirical forecast, not a 3x3x3 model, and not a test of the thesis.
- Factorized transitions assume task difficulty and coordination substrate evolve conditionally independently given action; real task coupling, model generation, and protocol quality are omitted or compressed.
- Swarm size, coordination protocol, model generation, and dollar or latency cost collapse into three actions and fixed transitions; wrong-sized allocations become churn/stalls rather than explicit cost terms.
- All A/B/C/D/E values are authored illustrative priors, not fitted benchmark distributions; recorded evidence covers generated rollouts and worked examples.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M13/extracted.json`](../../evidence/models/M13/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M13/simulation.json`](../../evidence/models/M13/simulation.json)
- Model evidence summary: [`evidence/models/M13/summary.json`](../../evidence/models/M13/summary.json)
- Active-inference analysis: [`evidence/active_inference/M13.json`](../../evidence/active_inference/M13.json)
- Worked two-step example: [`evidence/worked_examples/M13.json`](../../evidence/worked_examples/M13.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
