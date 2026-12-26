<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M26 — Cryptography gets built for change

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

**Model 26 (M26) — Crypto-Agility Upgrade Planner.** Six-panel evidence figure for the Big Idea “Cryptography gets built for change” (Ittai Abraham, Justin Thaler; Trust Under Fire), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M26/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s7 = joint states over s_stack(4: rigid_fixed_hsm/hardened_fixed_hsm/agile_fixed_chip/agile_flexible_chip) × s_assumption(2: assumption_sound/assumption_stressed); o0–o5 = joint observations over o_security_readout(3: assumption_break/hedge_holding/clean_upgrade) × o_hardware_readout(2: fixed_readout/flexible_readout); u0 = Widen security margins; u1 = Layer defense in depth; u2 = build_agility_flexible_hardware. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M26.png) · [vector PDF](../../manuscript/figures/models_pdf/M26.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M26/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M26/simulation.json`. Numbers (M26.1)–(M26.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M26

These equations instantiate the shared family definitions for **M26: Crypto-Agility Upgrade Planner** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_stack (Crypto stack posture, 4 levels)`; `s_assumption (Assumption status, 2 levels)`; `o_security_readout (Security readout, 3 levels)`; `o_hardware_readout (Hardware readout, 2 levels)`; `u_0 = Widen security margins`; `u_1 = Layer defense in depth`; `u_2 = build_agility_flexible_hardware`

**M26.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 8 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Widen security margins`, `Layer defense in depth`, and `build_agility_flexible_hardware`.

$$
q_{u}(s') = \sum_{s=0}^{7} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{7} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.6346, 0.03728, 0.2309, \ldots, 0.0005046, 0.0001328) \;[8 entries]
\qquad \text{(M26.1)}
$$

**M26.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{7} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{7} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{7} A[o_t,s']\sum_{s_{t-1}=0}^{7} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.4256, 0.1344, 0.1976, \ldots, 0.0456, 0.0144) \;[8 entries]
\qquad \text{(M26.2)}
$$

**M26.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.9, -1.7, 0.1, 1.3, 2, 3.2)
\qquad \text{(M26.3)}
$$

**M26.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{7}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M26.4)}
$$

**M26.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.5, 0.3, 0.2)
\qquad \text{(M26.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o2` — “hedge_holding × fixed_readout” (index 2, C = +0.100); the prior is `D = (0.4256, 0.1344, 0.1976, 0.0624, 0.0912, 0.0288, 0.0456, 0.0144)` and the posterior after that observation is `q0 = (0.6346, 0.0373, 0.2309, 0.0547, 0.0330, 0.0089, 0.0005, 0.0001)` (`simulation.beliefs[0]`). Prior-predictive expected preference = 0.156. Values are copied from [`evidence/worked_examples/M26.json`](../../evidence/worked_examples/M26.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Widen security margins | (0.111, 0.023, 0.651, 0.139, 0.044, 0.011, 0.017, 0.004) | (0.096, 0.013, 0.582, 0.078, 0.183, 0.049) | +0.382 | +0.164 | +0.546 | 0.500 | 0.0258 | yes (max \|Δ\| = 2.53e-08) |
| **u1 — Layer defense in depth** (selected) | (0.341, 0.063, 0.249, 0.055, 0.210, 0.053, 0.023, 0.006) | (0.111, 0.014, 0.520, 0.068, 0.203, 0.085) | +0.473 | +0.327 | +0.800 | 0.300 | 0.9016 | yes (max \|Δ\| = 1.69e-07) |
| u2 — build_agility_flexible_hardware | (0.454, 0.093, 0.216, 0.046, 0.104, 0.026, 0.050, 0.012) | (0.132, 0.014, 0.565, 0.063, 0.142, 0.084) | +0.286 | +0.382 | +0.668 | 0.200 | 0.0726 | yes (max \|Δ\| = 1.54e-07) |

Highest policy probability at t = 0: u1 — Layer defense in depth, `q(π=u1) = 0.9016`, with EU = +0.473, IG = +0.327, and neg-EFE = +0.800 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Layer defense in depth (matches highest-probability action: yes). Max |Δneg-EFE| = 8.76e-08; max |Δq(π)| = 1.69e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Layer defense in depth”) and observation `o0` (“assumption_break × fixed_readout”), the predicted next state is `p1 = (0.3409, 0.0632, 0.2495, 0.0550, 0.2100, 0.0528, 0.0230, 0.0055)`, the unnormalized update is `(0.0256, 0.0476, 0.0110, 0.0155, 0.0059, 0.0052, 0.0000, 0.0000)`, and the posterior is `q1 = (0.2314, 0.4294, 0.0991, 0.1399, 0.0531, 0.0467, 0.0003, 0.0001)`. PyMDP's committed `simulation.beliefs[1]` is `(0.2314, 0.4294, 0.0991, 0.1399, 0.0531, 0.0467, 0.0003, 0.0001)`, with maximum absolute error 3.55e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The platform owner must infer stack posture s_stack (rigid_fixed_hsm, hardened_fixed_hsm, agile_fixed_chip, agile_flexible_chip) and exogenous assumption status s_assumption (sound vs stressed) from o_security_readout and o_hardware_readout. Fixed-algorithm hardware can mimic a clean software-only upgrade, agile software on a fixed chip can mimic flexible hardware, and stress breaks rigid and hardened stacks differently.

### Epistemic value

Information gain comes from actions that separate noise from software agility and hardware replaceability: margins resolve rigid vs hardened behavior, layering can move hardened stacks to agile_fixed_chip, hardware/agility migration can resolve into rigid fallback, agile_fixed_chip, or agile_flexible_chip, and hardware readout exposes whether flexible chips are actually installed.

### Pragmatic value

C_security_readout = (-2.5, 0.5, 2.4) values clean absorption over hedges and strongly penalizes breaks; C_hardware_readout = (-0.4, 0.8) rewards replaceable hardware. Margins harden rigid (s_stack 0.80) and sustain hardened (0.82) but ossify agile stacks, layering bridges hardened to agile_fixed_chip (0.52), and hardware migration is slow from rigid, disruptive from hardened (0.44 fallback), converts agile_fixed_chip (0.28), and only partially sustains agile_flexible_chip (0.36).

### Policy reading

Design intent: widen margins when the stack is rigid, layer defenses when hardened to reach agile software without disruptive hardware migration, and use hardware/agility migration mainly to convert agile_fixed_chip into agile_flexible_chip and sustain it, accepting churn if repeated. In the seed-0 factored rollout the 14-step action counts are u0/u1/u2 = [0, 10, 4] with max single-action share 0.714, preference gain +0.672, action sequence [1,1,2,1,2,1,1,2,1,1,1,1,2,1], and joint-observation sequence [2,0,4,2,5,1,2,4,5,2,2,2,4,5]. All seeds 0-4 pass the recorded thresholds (max share 0.64-0.71, preference gain +0.365 to +2.080); implications break down if the modeled domain mechanisms or observations are falsified.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 15 connections; horizon 14 steps |
| Action counts (seed 0) | u0 Widen security margins = 0; u1 Layer defense in depth = 10; u2 build_agility_flexible_hardware = 4 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.545 |
| Max single-action share | 0.714 |
| Preference gain | +0.672 |
| Mean chosen expected utility (EU) | 0.909 |
| Mean chosen information gain (IG) | 0.416 |
| Mean chosen neg-EFE | 1.325 |
| Policy entropy (normalized mean) | 0.307 |
| Belief entropy, initial → final | 0.514 → 0.591 (reduction -0.077) |
| EFE recomputation max abs error | 2.25e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.714 ≤ 0.8); preference-gain check met (PG +0.672 > 0); EFE-consistency check met (max |Δneg-EFE| 2.25e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.714 (met) |
| Normalized action entropy | 0.000 | 0.545 |
| Preference gain (raw nats) | +1.221 | +0.672 |
| Mean chosen EU (raw nats) | 1.415 | 0.909 |
| Mean chosen IG | 0.082 | 0.416 |

Per-model analysis: [`evidence/active_inference/M26.json`](../../evidence/active_inference/M26.json). Recomputed from `evidence/models/M26/extracted.json`, `evidence/models/M26/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.545–0.593 (mean 0.564); preference gain +0.365–+2.080 (mean +0.987); max action share 0.643–0.714 (mean 0.686).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 10 / 4 | 2 | 0.545 | +0.672 | 0.714 | met |
| 1 | 0 / 9 / 5 | 2 | 0.593 | +1.108 | 0.643 | met |
| 2 | 0 / 10 / 4 | 2 | 0.545 | +0.365 | 0.714 | met |
| 3 | 0 / 9 / 5 | 2 | 0.593 | +0.708 | 0.643 | met |
| 4 | 0 / 10 / 4 | 2 | 0.545 | +2.080 | 0.714 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Widen security margins | u1 — Layer defense in depth | u2 — build_agility_flexible_hardware |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 3 (1.3%) | 169 (73.2%) | 59 (25.5%) |
| Best-IG grid points | 3 | 7 | 221 |
| Observed seed-0 action counts | 0 | 10 | 4 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.577); grid-optimal actions: u0 (Widen security margins), u1 (Layer defense in depth), u2 (build_agility_flexible_hardware); observed seed-0 actions: u1 (Layer defense in depth), u2 (build_agility_flexible_hardware); unused in seed 0: u0 (Widen security margins); grid-optimal actions never observed (unexercised key actions): u0 (Widen security margins); observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 2 of 3 actions in its seed-0 rollout; the unused action is policy-optimal on part of the belief simplex but unexercised at seed 0, while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.249 | 0.110 | -0.139 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.738 | 0.624 | -0.113 |
| Preference range `max C - min C` (raw nats) | 4.900 | 6.100 | +1.200 |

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

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** Cryptography platform owner or security architect sequencing margins, layering, and algorithm/hardware agility under assumption risk.
- **Preference (`C`, modality log-preferences):** C_security_readout = (-2.5, 0.5, 2.4) over outcomes (assumption_break, hedge_holding, clean_upgrade); C_hardware_readout = (-0.4, 0.8) over outcomes (fixed_readout, flexible_readout); the composed joint preference sums all modality vectors.
- **Dynamics (`B`, factor transitions):** B_stack is action-controlled over ['rigid_fixed_hsm', 'hardened_fixed_hsm', 'agile_fixed_chip', 'agile_flexible_chip']: u0 (from rigid_fixed_hsm: rigid_fixed_hsm 0.14, hardened_fixed_hsm 0.80, agile_fixed_chip 0.04, agile_flexible_chip 0.02, from hardened_fixed_hsm: rigid_fixed_hsm 0.12, hardened_fixed_hsm 0.82, agile_fixed_chip 0.04, agile_flexible_chip 0.02, from agile_fixed_chip: rigid_fixed_hsm 0.14, hardened_fixed_hsm 0.42, agile_fixed_chip 0.40, agile_flexible_chip 0.04, from agile_flexible_chip: rigid_fixed_hsm 0.10, hardened_fixed_hsm 0.34, agile_fixed_chip 0.14, agile_flexible_chip 0.42); u1 (from rigid_fixed_hsm: rigid_fixed_hsm 0.56, hardened_fixed_hsm 0.28, agile_fixed_chip 0.14, agile_flexible_chip 0.02, from hardened_fixed_hsm: rigid_fixed_hsm 0.08, hardened_fixed_hsm 0.36, agile_fixed_chip 0.52, agile_flexible_chip 0.04, from agile_fixed_chip: rigid_fixed_hsm 0.12, hardened_fixed_hsm 0.32, agile_fixed_chip 0.48, agile_flexible_chip 0.08, from agile_flexible_chip: rigid_fixed_hsm 0.08, hardened_fixed_hsm 0.26, agile_fixed_chip 0.14, agile_flexible_chip 0.52); u2 (from rigid_fixed_hsm: rigid_fixed_hsm 0.62, hardened_fixed_hsm 0.26, agile_fixed_chip 0.08, agile_flexible_chip 0.04, from hardened_fixed_hsm: rigid_fixed_hsm 0.44, hardened_fixed_hsm 0.28, agile_fixed_chip 0.20, agile_flexible_chip 0.08, from agile_fixed_chip: rigid_fixed_hsm 0.10, hardened_fixed_hsm 0.18, agile_fixed_chip 0.44, agile_flexible_chip 0.28, from agile_flexible_chip: rigid_fixed_hsm 0.14, hardened_fixed_hsm 0.28, agile_fixed_chip 0.22, agile_flexible_chip 0.36). B_assumption is uncontrolled over ['assumption_sound', 'assumption_stressed']: from assumption_sound: assumption_sound 0.88, assumption_stressed 0.12; from assumption_stressed: assumption_sound 0.32, assumption_stressed 0.68.
- **Prior (`D`, factor priors):** D_stack = (0.56, 0.26, 0.12, 0.06) over ['rigid_fixed_hsm', 'hardened_fixed_hsm', 'agile_fixed_chip', 'agile_flexible_chip']; D_assumption = (0.76, 0.24) over ['assumption_sound', 'assumption_stressed']; factor priors compose into the joint prior over all joint states.
- **Habit (`E`, action prior):** E = (0.5, 0.3, 0.2) over actions (Widen security margins, Layer defense in depth, build_agility_flexible_hardware).
- **Key tradeoff:** Paying for margins and layering before an assumption fails versus disruptive algorithm and hardware migration; hardware migration is riskiest from a partially hardened stack, margins ossify agile stacks, and fixed-algorithm HSMs can mimic software-only clean upgrades.
- **Horizon:** 14 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_stack` | Crypto stack posture | 4 | rigid_fixed_hsm / hardened_fixed_hsm / agile_fixed_chip / agile_flexible_chip | Cross-product of algorithm agility (rigid, hardened, agile) and hardware replaceability (fixed-function HSM vs flexible secure chip). |
| 1 | `s_assumption` | Assumption status | 2 | assumption_sound / assumption_stressed | Whether the cryptographic assumption is holding or under credible attack. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_security_readout` | Security readout | 3 | assumption_break / hedge_holding / clean_upgrade | Observed security outcome under stress or upgrade. |
| 1 | `o_hardware_readout` | Hardware readout | 2 | fixed_readout / flexible_readout | Observed replaceability of the key hardware. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Fixed-algorithm HSM | `constraint` | Hardware security modules and secure chips built around a fixed set of algorithms that cannot be patched like software. | Encoded by s_stack levels rigid_fixed_hsm, hardened_fixed_hsm, and agile_fixed_chip that lack flexible hardware; u2 alone can reach agile_flexible_chip. |
| Flexible secure chip | `instrument` | A new generation of cryptographic hardware whose algorithms can be replaced in ongoing release cycles. | s_stack level agile_flexible_chip; reached from agile_fixed_chip under u2 (0.28) and sustained best by u2 (0.36) while u1 keeps agile_fixed_chip at 0.48. |
| Assumption-stress shock | `threshold` | An otherwise ordinary cryptographic assumption can become stressed or fail without warning, persisting until addressed. | Uncontrolled s_assumption factor with B_assumption persistence (sound 0.88, stressed 0.68) and A_security_readout consequence. |
| Software-only upgrade mimic | `observation_signal` | A hardened software stack with fixed hardware can absorb a software-only upgrade and appear cleanly upgraded. | o_security_readout clean_upgrade probabilities for hardened/agile_fixed states (0.23 quiet, 0.14 stressed; 0.68 quiet, 0.62 stressed). |
| Hardware migration disruption | `failure_mode` | Migrating keys to flexible cryptographic hardware from a partially hardened stack can disrupt deployments and fall back to rigid design. | B_stack u2 from hardened_fixed_hsm: 0.44 to rigid_fixed_hsm, 0.28 hardened, 0.20 agile_fixed, 0.08 agile_flexible. |
| Margin ossification | `failure_mode` | Over-tightening security margins on an agile stack can freeze parameter choices and push it back toward hardened rigidity. | B_stack u0 from agile_flexible_chip: 0.34 to hardened_fixed_hsm, 0.14 to agile_fixed_chip, 0.42 stays agile_flexible, 0.10 rigid. |
| Crypto-agility release cadence | `institution` | Cryptography moves from once-in-decades redesigns to ongoing release cycles where a weakened assumption triggers a scheduled upgrade. | Horizon 14 with o_security_readout clean_upgrade and C_security_readout height 2.4; repeated u2 sustain is only partial to require continued maintenance. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Widen security margins | Action Widen security margins acts through action slice u0: s_stack: rigid_fixed_hsm->hardened_fixed_hsm 0.80; hardened_fixed_hsm->hardened_fixed_hsm 0.82; agile_fixed_chip->hardened_fixed_hsm 0.42; agile_flexible_chip->agile_flexible_chip 0.42 \| s_assumption: assumption_sound->assumption_sound 0.88; assumption_stressed->assumption_stressed 0.68. |
| 1 | Layer defense in depth | Action Layer defense in depth acts through action slice u1: s_stack: rigid_fixed_hsm->rigid_fixed_hsm 0.56; hardened_fixed_hsm->agile_fixed_chip 0.52; agile_fixed_chip->agile_fixed_chip 0.48; agile_flexible_chip->agile_flexible_chip 0.52 \| s_assumption: assumption_sound->assumption_sound 0.88; assumption_stressed->assumption_stressed 0.68. |
| 2 | build_agility_flexible_hardware | Action build_agility_flexible_hardware acts through action slice u2: s_stack: rigid_fixed_hsm->rigid_fixed_hsm 0.62; hardened_fixed_hsm->rigid_fixed_hsm 0.44; agile_fixed_chip->agile_fixed_chip 0.44; agile_flexible_chip->agile_flexible_chip 0.36 \| s_assumption: assumption_sound->assumption_sound 0.88; assumption_stressed->assumption_stressed 0.68. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

This model formalizes the essay's claim that cryptography moves from once-chosen decade-long designs to ongoing release cycles because every cryptosystem rests on assumptions that may fail; the field treats assumption uncertainty as an ordinary design constraint through wider security margins, algorithm agility, and defense in depth, while keys in secure chips and hardware security modules built around fixed algorithms cannot be patched like software and therefore require more flexible cryptographic hardware. The decision situation is a platform owner sequencing margins, layering, and algorithm/hardware agility before and during assumption stress. The model abstracts concrete algorithms, key management, standards cycles, and supply chains into two state factors: a 4-level stack posture combining algorithm agility (rigid, hardened, agile) with fixed-function versus flexible hardware, and a 2-level exogenous assumption-stress factor.

### Modeling choices

- A cryptography platform owner is the decision maker because margins, layering, and agility/flexible hardware are deployed system design commitments with different hardware constraints.
- Two state factors keep the hardware catch explicit: s_stack (rigid_fixed_hsm, hardened_fixed_hsm, agile_fixed_chip, agile_flexible_chip) folds software agility and hardware replaceability into a 4-level factor, while s_assumption (sound, stressed) is an uncontrolled 2-level shock factor.
- Two observation modalities separate the security outcome (assumption_break, hedge_holding, clean_upgrade) from the hardware readout (fixed_readout, flexible_readout), exposing software-only clean-upgrade mimicry and false hardware agility.
- Three actions encode the essay's named levers: widen_margins, layer_defense_in_depth, and build_agility_flexible_hardware.
- A 8-joint-state, 6-joint-observation factored POMDP is small enough for fast simulation yet distinguishes the hardware chokepoint from software hardening and preserves assumption shocks as an independent factor.

### Parameter rationale

- A_security_readout is authored so rigid stacks break under stress (0.80), hardened stacks read hedge most (0.72 sound, 0.54 stressed), agile_fixed_chip mimics clean upgrades (0.68 sound, 0.62 stressed), and agile_flexible_chip reads clean (0.85); A_hardware_readout lets software agility mimic flexible hardware (0.30 for agile_fixed_chip) while flexible chips read 0.95; these are illustrative authored priors, never fitted numbers.
- B_stack encodes the hardware chokepoint and reversals: margins harden rigid (.80) and sustain hardened (.82) but ossify agile stacks, layering bridges hardened to agile_fixed_chip (.52), hardware migration stalls from rigid (.62), falls back to rigid from hardened (.44) with only .08 flexible, converts agile_fixed_chip to agile_flexible_chip (.28), and only partially sustains flexible stacks (.36).
- C_security_readout = (-2.5, 0.5, 2.4) and C_hardware_readout = (-0.4, 0.8) value clean absorption and replaceable hardware most while penalizing assumption breaks; all are illustrative stakes, not fitted utilities.
- D_stack = (0.56, 0.26, 0.12, 0.06), D_assumption = (0.76, 0.24), and E = (0.50, 0.30, 0.20) start near fixed-function hardware with a margins habit; all are authored illustrative priors, not measured distributions.

### Empirical anchors

- Elapsed time from a weakened cryptographic assumption to a production replacement, and how often replacement requires hardware changes or new secure chips.
- Count and independence of cryptographic approaches layered in deployed systems, and whether layered hedges actually survive a single broken assumption.
- Share of deployed hardware security modules and secure chips that can accept new algorithms versus fixed-function devices.
- Measured security margins against improved attacks and rates of software-only upgrades that leave fixed hardware constraints untouched.

### Rival explanations

- A pure software-upgrade story holds that algorithm agility alone solves assumption risk; the model can compare agility against margins and layering, but cannot represent policy, standards, or certification bottlenecks that delay software changes.
- A margins-first story holds that wider keys and parameters indefinitely absorb better attacks; the model captures margins hardening rigid systems but cannot represent quantitative cryptanalytic cost curves or whether a margin buys enough time for migration.
- A hardware-replacement story holds that flexible hardware dominates all other levers; the model includes migration disruption from partially hardened designs but abstracts supply limits, cost, and the installed base of fixed-function devices.

### Policy reading

Design intent: widen margins when the stack is rigid, layer defenses when hardened to reach agile software without disruptive hardware migration, and use hardware/agility migration mainly to convert agile_fixed_chip into agile_flexible_chip and sustain it, accepting churn if repeated. In the seed-0 factored rollout the 14-step action counts are u0/u1/u2 = [0, 10, 4] with max single-action share 0.714, preference gain +0.672, action sequence [1,1,2,1,2,1,1,2,1,1,1,1,2,1], and joint-observation sequence [2,0,4,2,5,1,2,4,5,2,2,2,4,5]. All seeds 0-4 pass the recorded thresholds (max share 0.64-0.71, preference gain +0.365 to +2.080); implications break down if the modeled domain mechanisms or observations are falsified.

### Revision conditions

- Evidence that hardware security modules and secure chips can be upgraded in place with low disruption would reduce the s1-to-s0 migration-risk entry and change the layering-versus-agility tradeoff.
- Data showing that cleaner architectural separation lets software agility absorb upgrades without fixed-hardware blockers would lower the o2-from-s1 mimicry entry.
- Evidence that wider margins do not ossify agile systems and can be adjusted without losing replaceability would revise the u0 entry on s2.
- Measurement of actual assumption-failure timelines and attack improvements would be needed to replace the authored C stakes and stress probabilities with calibrated values.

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

- This is a 12-joint-state, 6-joint-observation illustrative factored categorical POMDP (state factors s_stack and s_assumption, observation modalities o_security_readout and o_hardware_readout), not an empirical forecast or test of the 2027 thesis; all matrix entries are authored illustrative priors, not fitted estimates.
- The model compresses a rich real situation into two state factors and two observation modalities; the folded mechanisms (Fixed-algorithm HSM; Flexible secure chip; Assumption-stress shock) are represented only through factor levels, transition entries, and custom-element notes.
- Seeds 0-4 all pass the recorded thresholds (max single-action share 0.64-0.71, preference gain +0.365 to +2.080); clearing these diagnostics does not establish real-world validity or a unique policy optimum.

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
