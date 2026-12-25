<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M11 — The agentic watercooler engineers serendipity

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
| Code | `M11` |
| Number | 11 |
| GNN model name | Engineered Serendipity Broker |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | The Company That Learns |
| Title | The agentic watercooler engineers serendipity |
| Contributors | Maggie Hsu |
| Contributor team | Frontier |
| Source heading | Maggie Hsu, Frontier: The agentic watercooler engineers serendipity |
| Source | [source anchor](https://www.a16z.news/i/229501557/maggie-hsu-frontier-the-agentic-watercooler-engineers-serendipity) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 11 (M11) — Engineered Serendipity Broker: six-panel evidence figure](../../manuscript/figures/models/M11.png)

**Model 11 (M11) — Engineered Serendipity Broker.** Six-panel evidence figure for the Big Idea “The agentic watercooler engineers serendipity” (Maggie Hsu; The Company That Learns), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M11/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Narrow retrieval loop; s1 = Loose shared-space exposure; s2 = Fruitful unexpected connection; o0 = Exact echo only; o1 = Adjacent half-relevant signal; o2 = Unexpected fruitful connection; u0 = Direct precision retrieval (status-quo foil); u1 = Fuzzy adjacent search; u2 = Release into watercooler space. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M11.png) · [vector PDF](../../manuscript/figures/models_pdf/M11.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M11/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M11/simulation.json`. Numbers (M11.1)–(M11.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M11

These equations instantiate the shared family definitions for **M11: Engineered Serendipity Broker** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Narrow retrieval loop`; `s_1 = Loose shared-space exposure`; `s_2 = Fruitful unexpected connection`; `o_0 = Exact echo only`; `o_1 = Adjacent half-relevant signal`; `o_2 = Unexpected fruitful connection`; `u_0 = Direct precision retrieval (status-quo foil)`; `u_1 = Fuzzy adjacent search`; `u_2 = Release into watercooler space`

**M11.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Direct precision retrieval (status-quo foil)`, `Fuzzy adjacent search`, and `Release into watercooler space`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.301093, 0.59571, 0.103197)
\qquad \text{(M11.1)}
$$

**M11.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.62, 0.23, 0.15)
\qquad \text{(M11.2)}
$$

**M11.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.1, 0.2, 2.4)
\qquad \text{(M11.3)}
$$

**M11.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M11.4)}
$$

**M11.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.42, 0.34, 0.24)
\qquad \text{(M11.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Adjacent half-relevant signal” (index 1, C = +0.200); the prior is `D = (0.6200, 0.2300, 0.1500)` and the posterior after that observation is `q0 = (0.3011, 0.5957, 0.1032)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.697. Values are copied from [`evidence/worked_examples/M11.json`](../../evidence/worked_examples/M11.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Direct precision retrieval (status-quo foil) | (0.544, 0.345, 0.111) | (0.521, 0.305, 0.174) | -0.616 | +0.335 | -0.281 | 0.420 | 5.40e-08 | yes (max \|Δ\| = 9.47e-08) |
| u1 — Fuzzy adjacent search | (0.206, 0.488, 0.306) | (0.271, 0.389, 0.340) | +0.323 | +0.341 | +0.664 | 0.340 | 0.1610 | yes (max \|Δ\| = 1.79e-07) |
| **u2 — Release into watercooler space** (selected) | (0.245, 0.350, 0.405) | (0.286, 0.322, 0.392) | +0.406 | +0.383 | +0.789 | 0.240 | 0.8390 | yes (max \|Δ\| = 1.40e-07) |

Highest policy probability at t = 0: u2 — Release into watercooler space, `q(π=u2) = 0.8390`, with EU = +0.406, IG = +0.383, and neg-EFE = +0.789 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Release into watercooler space (matches highest-probability action: yes). Max |Δneg-EFE| = 9.47e-08; max |Δq(π)| = 1.79e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Release into watercooler space”) and observation `o0` (“Exact echo only”), the predicted next state is `p1 = (0.2450, 0.3500, 0.4050)`, the unnormalized update is `(0.2058, 0.0595, 0.0202)`, and the posterior is `q1 = (0.7207, 0.2084, 0.0709)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7207, 0.2084, 0.0709)`, with maximum absolute error 5.59e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The serendipity broker must infer whether the agent is confined to a narrow retrieval loop (s[0]), circulating in loose shared-space exposure (s[1]), or in a fruitful unexpected connection (s[2]), observing only noisy readouts: exact echo only (o[0]), an adjacent half-relevant signal (o[1]), or an unexpected fruitful connection (o[2]). An adjacent match may be useful or noise, so the environment state is uncertain.

### Epistemic value

Fuzzy search and watercooler release expose the agent to adjacent signals that can be mistaken for genuine cross-context matches, and in these matrices watercooler release u[2] has the widest predicted-state spread and is information-gain-maximal on most of the simplex (169 of 231 grid beliefs; mean IG 0.375 vs 0.338 for the precision foil u[0] and 0.329 for fuzzy search u[1]). Fuzzy search u[1] has the lowest mean IG and is selected for pragmatic reasons; precision foil u[0] is never chosen and is never optimal on the 21x21 grid (0 of 231 beliefs).

### Pragmatic value

C = (-2.1, 0.2, 2.4) prefers unexpected fruitful connection o[2] over an adjacent signal o[1] and an exact echo o[0]. Fuzzy search u[1] has the highest expected utility from narrow s[0] (-0.03 vs -0.70 for release and -1.23 for precision), watercooler release u[2] from loose exposure s[1] (+0.96 vs +0.45 for fuzzy search), and fuzzy search u[1] again around a fruitful s[2] (+0.63 vs +0.44 for release), while precision-only retrieval is pragmatically dominated.

### Policy reading

Design intent: at prior D the policy assigns about 0.99 probability to fuzzy adjacent search u[1], moves to watercooler release u[2] once loose exposure s[1] is credible, and returns to fuzzy search u[1] around a fruitful connection s[2] or when release fades the connection; the precision-only foil u[0] is intended never to be selected and is dominated in every region of the belief simplex. Observed seed-0 rollout: the first observation shifts belief toward loose exposure, so the trace opens with u[2] and alternates between release and fuzzy search (counts [0,7,5], maximum share 0.58); u[0] is never selected. Across seeds 0-4 every rollout passes with only the two serendipity levers (u[0] = 0 and maximum share between 0.58 and 0.67); this is explicitly an effectively two-action model because the third action is an illustrative dominated status-quo foil, not a genuine third strategy.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Direct precision retrieval (status-quo foil) = 0; u1 Fuzzy adjacent search = 7; u2 Release into watercooler space = 5 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.618 |
| Max single-action share | 0.583 |
| Preference gain | +0.864 |
| Mean chosen expected utility (EU) | 0.486 |
| Mean chosen information gain (IG) | 0.327 |
| Mean chosen neg-EFE | 0.814 |
| Policy entropy (normalized mean) | 0.269 |
| Belief entropy, initial → final | 0.823 → 0.498 (reduction +0.326) |
| EFE recomputation max abs error | 2.61e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.864 > 0); EFE-consistency check met (max |Δneg-EFE| 2.61e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +1.163 | +0.864 |
| Mean chosen EU (raw nats) | 1.388 | 0.486 |
| Mean chosen IG | 0.241 | 0.327 |

Per-model analysis: [`evidence/active_inference/M11.json`](../../evidence/active_inference/M11.json). Recomputed from `evidence/models/M11/extracted.json`, `evidence/models/M11/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.579–0.618 (mean 0.603); preference gain +0.689–+2.180 (mean +1.210); max action share 0.583–0.667 (mean 0.617).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 7 / 5 | 2 | 0.618 | +0.864 | 0.583 | met |
| 1 | 0 / 4 / 8 | 2 | 0.579 | +1.064 | 0.667 | met |
| 2 | 0 / 5 / 7 | 2 | 0.618 | +0.689 | 0.583 | met |
| 3 | 0 / 4 / 8 | 2 | 0.579 | +1.255 | 0.667 | met |
| 4 | 0 / 7 / 5 | 2 | 0.618 | +2.180 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Direct precision retrieval (status-quo foil) | u1 — Fuzzy adjacent search | u2 — Release into watercooler space |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 149 (64.5%) | 82 (35.5%) |
| Best-IG grid points | 47 | 15 | 169 |
| Observed seed-0 action counts | 0 | 7 | 5 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.592); grid-optimal actions: u1 (Fuzzy adjacent search), u2 (Release into watercooler space); observed seed-0 actions: u1 (Fuzzy adjacent search), u2 (Release into watercooler space); unused in seed 0: u0 (Direct precision retrieval (status-quo foil)); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.247 | 0.192 | -0.056 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.742 | 0.575 | -0.167 |
| Preference range `max C - min C` (raw nats) | 4.700 | 4.500 | -0.200 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Agents built for precise retrieval need their own version of engineered serendipity—fuzzy search and shared spaces like an agentic watercooler where information spreads loosely from agent to agent—so that unexpected yet fruitful encounters can happen by design.

### Request or prediction

Maggie Hsu expects that in 2027 agent serendipity will be designed into agent systems through fuzzy search for agents and shared spaces where information spreads loosely from agent to agent instead of only through direct requests.

### Source excerpt

> In 2027, I expect we’ll see agent serendipity by design: something like “fuzzy search” for agents, and shared spaces where information spreads loosely from agent to agent instead of only through direct requests.

Source: [Maggie Hsu, Frontier: The agentic watercooler engineers serendipity](https://www.a16z.news/i/229501557/maggie-hsu-frontier-the-agentic-watercooler-engineers-serendipity) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Current agents are built for precision and retrieve exactly what they were asked for, which surfaces no unexpected context.
2. Creative ideas often come from tacit context and imperfect matches such as an adjacent result or a half-relevant conversation.
3. As agents work on our behalf and talk mostly to other agents, nothing in their current design ensures they encounter anything they were not looking for.
4. Adding fuzzy search and shared spaces lets information spread loosely from agent to agent, creating conditions for chance encounters without dictating their outcome.
5. Those unexpected yet fruitful encounters lead agents to new things.

### Bottleneck

Current agent designs optimize for precise retrieval and direct requests, so nothing in their interaction environments ensures accidental exposure to adjacent, half-relevant information that sparks new ideas, and open sharing must avoid drowning agents in noise.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An agentic serendipity broker (a routing layer or shared-space platform) deciding how to expose an agent's request to adjacent information and shared spaces.
- **Preference (`C`):** C = (-2.1, 0.2, 2.4) favors fruitful serendipity: o[2] (unexpected fruitful connection) is most preferred, o[1] (adjacent half-relevant signal) is intermediate, and o[0] (exact echo only) is least preferred.
- **Dynamics (`B`):** Direct precision retrieval u[0] keeps or returns the agent to the narrow retrieval loop s[0] (0.82 from s[0]) and collapses loose exposure or fruitfulness (0.44 to s[0] from s[1]); it is an illustrative dominated foil. Fuzzy adjacent search u[1] is the strongest path from narrow s[0] into loose exposure s[1] (0.64 from s[0]), gives partial progress from exposure toward fruition (0.38), and is best around an existing fruitful connection s[2] (0.42 stays s[2], 0.44 to s[1]). Release into the shared watercooler u[2] is weak from narrow s[0] (0.58 stays s[0]), is the strongest path from loose exposure s[1] to fruitful connection s[2] (0.56), and lets an unmaintained connection fade back toward s[1]/s[0] (0.38 to s[1], 0.22 to s[0]).
- **Prior (`D`):** D = (0.62, 0.23, 0.15) starts with most mass on the narrow retrieval loop s[0], matching the claim that most agents today are built for precision and retrieve exactly what they were asked for, while allowing uncertainty over loose exposure and fruitful connection.
- **Key tradeoff:** Precise, predictable retrieval that answers the stated request versus fuzzy search and loose agent-to-agent watercooler exposure where unexpected encounters may be fruitful but are less controlled; precision-only retrieval is retained only as an illustrative status-quo foil.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Narrow retrieval loop | The agent is confined to precise, direct responses to its stated request and sees nothing adjacent or unexpected. |
| 1 | Loose shared-space exposure | The agent is circulating in fuzzy search results or a shared watercooler space and encountering adjacent, half-relevant context. |
| 2 | Fruitful unexpected connection | An unexpected yet relevant piece of tacit context or conversation has surfaced and led the agent toward a new idea. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Exact echo only | Retrieval returns only what was directly requested, with no novel or adjacent signal. |
| 1 | Adjacent half-relevant signal | An imperfect match, adjacent result, or loosely shared note appears with uncertain usefulness. |
| 2 | Unexpected fruitful connection | A cross-context match or conversation produces something genuinely new and useful for the task. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Direct precision retrieval (status-quo foil) | The essay's status-quo retrieval mode, treated here as an illustrative dominated foil: answer the request by fetching exactly what was asked for, which surfaces no adjacent or unexpected context. |
| 1 | Fuzzy adjacent search | Use fuzzy search to surface adjacent and imperfectly matched information related to the request. |
| 2 | Release into watercooler space | Let information spread loosely from agent to agent in a shared space where unexpected conversations can occur. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `agent_context_profile` | `information` | Tacit context about the requesting agent's work, interests, and recent interactions that can seed adjacent matches. |
| `shared_space_signal` | `attention` | Loose items circulating in a shared agent space, such as half-relevant conversations or adjacent results, treated as observations. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `serendipity_routing_decision` | `option` | Three-level routing signal (direct precision retrieval status-quo foil, fuzzy adjacent search, watercooler release) describing how an agent request is exposed to information. |
| `serendipitous_match_outcome` | `outcome` | Whether a routing choice produced an unexpected yet fruitful connection, usable for downstream agent planning or evaluation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Agents using fuzzy search and shared watercooler spaces surface useful adjacent information and generate novel ideas or conversations at higher rates than precision-only retrieval.
- **Failure signal:** Agents remain confined to exact retrieval, serendipitous encounters never arise in agent-to-agent interaction, or loose sharing only floods agents with irrelevant noise.
- **Observable metrics:**
  - rate of novel, useful matches per agent request
  - share of tasks that incorporate adjacent or cross-context information
  - agent engagement in shared spaces versus direct requests
  - downstream idea or conversation yield from serendipitous matches

## Assumptions and limits

- This is a coarse 3x3x3 illustrative categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of the thesis.
- Precision-only retrieval u[0] is retained only as an illustrative dominated status-quo foil; it is never optimal on the 21x21 belief simplex and is not selected in any seeds 0-4 rollout, so the model effectively has two strategic levers (fuzzy search and watercooler release).
- The essay's caution that unexpected encounters can be for better and for worse is represented only by an intermediate, less-preferred adjacent-signal observation; noise, harm, and long-horizon judgment of whether an encounter was fruitful are not separately modeled.
- In this v3 remediation, A, B, C, D, and E are hand-set illustrative priors designed so fuzzy search and watercooler release are state-contingent; the recorded robustness checks cover seeds 0-4 at horizon 12 under a sharp gamma=16 horizon-1 policy, not measured retrieval or serendipity rates.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M11/extracted.json`](../../evidence/models/M11/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M11/simulation.json`](../../evidence/models/M11/simulation.json)
- Model evidence summary: [`evidence/models/M11/summary.json`](../../evidence/models/M11/summary.json)
- Active-inference analysis: [`evidence/active_inference/M11.json`](../../evidence/active_inference/M11.json)
- Worked two-step example: [`evidence/worked_examples/M11.json`](../../evidence/worked_examples/M11.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
