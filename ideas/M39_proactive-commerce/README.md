<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M39 — Agents and devices unlock ‘proactive commerce’: buy before you ask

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
| Code | `M39` |
| Number | 39 |
| GNN model name | Pre-Intent Proactive Commerce |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | Agents and devices unlock ‘proactive commerce’: buy before you ask |
| Contributors | Noah Levine |
| Contributor team | Frontier |
| Source heading | Agents and devices unlock ‘proactive commerce’: buy before you ask |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--22) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 39 (M39) — Pre-Intent Proactive Commerce: six-panel evidence figure](../../manuscript/figures/models/M39.png)

**Model 39 (M39) — Pre-Intent Proactive Commerce.** Six-panel evidence figure for the Big Idea “Agents and devices unlock ‘proactive commerce’: buy before you ask” (Noah Levine; What We Buy, Watch, and Play), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M39/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_context_quality(3: sparse_telemetry/conflicting_signals/converged_evidence) × s_trust_consent(2: fragile_consent/granted_consent); o0–o5 = joint observations over o_multimodal_need(3: no_clear_signal/plausible_candidate/matched_fit) × o_consent_backlash(2: no_backlash/privacy_backlash); u0 = Wait for explicit request; u1 = Suggest from device signals; u2 = Buy proactively. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M39.png) · [vector PDF](../../manuscript/figures/models_pdf/M39.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M39/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M39/simulation.json`. Numbers (M39.1)–(M39.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M39

These equations instantiate the shared family definitions for **M39: Pre-Intent Proactive Commerce** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_context_quality (Context quality, 3 levels)`; `s_trust_consent (Trust and consent, 2 levels)`; `o_multimodal_need (Multimodal need readout, 3 levels)`; `o_consent_backlash (Consent backlash readout, 2 levels)`; `u_0 = Wait for explicit request`; `u_1 = Suggest from device signals`; `u_2 = Buy proactively`

**M39.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Wait for explicit request`, `Suggest from device signals`, and `Buy proactively`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.656178, 0.225847, 0.0933138, 0.0160732, 0.00818542, 0.00040183)
\qquad \text{(M39.1)}
$$

**M39.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.319, 0.261, 0.154, 0.126, 0.077, 0.063)
\qquad \text{(M39.2)}
$$

**M39.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-1.25, -2.85, 0.75, -0.85, 2.25, 0.65)
\qquad \text{(M39.3)}
$$

**M39.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M39.4)}
$$

**M39.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.46, 0.32, 0.22)
\qquad \text{(M39.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “no_clear_signal × privacy_backlash” (index 1, C = -2.850); the prior is `D = (0.3190, 0.2610, 0.1540, 0.1260, 0.0770, 0.0630)` and the posterior after that observation is `q0 = (0.6562, 0.2258, 0.0933, 0.0161, 0.0082, 0.0004)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.601. Values are copied from [`evidence/worked_examples/M39.json`](../../evidence/worked_examples/M39.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Wait for explicit request** (selected) | (0.223, 0.162, 0.304, 0.222, 0.053, 0.037) | (0.300, 0.154, 0.307, 0.113, 0.103, 0.023) | -0.431 | +0.291 | -0.141 | 0.460 | 0.8385 | yes (max \|Δ\| = 3.69e-07) |
| u1 — Suggest from device signals | (0.264, 0.270, 0.177, 0.178, 0.057, 0.055) | (0.351, 0.172, 0.257, 0.087, 0.112, 0.021) | -0.543 | +0.322 | -0.221 | 0.320 | 0.1615 | yes (max \|Δ\| = 4.08e-07) |
| u2 — Buy proactively | (0.504, 0.201, 0.147, 0.056, 0.068, 0.024) | (0.398, 0.247, 0.179, 0.081, 0.075, 0.020) | -0.954 | +0.267 | -0.687 | 0.220 | 6.40e-05 | yes (max \|Δ\| = 1.28e-08) |

Highest policy probability at t = 0: u0 — Wait for explicit request, `q(π=u0) = 0.8385`, with EU = -0.431, IG = +0.291, and neg-EFE = -0.141 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Wait for explicit request (matches highest-probability action: yes). Max |Δneg-EFE| = 1.81e-07; max |Δq(π)| = 4.08e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Wait for explicit request”) and observation `o0` (“no_clear_signal × no_backlash”), the predicted next state is `p1 = (0.2232, 0.1617, 0.3037, 0.2219, 0.0525, 0.0369)`, the unnormalized update is `(0.1056, 0.0933, 0.0565, 0.0391, 0.0042, 0.0011)`, and the posterior is `q1 = (0.3522, 0.3114, 0.1885, 0.1303, 0.0140, 0.0035)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3522, 0.3114, 0.1885, 0.1303, 0.0140, 0.0035)`, with maximum absolute error 5.32e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The agent cannot observe whether device context is sparse, conflicting, or converged (s_context_quality) nor whether user trust is fragile or granted (s_trust_consent); it must infer both from asymmetric multimodal need readouts and consent backlash signals.

### Epistemic value

Information gain comes from moving between sparse/conflicting/converged context and fragile/granted consent: suggestions and waits that elicit user feedback separate plausible patterns from real needs and reveal trust, while premature buys produce informative mismatch/backlash at high pragmatic cost.

### Pragmatic value

C ranks matched_fit over plausible_candidate over no_clear_signal and no_backlash over privacy_backlash. Waiting clarifies sparse context, suggesting converts conflicting signals and builds consent, and buying matches needs only when context is converged and consent granted while risking backlash otherwise.

### Policy reading

The contingent policy implies designing cheap user-feedback loops and hard confirmation gates before autonomous buying, plus consent-preserving limits on repeated suggestions. These implications break down if privacy backlash is more persistent than one-step trust transitions, if returns are logistics-driven rather than inference-driven, or if discounts dominate purchase triggers.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Wait for explicit request = 1; u1 Suggest from device signals = 8; u2 Buy proactively = 3 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.750 |
| Max single-action share | 0.667 |
| Preference gain | +0.760 |
| Mean chosen expected utility (EU) | 0.117 |
| Mean chosen information gain (IG) | 0.390 |
| Mean chosen neg-EFE | 0.506 |
| Policy entropy (normalized mean) | 0.351 |
| Belief entropy, initial → final | 0.526 → 0.802 (reduction -0.276) |
| EFE recomputation max abs error | 2.65e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.667 ≤ 0.8); preference-gain check met (PG +0.760 > 0); EFE-consistency check met (max |Δneg-EFE| 2.65e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.667 (met) |
| Normalized action entropy | 0.000 | 0.750 |
| Preference gain (raw nats) | +0.742 | +0.760 |
| Mean chosen EU (raw nats) | 1.124 | 0.117 |
| Mean chosen IG | 0.300 | 0.390 |

Per-model analysis: [`evidence/active_inference/M39.json`](../../evidence/active_inference/M39.json). Recomputed from `evidence/models/M39/extracted.json`, `evidence/models/M39/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.618–0.790 (mean 0.713); preference gain +0.535–+1.960 (mean +0.963); max action share 0.583–0.750 (mean 0.667).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 1 / 8 / 3 | 3 | 0.750 | +0.760 | 0.667 | met |
| 1 | 1 / 9 / 2 | 3 | 0.657 | +0.535 | 0.750 | met |
| 2 | 1 / 8 / 3 | 3 | 0.750 | +0.926 | 0.667 | met |
| 3 | 2 / 8 / 2 | 3 | 0.790 | +0.635 | 0.667 | met |
| 4 | 0 / 5 / 7 | 2 | 0.618 | +1.960 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Wait for explicit request | u1 — Suggest from device signals | u2 — Buy proactively |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 77 (33.3%) | 141 (61.0%) | 13 (5.6%) |
| Best-IG grid points | 16 | 104 | 111 |
| Observed seed-0 action counts | 1 | 8 | 3 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.755); grid-optimal actions: u0 (Wait for explicit request), u1 (Suggest from device signals), u2 (Buy proactively); observed seed-0 actions: u0 (Wait for explicit request), u1 (Suggest from device signals), u2 (Buy proactively); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.169 | 0.149 | -0.020 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.664 | 0.582 | -0.083 |
| Preference range `max C - min C` (raw nats) | 4.400 | 5.100 | +0.700 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Once AI agents receive rich context from wearables, cameras, fridges, and other devices, shopping can begin before a person searches, and people may adopt data-capturing devices because they make their agents more effective.

### Request or prediction

The contributor predicts that in 2027 people may more willingly embrace devices and modalities that capture data because better-informed agents are more effective, unlocking proactive commerce in which purchases start from device observations and inferred needs rather than expressed intent.

### Source excerpt

> Once an agent can get all those signals, then the shopping can start before anyone goes searching. Call it “proactive commerce”: A wearable picks up a change in skin or sleep and suggests a product to address it.

Source: [Agents and devices unlock ‘proactive commerce’: buy before you ask](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--22) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Wearables, smart glasses, smart mirrors, in-home cameras, and connected fridges give an agent a fuller picture of a person's body, home, habits, and wardrobe.
2. People weigh privacy concerns against the benefits of a better-informed agent, so the agent's effectiveness becomes the reason to adopt data-capturing devices.
3. With those signals, the agent infers needs and suggests or purchases products before anyone goes searching, starting from what the device observes.
4. As more purchases begin with an agent's recommendation, merchants adapt and brands gain an incentive to build bespoke, made-to-order products matched to personalized agent signals.

### Bottleneck

Getting enough rich, trusted context from devices for an agent to infer needs accurately before intent is expressed, while people weigh privacy concerns around data capture against the benefits of a more effective agent.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** A proactive shopping agent acting for a person decides among waiting for an explicit request, suggesting from device signals, or buying proactively.
- **Preference (`C`, modality log-preferences):** C_multimodal_need=(-1.6, 0.4, 1.9) ranks matched_fit above plausible_candidate above no_clear_signal, and C_consent_backlash=(0.35, -1.25) strongly prefers no_backlash over privacy_backlash; joint C sums both modality preferences.
- **Dynamics (`B`, factor transitions):** Two action-conditioned factors: B_context_quality (size 3) with u0 wait turning sparse to conflicting 0.54 but letting conflicting drift to sparse 0.44 and converged drift to conflicting 0.40/hold 0.42; u1 suggest converting conflicting to converged 0.44 while converging context fatigues (s2 0.26); u2 buy keeping sparse under-informed 0.76 and causing trust retreat from conflicting (sparse 0.31/converged 0.32). B_trust_consent (size 2) has wait preserve trust (fragile 0.72/granted 0.86), suggestion build consent from fragile (granted 0.42) but mildly fatigue granted (0.76), and proactive buying lock fragile consent (fragile 0.84) while partly risking granted consent (fragile 0.34).
- **Prior (`D`, factor priors):** D_context_quality=(0.58, 0.28, 0.14) starts mostly sparse because agents are only as good as their context; D_trust_consent=(0.55, 0.45) starts slightly fragile but open to consent, making joint prior product favor sparse/fragile states.
- **Habit (`E`, action prior):** E=(0.46, 0.32, 0.22) over wait/suggest/buy carries the chat-window habit of waiting for explicit requests, with suggestion second and proactive buying least habitual.
- **Key tradeoff:** Waiting avoids mismatch but lets device context go stale; suggesting elicits informative approval feedback in ambiguity but fatigues confirmed need; buying proactively executes only when context and consent converge, otherwise triggering mismatch and privacy backlash.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_context_quality` | Context quality | 3 | sparse_telemetry / conflicting_signals / converged_evidence | Quality of device-derived context: sparse or stale telemetry, rich but conflicting multi-modal signals from wearables/fridge/cameras/mirrors/wardrobe, or converging evidence that confirms a need. |
| 1 | `s_trust_consent` | Trust and consent | 2 | fragile_consent / granted_consent | Whether the person trusts the agent with data-capturing devices; privacy backlash or nagging suggestions can lock trust in a fragile state, while good feedback can grant or sustain consent. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_multimodal_need` | Multimodal need readout | 3 | no_clear_signal / plausible_candidate / matched_fit | Outcome/readout of the agent's inferred need: unclear or mismatched signal, a plausible product candidate, or a well-matched fit to body/home/habits. |
| 1 | `o_consent_backlash` | Consent backlash readout | 2 | no_backlash / privacy_backlash | Observed user reaction to data use or a proactive move: no backlash, or a privacy/trust backlash signal from overreach or nagging. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Device context mesh | `observation_signal` | Wearables, smart glasses, mirrors, in-home cameras, connected fridges, and wardrobe data jointly supply sleep, skin, inventory, room, and habit cues. | Mapped to s_context_quality levels and A_multimodal_need conditionals over (s_context_quality, s_trust_consent). |
| Privacy-consent calculus | `feedback` | People weigh privacy cost of data capture against a more effective agent, so a wrong proactive move can revoke trust and make future data sparse. | Mapped to s_trust_consent, B_trust_consent transitions, and o_consent_backlash with C_consent_backlash preference. |
| Proactive-timing window | `threshold` | A device signal is actionable only before someone searches; waiting too long makes rich context stale, while buying too early risks a mismatch. | Encoded in B_context_quality: u0 makes conflicting/converged states drift toward sparse, while u1/u2 move sparse states more slowly. |
| Suggestion fatigue | `failure_mode` | Repeated suggestions after a need is already confirmed feel nagging and erode confirmed context and consent. | Encoded in B_context_quality u1 converged column (s2 holds only 0.26) and B_trust_consent u1 granted column (granted holds 0.76). |
| Proactive purchase backlash | `failure_mode` | Buying on sparse or conflicting context triggers returns, mismatched products, and loss of trust in data capture. | Encoded in B_context_quality u2 sparse/conflicting columns and B_trust_consent u2 fragile column (fragile stays 0.84). |
| Bespoke merchant adaptation | `incentive` | As purchases start from agent signals, brands gain an incentive to build made-to-order goods matched to personalized signals. | Represented by the matched_fit outcome in A_multimodal_need and its top preference in C_multimodal_need; not a separate state factor. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Wait for explicit request | Hold off and wait for the person to search or state intent; safe when context is sparse but lets rich context and the proactive timing window go stale. |
| 1 | Suggest from device signals | Use device context to propose a product or reorder for approval; elicits confirming feedback in ambiguity but fatigues confirmed context and can strain consent. |
| 2 | Buy proactively | Execute a purchase from inferred need before explicit intent; well matched when context and consent converge, but risky mismatch and privacy backlash from thin or conflicting context. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

The essay predicts wearables, smart glasses, mirrors, cameras, and connected fridges will give shopping agents a fuller picture of body, home, habits, and wardrobe so people adopt data-capturing devices because agents become more effective despite privacy concerns, enabling proactive commerce (skin/sleep product suggestions, fridge reorders, fitting furniture) and incentives for bespoke made-to-order products. The factored model separates context quality from trust/consent and need readout from consent backlash. It abstracts heterogeneous devices into one context-quality factor, treats privacy cost as a single consent factor, and omits payments, household politics, data governance, and merchant redesign.

### Modeling choices

- Decision maker is the person's proactive shopping agent, matching the essay's claim that the agent rather than the device is the reason to adopt context-capturing hardware.
- Exactly two state factors separate context sufficiency (s_context_quality: sparse/conflicting/converged) from privacy trust (s_trust_consent: fragile/granted), giving 6 joint states and allowing proactive buys to fail through either poor context or consent backlash.
- Two observation modalities separate need fit (o_multimodal_need: no_clear_signal/plausible_candidate/matched_fit) from user reaction (o_consent_backlash: no_backlash/privacy_backlash), with A conditionals depending on both factors so trust changes signal clarity.
- Three actions wait, suggest, and buy are the levers implied by the essay's chat-window versus proactive-commerce contrast; both B factors are action-conditioned so each lever has context and trust side effects.
- C values matched need and no backlash while penalizing mismatch and backlash; D starts sparse and slightly fragile; E favors waiting; a 12-step horizon allows suggestion-purchase-replenishment cycles but not device-adoption trends.

### Parameter rationale

- A_multimodal_need and A_consent_backlash are authored illustrative priors, never fitted: sparse/fragile emits no_clear_signal 0.86 while sparse/granted drops to 0.74; converged/granted emits matched_fit 0.86 and no_backlash 0.96; consent backlash is more likely under fragile trust and sparse/conflicting context.
- B_context_quality and B_trust_consent are authored illustrative priors: wait clarifies sparse context (conflicting 0.54) but makes conflicting stale (sparse 0.44); suggestion converts conflicting to converged 0.44 but fatigues converged (converged holds only 0.26); proactive buying keeps sparse at 0.76 and leaves fragile consent 0.84 fragile.
- C_multimodal_need=(-1.6,0.4,1.9) and C_consent_backlash=(0.35,-1.25) are authored stakes encoding strong matched-purchase upside and privacy-backlash aversion; D and E encode the essay's under-informed start and chat-window habit; none are estimated from consumer data.
- The 12-step horizon is an authored convenience for observing suggestion feedback, purchase, and subsequent context/trust drift, not a measured adoption or replenishment cycle.

### Empirical anchors

- Device permission/adoption and retention rates for wearables, cameras, mirrors, and smart fridges, and whether adoption tracks perceived agent effectiveness.
- Suggestion acceptance, dismissal, and notification-mute rates, especially repeated suggestions after a confirmed purchase, to test suggestion fatigue.
- Return/refund rates, mismatch complaints, and privacy-permission revocations after proactive purchases from sparse versus converged context.
- Time from device signal to purchase versus explicit search, and share of agent-initiated or bespoke/agent-matched purchases.

### Rival explanations

- Proactive offers could succeed through discounts, persuasive targeting, or placement defaults rather than accurate latent-need inference; the model cannot distinguish these because both yield matched_fit readouts.
- Explicit search with privacy-preserving local rules may outperform proactive agents; the model omits sensor accuracy and regulatory constraints that could make under-informed states persistently dominant.
- Device adoption may be driven by standalone health or home-automation utility rather than agent effectiveness, breaking the essay's adoption loop since device adoption is not a state factor here.

### Policy reading

The contingent policy implies designing cheap user-feedback loops and hard confirmation gates before autonomous buying, plus consent-preserving limits on repeated suggestions. These implications break down if privacy backlash is more persistent than one-step trust transitions, if returns are logistics-driven rather than inference-driven, or if discounts dominate purchase triggers.

### Revision conditions

- If field telemetry shows proactive purchase acceptance no better than explicit search or mismatches concentrate in sparse context, retune A confusions and B/C stakes.
- If one false proactive buy causes persistent opt-out or regulatory complaint, extend s_trust_consent with lockout history or strengthen B_trust_consent backlash.
- If merchant bespoke manufacturing changes return rates or replenishment cycles, add a fulfillment state or revise converged-state drift.
- If device adoption decouples from agent effectiveness, model adoption as a coupled third factor or exogenous trend instead of treating context prior as fixed.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `device_context_signal` | `state` | Observation of sleep, diet, home, wardrobe, and fridge signals from wearables, glasses, mirrors, cameras, and connected appliances. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |
| `privacy_acceptance_signal` | `trust` | Observation of the person's willingness to adopt data-capturing devices and modalities in exchange for a more effective agent. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `proactive_purchase_action` | `option` | Three-level shopping action (wait, suggest, buy proactively) that merchant and assistant models can treat as an observation. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |
| `inferred_need_signal` | `market` | Personalized need signal inferred from device context that brands and merchants can use to adapt offerings and design. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** A growing share of purchases starts from device-observed context without an explicit search, device adoption rises because agents become more effective, and merchants and brands adapt with bespoke or made-to-order products matched to agent signals.
- **Failure signal:** Privacy concerns block adoption of data-capturing devices, proactive purchases are frequently mismatched or unwanted, and commerce remains initiated by explicit user search.
- **Observable metrics:**
  - share of purchases initiated by an agent before explicit search
  - adoption rate of wearables, cameras, smart fridges, and other context devices
  - acceptance and return rates for proactive suggestions and purchases
  - share of merchant offerings that are bespoke or made-to-order

## Assumptions and limits

- This is an illustrative factored categorical POMDP with exactly two state factors (joint states 6) and two observation modalities (joint observations 6), not a 3x3x3 model; it is a coarse formalization, not an empirical forecast or test of the thesis.
- Matrix entries are explicit authored illustrative priors chosen to encode the source's qualitative mechanisms and stakes, not fitted or estimated parameters from field data.
- The two-factor structure compresses several real mechanisms into levels and custom_elements; omitted feedback loops, institutions, and strategic actors are documented in custom_elements and scholarship.rival_explanations.
- All reported seed-0 rollout traces, action counts, preference gains, and multi-seed diagnostics come from seeded illustrative simulations of this model, not empirical measurements.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M39/extracted.json`](../../evidence/models/M39/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M39/simulation.json`](../../evidence/models/M39/simulation.json)
- Model evidence summary: [`evidence/models/M39/summary.json`](../../evidence/models/M39/summary.json)
- Active-inference analysis: [`evidence/active_inference/M39.json`](../../evidence/active_inference/M39.json)
- Worked two-step example: [`evidence/worked_examples/M39.json`](../../evidence/worked_examples/M39.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
