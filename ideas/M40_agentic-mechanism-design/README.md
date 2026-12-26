<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M40 — Mechanism design by agents becomes real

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
| Code | `M40` |
| Number | 40 |
| GNN model name | Agentic Marketplace Mechanism |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | Mechanism design by agents becomes real |
| Contributors | Pranav Garimidi |
| Contributor team | Frontier |
| Source heading | Mechanism design by agents becomes real |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--23) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 40 (M40) — Agentic Marketplace Mechanism: six-panel evidence figure](../../manuscript/figures/models/M40.png)

**Model 40 (M40) — Agentic Marketplace Mechanism.** Six-panel evidence figure for the Big Idea “Mechanism design by agents becomes real” (Pranav Garimidi; What We Buy, Watch, and Play), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M40/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (4 action slices u0–u3; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_channel_arch(3: legacy_blocked/rich_no_offers/agent_native) × s_disclosure_regime(2: opaque_unmanaged/rule_bound_reciprocal); o0–o5 = joint observations over o_market_fit(3: strained_interaction/partial_fit/well_run_market) × o_agent_conduct(2: gaming_or_withdrawal/reciprocal_negotiation); u0 = Treat agents as humans; u1 = Block or restrict agents; u2 = Deploy richer agent interface; u3 = Design agent-native mechanism with offer board. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M40.png) · [vector PDF](../../manuscript/figures/models_pdf/M40.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M40/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M40/simulation.json`. Numbers (M40.1)–(M40.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M40

These equations instantiate the shared family definitions for **M40: Agentic Marketplace Mechanism** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_channel_arch (Agent channel architecture, 3 levels)`; `s_disclosure_regime (Disclosure regime, 2 levels)`; `o_market_fit (Market fit readout, 3 levels)`; `o_agent_conduct (Agent conduct readout, 2 levels)`; `u_0 = Treat agents as humans`; `u_1 = Block or restrict agents`; `u_2 = Deploy richer agent interface`; `u_3 = Design agent-native mechanism with offer board`

**M40.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 4 actions are `Treat agents as humans`, `Block or restrict agents`, `Deploy richer agent interface`, and `Design agent-native mechanism with offer board`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.61947, 0.282862, 0.0774821, 0.00310837, 0.0169052, 0.000172687)
\qquad \text{(M40.1)}
$$

**M40.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.4836, 0.2964, 0.0992, 0.0608, 0.0372, 0.0228)
\qquad \text{(M40.2)}
$$

**M40.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-3, -0.3, -0.6, 2.1, 1.3, 4)
\qquad \text{(M40.3)}
$$

**M40.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M40.4)}
$$

**M40.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{3} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.34, 0.28, 0.22, 0.16)
\qquad \text{(M40.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “strained_interaction × gaming_or_withdrawal” (index 0, C = -3.000); the prior is `D = (0.4836, 0.2964, 0.0992, 0.0608, 0.0372, 0.0228)` and the posterior after that observation is `q0 = (0.6195, 0.2829, 0.0775, 0.0031, 0.0169, 0.0002)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.933. Values are copied from [`evidence/worked_examples/M40.json`](../../evidence/worked_examples/M40.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Treat agents as humans | (0.302, 0.201, 0.244, 0.157, 0.059, 0.037) | (0.340, 0.133, 0.218, 0.145, 0.063, 0.102) | -0.399 | +0.228 | -0.171 | 0.340 | 0.0025 | yes (max \|Δ\| = 7.42e-08) |
| u1 — Block or restrict agents | (0.229, 0.108, 0.391, 0.188, 0.056, 0.027) | (0.312, 0.137, 0.219, 0.163, 0.063, 0.106) | -0.261 | +0.221 | -0.040 | 0.280 | 0.0170 | yes (max \|Δ\| = 1.70e-07) |
| **u2 — Deploy richer agent interface** (selected) | (0.208, 0.228, 0.224, 0.239, 0.051, 0.051) | (0.293, 0.130, 0.202, 0.172, 0.064, 0.138) | -0.044 | +0.271 | +0.227 | 0.220 | 0.9578 | yes (max \|Δ\| = 1.80e-07) |
| u3 — Design agent-native mechanism with offer board | (0.210, 0.431, 0.086, 0.171, 0.035, 0.067) | (0.327, 0.131, 0.208, 0.146, 0.062, 0.126) | -0.251 | +0.264 | +0.013 | 0.160 | 0.0227 | yes (max \|Δ\| = 2.72e-07) |

Highest policy probability at t = 0: u2 — Deploy richer agent interface, `q(π=u2) = 0.9578`, with EU = -0.044, IG = +0.271, and neg-EFE = +0.227 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Deploy richer agent interface (matches highest-probability action: yes). Max |Δneg-EFE| = 2.72e-07; max |Δq(π)| = 1.80e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Deploy richer agent interface”) and observation `o0` (“strained_interaction × gaming_or_withdrawal”), the predicted next state is `p1 = (0.2084, 0.2276, 0.2237, 0.2392, 0.0506, 0.0505)`, the unnormalized update is `(0.1128, 0.0918, 0.0738, 0.0052, 0.0097, 0.0002)`, and the posterior is `q1 = (0.3844, 0.3127, 0.2516, 0.0176, 0.0331, 0.0006)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3844, 0.3127, 0.2516, 0.0176, 0.0331, 0.0006)`, with maximum absolute error 2.37e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The platform designer cannot observe s_channel_arch (legacy/rich/native) or s_disclosure_regime (opaque/rule-bound); it must infer mechanism quality and agent conduct from noisy market-fit and conduct readouts where legacy friction, hidden-offer hold-ups, and experimental churn overlap.

### Epistemic value

Information gain comes from testing interfaces and disclosure rules: observing agent conduct and market fit separates rule-bound reciprocal markets from gaming/opaque ones, while experiments with offer-board mechanisms reveal whether shared visibility works or churns.

### Pragmatic value

C rewards well-run markets with reciprocal conduct. Human-style and gated moves can open partial fit from legacy, richer interfaces consolidate rule-bound partial fit, and agent-native offer-board design sustains native/rule-bound states when belief and experimental evidence support it.

### Policy reading

The policy implies a staged institutional design: keep human-style or gated containment for chaotic legacy channels, use richer interfaces to consolidate rule-bound partial fit, and invest in shared offer-board mechanisms once partial/native beliefs support experimentation. These implications break down if offer boards invite collusion or spam, experimental churn destroys liquidity, agents remain thin wrappers over human UI, or liquidity dominates mechanism choice.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 15 steps |
| Action counts (seed 0) | u0 Treat agents as humans = 0; u1 Block or restrict agents = 0; u2 Deploy richer agent interface = 9; u3 Design agent-native mechanism with offer board = 6 |
| Distinct actions (of 4, descriptive) | 2 |
| Normalized action entropy | 0.485 |
| Max single-action share | 0.600 |
| Preference gain | +1.287 |
| Mean chosen expected utility (EU) | 0.678 |
| Mean chosen information gain (IG) | 0.321 |
| Mean chosen neg-EFE | 1.000 |
| Policy entropy (normalized mean) | 0.252 |
| Belief entropy, initial → final | 0.525 → 0.452 (reduction +0.073) |
| EFE recomputation max abs error | 3.00e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.600 ≤ 0.8); preference-gain check met (PG +1.287 > 0); EFE-consistency check met (max |Δneg-EFE| 3.00e-07 ≤ 0.01); distinct-actions descriptive = 2/4 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 4) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.600 (met) |
| Normalized action entropy | 0.000 | 0.485 |
| Preference gain (raw nats) | +1.091 | +1.287 |
| Mean chosen EU (raw nats) | 1.011 | 0.678 |
| Mean chosen IG | 0.186 | 0.321 |

Per-model analysis: [`evidence/active_inference/M40.json`](../../evidence/active_inference/M40.json). Recomputed from `evidence/models/M40/extracted.json`, `evidence/models/M40/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.459–0.498 (mean 0.488); preference gain +0.887–+3.040 (mean +1.685); max action share 0.533–0.667 (mean 0.573).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 0 / 9 / 6 | 2 | 0.485 | +1.287 | 0.600 | met |
| 1 | 0 / 0 / 8 / 7 | 2 | 0.498 | +1.787 | 0.533 | met |
| 2 | 0 / 0 / 8 / 7 | 2 | 0.498 | +1.427 | 0.533 | met |
| 3 | 0 / 0 / 8 / 7 | 2 | 0.498 | +0.887 | 0.533 | met |
| 4 | 0 / 0 / 5 / 10 | 2 | 0.459 | +3.040 | 0.667 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Treat agents as humans | u1 — Block or restrict agents | u2 — Deploy richer agent interface | u3 — Design agent-native mechanism with offer board |
| --- | ---: | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 0 (0.0%) | 47 (20.3%) | 184 (79.7%) |
| Best-IG grid points | 0 | 0 | 5 | 226 |
| Observed seed-0 action counts | 0 | 0 | 9 | 6 |

`n_optimal_actions = 2/4` (normalized simplex action entropy 0.364); grid-optimal actions: u2 (Deploy richer agent interface), u3 (Design agent-native mechanism with offer board); observed seed-0 actions: u2 (Deploy richer agent interface), u3 (Design agent-native mechanism with offer board); unused in seed 0: u0 (Treat agents as humans), u1 (Block or restrict agents); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 2 of 4 actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.260 | 0.184 | -0.076 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.765 | 0.525 | -0.239 |
| Preference range `max C - min C` (raw nats) | 4.200 | 7.000 | +2.800 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

As consumer agents become trusted to transact on people's behalf, platforms will redesign for agent interaction and set up agents to negotiate with each other, and marketplaces that figure out agentic mechanism design first will win.

### Request or prediction

The contributor predicts that in 2027 platforms will redesign how agents interact with them and with each other, especially in two-sided marketplaces, and argues that platforms should give agents richer interfaces and shared communication like global message boards for offers.

### Source excerpt

> In 2027, I expect platforms to not only start redesigning the ways agents interact with them but also to set up agents to better interact with each other too.

Source: [Mechanism design by agents becomes real](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--23) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Mainstream consumer AI assistants make agents capable and easy enough that people let them make reservations, order items, and book travel.
2. Platforms that treat agents like humans or block them leave an opening for platforms that design for agents instead.
3. Agents manage more context than people and disclose information selectively, so richer agent interfaces and shared offer visibility, such as global message boards, let buyer and seller agents negotiate terms of trade better.
4. Experimentation and research identify which agentic mechanisms work, and the marketplaces that figure out agentic mechanism design first run better markets and win.

### Bottleneck

Discovering the right mechanisms for agents, including richer interfaces for selective disclosure and shared communication such as global offer boards, amid open questions and much experimentation over which platform designs work best.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** A two-sided marketplace platform designer chooses interface and mechanism posture for buyer and seller agents.
- **Preference (`C`, modality log-preferences):** C_market_fit=(-1.9, 0.5, 2.4) ranks well_run_market over partial_fit over strained_interaction; C_agent_conduct=(-1.1, 1.6) ranks reciprocal_negotiation over gaming_or_withdrawal; joint C favors native/rule-bound markets.
- **Dynamics (`B`, factor transitions):** B_channel_arch (size 3): human-style u0 opens legacy to rich 0.38 and consolidates rich 0.62 while eroding native (native holds 0.32); blocking u1 moves legacy to rich 0.60 but pushes rich/native back to legacy 0.50/0.48; richer interface u2 moves legacy/rich/native with rich stays 0.50 and native spillover 0.30 from rich; native design u3 stalls from legacy (0.68) and moves rich to native only 0.28 with churn to rich 0.42/legacy 0.30, sustaining native 0.44 with churn. B_disclosure_regime (size 2): u0/u1 erode rule-bound reciprocity (granted/rule holds 0.58/0.48), u2 consolidates rules from rich/native (rule holds 0.76), and u3 builds and sustains rule-bound reciprocity (rule 0.60 from opaque, 0.84 from rule-bound).
- **Prior (`D`, factor priors):** D_channel_arch=(0.78, 0.16, 0.06) is legacy-heavy because platforms treated agents as humans or blocked them; D_disclosure_regime=(0.62, 0.38) starts mostly opaque/self-serving, giving joint prior product concentrated in legacy/opaque states.
- **Habit (`E`, action prior):** E=(0.34, 0.28, 0.22, 0.16) favors human-style treatment and blocking over richer-interface and agent-native experimentation, reflecting incumbent posture inertia.
- **Key tradeoff:** Agent-native design with offer boards is the only route to well-run markets but stalls from legacy and suffers experimental churn; human-style treatment and gated restrictions offer safer partial-fit paths that erode native mechanisms and reciprocity; richer interfaces may consolidate partial fit without the offer board.
- **Horizon:** 15 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_channel_arch` | Agent channel architecture | 3 | legacy_blocked / rich_no_offers / agent_native | Marketplace interface posture: legacy or blocked agent channel, rich interface lacking shared offer visibility, or agent-native mechanism with shared offer boards. |
| 1 | `s_disclosure_regime` | Disclosure regime | 2 | opaque_unmanaged / rule_bound_reciprocal | Whether agents disclose context opaquely/self-servingly or operate under rule-bound reciprocal disclosure that makes offers comparable and negotiable. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_market_fit` | Market fit readout | 3 | strained_interaction / partial_fit / well_run_market | Observed market outcome: strained agent interaction, partial agent fit, or a well-run agent market with smooth buyer/seller agent negotiation. |
| 1 | `o_agent_conduct` | Agent conduct readout | 2 | gaming_or_withdrawal / reciprocal_negotiation | Observed agent conduct: gaming, withdrawal, or hold-up behavior versus productive reciprocal negotiation and disclosure. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Two-sided marketplace | `actor` | Buyers and sellers are represented by agents that negotiate terms of trade in two-sided marketplaces such as local classifieds or services. | Platform designer chooses actions u0-u3 affecting s_channel_arch and s_disclosure_regime; marketplace outcomes appear in o_market_fit and o_agent_conduct. |
| Selective disclosure asymmetry | `state_mechanism` | Agents manage more context than people and disclose information selectively, which can improve matching under rules or cause hold-ups without shared offer visibility. | Mapped to s_disclosure_regime (opaque_unmanaged vs rule_bound_reciprocal) and its B_disclosure_regime transitions; conditions A_market_fit and A_agent_conduct. |
| Global offer message board | `instrument` | Shared communication where buyer and seller agents can see each other's offers, reducing hidden-offer hold-ups and enabling comparable negotiation. | Encoded as the agent_native level of s_channel_arch and its extra well_run/reciprocal payoffs in A and C; reached mainly via action u3. |
| Gated allowlist lane | `constraint` | Restricting agents to a controlled lane can calm a chaotic legacy channel but severs richer interfaces and rule-bound reciprocity. | Action u1 in B_channel_arch moves legacy toward rich_no_offers 0.60 but moves richer/native states back toward legacy 0.50/0.48. |
| Experimental mechanism churn | `failure_mode` | The right agentic mechanisms are an open research question; platform experiments frequently churn native or partial mechanisms back to strained/partial states. | Encoded in B_channel_arch u3 transitions from rich/native (native holds 0.44/0.28) and B_disclosure_regime u3 uncertainty. |
| Incumbent posture inertia | `incentive` | Platforms so far mostly treated agents as humans or tried to block them, creating inertia and a legacy-heavy starting point. | Mapped to D_channel_arch=(0.78,0.16,0.06), D_disclosure_regime=(0.62,0.38), and E=(0.34,0.28,0.22,0.16). |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Treat agents as humans | Keep human-oriented interfaces and rules; a slow safe baseline that can open partial fit from legacy but erodes native mechanisms and reciprocity. |
| 1 | Block or restrict agents | Block abusive agents or confine them to a gated allowlisted lane; can restore order in chaotic legacy channels but breaks richer interfaces and reciprocity. |
| 2 | Deploy richer agent interface | Give agents a richer interface for selective disclosure and context management without adding a shared offer board; consolidates rule-bound rich interfaces but can churn partial states. |
| 3 | Design agent-native mechanism with offer board | Combine rich interfaces with shared communication such as global message boards where agents see offers; highest upside in native/rule-bound states but experimental churn from legacy and partial states. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

The essay predicts platforms will redesign how agents interact with them and each other in two-sided marketplaces because agents manage more context and disclose selectively; richer interfaces plus shared communication such as global message boards for offers should run better markets, though the right mechanisms remain an open experimental question and winners figure agentic mechanism design first. The factored model separates channel architecture from disclosure regime and market fit from agent conduct, captures four postures including richer interface and offer-board design, and abstracts pricing, auctions, reputation, collusion, and platform competition.

### Modeling choices

- Decision maker is the two-sided platform designer who chooses interface and mechanism posture, matching the essay's prescription to platforms rather than individual agents.
- Exactly two state factors separate interface architecture (s_channel_arch: legacy_blocked/rich_no_offers/agent_native) from disclosure governance (s_disclosure_regime: opaque_unmanaged/rule_bound_reciprocal), yielding 6 joint states and distinguishing interface richness from offer visibility and reciprocity.
- Two observation modalities track market fit (o_market_fit: strained/partial/well-run) and agent conduct (o_agent_conduct: gaming/withdrawal vs reciprocal negotiation), because platform designers see both transaction friction and disclosure behavior.
- Four actions separate human-style treatment, gated blocking/restriction, richer agent interface without an offer board, and agent-native design with shared offer boards, directly reflecting the essay's contrast between incumbents and agentic redesign.
- C rewards well-run markets and reciprocal conduct; D starts legacy and opaque; E encodes incumbent habits; a 15-step horizon supports rounds of experimentation and churn but omits pricing, liquidity, and competition.

### Parameter rationale

- A_market_fit and A_agent_conduct are authored illustrative priors, never fitted: legacy/opaque reads strained 0.66; rich/rule-bound reads partial/well-run strongly (market 0.46/0.42, conduct reciprocal 0.82); native/opaque is risky (reciprocal 0.40) while native/rule-bound emits well-run 0.80 and reciprocal 0.92.
- B_channel_arch and B_disclosure_regime are authored illustrative priors: richer interface u2 moves rich toward native 0.30 but churns native (holds 0.28), native design u3 stalls from legacy 0.68 and only reaches native 0.28 from rich while sustaining native 0.44, and disclosure rules erode under human/blocking actions but build under u2/u3.
- C_market_fit=(-1.9,0.5,2.4) and C_agent_conduct=(-1.1,1.6) encode platform payoffs and conduct stakes; D legacy/opaque priors encode incumbent starting posture; E=(0.34,0.28,0.22,0.16) encodes human/blocking habits; all are illustrative rather than estimated.
- The 15-step horizon is an authored convenience for several experiment-and-churn cycles; it does not model platform competition, pricing experiments, or agent-collusion dynamics.

### Empirical anchors

- Share of transactions or negotiations conducted agent-to-agent across platforms with rich APIs, shared offer boards, or agent restrictions.
- Transaction failure, dispute, hold-up, and abandonment rates across interface variants, testing whether rich-without-offers states are strained and whether offer boards improve conduct.
- Time-to-match, price dispersion, and liquidity under randomized mechanism experiments (human UI, gated lane, richer interface, offer board) to calibrate B transitions.
- Audit logs of selective disclosure, spam, collusion, and adverse selection by agents, plus platform adoption of offer boards versus blocking.

### Rival explanations

- Standard posted-price or auction mechanisms with better APIs may suffice without agent-specific offer boards; the model maps both to native/rule-bound states and cannot distinguish them.
- Incumbent blocking or human-interface hardening may durably contain agent abuse, making gating a long-run equilibrium rather than legacy containment; the model lacks a security/adversarial state.
- Marketplace winners may be determined by liquidity, network effects, or subsidies rather than mechanism design; the model omits two-sided entry and platform competition.

### Policy reading

The policy implies a staged institutional design: keep human-style or gated containment for chaotic legacy channels, use richer interfaces to consolidate rule-bound partial fit, and invest in shared offer-board mechanisms once partial/native beliefs support experimentation. These implications break down if offer boards invite collusion or spam, experimental churn destroys liquidity, agents remain thin wrappers over human UI, or liquidity dominates mechanism choice.

### Revision conditions

- If randomized platform experiments show offer boards add little market quality over rich APIs alone, collapse or relabel the native/offer-board mechanism and revise A/B.
- If agent-native experiments produce persistent disputes, collusion, or strain, increase churn in B and add adversarial-agent or conduct states.
- If restricting/blocking agents proves durable and profitable, treat gating as a long-run equilibrium rather than legacy containment.
- If pricing, auctions, reputation, or disclosure rules dominate outcomes, expand state factors/actions beyond two factors and four postures.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `agent_interface_signal` | `information` | Observation of how rich an interface the platform gives agents for disclosing context selectively when dealing with other agents. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |
| `cross_agent_offer_signal` | `coordination` | Observation of whether shared communication exists, such as a global message board where agents can see each other's offers. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `mechanism_design_choice` | `option` | Three-level platform posture (treat as humans, block, agent-native design) that marketplace and agent models can treat as an observation. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |
| `offer_board_signal` | `market` | Shared offer and negotiation visibility exposed to buyer and seller agents downstream. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Agent-to-agent negotiation becomes common in two-sided marketplaces, platforms with richer interfaces and shared offer boards run better markets with improved matching and transaction outcomes, and experimentation identifies effective agentic mechanisms.
- **Failure signal:** Platforms continue to treat agents like humans or block them, agents cannot see or compare each other's offers, and market frictions remain unresolved.
- **Observable metrics:**
  - share of marketplace transactions negotiated by agents
  - availability and response latency of shared agent offer boards
  - match rate and transaction volume on agent-native versus legacy interfaces
  - number of platform design experiments and their market outcomes

## Assumptions and limits

- This is an illustrative factored categorical POMDP with exactly two state factors (joint states 6) and two observation modalities (joint observations 6), not a 3x3x3 model; it is a coarse formalization, not an empirical forecast or test of the thesis.
- Matrix entries are explicit authored illustrative priors chosen to encode the source's qualitative mechanisms and stakes, not fitted or estimated parameters from field data.
- The two-factor structure compresses several real mechanisms into levels and custom_elements; omitted feedback loops, institutions, and strategic actors are documented in custom_elements and scholarship.rival_explanations.
- All reported seed-0 rollout traces, action counts, preference gains, and multi-seed diagnostics come from seeded illustrative simulations of this model, not empirical measurements.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M40/extracted.json`](../../evidence/models/M40/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M40/simulation.json`](../../evidence/models/M40/simulation.json)
- Model evidence summary: [`evidence/models/M40/summary.json`](../../evidence/models/M40/summary.json)
- Active-inference analysis: [`evidence/active_inference/M40.json`](../../evidence/active_inference/M40.json)
- Worked two-step example: [`evidence/worked_examples/M40.json`](../../evidence/worked_examples/M40.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
