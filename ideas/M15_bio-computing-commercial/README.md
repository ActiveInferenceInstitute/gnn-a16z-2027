<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M15 — We’ll see early commercial applications of bio-computing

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
| Code | `M15` |
| Number | 15 |
| GNN model name | Bio-Computing Validation Gate |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Life, Reengineered |
| Title | We’ll see early commercial applications of bio-computing |
| Contributors | Guy Wuollet |
| Contributor team | Frontier |
| Source heading | Guy Wuollet, Frontier: We’ll see early commercial applications of bio-computing |
| Source | [source anchor](https://www.a16z.news/i/229501557/guy-wuollet-frontier-well-see-early-commercial-applications-of-bio-computing) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 15 (M15) — Bio-Computing Validation Gate: six-panel evidence figure](../../manuscript/figures/models/M15.png)

**Model 15 (M15) — Bio-Computing Validation Gate.** Six-panel evidence figure for the Big Idea “We’ll see early commercial applications of bio-computing” (Guy Wuollet; Life, Reengineered), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M15/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_maturity(3: fragile_demo/viable_assay/commercial_architecture) × s_culture_health(2: oxidation_prone/microfluidic_stable); o0–o5 = joint observations over o_commercial(3: viability_failure/validation_signal/commercial_traction) × o_culture(2: culture_unstable/culture_stable); u0 = Stabilize cultures; u1 = Validate in drug discovery; u2 = Scale toward new architecture. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M15.png) · [vector PDF](../../manuscript/figures/models_pdf/M15.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M15/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M15/simulation.json`. Numbers (M15.1)–(M15.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M15

These equations instantiate the shared family definitions for **M15: Bio-Computing Validation Gate** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_maturity (Platform maturity, 3 levels)`; `s_culture_health (Culture health engineering, 2 levels)`; `o_commercial (Commercial/viability readout, 3 levels)`; `o_culture (Culture stability readout, 2 levels)`; `u_0 = Stabilize cultures`; `u_1 = Validate in drug discovery`; `u_2 = Scale toward new architecture`

**M15.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Stabilize cultures`, `Validate in drug discovery`, and `Scale toward new architecture`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.317532, 0.345662, 0.170191, 0.0575821, 0.0900856, 0.018948)
\qquad \text{(M15.1)}
$$

**M15.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.4588, 0.1612, 0.1776, 0.0624, 0.1036, 0.0364)
\qquad \text{(M15.2)}
$$

**M15.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.7, -1.8, -0.2, 0.7, 1.8, 2.7)
\qquad \text{(M15.3)}
$$

**M15.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M15.4)}
$$

**M15.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.46, 0.24, 0.3)
\qquad \text{(M15.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “viability_failure × culture_stable” (index 1, C = -1.800); the prior is `D = (0.4588, 0.1612, 0.1776, 0.0624, 0.1036, 0.0364)` and the posterior after that observation is `q0 = (0.3175, 0.3457, 0.1702, 0.0576, 0.0901, 0.0189)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -1.048. Values are copied from [`evidence/worked_examples/M15.json`](../../evidence/worked_examples/M15.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Stabilize cultures** (selected) | (0.071, 0.242, 0.129, 0.425, 0.033, 0.100) | (0.170, 0.158, 0.175, 0.332, 0.046, 0.120) | -0.136 | +0.301 | +0.165 | 0.460 | 0.9790 | yes (max \|Δ\| = 1.13e-07) |
| u1 — Validate in drug discovery | (0.185, 0.217, 0.182, 0.194, 0.112, 0.110) | (0.258, 0.149, 0.182, 0.217, 0.069, 0.125) | -0.388 | +0.350 | -0.038 | 0.240 | 0.0200 | yes (max \|Δ\| = 4.94e-08) |
| u2 — Scale toward new architecture | (0.263, 0.272, 0.119, 0.103, 0.137, 0.105) | (0.314, 0.155, 0.170, 0.165, 0.075, 0.121) | -0.585 | +0.341 | -0.244 | 0.300 | 9.22e-04 | yes (max \|Δ\| = 7.31e-08) |

Highest policy probability at t = 0: u0 — Stabilize cultures, `q(π=u0) = 0.9790`, with EU = -0.136, IG = +0.301, and neg-EFE = +0.165 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Stabilize cultures (matches highest-probability action: yes). Max |Δneg-EFE| = 1.13e-07; max |Δq(π)| = 4.94e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Stabilize cultures”) and observation `o0` (“viability_failure × culture_unstable”), the predicted next state is `p1 = (0.0706, 0.2421, 0.1291, 0.4252, 0.0328, 0.1003)`, the unnormalized update is `(0.0484, 0.0702, 0.0297, 0.0150, 0.0053, 0.0010)`, and the posterior is `q1 = (0.2856, 0.4138, 0.1753, 0.0882, 0.0314, 0.0057)`. PyMDP's committed `simulation.beliefs[1]` is `(0.2856, 0.4138, 0.1753, 0.0882, 0.0314, 0.0057)`, with maximum absolute error 8.04e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The venture lead must infer the joint state of s_maturity (fragile_demo, viable_assay, commercial_architecture) and s_culture_health (oxidation_prone, microfluidic_stable) from o_commercial (viability_failure, validation_signal, commercial_traction) and o_culture (culture_unstable, culture_stable). Living cultures crash even at commercial scale and stable readouts can be noisy, so stage and health must be inferred jointly.

### Epistemic value

Stabilization tests and improves culture health, validation probes commercial usefulness of a viable assay, and scaling tests whether a viable/stable platform converts toward architecture; exact modality information gain is recomputed from the factored matrices in evidence rather than assumed, and maintenance may be pragmatically required even when not the most informative probe.

### Pragmatic value

C_commercial = (-2.2, 0.3, 2.3) and C_culture = (-0.5, 0.4) reward commercial traction and stable cultures while penalizing viability failure. Stabilizing is pragmatic for fragile/oxidation-prone states, scaling for viable/stable assays, and validation for sustaining commercial traction; E = (0.46, 0.24, 0.30) tilts toward sustaining cultures.

### Policy reading

The intended policy is a staging gate: stabilize fragile or oxidation-prone cultures first, validate commercial utility once viable assays exist, and scale toward architecture only from a viable, microfluidically stable base while maintaining cultures to prevent crashes. Scaling fragile demos or maintaining cultures forever without validation/scale-up are diagnostic failures; exact seed traces and worked values are generated in evidence/worked_examples/M15.json and the manuscript table.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Stabilize cultures = 8; u1 Validate in drug discovery = 1; u2 Scale toward new architecture = 3 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.750 |
| Max single-action share | 0.667 |
| Preference gain | +0.698 |
| Mean chosen expected utility (EU) | 0.195 |
| Mean chosen information gain (IG) | 0.339 |
| Mean chosen neg-EFE | 0.534 |
| Policy entropy (normalized mean) | 0.347 |
| Belief entropy, initial → final | 0.831 → 0.530 (reduction +0.301) |
| EFE recomputation max abs error | 2.50e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.667 ≤ 0.8); preference-gain check met (PG +0.698 > 0); EFE-consistency check met (max |Δneg-EFE| 2.50e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.750 (met) | 0.667 (met) |
| Normalized action entropy | 0.512 | 0.750 |
| Preference gain (raw nats) | +0.774 | +0.698 |
| Mean chosen EU (raw nats) | 0.480 | 0.195 |
| Mean chosen IG | 0.313 | 0.339 |

Per-model analysis: [`evidence/active_inference/M15.json`](../../evidence/active_inference/M15.json). Recomputed from `evidence/models/M15/extracted.json`, `evidence/models/M15/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.400); normalized action entropy 0.579–0.836 (mean 0.685); preference gain +0.698–+1.864 (mean +1.358); max action share 0.500–0.667 (mean 0.567).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 8 / 1 / 3 | 3 | 0.750 | +0.698 | 0.667 | met |
| 1 | 6 / 1 / 5 | 3 | 0.836 | +1.489 | 0.500 | met |
| 2 | 6 / 0 / 6 | 2 | 0.631 | +1.323 | 0.500 | met |
| 3 | 6 / 0 / 6 | 2 | 0.631 | +1.414 | 0.500 | met |
| 4 | 8 / 0 / 4 | 2 | 0.579 | +1.864 | 0.667 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Stabilize cultures | u1 — Validate in drug discovery | u2 — Scale toward new architecture |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 172 (74.5%) | 9 (3.9%) | 50 (21.6%) |
| Best-IG grid points | 15 | 57 | 159 |
| Observed seed-0 action counts | 8 | 1 | 3 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.616); grid-optimal actions: u0 (Stabilize cultures), u1 (Validate in drug discovery), u2 (Scale toward new architecture); observed seed-0 actions: u0 (Stabilize cultures), u1 (Validate in drug discovery), u2 (Scale toward new architecture); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.221 | 0.129 | -0.092 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.594 | 0.536 | -0.058 |
| Preference range `max C - min C` (raw nats) | 3.500 | 5.400 | +1.900 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Advances in AI and tissue engineering are making bio-computing, growing neurons on chips as an alternative to silicon transistors, real enough for first commercial traction in 2027, starting with drug discovery and testing while microfluidics and bio-manufacturing mature.

### Request or prediction

Predicts that in 2027 bio-computing will see its first commercial traction, with initial applications in drug discovery and testing enabled by tissue samples in excess of 100M neurons, and that a transistor-supplanting architecture could follow in the decade to come.

### Source excerpt

> Similarly, in 2027, I expect we’ll see bio-computing’s first commercial traction.

Source: [Guy Wuollet, Frontier: We’ll see early commercial applications of bio-computing](https://www.a16z.news/i/229501557/guy-wuollet-frontier-well-see-early-commercial-applications-of-bio-computing) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Living neurons compute data in place without the compute-memory separation of silicon and are vastly more energy efficient, making them an attractive alternative to transistors.
2. Advances in AI accelerate adjacent fields and, like the earlier inflection in neural nets, could move bio-computing from decades of theory to scale quickly.
3. Companies claiming to grow tissue samples in silico in excess of 100M neurons suggest initial commercial applications in drug discovery and testing.
4. Progress in microfluidics to prevent tissue oxidation and in bio-manufacturing would keep living tissue viable long enough to validate commercial use, with a new computing architecture as the long-run prize.

### Bottleneck

Living things die: keeping neuron cultures viable at scale requires advances in microfluidics to prevent tissue oxidation and in bio-manufacturing, and the technology must prove commercial value before it can supplant silicon.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** A bio-computing platform or venture lead choosing among stabilizing cultures, validating in drug discovery, and scaling toward a new architecture.
- **Preference (`C`, modality log-preferences):** C_commercial = (-2.2, 0.3, 2.3) prefers commercial_traction over validation_signal over viability_failure, and C_culture = (-0.5, 0.4) prefers culture_stable over culture_unstable; composed C sums both modality vectors.
- **Dynamics (`B`, factor transitions):** B_maturity (3 action slices of 3x3) and B_culture_health (3 slices of 2x2) encode viability/commercialization mechanisms. Stabilize u[0] matures fragile->viable 0.54, holds viable 0.66, and maintains commercial 0.40 while building culture stability (oxidation->stable 0.70); validate u[1] is premature from fragile (0.56 stays), converts viable->commercial 0.52, and decays commercial back toward viable (0.54) with moderate stability support; scale u[2] converts viable->commercial 0.68 but backfires on fragile (0.74 stays) and erodes commercial (commercial 0.34, viable 0.54) while stressing cultures (stable->oxidation 0.30).
- **Prior (`D`, factor priors):** D_maturity = (0.62, 0.24, 0.14) starts mostly fragile and D_culture_health = (0.74, 0.26) starts mostly oxidation-prone, matching the essay's warning that living things die and that commercial traction is only beginning.
- **Habit (`E`, action prior):** E = (0.46, 0.24, 0.30) over Stabilize cultures, Validate in drug discovery, and Scale toward new architecture favors the operational default of sustaining cultures.
- **Key tradeoff:** Microfluidics and maintenance keep fragile tissue alive but cannot create traction, validation builds commercial revenue while depending on culture stability, and scaling converts viable assays strongly but kills fragile cultures and erodes commercial architecture without maintenance.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_maturity` | Platform maturity | 3 | fragile_demo / viable_assay / commercial_architecture | Whether neuron-on-chip work is a fragile demo, a viable large-scale assay, or a commercial bio-computing architecture. |
| 1 | `s_culture_health` | Culture health engineering | 2 | oxidation_prone / microfluidic_stable | Whether microfluidics and bio-manufacturing keep living neuron cultures oxidation-prone or microfluidically stable. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_commercial` | Commercial/viability readout | 3 | viability_failure / validation_signal / commercial_traction | Observed readout: tissue viability failure, drug-discovery validation signal, or commercial traction. |
| 1 | `o_culture` | Culture stability readout | 2 | culture_unstable / culture_stable | Observed culture stability: unstable tissue with oxidation/contamination risk or stable perfused culture. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| 100M-neuron tissue target | `threshold` | Tissue-scale viability above the essay's cited 100M-neuron order of magnitude needed for drug-discovery applications. | State factor s_maturity viable_assay and o_commercial validation_signal/commercial_traction thresholds. |
| Microfluidic oxidation control | `instrument` | Microfluidics and bio-manufacturing controls that prevent tissue oxidation and keep neuron cultures alive. | State factor s_culture_health oxidation_prone/microfluidic_stable and u[0] Stabilize cultures B_culture_health slice. |
| Culture crash event | `failure_mode` | Living tissue dies unexpectedly even at commercial scale, eroding validation and traction. | A_commercial viability_failure probabilities in commercial states (0.28 oxidation, 0.08 stable) and o_culture unstable readouts. |
| Drug-discovery validation contract | `incentive` | Paying assay/validation work in drug discovery and testing that provides early commercial signal and revenue. | Action u[1] Validate in drug discovery and o_commercial validation_signal/commercial_traction rewards in C_commercial. |
| Bio-manufacturing scale-up | `action_lever` | Scaling tissue production and computing architecture toward the transistor-supplanting prize, which stresses fragile cultures. | Action u[2] Scale toward new architecture in B_maturity and B_culture_health slices with backfire on fragile/oxidation-prone states. |
| Silicon transistor benchmark | `constraint` | The external silicon compute-memory and energy-efficiency benchmark that bio-computing must eventually beat or complement. | Outside option not in u; reflected in commercial_architecture stakes of C_commercial (2.3) and long-run horizon motivation. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Stabilize cultures | Invest in microfluidics and bio-manufacturing to keep neuron cultures alive; matures fragile demos and improves culture health but cannot create commercial traction alone. |
| 1 | Validate in drug discovery | Advance neutron-on-chip tissue assays into drug discovery and testing; premature from fragile demos but converts viable assays toward commercial validation while sustaining contracts. |
| 2 | Scale toward new architecture | Invest in scaling bio-computing toward a general transistor-supplanting architecture; converts viable assays strongly, backfires on fragile or oxidation-prone cultures, and erodes without maintenance. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Guy Wuollet's expectation of early commercial traction for bio-computing in 2027: growing neurons on chips as an alternative to silicon transistors, computing data in place without compute-memory separation and with brain-like energy efficiency. The essay notes AI advances accelerate adjacent fields, that neural networks moved from theory to scale quickly after an inflection, and that the 2027 bet is first commercial traction while the catch is that living things die. Companies claim tissue samples in silico in excess of 100M neurons suggesting drug discovery/testing applications, but practice requires microfluidics to prevent oxidation and bio-manufacturing advances, with a transistor-supplanting architecture as long-run prize. The factored model separates platform maturity from culture health engineering and abstracts neuron biology, microfluidics physics, and the literal 100M figure.

### Modeling choices

- Decision maker is a bio-computing platform or venture lead choosing among stabilizing cultures, validating in drug discovery, and scaling toward a new architecture.
- State factors separate s_maturity (fragile_demo, viable_assay, commercial_architecture) from s_culture_health (oxidation_prone, microfluidic_stable), because living cultures can crash at any maturity and engineering health is a distinct lever.
- Observation modalities separate o_commercial (viability_failure, validation_signal, commercial_traction) from o_culture (culture_unstable, culture_stable), because commercial signals and stability readouts are different noisy observations.
- Three actions (Stabilize cultures, Validate in drug discovery, Scale toward new architecture) cover maintenance, initial commercial application, and long-run architecture bets.
- C_commercial and C_culture reward traction and stability; D_maturity starts fragile, D_culture_health starts oxidation-prone; E favors sustaining cultures; horizon 12 lets stabilize-validate-scale-maintain cycles interact.
- Factoring maturity from culture health explains why scaling can convert a viable assay yet kill fragile or oxidation-prone cultures, and why living-tissue failure persists at commercial scale; it remains a coarse illustrative model.

### Parameter rationale

- A_commercial and A_culture are authored illustrative priors, never fitted biological rates: commercial scale still shows viability_failure 0.28 under oxidation-prone health vs 0.08 stable; commercial_traction is 0.46 vs 0.76; stable readouts leak (0.36/0.42 oxidation-prone viable/commercial).
- B_maturity and B_culture_health encode mechanisms: stabilize matures fragile->viable 0.54 and builds stability 0.70 but cannot create traction alone; validate converts viable->commercial 0.52 but is premature from fragile (0.56 stays) and decays commercial to viable 0.54; scale converts viable->commercial 0.68 but backfires on fragile (0.74 stays) and stresses cultures (stable->oxidation 0.30).
- C_commercial = (-2.2, 0.3, 2.3) and C_culture = (-0.5, 0.4) are authored stakes reflecting viability-failure cost and traction/stability value, not measured biological or market utilities.
- D_maturity = (0.62, 0.24, 0.14), D_culture_health = (0.74, 0.26), and E = (0.46, 0.24, 0.30) are authored starting and habit priors, not fitted tissue or market data; all numbers are qualitative illustrations.

### Empirical anchors

- Maximum viable neuron count per culture, tissue viability duration, and crash/contamination rates under different microfluidic and bio-manufacturing regimes.
- Assay validation results in drug discovery and testing, including reproducibility and predictive validity versus conventional methods.
- Commercial traction measures such as paid pilots, validation contracts, and deployments tracked separately from announced claims.
- Energy efficiency, compute density relative to silicon, and fabrication yield/cost per viable culture at scale.

### Rival explanations

- Silicon and analog AI accelerators may improve faster on energy/cost, keeping bio-computing a niche research tool; the model leaves silicon as an outside option and omits its improvement curve.
- Claims of growing tissue samples exceeding 100M neurons may be irreproducible or insufficient for durable assays; the model assumes large viability is reachable through maintenance/scaling actions.
- Initial value may sit in conventional organoids, microphysiological systems, or ML-based drug discovery rather than living neuron computing.
- Regulatory, ethical, or supply-chain constraints absent from the two factors may dominate viability and commercialization; microfluidics/bio-manufacturing are compressed into transition probabilities.

### Policy reading

For bio-computing ventures and investors, the factored model implies a disciplined stage gate: invest first in microfluidics and stabilization to move fragile or oxidation-prone cultures toward viable, stable assays, validate commercial utility once viable, scale toward architecture only from a viable stable base, and keep maintaining commercial systems because living tissue can fail even after traction. It warns against mistaking a validation signal or premature claim for durable traction. These implications break down when silicon improves faster, biological viability hits hard limits, or regulation/ethics dominate; the factored POMDP is a staging heuristic, not a forecast.

### Revision conditions

- Independent replication of long-lived neuron cultures at scale and measurements of viability duration, contamination, and assay performance should replace illustrative A/B probabilities.
- Evidence of durable commercial validation or revenue in drug discovery/testing, or failure to reproduce it, should recalibrate s_maturity transitions and C stakes.
- If silicon energy-efficiency or cost trajectories or alternative biological substrates shift the competitive boundary, revise the outside option and architecture stakes.
- Failure-mode data separating biological viability from microfluidic oxidation and bio-manufacturing bottlenecks should expand or split the culture_health factor.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `tissue_viability_signal` | `state` | Observation of o_commercial and o_culture: tissue viability and microfluidic/bio-manufacturing stability signals mapped to viability_failure, validation_signal, commercial_traction, and culture stability levels. |
| `bio_compute_validation_result` | `evidence` | Observation of drug-discovery validation results and commercial traction evidence indicating whether bio-computing delivers value. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `biocompute_gate_decision` | `option` | Chosen gate action among Stabilize cultures, Validate in drug discovery, and Scale toward new architecture that downstream venture and lab models can treat as an observation. |
| `biocompute_maturity_stage` | `capability` | Inferred maturity and culture-health states (fragile/viable/commercial; oxidation-prone/stable) for downstream discovery and hardware models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Bio-computing platforms show first commercial traction in 2027, with viable large-scale neuron cultures used in drug discovery and testing and credible progress toward broader computing applications.
- **Failure signal:** Tissue viability remains too short-lived or microfluidics and bio-manufacturing fail to scale, leaving bio-computing without commercial applications.
- **Observable metrics:**
  - maximum viable neuron count per culture
  - tissue viability duration
  - number of commercial drug discovery or testing validations
  - energy efficiency relative to silicon compute

## Assumptions and limits

- This is an illustrative factored categorical POMDP with two state factors (3x2 joint states) and two observation modalities (3x2 joint observations); it is not an empirical forecast, not a 3x3x3 model, and not a test of the thesis.
- Factorized transitions assume platform maturity and culture-health engineering evolve conditionally independently given action; real biology, microfluidics, and manufacturing coupling are richer.
- Microfluidics, bio-manufacturing, viability, and commercialization compress into two factors and three actions; the silicon fallback is an outside option and the 100M-neuron figure is not modeled numerically.
- All A/B/C/D/E values are authored illustrative priors, not fitted biological or market data; recorded evidence covers generated rollouts and worked examples.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M15/extracted.json`](../../evidence/models/M15/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M15/simulation.json`](../../evidence/models/M15/simulation.json)
- Model evidence summary: [`evidence/models/M15/summary.json`](../../evidence/models/M15/summary.json)
- Active-inference analysis: [`evidence/active_inference/M15.json`](../../evidence/active_inference/M15.json)
- Worked two-step example: [`evidence/worked_examples/M15.json`](../../evidence/worked_examples/M15.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
