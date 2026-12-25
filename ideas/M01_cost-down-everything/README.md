<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M01 — Cost down everything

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
| Code | `M01` |
| Number | 1 |
| GNN model name | Cost-Down Learning Curve |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Intelligence Gets Physical |
| Title | Cost down everything |
| Contributors | Jess Leão |
| Contributor team | American Dynamism |
| Source heading | Jess Leão, American Dynamism: Cost down everything |
| Source | [source anchor](https://www.a16z.news/i/229501557/jess-leao-american-dynamism-cost-down-everything) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prescription` |
| Call to builders | no |

## Figure

![Model 1 (M01) — Cost-Down Learning Curve: six-panel evidence figure](../../manuscript/figures/models/M01.png)

**Model 1 (M01) — Cost-Down Learning Curve.** Six-panel evidence figure for the Big Idea “Cost down everything” (Jess Leão; Intelligence Gets Physical), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M01/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Early and expensive; s1 = Learning rate proven, volume scaling; s2 = Mature low-cost equilibrium; o0 = High cost pressure; o1 = Emerging cost decline; o2 = Low-cost equilibrium; u0 = Pilot small batch; u1 = Commit volume; u2 = Verticalize and automate. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M01.png) · [vector PDF](../../manuscript/figures/models_pdf/M01.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M01/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M01/simulation.json`. Numbers (M01.1)–(M01.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M01

These equations instantiate the shared family definitions for **M01: Cost-Down Learning Curve** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Early and expensive`; `s_1 = Learning rate proven, volume scaling`; `s_2 = Mature low-cost equilibrium`; `o_0 = High cost pressure`; `o_1 = Emerging cost decline`; `o_2 = Low-cost equilibrium`; `u_0 = Pilot small batch`; `u_1 = Commit volume`; `u_2 = Verticalize and automate`

**M01.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Pilot small batch`, `Commit volume`, and `Verticalize and automate`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.302537, 0.642811, 0.0546519)
\qquad \text{(M01.1)}
$$

**M01.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.62, 0.26, 0.12)
\qquad \text{(M01.2)}
$$

**M01.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2, 0.14, 1.65)
\qquad \text{(M01.3)}
$$

**M01.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M01.4)}
$$

**M01.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.36, 0.36, 0.28)
\qquad \text{(M01.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Emerging cost decline” (index 1, C = +0.140); the prior is `D = (0.6200, 0.2600, 0.1200)` and the posterior after that observation is `q0 = (0.3025, 0.6428, 0.0547)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.756. Values are copied from [`evidence/worked_examples/M01.json`](../../evidence/worked_examples/M01.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Pilot small batch | (0.427, 0.453, 0.120) | (0.401, 0.425, 0.174) | -0.455 | +0.380 | -0.075 | 0.360 | 1.03e-04 | yes (max \|Δ\| = 6.08e-08) |
| **u1 — Commit volume** (selected) | (0.286, 0.376, 0.338) | (0.287, 0.376, 0.337) | +0.034 | +0.456 | +0.490 | 0.360 | 0.8643 | yes (max \|Δ\| = 2.26e-07) |
| u2 — Verticalize and automate | (0.347, 0.326, 0.327) | (0.330, 0.345, 0.325) | -0.076 | +0.466 | +0.390 | 0.280 | 0.1356 | yes (max \|Δ\| = 2.73e-07) |

Highest policy probability at t = 0: u1 — Commit volume, `q(π=u1) = 0.8643`, with EU = +0.034, IG = +0.456, and neg-EFE = +0.490 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Commit volume (matches highest-probability action: yes). Max |Δneg-EFE| = 1.32e-07; max |Δq(π)| = 2.73e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Commit volume”) and observation `o0` (“High cost pressure”), the predicted next state is `p1 = (0.2857, 0.3759, 0.3384)`, the unnormalized update is `(0.2286, 0.0451, 0.0135)`, and the posterior is `q1 = (0.7958, 0.1570, 0.0471)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7958, 0.1570, 0.0471)`, with maximum absolute error 9.10e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The program lead never observes its learning-curve stage directly: cost readouts are noisy, and an apparent decline in s1 can leak into either high cost pressure (o0) or low-cost equilibrium (o2) through transient supplier or mix effects, so the belief over s0/s1/s2 must be inferred from repeated observations before capital is committed.

### Epistemic value

Cost readouts make the pilot a genuine early probe: from a pure-s0 belief its state-information gain is 0.319, ahead of commit volume's 0.235 and automation's 0.175, and it is also the best expected-utility move there. Once the belief is mixed, however, automation becomes the most frequent information winner (122 of 231 simplex points; commit volume 64, pilot 45). The s1 scaling region is therefore pragmatic rather than information-led: at pure s1 commit volume's EU is 0.504 against 0.386 for automation, with close IG values (0.359 versus 0.403).

### Pragmatic value

The log-preference vector C = (-2.00, 0.14, 1.65) prices high cost pressure at -2.00, an emerging decline at 0.14, and low-cost equilibrium at 1.65. Reading the matrices at pure states, piloting is least bad in s0 (EU -0.455 vs -1.073 for volume and -1.210 for automation), committing volume leads in s1 (0.504 vs 0.386 automation), and automation leads in s2 (0.757 vs 0.627 volume). The seed-0 rollout realizes a preference gain of +0.508 over the prior-predictive mean.

### Policy reading

The intended policy is stage-contingent: pilot from an early/expensive belief, commit volume once scaling is inferred, and automate at maturity. The belief simplex supports all three choices (best neg-EFE counts of 35, 125, 71 over the 21x21 grid; pure-state posterior p(u0|s0)=1.000, p(u1|s1)=0.807, p(u2|s2)=0.775), with clear early and mature basins and softer competition at s1/s2. On the default seed-0 trajectory of 12 steps, the observed policy took u0 three times, u1 six times, and u2 three times along [1,0,1,2,2,1,0,1,2,1,1,0], so every lever is exercised and the switching tracks inferred stages rather than a fixed cycle. Posterior entropy falls 0.73 to 0.37 on that seed, though a late contradictory readout can reverse the trend on other seeds.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Pilot small batch = 3; u1 Commit volume = 6; u2 Verticalize and automate = 3 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.946 |
| Max single-action share | 0.500 |
| Preference gain | +0.508 |
| Mean chosen expected utility (EU) | 0.110 |
| Mean chosen information gain (IG) | 0.384 |
| Mean chosen neg-EFE | 0.494 |
| Policy entropy (normalized mean) | 0.389 |
| Belief entropy, initial → final | 0.732 → 0.374 (reduction +0.359) |
| EFE recomputation max abs error | 2.34e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +0.508 > 0); EFE-consistency check met (max |Δneg-EFE| 2.34e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Normalized action entropy | 0.000 | 0.946 |
| Preference gain (raw nats) | +1.077 | +0.508 |
| Mean chosen EU (raw nats) | 1.038 | 0.110 |
| Mean chosen IG | 0.123 | 0.384 |

Per-model analysis: [`evidence/active_inference/M01.json`](../../evidence/active_inference/M01.json). Recomputed from `evidence/models/M01/extracted.json`, `evidence/models/M01/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.579–0.981 (mean 0.826); preference gain +0.508–+1.903 (mean +0.961); max action share 0.417–0.667 (mean 0.567).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 3 / 6 / 3 | 3 | 0.946 | +0.508 | 0.500 | met |
| 1 | 2 / 7 / 3 | 3 | 0.873 | +0.917 | 0.583 | met |
| 2 | 4 / 5 / 3 | 3 | 0.981 | +0.560 | 0.417 | met |
| 3 | 1 / 8 / 3 | 3 | 0.750 | +0.917 | 0.667 | met |
| 4 | 0 / 4 / 8 | 2 | 0.579 | +1.903 | 0.667 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Pilot small batch | u1 — Commit volume | u2 — Verticalize and automate |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 35 (15.2%) | 141 (61.0%) | 55 (23.8%) |
| Best-IG grid points | 45 | 64 | 122 |
| Observed seed-0 action counts | 3 | 6 | 3 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.846); grid-optimal actions: u0 (Pilot small batch), u1 (Commit volume), u2 (Verticalize and automate); observed seed-0 actions: u0 (Pilot small batch), u1 (Commit volume), u2 (Verticalize and automate); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.269 | 0.139 | -0.130 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.759 | 0.578 | -0.181 |
| Preference range `max C - min C` (raw nats) | 4.000 | 3.650 | -0.350 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Hardware categories from interceptors to reactors become abundant only when builders drive unit cost down aggressively, compress hardware into cheaper designs, and commit enough production volume for learning curves to compound.

### Request or prediction

Builders should question every requirement, delete parts, swap and verticalize components, automate, and commit to volume so that expensive hardware categories reach low-cost, large-scale production.

### Source excerpt

> SpaceX taught us a lesson with Starlink: cost down matters.

Source: [Jess Leão, American Dynamism: Cost down everything](https://www.a16z.news/i/229501557/jess-leao-american-dynamism-cost-down-everything) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Requirements are interrogated and nonessential parts are deleted or swapped, lowering bill-of-materials cost.
2. Vertical integration and automation remove supplier margins and labor steps from the production process.
3. Enough volume is committed for cumulative production to move down the learning curve.
4. Lower unit costs expand demand and make previously uneconomic hardware categories deployable at scale.

### Bottleneck

Committing enough volume to move down the learning curve before unit costs have fallen, across categories such as interceptors, motors, satellites, and reactors.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Hardware program lead choosing how aggressively to industrialize a hardware category.
- **Preference (`C`):** C = (-2.00, 0.14, 1.65) ranks o2 (low-cost equilibrium) above o1 (emerging cost decline) above o0 (high cost pressure), so pragmatic value rewards genuinely low unit cost rather than merely a visible decline.
- **Dynamics (`B`):** B makes the pilot the cheap early learning lever: from s0 it moves to s1 with 0.56 (stays s0 0.38, reaches s2 0.06), whereas committing volume (stays s0 0.76) or verticalizing (stays s0 0.84) before proof mainly leaves the program expensive. From s1 committing volume advances toward s2 with 0.46 (s1 0.46, s0 0.08), slightly ahead of automation (s2 0.44, s1 0.42, s0 0.14). At s2 automation holds low cost with 0.64 (s1 0.30, s0 0.06), committing volume holds s2 0.56 and slips to s1 0.36 (s0 0.08), while a pilot at scale is mostly wasted (s0 0.30, s1 0.48, s2 0.22).
- **Prior (`D`):** D = (0.62, 0.26, 0.12) starts the program mostly in the early-and-expensive stage while leaving substantial mass on a proven learning rate and a small chance the program is already mature, so cost readouts must be used to update the policy.
- **Key tradeoff:** Paying a cheap pilot to learn whether a learning rate exists versus committing volume or automation early to try to move down the curve faster, with the risk that premature volume or automation strands capital in an expensive configuration.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Early and expensive | Low-volume, high-unit-cost production with an unproven learning rate and most learning still ahead. |
| 1 | Learning rate proven, volume scaling | A pilot or first production run has demonstrated a measurable learning rate, and committed volume is converting cumulative output into falling unit costs. |
| 2 | Mature low-cost equilibrium | Automated, verticalized production where costs are low and stable enough to expand demand. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | High cost pressure | Unit costs remain high and volume is too thin to reveal a learning curve. |
| 1 | Emerging cost decline | Production experience is beginning to show up as measurable unit-cost reductions. |
| 2 | Low-cost equilibrium | Costs sit at a scale-produced level that supports wide deployment. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Pilot small batch | Fund a limited pilot whose main payoff is proving whether a learning rate exists, without committing large production volume. |
| 1 | Commit volume | Place a large enough order to move production down the learning curve. |
| 2 | Verticalize and automate | Bring key steps in-house and automate them to remove cost and supplier friction. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `chemical_supply_signal` | `state` | Upstream observation of component, material, or supply-chain readiness that constrains production cost. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `production_volume_commitment` | `option` | A three-level commitment signal (pilot, volume, verticalize) that downstream factory and supply models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Unit cost falls materially as cumulative production volume rises, and the cost decline unlocks demand that was previously uneconomic.
- **Failure signal:** Unit costs plateau or rise despite volume commitments, or the program remains trapped in small pilots without reaching a lower-cost regime.
- **Observable metrics:**
  - unit cost per unit produced
  - cumulative production volume
  - share of production steps automated or verticalized

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical cost model or a forecast for any hardware category.
- The model collapses distinct levers (deleting parts, swapping components, verticalizing, automating, and committing volume) into three actions and represents the learning curve with only three hidden states.
- The matrix entries, horizons, and seed-0 policy trace are illustrative priors and consequences of those priors, not estimates fitted to manufacturing data.
- This v3 remediation makes the pilot/commit/automate policy state-contingent and verified across seeds 0-4 (all pass the recorded criteria; seed-0 action counts are u0=3, u1=6, u2=3), but the policy can still use only two actions on some seeds and is not claimed to be an industry forecast.
- Cost readouts are noisy: seed-0 belief entropy falls from 0.73 to 0.37, but a rare contradictory readout can transiently raise posterior entropy on another seed, so entropy reduction is a possible outcome of inference rather than a guarantee.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M01/extracted.json`](../../evidence/models/M01/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M01/simulation.json`](../../evidence/models/M01/simulation.json)
- Model evidence summary: [`evidence/models/M01/summary.json`](../../evidence/models/M01/summary.json)
- Active-inference analysis: [`evidence/active_inference/M01.json`](../../evidence/active_inference/M01.json)
- Worked two-step example: [`evidence/worked_examples/M01.json`](../../evidence/worked_examples/M01.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
