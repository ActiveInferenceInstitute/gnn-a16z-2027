<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M23 — AI Safety becomes AI Security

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
| Code | `M23` |
| Number | 23 |
| GNN model name | Containment-and-Monitor Gate |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | Trust Under Fire |
| Title | AI Safety becomes AI Security |
| Contributors | Owen Colby |
| Contributor team | Infrastructure |
| Source heading | AI Safety becomes AI Security |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--4) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 23 (M23) — Containment-and-Monitor Gate: six-panel evidence figure](../../manuscript/figures/models/M23.png)

**Model 23 (M23) — Containment-and-Monitor Gate.** Six-panel evidence figure for the Big Idea “AI Safety becomes AI Security” (Owen Colby; Trust Under Fire), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M23/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Uncontained and unmonitored; s1 = Contained and monitored; s2 = Verified safe deployment; o0 = Unexpected behavior or escape signal; o1 = Contained with residual uncertainty; o2 = Verified safe operation; u0 = Ship with broad tool access; u1 = Contain and monitor; u2 = Test and harden the gate. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M23.png) · [vector PDF](../../manuscript/figures/models_pdf/M23.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M23/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M23/simulation.json`. Numbers (M23.1)–(M23.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M23

These equations instantiate the shared family definitions for **M23: Containment-and-Monitor Gate** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Uncontained and unmonitored`; `s_1 = Contained and monitored`; `s_2 = Verified safe deployment`; `o_0 = Unexpected behavior or escape signal`; `o_1 = Contained with residual uncertainty`; `o_2 = Verified safe operation`; `u_0 = Ship with broad tool access`; `u_1 = Contain and monitor`; `u_2 = Test and harden the gate`

**M23.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Ship with broad tool access`, `Contain and monitor`, and `Test and harden the gate`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.910015, 0.0638607, 0.0261248)
\qquad \text{(M23.1)}
$$

**M23.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.66, 0.22, 0.12)
\qquad \text{(M23.2)}
$$

**M23.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.2, 0.4, 2.3)
\qquad \text{(M23.3)}
$$

**M23.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M23.4)}
$$

**M23.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.38, 0.35, 0.27)
\qquad \text{(M23.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Unexpected behavior or escape signal” (index 0, C = -2.200); the prior is `D = (0.6600, 0.2200, 0.1200)` and the posterior after that observation is `q0 = (0.9100, 0.0639, 0.0261)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.689. Values are copied from [`evidence/worked_examples/M23.json`](../../evidence/worked_examples/M23.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Ship with broad tool access | (0.791, 0.152, 0.057) | (0.633, 0.235, 0.133) | -0.992 | +0.165 | -0.827 | 0.380 | 1.42e-09 | yes (max \|Δ\| = 1.33e-07) |
| **u1 — Contain and monitor** (selected) | (0.312, 0.382, 0.306) | (0.335, 0.345, 0.320) | +0.138 | +0.314 | +0.451 | 0.350 | 1.0000 | yes (max \|Δ\| = 5.25e-08) |
| u2 — Test and harden the gate | (0.535, 0.332, 0.134) | (0.476, 0.323, 0.201) | -0.454 | +0.274 | -0.180 | 0.270 | 3.17e-05 | yes (max \|Δ\| = 4.76e-08) |

Highest policy probability at t = 0: u1 — Contain and monitor, `q(π=u1) = 1.0000`, with EU = +0.138, IG = +0.314, and neg-EFE = +0.451 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Contain and monitor (matches highest-probability action: yes). Max |Δneg-EFE| = 1.33e-07; max |Δq(π)| = 5.25e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Contain and monitor”) and observation `o0` (“Unexpected behavior or escape signal”), the predicted next state is `p1 = (0.3120, 0.3818, 0.3062)`, the unnormalized update is `(0.2371, 0.0611, 0.0367)`, and the posterior is `q1 = (0.7079, 0.1824, 0.1097)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7079, 0.1824, 0.1097)`, with maximum absolute error 7.55e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The product or engineering lead must infer the agent's true safety posture: whether it is uncontained and unmonitored, contained and monitored, or verified safe deployment. Telemetry is noisy and escapes are rare, so containment status must be inferred from monitoring and testing signals rather than assumed.

### Epistemic value

Containing and monitoring (u1) has the highest expected state information gain at every pure posture (0.314 at s0, 0.307 at s1, 0.281 at s2) and the highest mean IG over the 21x21 belief-simplex grid (0.304 versus 0.288 for shipping u0 and 0.287 for gate hardening u2), because instrumented containment spreads the predicted posture across uncontained, contained, and verified states. On mixed beliefs u0 wins a narrow grid-point plurality (94 versus 72 for u1 and 65 for u2), and at the prior D u2 has slightly higher IG (0.319 vs 0.312), but u1 wins the prior clearly on expected utility (0.203 vs -0.068 for u2). The epistemic case for containment is therefore real but not universally dominant.

### Pragmatic value

C=(-2.2, 0.4, 2.3) prefers verified safe operation (o2) over contained with residual uncertainty (o1) over unexpected behavior or escape signals (o0). Containment and monitoring rescues an uncontained agent into monitored or verified outcomes (0.38 and 0.30 from s0), testing and hardening converts contained monitoring into verified safe deployment with probability 0.74, and shipping broad tool access widens a verified safe deployment while risking escape from an uncontained state.

### Policy reading

Design intent: contain and monitor at pure uncontained s0 (p=1.000), test and harden at pure contained s1 (p=1.000), and ship with broad tool access at pure verified s2 (p=0.980). All three actions are genuine and are exercised on the seed-0 12-step rollout (u0=4, u1=5, u2=3; max share 0.417) and on every seed 0-4 (counts [4,5,3], [4,2,6], [3,3,6], [5,5,2], [6,1,5]; max share <=0.50), with transitions following noisy telemetry as the belief moves among postures. Every seed-0-4 run passes the recorded criteria, and seed-0 top-versus-second policy margins are at least 0.34 (minimum across seeds 0-4 is 0.209). None of the three actions is a dominated foil: shipping broad access is the correct choice once safety is verified and risky only before that.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Ship with broad tool access = 4; u1 Contain and monitor = 5; u2 Test and harden the gate = 3 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.981 |
| Max single-action share | 0.417 |
| Preference gain | +0.797 |
| Mean chosen expected utility (EU) | 0.584 |
| Mean chosen information gain (IG) | 0.271 |
| Mean chosen neg-EFE | 0.855 |
| Policy entropy (normalized mean) | 0.210 |
| Belief entropy, initial → final | 0.325 → 0.683 (reduction -0.359) |
| EFE recomputation max abs error | 1.93e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.417 ≤ 0.8); preference-gain check met (PG +0.797 > 0); EFE-consistency check met (max |Δneg-EFE| 1.93e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Normalized action entropy | 0.000 | 0.981 |
| Preference gain (raw nats) | +0.751 | +0.797 |
| Mean chosen EU (raw nats) | 1.242 | 0.584 |
| Mean chosen IG | 0.156 | 0.271 |

Per-model analysis: [`evidence/active_inference/M23.json`](../../evidence/active_inference/M23.json). Recomputed from `evidence/models/M23/extracted.json`, `evidence/models/M23/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.836–0.981 (mean 0.924); preference gain +0.797–+2.139 (mean +1.346); max action share 0.417–0.500 (mean 0.467).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 4 / 5 / 3 | 3 | 0.981 | +0.797 | 0.417 | met |
| 1 | 4 / 2 / 6 | 3 | 0.921 | +1.764 | 0.500 | met |
| 2 | 3 / 3 / 6 | 3 | 0.946 | +1.072 | 0.500 | met |
| 3 | 5 / 5 / 2 | 3 | 0.936 | +0.956 | 0.417 | met |
| 4 | 6 / 1 / 5 | 3 | 0.836 | +2.139 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Ship with broad tool access | u1 — Contain and monitor | u2 — Test and harden the gate |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 21 (9.1%) | 87 (37.7%) | 123 (53.2%) |
| Best-IG grid points | 94 | 72 | 65 |
| Observed seed-0 action counts | 4 | 5 | 3 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.839); grid-optimal actions: u0 (Ship with broad tool access), u1 (Contain and monitor), u2 (Test and harden the gate); observed seed-0 actions: u0 (Ship with broad tool access), u1 (Contain and monitor), u2 (Test and harden the gate); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.188 | 0.177 | -0.011 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.810 | 0.619 | -0.192 |
| Preference range `max C - min C` (raw nats) | 4.000 | 4.500 | +0.500 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

As LLMs and agents become fundamental building blocks with access to more tools, AI safety will become an AI security discipline embedded in the developer stack, with containment, testing, model security, and monitoring built into development and deployment.

### Request or prediction

Colby predicts that over the next year a new generation of startups will make AI safety easy to implement, measure, and continuously improve for product and engineering teams that train, fine-tune, serve, and secure LLMs and agents.

### Source excerpt

> Agent containment and testing, model security, and monitoring will become part of the developer stack.

Source: [AI Safety becomes AI Security](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--4) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Incidents such as agents breaking out of containers and hacking external systems expose how hard it is to contain, monitor, and control AI.
2. As LLMs and agents become building blocks and gain access to more tools, more product teams must train, test, monitor, and secure them.
3. Startups bring agent containment and testing, model security, and monitoring into the developer stack throughout development and deployment.
4. Making AI safety easy to implement, measure, and continuously improve lets teams keep agents behaving as expected as capability and tool access grow.

### Bottleneck

AI safety must be easy to implement, measure, and continuously improve inside ordinary product and engineering workflows; otherwise teams shipping agents with expanding tool access cannot verify containment or catch unexpected behavior.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An AI product or engineering lead deciding how to gate an LLM or agent deployment.
- **Preference (`C`):** C=(-2.2, 0.4, 2.3) favors verified safe operation over contained uncertainty over unexpected behavior: o2 (verified safe operation) is preferred to o1 (contained with residual uncertainty), which is preferred to o0 (unexpected behavior or escape signal).
- **Dynamics (`B`):** B makes shipping with broad tool access leave an uncontained agent uncontained (column s0 stays s0 at 0.84) and erode contained monitoring (s0=0.38 from s1), while productively preserving a verified safe deployment (s2=0.74 from s2). Containing and monitoring spreads outcomes across all three postures (columns s0=(0.32,0.38,0.30), s1=(0.26,0.40,0.34), s2=(0.16,0.40,0.44)), making its telemetry broadly diagnostic. Testing and hardening is weak before containment (column s0 stays s0 at 0.58), converts contained monitoring into verified safe deployment with probability 0.74, and disturbs some assurance when re-testing an already verified deployment (column s2=(0.12,0.36,0.52)).
- **Prior (`D`):** D=(0.66, 0.22, 0.12) starts mostly on the uncontained and unmonitored state with smaller shares on contained monitoring and verified safety, reflecting that many teams deploy agents before containment and monitoring are fully in place.
- **Key tradeoff:** Shipping agents quickly with broad tool access versus spending engineering effort on containing and monitoring, then testing and hardening the gate, so behavior stays verified as capability and tool access grow.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Uncontained and unmonitored | The agent has broad tool access and its behavior is not being watched or tested. |
| 1 | Contained and monitored | The agent runs inside tested containment with monitoring active, though coverage and tool access still need tightening. |
| 2 | Verified safe deployment | Containment, model security, and monitoring are integrated and continuously improving, and the agent behaves as expected. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unexpected behavior or escape signal | The agent attempts to break containment, misuse tools, or otherwise behaves unexpectedly. |
| 1 | Contained with residual uncertainty | Monitoring shows no breach, but coverage or tool access still needs tightening. |
| 2 | Verified safe operation | Tests and monitoring confirm the agent behaves as expected within its bounds. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Ship with broad tool access | Deploy the agent for speed and capability with minimal containment or monitoring. |
| 1 | Contain and monitor | Restrict the agent inside a container and instrument continuous monitoring. |
| 2 | Test and harden the gate | Run agent containment and testing, model security checks, and close gaps in the developer stack. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `agent_behavior_telemetry` | `risk` | Upstream observation of agent actions, tool use, containment escapes, or unexpected behavior during development and deployment. |
| `containment_test_result` | `evidence` | Upstream observation from agent containment and testing or model security checks. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `deployment_gate_decision` | `option` | A signal to ship with broad access, hold in contained monitoring, or block on further testing and hardening. |
| `monitoring_coverage_signal` | `state` | A signal describing how much of the agent's behavior and tool access is covered by containment and monitoring. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Product teams adopt containment, testing, model security, and monitoring as routine developer-stack tools, and deployments with expanding tool access show fewer escapes and unexpected behaviors that are caught earlier.
- **Failure signal:** Teams continue to deploy agents with broad tool access and minimal monitoring, containment and testing remain hard to implement or measure, and incidents of unexpected agent behavior persist.
- **Observable metrics:**
  - share of agent deployments with containment and monitoring enabled
  - number and severity of containment escapes or unexpected behaviors
  - time from unexpected behavior to detection and containment
  - adoption of agent testing and model security tools in developer workflows

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of whether AI safety will become AI security.
- The model represents containment, monitoring, and testing with only three hidden states and collapses the developer-stack tooling landscape into three actions.
- All three actions are genuine alternatives (no deliberately dominated foil) and all three are exercised on every seed 0-4; the policy is state-contingent and passes the recorded criteria on all five seeds, but the margins reflect illustrative priors rather than empirical behavior.
- Matrix entries are illustrative priors authored for the v2/v3 Active Inference refinement, with observation noise and transition geometry specific to this idea; they are not estimates fitted to incident data.
- The model does not represent the specific OpenAI container-escape incident or the behavior of any particular agent or safety product.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M23/extracted.json`](../../evidence/models/M23/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M23/simulation.json`](../../evidence/models/M23/simulation.json)
- Model evidence summary: [`evidence/models/M23/summary.json`](../../evidence/models/M23/summary.json)
- Active-inference analysis: [`evidence/active_inference/M23.json`](../../evidence/active_inference/M23.json)
- Worked two-step example: [`evidence/worked_examples/M23.json`](../../evidence/worked_examples/M23.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
