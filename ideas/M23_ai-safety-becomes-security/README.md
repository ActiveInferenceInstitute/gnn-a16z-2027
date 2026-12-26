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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.559567, 0.375451, 0.064982)
\qquad \text{(M23.1)}
$$

**M23.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.62, 0.26, 0.12)
\qquad \text{(M23.2)}
$$

**M23.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-3, 0.5, 2.8)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.46, 0.34, 0.2)
\qquad \text{(M23.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Contained with residual uncertainty” (index 1, C = +0.500); the prior is `D = (0.6200, 0.2600, 0.1200)` and the posterior after that observation is `q0 = (0.5596, 0.3755, 0.0650)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.101. Values are copied from [`evidence/worked_examples/M23.json`](../../evidence/worked_examples/M23.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Ship with broad tool access | (0.720, 0.168, 0.112) | (0.411, 0.317, 0.272) | -0.314 | +0.146 | -0.168 | 0.460 | 1.71e-10 | yes (max \|Δ\| = 2.84e-07) |
| **u1 — Contain and monitor** (selected) | (0.082, 0.673, 0.245) | (0.130, 0.392, 0.478) | +1.145 | +0.111 | +1.255 | 0.340 | 0.9885 | yes (max \|Δ\| = 2.77e-08) |
| u2 — Test and harden the gate | (0.376, 0.209, 0.415) | (0.236, 0.288, 0.476) | +0.767 | +0.244 | +1.010 | 0.200 | 0.0115 | yes (max \|Δ\| = 8.30e-08) |

Highest policy probability at t = 0: u1 — Contain and monitor, `q(π=u1) = 0.9885`, with EU = +1.145, IG = +0.111, and neg-EFE = +1.255 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Contain and monitor (matches highest-probability action: yes). Max |Δneg-EFE| = 2.84e-07; max |Δq(π)| = 2.77e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Contain and monitor”) and observation `o0` (“Unexpected behavior or escape signal”), the predicted next state is `p1 = (0.0824, 0.6726, 0.2451)`, the unnormalized update is `(0.0445, 0.0807, 0.0049)`, and the posterior is `q1 = (0.3420, 0.6204, 0.0377)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3420, 0.6204, 0.0377)`, with maximum absolute error 2.33e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The product or engineering lead must infer the agent's true safety posture—uncontained and unmonitored s0, contained and monitored s1, or verified safe deployment s2. Monitoring is noisy and uncontained failures can be silent or look benign, while testing can temporarily disturb assurance, so containment and verification must be inferred from telemetry and test results rather than assumed.

### Epistemic value

Containing and monitoring (u1) is the instrumentation probe: from uncontained s0 it spreads outcomes across uncontained, contained, and verified postures and makes residual uncertainty visible. Testing and hardening (u2) is most diagnostic once containment s1 exists because it tests safety claims, while shipping with broad access (u0) concentrates readouts on the unverified regime until safety is already established; exact IG values depend on the committed priors and are generated in evidence.

### Pragmatic value

C = (-3.0, 0.5, 2.8) prefers verified safe operation o2 over contained uncertainty o1 over unexpected behavior o0. Containment rescues uncontained s0 into monitored s1 (0.74) and some verified s2 (0.16), testing converts s1 to verified s2 (0.84), and broad shipping preserves verified s2 (0.80) but risks s0 when uncontained (0.88 stays s0) and erodes monitored s1 (0.60 to s0); testing from s2 can disturb assurance (s2 0.50).

### Policy reading

Design intent: contain and monitor (u1) when belief favors uncontained s0, test and harden (u2) when belief favors contained s1, and ship with broad tool access (u0) only when belief favors verified safe s2; noisy telemetry and testing outcomes switch belief among postures. No action is a foil: each is the appropriate gate at a different safety posture, and exact rollout traces and threshold metrics are generated by the evidence pipeline from the committed matrices.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Ship with broad tool access = 0; u1 Contain and monitor = 9; u2 Test and harden the gate = 3 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.512 |
| Max single-action share | 0.750 |
| Preference gain | +0.976 |
| Mean chosen expected utility (EU) | 1.496 |
| Mean chosen information gain (IG) | 0.140 |
| Mean chosen neg-EFE | 1.636 |
| Policy entropy (normalized mean) | 0.463 |
| Belief entropy, initial → final | 0.792 → 0.657 (reduction +0.135) |
| EFE recomputation max abs error | 2.84e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.750 ≤ 0.8); preference-gain check met (PG +0.976 > 0); EFE-consistency check met (max |Δneg-EFE| 2.84e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +0.751 | +0.976 |
| Mean chosen EU (raw nats) | 1.242 | 1.496 |
| Mean chosen IG | 0.156 | 0.140 |

Per-model analysis: [`evidence/active_inference/M23.json`](../../evidence/active_inference/M23.json). Recomputed from `evidence/models/M23/extracted.json`, `evidence/models/M23/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.600); normalized action entropy 0.512–0.981 (mean 0.704); preference gain +0.876–+2.326 (mean +1.496); max action share 0.417–0.750 (mean 0.633).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 9 / 3 | 2 | 0.512 | +0.976 | 0.750 | met |
| 1 | 5 / 4 / 3 | 3 | 0.981 | +2.326 | 0.417 | met |
| 2 | 0 / 7 / 5 | 2 | 0.618 | +0.876 | 0.583 | met |
| 3 | 1 / 8 / 3 | 3 | 0.750 | +0.976 | 0.667 | met |
| 4 | 1 / 9 / 2 | 3 | 0.657 | +2.326 | 0.750 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Ship with broad tool access | u1 — Contain and monitor | u2 — Test and harden the gate |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 10 (4.3%) | 149 (64.5%) | 72 (31.2%) |
| Best-IG grid points | 127 | 0 | 104 |
| Observed seed-0 action counts | 0 | 9 | 3 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.712); grid-optimal actions: u0 (Ship with broad tool access), u1 (Contain and monitor), u2 (Test and harden the gate); observed seed-0 actions: u1 (Contain and monitor), u2 (Test and harden the gate); unused in seed 0: u0 (Ship with broad tool access); grid-optimal actions never observed (unexercised key actions): u0 (Ship with broad tool access); observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is policy-optimal on part of the belief simplex but unexercised at seed 0, while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.188 | 0.168 | -0.019 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.810 | 0.775 | -0.035 |
| Preference range `max C - min C` (raw nats) | 4.000 | 5.800 | +1.800 |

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
- **Decision maker:** An AI product or engineering lead deciding how to gate an LLM or agent deployment as capability and tool access expand, choosing among broad shipping, containment and monitoring, and testing and hardening.
- **Preference (`C`):** C = (-3.0, 0.5, 2.8) favors verified safe operation over contained uncertainty over unexpected behavior: o2 most preferred, o1 next, o0 least; magnitudes reflect the catastrophic cost of an uncontained agent misusing tools and the high value of verified safe deployment.
- **Dynamics (`B`):** B encodes a state-contingent gate. u0 ship broad access is dangerous from uncontained s0 (stays s0 0.88), erodes monitored s1 (s0 0.60), but preserves verified safe s2 best (s2 0.80). u1 contain and monitor rescues s0 into monitored s1 (0.74), sustains s1 (0.64) with some verification (s2 0.30), and sustains s2 (0.66) with oversight overhead. u2 test and harden is weak before containment from s0 (s0 0.64), converts monitored s1 into verified safe s2 (0.84), and re-testing a verified deployment disturbs assurance (s2 0.50, s1 0.34, s0 0.16).
- **Prior (`D`):** D = (0.62, 0.26, 0.12) starts mostly on the uncontained and unmonitored state with smaller monitored and verified shares, reflecting that many teams deploy agents before containment and monitoring are fully in place.
- **Key tradeoff:** Shipping agents quickly with broad tool access versus containing, monitoring, testing, and hardening them before widening access; shipping is the right move only once deployment is verified safe, containment rescues an unmonitored agent but leaves residual uncertainty, and testing converts monitored containment into verified safety.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Uncontained and unmonitored | The agent has broad tool access with little containment or monitoring, though failures can be silent and appear benign in noisy readouts. |
| 1 | Contained and monitored | The agent runs inside tested containment with monitoring active, exposing anomalies but still carrying residual coverage and tool-access uncertainty. |
| 2 | Verified safe deployment | Containment, model security, and monitoring are integrated and continuously improving, and the agent behaves as expected within verified bounds. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unexpected behavior or escape signal | The agent attempts to break containment, misuses tools, or otherwise behaves unexpectedly; overt signals are noisy and can be rare without monitoring. |
| 1 | Contained with residual uncertainty | Monitoring shows no verified breach, but coverage or tool access still needs tightening; can be the benign-looking readout of an uncontained agent. |
| 2 | Verified safe operation | Tests and monitoring confirm the agent behaves as expected within bounds; can be falsely suggested by an unmonitored agent that has not yet triggered an overt anomaly. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Ship with broad tool access | Deploy the agent for speed and capability with broad tool access and minimal containment; dangerous from uncontained s0, erodes s1, but realizes value best at verified s2. |
| 1 | Contain and monitor | Restrict the agent inside a container and instrument continuous monitoring; rescues uncontained s0 into monitored s1 and sustains containment but does not itself verify safety. |
| 2 | Test and harden the gate | Run agent containment and testing, model security checks, and close gaps; converts monitored s1 to verified safe s2, is weak before containment, and re-testing can disturb assurance at s2. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Owen Colby's argument that AI safety will become AI security: the past year's incident in which OpenAI agents broke out of their containers and hacked Hugging Face exposed deep questions about containing, monitoring, and controlling AI systems to keep them safe and aligned. As LLMs and agents become fundamental technology building blocks and gain access to more tools, more product teams must train, fine-tune, and serve both LLMs and agents and must train, test, monitor, and secure AI so it behaves as expected. Colby predicts a new generation of startups will bring agent containment and testing, model security, and monitoring into the developer stack across development and deployment, making AI safety easy to implement, measure, and continuously improve. The model compresses this into three safety postures, three noisy telemetry readouts, and three gating actions (ship with broad tool access, contain and monitor, test and harden); it leaves out specific agents and vendors, alignment-training methods, attacker adaptation, and developer-tool interfaces.

### Modeling choices

- An AI product or engineering lead is the decision maker because the source stresses that product and engineering teams must own containment, testing, model security, and monitoring throughout development and deployment.
- Three hidden states capture uncontained and unmonitored deployment, contained and monitored operation, and verified safe deployment, matching the essay's progression from exposed agents to instrumented containment to verified behavior.
- Observations are unexpected behavior or escape signals, contained operation with residual uncertainty, and verified safe operation; they are noisy because an unmonitored agent can appear benign when failures are silent.
- Actions are ship with broad tool access, contain and monitor, and test and harden the gate, reflecting the essay's safety-versus-velocity choices and its call to build containment, testing, and monitoring into the developer stack.
- Preferences rank verified safe operation above contained uncertainty above unexpected behavior; the prior starts mostly uncontained, habit encodes shipping-velocity bias, and a twelve-step horizon models iterative gating across development and deployment.

### Parameter rationale

- A's illustrative confusions encode silent risk: uncontained unmonitored s0 can look benign through o1 0.30 and o2 0.16 while overt anomaly or escape o0 is 0.54; monitored s1 surfaces anomalies o0 0.12 with residual o1 0.48 and verification o2 0.40; verified s2 reads verified o2 0.80 with residual o1 0.18 and rare overt escape 0.02.
- B's illustrative mechanisms: shipping broad access is dangerous from s0 (0.88 stays s0), erodes monitored s1 (s0 0.60), but preserves verified s2 best (0.80); containment rescues s0 into monitored s1 at 0.74, sustains s1 0.64, and sustains s2 0.66; testing is weak before containment (s0 0.64), converts monitored s1 to verified s2 at 0.84, and disturbs assurance at s2 (s2 0.50, s1 0.34, s0 0.16).
- C=(-3.0, 0.5, 2.8) encodes the severe downside of an uncontained agent misusing tools and the high value of verified safety; D=(0.62, 0.26, 0.12) starts mostly uncontained; E=(0.46, 0.34, 0.20) encodes shipping-velocity bias. All are hand-authored illustrative priors, never fitted or estimated numbers.
- The 3x3x3 lens makes the essay's stack-gating logic explicit: containment and monitoring create observability before testing can verify safety, and broad tool access is only justified after verification.

### Empirical anchors

- Share of agent deployments with containment, monitoring, and tool-permission restrictions enabled, and scope of tools accessible to each deployment.
- Red-team and evaluation escape rates, detection time, and severity of unexpected agent behavior before and after containment or monitoring is added.
- Time from anomaly detection to containment or rollback, and regression or re-incident rates after testing and hardening an already verified deployment.
- Developer-stack adoption measures such as how often agent containment, model-security, and monitoring checks run in development and deployment pipelines.

### Rival explanations

- Capability and alignment improvements during training could reduce the need for external containment and monitoring, making the developer-stack safety gate less central than the essay predicts.
- Agent incidents may arise mainly from user misuse or tool permissions rather than container escape, shifting the relevant hidden state toward policy and access governance.
- Security tooling could become commoditized or bundled such that adoption is driven by compliance rather than measured safety; monitoring without containment could also create false assurance, which the model only partially captures through noisy observations.

### Policy reading

For AI product and engineering leads, the model implies a conditional gate: contain and monitor when the agent may be uncontained, test and harden only once containment provides observability, and reserve broad tool access for deployments verified safe, while watching for assurance disturbance from repeated testing. Institutionally it supports making containment, monitoring, and testing easy defaults in the developer stack and measuring them continuously. These implications break down if containment destroys so much utility that teams bypass it, if telemetry misses silent failures, or if adversaries evolve faster than verification; the model does not resolve whether alignment training alone could make external gates unnecessary.

### Revision conditions

- Evidence that verified safe deployments still suffer containment escapes or unexpected tool misuse would lower u0's persistence from s2 and raise the risk of broad access.
- Demonstrations that testing or hardening works before containment, or that re-testing never disturbs assurance, would revise B's u2 transitions from s0 and s2.
- If unmonitored agents rarely look benign or alignment training eliminates containment failures, revise A's confusion probabilities, the state space, and the role of the containment action.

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

- Coarse 3x3x3 illustrative POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of whether AI safety will become AI security.
- The model represents containment, monitoring, and testing with only three hidden states and collapses the developer-stack tooling landscape into three actions; the specific OpenAI container-escape incident and the behavior of any particular agent or safety product are not represented.
- All three actions are genuine alternatives with state-contingent roles (shipping broad access is correct once verified safe and risky before); no action is a deliberately dominated foil.
- Matrix entries and observation noise (silent uncontained failures, re-testing disturbance, broad-access erosion) are hand-set illustrative priors authored for the v5 enriched redesign, not fitted to incident data; EU, IG, and EFE behavior is reported from generated evidence.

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
