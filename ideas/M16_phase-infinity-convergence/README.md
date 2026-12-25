<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M16 — Phase ∞: The science + services convergence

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
| Code | `M16` |
| Number | 16 |
| GNN model name | Phase-Infinity Evidence Loop |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Life, Reengineered |
| Title | Phase ∞: The science + services convergence |
| Contributors | Julie Yoo |
| Contributor team | Bio + Health |
| Source heading | Julie Yoo, Bio + Health: Phase ∞: The science + services convergence |
| Source | [source anchor](https://www.a16z.news/i/229501557/julie-yoo-bio-health-phase-the-science-services-convergence) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 16 (M16) — Phase-Infinity Evidence Loop: six-panel evidence figure](../../manuscript/figures/models/M16.png)

**Model 16 (M16) — Phase-Infinity Evidence Loop.** Six-panel evidence figure for the Big Idea “Phase ∞: The science + services convergence” (Julie Yoo; Life, Reengineered), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M16/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Siloed handoff; s1 = Real-world signal captured; s2 = Perpetual evidence-generation machine; o0 = Blind handoff; o1 = Real-world signal; o2 = Validated real-world evidence; u0 = Keep siloed handoff; u1 = Mine real-world data; u2 = Build Phase ∞ bridge. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M16.png) · [vector PDF](../../manuscript/figures/models_pdf/M16.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M16/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M16/simulation.json`. Numbers (M16.1)–(M16.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M16

These equations instantiate the shared family definitions for **M16: Phase-Infinity Evidence Loop** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Siloed handoff`; `s_1 = Real-world signal captured`; `s_2 = Perpetual evidence-generation machine`; `o_0 = Blind handoff`; `o_1 = Real-world signal`; `o_2 = Validated real-world evidence`; `u_0 = Keep siloed handoff`; `u_1 = Mine real-world data`; `u_2 = Build Phase ∞ bridge`

**M16.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Keep siloed handoff`, `Mine real-world data`, and `Build Phase ∞ bridge`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.135611, 0.796759, 0.0676294)
\qquad \text{(M16.1)}
$$

**M16.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.55, 0.29, 0.16)
\qquad \text{(M16.2)}
$$

**M16.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-1.65, 0.35, 1.75)
\qquad \text{(M16.3)}
$$

**M16.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M16.4)}
$$

**M16.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.44, 0.31, 0.25)
\qquad \text{(M16.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Real-world signal” (index 1, C = +0.350); the prior is `D = (0.5500, 0.2900, 0.1600)` and the posterior after that observation is `q0 = (0.1356, 0.7968, 0.0676)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.445. Values are copied from [`evidence/worked_examples/M16.json`](../../evidence/worked_examples/M16.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Keep siloed handoff | (0.570, 0.355, 0.075) | (0.551, 0.326, 0.123) | -0.579 | +0.453 | -0.126 | 0.440 | 3.85e-10 | yes (max \|Δ\| = 3.11e-08) |
| u1 — Mine real-world data | (0.134, 0.654, 0.212) | (0.192, 0.545, 0.263) | +0.334 | +0.398 | +0.732 | 0.310 | 2.47e-04 | yes (max \|Δ\| = 4.83e-08) |
| **u2 — Build Phase ∞ bridge** (selected) | (0.151, 0.194, 0.655) | (0.175, 0.240, 0.585) | +0.819 | +0.445 | +1.264 | 0.250 | 0.9998 | yes (max \|Δ\| = 3.80e-08) |

Highest policy probability at t = 0: u2 — Build Phase ∞ bridge, `q(π=u2) = 0.9998`, with EU = +0.819, IG = +0.445, and neg-EFE = +1.264 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Build Phase ∞ bridge (matches highest-probability action: yes). Max |Δneg-EFE| = 4.83e-08; max |Δq(π)| = 3.80e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Build Phase ∞ bridge”) and observation `o0` (“Blind handoff”), the predicted next state is `p1 = (0.1510, 0.1938, 0.6552)`, the unnormalized update is `(0.1359, 0.0194, 0.0197)`, and the posterior is `q1 = (0.7768, 0.1108, 0.1124)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7768, 0.1108, 0.1124)`, with maximum absolute error 1.59e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

A healthcare product or services leader cannot see directly whether the organization is stuck in a siloed handoff, has captured real-world signal, or runs a perpetual evidence loop. Observations are noisy evidence readouts—blind handoffs, real-world signals, validated evidence—and the company starts mostly siloed, so the loop stage must be inferred from the data stream.

### Epistemic value

The epistemic story is inverted from a naive reading of "mining": building the Phase ∞ bridge is the information-maximizing action on these matrices, taking 210 of 231 grid points with grid mean IG 0.531 (mining 0.427, siloed handoff 0.415), because bridge outcomes spread across blind, signal, and validated readouts. Mining never tops IG on the grid (0/231) even though it is the pragmatic entry move; the siloed foil u0 has high IG in 21 mid-loop points but is EFE-dominated everywhere.

### Pragmatic value

C = (-1.65, 0.35, 1.75) loudly prefers validated real-world evidence over real-world signal over blind handoffs. Mining leads at the prior D with EU 0.234 and 0.943 policy mass (bridge -0.072, siloed foil -0.857), bridge-building wins at pure signal-captured s1 (EU 1.150), and mining keeps a perpetual-evidence s2 loop fed (EU 0.969 at pure s2). The siloed handoff is a foil with zero EFE-optimal grid points (0/231), included only to represent today's default, and never a recommended third strategy.

### Policy reading

Intended behavior alternates mining and bridge-building: pull real-world signal from a siloed start, build the bridge once signal exists, then keep feeding the loop with fresh data; the siloed foil is never chosen. The seed-0 action string 2-1-1-2-1-1-2-2-1-2-1-2 exercises mining (u1) and bridge-building (u2) six times each, with mean chosen EU 0.726 and IG 0.402 and no u0 occurrences. That u0 absence is a dominance result (0/231 EFE-optimal), not a random tie; staying siloed despite available signals would be the failure mode.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Keep siloed handoff = 0; u1 Mine real-world data = 6; u2 Build Phase ∞ bridge = 6 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.631 |
| Max single-action share | 0.500 |
| Preference gain | +0.645 |
| Mean chosen expected utility (EU) | 0.726 |
| Mean chosen information gain (IG) | 0.402 |
| Mean chosen neg-EFE | 1.128 |
| Policy entropy (normalized mean) | 0.084 |
| Belief entropy, initial → final | 0.577 → 0.273 (reduction +0.304) |
| EFE recomputation max abs error | 2.17e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +0.645 > 0); EFE-consistency check met (max |Δneg-EFE| 2.17e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +0.907 | +0.645 |
| Mean chosen EU (raw nats) | 0.882 | 0.726 |
| Mean chosen IG | 0.259 | 0.402 |

Per-model analysis: [`evidence/active_inference/M16.json`](../../evidence/active_inference/M16.json). Recomputed from `evidence/models/M16/extracted.json`, `evidence/models/M16/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.512–0.631 (mean 0.597); preference gain +0.645–+1.729 (mean +1.102); max action share 0.500–0.750 (mean 0.583).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 6 / 6 | 2 | 0.631 | +0.645 | 0.500 | met |
| 1 | 0 / 6 / 6 | 2 | 0.631 | +0.929 | 0.500 | met |
| 2 | 0 / 9 / 3 | 2 | 0.512 | +0.995 | 0.750 | met |
| 3 | 0 / 6 / 6 | 2 | 0.631 | +1.212 | 0.500 | met |
| 4 | 0 / 8 / 4 | 2 | 0.579 | +1.729 | 0.667 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Keep siloed handoff | u1 — Mine real-world data | u2 — Build Phase ∞ bridge |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 152 (65.8%) | 79 (34.2%) |
| Best-IG grid points | 21 | 0 | 210 |
| Observed seed-0 action counts | 0 | 6 | 6 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.585); grid-optimal actions: u1 (Mine real-world data), u2 (Build Phase ∞ bridge); observed seed-0 actions: u1 (Mine real-world data), u2 (Build Phase ∞ bridge); unused in seed 0: u0 (Keep siloed handoff); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.259 | 0.190 | -0.069 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.738 | 0.699 | -0.039 |
| Preference range `max C - min C` (raw nats) | 3.500 | 3.400 | -0.100 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

In 2027 healthcare companies will cross the boundary between science and services, plugging scientific inquiry into continuous real-world health data so that care delivery becomes a perpetual evidence-generation machine for validating products and discovering new breakthroughs.

### Request or prediction

Predicts that in 2027 companies will collapse the distance between medical product development and real-world care delivery, turning the care delivery system into perpetual evidence-generation infrastructure, and argues the defining companies will productize the bridge between science and services.

### Source excerpt

> The defining healthcare companies of the next decade won’t choose between science and services - they’ll productize the bridge between the two.

Source: [Julie Yoo, Bio + Health: Phase ∞: The science + services convergence](https://www.a16z.news/i/229501557/julie-yoo-bio-health-phase-the-science-services-convergence) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Today product companies hand approved interventions to a care delivery system they cannot see into, losing visibility into real-world performance while rich real-world data goes unexploited.
2. Infinite Healthcare expands research capacity, consumers generate continuous high-resolution health signal, and direct-to-patient channels connect historically siloed manufacturers, patients, and clinicians.
3. Plugging scientific inquiry into those data streams creates a feedback loop that tests product hypotheses in the real world beyond narrow trial conditions, with appropriate consent, security, and privacy.
4. With validated measures, clear endpoints, and sound study design, research participation becomes built into everyday care (Phase ∞), making the services layer durable infrastructure for discovery and validation.

### Bottleneck

Turning continuous real-world health data into valid evidence requires validated measures, clear endpoints, sound study design, and appropriate consent, security, and privacy protections; clinical trial throughput is also a major bottleneck.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A healthcare product or services company leader deciding whether to stay siloed, mine real-world data, or productize the Phase ∞ bridge between science and services.
- **Preference (`C`):** C = (-1.65, 0.35, 1.75) favors validated real-world evidence: o2 (validated) most preferred, o1 (real-world signal) next, and o0 (blind handoff) least preferred.
- **Dynamics (`B`):** B encodes action-conditioned movement around the evidence loop. u0 keep siloed handoff is a deliberately dominated status-quo foil that preserves s0 (next s0 0.86) and erodes s1/s2 toward blind handoffs (next s0 0.52 from s1 and 0.58 from s2). u1 mine real-world data moves s0 toward s1 (next s1 0.66), sustains s1 (0.68), and keeps s2 fed with fresh signal (next s2 0.62). u2 build the Phase ∞ bridge is weak from s0 (next s0 0.68), converts s1 strongly to s2 (0.79), and decays s2 without new data (next s1 0.50, s2 0.22).
- **Prior (`D`):** D = (0.55, 0.29, 0.16) starts mostly in the siloed-handoff state, reflecting the essay's description of today's product companies losing sight of real-world performance.
- **Key tradeoff:** Investing in the data, validated measures, endpoints, and partnerships needed to build the Phase ∞ bridge versus keeping the familiar siloed product handoff and leaving real-world evidence unexploited; the siloed handoff is modeled as a dominated foil because the essay treats it as the problem to be replaced rather than a viable equilibrium.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Siloed handoff | Product is developed and handed to care delivery with no visibility into real-world performance and unexploited real-world data. |
| 1 | Real-world signal captured | Continuous health data and direct-to-patient channels are being mined for product hypotheses and real-world performance. |
| 2 | Perpetual evidence-generation machine | Research participation is built into everyday care with validated measures and endpoints, making care delivery discovery and validation infrastructure. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Blind handoff | Real-world product performance is invisible and real-world data points remain unexploited. |
| 1 | Real-world signal | Continuous health data or direct-to-patient channels surface novel insights or product hypotheses. |
| 2 | Validated real-world evidence | Validated measures and clear endpoints produce durable evidence that validates products and identifies new breakthroughs. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Keep siloed handoff | Develop the intervention and hand it off without visibility into real-world care; an illustrative dominated status-quo foil. |
| 1 | Mine real-world data | Plug scientific inquiry into continuous health data streams with appropriate consent, security, and privacy. |
| 2 | Build Phase ∞ bridge | Productize the bridge between science and services by embedding research participation in everyday care. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `real_world_health_signal` | `information` | Continuous high-resolution health data from consumers, monitoring devices, biomarker tracking, and care interactions. |
| `trial_and_care_evidence` | `evidence` | Validated measures, endpoints, and study results from trials and care delivery that indicate evidence quality. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `evidence_loop_stage` | `state` | The inferred position in the science-services evidence loop (siloed, signal captured, or perpetual evidence) for downstream discovery models. |
| `phase_infinity_bridge_action` | `option` | The chosen bridge action (stay siloed, mine data, or build the Phase ∞ bridge) that downstream care and product models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Companies cross the science-services boundary and generate validated real-world evidence that both confirms product performance and surfaces new product hypotheses, with research participation embedded in everyday care.
- **Failure signal:** Product companies remain blind to real-world performance, real-world data stays unexploited, or evidence fails to meet validated measures, clear endpoints, and sound study design.
- **Observable metrics:**
  - share of products with real-world performance visibility after approval
  - number of validated real-world evidence studies embedded in care
  - real-world data volume and consent coverage
  - new product hypotheses generated from care data

## Assumptions and limits

- Tight 3x3x3 illustrative POMDP of the Phase ∞ evidence loop; it is not a forecast of healthcare market structure or a test of the thesis, and seeds 0-4 pass the recorded behavioral, preference-gain, and EFE-consistency checks.
- Action u0 (keep siloed handoff) is a deliberately dominated status-quo foil: it is EFE-optimal on 0/231 grid points and absent from seeds 0-4. It stands in for today's default criticized in the essay, not a recommended third strategy.
- Clinical trial throughput, consumer data streams, direct-to-patient channels, and evidence governance collapse into three states and actions; parameters are hand-set priors, not fitted to clinical or market data.
- Consent, security, and privacy stay background requirements rather than explicit states or actions; bridge-building u2, not mining u1, is the computed IG leader on these matrices, and the prose reports that ranking.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M16/extracted.json`](../../evidence/models/M16/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M16/simulation.json`](../../evidence/models/M16/simulation.json)
- Model evidence summary: [`evidence/models/M16/summary.json`](../../evidence/models/M16/summary.json)
- Active-inference analysis: [`evidence/active_inference/M16.json`](../../evidence/active_inference/M16.json)
- Worked two-step example: [`evidence/worked_examples/M16.json`](../../evidence/worked_examples/M16.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
