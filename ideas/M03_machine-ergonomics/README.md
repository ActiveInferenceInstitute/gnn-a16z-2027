<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M03 — Machine ergonomics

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
| Code | `M03` |
| Number | 3 |
| GNN model name | Machine-Ergonomic Factory Retrofitter |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Intelligence Gets Physical |
| Title | Machine ergonomics |
| Contributors | Will Bitsky |
| Contributor team | American Dynamism |
| Source heading | Will Bitsky, American Dynamism: Machine ergonomics |
| Source | [source anchor](https://www.a16z.news/i/229501557/will-bitsky-american-dynamism-machine-ergonomics) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 3 (M03) — Machine-Ergonomic Factory Retrofitter: six-panel evidence figure](../../manuscript/figures/models/M03.png)

**Model 3 (M03) — Machine-Ergonomic Factory Retrofitter.** Six-panel evidence figure for the Big Idea “Machine ergonomics” (Will Bitsky; Intelligence Gets Physical), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M03/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Human-ergonomic legacy plant; s1 = Instrumented human-machine teaming plant; s2 = Machine-ergonomic cellular plant; o0 = Human-centric friction; o1 = Partial instrumentation and teaming; o2 = Machine-ergonomic readiness; u0 = Instrument for data collection; u1 = Redesign for human-machine teaming; u2 = Encode production logic. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M03.png) · [vector PDF](../../manuscript/figures/models_pdf/M03.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M03/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M03/simulation.json`. Numbers (M03.1)–(M03.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M03

These equations instantiate the shared family definitions for **M03: Machine-Ergonomic Factory Retrofitter** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Human-ergonomic legacy plant`; `s_1 = Instrumented human-machine teaming plant`; `s_2 = Machine-ergonomic cellular plant`; `o_0 = Human-centric friction`; `o_1 = Partial instrumentation and teaming`; `o_2 = Machine-ergonomic readiness`; `u_0 = Instrument for data collection`; `u_1 = Redesign for human-machine teaming`; `u_2 = Encode production logic`

**M03.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Instrument for data collection`, `Redesign for human-machine teaming`, and `Encode production logic`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.931436, 0.0582147, 0.0103493)
\qquad \text{(M03.1)}
$$

**M03.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.72, 0.2, 0.08)
\qquad \text{(M03.2)}
$$

**M03.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-1.7, 0.12, 1.45)
\qquad \text{(M03.3)}
$$

**M03.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M03.4)}
$$

**M03.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.34, 0.4, 0.26)
\qquad \text{(M03.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Human-centric friction” (index 0, C = -1.700); the prior is `D = (0.7200, 0.2000, 0.0800)` and the posterior after that observation is `q0 = (0.9314, 0.0582, 0.0103)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.838. Values are copied from [`evidence/worked_examples/M03.json`](../../evidence/worked_examples/M03.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Instrument for data collection** (selected) | (0.382, 0.523, 0.095) | (0.407, 0.411, 0.182) | -0.379 | +0.273 | -0.107 | 0.340 | 0.9997 | yes (max \|Δ\| = 8.33e-08) |
| u1 — Redesign for human-machine teaming | (0.751, 0.162, 0.087) | (0.637, 0.238, 0.125) | -0.872 | +0.231 | -0.642 | 0.400 | 2.26e-04 | yes (max \|Δ\| = 3.41e-07) |
| u2 — Encode production logic | (0.790, 0.147, 0.063) | (0.663, 0.230, 0.106) | -0.947 | +0.197 | -0.750 | 0.260 | 2.60e-05 | yes (max \|Δ\| = 2.77e-08) |

Highest policy probability at t = 0: u0 — Instrument for data collection, `q(π=u0) = 0.9997`, with EU = -0.379, IG = +0.273, and neg-EFE = -0.107 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Instrument for data collection (matches highest-probability action: yes). Max |Δneg-EFE| = 3.41e-07; max |Δq(π)| = 8.33e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Instrument for data collection”) and observation `o0` (“Human-centric friction”), the predicted next state is `p1 = (0.3818, 0.5231, 0.0952)`, the unnormalized update is `(0.3054, 0.0942, 0.0076)`, and the posterior is `q1 = (0.7501, 0.2312, 0.0187)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7501, 0.2312, 0.0187)`, with maximum absolute error 2.85e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

Machine-ergonomic readiness is a latent condition, not a dashboard reading: sensor coverage can be high while process knowledge remains tacit, technician-productivity readouts are noisy, and retrofit stages overlap, so the operations lead must update s0/s1/s2 from observations before choosing a lever.

### Epistemic value

At pure s0 instrumentation is the information and utility leader (IG 0.265 vs 0.182 for redesign and 0.153 for encoding), since it reveals what is already machine-readable. Teaming redesign owns the broadest information region on the 21x21 grid (142 of 231 points versus 16 for instrumentation and 73 for encoding); at pure s2 it still produces the highest raw IG (0.281), yet encoding is selected there with EU 0.620 against 0.294 for redesign.

### Pragmatic value

C = (-1.70, 0.12, 1.45) strongly rewards machine-ergonomic readiness over partial instrumentation and human-centric friction. In pure states the EU leaders are instrumentation in s0 (-0.418 vs -0.972 for redesign and -1.034 for encoding), teaming redesign in s1 (0.518 vs 0.179 encoding and 0.115 instrumentation), and encoded production logic in s2 (0.620 vs 0.301 instrumentation and 0.294 redesign). The seed-0 rollout earns a preference gain of +1.055.

### Policy reading

The design intends instrumentation to make a legacy plant legible, teaming redesign to convert instrumentation into cellular readiness, and encoded production logic to hold that readiness once cells exist; redesign at maturity is treated as disruptive. On the simplex each lever is optimal somewhere (EFE-optimal counts 82/83/66 out of 231; pure-state posterior probabilities 1.000 for u0, 0.994 for u1, 0.956 for u2). The default seed-0 trajectory over 16 steps used u0 four times, u1 five times, and u2 seven times, following [0,0,1,2,2,1,0,1,2,1,0,1,2,2,2,2]; belief readouts on some seeds remain diffuse, so policy choice is driven by relative state beliefs rather than certainty.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 16 steps |
| Action counts (seed 0) | u0 Instrument for data collection = 4; u1 Redesign for human-machine teaming = 5; u2 Encode production logic = 7 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.976 |
| Max single-action share | 0.438 |
| Preference gain | +1.055 |
| Mean chosen expected utility (EU) | 0.258 |
| Mean chosen information gain (IG) | 0.271 |
| Mean chosen neg-EFE | 0.529 |
| Policy entropy (normalized mean) | 0.321 |
| Belief entropy, initial → final | 0.254 → 0.296 (reduction -0.042) |
| EFE recomputation max abs error | 3.41e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.438 ≤ 0.8); preference-gain check met (PG +1.055 > 0); EFE-consistency check met (max |Δneg-EFE| 3.41e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.438 (met) |
| Normalized action entropy | 0.000 | 0.976 |
| Preference gain (raw nats) | +1.319 | +1.055 |
| Mean chosen EU (raw nats) | 1.135 | 0.258 |
| Mean chosen IG | 0.181 | 0.271 |

Per-model analysis: [`evidence/active_inference/M03.json`](../../evidence/active_inference/M03.json). Recomputed from `evidence/models/M03/extracted.json`, `evidence/models/M03/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.624–0.976 (mean 0.874); preference gain +0.919–+1.707 (mean +1.193); max action share 0.438–0.562 (mean 0.487).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 4 / 5 / 7 | 3 | 0.976 | +1.055 | 0.438 | met |
| 1 | 2 / 6 / 8 | 3 | 0.887 | +1.282 | 0.500 | met |
| 2 | 3 / 7 / 6 | 3 | 0.950 | +1.002 | 0.438 | met |
| 3 | 3 / 8 / 5 | 3 | 0.932 | +0.919 | 0.500 | met |
| 4 | 0 / 7 / 9 | 2 | 0.624 | +1.707 | 0.562 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Instrument for data collection | u1 — Redesign for human-machine teaming | u2 — Encode production logic |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 82 (35.5%) | 91 (39.4%) | 58 (25.1%) |
| Best-IG grid points | 16 | 142 | 73 |
| Observed seed-0 action counts | 4 | 5 | 7 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.985); grid-optimal actions: u0 (Instrument for data collection), u1 (Redesign for human-machine teaming), u2 (Encode production logic); observed seed-0 actions: u0 (Instrument for data collection), u1 (Redesign for human-machine teaming), u2 (Encode production logic); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.293 | 0.335 | +0.042 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.697 | 0.622 | -0.075 |
| Preference range `max C - min C` (raw nats) | 4.500 | 3.150 | -1.350 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Just as software was overhauled for agentic use in 2026, physical manufacturing infrastructure will be retrofitted in 2027 for intelligent machines—encoding production logic and process knowledge into the factory itself.

### Request or prediction

Bitsky predicts 2027 will bring the rise of machine ergonomics: an overhaul of factories, tools, and hardware for data collection, model training, and fleet management, designed for human-machine teaming and cellular, composable production in anticipation of robotic automation.

### Source excerpt

> Just as computational logic is etched into silicon, production logic needs to be encoded into the factory itself. Process knowledge needs to be embodied.

Source: [Will Bitsky, American Dynamism: Machine ergonomics](https://www.a16z.news/i/229501557/will-bitsky-american-dynamism-machine-ergonomics) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. The digital world relaxed human-centric ergonomic constraints in 2026 to retrofit developer tools, data infrastructure, and applications for agents.
2. The same shift now reaches manufacturing and supply chains, where infrastructure built around human ergonomics is ill-suited to intelligent machines.
3. Factories are overhauled for data collection, model training, and fleet management, with sensor and camera placement optimized for RL and simulation.
4. Production logic is encoded into the factory and process knowledge is embodied in cellular, composable production cells and human-machine teams.
5. Technicians gain productivity and safety alongside machines, preparing the ground for robotic automation that arrives later rather than overnight.

### Bottleneck

Automation comes last: robot models and deployment motions take time to improve, so the binding constraint is retrofitting factories, tools, and hardware for data collection, model training, and fleet management before robots can be deployed.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Factory operations lead choosing which retrofitting lever to apply next to make a plant ready for intelligent machines and eventual robotic automation.
- **Preference (`C`):** C = (-1.70, 0.12, 1.45) ranks o2 (machine-ergonomic readiness) above o1 (partial instrumentation and teaming) above o0 (human-centric friction), so pragmatic value rewards a plant that machines can actually work in, not merely one that is wired.
- **Dynamics (`B`):** B makes instrumentation the first lever out of the legacy plant: from s0 it moves to s1 with 0.52 (stays s0 0.40, s2 0.08), while teaming redesign (stays s0 0.80) or encoding (stays s0 0.84) before data exists mostly leaves the plant unchanged. From s1 teaming redesign converts instrumentation into a cellular plant with 0.62 to s2 (s1 0.30, s0 0.08), ahead of encoding (s2 0.32, s1 0.56, s0 0.12), while additional instrumentation without redesign mostly stays partial (s1 0.58, s2 0.28). At s2 encoded production logic holds readiness with 0.70 (s1 0.24, s0 0.06), whereas teaming redesign risks disturbing working cells (s2 0.44, s1 0.44, s0 0.12).
- **Prior (`D`):** D = (0.72, 0.20, 0.08) starts mostly in the human-ergonomic legacy state because existing factories, tools, and hardware were built around human use rather than modern production logic.
- **Key tradeoff:** Instrumenting for data now versus redesigning cells into human-machine teams and encoding production logic once instrumentation exists, with redesign at maturity carrying risk of disturbing working cells and automation arriving after the retrofit.
- **Horizon:** 16 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Human-ergonomic legacy plant | Layout, tools, and sensor coverage are designed around human operators, process knowledge is tacit, and little production data is machine-readable. |
| 1 | Instrumented human-machine teaming plant | Sensors, cameras, and cellular modules make production data machine-readable, and layouts and technician workflows are being rebuilt into human-machine teams. |
| 2 | Machine-ergonomic cellular plant | Production logic is embodied in composable, extensible cells with data pipelines ready for RL, model training, and fleet management. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Human-centric friction | Process knowledge remains tacit with technicians, sensor coverage is poor, and layouts and tools still assume purely human ergonomics. |
| 1 | Partial instrumentation and teaming | Data collection and human-machine teaming are improving technician productivity and safety, and some process knowledge is becoming machine-readable. |
| 2 | Machine-ergonomic readiness | Cellular, composable production cells, RL-ready sensor placement, and fleet management pipelines make the plant ready for intelligent machines. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Instrument for data collection | Overhaul sensor and camera placement for RL and simulation, protecting IP while capturing machine-readable production data. |
| 1 | Redesign for human-machine teaming | Reconfigure layouts and tools into cellular, composable cells that empower technicians to raise productivity and safety alongside machines. |
| 2 | Encode production logic | Embody process knowledge into the factory itself and build model-training and fleet-management infrastructure for future robotic automation. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `factory_data_readiness` | `information` | Observed availability of machine-readable sensor, camera, and process data from the plant, treated as evidence of instrumentation progress. |
| `robot_deployment_maturity` | `capability` | Observed maturity of robot models and deployment motions, indicating how much factory retrofitting must lead eventual automation. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `retrofit_action_signal` | `option` | Chosen plant retrofit lever (instrumentation, human-machine teaming, or encoded production logic) that robotics and workforce models can treat as an observation. |
| `factory_readiness_state` | `state` | Inferred machine-ergonomic readiness stage passed to robotics, supply-chain, and workforce-planning models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Factories show more machine-readable process data, cellular and composable layouts, and human-machine teaming that raises technician productivity and safety while preparing data and fleet infrastructure for later robot deployment.
- **Failure signal:** Retrofits leave process knowledge tacit and layouts human-centric, collected data is unusable for RL or training, or automation is forced before data, model, and fleet infrastructure are ready.
- **Observable metrics:**
  - share of production steps instrumented for machine-readable data
  - share of process knowledge documented and encoded into factory systems
  - technician productivity and safety incident rates
  - time and cost to onboard a robot policy in the plant
  - modularity and reusability of production cells

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical factory model or a forecast for any manufacturing sector.
- It collapses overlapping retrofit levers—sensor placement, cellular layout, human-machine teaming, process encoding, and fleet management—into three actions and three hidden states.
- The readiness ladder is coarse, whereas the essay stresses that automation comes last and that v1 factories mix craftsmanship and brute force; state s2 represents machine-ergonomic readiness, not full autonomy.
- Matrix entries and the 16-step horizon are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to factory or labor data.
- This v3 remediation makes the retrofit policy readiness-contingent and verified across seeds 0-4 (all pass the recorded criteria; seed-0 action counts u0=4, u1=5, u2=7), but noisy readiness readouts can leave posterior entropy high or slightly rising on individual seeds rather than guaranteeing learning.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M03/extracted.json`](../../evidence/models/M03/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M03/simulation.json`](../../evidence/models/M03/simulation.json)
- Model evidence summary: [`evidence/models/M03/summary.json`](../../evidence/models/M03/summary.json)
- Active-inference analysis: [`evidence/active_inference/M03.json`](../../evidence/active_inference/M03.json)
- Worked two-step example: [`evidence/worked_examples/M03.json`](../../evidence/worked_examples/M03.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
