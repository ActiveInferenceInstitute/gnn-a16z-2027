<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M22 — The cyber stack (finally) gets rebuilt for efficacy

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
| Code | `M22` |
| Number | 22 |
| GNN model name | Continuous-Efficacy Defense Stack |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | Trust Under Fire |
| Title | The cyber stack (finally) gets rebuilt for efficacy |
| Contributors | Stephenie Zhang |
| Contributor team | Growth |
| Source heading | The cyber stack (finally) gets rebuilt for efficacy |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--3) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 22 (M22) — Continuous-Efficacy Defense Stack: six-panel evidence figure](../../manuscript/figures/models/M22.png)

**Model 22 (M22) — Continuous-Efficacy Defense Stack.** Six-panel evidence figure for the Big Idea “The cyber stack (finally) gets rebuilt for efficacy” (Stephenie Zhang; Trust Under Fire), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M22/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Bloated unproven stack; s1 = Continuously tested stack; s2 = Lean efficacy-proven stack; o0 = Unproven coverage or expanding exposure; o1 = Gaps exposed by testing; o2 = Efficacy demonstrated and exposure contained; u0 = Buy another tool; u1 = Deploy defensive swarm to test; u2 = Subtract and narrow. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M22.png) · [vector PDF](../../manuscript/figures/models_pdf/M22.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M22/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M22/simulation.json`. Numbers (M22.1)–(M22.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M22

These equations instantiate the shared family definitions for **M22: Continuous-Efficacy Defense Stack** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Bloated unproven stack`; `s_1 = Continuously tested stack`; `s_2 = Lean efficacy-proven stack`; `o_0 = Unproven coverage or expanding exposure`; `o_1 = Gaps exposed by testing`; `o_2 = Efficacy demonstrated and exposure contained`; `u_0 = Buy another tool`; `u_1 = Deploy defensive swarm to test`; `u_2 = Subtract and narrow`

**M22.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Buy another tool`, `Deploy defensive swarm to test`, and `Subtract and narrow`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.361011, 0.563177, 0.0758123)
\qquad \text{(M22.1)}
$$

**M22.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.6, 0.26, 0.14)
\qquad \text{(M22.2)}
$$

**M22.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.5, 0, 2.5)
\qquad \text{(M22.3)}
$$

**M22.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M22.4)}
$$

**M22.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.4, 0.34, 0.26)
\qquad \text{(M22.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Gaps exposed by testing” (index 1, C = 0.000); the prior is `D = (0.6000, 0.2600, 0.1400)` and the posterior after that observation is `q0 = (0.3610, 0.5632, 0.0758)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.613. Values are copied from [`evidence/worked_examples/M22.json`](../../evidence/worked_examples/M22.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Buy another tool | (0.618, 0.301, 0.082) | (0.465, 0.355, 0.180) | -0.711 | +0.287 | -0.424 | 0.400 | 1.42e-09 | yes (max \|Δ\| = 1.58e-07) |
| u1 — Deploy defensive swarm to test | (0.245, 0.416, 0.339) | (0.227, 0.409, 0.364) | +0.343 | +0.326 | +0.669 | 0.340 | 0.0473 | yes (max \|Δ\| = 9.42e-08) |
| **u2 — Subtract and narrow** (selected) | (0.220, 0.275, 0.505) | (0.220, 0.333, 0.447) | +0.568 | +0.306 | +0.873 | 0.260 | 0.9527 | yes (max \|Δ\| = 1.08e-07) |

Highest policy probability at t = 0: u2 — Subtract and narrow, `q(π=u2) = 0.9527`, with EU = +0.568, IG = +0.306, and neg-EFE = +0.873 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Subtract and narrow (matches highest-probability action: yes). Max |Δneg-EFE| = 1.58e-07; max |Δq(π)| = 1.03e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Subtract and narrow”) and observation `o0` (“Unproven coverage or expanding exposure”), the predicted next state is `p1 = (0.2203, 0.2746, 0.5051)`, the unnormalized update is `(0.1586, 0.0110, 0.0505)`, and the posterior is `q1 = (0.7206, 0.0499, 0.2295)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7206, 0.0499, 0.2295)`, with maximum absolute error 4.09e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The security lead must infer the true efficacy and exposure posture of the cyber stack: whether it is bloated and unproven, continuously tested, or lean and efficacy-proven. Procurement claims and coverage reports are noisy, so whether products actually stop attacks and contain damage has to be inferred from testing evidence.

### Epistemic value

Deploying the defensive swarm (u1) has the highest mean expected state information gain over the 21x21 belief-simplex grid (0.328 versus 0.324 for subtraction u2 and 0.276 for buying-tool u0), because continuous probing spreads the predicted posture across bloated, tested, and lean states. At individual pure states IG differences are small (within 0.01: u2 slightly edges u1 at s0 and s2, u0 at s1), and u2 wins more grid points on narrow margins (160 versus 63 for u1, 8 for u0). At the prior D, u2 has slightly higher IG (0.345 vs 0.331) but much lower expected utility, so u1 is chosen on the combined objective rather than being the unique IG maximum.

### Pragmatic value

C=(-2.5, 0.0, 2.5) prefers demonstrated efficacy with contained exposure (o2) over gaps exposed by testing (o1) over unproven coverage or expanding exposure (o0). Continuous testing moves the stack out of bloat with probability 0.40 to tested and 0.32 to lean from s0, subtraction converts a tested stack into a lean proven one with probability 0.76, and buying another tool drives mass toward the least-preferred o0 state.

### Policy reading

Design intent: deploy the defensive swarm at pure bloated s0 (p=0.999) and at pure lean s2 (p=1.000), and subtract and narrow at pure tested s1 (p=1.000); buying another tool (u0) is a deliberately dominated illustrative legacy-procurement foil that is never optimal on the 21x21 grid (best-EFE count 0/231) and is not selected on any seed 0-4 rollout. On the seed-0 12-step rollout u1=7 and u2=5 (max share 0.583), switching as telemetry moves the belief between bloated/bloated-gap and lean postures; across seeds 0-4 counts are [0,7,5], [0,8,4], [0,7,5], [0,7,5], [0,9,3], all runs pass the recorded criteria with max share <=0.75, and seed-0 top-versus-second policy margins are at least 0.86.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Buy another tool = 0; u1 Deploy defensive swarm to test = 7; u2 Subtract and narrow = 5 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.618 |
| Max single-action share | 0.583 |
| Preference gain | +0.405 |
| Mean chosen expected utility (EU) | 0.472 |
| Mean chosen information gain (IG) | 0.306 |
| Mean chosen neg-EFE | 0.777 |
| Policy entropy (normalized mean) | 0.047 |
| Belief entropy, initial → final | 0.807 → 0.694 (reduction +0.113) |
| EFE recomputation max abs error | 1.58e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.405 > 0); EFE-consistency check met (max |Δneg-EFE| 1.58e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.583 (met) |
| Normalized action entropy | 0.000 | 0.618 |
| Preference gain (raw nats) | +1.093 | +0.405 |
| Mean chosen EU (raw nats) | 1.441 | 0.472 |
| Mean chosen IG | 0.173 | 0.306 |

Per-model analysis: [`evidence/active_inference/M22.json`](../../evidence/active_inference/M22.json). Recomputed from `evidence/models/M22/extracted.json`, `evidence/models/M22/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.512–0.618 (mean 0.589); preference gain +0.405–+1.863 (mean +1.196); max action share 0.583–0.750 (mean 0.633).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 7 / 5 | 2 | 0.618 | +0.405 | 0.583 | met |
| 1 | 0 / 8 / 4 | 2 | 0.579 | +1.863 | 0.667 | met |
| 2 | 0 / 7 / 5 | 2 | 0.618 | +1.238 | 0.583 | met |
| 3 | 0 / 7 / 5 | 2 | 0.618 | +0.821 | 0.583 | met |
| 4 | 0 / 9 / 3 | 2 | 0.512 | +1.655 | 0.750 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Buy another tool | u1 — Deploy defensive swarm to test | u2 — Subtract and narrow |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 147 (63.6%) | 84 (36.4%) |
| Best-IG grid points | 8 | 63 | 160 |
| Observed seed-0 action counts | 0 | 7 | 5 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.597); grid-optimal actions: u1 (Deploy defensive swarm to test), u2 (Subtract and narrow); observed seed-0 actions: u1 (Deploy defensive swarm to test), u2 (Subtract and narrow); unused in seed 0: u0 (Buy another tool); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.219 | 0.081 | -0.138 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.788 | 0.594 | -0.194 |
| Preference range `max C - min C` (raw nats) | 5.000 | 5.000 | 0.000 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

In 2027 the enterprise cyber stack will be rebuilt around machine-speed defensive agent swarms that continuously test and operate it, making efficacy measurable and forcing turnover toward fewer, proven products with narrower exposure.

### Request or prediction

Zhang predicts that tools built for human analysts, alert queues, and periodic assessments will give way to agentic defenses that continuously probe and operate the stack, and argues that rebuilding will require subtraction — retiring unnecessary products and narrowing connections — so every product justifies both its protection and the exposure it introduces.

### Source excerpt

> Efficacy will finally become continuously measurable, forcing a turnover in which products earn a place in the stack.

Source: [The cyber stack (finally) gets rebuilt for efficacy](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--3) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Offensive agents make tailored attacks cheap enough that previously uneconomical targets are now worth attacking.
2. Defensive swarms of agents face offensive swarms, continuously probing, learning, and adapting while operating the stack.
3. Continuous testing exposes whether products actually stop attacks, contain damage, and close paths, making efficacy measurable.
4. Measurable efficacy forces turnover in which products earn their place, and subtraction retires unnecessary tools and connections that expand attack surface.

### Bottleneck

Proving the whole system works is hard: procurement and coverage claims can add tools even when efficacy is unproven, and more tools with expanded permissions and connections can increase risk rather than reduce it.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A CISO or security engineering lead deciding how to evolve an enterprise cyber stack against agentic offense.
- **Preference (`C`):** C=(-2.5, 0.0, 2.5) favors demonstrated efficacy with contained exposure over exposed gaps over unproven coverage: o2 is preferred to o1, which is preferred to o0.
- **Dynamics (`B`):** B makes buying another tool bloat the stack and degrade tested or lean postures toward unproven coverage (columns s1 and s2 put 0.48 and 0.58 on s0). Deploying a defensive swarm spreads continuously probed outcomes across all three postures (columns s0=(0.28,0.40,0.32), s1=(0.22,0.42,0.36), s2=(0.26,0.46,0.28)), providing broad diagnostic feedback while occasionally re-exposing gaps in a lean stack. Subtracting and narrowing modestly improves a bloated stack (column s0=(0.42,0.40,0.18)), converts a continuously tested stack into a lean efficacy-proven one with probability 0.76, and over-subtracts a lean stack (column s2=(0.46,0.38,0.16)).
- **Prior (`D`):** D=(0.60, 0.26, 0.14) starts mostly on the bloated unproven stack with smaller shares on continuous testing and lean proven efficacy, reflecting the legacy stack of overlapping tools the essay describes.
- **Key tradeoff:** Adding tools to claim coverage versus continuously testing the stack with defensive swarms and subtracting products and connections to prove efficacy and narrow exposure; buying another tool is a deliberately dominated procurement foil.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Bloated unproven stack | Many overlapping tools with unmeasured efficacy and an expanded attack surface. |
| 1 | Continuously tested stack | Defensive agents are probing and operating the stack, exposing gaps and making efficacy measurable. |
| 2 | Lean efficacy-proven stack | Unnecessary products and connections are removed and every remaining product is justified by protection and bounded exposure. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unproven coverage or expanding exposure | Coverage is claimed but system efficacy is unknown or attack surface is growing. |
| 1 | Gaps exposed by testing | Continuous testing reveals products or paths that fail to stop attacks or over-expose the enterprise. |
| 2 | Efficacy demonstrated and exposure contained | Products stop attacks, contain damage, close paths, and keep reach narrow. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Buy another tool | Add another product to demonstrate coverage under the legacy procurement pattern. |
| 1 | Deploy defensive swarm to test | Continuously probe and operate the stack with defensive agents to expose whether it works. |
| 2 | Subtract and narrow | Retire unnecessary products, remove nonessential connections, and narrow what a compromised application can reach. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `offensive_activity_signal` | `risk` | Upstream observation of agentic attacks, newly disclosed bugs, or campaigns against the enterprise. |
| `continuous_efficacy_telemetry` | `evidence` | Upstream observation from defensive agents probing whether products stop attacks, contain damage, and close paths. |
| `stack_exposure_inventory` | `state` | Upstream inventory of products, permissions, and connections that define the attack surface. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `stack_subtraction_decision` | `option` | A signal to retire or retain products and connections based on measured efficacy and exposure. |
| `defensive_swarm_task` | `attention` | A signal directing defensive agents to probe specific products or paths in the stack. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Enterprises can continuously measure whether products stop attacks and contain damage, retire unnecessary tools and connections, and show a smaller justified stack with lower exposure and better attack outcomes.
- **Failure signal:** Stacks keep growing through procurement while efficacy remains unproven, or continuous testing does not change which products remain or reduce exposure.
- **Observable metrics:**
  - number of products and connections in the stack
  - measured attack-stop and damage-containment rates per product
  - time from gap discovery to product retirement or remediation
  - attack surface reachable from a compromised application

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of whether the cyber stack will be rebuilt in 2027.
- The model collapses procurement, continuous testing, and subtraction into three actions and represents stack efficacy with only three hidden states.
- Buy another tool (u0) is a deliberately dominated illustrative legacy-procurement foil: it concentrates probability on unproven coverage/expanded exposure, is never optimal on the 21x21 belief simplex (grid best-EFE count 0/231), and is included to represent the procurement failure mode rather than a recommended strategy.
- Matrix entries are illustrative priors authored for the v2/v3 Active Inference refinement, with observation noise and transition geometry specific to this idea; seeds 0-4 were checked and all pass, but the numbers are not estimates fitted to security incident data.
- The model does not represent the adversarial arms race between offensive and defensive swarms beyond the observation and transition probabilities.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M22/extracted.json`](../../evidence/models/M22/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M22/simulation.json`](../../evidence/models/M22/simulation.json)
- Model evidence summary: [`evidence/models/M22/summary.json`](../../evidence/models/M22/summary.json)
- Active-inference analysis: [`evidence/active_inference/M22.json`](../../evidence/active_inference/M22.json)
- Worked two-step example: [`evidence/worked_examples/M22.json`](../../evidence/worked_examples/M22.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
