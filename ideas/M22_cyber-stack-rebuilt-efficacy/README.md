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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.832035, 0.162338, 0.00562771)
\qquad \text{(M22.1)}
$$

**M22.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.62, 0.25, 0.13)
\qquad \text{(M22.2)}
$$

**M22.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.7, 0.1, 2.9)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.48, 0.31, 0.21)
\qquad \text{(M22.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Unproven coverage or expanding exposure” (index 0, C = -2.700); the prior is `D = (0.6200, 0.2500, 0.1300)` and the posterior after that observation is `q0 = (0.8320, 0.1623, 0.0056)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.401. Values are copied from [`evidence/worked_examples/M22.json`](../../evidence/worked_examples/M22.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Buy another tool | (0.845, 0.101, 0.054) | (0.555, 0.199, 0.246) | -0.766 | +0.084 | -0.682 | 0.480 | 1.29e-07 | yes (max \|Δ\| = 7.83e-08) |
| u1 — Deploy defensive swarm to test | (0.157, 0.671, 0.173) | (0.302, 0.415, 0.283) | +0.048 | +0.185 | +0.233 | 0.310 | 0.1916 | yes (max \|Δ\| = 5.93e-07) |
| **u2 — Subtract and narrow** (selected) | (0.437, 0.295, 0.268) | (0.365, 0.272, 0.363) | +0.095 | +0.252 | +0.347 | 0.210 | 0.8084 | yes (max \|Δ\| = 6.18e-07) |

Highest policy probability at t = 0: u2 — Subtract and narrow, `q(π=u2) = 0.8084`, with EU = +0.095, IG = +0.252, and neg-EFE = +0.347 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Subtract and narrow (matches highest-probability action: yes). Max |Δneg-EFE| = 1.71e-07; max |Δq(π)| = 6.18e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Subtract and narrow”) and observation `o0` (“Unproven coverage or expanding exposure”), the predicted next state is `p1 = (0.4373, 0.2947, 0.2680)`, the unnormalized update is `(0.2711, 0.0884, 0.0054)`, and the posterior is `q1 = (0.7430, 0.2423, 0.0147)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7430, 0.2423, 0.0147)`, with maximum absolute error 2.34e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The security lead must infer the stack's true posture: bloated unproven s0, continuously tested s1, or lean efficacy-proven s2. Procurement claims and coverage dashboards can make a bloated stack look like demonstrated efficacy, testing exposes gaps without fixing them, and subtraction can over-cut a lean stack, so true efficacy and exposure must be inferred from noisy telemetry.

### Epistemic value

Deploying the defensive swarm (u1) is the broad diagnostic probe: from bloated s0 and tested s1 its probing spreads predicted postures across bloated, tested, and lean outcomes and exposes whether products actually stop attacks. Subtraction (u2) is more informative once testing has produced s1, whereas buying another tool (u0) bloats the stack and concentrates readouts on the least-preferred unproven state; exact IG values depend on the committed priors and are generated in evidence.

### Pragmatic value

C = (-2.7, 0.1, 2.9) prefers demonstrated efficacy with contained exposure o2 over exposed gaps o1 over unproven coverage o0. Swarm testing moves bloated s0 to tested s1 (0.66) and sustains proven s2 (0.66), subtraction converts tested s1 to lean proven s2 (0.82), and buying another tool drives s0 toward bloat (s0 to s0 0.90; s1 and s2 degrade to s0 0.58 and 0.38); subtraction from bloat is weak (s0 0.52) and from lean can re-expose gaps (s1 0.44, s0 0.24).

### Policy reading

Design intent: deploy the defensive swarm (u1) while the stack is bloated or already lean, subtract and narrow (u2) once continuous testing has exposed gaps and identified unnecessary products, and return to testing to sustain efficacy; buying another tool (u0) is modeled as legacy-procurement bias misaligned with the preference ordering. Noisy telemetry switches belief between bloated, tested, and lean postures; exact rollout traces and threshold metrics are generated by the evidence pipeline.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Buy another tool = 0; u1 Deploy defensive swarm to test = 5; u2 Subtract and narrow = 7 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.618 |
| Max single-action share | 0.583 |
| Preference gain | +0.735 |
| Mean chosen expected utility (EU) | 0.974 |
| Mean chosen information gain (IG) | 0.268 |
| Mean chosen neg-EFE | 1.242 |
| Policy entropy (normalized mean) | 0.047 |
| Belief entropy, initial → final | 0.434 → 0.563 (reduction -0.129) |
| EFE recomputation max abs error | 2.41e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.735 > 0); EFE-consistency check met (max |Δneg-EFE| 2.41e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +1.093 | +0.735 |
| Mean chosen EU (raw nats) | 1.441 | 0.974 |
| Mean chosen IG | 0.173 | 0.268 |

Per-model analysis: [`evidence/active_inference/M22.json`](../../evidence/active_inference/M22.json). Recomputed from `evidence/models/M22/extracted.json`, `evidence/models/M22/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.579–0.618 (mean 0.603); preference gain +0.735–+2.368 (mean +1.575); max action share 0.583–0.667 (mean 0.617).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 5 / 7 | 2 | 0.618 | +0.735 | 0.583 | met |
| 1 | 0 / 8 / 4 | 2 | 0.579 | +2.368 | 0.667 | met |
| 2 | 0 / 7 / 5 | 2 | 0.618 | +1.435 | 0.583 | met |
| 3 | 0 / 4 / 8 | 2 | 0.579 | +1.201 | 0.667 | met |
| 4 | 0 / 7 / 5 | 2 | 0.618 | +2.135 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Buy another tool | u1 — Deploy defensive swarm to test | u2 — Subtract and narrow |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 109 (47.2%) | 122 (52.8%) |
| Best-IG grid points | 0 | 36 | 195 |
| Observed seed-0 action counts | 0 | 5 | 7 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.629); grid-optimal actions: u1 (Deploy defensive swarm to test), u2 (Subtract and narrow); observed seed-0 actions: u1 (Deploy defensive swarm to test), u2 (Subtract and narrow); unused in seed 0: u0 (Buy another tool); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.219 | 0.131 | -0.087 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.788 | 0.656 | -0.132 |
| Preference range `max C - min C` (raw nats) | 5.000 | 5.600 | +0.600 |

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
- **Decision maker:** A CISO or security engineering lead deciding how to evolve an enterprise cyber stack against machine-speed agentic offense by buying tools, deploying defensive swarms, or subtracting products and connections.
- **Preference (`C`):** C = (-2.7, 0.1, 2.9) favors demonstrated efficacy with contained exposure over exposed gaps over unproven coverage: o2 most preferred, o1 next, o0 least; magnitudes reflect how dangerous unproven exposure is and how valuable demonstrated, contained efficacy is.
- **Dynamics (`B`):** B encodes procurement bloat, swarm testing, and subtraction. u0 buy another tool bloats s0 (stays s0 0.90) and degrades tested s1 and lean s2 toward unproven coverage (s0 0.58 and 0.38). u1 deploy defensive swarm moves bloated s0 to tested s1 (0.66) and sustains tested s1 (0.74) and lean proven s2 (0.66) with continuous validation, exposing gaps without retiring tools. u2 subtract and narrow is blind from bloat (s0 0.52, s1 0.32, s2 0.16), converts tested s1 into lean proven s2 (0.82), and can over-subtract a lean s2 (s2 0.32, s1 0.44, s0 0.24).
- **Prior (`D`):** D = (0.62, 0.25, 0.13) starts mostly on the bloated unproven stack with smaller shares on continuous testing and lean proven efficacy, reflecting the legacy stack of overlapping tools the essay describes.
- **Key tradeoff:** Adding tools to demonstrate coverage versus measuring efficacy continuously with defensive swarms and subtracting unnecessary products and connections; subtraction is only effective once testing reveals what fails and what is redundant, while buying another tool expands attack surface and continuous testing alone does not make the stack lean.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Bloated unproven stack | Many overlapping products with unmeasured efficacy, procurement-driven coverage claims, and expanded permissions and connections that increase attack surface. |
| 1 | Continuously tested stack | Defensive agents continuously probe and operate the stack, exposing gaps, testing whether products stop attacks and contain damage, and making efficacy measurable; products are not yet retired. |
| 2 | Lean efficacy-proven stack | Unnecessary products and connections are removed and remaining products are justified by measured protection and bounded exposure, with continuous testing sustaining efficacy. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unproven coverage or expanding exposure | Coverage is claimed but systemic efficacy is unknown or attack surface is growing; the default readout of a bloated legacy stack. |
| 1 | Gaps exposed by testing | Continuous testing reveals products or paths that fail to stop attacks or over-expose the enterprise; exposes gaps rather than fixing them. |
| 2 | Efficacy demonstrated and exposure contained | Products stop attacks, contain damage, close paths, and keep reach narrow; procurement dashboards can falsely suggest this from a bloated stack. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Buy another tool | Add another product to demonstrate coverage under legacy procurement; bloats the stack and expands permissions and connections, degrading tested or proven postures. |
| 1 | Deploy defensive swarm to test | Continuously probe and operate the stack with defensive agents to expose whether it works; moves a bloated stack to testing and sustains testing or proven efficacy but does not itself retire tools. |
| 2 | Subtract and narrow | Retire unnecessary products, remove nonessential connections, and narrow what a compromised application can reach; converts tested stacks to lean proven ones but is weak from bloat and over-subtracts from lean stacks. |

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

- Coarse 3x3x3 illustrative POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of whether the cyber stack will be rebuilt in 2027.
- The model collapses procurement, continuous testing, and subtraction into three actions and represents stack efficacy with only three hidden states; the adversarial arms race between offensive and defensive swarms is only represented through transition and observation probabilities.
- Buying another tool (u0) is modeled as legacy-procurement bias misaligned with the stated preference ordering; this is an illustrative choice to represent the procurement failure mode, not a claim that additional tools never help.
- Observation confusions (coverage dashboards suggesting efficacy from bloat, subtraction over-cutting a lean stack) and transition numbers are hand-set illustrative priors authored for the v4 situation-specific redesign, not fitted to security incident data; EU, IG, and EFE behavior is reported from generated evidence.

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
