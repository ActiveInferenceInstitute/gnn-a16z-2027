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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.84517, 0.140625, 0.0142045)
\qquad \text{(M02.1)}
$$

**M02.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.7, 0.22, 0.08)
\qquad \text{(M02.2)}
$$

**M02.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-1.8, 0.05, 1.7)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.45, 0.33, 0.22)
\qquad \text{(M02.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Lossy physical feedback” (index 0, C = -1.800); the prior is `D = (0.7000, 0.2200, 0.0800)` and the posterior after that observation is `q0 = (0.8452, 0.1406, 0.0142)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.789. Values are copied from [`evidence/worked_examples/M02.json`](../../evidence/worked_examples/M02.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Improve simulation and world models | (0.653, 0.212, 0.135) | (0.534, 0.313, 0.153) | -0.685 | +0.150 | -0.535 | 0.450 | 0.0427 | yes (max \|Δ\| = 2.51e-07) |
| **u1 — Build physical test pipeline** (selected) | (0.359, 0.486, 0.154) | (0.435, 0.402, 0.163) | -0.485 | +0.163 | -0.322 | 0.330 | 0.9517 | yes (max \|Δ\| = 1.85e-07) |
| u2 — Codify process knowledge and supply capacity | (0.703, 0.188, 0.110) | (0.556, 0.304, 0.139) | -0.749 | +0.131 | -0.618 | 0.220 | 0.0055 | yes (max \|Δ\| = 4.07e-08) |

Highest policy probability at t = 0: u1 — Build physical test pipeline, `q(π=u1) = 0.9517`, with EU = -0.485, IG = +0.163, and neg-EFE = -0.322 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Build physical test pipeline (matches highest-probability action: yes). Max |Δneg-EFE| = 1.91e-07; max |Δq(π)| = 2.51e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Build physical test pipeline”) and observation `o0` (“Lossy physical feedback”), the predicted next state is `p1 = (0.3592, 0.4865, 0.1543)`, the unnormalized update is `(0.2442, 0.1751, 0.0154)`, and the posterior is `q1 = (0.5617, 0.4028, 0.0355)`. PyMDP's committed `simulation.beliefs[1]` is `(0.5617, 0.4028, 0.0355)`, with maximum absolute error 3.34e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The studio lead cannot directly see how tightly the design-build-test loop is closed: physical feedback arrives late, sparsely, and non-uniformly, and partial closure at s1 emits o1 0.56 while still leaking to o0 (0.36) and o2 (0.08); s0 emits partial closure 0.24 and s2 emits it 0.28 while tight s2 emits o2 only 0.62 with o1 0.28 and o0 0.10. The loop state must be inferred from repeated build/test and supply readouts.

### Epistemic value

Calibrated simulation from partial closure spreads predicted outcomes across all three loop states, making its result informative about whether physical evidence is calibrated, while the physical test pipeline from decoupled s0 reveals whether atoms actually enter the loop. Exact IG, EU, neg-EFE, and t=0/t=1 worked values are generated from the committed matrices in evidence/worked_examples/M02.json and evidence, not hard-coded here.

### Pragmatic value

C = (-1.80, 0.05, 1.70) prefers tight physical feedback to partial closure to lossy feedback. The transition design makes the physical test pipeline the expected-utility leader from pure s0, calibrated simulation from partial s1 (s2 0.56 after the v5 refinement), and codification/supply capacity from tight s2; exact numeric decompositions are generated in evidence/worked_examples/M02.json and evidence.

### Policy reading

Intended behavior is a loop-closure ladder with drift: test pipeline when decoupled, calibrated simulation when partially closed, and codify/supply capacity when tight. Because calibrated simulation now amplifies partial closure more strongly, the policy should move from physical testing to simulation at partial closure and to codification at tight closure as readouts change belief. The default seed-0 rollout exercises all three actions, and all five seeds 0-4 pass the recorded thresholds with single-action share at or below 0.714; exact traces and metrics are generated in evidence, not hand-coded here.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 14 steps |
| Action counts (seed 0) | u0 Improve simulation and world models = 4; u1 Build physical test pipeline = 5; u2 Codify process knowledge and supply capacity = 5 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.995 |
| Max single-action share | 0.357 |
| Preference gain | +0.517 |
| Mean chosen expected utility (EU) | -0.031 |
| Mean chosen information gain (IG) | 0.208 |
| Mean chosen neg-EFE | 0.176 |
| Policy entropy (normalized mean) | 0.764 |
| Belief entropy, initial → final | 0.436 → 0.449 (reduction -0.013) |
| EFE recomputation max abs error | 1.91e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.357 ≤ 0.8); preference-gain check met (PG +0.517 > 0); EFE-consistency check met (max |Δneg-EFE| 1.91e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +1.589 | +0.517 |
| Mean chosen EU (raw nats) | 1.108 | -0.031 |
| Mean chosen IG | 0.175 | 0.208 |

Per-model analysis: [`evidence/active_inference/M02.json`](../../evidence/active_inference/M02.json). Recomputed from `evidence/models/M02/extracted.json`, `evidence/models/M02/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.725–0.995 (mean 0.912); preference gain +0.517–+1.649 (mean +0.981); max action share 0.357–0.714 (mean 0.486).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 4 / 5 / 5 | 3 | 0.995 | +0.517 | 0.357 | met |
| 1 | 3 / 4 / 7 | 3 | 0.942 | +1.031 | 0.500 | met |
| 2 | 5 / 4 / 5 | 3 | 0.995 | +0.781 | 0.357 | met |
| 3 | 7 / 2 / 5 | 3 | 0.903 | +0.928 | 0.500 | met |
| 4 | 2 / 2 / 10 | 3 | 0.725 | +1.649 | 0.714 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Improve simulation and world models | u1 — Build physical test pipeline | u2 — Codify process knowledge and supply capacity |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 59 (25.5%) | 133 (57.6%) | 39 (16.9%) |
| Best-IG grid points | 97 | 55 | 79 |
| Observed seed-0 action counts | 4 | 5 | 5 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.880); grid-optimal actions: u0 (Improve simulation and world models), u1 (Build physical test pipeline), u2 (Codify process knowledge and supply capacity); observed seed-0 actions: u0 (Improve simulation and world models), u1 (Build physical test pipeline), u2 (Codify process knowledge and supply capacity); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.318 | 0.148 | -0.170 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.722 | 0.505 | -0.216 |
| Preference range `max C - min C` (raw nats) | 5.000 | 3.500 | -1.500 |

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
- **Preference (`C`):** C = (-1.80, 0.05, 1.70) ranks o2 (tight physical feedback) above o1 (partial loop closure) above o0 (lossy physical feedback), so pragmatic value rewards a genuinely closed atoms-in-the-loop cycle rather than fast digital iteration alone.
- **Dynamics (`B`):** B encodes a non-monotone atoms-in-the-loop mechanism. Simulation u0 from s0 leaves the studio decoupled (s0 0.76, s1 0.18, s2 0.06); from s1 the v5-refined calibrated simulation amplifies existing physical evidence more strongly and tightens the loop (s2 0.56, s1 0.38, s0 0.06); at s2 over-simulation without new atoms drifts back toward partial closure (s2 0.40, s1 0.44, s0 0.16). Physical test pipeline u1 puts atoms in the loop from s0 (s1 0.50, s2 0.10, s0 0.40), adds evidence from s1 (s2 0.44, s1 0.42), and holds s2 0.56 with build variance (s1 0.34). Codification/supply u2 is premature from s0 (s0 0.82), captures knowledge and capacity from s1 (s2 0.48, s1 0.46), and holds the tight cycle at s2 (s2 0.60, s1 0.32).
- **Prior (`D`):** D = (0.70, 0.22, 0.08) starts mostly decoupled from atoms because frontier design tools are strong while physical feedback is the lossy bottleneck, while retaining enough uncertainty about partial closure for observations to redirect investment.
- **Key tradeoff:** Paying for a physical test pipeline to put atoms in the loop, using calibrated simulation to amplify existing physical evidence from partial closure, and codifying process knowledge and supply capacity only when a loop exists; bits-only simulation from s0 remains decoupled and over-simulation at maturity drifts away from atoms.
- **Horizon:** 14 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Design decoupled from atoms | Digital design is strong but builds, measurements, and physical feedback are slow, sparse, or absent, so the loop barely closes. |
| 1 | Partially closed loop | Simulation and early physical builds return evidence, but readouts remain asymmetric: partial closure emits partial-loop evidence 0.56 while still leaking lossy feedback 0.36 and early-success tight feedback 0.08. |
| 2 | Tight atoms-in-the-loop cycle | Simulation, manufacturing capacity, and process-knowledge pipelines make design-build-test-iterate fast, repeatable, and grounded in atoms; tight feedback is strong (o2 0.62) but not noiseless. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Lossy physical feedback | Sparse, slow, or non-uniform measurements and vendor friction; most likely at s0 (0.68) but also common at s1 (0.36) when tests are late or fail, and still emitted at s2 (0.10). |
| 1 | Partial loop closure | Some test measurements or supply signals feed back into design; s1 emits it 0.56 while decoupled s0 emits it 0.24 and tight s2 emits it 0.28. |
| 2 | Tight physical feedback | Fast, rich build-measure-test feedback and reusable process knowledge; strongest at s2 (0.62) and only rarely mimicked by early first-build successes at s1 (0.08). |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Improve simulation and world models | Invest in better digital simulation of physical behavior; cheap but bits-only from s0 (stays decoupled 0.76), a calibrated amplifier of existing physical evidence from s1 (tightens to s2 0.56), and a drift from atoms if overused at s2. |
| 1 | Build physical test pipeline | Procure parts, build assemblies, and instrument tests to read real-world measurements back into the computer faster; the route that puts atoms in the loop from s0 (s1 0.50). |
| 2 | Codify process knowledge and supply capacity | Capture master-technician process knowledge in data pipelines and expand manufacturing and supply-chain capacity; premature without a loop (s0 0.82), converts partial closure into repeatable capacity, and holds a tight cycle (s2 0.60). |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Christian Keil's claim that frontier models make hardware design easier but the binding constraint is the lossy bits-to-atoms interface: procuring compatible parts, manufacturing custom components, assembling complex systems, navigating vendors at scale, and reading sparse, expensive, non-uniform, time-delayed or qualitative physical measurements back into computers. It models a studio lead choosing simulation/world models, a physical test pipeline, or process-knowledge and supply-chain codification; it abstracts away specific vendor networks, part lead times, technician training, and product-market fit.

### Modeling choices

- The decision maker is a hardware studio engineering lead allocating the next iteration across digital simulation, physical test infrastructure, and process codification, matching the essay's design-build-test-iterate loop.
- States compress loop closure into decoupled design, partial closure, and tight atoms-in-the-loop cycle, capturing the essay's claim that design alone is insufficient without physical feedback.
- Observations are lossy feedback, partial closure, and tight feedback, deliberately overlapping because sparse tests and first-build successes make partial closure hard to read.
- Actions are simulation/world models, physical test pipeline, and process-knowledge/supply capacity because these are the three levers the essay names for tightening the loop.
- C rewards tight physical feedback over partial closure and lossy feedback, D starts mostly decoupled because design tools are strong, and E tilts toward simulation because it is the cheapest familiar habit.

### Parameter rationale

- A sets s1 to emit o1 0.56 with o0 0.36 and o2 0.08, s2 to emit o2 0.62 with o1 0.28 and o0 0.10, and s0 to emit o0 0.68 with o1 0.24; these asymmetric confusions are authored illustrative priors, not fitted frequencies.
- B makes calibrated simulation from partial closure convert strongly to tight closure (s2 0.56, s1 0.38) while simulation from decoupled s0 stays decoupled (s0 0.76), and it makes physical testing the s0-entry route (s1 0.50) with build-variance slips at s2; all values are hand-set illustrative priors.
- Codification/supply capacity u2 holds tight closure at s2 (0.60) while remaining premature at s0 (0.82); C=(-1.80,0.05,1.70), D=(0.70,0.22,0.08), E=(0.45,0.33,0.22), and horizon 14 are hand-authored illustrative priors, never fitted numbers.
- The 3x3x3 lens usefully makes the loop's digital-vs-physical coupling explicit, but it is a coarse qualitative architecture rather than a hardware engineering productivity estimate.

### Empirical anchors

- Iteration cycle time and cost from design edit to verified physical test, which could calibrate the B transitions and horizon.
- Share of builds that pass first physical test and rate of test failures returning usable measurement data, which inform A misclassification and u1 transition probabilities.
- Coverage of test data and master-technician process knowledge captured in reusable pipelines, which could validate the codification u2 mechanism.
- Supplier lead times, compatible-part availability, and custom-component yield measured across builds, anchoring the bits-to-atoms friction assumed in B.

### Rival explanations

- Tighter design-build-test loops may come mainly from modular off-the-shelf hardware and supplier ecosystems rather than in-studio test pipelines or codified technician knowledge.
- Simulation may substitute for physical testing faster than the model allows, especially where physics models are mature and physical variance is small.
- Organizational integration (vendor management, procurement, cross-functional teams) rather than technical loop closure may be the true bottleneck.

### Policy reading

The model recommends investing in a physical test pipeline when the studio is decoupled from atoms, using calibrated simulation to amplify existing physical evidence when partial closure exists, and codifying process knowledge and supply capacity when the loop is tight; it also warns that over-simulating at maturity drifts away from non-uniform atoms. This breaks down if supplier ecosystems supply test data directly, if a regulatory or safety context demands physical evidence at every step, or if process knowledge resists codification because it is tacit and context-dependent.

### Revision conditions

- If empirical loop studies show simulation alone reliably closes physical feedback gaps, revise the B simulation-drift and physical-test-entry assumptions.
- If partial closure is observationally easy to identify in real test logs, reduce the A overlap between o0, o1, and o2.
- If supply-chain capacity is the dominant bottleneck across many hardware sectors, reweight or split u2 and revise the D prior.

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
- The model treats simulation, physical test pipelines, and process codification/supply capacity as three separable actions even though they overlap and reinforce one another in practice.
- It collapses heterogeneous bits-to-atoms frictions (procurement, non-uniform materials, qualitative customer preferences, long lead times) into three noisy observation classes, with partial closure deliberately confusable.
- Matrix entries and the 14-step horizon are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to manufacturing or test data.
- This v5.0.0 scholarship-enrichment pass strengthens calibrated simulation from partial closure and documents its rationale; all seeds 0-4 pass the recorded criteria, though belief entropy can rise on some seeds and the model remains illustrative.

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
