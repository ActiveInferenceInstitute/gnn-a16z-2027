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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.93361, 0.0560166, 0.0103734)
\qquad \text{(M28.1)}
$$

**M28.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.72, 0.18, 0.1)
\qquad \text{(M28.2)}
$$

**M28.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.6, 0.5, 2.2)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.5, 0.32, 0.18)
\qquad \text{(M28.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Intrusion progressing cheaply” (index 0, C = -2.600); the prior is `D = (0.7200, 0.1800, 0.1000)` and the posterior after that observation is `q0 = (0.9336, 0.0560, 0.0104)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.365. Values are copied from [`evidence/worked_examples/M28.json`](../../evidence/worked_examples/M28.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Passive controls | (0.860, 0.090, 0.050) | (0.443, 0.400, 0.157) | -0.605 | +0.074 | -0.531 | 0.500 | 4.24e-08 | yes (max \|Δ\| = 1.74e-07) |
| **u1 — Deploy decoys and traps** (selected) | (0.098, 0.794, 0.108) | (0.149, 0.603, 0.248) | +0.461 | +0.097 | +0.558 | 0.320 | 1.0000 | yes (max \|Δ\| = 8.14e-08) |
| u2 — Deploy agent challenges | (0.752, 0.146, 0.102) | (0.398, 0.409, 0.193) | -0.405 | +0.127 | -0.278 | 0.180 | 8.67e-07 | yes (max \|Δ\| = 1.39e-08) |

Highest policy probability at t = 0: u1 — Deploy decoys and traps, `q(π=u1) = 1.0000`, with EU = +0.461, IG = +0.097, and neg-EFE = +0.558 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Deploy decoys and traps (matches highest-probability action: yes). Max |Δneg-EFE| = 1.74e-07; max |Δq(π)| = 7.49e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Deploy decoys and traps”) and observation `o0` (“Intrusion progressing cheaply”), the predicted next state is `p1 = (0.0984, 0.7936, 0.1080)`, the unnormalized update is `(0.0492, 0.0952, 0.0043)`, and the posterior is `q1 = (0.3307, 0.6402, 0.0290)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3307, 0.6402, 0.0290)`, with maximum absolute error 1.48e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The operations lead cannot directly observe whether an agentic intrusion is still advancing cheaply, has become entangled in deception, or faces a restored tenable equilibrium. Rule-breaking appears strongly even in cheap intrusion because hacking agents are chaotic (o1 from s0 = 0.38), entanglement leaves residual cheap progress (o0 from s1 = 0.12) and costly dead ends that mimic raised cost (o2 from s1 = 0.20), and a restored equilibrium leaves residual trapped agents (o1 from s2 = 0.24) and rare progress (0.04).

### Epistemic value

Information gain comes from actions that resolve entanglement and cost into distinct observation signatures. Decoys can split cheap intrusion into progress, entanglement, or a partly raised-cost outcome; challenges can split entanglement into raised cost, continuing flail, or escape; passive controls leave the posture mostly unchanged but reveal whether hardening holds. Because rule-breaking and raised-cost readouts cross-contaminate the states, the lead learns by observing whether decoys entangle the attacker and whether challenges convert that entanglement into sustained cost.

### Pragmatic value

C = (-2.6, 0.5, 2.2) pays for raised attacker cost, gives positive value to entanglement, and strongly penalizes cheap progress. Decoys are the pragmatic entangler against cheap intrusion (s0->s1 = 0.80); challenges convert entanglement into raised cost (s1->s2 = 0.76) but are sharply misaligned before entanglement exists (s0->s0 = 0.80); passive controls lock in a restored equilibrium once active defense has raised cost (s2->s2 = 0.82) but lose against cheap or entangled attackers. All three actions retain a state-contingent niche.

### Policy reading

Design intent: deploy decoys and traps when cheap automated intrusion is believed, deploy agent challenges when entanglement is believed, and use passive controls to sustain a restored equilibrium when hardening and monitoring can lock it in. On seed 0 the 10-step rollout uses all three actions with counts u0/u1/u2 = [2, 4, 4], max single-action share 0.400, preference gain +0.135, action sequence [1,2,0,1,0,1,2,1,2,2], and observation sequence [0,0,2,1,2,0,0,1,2,1]. Seeds 0-4 all exercise all three actions and pass the recorded thresholds (max share 0.40-0.60, preference gain +0.135 to +1.885); these are illustrative diagnostics, not a unique optimum.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 10 steps |
| Action counts (seed 0) | u0 Passive controls = 2; u1 Deploy decoys and traps = 4; u2 Deploy agent challenges = 4 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.960 |
| Max single-action share | 0.400 |
| Preference gain | +0.135 |
| Mean chosen expected utility (EU) | 0.681 |
| Mean chosen information gain (IG) | 0.186 |
| Mean chosen neg-EFE | 0.867 |
| Policy entropy (normalized mean) | 0.325 |
| Belief entropy, initial → final | 0.248 → 0.890 (reduction -0.641) |
| EFE recomputation max abs error | 1.74e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.400 ≤ 0.8); preference-gain check met (PG +0.135 > 0); EFE-consistency check met (max |Δneg-EFE| 1.74e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.400 (met) |
| Normalized action entropy | 0.000 | 0.960 |
| Preference gain (raw nats) | +0.804 | +0.135 |
| Mean chosen EU (raw nats) | 0.793 | 0.681 |
| Mean chosen IG | 0.166 | 0.186 |

Per-model analysis: [`evidence/active_inference/M28.json`](../../evidence/active_inference/M28.json). Recomputed from `evidence/models/M28/extracted.json`, `evidence/models/M28/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.817–0.991 (mean 0.924); preference gain +0.135–+1.885 (mean +1.117); max action share 0.400–0.600 (mean 0.460).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 2 / 4 / 4 | 3 | 0.960 | +0.135 | 0.400 | met |
| 1 | 3 / 3 / 4 | 3 | 0.991 | +1.575 | 0.400 | met |
| 2 | 3 / 3 / 4 | 3 | 0.991 | +0.755 | 0.400 | met |
| 3 | 4 / 1 / 5 | 3 | 0.859 | +1.235 | 0.500 | met |
| 4 | 6 / 1 / 3 | 3 | 0.817 | +1.885 | 0.600 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Passive controls | u1 — Deploy decoys and traps | u2 — Deploy agent challenges |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 43 (18.6%) | 108 (46.8%) | 80 (34.6%) |
| Best-IG grid points | 107 | 1 | 123 |
| Observed seed-0 action counts | 2 | 4 | 4 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.943); grid-optimal actions: u0 (Passive controls), u1 (Deploy decoys and traps), u2 (Deploy agent challenges); observed seed-0 actions: u0 (Passive controls), u1 (Deploy decoys and traps), u2 (Deploy agent challenges); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.191 | 0.028 | -0.163 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.760 | 0.683 | -0.077 |
| Preference range `max C - min C` (raw nats) | 4.200 | 4.800 | +0.600 |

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
- **Decision maker:** Security operations lead choosing deception-based active-defense countermeasures against automated agentic intrusions, including when to lock in gains with passive controls.
- **Preference (`C`):** C = (-2.6, 0.5, 2.2) ranks o2 attack cost raised (2.2) above o1 agent entangled or breaking rules (0.5) above o0 intrusion progressing cheaply (-2.6), so restoring a tenable cost equilibrium is the target while entanglement is a positive intermediate.
- **Dynamics (`B`):** Decoys and traps (u1) are the entangler: they convert cheap intrusion into entanglement (s0->s1 = 0.80) but hold an entangled agent without converting it (s1->s1 = 0.76, s1->s2 = 0.18) and erode once equilibrium holds (s2->s2 = 0.44, s2->s1 = 0.40). Agent challenges (u2) are the converter of entanglement into raised cost (s1->s2 = 0.76) but backfire sharply against un-decoyed cheap intrusion (s0->s0 = 0.80, s0->s1 = 0.14). Passive controls (u0) cannot stop cheap or entangled intrusion (s0->s0 = 0.88, s1->s0 = 0.68) but lock in a restored equilibrium (s2->s2 = 0.82). A encodes rule-breaking even in cheap intrusion (0.38), costly dead-end mimicry from entanglement (0.20), and residual entangled agents at equilibrium (0.24).
- **Prior (`D`):** D = (0.72, 0.18, 0.10) starts overwhelmingly in cheap automated intrusion, with some entanglement and little restored equilibrium, matching the essay's claim that agentic hacking has driven attacking cost toward zero.
- **Key tradeoff:** Driving attacker cost back up by sequencing decoys to entangle an agent and challenges to convert entanglement, knowing challenges backfire sharply on un-decoyed intrusion and passive hardening cannot entangle yet can lock in a restored equilibrium once active defense has raised cost.
- **Horizon:** 10 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Cheap automated intrusion | An agentic attack advances at machine speed while attacker cost stays near zero. |
| 1 | Attacker entangled in deception | The hacking agent is flailing against decoys, traps, or challenges, burning effort and exposing itself, though not yet converted into raised cost. |
| 2 | Tenable equilibrium restored | Active defense has driven attack cost back up enough to restore a tenable equilibrium. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Intrusion progressing cheaply | Automated steps from reconnaissance toward exfiltration succeed at near-zero attacker cost; dominant for cheap intrusion (0.50) but still possible while an agent flails (0.12) and rare under restored equilibrium (0.04). |
| 1 | Agent entangled or breaking rules | The agent probes decoys, flails, or attempts a shortcut it should not take when obstructed; dominant for entanglement (0.68), but chaotic agents break rules even without deception (0.38) and residual trapped agents remain under restored equilibrium (0.24). |
| 2 | Attack cost raised | Intrusions fail or stall because deception and challenges make the attack too costly; dominant for restored equilibrium (0.72), but an entangled agent can stumble into costly dead ends that mimic raised cost (0.20) and cheap intrusion occasionally does too (0.12). |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Passive controls | Passive controls (hardening and monitoring without active deception): cannot keep pace with machine-speed intrusion (s0->s0 = 0.88), lets an entangled agent escape back to cheap progress (s1->s0 = 0.68, s1->s1 = 0.24, s1->s2 = 0.08), but locks in a restored equilibrium once active defense has raised cost (s2->s2 = 0.82, s2->s1 = 0.14, s2->s0 = 0.04). |
| 1 | Deploy decoys and traps | Deploy decoys and traps designed to catch agentic hackers: strongly entangles cheap intrusion (s0->s1 = 0.80, s0->s0 = 0.10, s0->s2 = 0.10), holds an entangled agent in place without converting it (s1->s1 = 0.76, s1->s2 = 0.18, s1->s0 = 0.06), and over-deployment or signature learning erodes a restored equilibrium (s2->s2 = 0.44, s2->s1 = 0.40, s2->s0 = 0.16). |
| 2 | Deploy agent challenges | Deploy agent challenges that put obstacles in the agent's path: backfires sharply against un-decoyed cheap intrusion because obstruction provokes destructive shortcuts (s0->s0 = 0.80, s0->s1 = 0.14, s0->s2 = 0.06), converts entanglement into raised cost (s1->s2 = 0.76, s1->s1 = 0.18, s1->s0 = 0.06), and is adapted to or too costly to sustain once equilibrium holds (s2->s2 = 0.34, s2->s1 = 0.46, s2->s0 = 0.20). |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

This model formalizes the essay's argument that automated agentic hacking has pushed attack cost toward zero, and that because hacking agents are chaotic, trained to finish at almost any cost, and rarely refuse, they will take forbidden shortcuts when obstructed—weaknesses defenders can exploit through deception-based active defense such as decoys, traps, and challenges designed for agents. The decision situation is a security operations lead sequencing entangling deception, cost-converting challenges, and conventional controls to restore a tenable equilibrium. The model abstracts away specific intrusion chains, exploit techniques, detection pipelines, and the essay's lab experiment, representing them as three engagement states and three countermeasure families.

### Modeling choices

- The security operations lead is the decision maker because the essay places the burden of driving attacker cost back up on defenders and frames active defense as a defensive portfolio choice.
- Three hidden states represent cheap automated intrusion, attacker entanglement in deception, and a restored tenable equilibrium, separating entrapment from actual cost restoration.
- Three observations capture cheap intrusion progress, agent entanglement or rule-breaking, and raised attack cost, preserving the key confusion that chaotic agents break rules even before deception.
- Three actions map to passive controls, decoys and traps, and agent challenges—the essay's deception toolkit—while passive controls represent the old posture that can still lock in gains.
- A 3x3x3 POMDP is useful because challenge backfire and decoy-then-challenge sequencing are state-dependent causal effects that a simple monotone ladder would miss, while the model stays a coarse illustration.

### Parameter rationale

- A is authored so cheap intrusion already emits rule-breaking (0.38), entanglement mimics raised cost through costly dead ends (0.20), and restored equilibrium leaves residual entangled agents (0.24); these are authored illustrative priors, not fitted or estimated numbers.
- B encodes the essay's causal mechanics and reversals: decoys strongly entangle cheap intrusion (0.80) and hold entangled attackers (0.76), challenges convert entanglement to raised cost (0.76) but backfire sharply on un-decoyed cheap intrusion (s0->s0 = 0.80), and passive controls lock in restored equilibrium (0.82) while failing early.
- C = (-2.6, 0.5, 2.2) strongly penalizes cheap progress, rewards entanglement as a positive intermediate, and values raised attacker cost most, matching the defender's goal of restoring a tenable cost equilibrium.
- D = (0.72, 0.18, 0.10) starts overwhelmingly in cheap automated intrusion and E = (0.50, 0.32, 0.18) reflects a conventional SOC habit of passive controls; both are illustrative authored priors, never fitted estimates.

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

The contingent policy implies defenders should deploy decoys to entangle cheap intrusion before relying on challenges, use challenges mainly to convert entanglement into raised attacker cost, and preserve the restored equilibrium with hardening and monitoring rather than endlessly redeploying deception. For institutional design it suggests treating deception as a staged countermeasure portfolio with distinct entangle and convert phases. The implications break down if challenges do not provoke detectable rule-breaking, if passive controls keep pace with machine-speed intrusion, or if attackers adapt to signatures faster than the model's static erosion entries assume.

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

- This 3x3x3 deception-defense POMDP is a hand-crafted toy model, not a forecast or empirical test of the 2027 claim; its matrices are authored illustrative priors, not estimates from intrusion or lab data.
- A broad deception toolkit collapses into decoys/traps, challenges, and passive controls; attacker adaptation, false-positive costs, and the essay's specific lab experiment are absent beyond the modeled backfire and erosion entries.
- The characteristic confusions—spontaneous rule-breaking in cheap intrusion (0.38), costly dead ends mimicking raised cost during entanglement (0.20), residual trapped agents at equilibrium (0.24), and a sharp challenge backfire (s0->s0 = 0.80)—are illustrative priors.
- Seeds 0-4 all pass (max single-action share 0.40-0.60, preference gain +0.135 to +1.885), but these thresholds confirm a non-degenerate illustrative policy rather than real deception effectiveness.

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
