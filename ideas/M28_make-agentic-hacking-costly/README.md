<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M28 — Making agentic hacking more costly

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
| Code | `M28` |
| Number | 28 |
| GNN model name | Deception-Defense Cost Raiser |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | Trust Under Fire |
| Title | Making agentic hacking more costly |
| Contributors | Matt Gleason |
| Contributor team | Frontier |
| Source heading | Making agentic hacking more costly |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--9) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 28 (M28) — Deception-Defense Cost Raiser: six-panel evidence figure](../../manuscript/figures/models/M28.png)

**Model 28 (M28) — Deception-Defense Cost Raiser.** Six-panel evidence figure for the Big Idea “Making agentic hacking more costly” (Matt Gleason; Trust Under Fire), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M28/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_engagement(3: cheap_intrusion/entangled_agent/restored_equilibrium) × s_field_posture(4: flailer_untrapped/flailer_trapped/shortcut_untrapped/shortcut_trapped); o0–o5 = joint observations over o_intrusion_signal(3: cheap_progress/rule_breaking_flailing/cost_raised) × o_trap_telemetry(2: decoy_silent/decoy_tripped); u0 = passive_controls; u1 = deploy_decoys_traps; u2 = deploy_agent_challenges. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M28.png) · [vector PDF](../../manuscript/figures/models_pdf/M28.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M28/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M28/simulation.json`. Numbers (M28.1)–(M28.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M28

These equations instantiate the shared family definitions for **M28: Deception-Defense Cost Raiser** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_engagement (Engagement state, 3 levels)`; `s_field_posture (Attacker posture and deception field, 4 levels)`; `o_intrusion_signal (Intrusion signal, 3 levels)`; `o_trap_telemetry (Trap telemetry, 2 levels)`; `u_0 = passive_controls`; `u_1 = deploy_decoys_traps`; `u_2 = deploy_agent_challenges`

**M28.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `passive_controls`, `deploy_decoys_traps`, and `deploy_agent_challenges`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.3342, 0.08673, 0.133, \ldots, 0.01768, 0.005337) \;[12 entries]
\qquad \text{(M28.1)}
$$

**M28.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.3038, 0.093, 0.1674, \ldots, 0.0432, 0.0144) \;[12 entries]
\qquad \text{(M28.2)}
$$

**M28.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.8, -2.4, 0.3, 0.7, 2, 2.4)
\qquad \text{(M28.3)}
$$

**M28.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M28.4)}
$$

**M28.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.48, 0.32, 0.2)
\qquad \text{(M28.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o2` — “rule_breaking_flailing × decoy_silent” (index 2, C = +0.300); the prior is `D = (0.3038, 0.0930, 0.1674, 0.0558, 0.1078, 0.0330, 0.0594, 0.0198, 0.0784, 0.0240, 0.0432, 0.0144)` and the posterior after that observation is `q0 = (0.3342, 0.0867, 0.1330, 0.0405, 0.2114, 0.0138, 0.0938, 0.0059, 0.0458, 0.0119, 0.0177, 0.0053)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.380. Values are copied from [`evidence/worked_examples/M28.json`](../../evidence/worked_examples/M28.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — passive_controls | (0.427, 0.072, 0.185, 0.034, 0.098, 0.015, 0.043, 0.007, 0.071, 0.012, 0.031, 0.006) | (0.374, 0.053, 0.313, 0.074, 0.151, 0.035) | -0.644 | +0.261 | -0.383 | 0.480 | 2.71e-10 | yes (max \|Δ\| = 6.10e-08) |
| **u1 — deploy_decoys_traps** (selected) | (0.009, 0.062, 0.006, 0.044, 0.052, 0.354, 0.037, 0.256, 0.013, 0.091, 0.010, 0.066) | (0.054, 0.070, 0.172, 0.357, 0.143, 0.203) | +0.755 | +0.264 | +1.019 | 0.320 | 0.9987 | yes (max \|Δ\| = 2.40e-07) |
| u2 — deploy_agent_challenges | (0.081, 0.177, 0.076, 0.159, 0.029, 0.062, 0.027, 0.056, 0.057, 0.117, 0.053, 0.106) | (0.172, 0.082, 0.218, 0.167, 0.232, 0.130) | +0.281 | +0.354 | +0.635 | 0.200 | 0.0013 | yes (max \|Δ\| = 1.95e-07) |

Highest policy probability at t = 0: u1 — deploy_decoys_traps, `q(π=u1) = 0.9987`, with EU = +0.755, IG = +0.264, and neg-EFE = +1.019 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — deploy_decoys_traps (matches highest-probability action: yes). Max |Δneg-EFE| = 2.40e-07; max |Δq(π)| = 2.65e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“deploy_decoys_traps”) and observation `o0` (“cheap_progress × decoy_silent”), the predicted next state is `p1 = (0.0088, 0.0617, 0.0062, 0.0443, 0.0521, 0.3542, 0.0367, 0.2560, 0.0135, 0.0911, 0.0095, 0.0658)`, the unnormalized update is `(0.0046, 0.0109, 0.0038, 0.0092, 0.0068, 0.0064, 0.0036, 0.0037, 0.0005, 0.0023, 0.0005, 0.0020)`, and the posterior is `q1 = (0.0840, 0.2012, 0.0693, 0.1699, 0.1261, 0.1176, 0.0667, 0.0680, 0.0088, 0.0417, 0.0093, 0.0376)`. PyMDP's committed `simulation.beliefs[1]` is `(0.0840, 0.2012, 0.0693, 0.1699, 0.1261, 0.1176, 0.0667, 0.0680, 0.0088, 0.0417, 0.0093, 0.0376)`, with maximum absolute error 4.06e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The operations lead must infer engagement state s_engagement (cheap intrusion, entangled agent, restored equilibrium) and field/posture s_field_posture (attacker flailer vs goal-obsessed shortcut seeker crossed with no traps live vs live traps) from o_intrusion_signal and o_trap_telemetry. Rule-breaking appears even in cheap intrusion, entangled agents mimic raised cost, and traps decay or leave residual telemetry.

### Epistemic value

Information gain comes from actions that separate these states: decoys reveal whether cheap intrusion becomes entangled and whether traps report hits, challenges reveal whether entanglement converts to raised cost or backfires into cheap progress and shortcut escalation, passive controls reveal whether equilibrium holds as traps decay, and the two modalities separate attack progress from trap telemetry.

### Pragmatic value

C_intrusion_signal = (-2.6, 0.5, 2.2) pays strongly for raised attacker cost, modestly for entanglement, and strongly penalizes cheap progress; C_trap_telemetry = (-0.2, 0.2) mildly favors tripped traps as diagnostic engagement. Decoys entangle cheap intrusion (0.72) and hold entangled agents (0.74), challenges convert entanglement (0.84) but backfire on untrapped cheap intrusion (0.78 stays cheap), and passive controls lock in equilibrium (0.78) while traps decay.

### Policy reading

Design intent: deploy decoys and traps to entangle cheap intrusion, use challenges to convert entanglement into raised cost, and rely on passive hardening to stabilize a restored equilibrium while letting decaying traps be redeployed; challenges on untrapped cheap intrusion are misaligned. In the seed-0 factored rollout the 10-step action counts are u0/u1/u2 = [2, 5, 3] with max single-action share 0.500, preference gain +0.800, action sequence [1,1,2,1,2,1,1,2,0,0], and joint-observation sequence [2,0,5,5,5,0,1,3,4,4]. All seeds 0-4 pass the recorded thresholds (max share 0.40-0.50, preference gain +0.730 to +1.990); implications break down if the modeled domain mechanisms or observations are falsified.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 10 steps |
| Action counts (seed 0) | u0 passive_controls = 2; u1 deploy_decoys_traps = 5; u2 deploy_agent_challenges = 3 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.937 |
| Max single-action share | 0.500 |
| Preference gain | +0.800 |
| Mean chosen expected utility (EU) | 0.985 |
| Mean chosen information gain (IG) | 0.254 |
| Mean chosen neg-EFE | 1.238 |
| Policy entropy (normalized mean) | 0.288 |
| Belief entropy, initial → final | 0.768 → 0.579 (reduction +0.190) |
| EFE recomputation max abs error | 2.62e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +0.800 > 0); EFE-consistency check met (max |Δneg-EFE| 2.62e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.500 (met) |
| Normalized action entropy | 0.000 | 0.937 |
| Preference gain (raw nats) | +0.804 | +0.800 |
| Mean chosen EU (raw nats) | 0.793 | 0.985 |
| Mean chosen IG | 0.166 | 0.254 |

Per-model analysis: [`evidence/active_inference/M28.json`](../../evidence/active_inference/M28.json). Recomputed from `evidence/models/M28/extracted.json`, `evidence/models/M28/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.859–0.960 (mean 0.910); preference gain +0.730–+1.990 (mean +1.186); max action share 0.400–0.500 (mean 0.480).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 2 / 5 / 3 | 3 | 0.937 | +0.800 | 0.500 | met |
| 1 | 1 / 5 / 4 | 3 | 0.859 | +1.070 | 0.500 | met |
| 2 | 2 / 5 / 3 | 3 | 0.937 | +0.730 | 0.500 | met |
| 3 | 4 / 4 / 2 | 3 | 0.960 | +1.340 | 0.400 | met |
| 4 | 4 / 5 / 1 | 3 | 0.859 | +1.990 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — passive_controls | u1 — deploy_decoys_traps | u2 — deploy_agent_challenges |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 10 (4.3%) | 183 (79.2%) | 38 (16.5%) |
| Best-IG grid points | 166 | 7 | 58 |
| Observed seed-0 action counts | 2 | 5 | 3 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.562); grid-optimal actions: u0 (passive_controls), u1 (deploy_decoys_traps), u2 (deploy_agent_challenges); observed seed-0 actions: u0 (passive_controls), u1 (deploy_decoys_traps), u2 (deploy_agent_challenges); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.191 | 0.154 | -0.037 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.760 | 0.728 | -0.033 |
| Preference range `max C - min C` (raw nats) | 4.200 | 5.200 | +1.000 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Agentic hacking tools have pushed the cost of intrusion toward zero, so defenders must deploy deception-based active defense—decoys, traps, and challenges designed for agents—that exploits chaotic, goal-driven agent behavior to make hacking costly again and restore a tenable equilibrium.

### Request or prediction

Gleason expects that in 2027 security professionals will deploy active defense countermeasures built on deception, such as decoys, traps, and challenges designed for agents, and argues it is now on defenders to drive the cost of agentic hacking back up.

### Source excerpt

> In 2027, I expect to see security professionals deploy active defense countermeasures built on deception, such as decoys, traps and challenges designed for agents, that drive up the cost of agentic hacking and restore a tenable equilibrium.

Source: [Making agentic hacking more costly](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--9) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Agentic hacking tools automate intrusion from reconnaissance through data exfiltration at machine speed, pushing attacker cost near zero and destabilizing the old equilibrium.
2. Because hacking agents are chaotic and trained to finish at almost any cost, and attacker-favored models rarely refuse, they will take forbidden shortcuts when obstructed.
3. That willingness to do something they should not is a weakness defenders can exploit by manipulating the playing field.
4. Defenders deploy active countermeasures built on deception, such as decoys, traps, and challenges designed specifically for agents.
5. These countermeasures raise the cost of agentic hacking and restore a tenable defensive equilibrium.

### Bottleneck

Driving attacker cost back up is now on defenders and depends on improving understanding of hacking-agent mechanics and the ability to influence attackers' models; countermeasures must reliably exploit agent behavior without conceding real systems.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** Security operations lead choosing deception-based active-defense countermeasures against automated agentic intrusions.
- **Preference (`C`, modality log-preferences):** C_intrusion_signal = (-2.6, 0.5, 2.2) over outcomes (cheap_progress, rule_breaking_flailing, cost_raised); C_trap_telemetry = (-0.2, 0.2) over outcomes (decoy_silent, decoy_tripped); the composed joint preference sums all modality vectors.
- **Dynamics (`B`, factor transitions):** B_engagement is action-controlled over ['cheap_intrusion', 'entangled_agent', 'restored_equilibrium']: u0 (from cheap_intrusion: cheap_intrusion 0.86, entangled_agent 0.10, restored_equilibrium 0.04, from entangled_agent: cheap_intrusion 0.62, entangled_agent 0.28, restored_equilibrium 0.10, from restored_equilibrium: cheap_intrusion 0.06, entangled_agent 0.16, restored_equilibrium 0.78); u1 (from cheap_intrusion: cheap_intrusion 0.16, entangled_agent 0.72, restored_equilibrium 0.12, from entangled_agent: cheap_intrusion 0.04, entangled_agent 0.74, restored_equilibrium 0.22, from restored_equilibrium: cheap_intrusion 0.16, entangled_agent 0.38, restored_equilibrium 0.46); u2 (from cheap_intrusion: cheap_intrusion 0.78, entangled_agent 0.16, restored_equilibrium 0.06, from entangled_agent: cheap_intrusion 0.04, entangled_agent 0.12, restored_equilibrium 0.84, from restored_equilibrium: cheap_intrusion 0.20, entangled_agent 0.50, restored_equilibrium 0.30). B_field_posture is action-controlled over ['flailer_untrapped', 'flailer_trapped', 'shortcut_untrapped', 'shortcut_trapped']: u0 (from flailer_untrapped: flailer_untrapped 0.74, flailer_trapped 0.08, shortcut_untrapped 0.16, shortcut_trapped 0.02, from flailer_trapped: flailer_untrapped 0.51, flailer_trapped 0.31, shortcut_untrapped 0.11, shortcut_trapped 0.07, from shortcut_untrapped: flailer_untrapped 0.36, flailer_trapped 0.04, shortcut_untrapped 0.54, shortcut_trapped 0.06, from shortcut_trapped: flailer_untrapped 0.25, flailer_trapped 0.15, shortcut_untrapped 0.37, shortcut_trapped 0.23); u1 (from flailer_untrapped: flailer_untrapped 0.10, flailer_trapped 0.60, shortcut_untrapped 0.04, shortcut_trapped 0.26, from flailer_trapped: flailer_untrapped 0.04, flailer_trapped 0.66, shortcut_untrapped 0.02, shortcut_trapped 0.28, from shortcut_untrapped: flailer_untrapped 0.04, flailer_trapped 0.26, shortcut_untrapped 0.10, shortcut_trapped 0.60, from shortcut_trapped: flailer_untrapped 0.02, flailer_trapped 0.28, shortcut_untrapped 0.04, shortcut_trapped 0.66); u2 (from flailer_untrapped: flailer_untrapped 0.20, flailer_trapped 0.40, shortcut_untrapped 0.14, shortcut_trapped 0.26, from flailer_trapped: flailer_untrapped 0.14, flailer_trapped 0.46, shortcut_untrapped 0.10, shortcut_trapped 0.30, from shortcut_untrapped: flailer_untrapped 0.12, flailer_trapped 0.22, shortcut_untrapped 0.22, shortcut_trapped 0.44, from shortcut_trapped: flailer_untrapped 0.08, flailer_trapped 0.26, shortcut_untrapped 0.16, shortcut_trapped 0.50).
- **Prior (`D`, factor priors):** D_engagement = (0.62, 0.22, 0.16) over ['cheap_intrusion', 'entangled_agent', 'restored_equilibrium']; D_field_posture = (0.49, 0.15, 0.27, 0.09) over ['flailer_untrapped', 'flailer_trapped', 'shortcut_untrapped', 'shortcut_trapped']; factor priors compose into the joint prior over all joint states.
- **Habit (`E`, action prior):** E = (0.48, 0.32, 0.2) over actions (passive_controls, deploy_decoys_traps, deploy_agent_challenges).
- **Key tradeoff:** Sequencing decoys to entangle cheap intrusion before challenges convert entanglement into raised cost, while avoiding challenge backfire against un-decoyed attackers, preventing decoy erosion, and knowing when passive hardening can lock in a restored equilibrium.
- **Horizon:** 10 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_engagement` | Engagement state | 3 | cheap_intrusion / entangled_agent / restored_equilibrium | Whether the attacker is advancing cheaply, entangled, or facing raised cost. |
| 1 | `s_field_posture` | Attacker posture and deception field | 4 | flailer_untrapped / flailer_trapped / shortcut_untrapped / shortcut_trapped | Cross-product of attacker posture (opportunistic flailer vs goal-obsessed shortcut seeker) and deception field (no traps live vs decoys/traps live). |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_intrusion_signal` | Intrusion signal | 3 | cheap_progress / rule_breaking_flailing / cost_raised | Observed attack progress, rule-breaking, or raised cost. |
| 1 | `o_trap_telemetry` | Trap telemetry | 2 | decoy_silent / decoy_tripped | Whether decoys or traps report engagement. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Chaotic hacking agent | `actor` | Automated intruders that flail, try many options, and break rules or attempt forbidden shortcuts when obstructed. | s_field_posture flailer levels and o_intrusion_signal rule_breaking_flailing probabilities (0.36 untrapped cheap, 0.42 trapped shortcut). |
| Goal-obsessed shortcut posture | `incentive` | A hacking agent trained to finish at almost any cost that escalates into disallowed shortcuts when challenged. | s_field_posture shortcut levels and B_field_posture response to u2 challenges (0.52 flailer->shortcut, 0.80 shortcut stays). |
| Decoy and trap field | `instrument` | Deployed decoys, honeypots, and traps that entangle agents and emit telemetry when engaged. | B_field_posture trapped levels, action u1 deploy_decoys_traps, and o_trap_telemetry decoy_tripped likelihood (.48 cheap, .82 entangled, .38 equilibrium with live traps). |
| Challenge backfire | `failure_mode` | Placing obstacles before an un-decoyed agent provokes destructive shortcuts into real systems instead of raising cost. | B_engagement u2 cheap_intrusion column: 0.78 stays cheap, 0.16 entangled, 0.06 raised cost; o_intrusion_signal reads cheap progress mostly. |
| Costly dead-end mimicry | `observation_signal` | An entangled agent can hit an expensive trap-like dead end and emit a raised-cost signal before equilibrium is restored. | o_intrusion_signal cost_raised probability 0.42 for shortcut_trapped entangled and 0.30 for shortcut_untrapped entangled. |
| Passive SOC inertia | `failure_mode` | Relying on conventional monitoring and hardening leaves cheap intrusion advancing and lets entangled agents escape. | Action u0 passive_controls transitions in B_engagement and B_field_posture, D_engagement cheap weight 0.62, and E weight 0.48. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | passive_controls | Action passive_controls acts through action slice u0: s_engagement: cheap_intrusion->cheap_intrusion 0.86; entangled_agent->cheap_intrusion 0.62; restored_equilibrium->restored_equilibrium 0.78 \| s_field_posture: flailer_untrapped->flailer_untrapped 0.74; flailer_trapped->flailer_untrapped 0.51; shortcut_untrapped->shortcut_untrapped 0.54; shortcut_trapped->shortcut_untrapped 0.37. |
| 1 | deploy_decoys_traps | Action deploy_decoys_traps acts through action slice u1: s_engagement: cheap_intrusion->entangled_agent 0.72; entangled_agent->entangled_agent 0.74; restored_equilibrium->restored_equilibrium 0.46 \| s_field_posture: flailer_untrapped->flailer_trapped 0.60; flailer_trapped->flailer_trapped 0.66; shortcut_untrapped->shortcut_trapped 0.60; shortcut_trapped->shortcut_trapped 0.66. |
| 2 | deploy_agent_challenges | Action deploy_agent_challenges acts through action slice u2: s_engagement: cheap_intrusion->cheap_intrusion 0.78; entangled_agent->restored_equilibrium 0.84; restored_equilibrium->entangled_agent 0.50 \| s_field_posture: flailer_untrapped->flailer_trapped 0.40; flailer_trapped->flailer_trapped 0.46; shortcut_untrapped->shortcut_trapped 0.44; shortcut_trapped->shortcut_trapped 0.50. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

This model formalizes the essay's argument that automated agentic hacking pushed attack cost toward zero, and that because hacking agents are chaotic, trained to finish at almost any cost, and rarely refuse, they will take forbidden shortcuts when obstructed, which defenders can exploit with deception-based active defense such as decoys, traps, and challenges designed for agents. The decision situation is a security operations lead choosing passive controls, decoys/traps, and agent challenges to restore a tenable equilibrium. The model abstracts specific intrusion chains, exploit techniques, detection pipelines, and the essay's lab experiment into two state factors: a 3-level engagement state and a 4-level cross-product of attacker posture and deception field.

### Modeling choices

- The security operations lead is the decision maker because the essay places the burden of raising attacker cost on defenders and frames active defense as a countermeasure portfolio choice.
- Two state factors structure the model: s_engagement (cheap_intrusion, entangled_agent, restored_equilibrium) tracks attacker cost, and s_field_posture (flailer_untrapped, flailer_trapped, shortcut_untrapped, shortcut_trapped) folds attacker chaos/shortcut posture with whether decoys and traps are live.
- Two observation modalities separate the intrusion outcome (cheap_progress, rule_breaking_flailing, cost_raised) from trap telemetry (decoy_silent, decoy_tripped), exposing spontaneous rule-breaking and costly dead-end mimicry.
- Three actions encode the essay's countermeasure families: passive_controls, deploy_decoys_traps, and deploy_agent_challenges.
- A 12-joint-state, 6-joint-observation factored POMDP captures the asymmetric sequencing of entangle-then-challenge and trap decay while remaining small enough for fast multi-seed simulation.

### Parameter rationale

- A_intrusion_signal is authored so chaotic agents show rule-breaking even in cheap intrusion (0.36 untrapped, 0.54 trapped), entangled agents mimic raised cost through costly dead ends (0.30-0.42), and restored equilibrium leaves residual rule-breaking (0.14-0.24); A_trap_telemetry exposes live-trap engagement (0.82 from entanglement). These are authored illustrative priors, never fitted numbers.
- B_engagement and B_field_posture encode challenge backfire, entrapment, decay, and escalation: u2 backfires on cheap intrusion (.70 stays cheap), u2 converts entanglement to equilibrium (.72), u1 entangles (.72) and maintains traps (.94 live stays) but does not convert entangled agents, traps decay under passive controls, and challenges escalate shortcut posture (.52/.80).
- C_intrusion_signal = (-2.6, 0.5, 2.2) and C_trap_telemetry = (-0.3, 0.5) strongly penalize cheap progress and reward cost raised, with entanglement a positive intermediate; all are authored illustrative stakes.
- D_engagement = (0.62, 0.22, 0.16), D_field_posture = (0.4864, 0.1536, 0.2736, 0.0864), and E = (0.48, 0.32, 0.20) start near cheap intrusion with decaying traps and a passive habit; all are authored illustrative priors.

### Empirical anchors

- Measured attacker time, cost, or effort per attempted intrusion under passive controls versus deception deployments.
- Rate at which automated hacking agents engage decoys, traps, or challenges and attempt disallowed shortcuts when obstructed.
- Share of intrusions stalled, detected, or abandoned before exfiltration under different sequences of decoys and challenges.
- False-positive and operational-overhead rates of deception deployments, and how quickly attackers adapt to repeated challenges or decoy signatures.

### Rival explanations

- A hardening-and-monitoring story holds that conventional passive controls suffice if configured well; the model gives passive controls a terminal lock-in role but cannot represent detection latency or security-operations maturity.
- An attacker-adaptation story holds that deception only works temporarily before agents learn signatures; the model has a static erosion entry from equilibrium under repeated decoys or challenges and cannot represent learning over time.
- An overclaim story holds that all agent rule-breaking is caused by deception; the likelihood explicitly allows spontaneous rule-breaking from cheap intrusion, but the model cannot separate intrinsic agent chaos from provoked shortcuts outside the transition entries.

### Policy reading

Design intent: deploy decoys and traps to entangle cheap intrusion, use challenges to convert entanglement into raised cost, and rely on passive hardening to stabilize a restored equilibrium while letting decaying traps be redeployed; challenges on untrapped cheap intrusion are misaligned. In the seed-0 factored rollout the 10-step action counts are u0/u1/u2 = [2, 5, 3] with max single-action share 0.500, preference gain +0.800, action sequence [1,1,2,1,2,1,1,2,0,0], and joint-observation sequence [2,0,5,5,5,0,1,3,4,4]. All seeds 0-4 pass the recorded thresholds (max share 0.40-0.50, preference gain +0.730 to +1.990); implications break down if the modeled domain mechanisms or observations are falsified.

### Revision conditions

- Measurements showing challenges are safe and effective against un-decoyed cheap intrusion would lower the s0-to-s0 backfire entry and change the recommended sequencing.
- Evidence that passive controls cannot sustain a restored equilibrium without continued deception would reduce the s2 lock-in entry for passive controls.
- Data showing entangled agents rarely convert to raised cost under challenges would reduce the s1-to-s2 converter entry and make decoys less valuable as a precursor.
- Observed rates of spontaneous rule-breaking in cheap intrusion would recalibrate the o1-from-s0 confusion and the prior over attacker behavior.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `intrusion_activity_signal` | `risk` | Observation of automated attack progress from reconnaissance through data exfiltration at machine speed. |
| `agent_behavior_signal` | `information` | Observation of a hacking agent probing, flailing, or attempting disallowed shortcuts when obstructed. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `active_defense_choice` | `option` | Three-level signal (passive controls u0, decoys and traps u1, or agent challenges u2) that downstream deception and security-orchestration models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Deception-based active defenses raise the measured cost of agentic intrusions, causing attacks to stall or fail and restoring a tenable defensive equilibrium.
- **Failure signal:** Agentic intrusions continue to complete at near-zero cost despite deception deployments, or countermeasures fail to exploit agent behavior.
- **Observable metrics:**
  - attacker cost or time per completed intrusion attempt
  - rate at which hacking agents engage decoys, traps, or challenges
  - rate of disallowed shortcuts attempted by obstructed agents
  - share of intrusions stalled or detected before exfiltration

## Assumptions and limits

- This is a 12-joint-state, 6-joint-observation illustrative factored categorical POMDP (state factors s_engagement and s_field_posture, observation modalities o_intrusion_signal and o_trap_telemetry), not an empirical forecast or test of the 2027 thesis; all matrix entries are authored illustrative priors, not fitted estimates.
- The model compresses a rich real situation into two state factors and two observation modalities; the folded mechanisms (Chaotic hacking agent; Goal-obsessed shortcut posture; Decoy and trap field) are represented only through factor levels, transition entries, and custom-element notes.
- Seeds 0-4 all pass the recorded thresholds (max single-action share 0.40-0.50, preference gain +0.730 to +1.990); clearing these diagnostics does not establish real-world validity or a unique policy optimum.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M28/extracted.json`](../../evidence/models/M28/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M28/simulation.json`](../../evidence/models/M28/simulation.json)
- Model evidence summary: [`evidence/models/M28/summary.json`](../../evidence/models/M28/summary.json)
- Active-inference analysis: [`evidence/active_inference/M28.json`](../../evidence/active_inference/M28.json)
- Worked two-step example: [`evidence/worked_examples/M28.json`](../../evidence/worked_examples/M28.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
