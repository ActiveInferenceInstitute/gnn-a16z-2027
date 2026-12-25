<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M28 — Making agentic hacking more costly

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

**Model 28 (M28) — Deception-Defense Cost Raiser.** Six-panel evidence figure for the Big Idea “Making agentic hacking more costly” (Matt Gleason; Trust Under Fire), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M28/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Cheap automated intrusion; s1 = Attacker entangled in deception; s2 = Tenable equilibrium restored; o0 = Intrusion progressing cheaply; o1 = Agent entangled or breaking rules; o2 = Attack cost raised; u0 = Passive controls; u1 = Deploy decoys and traps; u2 = Deploy agent challenges. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M28.png) · [vector PDF](../../manuscript/figures/models_pdf/M28.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M28/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M28/simulation.json`. Numbers (M28.1)–(M28.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M28

These equations instantiate the shared family definitions for **M28: Deception-Defense Cost Raiser** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Cheap automated intrusion`; `s_1 = Attacker entangled in deception`; `s_2 = Tenable equilibrium restored`; `o_0 = Intrusion progressing cheaply`; `o_1 = Agent entangled or breaking rules`; `o_2 = Attack cost raised`; `u_0 = Passive controls`; `u_1 = Deploy decoys and traps`; `u_2 = Deploy agent challenges`

**M28.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Passive controls`, `Deploy decoys and traps`, and `Deploy agent challenges`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.43718, 0.408974, 0.153846)
\qquad \text{(M28.1)}
$$

**M28.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.62, 0.22, 0.16)
\qquad \text{(M28.2)}
$$

**M28.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.2, 0.6, 2)
\qquad \text{(M28.3)}
$$

**M28.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M28.4)}
$$

**M28.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.36, 0.34, 0.3)
\qquad \text{(M28.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Agent entangled or breaking rules” (index 1, C = +0.600); the prior is `D = (0.6200, 0.2200, 0.1600)` and the posterior after that observation is `q0 = (0.4372, 0.4090, 0.1538)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.554. Values are copied from [`evidence/worked_examples/M28.json`](../../evidence/worked_examples/M28.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Passive controls | (0.548, 0.299, 0.154) | (0.473, 0.340, 0.187) | -0.464 | +0.186 | -0.278 | 0.360 | 1.57e-04 | yes (max \|Δ\| = 5.05e-08) |
| u1 — Deploy decoys and traps | (0.267, 0.525, 0.209) | (0.340, 0.426, 0.235) | -0.023 | +0.179 | +0.156 | 0.340 | 0.1527 | yes (max \|Δ\| = 5.70e-08) |
| **u2 — Deploy agent challenges** (selected) | (0.348, 0.295, 0.357) | (0.349, 0.355, 0.296) | +0.038 | +0.232 | +0.271 | 0.300 | 0.8471 | yes (max \|Δ\| = 4.12e-08) |

Highest policy probability at t = 0: u2 — Deploy agent challenges, `q(π=u2) = 0.8471`, with EU = +0.038, IG = +0.232, and neg-EFE = +0.271 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Deploy agent challenges (matches highest-probability action: yes). Max |Δneg-EFE| = 5.05e-08; max |Δq(π)| = 5.70e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Deploy agent challenges”) and observation `o0` (“Intrusion progressing cheaply”), the predicted next state is `p1 = (0.3477, 0.2954, 0.3569)`, the unnormalized update is `(0.2434, 0.0768, 0.0285)`, and the posterior is `q1 = (0.6979, 0.2202, 0.0819)`. PyMDP's committed `simulation.beliefs[1]` is `(0.6979, 0.2202, 0.0819)`, with maximum absolute error 2.14e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The operations lead cannot directly observe whether an agentic intrusion is still advancing cheaply, has become entangled in deception, or faces a restored tenable equilibrium. Cheap-progress readouts can still appear while an agent flails, entanglement leaves residual progress signals, and raised-cost signals are noisy indicators of whether the equilibrium will hold.

### Epistemic value

Agent challenges (u2) carry the most information: they maximize IG at 175 of 231 grid beliefs (mean IG 0.219), because a challenge can resolve entanglement into raised cost or continued flailing. Decoys and traps (u1) never maximize IG on the grid (0/231; mean IG 0.187) even though they are the pragmatic entangler; in the seed-0 t=0 entangled mixture (q=(0.437, 0.409, 0.154)), u2 reaches IG 0.232 versus 0.179 for decoys and 0.186 for passive controls. Passive controls maximize IG at 56/231 beliefs only by leaving the attacker unprobed, and that information never yields positive neg-EFE value.

### Pragmatic value

C = (-2.2, 0.6, 2.0) pays for raised attacker cost and gives positive value to entanglement. At pure cheap intrusion (s0) decoys win (neg-EFE 0.036, p=0.998); at pure entanglement (s1) challenges win (neg-EFE 0.761, p=1.000); at pure restored equilibrium (s2) decoys win (neg-EFE 0.825, p=0.997) by keeping traps in the field. Passive controls are neg-EFE-optimal on 0/231 grid beliefs and lose at every pure posture; the seed-0 t=0 entangled mixture selects challenges (neg-EFE 0.271, p=0.847) over decoys (0.156) and passive controls (-0.278).

### Policy reading

Design intent: deploy decoys and traps when cheap automated intrusion is believed, deploy agent challenges when entanglement is believed, and return to decoys to sustain a restored equilibrium; passive controls are an explicitly documented dominated baseline foil, not a recommendation. In the seed-0 trace passive controls are absent (u0=0), while decoys and challenges split the ten steps evenly: counts u0/u1/u2 = [0, 5, 5], sequence [2, 1, 2, 1, 1, 1, 2, 2, 1, 2]. The switches are driven by entanglement and raised-cost observations, not a strict alternation; across seeds 0-4 the maximum share ranges 0.50-0.60 and every gate passes, while decoys never maximize IG on the grid, consistent with the epistemic correction.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 10 steps |
| Action counts (seed 0) | u0 Passive controls = 0; u1 Deploy decoys and traps = 5; u2 Deploy agent challenges = 5 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.631 |
| Max single-action share | 0.500 |
| Preference gain | +0.874 |
| Mean chosen expected utility (EU) | 0.219 |
| Mean chosen information gain (IG) | 0.208 |
| Mean chosen neg-EFE | 0.427 |
| Policy entropy (normalized mean) | 0.320 |
| Belief entropy, initial → final | 0.924 → 0.867 (reduction +0.057) |
| EFE recomputation max abs error | 1.91e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +0.874 > 0); EFE-consistency check met (max |Δneg-EFE| 1.91e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.500 (met) |
| Normalized action entropy | 0.000 | 0.631 |
| Preference gain (raw nats) | +0.804 | +0.874 |
| Mean chosen EU (raw nats) | 0.793 | 0.219 |
| Mean chosen IG | 0.166 | 0.208 |

Per-model analysis: [`evidence/active_inference/M28.json`](../../evidence/active_inference/M28.json). Recomputed from `evidence/models/M28/extracted.json`, `evidence/models/M28/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.613–0.631 (mean 0.620); preference gain +0.594–+1.854 (mean +0.986); max action share 0.500–0.600 (mean 0.560).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 5 / 5 | 2 | 0.631 | +0.874 | 0.500 | met |
| 1 | 0 / 6 / 4 | 2 | 0.613 | +0.874 | 0.600 | met |
| 2 | 0 / 4 / 6 | 2 | 0.613 | +0.734 | 0.600 | met |
| 3 | 0 / 4 / 6 | 2 | 0.613 | +0.594 | 0.600 | met |
| 4 | 0 / 5 / 5 | 2 | 0.631 | +1.854 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Passive controls | u1 — Deploy decoys and traps | u2 — Deploy agent challenges |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 130 (56.3%) | 101 (43.7%) |
| Best-IG grid points | 56 | 0 | 175 |
| Observed seed-0 action counts | 0 | 5 | 5 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.624); grid-optimal actions: u1 (Deploy decoys and traps), u2 (Deploy agent challenges); observed seed-0 actions: u1 (Deploy decoys and traps), u2 (Deploy agent challenges); unused in seed 0: u0 (Passive controls); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.191 | 0.208 | +0.017 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.760 | 0.576 | -0.184 |
| Preference range `max C - min C` (raw nats) | 4.200 | 4.200 | 0.000 |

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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Security operations lead choosing deception-based active-defense countermeasures against automated agentic intrusions.
- **Preference (`C`):** C = (-2.2, 0.6, 2.0) ranks o2 attack cost raised (2.0) above o1 agent entangled or breaking rules (0.6) above o0 intrusion progressing cheaply (-2.2).
- **Dynamics (`B`):** Decoys and traps (u1) are the entangler: they convert cheap intrusion into entanglement (s0->s1 = 0.58) and sustain a restored equilibrium (s2->s2 = 0.64) but cannot convert entanglement by themselves (s1->s2 = 0.12). Agent challenges (u2) are the converter: they turn entanglement into raised cost (s1->s2 = 0.58) but mostly fail against un-decoyed cheap intrusion (s0->s0 = 0.58). Passive controls (u0) decay entanglement and equilibrium and form a deliberately dominated baseline foil.
- **Prior (`D`):** D = (0.62, 0.22, 0.16) starts mostly in cheap automated intrusion, with some entanglement and little restored equilibrium, matching the essay's claim that agentic hacking has driven attacking cost toward zero.
- **Key tradeoff:** Deploying active deception and challenges that manipulate the attacker's playing field versus relying on passive controls; the defensive edge comes from sequencing decoys to entangle an agent before challenges raise its cost, and from returning to decoys to keep the restored equilibrium.
- **Horizon:** 10 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Cheap automated intrusion | An agentic attack advances at machine speed while attacker cost stays near zero. |
| 1 | Attacker entangled in deception | The hacking agent is flailing against decoys, traps, or challenges, burning effort and exposing itself. |
| 2 | Tenable equilibrium restored | Active defense has driven attack cost back up enough to restore a tenable equilibrium. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Intrusion progressing cheaply | Automated steps from reconnaissance toward exfiltration succeed at near-zero attacker cost; still possible as noise while an agent flails. |
| 1 | Agent entangled or breaking rules | The agent probes decoys, flails, or attempts a shortcut it should not take when obstructed; the main readout of entanglement with residual noise from raised-cost states. |
| 2 | Attack cost raised | Intrusions fail or stall because deception and challenges make the attack too costly; the cleanest readout of a restored equilibrium. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Passive controls | Illustrative baseline foil: rely on conventional monitoring and hardening without active deception; leaves cheap intrusion advancing (s0->s0 = 0.78), lets an entangled agent escape (s1->s0 = 0.40), and erodes a restored equilibrium (s2->s0 = 0.28, s2->s1 = 0.32, s2->s2 = 0.40); neg-EFE-optimal on 0/231 grid beliefs and never chosen on seed 0. |
| 1 | Deploy decoys and traps | Place decoy assets, traps, and honeypots designed to catch agentic hackers; entangles cheap automated intrusion (s0->s1 = 0.58), keeps an entangled agent engaged (s1->s1 = 0.58) without converting it, and sustains a restored equilibrium by keeping traps in the field (s2->s2 = 0.64). |
| 2 | Deploy agent challenges | Put obstacles and challenges in the agent's path that force costly flailing or rule-breaking; mostly misses cheap intrusion that has not been decoyed (s0->s0 = 0.58), converts entanglement into a restored equilibrium with raised cost (s1->s2 = 0.58), and is less sustaining once equilibrium already holds (s2->s1 = 0.38, s2->s2 = 0.38). |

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

- This 3x3x3 deception-defense POMDP is a hand-crafted toy model, not a forecast or empirical test of the 2027 claim; its matrices are chosen priors, not estimates from intrusion or lab data.
- Passive controls (u0) are included as a deliberately dominated foil for the old posture: no grid belief out of 231 makes them neg-EFE-optimal, and they never appear in the seed-0 action trace; decoys/traps (u1) and agent challenges (u2) are the essay's real levers.
- A broad deception toolkit collapses into decoys/traps and challenges; attacker adaptation, false-positive costs, and the essay's specific lab experiment are absent.
- Seeds 0-4 pass with max single-action share 0.50-0.60; this only confirms the illustrative policy is non-degenerate and says nothing about real deception effectiveness.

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
