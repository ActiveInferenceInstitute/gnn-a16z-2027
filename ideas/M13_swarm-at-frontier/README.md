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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.0652297, 0.263188, 0.671583)
\qquad \text{(M13.1)}
$$

**M13.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.1, 0.16, 0.74)
\qquad \text{(M13.2)}
$$

**M13.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (2.1, 0.75, -1.65)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.28, 0.32, 0.4)
\qquad \text{(M13.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Partial progress or small-team gain” (index 1, C = +0.750); the prior is `D = (0.1000, 0.1600, 0.7400)` and the posterior after that observation is `q0 = (0.0652, 0.2632, 0.6716)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.223. Values are copied from [`evidence/worked_examples/M13.json`](../../evidence/worked_examples/M13.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Single agent | (0.080, 0.319, 0.601) | (0.170, 0.396, 0.434) | -0.061 | +0.165 | +0.104 | 0.280 | 1.74e-07 | yes (max \|Δ\| = 1.42e-07) |
| u1 — Small coordinated swarm | (0.289, 0.627, 0.084) | (0.363, 0.457, 0.179) | +0.810 | +0.148 | +0.958 | 0.320 | 0.1717 | yes (max \|Δ\| = 1.02e-07) |
| **u2 — Large coordinated swarm** (selected) | (0.433, 0.388, 0.179) | (0.415, 0.382, 0.203) | +0.824 | +0.219 | +1.043 | 0.400 | 0.8283 | yes (max \|Δ\| = 5.19e-08) |

Highest policy probability at t = 0: u2 — Large coordinated swarm, `q(π=u2) = 0.8283`, with EU = +0.824, IG = +0.219, and neg-EFE = +1.043 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Large coordinated swarm (matches highest-probability action: yes). Max |Δneg-EFE| = 1.42e-07; max |Δq(π)| = 1.02e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Large coordinated swarm”) and observation `o0` (“Clean single-agent success”), the predicted next state is `p1 = (0.4326, 0.3880, 0.1794)`, the unnormalized update is `(0.3115, 0.0931, 0.0108)`, and the posterior is `q1 = (0.7499, 0.2242, 0.0259)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7499, 0.2242, 0.0259)`, with maximum absolute error 7.30e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

An engineering lead assigning agents cannot read the task's frontier position directly off the work order. Progress readouts are noisy: clean single-agent success can occur by luck on near-frontier work (0.24) or even frontier work (0.06), partial progress is noisy across all positions (0.23/0.58/0.32), and repeated failure can reflect frontier difficulty (0.62 in s2) or over-provisioned coordination churn.

### Epistemic value

Trying a team size and observing progress separates routine, near-frontier, and frontier work over time: clean single-agent success is strong routine evidence, partial progress and small-team gains point near the frontier, and repeated failure points at the frontier; exact information-gain values are recomputed from these matrices in evidence rather than assumed to favor one team size globally.

### Pragmatic value

C = (2.1, 0.75, -1.65) values clean resolution over partial progress and penalizes repeated failure. A single agent u[0] is the pragmatic choice from routine s[0], a small coordinated swarm u[1] from near-frontier s[1], and a large coordinated swarm u[2] from frontier s[2]; the habit prior E = (0.28, 0.32, 0.40) tilts toward the ambitious large swarm.

### Policy reading

The intended policy right-sizes the team as progress readouts arrive: single agent when routine work is indicated, small swarm near the frontier, and large swarm when failures mark frontier work; over-provisioning large swarms on routine tasks or leaving frontier tasks with one agent are the diagnostic failure modes. Exact seed-0 to seed-4 traces and t=0/t=1 worked values are generated in evidence/worked_examples/M13.json and the manuscript table.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Single agent = 6; u1 Small coordinated swarm = 5; u2 Large coordinated swarm = 1 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.836 |
| Max single-action share | 0.500 |
| Preference gain | +1.248 |
| Mean chosen expected utility (EU) | 1.042 |
| Mean chosen information gain (IG) | 0.175 |
| Mean chosen neg-EFE | 1.217 |
| Policy entropy (normalized mean) | 0.096 |
| Belief entropy, initial → final | 0.725 → 0.356 (reduction +0.369) |
| EFE recomputation max abs error | 1.74e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +1.248 > 0); EFE-consistency check met (max |Δneg-EFE| 1.74e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +0.759 | +1.248 |
| Mean chosen EU (raw nats) | 1.400 | 1.042 |
| Mean chosen IG | 0.219 | 0.175 |

Per-model analysis: [`evidence/active_inference/M13.json`](../../evidence/active_inference/M13.json). Recomputed from `evidence/models/M13/extracted.json`, `evidence/models/M13/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.618–0.836 (mean 0.751); preference gain +0.398–+1.561 (mean +1.118); max action share 0.500–0.750 (mean 0.583).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 6 / 5 / 1 | 3 | 0.836 | +1.248 | 0.500 | met |
| 1 | 5 / 6 / 1 | 3 | 0.836 | +1.136 | 0.500 | met |
| 2 | 7 / 4 / 1 | 3 | 0.808 | +1.561 | 0.583 | met |
| 3 | 5 / 7 / 0 | 2 | 0.618 | +1.248 | 0.583 | met |
| 4 | 2 / 9 / 1 | 3 | 0.657 | +0.398 | 0.750 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Single agent | u1 — Small coordinated swarm | u2 — Large coordinated swarm |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 55 (23.8%) | 132 (57.1%) | 44 (19.0%) |
| Best-IG grid points | 82 | 8 | 141 |
| Observed seed-0 action counts | 6 | 5 | 1 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.890); grid-optimal actions: u0 (Single agent), u1 (Small coordinated swarm), u2 (Large coordinated swarm); observed seed-0 actions: u0 (Single agent), u1 (Small coordinated swarm), u2 (Large coordinated swarm); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.200 | 0.333 | +0.133 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.816 | 0.718 | -0.098 |
| Preference range `max C - min C` (raw nats) | 3.800 | 3.750 | -0.050 |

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
- **Decision maker:** An engineering lead or orchestrator deciding how many agents to assign to a task, based on noisy evidence of how far the task exceeds current single-agent capability.
- **Preference (`C`):** C = (2.1, 0.75, -1.65) favors efficient task resolution: o[0] (clean single-agent success) is most preferred, o[1] (partial progress or small-team gain) next, and o[2] (repeated single-agent failure) least preferred.
- **Dynamics (`B`):** B encodes right-sizing with over-provisioning churn. Single agent u[0] solves routine s[0] (next s0=0.78, s1=0.18, s2=0.04), stalls near-frontier s[1] (s1=0.76, s2=0.18, s0=0.06), and leaves frontier s[2] unresolved (s2=0.82, s1=0.16, s0=0.02). Small swarm u[1] adds coordination churn on routine s[0] (s1=0.62, s0=0.24, s2=0.14), cracks near-frontier s[1] (s0=0.68, s1=0.24, s2=0.08), and makes strong partial progress on frontier s[2] (s1=0.78, s0=0.14, s2=0.08). Large swarm u[2] over-provisions routine s[0] into a coordination quagmire (s2=0.68, s1=0.26, s0=0.06), over-provisions near-frontier s[1] (s2=0.36, s1=0.44, s0=0.20), and cracks frontier s[2] (s0=0.56, s1=0.38, s2=0.06).
- **Prior (`D`):** D = (0.10, 0.16, 0.74) puts most mass on frontier work because the allocator is invoked when a swarm deployment is under consideration, while routine and near-frontier mass keep the task position genuinely uncertain.
- **Key tradeoff:** Paying swarm coordination cost and latency to crack tasks a single agent cannot finish versus defaulting to a single agent and leaving frontier problems unsolved, or over-provisioning a large swarm onto routine work and creating coordination churn; the right allocation depends on the inferred task position.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Routine task | Task is within reliable single-agent capability, so a swarm would add coordination overhead without a quality gain. |
| 1 | Near-frontier task | Task is at the edge of single-agent ability, where a small coordinated team reduces failed attempts. |
| 2 | Frontier task | Task is beyond single-agent reach, such as a formal proof or open research question; a routine task can also be pushed into a frontier-like coordination quagmire by over-provisioning. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Clean single-agent success | A single-agent attempt solves the task cleanly and efficiently, indicating routine work; near-frontier or frontier work can still be solved cleanly by luck. |
| 1 | Partial progress or small-team gain | A single agent stalls while partial progress or a small coordinated team makes measurable headway; appears across all task positions. |
| 2 | Repeated single-agent failure | Single-agent attempts stall repeatedly, the signature of frontier work or of coordination churn from over-provisioning. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Single agent | Assign one agent for the lowest coordination cost and latency; reliable on routine work, stalls near-frontier work, and cannot finish frontier work. |
| 1 | Small coordinated swarm | Assign a small team of coordinating agents; right-sizes near-frontier work, makes partial progress on frontier work, and adds mild churn on routine work. |
| 2 | Large coordinated swarm | Assign a large swarm with shared coordination; cracks frontier work and coordinates parallel efforts, but over-provisions routine and near-frontier work into coordination churn. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Andrew Tretyakov's thesis that a swarm is most useful only at the frontier: individual agents often beat swarms on quality, cost, and latency, illustrated by an essay benchmark where a single newer agent fixed 96 planted bugs in a 92,000-line SQL library and shipped three releases in about half the time of eight older agents. Yet swarms grow in ambition, and more capable models both waste fewer attempts and coordinate larger teams, so the just-right number of agents per task falls with each generation and swarms move to the hardest open problems like formal proofs and research questions. The model captures state-contingent team sizing and over-provisioning churn; it abstracts away model generation as an explicit variable, task decomposition structure, and dollar/latency cost terms.

### Modeling choices

- Decision maker: an engineering lead or orchestrator choosing single agent, small coordinated swarm, or large coordinated swarm, because the essay's practical question is allocation of agent count to a task.
- States s[0..2]: routine task, near-frontier task, and frontier task (or coordination quagmire when over-provisioned), matching the essay's frontier-position logic.
- Observations o[0..2]: clean single-agent success, partial progress or small-team gain, and repeated single-agent failure, because progress readouts are how an orchestrator learns task difficulty.
- Actions u[0..2]: single agent, small coordinated swarm, and large coordinated swarm, covering the essay's team-size dimension while leaving coordination protocol implicit.
- Preference and priors: C rewards clean resolution, values partial progress positively, and penalizes repeated failure; D is frontier-heavy because the allocator is invoked when swarm deployment is considered; E tilts toward ambitious large swarms, reflecting the essay's observation that swarm ambition keeps growing.
- Horizon 12: enough for allocation, progress, reallocation, and churn to play out while keeping the model a coarse sizing heuristic.

### Parameter rationale

- A is an authored illustrative likelihood: frontier failure is frequent at the frontier (0.62 in s2) but still ambiguous with near-frontier tasks (0.18), clean single-agent success can occur by luck on near-frontier work (0.24) or frontier work (0.06), and partial progress is noisy everywhere (0.23/0.58/0.32); these are qualitative readout priors, not fitted estimates.
- B encodes right-sizing and side effects: single agent solves routine work but stalls near-frontier and frontier tasks, small swarm cracks near-frontier work but adds churn on routine work, large swarm cracks frontier work but over-provisions routine and near-frontier tasks into coordination churn.
- C = (2.1, 0.75, -1.65), D = (0.10, 0.16, 0.74), and E = (0.28, 0.32, 0.40) are authored stakes, starting-position, and habit priors reflecting frontier-selection context and swarm hype, never estimated economic utilities.
- The observation noise and over-provisioning transitions are deliberately illustrative: they encode frontier ambiguity and coordination overhead rather than measured benchmark distributions.

### Empirical anchors

- Task quality, wall-clock latency, and cost per completed task as a function of team size across model generations, including single-agent versus multi-agent comparisons.
- Share of swarm deployments on tasks where single-agent attempts stall or fail, and the rate at which a new model generation reduces the right-sized agent count for the same task class.
- Coordination overhead measures such as messages, stored artifacts, merge conflicts, or duplicated attempts per solved task, especially when over-provisioned on routine work.
- Frontier task completion outcomes on formal proofs or open research problems, including partial-progress quality and whether shared coordination artifacts improve success.

### Rival explanations

- Swarms may help broadly through parallel sampling, self-consistency, or independent verification rather than only at the frontier; the model's frontier-specific payoff could be an artifact of recent benchmark choices.
- A single stronger model with longer context, better tools, or retrieval may dominate any coordinated team on most tasks and push the frontier itself faster than swarm coordination improves; model generation is not explicit in the state space.
- Benchmark results such as the SQL-library anecdote may reflect task decomposition, contamination, or agent coordination quality rather than a general law about swarms; the model treats them as motivation, not validation.
- Organizational incentives and hype may drive swarm adoption regardless of task position; the habit prior E represents this only as an action bias, not as explicit principal-agent or status incentives.

### Policy reading

For engineering managers, the model implies right-sizing teams to inferred task position, defaulting to a single agent for routine work, using a small swarm near the frontier, and reserving large coordinated swarms for tasks where failures indicate frontier difficulty, while watching for over-provisioning churn on easier work. It also implies tracking how the right size falls as models improve rather than locking in a fixed swarm architecture. These implications break down when tasks are tightly coupled, when latency dominates, or when the state of the art shifts faster than the model can infer; the 3x3x3 POMDP is a decision heuristic, not a scaling law.

### Revision conditions

- Controlled scaling studies across model generations showing whether the right-sized agent count reliably falls and whether swarms remain useful only at the frontier should revise D, E, and the B churn mechanisms.
- Evidence that swarms outperform single agents on routine or moderate tasks through verification or parallel sampling would require widening the payoff structure beyond frontier specialization.
- Richer cost and latency accounting, or explicit model-capability state, should be added if field data show allocation decisions are driven by budget and model generation rather than inferred task position.
- If coordination protocols improve enough that over-provisioning no longer creates churn, the large-swarm slice of B and the habit prior should be recalibrated.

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

- Coarse 3x3x3 illustrative POMDP of the essay's frontier-allocation logic, not an empirical forecast of agent economics or a test of the thesis.
- Swarm size, coordination protocol, model generation, and dollar or latency cost collapse into three actions and fixed transitions; wrong-sized allocations become churn or stalls rather than explicit cost terms.
- Transition and observation probabilities are hand-set qualitative priors, not fitted to the SQL-library benchmark or agent-count anecdotes; D deliberately weights frontier highest (0.74) to represent an allocator choosing among swarm candidates, an illustrative modeling choice rather than a base rate over all tasks.
- In this v5 refinement, A, B, C, D, and E are hand-set illustrative priors: observation noise leaks across difficulty levels, large swarms over-provision routine work into churn, and the habit prior tilts toward large swarms; recorded evidence covers generated rollouts and worked examples, not measured swarm performance.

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
