<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M02 — Superhuman hardware engineering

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
| Code | `M02` |
| Number | 2 |
| GNN model name | Atoms-in-the-Loop Hardware Studio |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Intelligence Gets Physical |
| Title | Superhuman hardware engineering |
| Contributors | Christian Keil |
| Contributor team | American Dynamism |
| Source heading | Christian Keil, American Dynamism: Superhuman hardware engineering |
| Source | [source anchor](https://www.a16z.news/i/229501557/christian-keil-american-dynamism-superhuman-hardware-engineering) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 2 (M02) — Atoms-in-the-Loop Hardware Studio: six-panel evidence figure](../../manuscript/figures/models/M02.png)

**Model 2 (M02) — Atoms-in-the-Loop Hardware Studio.** Six-panel evidence figure for the Big Idea “Superhuman hardware engineering” (Christian Keil; Intelligence Gets Physical), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M02/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Design decoupled from atoms; s1 = Partially closed loop; s2 = Tight atoms-in-the-loop cycle; o0 = Lossy physical feedback; o1 = Partial loop closure; o2 = Tight physical feedback; u0 = Improve simulation and world models; u1 = Build physical test pipeline; u2 = Codify process knowledge and supply capacity. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M02.png) · [vector PDF](../../manuscript/figures/models_pdf/M02.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M02/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M02/simulation.json`. Numbers (M02.1)–(M02.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M02

These equations instantiate the shared family definitions for **M02: Atoms-in-the-Loop Hardware Studio** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Design decoupled from atoms`; `s_1 = Partially closed loop`; `s_2 = Tight atoms-in-the-loop cycle`; `o_0 = Lossy physical feedback`; `o_1 = Partial loop closure`; `o_2 = Tight physical feedback`; `u_0 = Improve simulation and world models`; `u_1 = Build physical test pipeline`; `u_2 = Codify process knowledge and supply capacity`

**M02.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Improve simulation and world models`, `Build physical test pipeline`, and `Codify process knowledge and supply capacity`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.919609, 0.0751315, 0.00525921)
\qquad \text{(M02.1)}
$$

**M02.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.68, 0.25, 0.07)
\qquad \text{(M02.2)}
$$

**M02.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-1.45, 0.1, 1.3)
\qquad \text{(M02.3)}
$$

**M02.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M02.4)}
$$

**M02.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.36, 0.34, 0.3)
\qquad \text{(M02.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Lossy physical feedback” (index 0, C = -1.450); the prior is `D = (0.6800, 0.2500, 0.0700)` and the posterior after that observation is `q0 = (0.9196, 0.0751, 0.0053)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.567. Values are copied from [`evidence/worked_examples/M02.json`](../../evidence/worked_examples/M02.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Improve simulation and world models | (0.631, 0.265, 0.104) | (0.501, 0.341, 0.158) | -0.487 | +0.259 | -0.227 | 0.360 | 0.0111 | yes (max \|Δ\| = 1.26e-08) |
| **u1 — Build physical test pipeline** (selected) | (0.324, 0.578, 0.099) | (0.329, 0.491, 0.179) | -0.195 | +0.252 | +0.057 | 0.340 | 0.9887 | yes (max \|Δ\| = 2.32e-08) |
| u2 — Codify process knowledge and supply capacity | (0.762, 0.174, 0.064) | (0.579, 0.300, 0.121) | -0.652 | +0.190 | -0.462 | 0.300 | 2.16e-04 | yes (max \|Δ\| = 1.16e-07) |

Highest policy probability at t = 0: u1 — Build physical test pipeline, `q(π=u1) = 0.9887`, with EU = -0.195, IG = +0.252, and neg-EFE = +0.057 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Build physical test pipeline (matches highest-probability action: yes). Max |Δneg-EFE| = 1.16e-07; max |Δq(π)| = 7.84e-09 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Build physical test pipeline”) and observation `o0` (“Lossy physical feedback”), the predicted next state is `p1 = (0.3236, 0.5777, 0.0987)`, the unnormalized update is `(0.2330, 0.0924, 0.0039)`, and the posterior is `q1 = (0.7074, 0.2806, 0.0120)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7074, 0.2806, 0.0120)`, with maximum absolute error 6.59e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

Build outcomes and measurements arrive late and unevenly, and a simulated result can look tight while the loop has drifted away from the atoms; the studio lead must infer whether the studio is decoupled, partially closed, or tight from noisy physical feedback before committing capacity.

### Epistemic value

Across the simplex, simulation is the most frequent state-information winner (162 of 231 grid points) because its action slice fans probability across all three loop states; at pure s0 the first physical test pipeline is actually IG-best (0.240 vs 0.211 for simulation) and is chosen as both pragmatic and epistemic move. At pure s1 simulation leads EU (0.569) while the test pipeline retains slightly higher raw IG (0.302 vs 0.273); at pure s2 simulation has the largest raw IG (0.351) but low EU (0.199), so codification wins the policy on expected utility (0.510 vs 0.432 for testing).

### Pragmatic value

C = (-1.45, 0.10, 1.30) prefers tight feedback to partial closure to lossy feedback. In pure s0 the physical test pipeline has EU -0.230 (simulation -0.577, codification -0.731); once the loop is partially closed, simulation gives EU 0.569 and codification 0.237; at tight closure codification reaches EU 0.510 while testing gives 0.432. Seed-0 observations exceed the prior-predictive preference by +0.542.

### Policy reading

Intended behavior is a loop-closure ladder held in check by drift: test pipeline out of decoupled design, calibrated simulation from partial closure, codification and supply capacity at tight closure. All three actions own non-empty regions of the belief simplex (EFE-best grid counts 93/96/42; pure-state posterior probabilities 0.997 for u1 at s0, 0.992 for u0 at s1, 0.751 for u2 at s2). The seed-0 rollout of 14 steps actually chose u0=4, u1=5, u2=5 in the order [1,1,2,0,2,1,1,0,2,0,1,0,2,2], so the policy visits test, simulation, and codification and switches on inferred loop state; policy margins on mixed beliefs vary with noisy feedback.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 14 steps |
| Action counts (seed 0) | u0 Improve simulation and world models = 4; u1 Build physical test pipeline = 5; u2 Codify process knowledge and supply capacity = 5 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.995 |
| Max single-action share | 0.357 |
| Preference gain | +0.542 |
| Mean chosen expected utility (EU) | 0.241 |
| Mean chosen information gain (IG) | 0.311 |
| Mean chosen neg-EFE | 0.552 |
| Policy entropy (normalized mean) | 0.489 |
| Belief entropy, initial → final | 0.272 → 0.339 (reduction -0.066) |
| EFE recomputation max abs error | 1.74e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.357 ≤ 0.8); preference-gain check met (PG +0.542 > 0); EFE-consistency check met (max |Δneg-EFE| 1.74e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.357 (met) |
| Normalized action entropy | 0.000 | 0.995 |
| Preference gain (raw nats) | +1.589 | +0.542 |
| Mean chosen EU (raw nats) | 1.108 | 0.241 |
| Mean chosen IG | 0.175 | 0.311 |

Per-model analysis: [`evidence/active_inference/M02.json`](../../evidence/active_inference/M02.json). Recomputed from `evidence/models/M02/extracted.json`, `evidence/models/M02/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.818–0.995 (mean 0.925); preference gain +0.542–+1.353 (mean +0.898); max action share 0.357–0.500 (mean 0.457).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 4 / 5 / 5 | 3 | 0.995 | +0.542 | 0.357 | met |
| 1 | 5 / 3 / 6 | 3 | 0.966 | +1.046 | 0.429 | met |
| 2 | 7 / 3 / 4 | 3 | 0.942 | +0.678 | 0.500 | met |
| 3 | 7 / 2 / 5 | 3 | 0.903 | +0.874 | 0.500 | met |
| 4 | 6 / 1 / 7 | 3 | 0.818 | +1.353 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Improve simulation and world models | u1 — Build physical test pipeline | u2 — Codify process knowledge and supply capacity |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 97 (42.0%) | 98 (42.4%) | 36 (15.6%) |
| Best-IG grid points | 162 | 14 | 55 |
| Observed seed-0 action counts | 4 | 5 | 5 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.926); grid-optimal actions: u0 (Improve simulation and world models), u1 (Build physical test pipeline), u2 (Codify process knowledge and supply capacity); observed seed-0 actions: u0 (Improve simulation and world models), u1 (Build physical test pipeline), u2 (Codify process knowledge and supply capacity); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.318 | 0.197 | -0.121 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.722 | 0.615 | -0.107 |
| Preference range `max C - min C` (raw nats) | 5.000 | 2.750 | -2.250 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Frontier models are getting good at hardware design, but the binding challenge is the lossy interface between bits and atoms; whoever closes the tightest design-build-test-iterate loop with atoms in the loop captures material abundance.

### Request or prediction

Keil predicts frontier AI will reach into the physical world and argues that builders need better simulation tools, greater manufacturing and supply-chain capacity, and data pipelines that capture technician process knowledge to close the hardware iteration loop.

### Source excerpt

> Whoever builds the tightest design, build, test, iterate loop, with atoms in the loops, wins — and brings about material abundance, just as the current frontier models brought about digital abundance in 2026.

Source: [Christian Keil, American Dynamism: Superhuman hardware engineering](https://www.a16z.news/i/229501557/christian-keil-american-dynamism-superhuman-hardware-engineering) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Frontier models make hardware design cheaper and faster, but design is only the easy first step.
2. Writing changes from bits to atoms is hard because parts must be procured, custom components manufactured, assemblies brought together, vendors navigated, and all of it done at scale.
3. Reading measurements back into a computer is also hard because the physical world is non-uniform and changing, data is sparse and expensive, processes take time, and customer preferences are qualitative.
4. Better simulation, manufacturing and supply-chain capacity, and data pipelines that capture master-technician process knowledge tighten the loop between digital design and physical evidence.
5. The team that closes the tightest design-build-test-iterate loop with atoms in the loop turns physical iteration into compounding learning and unlocks material abundance.

### Bottleneck

The lossy, slow, and expensive interface between bits and atoms: sparse and costly measurement data, non-uniform physical processes, vendor and manufacturing friction, and tacit process knowledge held only by master technicians.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Hardware studio engineering lead choosing where to invest the next iteration to tighten the design-build-test-iterate loop with atoms in the loop.
- **Preference (`C`):** C = (-1.45, 0.10, 1.30) ranks o2 (tight physical feedback) above o1 (partial loop closure) above o0 (lossy physical feedback), so pragmatic value rewards a genuinely closed loop rather than fast digital iteration alone.
- **Dynamics (`B`):** B encodes a non-monotone atoms-in-the-loop mechanism. The physical test pipeline u1 is what creates partial closure from s0 (s1 0.58; s0 0.34, s2 0.08); calibrated simulation u0 is what tightens a partial loop to s2 (0.62 from s1; s1 0.32, s0 0.06) but drifts back toward decoupled design when over-used at s2 (s0 0.20, s1 0.42, s2 0.38); codification and supply capacity u2 holds a tight cycle (s2 0.60 from s2, s1 0.50 from s1, stays s0 0.82 when premature). The test pipeline also maintains s2 at 0.50 and simulation alone from s0 mostly leaves the loop decoupled (s0 0.68).
- **Prior (`D`):** D = (0.68, 0.25, 0.07) starts mostly decoupled from atoms because frontier design tools are already strong while physical feedback remains the lossy bottleneck, and it keeps enough mass off s0 that belief updating can redirect investment.
- **Key tradeoff:** Paying for physical test pipelines to put atoms in the loop versus investing in cheaper simulation and world models that tighten a partial loop once some data exist, while codifying process knowledge and supply capacity only pays off after physical feedback exists and simulation-only iteration at scale drifts away from atoms.
- **Horizon:** 14 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Design decoupled from atoms | Digital design is strong but builds, measurements, and physical feedback are slow, sparse, or absent, so the loop barely closes. |
| 1 | Partially closed loop | Simulation and the first physical builds and tests begin returning evidence into design, but coverage is partial, slow, and not yet repeatable at scale. |
| 2 | Tight atoms-in-the-loop cycle | Simulation, manufacturing capacity, and process-knowledge pipelines make design-build-test-iterate fast, rich, and repeatable at scale. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Lossy physical feedback | Sparse, slow, or non-uniform measurements and vendor friction; design changes do not reliably translate into working atoms. |
| 1 | Partial loop closure | Some test measurements, build outcomes, or supply-chain signals feed back into design iteration, but coverage remains incomplete. |
| 2 | Tight physical feedback | Fast, rich build-measure-test feedback and reusable process knowledge flow reliably back into design and scale. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Improve simulation and world models | Invest in better digital simulation of physical behavior so problems are caught before committing to an expensive physical build. |
| 1 | Build physical test pipeline | Procure parts, build assemblies, and instrument tests to read real-world measurements back into the computer faster. |
| 2 | Codify process knowledge and supply capacity | Capture master-technician process knowledge in data pipelines and expand manufacturing and supply-chain capacity around the studio. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `design_candidate_signal` | `information` | AI-generated hardware design, simulation result, or proposed design change observed as the current digital design state. |
| `physical_test_feedback` | `evidence` | Build outcomes, measurement data, vendor constraints, and supply-chain throughput observed from the physical side of the loop. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `loop_closure_investment` | `option` | Three-level investment choice (simulation, physical test pipeline, or process codification) that downstream factory and supply models can treat as an observation. |
| `loop_closure_stage` | `state` | Inferred stage of the design-build-test-iterate loop passed to manufacturing, supply-chain, and robotics models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Design-build-test-iterate cycle time and cost fall while physical builds succeed more often, because rich test data, simulation, and captured process knowledge feed back into design at scale.
- **Failure signal:** Design tools improve but physical iteration remains slow and lossy, measurement data stays sparse, process knowledge remains tacit with master technicians, and loop closure stalls.
- **Observable metrics:**
  - iteration cycle time from design change to verified physical test
  - cost per physical build and test iteration
  - share of test measurements captured in reusable data pipelines
  - first-pass physical build success rate
  - share of master-technician process knowledge documented

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical model of hardware engineering productivity or a forecast for any specific hardware category.
- The model treats simulation, physical test pipelines, and process codification as three separable actions even though they overlap and reinforce one another in practice.
- It collapses heterogeneous bits-to-atoms frictions (vendor navigation, part procurement, non-uniform materials, qualitative customer preferences, and long physical lead times) into three noisy observation classes.
- Matrix entries and the 14-step horizon are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to manufacturing or test data.
- This v3 remediation makes the investment policy loop-state contingent and verified across seeds 0-4 (all pass the recorded criteria; seed-0 counts u0=4, u1=5, u2=5), but the action distribution and belief entropy vary by seed and are not a forecast.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M02/extracted.json`](../../evidence/models/M02/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M02/simulation.json`](../../evidence/models/M02/simulation.json)
- Model evidence summary: [`evidence/models/M02/summary.json`](../../evidence/models/M02/summary.json)
- Active-inference analysis: [`evidence/active_inference/M02.json`](../../evidence/active_inference/M02.json)
- Worked two-step example: [`evidence/worked_examples/M02.json`](../../evidence/worked_examples/M02.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
