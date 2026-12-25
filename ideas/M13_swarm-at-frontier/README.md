<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M13 — A swarm will be useful only at the frontier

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

**Model 13 (M13) — Frontier-Task Swarm Allocator.** Six-panel evidence figure for the Big Idea “A swarm will be useful only at the frontier” (Andrew Tretyakov; The Company That Learns), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M13/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Routine task; s1 = Near-frontier task; s2 = Frontier task; o0 = Clean single-agent success; o1 = Partial progress or small-team gain; o2 = Repeated single-agent failure; u0 = Single agent; u1 = Small coordinated swarm; u2 = Large coordinated swarm. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M13.png) · [vector PDF](../../manuscript/figures/models_pdf/M13.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M13/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M13/simulation.json`. Numbers (M13.1)–(M13.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M13

These equations instantiate the shared family definitions for **M13: Frontier-Task Swarm Allocator** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Routine task`; `s_1 = Near-frontier task`; `s_2 = Frontier task`; `o_0 = Clean single-agent success`; `o_1 = Partial progress or small-team gain`; `o_2 = Repeated single-agent failure`; `u_0 = Single agent`; `u_1 = Small coordinated swarm`; `u_2 = Large coordinated swarm`

**M13.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Single agent`, `Small coordinated swarm`, and `Large coordinated swarm`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.0174863, 0.0423497, 0.940164)
\qquad \text{(M13.1)}
$$

**M13.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.32, 0.31, 0.37)
\qquad \text{(M13.2)}
$$

**M13.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (1.9, 0.85, -1.55)
\qquad \text{(M13.3)}
$$

**M13.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M13.4)}
$$

**M13.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.36, 0.34, 0.3)
\qquad \text{(M13.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o2` — “Repeated single-agent failure” (index 2, C = -1.550); the prior is `D = (0.3200, 0.3100, 0.3700)` and the posterior after that observation is `q0 = (0.0175, 0.0423, 0.9402)` (`simulation.beliefs[0]`). Prior-predictive expected preference = 0.311. Values are copied from [`evidence/worked_examples/M13.json`](../../evidence/worked_examples/M13.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Single agent | (0.036, 0.098, 0.866) | (0.056, 0.133, 0.811) | -1.038 | +0.295 | -0.743 | 0.360 | 5.55e-19 | yes (max \|Δ\| = 1.02e-07) |
| u1 — Small coordinated swarm | (0.071, 0.808, 0.121) | (0.109, 0.736, 0.154) | +0.594 | +0.383 | +0.977 | 0.340 | 4.67e-07 | yes (max \|Δ\| = 1.34e-09) |
| **u2 — Large coordinated swarm** (selected) | (0.832, 0.131, 0.037) | (0.789, 0.153, 0.057) | +1.541 | +0.355 | +1.896 | 0.300 | 1.0000 | yes (max \|Δ\| = 8.79e-08) |

Highest policy probability at t = 0: u2 — Large coordinated swarm, `q(π=u2) = 1.0000`, with EU = +1.541, IG = +0.355, and neg-EFE = +1.896 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Large coordinated swarm (matches highest-probability action: yes). Max |Δneg-EFE| = 1.02e-07; max |Δq(π)| = 9.88e-09 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Large coordinated swarm”) and observation `o0` (“Clean single-agent success”), the predicted next state is `p1 = (0.8321, 0.1311, 0.0368)`, the unnormalized update is `(0.7822, 0.0066, 0.0007)`, and the posterior is `q1 = (0.9908, 0.0083, 0.0009)`. PyMDP's committed `simulation.beliefs[1]` is `(0.9908, 0.0083, 0.0009)`, with maximum absolute error 2.02e-09 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

An engineering lead assigning agents to a task cannot read the task's frontier position directly off the work order. Progress signals are noisy: clean single-agent success points toward routine work, partial progress toward near-frontier work, and repeated single-agent failure toward the frontier, but one readout never settles the position and the prior mixes all three.

### Epistemic value

Information gain is not why the small team is tried first. On the 231-point belief grid the large swarm is IG-maximal at 192 points (grid mean 0.695, vs 0.628 for single agent and 0.612 for small swarm), because large-swarm outcomes scatter across all three progress readouts; at the broad prior D its IG is 0.781. The small swarm's IG edge is confined to corner beliefs (37 grid points; 0.579 at pure routine s0 and 0.322 at pure frontier s2), so its broad-prior selection is pragmatic.

### Pragmatic value

Clean resolution carries the top preference in C = (1.9, 0.85, -1.55). Before seeing progress, the small swarm gets the highest expected utility (0.844, against 0.466 for a large swarm and 0.293 for a single agent) because it fits near-frontier work without over-provisioning, and it takes 0.98 of the prior policy mass. Once the belief is pure, the single agent owns routine s0 and the large swarm owns frontier s2.

### Policy reading

The designed behavior right-sizes the team as progress readouts arrive: small swarm while the position is uncertain, single agent when routine work is indicated, large swarm when failures mark frontier work. On seed 0 the realized allocation sequence is 2-0-1-0-0-0-0-1-2-0-0-1, giving u0=7, u1=3, u2=2 with mean chosen EU 1.344 and IG 0.506; all three team sizes appear. The policy posterior is nearly deterministic (normalized policy entropy 0.008), so the switching reflects readout-driven belief changes rather than action-sampling noise; a fixed team size ignoring progress signals would be the diagnostic failure.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Single agent = 7; u1 Small coordinated swarm = 3; u2 Large coordinated swarm = 2 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.873 |
| Max single-action share | 0.583 |
| Preference gain | +0.751 |
| Mean chosen expected utility (EU) | 1.344 |
| Mean chosen information gain (IG) | 0.506 |
| Mean chosen neg-EFE | 1.850 |
| Policy entropy (normalized mean) | 0.008 |
| Belief entropy, initial → final | 0.239 → 0.265 (reduction -0.026) |
| EFE recomputation max abs error | 1.87e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.751 > 0); EFE-consistency check met (max |Δneg-EFE| 1.87e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.750 (met) | 0.583 (met) |
| Normalized action entropy | 0.512 | 0.873 |
| Preference gain (raw nats) | +0.759 | +0.751 |
| Mean chosen EU (raw nats) | 1.400 | 1.344 |
| Mean chosen IG | 0.219 | 0.506 |

Per-model analysis: [`evidence/active_inference/M13.json`](../../evidence/active_inference/M13.json). Recomputed from `evidence/models/M13/extracted.json`, `evidence/models/M13/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.600); normalized action entropy 0.512–0.946 (mean 0.774); preference gain +0.201–+1.326 (mean +0.779); max action share 0.500–0.750 (mean 0.583).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 7 / 3 / 2 | 3 | 0.873 | +0.751 | 0.583 | met |
| 1 | 6 / 4 / 2 | 3 | 0.921 | +0.664 | 0.500 | met |
| 2 | 9 / 3 / 0 | 2 | 0.512 | +1.326 | 0.750 | met |
| 3 | 7 / 5 / 0 | 2 | 0.618 | +0.951 | 0.583 | met |
| 4 | 3 / 6 / 3 | 3 | 0.946 | +0.201 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Single agent | u1 — Small coordinated swarm | u2 — Large coordinated swarm |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 45 (19.5%) | 120 (51.9%) | 66 (28.6%) |
| Best-IG grid points | 2 | 37 | 192 |
| Observed seed-0 action counts | 7 | 3 | 2 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.926); grid-optimal actions: u0 (Single agent), u1 (Small coordinated swarm), u2 (Large coordinated swarm); observed seed-0 actions: u0 (Single agent), u1 (Small coordinated swarm), u2 (Large coordinated swarm); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.200 | 0.218 | +0.018 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.816 | 0.839 | +0.023 |
| Preference range `max C - min C` (raw nats) | 3.800 | 3.450 | -0.350 |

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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An engineering lead or orchestrator deciding how many agents to assign to a task.
- **Preference (`C`):** C = (1.9, 0.85, -1.55) favors efficient task resolution: o0 (clean single-agent success) is most preferred, o1 (partial progress or small-team gain) next, and o2 (repeated single-agent failure) least preferred.
- **Dynamics (`B`):** B is right-sized with over-provisioning churn. u0 single agent keeps routine work routine (next s0 0.67 from s0) but stalls near-frontier work (s1 0.86) and frontier work (s2 0.92). u1 small swarm cracks near-frontier s1 to s0 (0.66), makes partial progress from s2 to s1 (0.84), and adds coordination churn from routine s0 (next s1 0.62). u2 large swarm cracks frontier s2 to s0 (0.88) and some s1 (0.11), but over-provisions routine s0 (next s2 0.60) and near-frontier s1 (next s2 0.40).
- **Prior (`D`):** D = (0.32, 0.31, 0.37) puts the largest single share on frontier work because the allocator is invoked when a swarm deployment is under consideration, while routine and near-frontier mass keep the task position genuinely uncertain.
- **Key tradeoff:** Paying swarm coordination cost and latency to crack tasks a single agent cannot finish versus defaulting to a single agent and leaving frontier problems unsolved, or over-provisioning swarms on routine work; the right allocation depends on the inferred position, not on a fixed preference for larger teams.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Routine task | Task is within reliable single-agent capability, so a swarm would add coordination overhead without a quality gain. |
| 1 | Near-frontier task | Task is at the edge of single-agent ability, where a small coordinated team reduces failed attempts. |
| 2 | Frontier task | Task is beyond single-agent reach, such as a formal proof or open research question, and needs a large coordinated swarm. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Clean single-agent success | A single-agent attempt solves the task cleanly and efficiently, indicating a routine task. |
| 1 | Partial progress or small-team gain | A single agent stalls while partial progress or a small coordinated team makes measurable headway. |
| 2 | Repeated single-agent failure | Single-agent attempts stall repeatedly, the signature of a frontier task. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Single agent | Assign one agent to the task for the lowest coordination cost and latency. |
| 1 | Small coordinated swarm | Assign a small team of coordinating agents to a near-frontier task. |
| 2 | Large coordinated swarm | Assign a large swarm with shared coordination to a frontier task. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `task_difficulty_signal` | `state` | Observed evidence of how far a task exceeds current single-agent capability, mapped to observations o0, o1, and o2. |
| `model_generation_capability` | `capability` | Upstream readout of the current model generation's capability, which shifts the task frontier and the just-right swarm size. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `swarm_size_allocation` | `coordination` | The chosen allocation (single agent, small swarm, or large swarm) that downstream orchestration and cost models can treat as an observation. |
| `frontier_task_flag` | `option` | Signal that a task has been classified as frontier work warranting coordinated multi-agent effort. |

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

- Coarse 3x3x3 illustrative POMDP of the essay's frontier-allocation logic, not an empirical forecast of agent economics; the v3 matrices pass the recorded behavioral, preference-gain, and EFE-consistency checks on seeds 0-4.
- Swarm size, coordination protocol, model generation, and dollar or latency cost collapse into three actions and fixed transitions; wrong-sized allocations become churn or stalls rather than explicit cost terms.
- Transition and observation probabilities are hand-set qualitative priors, not fitted to the SQL-library benchmark or agent-count anecdotes; D deliberately weights frontier highest (0.37) to represent an allocator choosing among swarm candidates, an illustrative modeling choice rather than a base rate over all tasks.
- Epistemic statements describe the 231-point belief grid for these matrices only; large swarm being IG-maximal on most points is a property of this model, not a general theorem about swarms.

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
