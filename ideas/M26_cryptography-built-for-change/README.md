<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M26 — Cryptography gets built for change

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
| Code | `M26` |
| Number | 26 |
| GNN model name | Crypto-Agility Upgrade Planner |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | Trust Under Fire |
| Title | Cryptography gets built for change |
| Contributors | Ittai Abraham, Justin Thaler |
| Contributor team | Frontier |
| Source heading | Cryptography gets built for change |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--7) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 26 (M26) — Crypto-Agility Upgrade Planner: six-panel evidence figure](../../manuscript/figures/models/M26.png)

**Model 26 (M26) — Crypto-Agility Upgrade Planner.** Six-panel evidence figure for the Big Idea “Cryptography gets built for change” (Ittai Abraham, Justin Thaler; Trust Under Fire), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M26/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Rigid assumption-bound design; s1 = Hardened but not agile; s2 = Agile and resilient design; o0 = Assumption under stress; o1 = Hedge absorbing pressure; o2 = Upgrade absorbed cleanly; u0 = Widen security margins; u1 = Layer defense in depth; u2 = Build agility and flexible hardware. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M26.png) · [vector PDF](../../manuscript/figures/models_pdf/M26.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M26/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M26/simulation.json`. Numbers (M26.1)–(M26.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M26

These equations instantiate the shared family definitions for **M26: Crypto-Agility Upgrade Planner** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Rigid assumption-bound design`; `s_1 = Hardened but not agile`; `s_2 = Agile and resilient design`; `o_0 = Assumption under stress`; `o_1 = Hedge absorbing pressure`; `o_2 = Upgrade absorbed cleanly`; `u_0 = Widen security margins`; `u_1 = Layer defense in depth`; `u_2 = Build agility and flexible hardware`

**M26.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Widen security margins`, `Layer defense in depth`, and `Build agility and flexible hardware`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.869565, 0.121118, 0.00931677)
\qquad \text{(M26.1)}
$$

**M26.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.64, 0.24, 0.12)
\qquad \text{(M26.2)}
$$

**M26.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.4, 0.5, 2.4)
\qquad \text{(M26.3)}
$$

**M26.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M26.4)}
$$

**M26.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.52, 0.28, 0.2)
\qquad \text{(M26.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Assumption under stress” (index 0, C = -2.400); the prior is `D = (0.6400, 0.2400, 0.1200)` and the posterior after that observation is `q0 = (0.8696, 0.1211, 0.0093)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.678. Values are copied from [`evidence/worked_examples/M26.json`](../../evidence/worked_examples/M26.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Widen security margins** (selected) | (0.143, 0.791, 0.066) | (0.308, 0.518, 0.174) | -0.064 | +0.129 | +0.065 | 0.520 | 0.8338 | yes (max \|Δ\| = 1.74e-07) |
| u1 — Layer defense in depth | (0.516, 0.273, 0.212) | (0.440, 0.318, 0.242) | -0.318 | +0.318 | 0.000 | 0.280 | 0.1599 | yes (max \|Δ\| = 1.22e-07) |
| u2 — Build agility and flexible hardware | (0.566, 0.262, 0.171) | (0.472, 0.319, 0.209) | -0.470 | +0.289 | -0.182 | 0.200 | 0.0062 | yes (max \|Δ\| = 1.22e-08) |

Highest policy probability at t = 0: u0 — Widen security margins, `q(π=u0) = 0.8338`, with EU = -0.064, IG = +0.129, and neg-EFE = +0.065 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Widen security margins (matches highest-probability action: yes). Max |Δneg-EFE| = 1.15e-07; max |Δq(π)| = 1.74e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Widen security margins”) and observation `o0` (“Assumption under stress”), the predicted next state is `p1 = (0.1426, 0.7911, 0.0663)`, the unnormalized update is `(0.0998, 0.2057, 0.0027)`, and the posterior is `q1 = (0.3239, 0.6674, 0.0086)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3239, 0.6674, 0.0086)`, with maximum absolute error 3.65e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The platform owner must infer whether the deployed system is a rigid assumption-bound design, hardened but not agile, or genuinely agile with flexible hardware. A rigid system can look hedged in normal operation (0.25), a hardened software stack can absorb a software-only upgrade while fixed hardware remains rigid (o2 from s1 = 0.14), a better attack can still stress hardened margins (o0 from s1 = 0.26), and redundant agile layers can read as hedging (o1 from s2 = 0.12).

### Epistemic value

Information gain arises when an action spreads predicted next-state outcomes across postures with different readout signatures. Margins probe rigid designs by revealing whether hardening holds; layering can resolve a hardened design into layered resilience or a stall; hardware-agility migration can resolve into rigid fallback, partial hardening, or a working agile posture, making its outcome informative even when its disruption risk is high. Because a software-only clean-upgrade readout is only weakly specific, the platform owner must watch whether stress, hedge, and clean-upgrade signals recur across actions rather than treating one clean upgrade as proof of agility.

### Pragmatic value

C = (-2.4, 0.5, 2.4) values clean scheduled replacement most, a holding hedge positively, and assumption stress strongly negatively. Widening margins is the pragmatic first hardening move from rigid; layering is the safer bridge from hardened to resilient; building algorithm agility and flexible hardware is disruption-prone from rigid or partially hardened designs yet is the sustaining move once agility and replaceable hardware exist. Over-applying margins to an agile design is pragmatically misaligned.

### Policy reading

Design intent: widen margins when rigid, layer defenses when hardened (avoiding risky hardware migration from a partially hardened state), and build or sustain agility and flexible hardware once agile. In the seed-0 diagnostic rollout (14 steps) action counts are u0/u1/u2 = [1, 7, 6] with max single-action share 0.500 and preference gain +0.956; sequence begins with margins then alternates layering and hardware agility as stress, hedge, and upgrade readouts revise belief. Seeds 0-4 all pass the recorded thresholds (max share 0.50-0.71, preference gain +0.956 to +2.535); seed 0 exercises all three actions, while seed 4 starts near s2 and exercises two.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 14 steps |
| Action counts (seed 0) | u0 Widen security margins = 1; u1 Layer defense in depth = 7; u2 Build agility and flexible hardware = 6 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.818 |
| Max single-action share | 0.500 |
| Preference gain | +0.956 |
| Mean chosen expected utility (EU) | 0.606 |
| Mean chosen information gain (IG) | 0.333 |
| Mean chosen neg-EFE | 0.939 |
| Policy entropy (normalized mean) | 0.168 |
| Belief entropy, initial → final | 0.383 → 0.268 (reduction +0.115) |
| EFE recomputation max abs error | 2.22e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +0.956 > 0); EFE-consistency check met (max |Δneg-EFE| 2.22e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Normalized action entropy | 0.000 | 0.818 |
| Preference gain (raw nats) | +1.221 | +0.956 |
| Mean chosen EU (raw nats) | 1.415 | 0.606 |
| Mean chosen IG | 0.082 | 0.333 |

Per-model analysis: [`evidence/active_inference/M26.json`](../../evidence/active_inference/M26.json). Recomputed from `evidence/models/M26/extracted.json`, `evidence/models/M26/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.600); normalized action entropy 0.545–0.818 (mean 0.720); preference gain +0.956–+2.535 (mean +1.576); max action share 0.500–0.714 (mean 0.571).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 1 / 7 / 6 | 3 | 0.818 | +0.956 | 0.500 | met |
| 1 | 0 / 8 / 6 | 2 | 0.622 | +1.578 | 0.571 | met |
| 2 | 1 / 7 / 6 | 3 | 0.818 | +1.371 | 0.500 | met |
| 3 | 1 / 8 / 5 | 3 | 0.797 | +1.442 | 0.571 | met |
| 4 | 0 / 4 / 10 | 2 | 0.545 | +2.535 | 0.714 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Widen security margins | u1 — Layer defense in depth | u2 — Build agility and flexible hardware |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 35 (15.2%) | 146 (63.2%) | 50 (21.6%) |
| Best-IG grid points | 0 | 69 | 162 |
| Observed seed-0 action counts | 1 | 7 | 6 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.826); grid-optimal actions: u0 (Widen security margins), u1 (Layer defense in depth), u2 (Build agility and flexible hardware); observed seed-0 actions: u0 (Widen security margins), u1 (Layer defense in depth), u2 (Build agility and flexible hardware); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.249 | 0.199 | -0.050 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.738 | 0.626 | -0.111 |
| Preference range `max C - min C` (raw nats) | 4.900 | 4.800 | -0.100 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Cryptography will move from fixed, decades-long designs to systems built for change, treating uncertainty about assumptions as an ordinary design constraint through wider security margins, algorithm agility, and defense in depth, and spurring flexible cryptographic hardware.

### Request or prediction

In 2027 cryptographic systems are expected to adopt security margins wide enough to absorb better attacks, agility so a weakened algorithm can be replaced, and defense in depth layering multiple approaches; because fixed-algorithm secure chips and hardware security modules cannot be patched like software, a new generation of flexible cryptographic hardware should follow.

### Source excerpt

> When a cryptographic system is built with agility as a first-order design priority, a weakened assumption would then mean nothing more than a scheduled upgrade.

Source: [Cryptography gets built for change](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--7) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Every cryptosystem rests on assumptions that may turn out to be wrong, and no one knows when unconditional cryptography will arrive.
2. Treating assumption risk as a default design constraint leads designers to widen security margins so systems can absorb better attacks.
3. Systems add agility so a weakened algorithm can be replaced in ongoing release cycles rather than after years-long redesigns.
4. Defense in depth layers multiple cryptographic approaches so one broken assumption does not compromise the whole system.
5. Since keys live in secure chips and hardware security modules built around fixed algorithms, the shift produces demand for more flexible cryptographic hardware, turning a weakened assumption into a scheduled upgrade.

### Bottleneck

Hardware is the catch: keys often live in secure chips and hardware security modules built around a fixed set of algorithms that cannot be patched the way software can, limiting how fast a weakened algorithm can be replaced.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Cryptography platform owner or security architect deciding how to harden a deployed cryptographic system against assumption failure, sequencing margins, defense in depth, and flexible hardware.
- **Preference (`C`):** C = (-2.4, 0.5, 2.4) ranks o2 clean upgrade absorption (2.4) above o1 hedge absorbing pressure (0.5) above o0 assumption under stress (-2.4), so clean scheduled replacement is the target, a holding hedge is positive, and stress is strongly penalized.
- **Dynamics (`B`):** Widening margins (u0) is the cheap rigid-to-hardened move (s0->s1 = 0.80) but cannot create replaceable hardware and ossifies agile systems (s2->s1 = 0.36); layering (u1) is the safer hardened-to-agile bridge (s1->s2 = 0.56) because hardware migration (u2) from hardened carries a 0.36 fallback risk to rigid; hardware agility (u2) stalls from rigid (s0->s0 = 0.60) and sustains agile designs (s2->s2 = 0.66) while over-engineering erodes them. The likelihood lets a hardened-but-rigid stack mimic a clean upgrade on software-only changes.
- **Prior (`D`):** D = (0.64, 0.24, 0.12) starts mostly in the rigid assumption-bound design left alone for decades, with a quarter hardened and only a small agile/flexible-hardware minority, matching the essay's fixed-hardware premise.
- **Key tradeoff:** Paying for margins and layering before an assumption fails versus committing to disruptive algorithm agility and flexible hardware; hardware migration is riskiest from a partially hardened state, margins ossify agile systems if over-applied, and software-only upgrades can masquerade as full agility.
- **Horizon:** 14 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Rigid assumption-bound design | Cryptosystem chosen once around a fixed algorithm with narrow margins and fixed-function hardware, with no practical replacement path. |
| 1 | Hardened but not agile | Wider margins or layered defenses absorb pressure, but the algorithm and secure hardware remain hard to replace. |
| 2 | Agile and resilient design | Replaceable algorithms, defense in depth, and flexible hardware make assumption failure a routine scheduled upgrade. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Assumption under stress | Evidence that a cryptographic assumption is weakening or facing better attacks; dominant for rigid design (0.70), still possible under stress on a hardened design (0.26), and rare for agile systems (0.04). |
| 1 | Hedge absorbing pressure | Margins or layered cryptography hold without a confirmed break; the main readout of a hardened design (0.60), but an untested rigid design can look hedged (0.25) and redundant agile layers can read as hedging (0.12). |
| 2 | Upgrade absorbed cleanly | A scheduled replacement or layered fallback handles a weakened assumption cleanly; dominant for agile flexible hardware (0.84), but a hardened software stack with fixed hardware can absorb a software-only upgrade and mimic this readout (0.14). |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Widen security margins | Widen security margins on the current algorithm; cheaply hardens a rigid design (s0->s1 = 0.80, s0->s0 = 0.14), sustains a hardened design without creating agility (s1->s1 = 0.76, s1->s2 = 0.08), and over-tightening margins ossifies an agile system (s2->s2 = 0.48, s2->s1 = 0.36, s2->s0 = 0.16). |
| 1 | Layer defense in depth | Layer multiple cryptographic approaches so one broken assumption does not compromise the whole system; complex to bolt onto a rigid design without margins (s0->s0 = 0.58, s0->s1 = 0.26, s0->s2 = 0.16), bridges hardened designs into layered resilience (s1->s2 = 0.56, s1->s1 = 0.36), and adds complexity without full agility once agile (s2->s2 = 0.50, s2->s1 = 0.34). |
| 2 | Build agility and flexible hardware | Build algorithm agility and flexible cryptographic hardware (HSMs, secure chips); slow and disruptive from rigid (s0->s0 = 0.60, s0->s1 = 0.26, s0->s2 = 0.14), carries hardware-migration disruption risk from hardened (s1->s0 = 0.36, s1->s1 = 0.28, s1->s2 = 0.36), and sustains an agile posture (s2->s2 = 0.66, s2->s1 = 0.22, s2->s0 = 0.12). |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `assumption_risk_signal` | `risk` | Observation of attacks or cryptanalytic progress that weakens a cryptographic assumption used by the system. |
| `hardware_agility_constraint` | `state` | Observation of whether keys live in fixed-algorithm secure chips or hardware security modules that cannot be patched like software. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `crypto_upgrade_path` | `option` | Three-level signal (widen margins u0, layer defense in depth u1, or build algorithm agility and flexible hardware u2) that downstream hardware and security models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Cryptographic systems ship with wide margins, replaceable algorithms, and layered defenses at ordinary release cadence, and a weakened algorithm is replaced through a scheduled upgrade rather than a crisis.
- **Failure signal:** Systems remain tied to fixed assumptions and un-patchable hardware, so a weakened algorithm cannot be replaced without breaking deployments.
- **Observable metrics:**
  - time from weakened assumption to replacement algorithm in production
  - number of independent cryptographic approaches layered in a system
  - share of deployed secure chips and hardware security modules that support algorithm agility
  - security margin maintained against improved attacks

## Assumptions and limits

- This 3x3x3 crypto-agility POMDP is a qualitative illustration, not a forecast or empirical test of the 2027 prediction; A/B/C/D/E are hand-set priors.
- Wide margins, defense in depth, and algorithm agility/flexible hardware collapse into three slices, leaving out concrete algorithms, key management, and hardware-module architectures.
- The hardened-to-rigid hardware-migration disruption risk (0.36) and the software-only clean-upgrade confusion (o2 from s1 = 0.14) are illustrative devices, not measured migration statistics.
- Seeds 0-4 all pass the recorded thresholds (max share 0.50-0.71, preference gain +0.956 to +2.535); clearing these diagnostics does not show real crypto-agility effectiveness.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M26/extracted.json`](../../evidence/models/M26/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M26/simulation.json`](../../evidence/models/M26/simulation.json)
- Model evidence summary: [`evidence/models/M26/summary.json`](../../evidence/models/M26/summary.json)
- Active-inference analysis: [`evidence/active_inference/M26.json`](../../evidence/active_inference/M26.json)
- Worked two-step example: [`evidence/worked_examples/M26.json`](../../evidence/worked_examples/M26.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
