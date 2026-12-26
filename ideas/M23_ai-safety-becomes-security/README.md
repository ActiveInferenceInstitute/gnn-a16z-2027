<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M23 — AI Safety becomes AI Security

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

**Model 23 (M23) — Containment-and-Monitor Gate.** Six-panel evidence figure for the Big Idea “AI Safety becomes AI Security” (Owen Colby; Trust Under Fire), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M23/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s7 = joint states over s_containment(2: uncontained/contained) × s_control_assurance(4: unmonitored_unverified/unmonitored_verified/monitored_unverified/monitored_verified); o0–o5 = joint observations over o_telemetry(3: unexpected_escape_signal/residual_contained_telemetry/safe_verified_telemetry) × o_control_audit(2: unverified_controls/verified_controls); u0 = Ship with broad tool access; u1 = Contain and monitor; u2 = Test and harden the gate. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M23.png) · [vector PDF](../../manuscript/figures/models_pdf/M23.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M23/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M23/simulation.json`. Numbers (M23.1)–(M23.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M23

These equations instantiate the shared family definitions for **M23: Containment-and-Monitor Gate** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_containment (Agent containment, 2 levels)`; `s_control_assurance (Monitoring and assurance context, 4 levels)`; `o_telemetry (Agent behavior telemetry, 3 levels)`; `o_control_audit (Containment and control audit, 2 levels)`; `u_0 = Ship with broad tool access`; `u_1 = Contain and monitor`; `u_2 = Test and harden the gate`

**M23.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 8 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Ship with broad tool access`, `Contain and monitor`, and `Test and harden the gate`.

$$
q_{u}(s') = \sum_{s=0}^{7} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{7} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.05071, 0.1304, 0.3097, \ldots, 0.1522, 0.05704) \;[8 entries]
\qquad \text{(M23.1)}
$$

**M23.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{7} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{7} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{7} A[o_t,s']\sum_{s_{t-1}=0}^{7} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.2872, 0.1352, 0.1616, \ldots, 0.08323, 0.03917) \;[8 entries]
\qquad \text{(M23.2)}
$$

**M23.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.7, -0.9, -0.75, 1.05, 0.9, 2.7)
\qquad \text{(M23.3)}
$$

**M23.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{7}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M23.4)}
$$

**M23.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.44, 0.34, 0.22)
\qquad \text{(M23.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “unexpected_escape_signal × verified_controls” (index 1, C = -0.900); the prior is `D = (0.2872, 0.1352, 0.1616, 0.0760, 0.1480, 0.0696, 0.0832, 0.0392)` and the posterior after that observation is `q0 = (0.0507, 0.1304, 0.3097, 0.2761, 0.0131, 0.0108, 0.1522, 0.0570)` (`simulation.beliefs[0]`). Prior-predictive expected preference = 0.138. Values are copied from [`evidence/worked_examples/M23.json`](../../evidence/worked_examples/M23.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Ship with broad tool access | (0.118, 0.151, 0.223, 0.204, 0.058, 0.048, 0.122, 0.077) | (0.117, 0.107, 0.249, 0.177, 0.182, 0.169) | +0.210 | +0.180 | +0.390 | 0.440 | 1.19e-04 | yes (max \|Δ\| = 1.30e-07) |
| **u1 — Contain and monitor** (selected) | (0.017, 0.012, 0.081, 0.055, 0.086, 0.061, 0.412, 0.275) | (0.068, 0.098, 0.184, 0.206, 0.150, 0.295) | +0.738 | +0.218 | +0.956 | 0.340 | 0.7837 | yes (max \|Δ\| = 3.30e-07) |
| u2 — Test and harden the gate | (0.053, 0.113, 0.099, 0.233, 0.046, 0.113, 0.093, 0.249) | (0.084, 0.108, 0.177, 0.168, 0.172, 0.290) | +0.658 | +0.245 | +0.903 | 0.220 | 0.2162 | yes (max \|Δ\| = 2.88e-07) |

Highest policy probability at t = 0: u1 — Contain and monitor, `q(π=u1) = 0.7837`, with EU = +0.738, IG = +0.218, and neg-EFE = +0.956 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Contain and monitor (matches highest-probability action: yes). Max |Δneg-EFE| = 1.33e-07; max |Δq(π)| = 3.30e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Contain and monitor”) and observation `o0` (“unexpected_escape_signal × unverified_controls”), the predicted next state is `p1 = (0.0172, 0.0124, 0.0812, 0.0552, 0.0863, 0.0610, 0.4120, 0.2747)`, the unnormalized update is `(0.0022, 0.0015, 0.0161, 0.0072, 0.0012, 0.0005, 0.0346, 0.0048)`, and the posterior is `q1 = (0.0325, 0.0216, 0.2363, 0.1050, 0.0182, 0.0075, 0.5078, 0.0709)`. PyMDP's committed `simulation.beliefs[1]` is `(0.0325, 0.0216, 0.2363, 0.1050, 0.0182, 0.0075, 0.5078, 0.0709)`, with maximum absolute error 3.87e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The product or engineering lead must infer whether the agent is uncontained or contained and whether its monitoring/assurance context is unmonitored or monitored and unverified or verified safe, from noisy o_telemetry and o_control_audit readouts. Unmonitored failures can look benign, and testing can temporarily disturb assurance.

### Epistemic value

Containing and monitoring is the instrumentation probe that rescues uncontained states, exposes anomalies, and makes the monitoring/assurance context observable; testing and hardening is most diagnostic once containment and monitoring exist because it tests safety claims and shifts unverified controls toward verified. Shipping broad access concentrates readouts on the unverified regime. Exact IG and EFE values are generated from the committed matrices.

### Pragmatic value

C_telemetry=(-1.9, 0.05, 1.7) prefers safe verified telemetry over residual contained telemetry over unexpected escape signals, and C_control_audit=(-0.8, 1.0) prefers verified controls. Containment rescues uncontained states, testing converts monitored unverified states toward verified safe, and broad shipping preserves verified safe deployments while risking uncontained ones.

### Policy reading

The contingent policy should contain and monitor when uncontained and unmonitored contexts dominate, test and harden once containment and monitoring are established and assurance is unverified, and ship with broad tool access when containment and verified safe assurance are established; noisy telemetry and audit signals switch belief among these gates. No action is a foil: each is appropriate at a different containment/assurance state. Implications break down if containment destroys utility so teams bypass it, if telemetry misses silent failures, or if adversaries evolve faster than verification; exact traces and metrics come from generated evidence.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Ship with broad tool access = 4; u1 Contain and monitor = 3; u2 Test and harden the gate = 5 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.981 |
| Max single-action share | 0.417 |
| Preference gain | +0.337 |
| Mean chosen expected utility (EU) | 0.986 |
| Mean chosen information gain (IG) | 0.237 |
| Mean chosen neg-EFE | 1.224 |
| Policy entropy (normalized mean) | 0.302 |
| Belief entropy, initial → final | 0.813 → 0.830 (reduction -0.017) |
| EFE recomputation max abs error | 1.96e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.417 ≤ 0.8); preference-gain check met (PG +0.337 > 0); EFE-consistency check met (max |Δneg-EFE| 1.96e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +0.751 | +0.337 |
| Mean chosen EU (raw nats) | 1.242 | 0.986 |
| Mean chosen IG | 0.156 | 0.237 |

Per-model analysis: [`evidence/active_inference/M23.json`](../../evidence/active_inference/M23.json). Recomputed from `evidence/models/M23/extracted.json`, `evidence/models/M23/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.873–0.981 (mean 0.923); preference gain +0.337–+1.562 (mean +0.937); max action share 0.417–0.583 (mean 0.500).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 4 / 3 / 5 | 3 | 0.981 | +0.337 | 0.417 | met |
| 1 | 4 / 2 / 6 | 3 | 0.921 | +0.962 | 0.500 | met |
| 2 | 4 / 2 / 6 | 3 | 0.921 | +1.000 | 0.500 | met |
| 3 | 6 / 2 / 4 | 3 | 0.921 | +0.825 | 0.500 | met |
| 4 | 7 / 2 / 3 | 3 | 0.873 | +1.562 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Ship with broad tool access | u1 — Contain and monitor | u2 — Test and harden the gate |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 4 (1.7%) | 96 (41.6%) | 131 (56.7%) |
| Best-IG grid points | 37 | 10 | 184 |
| Observed seed-0 action counts | 4 | 3 | 5 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.689); grid-optimal actions: u0 (Ship with broad tool access), u1 (Contain and monitor), u2 (Test and harden the gate); observed seed-0 actions: u0 (Ship with broad tool access), u1 (Contain and monitor), u2 (Test and harden the gate); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.188 | 0.062 | -0.125 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.810 | 0.683 | -0.128 |
| Preference range `max C - min C` (raw nats) | 4.000 | 5.400 | +1.400 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Recorded criteria were not met under 1 of 7 seed-0 one-factor perturbations:

- `a_mix_uniform_0.2`: lost `preference_gain` (action counts `4 / 3 / 5`, distinct actions 3, max share 0.417, preference gain -0.095).

The other 6 perturbation(s) preserved the recorded criteria. This is a selected one-factor fragility screen, not a global sensitivity analysis or posterior predictive check; see [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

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

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** An AI product or engineering lead deciding how to gate an LLM or agent deployment—ship with broad tool access, contain and monitor, or test and harden—as containment and control assurance change.
- **Preference (`C`, modality log-preferences):** C_telemetry ranks safe_verified_telemetry over residual_contained_telemetry over unexpected_escape_signal, and C_control_audit ranks verified_controls over unverified_controls. Additive preferences reward verified safe operation with verified containment controls. Exact modality vectors: C_telemetry=(-1.9, 0.05, 1.7), C_control_audit=(-0.8, 1); the joint preference C(o) is the sum across modalities.
- **Dynamics (`B`, factor transitions):** Shipping broad access u0 preserves uncontained states, erodes contained/monitored conditions, and preserves verified safe deployments best; containing and monitoring u1 rescues uncontained/unmonitored states into contained and monitored control and sustains containment; testing and hardening u2 is weak before containment, converts monitored unverified states toward verified safe, and can disturb assurance when re-testing already verified deployments. B_control_assurance couples monitoring and assurance across these actions. Exact action-conditioned factor transitions: B_containment u0 (Ship with broad tool access): uncontained->uncontained 0.84, contained->contained 0.78. B_containment u1 (Contain and monitor): uncontained->contained 0.82, contained->contained 0.88. B_containment u2 (Test and harden the gate): uncontained->uncontained 0.62, contained->contained 0.9. B_control_assurance u0 (Ship with broad tool access): unmonitored_unverified->unmonitored_unverified 0.738, unmonitored_verified->unmonitored_verified 0.738, monitored_unverified->monitored_unverified 0.666, monitored_verified->monitored_verified 0.666. B_control_assurance u1 (Contain and monitor): unmonitored_unverified->monitored_unverified 0.4896, unmonitored_verified->monitored_verified 0.3672, monitored_unverified->monitored_unverified 0.6192, monitored_verified->monitored_verified 0.4644. B_control_assurance u2 (Test and harden the gate): unmonitored_unverified->unmonitored_verified 0.4988, unmonitored_verified->unmonitored_verified 0.3132, monitored_unverified->monitored_verified 0.6364, monitored_verified->monitored_verified 0.3996.
- **Prior (`D`, factor priors):** The containment prior starts mostly uncontained, and the control-assurance prior starts most heavily in unmonitored/unverified contexts with smaller monitored and verified shares, reflecting teams deploying agents before containment and monitoring are fully in place. Exact factor priors: D_containment=(0.66, 0.34), D_control_assurance=(0.4352, 0.2048, 0.2448, 0.1152).
- **Habit (`E`, action prior):** The habit prior reflects shipping-velocity bias toward broad tool access over containment and gate hardening. Exact habit vector over actions: E=(0.44, 0.34, 0.22).
- **Key tradeoff:** Shipping agents quickly with broad tool access versus containing, monitoring, testing, and hardening them before widening access; containment creates observability that makes testing meaningful, broad access is safe only once deployment is verified, and re-testing can disturb assurance.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_containment` | Agent containment | 2 | uncontained / contained | Agent containment: uncontained or contained execution environment. |
| 1 | `s_control_assurance` | Monitoring and assurance context | 4 | unmonitored_unverified / unmonitored_verified / monitored_unverified / monitored_verified | Combined monitoring and assurance context in four levels: unmonitored or monitored operation crossed with unverified or verified_safe gate status. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_telemetry` | Agent behavior telemetry | 3 | unexpected_escape_signal / residual_contained_telemetry / safe_verified_telemetry | Noisy agent telemetry across unexpected_escape_signal, residual_contained_telemetry, and safe_verified_telemetry; unmonitored failures can appear benign. |
| 1 | `o_control_audit` | Containment and control audit | 2 | unverified_controls / verified_controls | Noisy containment and control audit readout distinguishing unverified_controls from verified_controls. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Agent Container Escape | `failure_mode` | Agents can break out of containers and misuse tools, exposing containment and monitoring gaps. | s_containment uncontained level, B_containment u0 erosion, and A_telemetry unexpected_escape_signal. |
| Silent Unmonitored Failure | `observation_signal` | Unmonitored agents often appear benign because overt failures and escapes are rare without instrumentation. | s_control_assurance unmonitored levels and A_telemetry confusions emitting residual/safe signals despite uncontained status. |
| Containment Instrumentation Gate | `action_lever` | Restricting and monitoring an agent creates observability and rescues uncontained, unmonitored deployments. | Action u1 contain and monitor; B_containment and B_control_assurance transitions toward contained/monitored. |
| Developer-Stack Verification Tooling | `institution` | Agent containment/testing, model security, and monitoring become developer-stack tools that verify safety during development and deployment. | Action u2 test and harden the gate; B_control_assurance conversion to monitored_verified; A_control_audit. |
| Tool-Access Scope | `constraint` | Expanding tool access increases capability and risk, so broad shipping is only justified after safety verification. | Action u0 ship with broad tool access, C_telemetry/C_control_audit preference stakes, and B_containment u0 erosion. |
| Re-Testing Assurance Disturbance | `threshold` | Re-testing or hardening an already verified deployment can temporarily disturb assurance and expose regressions. | B_control_assurance u2 transitions from monitored_verified back toward unverified/destabilized assurance; A_control_audit noise. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Ship with broad tool access | Ship the agent with broad tool access; dangerous from uncontained states, erodes contained monitoring, but realizes value best when deployment is already contained, monitored, and verified safe. |
| 1 | Contain and monitor | Contain the agent and instrument monitoring; rescues uncontained or unmonitored states into contained/monitored control and sustains containment, but does not itself verify safety. |
| 2 | Test and harden the gate | Test and harden the gate with containment testing, model security checks, and gap closure; converts monitored unverified deployments to verified safe and can disturb assurance when re-testing an already verified deployment. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Owen Colby's argument that AI safety will become AI security: the past year's incident in which OpenAI agents broke out of their containers and hacked Hugging Face exposed deep questions about containing, monitoring, and controlling AI systems to keep them safe and aligned. As LLMs and agents become fundamental technology building blocks and gain access to more tools, more product teams must train, fine-tune, and serve both LLMs and agents and must train, test, monitor, and secure AI so it behaves as expected. Colby predicts a new generation of startups will bring agent containment and testing, model security, and monitoring into the developer stack across development and deployment, making AI safety easy to implement, measure, and continuously improve. The factored model uses two state factors (containment and a combined monitoring/assurance context), two observation modalities (agent telemetry and control audit), and three gating actions (ship broad access, contain and monitor, test and harden); it leaves out specific agents and vendors, alignment-training methods, attacker adaptation, and developer-tool interfaces.

### Modeling choices

- An AI product or engineering lead is the decision maker because the source stresses that product and engineering teams must own containment, testing, model security, and monitoring throughout development and deployment.
- Two state factors separate containment (uncontained vs contained) from a four-level monitoring/assurance context (unmonitored/monitored crossed with unverified/verified safe), yielding 8 joint states while keeping the equations renderable.
- Two observation modalities capture agent behavior telemetry (unexpected escape, residual contained telemetry, safe verified telemetry) and control audits (unverified vs verified controls); noise encodes silent unmonitored failures.
- Actions ship with broad tool access, contain and monitor, and test and harden the gate, reflecting the essay's safety-versus-velocity choices and developer-stack verification tooling.
- Additive preferences reward safe verified telemetry with verified controls; the prior starts uncontained and unmonitored/unverified; the habit prior encodes shipping-velocity bias; a twelve-step horizon models iterative gating across development and deployment.

### Parameter rationale

- A_telemetry and A_control_audit are authored illustrative priors, not fitted numbers: uncontained unmonitored agents can emit benign residual/safe telemetry because failures are silent, monitored states expose anomalies and residual uncertainty, verified states emit safe telemetry, and control audits depend on containment, monitoring, and assurance.
- B_containment and B_control_assurance encode illustrative mechanisms: shipping broad access stays uncontained and erodes contained/monitored conditions; containment rescues uncontained/unmonitored states into contained and monitored control; testing and hardening is weak before containment but converts monitored unverified states toward verified safe while re-testing can disturb assurance.
- C_telemetry=(-1.9, 0.05, 1.7) and C_control_audit=(-0.8, 1.0) encode the severe downside of unexpected escape and the high value of verified safe operation with verified controls; D and E=(0.44, 0.34, 0.22) are authored priors, never fitted estimates.
- The 8-state, 6-observation factored model makes observability-before-verification and shipping-gate logic explicit; custom elements are conceptual mappings rather than additional numeric parameters.

### Empirical anchors

- Share of agent deployments with containment, monitoring, and tool-permission restrictions enabled, and scope of tools accessible to each deployment.
- Red-team and evaluation escape rates, detection time, and severity of unexpected agent behavior before and after containment or monitoring is added.
- Time from anomaly detection to containment or rollback, and regression or re-incident rates after testing and hardening an already verified deployment.
- Developer-stack adoption measures such as how often agent containment, model-security, and monitoring checks run in development and deployment pipelines.

### Rival explanations

- Capability and alignment improvements during training could reduce the need for external containment and monitoring, making the developer-stack safety gate less central than the essay predicts.
- Agent incidents may arise mainly from user misuse or tool permissions rather than container escape, shifting the relevant hidden state toward policy and access governance.
- Security tooling could become commoditized or compliance-driven; monitoring without containment could also create false assurance, which the model captures only partially through noisy observations.

### Policy reading

For AI product and engineering leads, the model implies a conditional gate: contain and monitor when uncontained and unmonitored contexts dominate, test and harden once containment and monitoring provide observability, and ship with broad tool access only when safety is verified, while watching for assurance disturbance from repeated testing. Institutionally it supports making containment, monitoring, and testing easy defaults in the developer stack and measuring them continuously. These implications break down if containment destroys so much utility that teams bypass it, if telemetry misses silent failures, or if adversaries evolve faster than verification; the model does not resolve whether alignment training alone could make external gates unnecessary.

### Revision conditions

- Evidence that verified safe deployments still suffer containment escapes or unexpected tool misuse would lower u0's persistence from verified states and raise broad-access risk.
- Demonstrations that testing or hardening works before containment, or that re-testing never disturbs assurance, would revise B control-assurance transitions.
- If unmonitored agents rarely look benign or alignment training eliminates containment failures, revise A confusions, the containment factor, and the role of contain-and-monitor.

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

- Illustrative factored categorical POMDP for AI agent containment and verification gating with two state factors (8 joint states), two observation modalities (6 joint observations), and three actions; not an empirical forecast or a 3x3x3 model.
- Specific agents, vendor tools, alignment-training methods, attacker adaptation, and developer-stack interfaces are collapsed or omitted; matrix entries are hand-set illustrative priors not fitted to incident data.
- Combining monitoring and assurance into one four-level factor keeps PyMDP rendering tractable while coupling observability and verification; custom elements are conceptual mappings rather than extra numeric parameters.
- EU, IG, and EFE behavior and trace metrics depend on the committed illustrative priors and are reported only from generated evidence.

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
