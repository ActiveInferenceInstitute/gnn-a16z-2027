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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.784515, 0.195896, 0.0195895)
\qquad \text{(M01.1)}
$$

**M01.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.58, 0.28, 0.14)
\qquad \text{(M01.2)}
$$

**M01.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.3, -0.15, 2.2)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.34, 0.42, 0.24)
\qquad \text{(M01.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “High cost pressure” (index 0, C = -2.300); the prior is `D = (0.5800, 0.2800, 0.1400)` and the posterior after that observation is `q0 = (0.7845, 0.1959, 0.0196)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.648. Values are copied from [`evidence/worked_examples/M01.json`](../../evidence/worked_examples/M01.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Pilot small batch | (0.374, 0.486, 0.140) | (0.371, 0.424, 0.205) | -0.465 | +0.138 | -0.327 | 0.340 | 0.4422 | yes (max \|Δ\| = 5.89e-07) |
| **u1 — Commit volume** (selected) | (0.480, 0.342, 0.178) | (0.392, 0.397, 0.211) | -0.495 | +0.169 | -0.326 | 0.420 | 0.5536 | yes (max \|Δ\| = 5.61e-07) |
| u2 — Verticalize and automate | (0.668, 0.203, 0.129) | (0.456, 0.380, 0.164) | -0.744 | +0.147 | -0.597 | 0.240 | 0.0042 | yes (max \|Δ\| = 5.48e-08) |

Highest policy probability at t = 0: u1 — Commit volume, `q(π=u1) = 0.5536`, with EU = -0.495, IG = +0.169, and neg-EFE = -0.326 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Commit volume (matches highest-probability action: yes). Max |Δneg-EFE| = 1.18e-07; max |Δq(π)| = 5.89e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Commit volume”) and observation `o0` (“High cost pressure”), the predicted next state is `p1 = (0.4797, 0.3424, 0.1779)`, the unnormalized update is `(0.2782, 0.1027, 0.0107)`, and the posterior is `q1 = (0.7105, 0.2623, 0.0273)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7105, 0.2623, 0.0273)`, with maximum absolute error 1.95e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The program lead never observes the learning-curve stage directly: the emerging-decline readout o1 is emitted by s0 (0.36), s1 (0.52), and s2 (0.26), so an apparent decline can be a transient supplier or product-mix artifact, ordinary scaling noise, or mature price noise. Belief over early/expensive, proven-scaling, and mature low-cost states must be updated from repeated o0/o1/o2 readouts and action effects, including the erosion caused by repeated piloting without volume commitment.

### Epistemic value

Because o1 is ambiguous across all three stages, distinguishing a proven learning rate from an early artifact or mature pricing is informative; actions whose transitions spread probability across s0/s1/s2 yield state information gain about the true stage. The pilot remains the cheap probe from pure s0, while mixed beliefs may favor other levers for pragmatic reasons. Exact IG, EU, neg-EFE, and t=0/t=1 worked values are generated from the committed matrices in evidence/worked_examples/M01.json and evidence, not hard-coded here.

### Pragmatic value

C = (-2.30, -0.15, 2.20) prices high cost pressure at -2.30, ambiguous emerging decline at -0.15, and low-cost equilibrium at +2.20. The transition design makes piloting the expected-utility leader from pure s0, volume commitment from proven scaling s1, and automation from mature s2; repeated pilots from s1/s2 erode scale, so they are not a free probe. Exact numeric EU/EFE decompositions are generated in evidence/worked_examples/M01.json and evidence.

### Policy reading

Intended behavior is stage-contingent: pilot when s0 is strongly believed, commit volume once s1 scaling is inferred, and automate at mature s2; because o1 is ambiguous, the policy may wait for o0 or o2 confirmation before switching, and it should avoid repeated pilots once volume scaling or maturity is believed because they erode scale. On the default seed-0 rollout the policy exercises u1 and u2 rather than u0, while all five seeds 0-4 pass the recorded thresholds; the pilot optimal region is narrow near pure s0. Exact traces and metrics are generated in evidence, not claimed here, and this is illustrative rather than an empirical cost forecast.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Pilot small batch = 0; u1 Commit volume = 8; u2 Verticalize and automate = 4 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.579 |
| Max single-action share | 0.667 |
| Preference gain | +0.581 |
| Mean chosen expected utility (EU) | 0.278 |
| Mean chosen information gain (IG) | 0.183 |
| Mean chosen neg-EFE | 0.461 |
| Policy entropy (normalized mean) | 0.417 |
| Belief entropy, initial → final | 0.534 → 0.959 (reduction -0.424) |
| EFE recomputation max abs error | 2.02e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.667 ≤ 0.8); preference-gain check met (PG +0.581 > 0); EFE-consistency check met (max |Δneg-EFE| 2.02e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.667 (met) |
| Normalized action entropy | 0.000 | 0.579 |
| Preference gain (raw nats) | +1.077 | +0.581 |
| Mean chosen EU (raw nats) | 1.038 | 0.278 |
| Mean chosen IG | 0.123 | 0.183 |

Per-model analysis: [`evidence/active_inference/M01.json`](../../evidence/active_inference/M01.json). Recomputed from `evidence/models/M01/extracted.json`, `evidence/models/M01/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.512–0.618 (mean 0.589); preference gain +0.190–+2.065 (mean +1.021); max action share 0.583–0.750 (mean 0.633).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 8 / 4 | 2 | 0.579 | +0.581 | 0.667 | met |
| 1 | 0 / 7 / 5 | 2 | 0.618 | +1.135 | 0.583 | met |
| 2 | 0 / 7 / 5 | 2 | 0.618 | +1.135 | 0.583 | met |
| 3 | 0 / 9 / 3 | 2 | 0.512 | +0.190 | 0.750 | met |
| 4 | 0 / 5 / 7 | 2 | 0.618 | +2.065 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Pilot small batch | u1 — Commit volume | u2 — Verticalize and automate |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 20 (8.7%) | 180 (77.9%) | 31 (13.4%) |
| Best-IG grid points | 17 | 63 | 151 |
| Observed seed-0 action counts | 0 | 8 | 4 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.615); grid-optimal actions: u0 (Pilot small batch), u1 (Commit volume), u2 (Verticalize and automate); observed seed-0 actions: u1 (Commit volume), u2 (Verticalize and automate); unused in seed 0: u0 (Pilot small batch); grid-optimal actions never observed (unexercised key actions): u0 (Pilot small batch); observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is policy-optimal on part of the belief simplex but unexercised at seed 0, while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.269 | 0.129 | -0.140 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.759 | 0.573 | -0.187 |
| Preference range `max C - min C` (raw nats) | 4.000 | 4.500 | +0.500 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Recorded criteria were not met under 1 of 7 seed-0 one-factor perturbations:

- `c_scale_0.5`: lost `max_action_share` (action counts `0 / 10 / 2`, distinct actions 2, max share 0.833, preference gain +0.193).

The other 6 perturbation(s) preserved the recorded criteria. This is a selected one-factor fragility screen, not a global sensitivity analysis or posterior predictive check; see [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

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
- **Decision maker:** Hardware program lead choosing how aggressively to industrialize a hardware category across piloting, volume commitment, and verticalization/automation.
- **Preference (`C`):** C = (-2.30, -0.15, 2.20) ranks o2 (low-cost equilibrium) above o1 (ambiguous emerging decline) above o0 (high cost pressure): high cost pressure is heavily penalized, an ambiguous decline is still mildly negative because it can be noise, and low-cost equilibrium carries the large payoff.
- **Dynamics (`B`):** B encodes asymmetric cost-down mechanisms. Piloting u0 from s0 moves to s1 with 0.48 (s0 0.42, s2 0.10); repeated pilots without volume commitment erode scaling from s1 (s1 0.52, s0 0.22, s2 0.26) and erode equilibrium at s2 (s2 0.56, s1 0.38, s0 0.06). Committing volume u1 from s0 mostly locks capital in s0 0.58 (s1 0.34, s2 0.08), from s1 carries scaling into s2 0.52 (s1 0.36), and at s2 holds s2 0.68 (s1 0.26). Verticalizing/automating u2 is premature from s0 (s0 0.80), consolidates partially from s1 (s2 0.34, s1 0.46), and resolves the cost floor at s2 (s2 0.78, s1 0.18).
- **Prior (`D`):** D = (0.58, 0.28, 0.14) starts the program mostly early and expensive with real mass on proven scaling and a smaller chance of maturity; because o1 is ambiguous across stages, cost readouts update the belief gradually.
- **Key tradeoff:** Paying for a cheap pilot to prove the learning rate, committing volume so the learning curve can work, and risking premature automation that locks an unproven design; the v5 transition nuance adds that piloting without volume erodes scale and mature cost equilibrium.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Early and expensive | Low-volume, high-unit-cost production where the learning rate is unproven; emerging cost-decline readouts are frequently transient supplier or product-mix artifacts. |
| 1 | Learning rate proven, volume scaling | Cumulative output has begun to show a measurable learning rate and committed volume turns experience into falling unit cost, though repeated pilots without volume erode this scaling state. |
| 2 | Mature low-cost equilibrium | Verticalized and automated production at low stable unit cost supporting wide deployment; low-volume tinkering erodes equilibrium and pricing or mix effects can still emit an emerging-decline readout. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | High cost pressure | Costs remain high and volume is too thin to reveal a durable learning curve; strongly associated with s0 (0.58) but still emitted at s1 (0.30). |
| 1 | Emerging cost decline | Deliberately ambiguous readout emitted by every stage (s0 0.36, s1 0.52, s2 0.26): it can be a transient supplier/mix effect, scaling noise, or mature pricing noise. |
| 2 | Low-cost equilibrium | Scale-produced low cost supporting wide deployment; strongly specific to s2 (0.68) with only small s1 (0.18) and s0 (0.06) leakage. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Pilot small batch | Fund a limited pilot whose main payoff is proving whether a learning rate exists without large volume commitment; cheap proof from s0, but repeated pilots without volume erode scaling from s1 and equilibrium at s2. |
| 1 | Commit volume | Place a large enough order for the learning curve to work; risky capital lock-in from an unproven s0 design, the scaling engine from s1, and the sustaining lever at s2. |
| 2 | Verticalize and automate | Bring key steps in-house and automate to remove supplier and labor cost; premature lock-in from s0, partial consolidation from s1, and the lever that resolves the cost floor at s2. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Jess Leão's cost-down prescription: Starlink terminals falling from $3,000 to a $599 unsubsidized price, battery-pack cost declines, the Ukraine interceptor-versus-drone cost asymmetry, and the playbook of questioning requirements, deleting/swapping parts, verticalizing, automating, and committing enough volume for the learning curve. It models a program lead choosing among a cheap pilot, volume commitment, and verticalization/automation under ambiguous cost readouts; it abstracts away specific hardware categories, supplier contracts, design-for-manufacture steps, and aggregate demand feedback.

### Modeling choices

- The decision maker is a hardware program lead choosing the next industrialization lever because the essay is a prescription for builders and program leaders rather than a market forecast.
- Three hidden states compress the cost-down curve into early/expensive, proven-scaling, and mature low-cost regimes, preserving the learning-curve ordering while keeping the POMDP finite and inspectable.
- Three observations capture high cost pressure, emerging decline, and low-cost equilibrium, with o1 intentionally ambiguous because supplier, mix, and pricing effects can mimic genuine learning.
- Actions are pilot small batch, commit volume, and verticalize/automate because they correspond to the essay's proof, volume-learning, and industrial-consolidation levers.
- Preference ordering C treats low-cost equilibrium as strongly valuable, emerging decline as still mildly negative, and high cost pressure as punitive, reflecting the asymmetric stakes of defense and hardware deployment.

### Parameter rationale

- A is authored so o1 is emitted across all three states (0.36, 0.52, 0.26) while o0 anchors s0 (0.58) and o2 anchors s2 (0.68); these are illustrative priors, not estimated probabilities.
- B encodes pilot proof from s0 (s1 0.48), repeated pilots eroding scaling (s1 0.52, s0 0.22, s2 0.26) and mature equilibrium (s2 0.56), volume scaling s1 to s2 (0.52), and premature automation lock-in at s0 (0.80); all are hand-set illustrative values.
- C=(-2.30,-0.15,2.20), D=(0.58,0.28,0.14), E=(0.34,0.42,0.24), and horizon 12 are hand-set illustrative priors encoding heavy cost-pressure penalties, a mostly early start, and a volume-commitment habit; they are never fitted numbers.
- The 3x3x3 lens is useful because it exposes how ambiguous decline readouts interact with irreversible volume and automation commitments, but it is a coarse qualitative model rather than a manufacturing cost estimate.

### Empirical anchors

- Unit cost per unit and cumulative production volume by program quarter, allowing learning-curve slopes to be estimated against the model's s0/s1/s2 ordering.
- Bill-of-materials composition and supplier-mix changes, which could distinguish a transient o1 cost decline from a durable learning-rate improvement.
- Capital committed to production tooling and automation, plus utilization and changeover cost, measuring lock-in and reversal risks in B.
- Cost readout decomposition (material, labor, overhead, pricing/mix) to test how often o1 is ambiguous across early, scaling, and mature stages.

### Rival explanations

- Cost declines may be driven mainly by exogenous commodity prices or foreign supply competition rather than learning-by-doing and committed volume.
- Vertical integration and automation may raise fixed cost and reduce flexibility so much that they dominate volume learning in some hardware categories.
- A firm may rationally choose to buy from suppliers rather than own volume commitments, a strategy the three-lever action set cannot represent.

### Policy reading

The model suggests a contingent posture: use a pilot as a cheap learning-rate test when early/expensive s0 is strongly believed, commit volume once scaling s1 is credible, and reserve automation for mature s2 where it resolves the cost floor; because o1 can mislead and repeated pilots erode scale, a program lead should demand corroborating o0/o2 evidence or staged commitments before irreversible capital. This implication breaks down when learning is quick, supplier contracts are flexible, or strategic defense urgency justifies paying for capacity before costs fall.

### Revision conditions

- If empirical cost decompositions show emerging declines are rarely informative or are explained by commodity cycles, revise the A confusions and the value of pilot probes.
- If volume commitments fail to produce learning-curve slopes in some hardware categories, revise the B scaling mechanism and the prior over learning rates.
- If automation often improves flexibility rather than locking in bad designs, revise the B automation backfire structure and the C stakes.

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
- The model collapses distinct levers (questioning requirements, deleting parts, swapping components, verticalizing, automating, and committing volume) into three actions and represents the learning curve with only three hidden states.
- Matrix entries, horizon, and all policy outcomes are hand-set illustrative priors and their consequences, not estimates fitted to manufacturing data; o1 is intentionally ambiguous across stages and the v5 pilot erosion is illustrative.
- This v5.0.0 scholarship-enrichment pass makes piloting without volume erode scaling and mature equilibrium and documents the rationale; all five seeds 0-4 pass the recorded criteria, though the default seed-0 rollout uses only u1 and u2.
- No entropy-reduction or optimality claim is made; noise in o1 can keep posterior entropy high or make it rise, and exact seed-0..seed-4 metrics belong to generated evidence rather than hand-authored text.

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
