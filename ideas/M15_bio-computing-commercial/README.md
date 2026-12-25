<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M15 — We’ll see early commercial applications of bio-computing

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

**Model 15 (M15) — Bio-Computing Validation Gate.** Six-panel evidence figure for the Big Idea “We’ll see early commercial applications of bio-computing” (Guy Wuollet; Life, Reengineered), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M15/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Fragile tissue demo; s1 = Viable large-scale assay; s2 = Commercial bio-computing architecture; o0 = Viability failure; o1 = Validation signal; o2 = Commercial traction; u0 = Sustain and stabilize cultures; u1 = Validate in drug discovery and testing; u2 = Scale toward new architecture. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M15.png) · [vector PDF](../../manuscript/figures/models_pdf/M15.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M15/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M15/simulation.json`. Numbers (M15.1)–(M15.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M15

These equations instantiate the shared family definitions for **M15: Bio-Computing Validation Gate** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Fragile tissue demo`; `s_1 = Viable large-scale assay`; `s_2 = Commercial bio-computing architecture`; `o_0 = Viability failure`; `o_1 = Validation signal`; `o_2 = Commercial traction`; `u_0 = Sustain and stabilize cultures`; `u_1 = Validate in drug discovery and testing`; `u_2 = Scale toward new architecture`

**M15.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Sustain and stabilize cultures`, `Validate in drug discovery and testing`, and `Scale toward new architecture`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.175676, 0.761671, 0.0626536)
\qquad \text{(M15.1)}
$$

**M15.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.52, 0.31, 0.17)
\qquad \text{(M15.2)}
$$

**M15.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.1, 0.25, 2.3)
\qquad \text{(M15.3)}
$$

**M15.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M15.4)}
$$

**M15.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.38, 0.33, 0.29)
\qquad \text{(M15.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Validation signal” (index 1, C = +0.250); the prior is `D = (0.5200, 0.3100, 0.1700)` and the posterior after that observation is `q0 = (0.1757, 0.7617, 0.0627)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.467. Values are copied from [`evidence/worked_examples/M15.json`](../../evidence/worked_examples/M15.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Sustain and stabilize cultures | (0.173, 0.685, 0.142) | (0.208, 0.584, 0.208) | +0.188 | +0.379 | +0.567 | 0.380 | 2.77e-06 | yes (max \|Δ\| = 1.55e-08) |
| u1 — Validate in drug discovery and testing | (0.242, 0.544, 0.214) | (0.258, 0.487, 0.255) | +0.167 | +0.481 | +0.647 | 0.330 | 8.73e-06 | yes (max \|Δ\| = 1.58e-08) |
| **u2 — Scale toward new architecture** (selected) | (0.174, 0.239, 0.588) | (0.186, 0.280, 0.533) | +0.905 | +0.478 | +1.383 | 0.290 | 1.0000 | yes (max \|Δ\| = 6.42e-08) |

Highest policy probability at t = 0: u2 — Scale toward new architecture, `q(π=u2) = 1.0000`, with EU = +0.905, IG = +0.478, and neg-EFE = +1.383 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Scale toward new architecture (matches highest-probability action: yes). Max |Δneg-EFE| = 6.42e-08; max |Δq(π)| = 5.65e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Scale toward new architecture”) and observation `o0` (“Viability failure”), the predicted next state is `p1 = (0.1739, 0.2386, 0.5875)`, the unnormalized update is `(0.1496, 0.0191, 0.0176)`, and the posterior is `q1 = (0.8029, 0.1024, 0.0946)`. PyMDP's committed `simulation.beliefs[1]` is `(0.8029, 0.1024, 0.0946)`, with maximum absolute error 4.51e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

A venture or platform lead gating neuron-on-chip investment must estimate tissue maturity without direct access to culture health: viability failures, assay validation signals, and commercial traction each carry noise, and the starting belief is dominated by the fragile-demo state because living cultures can die.

### Epistemic value

Scaling toward a new architecture is the most informative move on our belief grid, winning the IG comparison at 160 of 231 points (grid mean 0.512 vs 0.499 for validation and 0.395 for sustaining cultures) because its result can land in fragile, viable, or commercial readouts. Validation is the IG leader across 71 mid-maturity points, including pure s1 (0.405 vs 0.383 for sustaining and 0.330 for scaling), while sustaining cultures never tops IG anywhere on the grid (0/231); its role is purely pragmatic survival at s0.

### Pragmatic value

Under C = (-2.1, 0.25, 2.3), sustaining cultures is the only move with positive EU at pure fragile s0 (0.187 vs -0.935 for scaling and -1.088 for validation) because it keeps tissue alive long enough to mature. Scaling converts viable s1 into commercial traction (EU 1.349 at pure s1), and validation holds s2 through contracts and revenue (EU 1.083 at pure s2). The prior D leaves sustaining (0.451) and scaling (0.546) close, so the opening observation resolves the route.

### Policy reading

Design intent is a validation gate: stabilize fragile cultures, scale once a viable large-scale assay is evident, and validate to preserve commercial traction, returning to culture work if viability slips. The seed-0 run yields u0=3, u1=4, u2=5 over trace 2-0-2-1-1-0-2-1-1-2-0-2, with mean chosen EU 0.855 and IG 0.398, so every gate action is used. Seed 4 begins without the fragile state and leans on validation, a belief-contingent shift rather than a collapse; remaining stuck in maintenance without scale-up or scaling from a fragile base would signal failed inference.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Sustain and stabilize cultures = 3; u1 Validate in drug discovery and testing = 4; u2 Scale toward new architecture = 5 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.981 |
| Max single-action share | 0.417 |
| Preference gain | +0.983 |
| Mean chosen expected utility (EU) | 0.855 |
| Mean chosen information gain (IG) | 0.398 |
| Mean chosen neg-EFE | 1.253 |
| Policy entropy (normalized mean) | 0.052 |
| Belief entropy, initial → final | 0.625 → 0.230 (reduction +0.395) |
| EFE recomputation max abs error | 1.79e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.417 ≤ 0.8); preference-gain check met (PG +0.983 > 0); EFE-consistency check met (max |Δneg-EFE| 1.79e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.750 (met) | 0.417 (met) |
| Normalized action entropy | 0.512 | 0.981 |
| Preference gain (raw nats) | +0.774 | +0.983 |
| Mean chosen EU (raw nats) | 0.480 | 0.855 |
| Mean chosen IG | 0.313 | 0.398 |

Per-model analysis: [`evidence/active_inference/M15.json`](../../evidence/active_inference/M15.json). Recomputed from `evidence/models/M15/extracted.json`, `evidence/models/M15/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.512–0.981 (mean 0.835); preference gain +0.983–+2.254 (mean +1.389); max action share 0.417–0.750 (mean 0.550).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 3 / 4 / 5 | 3 | 0.981 | +0.983 | 0.417 | met |
| 1 | 2 / 3 / 7 | 3 | 0.873 | +1.008 | 0.583 | met |
| 2 | 2 / 7 / 3 | 3 | 0.873 | +1.521 | 0.583 | met |
| 3 | 2 / 5 / 5 | 3 | 0.936 | +1.179 | 0.417 | met |
| 4 | 0 / 9 / 3 | 2 | 0.512 | +2.254 | 0.750 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Sustain and stabilize cultures | u1 — Validate in drug discovery and testing | u2 — Scale toward new architecture |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 64 (27.7%) | 43 (18.6%) | 124 (53.7%) |
| Best-IG grid points | 0 | 71 | 160 |
| Observed seed-0 action counts | 3 | 4 | 5 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.913); grid-optimal actions: u0 (Sustain and stabilize cultures), u1 (Validate in drug discovery and testing), u2 (Scale toward new architecture); observed seed-0 actions: u0 (Sustain and stabilize cultures), u1 (Validate in drug discovery and testing), u2 (Scale toward new architecture); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.221 | 0.223 | +0.002 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.594 | 0.672 | +0.077 |
| Preference range `max C - min C` (raw nats) | 3.500 | 4.400 | +0.900 |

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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A bio-computing platform or venture lead deciding whether to sustain and stabilize cultures, validate in drug discovery, or scale toward a new computing architecture.
- **Preference (`C`):** C = (-2.1, 0.25, 2.3) favors commercial validation: o2 (commercial traction) is most preferred, o1 (validation signal) next, and o0 (viability failure) least preferred.
- **Dynamics (`B`):** B encodes action-conditioned viability and traction. u0 sustain and stabilize cultures matures fragile s0 into viable s1 (next s1 0.76), holds s1 (0.68), but cannot hold commercial s2 (next s1 0.54, s2 0.28). u1 validate in drug discovery is premature from s0 (stays s0 0.74), sustains s1 (0.64), and keeps s2 alive through contracts and revenue (next s2 0.58, s1 0.34). u2 scale toward a new architecture mostly fails from s0 (stays s0 0.68), converts s1 strongly to s2 (0.72), and erodes s2 when repeated without maintenance (next s2 0.40, s1 0.46).
- **Prior (`D`):** D = (0.52, 0.31, 0.17) starts mostly in the fragile tissue-demo state, reflecting the essay's warning that living things die and that bio-computing is only now approaching first commercial traction.
- **Key tradeoff:** Investing in microfluidics and bio-manufacturing to keep fragile tissue alive, and in drug-discovery validation, versus scaling toward a transistor-supplanting architecture before viability is proven; the silicon fallback is an outside option rather than a modeled action because the essay's decision is whether and how far to push the bio-computing gate.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Fragile tissue demo | Neurons grow on chips but cultures are short-lived and microfluidics and bio-manufacturing are immature. |
| 1 | Viable large-scale assay | Tissue samples exceeding 100M neurons remain viable long enough to serve drug discovery and testing. |
| 2 | Commercial bio-computing architecture | Bio-computing achieves commercial traction and a credible path to a new computing architecture. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Viability failure | Tissue dies or oxidation and manufacturing limits prevent sustained operation. |
| 1 | Validation signal | Viable neuron cultures produce useful assay results and early commercial traction in drug discovery and testing. |
| 2 | Commercial traction | Demonstrated commercial deployment or credible progress toward a transistor-supplanting architecture. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Sustain and stabilize cultures | Invest in microfluidics and bio-manufacturing to keep neuron cultures alive and mature fragile demos into viable assays. |
| 1 | Validate in drug discovery and testing | Advance neuron-on-chip tissue assays into drug discovery and testing applications. |
| 2 | Scale toward new architecture | Invest in scaling bio-computing toward a general transistor-supplanting architecture. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `tissue_viability_signal` | `state` | Observed neuron culture viability and microfluidic or bio-manufacturing performance mapped to observations o0, o1, and o2. |
| `bio_compute_validation_result` | `evidence` | Assay or drug-discovery validation results indicating whether bio-computing delivers commercial value. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `biocompute_gate_decision` | `option` | The chosen gate decision (sustain cultures, validate, or scale) that downstream venture and lab models can treat as an observation. |
| `biocompute_maturity_stage` | `capability` | The inferred maturity stage of the bio-computing platform for downstream discovery and hardware models. |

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

- Illustrative 3x3x3 POMDP of the bio-computing validation gate, not an empirical forecast of tissue viability, commercial adoption, or silicon replacement; seeds 0-4 pass the recorded behavioral, preference-gain, and EFE-consistency checks.
- Microfluidics, bio-manufacturing, viability, and commercial traction are compressed into three states and actions; the 80-year history and 100M-neuron claim are not modeled numerically.
- All parameter values are illustrative priors, not fitted to biological or market data; the silicon fallback is an outside option rather than a fourth action.
- Sustaining cultures is deliberately not IG-maximal anywhere on the simplex even though it is pragmatically necessary from s0; epistemic prose follows the computed grid ranking rather than an intuition that maintenance is the probe.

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
