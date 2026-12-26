<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M04 — The next killer model use case is physical design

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
| Code | `M04` |
| Number | 4 |
| GNN model name | Physical Design Verification Loop |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Intelligence Gets Physical |
| Title | The next killer model use case is physical design |
| Contributors | Shangda Xu |
| Contributor team | Growth |
| Source heading | Shangda Xu, Growth: The next killer model use case is physical design |
| Source | [source anchor](https://www.a16z.news/i/229501557/shangda-xu-growth-the-next-killer-model-use-case-is-physical-design) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 4 (M04) — Physical Design Verification Loop: six-panel evidence figure](../../manuscript/figures/models/M04.png)

**Model 4 (M04) — Physical Design Verification Loop.** Six-panel evidence figure for the Big Idea “The next killer model use case is physical design” (Shangda Xu; Intelligence Gets Physical), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M04/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Unverified design; s1 = Digitally verified design; s2 = Physically validated prototype; o0 = Verification failures; o1 = Digital checks pass; o2 = Physical test confirms; u0 = Run AI edit-and-check CAD loop; u1 = Run simulation and world model; u2 = Build, measure, and test. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M04.png) · [vector PDF](../../manuscript/figures/models_pdf/M04.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M04/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M04/simulation.json`. Numbers (M04.1)–(M04.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M04

These equations instantiate the shared family definitions for **M04: Physical Design Verification Loop** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Unverified design`; `s_1 = Digitally verified design`; `s_2 = Physically validated prototype`; `o_0 = Verification failures`; `o_1 = Digital checks pass`; `o_2 = Physical test confirms`; `u_0 = Run AI edit-and-check CAD loop`; `u_1 = Run simulation and world model`; `u_2 = Build, measure, and test`

**M04.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Run AI edit-and-check CAD loop`, `Run simulation and world model`, and `Build, measure, and test`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.73523, 0.230635, 0.0341357)
\qquad \text{(M04.1)}
$$

**M04.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.56, 0.31, 0.13)
\qquad \text{(M04.2)}
$$

**M04.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-1.25, 0.05, 1.55)
\qquad \text{(M04.3)}
$$

**M04.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M04.4)}
$$

**M04.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.44, 0.3, 0.26)
\qquad \text{(M04.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Verification failures” (index 0, C = -1.250); the prior is `D = (0.5600, 0.3100, 0.1300)` and the posterior after that observation is `q0 = (0.7352, 0.2306, 0.0341)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.286. Values are copied from [`evidence/worked_examples/M04.json`](../../evidence/worked_examples/M04.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Run AI edit-and-check CAD loop** (selected) | (0.256, 0.630, 0.113) | (0.382, 0.429, 0.189) | -0.162 | +0.084 | -0.079 | 0.440 | 0.4724 | yes (max \|Δ\| = 5.34e-07) |
| u1 — Run simulation and world model | (0.520, 0.311, 0.168) | (0.438, 0.369, 0.192) | -0.231 | +0.124 | -0.107 | 0.300 | 0.2055 | yes (max \|Δ\| = 2.71e-07) |
| u2 — Build, measure, and test | (0.566, 0.224, 0.210) | (0.441, 0.352, 0.207) | -0.212 | +0.142 | -0.070 | 0.260 | 0.3220 | yes (max \|Δ\| = 2.63e-07) |

Highest policy probability at t = 0: u0 — Run AI edit-and-check CAD loop, `q(π=u0) = 0.4724`, with EU = -0.162, IG = +0.084, and neg-EFE = -0.079 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Run AI edit-and-check CAD loop (matches highest-probability action: yes). Max |Δneg-EFE| = 9.43e-08; max |Δq(π)| = 5.34e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Run AI edit-and-check CAD loop”) and observation `o0` (“Verification failures”), the predicted next state is `p1 = (0.2563, 0.6304, 0.1133)`, the unnormalized update is `(0.1538, 0.2143, 0.0136)`, and the posterior is `q1 = (0.4028, 0.5615, 0.0356)`. PyMDP's committed `simulation.beliefs[1]` is `(0.4028, 0.5615, 0.0356)`, with maximum absolute error 2.03e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

Verification status is hidden: spelled-out CAD checks pass unverified designs 0.32 of the time through rule gaps, non-determinism and noisy checks make digitally verified s1 emit failures 0.34 of the time, and physical tests are noisy. Belief over unverified, digitally verified, and physically validated states must be updated from failures, digital passes, and physical confirmations.

### Epistemic value

Build-measure-test outcomes are noisy but can separate unverified, digitally verified, and physically validated designs, while simulation from partial verification tests physical-risk hypotheses and CAD checks test rule hypotheses. Exact IG, EU, neg-EFE, and t=0/t=1 worked values are generated from the committed matrices in evidence/worked_examples/M04.json and evidence, not hard-coded here.

### Pragmatic value

C = (-1.25, 0.05, 1.55) makes physical confirmation the dominant valuable observation, digital passes only slight positive value (0.05), and failures costly. The rotated transition design makes CAD edit-check the expected-utility leader from pure s0, build-measure-test from digitally verified s1, and calibrated simulation from physically validated s2; exact decompositions are generated in evidence/worked_examples/M04.json and evidence.

### Policy reading

Intended loop behavior is CAD edit-check from unverified s0, build-measure-test from digitally verified s1, and simulation at the validated frontier s2, with switching driven by inferred verification stage rather than a fixed cycle. All three levers are exercised on the default seed-0 rollout and all five seeds 0-4 pass the recorded criteria; each lever carries a named failure mode at the wrong stage. Noisy physical readouts can keep posterior entropy high, so entropy reduction is not claimed; exact traces and metrics are generated in evidence, not hand-coded here.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 14 steps |
| Action counts (seed 0) | u0 Run AI edit-and-check CAD loop = 1; u1 Run simulation and world model = 4; u2 Build, measure, and test = 9 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.756 |
| Max single-action share | 0.643 |
| Preference gain | +0.207 |
| Mean chosen expected utility (EU) | 0.146 |
| Mean chosen information gain (IG) | 0.150 |
| Mean chosen neg-EFE | 0.296 |
| Policy entropy (normalized mean) | 0.697 |
| Belief entropy, initial → final | 0.619 → 0.725 (reduction -0.107) |
| EFE recomputation max abs error | 1.61e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.643 ≤ 0.8); preference-gain check met (PG +0.207 > 0); EFE-consistency check met (max |Δneg-EFE| 1.61e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.643 (met) |
| Normalized action entropy | 0.000 | 0.756 |
| Preference gain (raw nats) | +0.955 | +0.207 |
| Mean chosen EU (raw nats) | 1.135 | 0.146 |
| Mean chosen IG | 0.221 | 0.150 |

Per-model analysis: [`evidence/active_inference/M04.json`](../../evidence/active_inference/M04.json). Recomputed from `evidence/models/M04/extracted.json`, `evidence/models/M04/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.600); normalized action entropy 0.593–0.797 (mean 0.705); preference gain +0.207–+1.100 (mean +0.596); max action share 0.571–0.643 (mean 0.614).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 1 / 4 / 9 | 3 | 0.756 | +0.207 | 0.643 | met |
| 1 | 0 / 5 / 9 | 2 | 0.593 | +0.593 | 0.643 | met |
| 2 | 1 / 5 / 8 | 3 | 0.797 | +0.593 | 0.571 | met |
| 3 | 1 / 4 / 9 | 3 | 0.756 | +0.486 | 0.643 | met |
| 4 | 0 / 8 / 6 | 2 | 0.622 | +1.100 | 0.571 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Run AI edit-and-check CAD loop | u1 — Run simulation and world model | u2 — Build, measure, and test |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 29 (12.6%) | 93 (40.3%) | 109 (47.2%) |
| Best-IG grid points | 0 | 34 | 197 |
| Observed seed-0 action counts | 1 | 4 | 9 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.893); grid-optimal actions: u0 (Run AI edit-and-check CAD loop), u1 (Run simulation and world model), u2 (Build, measure, and test); observed seed-0 actions: u0 (Run AI edit-and-check CAD loop), u1 (Run simulation and world model), u2 (Build, measure, and test); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.217 | 0.074 | -0.143 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.758 | 0.499 | -0.259 |
| Preference range `max C - min C` (raw nats) | 4.400 | 2.800 | -1.600 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

In 2027, electrical and mechanical engineering will get the fast edit-check-retry loop that made coding LLMs' first killer use case, limited by the slower, costlier, and less deterministic physical world.

### Request or prediction

Xu predicts AI-assisted physical design loops will let engineers explore far more design options by editing designs, running spelled-out CAD and electrical checks in seconds, and retrying, with better simulation catching problems before costly builds.

### Source excerpt

> AI can edit a design, run those checks, and try again, letting engineers explore options they’d never have had time to consider.

Source: [Shangda Xu, Growth: The next killer model use case is physical design](https://www.a16z.news/i/229501557/shangda-xu-growth-the-next-killer-model-use-case-is-physical-design) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Coding had abundant training code and could test and retry in seconds, enabling a fast LLM improvement loop.
2. CAD and chip layouts are verifiable when design rules are spelled out, such as alignment, collision, and fixed dimensions.
3. AI can edit a design, run those checks, and try again, letting engineers explore options they would never have had time to consider.
4. The physical world is less deterministic and closer-to-product verification requires slow, costly build-measure-test loops with human expertise.
5. Better simulation and world models catch problems such as an overheating board before building, lowering the cost of reaching a working prototype and making small-batch products viable.

### Bottleneck

The physical world is less deterministic than software—the same file on the same machine can produce slightly different parts—and verification grows slower, costlier, and more expert-dependent closer to a finished product.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Physical-design engineer or AI design agent choosing which verification step to take next in the edit-check-test loop for an electrical or mechanical design.
- **Preference (`C`):** C = (-1.25, 0.05, 1.55) ranks o2 (physical test confirms) above o1 (digital checks pass) above o0 (verification failures); in v5 the gap between physical confirmation and digital passes is widened because real build-measure-test is slower, costlier, and more expert-dependent closer to product.
- **Dynamics (`B`):** B encodes a rotated non-monotone verification loop. The CAD loop u0 resolves rule failures from s0 (s1 0.62, s0 0.30, s2 0.08), reshapes checks from s1 (s2 0.18, s1 0.68), and churns validated designs at s2 (s2 0.38, s1 0.52). Simulation u1 is premature from s0 (s0 0.68), catches risks from s1 (s2 0.38, s1 0.54), and preserves s2 (s2 0.64, s1 0.30, s0 0.06). Build-measure-test u2 fails expensively from s0 (s0 0.74), converts s1 into physical validation (s2 0.58, s1 0.34), and risks regression at s2 (s2 0.52, s1 0.38).
- **Prior (`D`):** D = (0.56, 0.31, 0.13) starts mostly unverified before the loop has run, with meaningful mass on digitally verified designs and a small chance a prototype is already validated.
- **Key tradeoff:** Spending fast, cheap AI edit-and-check and simulation cycles to filter defects and avoid wasteful builds versus committing to slow, costly, non-deterministic build-measure-test loops that alone produce physical validation; the v5 preference raises the stakes of physical validation relative to digital rule passes.
- **Horizon:** 14 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unverified design | Design has unresolved rule violations, collisions, timing, or thermal risks and would likely fail if built; rule gaps let it still pass digital checks (o1 0.32). |
| 1 | Digitally verified design | Spelled-out CAD and electrical rules and simulation checks pass, but physical uncertainty remains and noisy checks or non-determinism can still emit failures (o0 0.34). |
| 2 | Physically validated prototype | Real-world build, measurement, and test confirm a working prototype robust to non-determinism and provide a calibrated physical baseline for further iteration. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Verification failures | Rule checks or simulations flag defects; most likely at s0 (0.60) but still possible at s1 (0.34) from non-determinism and noisy checks, and at s2 (0.12). |
| 1 | Digital checks pass | Design satisfies spelled-out CAD/electrical rules; common at s1 (0.50) but also emitted by unverified s0 through rule gaps (0.32) and by s2 (0.28). |
| 2 | Physical test confirms | Real-world build and measurement confirm the prototype works; strongly specific to s2 (0.60) with small s1 early-success leakage (0.16). |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Run AI edit-and-check CAD loop | Have AI edit the design and rerun spelled-out geometric or electrical rule checks in seconds; resolves rule failures from s0 (s1 0.62), reshapes checks from s1 (s1 0.68), and adds churn at the validated frontier s2 (s1 0.52). |
| 1 | Run simulation and world model | Predict physical behavior and catch problems like an overheating board before building; premature before rules are clean (s0 0.68), catches risks from s1 without physical validation (s2 0.38), and preserves the validated frontier at s2 (s2 0.64). |
| 2 | Build, measure, and test | Commit to the slow, costly physical loop with real parts and human expertise; failure-prone from s0 (s0 0.74), converts digital verification from s1 into physical validation (s2 0.58), and risks regression from non-determinism at s2 (s2 0.52, s1 0.38). |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Shangda Xu's argument that physical design is the next coding-like AI use case: CAD and chip-layout checks are verifiable when rules are spelled out (alignment, collision, fixed dimensions), so AI can edit-check-retry in seconds and explore more designs, while physical verification is slower, costlier, less deterministic (the same file can yield slightly different parts), and more dependent on human expertise closer to product; better simulation and world models catch problems like overheating before builds and cheaper prototypes can make small-batch products viable. It models an engineer or AI design agent choosing CAD loop, simulation, or build-measure-test; it abstracts away specific EDA/MCAD tools, rule complexity, prototyping costs, and certification regimes.

### Modeling choices

- The decision maker is a physical-design engineer or AI design agent choosing the next verification step, mirroring the essay's edit-check-test loop for electrical and mechanical design.
- States are unverified, digitally verified, and physically validated design, compressing the essay's progression from rule-checked bits to non-deterministic atoms.
- Observations are verification failures, digital checks pass, and physical test confirms, with deliberate false positives from rule gaps and noisy physical non-determinism.
- Actions are AI edit-and-check CAD loop, simulation/world models, and build-measure-test, matching the three levers the essay contrasts across software-like and physical verification.
- C ranks physical confirmation well above digital passes above failures, raising the stakes of physical validation because real tests are slower, costlier, and more expert-dependent near product.

### Parameter rationale

- A lets unverified s0 emit digital passes o1 0.32 and digitally verified s1 emit failures o0 0.34 to represent rule gaps and physical non-determinism; s2 emits o2 0.60 with o1 0.28 and o0 0.12; all are authored illustrative priors, not measured error rates.
- B is a rotated loop: CAD edit-check fixes s0 rules (s1 0.62), build-measure-test converts s1 to s2 (0.58) but risks regression at s2 (0.52), and calibrated simulation holds s2 (0.64); these qualitative mechanisms are hand-set illustrative values, never fitted numbers.
- C=(-1.25,0.05,1.55), D=(0.56,0.31,0.13), E=(0.44,0.30,0.26), and horizon 14 are authored priors reflecting higher value and stakes for physical validation, mostly unverified starts, and an AI-CAD habit.
- The 3x3x3 lens clarifies when fast digital checks substitute for or delay costly physical tests, but it cannot estimate design-cycle cost or prototype success in a specific engineering domain.

### Empirical anchors

- Time and cost per CAD edit-check cycle versus simulation and physical build-test cycles, anchoring the B transition effort assumptions.
- Defect escape rate from spelled-out rule checks and simulation to physical builds, calibrating the false-positive A entries.
- Variation in dimensions or performance across repeated builds from the same design file, anchoring physical non-determinism and s2 regression risk.
- Number of design options explored per engineer-hour and cost to reach a working prototype, testing whether faster digital loops expand exploration as the essay predicts.

### Rival explanations

- Physical verification may remain dominated by certification and test standards that cannot be compressed by AI edit-check loops, making simulation and builds strictly sequential rather than substitutable.
- Digital checks may become so comprehensive that physical prototypes are rarely needed except for final qualification, weakening the distinctive value of physical validation.
- Human expertise and tacit test know-how rather than simulation quality may be the main bottleneck, which the three-action model only reflects through noisy outcomes.

### Policy reading

The policy implies using the fast CAD edit-check loop on unverified designs, committing to build-measure-test when digital verification is credible, and relying on calibrated simulation to preserve a physically validated frontier; it cautions that over-editing validated designs causes churn and repeated builds can regress under non-determinism. The implication breaks down when rule sets are incomplete, when physical tests are destructive or safety-critical, or when simulation fidelity is too low to preserve a validated frontier.

### Revision conditions

- If field data show digital rule checks catch nearly all defects before build, reduce the A false-pass rate and the marginal value of physical builds.
- If repeated builds at the validated frontier are more deterministic than assumed, raise the s2 build success and lower simulation hold advantages.
- If simulation models improve enough to substitute for build-test cycles, shift the B simulation transitions and the C valuation of physical confirmation.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `cad_rule_check_result` | `evidence` | Results of spelled-out electrical and mechanical CAD checks such as timing, alignment, collision, and dimension rules. |
| `simulation_prediction_signal` | `information` | Predictions from simulation or world models about physical behavior such as thermal risk before a prototype is built. |
| `physical_test_measurement` | `evidence` | Measurements returned from real-world build and test of a physical prototype. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `design_iteration_action` | `option` | Chosen next loop action (AI edit-and-check, simulation, or physical build/test) that prototype and manufacturing models can treat as an observation. |
| `design_verification_stage` | `state` | Inferred verification stage of the design passed to downstream tooling and prototype-economics models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** AI edit-check and simulation loops explore many more design options at low cost, catch defects before fabrication, and reduce physical build-test cycles needed to reach a working prototype so small-batch products become viable.
- **Failure signal:** Physical non-determinism and verification gaps hide defects until expensive real-world builds, so physical loops stay slow and costly and prototype economics do not improve.
- **Observable metrics:**
  - time from design edit to verified rule check
  - number of physical build-test cycles per working prototype
  - cost to reach a working prototype
  - defect escape rate from digital checks and simulation to physical build
  - number of design options explored per engineer-hour

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical design-productivity model or a forecast for any engineering domain.
- It collapses electrical and mechanical design, CAD rule checks, simulation, and physical testing into three actions and three observation classes.
- Physical non-determinism and expensive human expertise appear only as noisy observation and transition probabilities, not as explicit physical-process models.
- Matrix entries and the 14-step horizon are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to engineering workflow data.
- This v5.0.0 scholarship-enrichment pass widens the preference gap between physical validation and digital checks; all five seeds 0-4 pass the recorded criteria, though noisy readouts can raise posterior entropy and seed-0 preference gain remains modest.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M04/extracted.json`](../../evidence/models/M04/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M04/simulation.json`](../../evidence/models/M04/simulation.json)
- Model evidence summary: [`evidence/models/M04/summary.json`](../../evidence/models/M04/summary.json)
- Active-inference analysis: [`evidence/active_inference/M04.json`](../../evidence/active_inference/M04.json)
- Worked two-step example: [`evidence/worked_examples/M04.json`](../../evidence/worked_examples/M04.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
