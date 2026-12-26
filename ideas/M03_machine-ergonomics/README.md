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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.326087, 0.543478, 0.130435)
\qquad \text{(M03.1)}
$$

**M03.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.6, 0.28, 0.12)
\qquad \text{(M03.2)}
$$

**M03.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-1.55, 0.25, 1.35)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.31, 0.41, 0.28)
\qquad \text{(M03.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Partial instrumentation and teaming” (index 1, C = +0.250); the prior is `D = (0.6000, 0.2800, 0.1200)` and the posterior after that observation is `q0 = (0.3261, 0.5435, 0.1304)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.408. Values are copied from [`evidence/worked_examples/M03.json`](../../evidence/worked_examples/M03.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Instrument for data collection** (selected) | (0.188, 0.500, 0.312) | (0.206, 0.364, 0.430) | +0.352 | +0.241 | +0.593 | 0.310 | 0.6043 | yes (max \|Δ\| = 2.99e-08) |
| u1 — Redesign for human-machine teaming | (0.278, 0.323, 0.399) | (0.268, 0.312, 0.419) | +0.228 | +0.304 | +0.532 | 0.410 | 0.3006 | yes (max \|Δ\| = 5.88e-08) |
| u2 — Encode production logic | (0.308, 0.323, 0.369) | (0.291, 0.308, 0.401) | +0.168 | +0.316 | +0.484 | 0.280 | 0.0951 | yes (max \|Δ\| = 2.43e-08) |

Highest policy probability at t = 0: u0 — Instrument for data collection, `q(π=u0) = 0.6043`, with EU = +0.352, IG = +0.241, and neg-EFE = +0.593 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Instrument for data collection (matches highest-probability action: yes). Max |Δneg-EFE| = 5.88e-08; max |Δq(π)| = 2.23e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Instrument for data collection”) and observation `o0` (“Human-centric friction”), the predicted next state is `p1 = (0.1883, 0.4996, 0.3122)`, the unnormalized update is `(0.1506, 0.0400, 0.0156)`, and the posterior is `q1 = (0.7305, 0.1938, 0.0757)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7305, 0.1938, 0.0757)`, with maximum absolute error 4.35e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

Machine-ergonomic readiness is a latent condition, not a clean dashboard reading: s1 (instrumented teaming) emits readiness o2 0.42 while s2 still emits partial-teaming o1 0.28, so local readiness pockets look like full cellular capability and sensor coverage can be high while process knowledge stays tacit. The operations lead must update s0/s1/s2 from noisy plant readouts and action effects.

### Epistemic value

Instrumentation, teaming redesign, and process encoding produce different spreads across legacy, partial, and cellular states, so their outcomes carry state information about where the plant actually stands. Sensor placement optimized for RL/simulation from partial teaming is both informative and capable of tightening closure, while disruptive re-instrumentation at maturity tests whether ready cells still hold. Exact IG, EU, neg-EFE, and t=0/t=1 worked values are generated from the committed matrices in evidence/worked_examples/M03.json and evidence, not hard-coded here.

### Pragmatic value

C = (-1.55, 0.25, 1.35) strongly rewards machine-ergonomic readiness over partial instrumentation and human-centric friction. The transition design makes instrumentation the expected-utility leader from pure s0, teaming redesign from s1, and encoded production logic from s2, while disruption risk keeps redesign and re-instrumentation from being blindly repeated at maturity; exact decompositions are in evidence/worked_examples/M03.json and evidence.

### Policy reading

The design intends instrumentation to make a legacy plant legible and, once sensor placement is optimized for RL/simulation, to deepen partial teaming toward cellular readiness; teaming redesign converts instrumentation into cells while disrupting working cells at maturity, and encoded production logic holds readiness once cells exist. The default seed-0 rollout exercises all three levers, and all five seeds 0-4 pass the recorded criteria with single-action share at or below 0.625; exact traces and metrics are generated in evidence, not hand-coded here.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 16 steps |
| Action counts (seed 0) | u0 Instrument for data collection = 5; u1 Redesign for human-machine teaming = 4; u2 Encode production logic = 7 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.976 |
| Max single-action share | 0.438 |
| Preference gain | +0.826 |
| Mean chosen expected utility (EU) | 0.461 |
| Mean chosen information gain (IG) | 0.196 |
| Mean chosen neg-EFE | 0.657 |
| Policy entropy (normalized mean) | 0.771 |
| Belief entropy, initial → final | 0.876 → 0.599 (reduction +0.277) |
| EFE recomputation max abs error | 2.00e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.438 ≤ 0.8); preference-gain check met (PG +0.826 > 0); EFE-consistency check met (max |Δneg-EFE| 2.00e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +1.319 | +0.826 |
| Mean chosen EU (raw nats) | 1.135 | 0.461 |
| Mean chosen IG | 0.181 | 0.196 |

Per-model analysis: [`evidence/active_inference/M03.json`](../../evidence/active_inference/M03.json). Recomputed from `evidence/models/M03/extracted.json`, `evidence/models/M03/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.756–0.976 (mean 0.905); preference gain +0.689–+1.414 (mean +0.979); max action share 0.438–0.625 (mean 0.500).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 5 / 4 / 7 | 3 | 0.976 | +0.826 | 0.438 | met |
| 1 | 3 / 8 / 5 | 3 | 0.932 | +0.914 | 0.500 | met |
| 2 | 2 / 6 / 8 | 3 | 0.887 | +1.051 | 0.500 | met |
| 3 | 4 / 7 / 5 | 3 | 0.976 | +0.689 | 0.438 | met |
| 4 | 1 / 5 / 10 | 3 | 0.756 | +1.414 | 0.625 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Instrument for data collection | u1 — Redesign for human-machine teaming | u2 — Encode production logic |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 178 (77.1%) | 42 (18.2%) | 11 (4.8%) |
| Best-IG grid points | 7 | 108 | 116 |
| Observed seed-0 action counts | 5 | 4 | 7 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.597); grid-optimal actions: u0 (Instrument for data collection), u1 (Redesign for human-machine teaming), u2 (Encode production logic); observed seed-0 actions: u0 (Instrument for data collection), u1 (Redesign for human-machine teaming), u2 (Encode production logic); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.293 | 0.285 | -0.008 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.697 | 0.693 | -0.003 |
| Preference range `max C - min C` (raw nats) | 4.500 | 2.900 | -1.600 |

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
- **Preference (`C`):** C = (-1.55, 0.25, 1.35) ranks o2 (machine-ergonomic readiness) above o1 (partial instrumentation and teaming) above o0 (human-centric friction), so pragmatic value rewards a plant that machines can actually work in, not merely one that is wired.
- **Dynamics (`B`):** B makes instrumentation u0 the first lever out of legacy s0 (s1 0.48, s0 0.42, s2 0.10); from s1 sensor coverage optimized for RL and simulation tightens partial teaming toward readiness (s2 0.38, s1 0.54, s0 0.08) after the v5 refinement; at s2 reworking sensors disturbs working cells more (s2 0.56, s1 0.38, s0 0.06). Teaming redesign u1 is premature from s0 (s0 0.68), converts s1 into cellular teaming (s2 0.58, s1 0.34), and disrupts s2 (s1 0.46, s2 0.44). Encoding production logic u2 is premature from s0 (s0 0.82), embeds captured knowledge from s1 (s2 0.52, s1 0.42), and holds readiness at s2 with more slippage to partial teaming (s2 0.56, s1 0.38, s0 0.06).
- **Prior (`D`):** D = (0.60, 0.28, 0.12) starts mostly human-ergonomic legacy because plants and tools were designed around operators, while leaving meaningful mass on instrumentation/teaming already underway.
- **Key tradeoff:** Instrumenting for data now versus redesigning cells into human-machine teams and encoding production logic once instrumentation exists; sensor placement optimized for RL/simulation can tighten partial teaming, while redesign and re-instrumentation at maturity disturb working cells and automation comes last.
- **Horizon:** 16 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Human-ergonomic legacy plant | Layouts, tools, and sensor coverage are built around human operators, process knowledge is tacit, and little production data is machine-readable. |
| 1 | Instrumented human-machine teaming plant | Sensors, cameras, and cellular modules make some production data machine-readable and renewed workflows mix technicians with machines; local readiness leaks toward o2 (0.42). |
| 2 | Machine-ergonomic cellular plant | Production logic is embodied in composable, extensible cells with data pipelines ready for RL, model training, and fleet management; readiness is uneven so o1 still appears (0.28). |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Human-centric friction | Process knowledge stays tacit, sensor coverage is poor, and layouts assume human ergonomics; strongly specific to legacy s0 (0.80). |
| 1 | Partial instrumentation and teaming | Data collection and teaming are improving productivity and safety; s1 emits it 0.50 and s2 still emits it 0.28 where cells are only partly composable. |
| 2 | Machine-ergonomic readiness | Cellular, composable cells and RL-ready sensor placement; most specific to s2 (0.67) but s1 already emits o2 0.42 when instrumented cells look ready locally. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Instrument for data collection | Overhaul sensor and camera placement for RL and simulation while protecting IP; entry lever from legacy s0, tightens partial teaming toward readiness from s1 (s2 0.38) when sensor coverage is optimized, and reworks sensors at s2 with disruption risk (s2 0.56, s1 0.38). |
| 1 | Redesign for human-machine teaming | Reconfigure layouts and tools into cellular, composable cells empowering technicians; premature from legacy s0, converts instrumented s1 into cellular readiness (s2 0.58), and disrupts working cells at s2 (s1 0.46). |
| 2 | Encode production logic | Embody process knowledge into the factory and build training/fleet infrastructure; premature without captured knowledge at s0, embeds captured knowledge from s1 (s2 0.52), and holds readiness at s2 with slippage (s2 0.56, s1 0.38). |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Will Bitsky's machine-ergonomics thesis: after software was retrofitted for agents in 2026, factories, tools, and hardware must be retrofitted for intelligent machines through sensor/camera data collection for RL and simulation, human-machine teaming, cellular and composable layouts, embodied process knowledge, and production logic encoded into the factory; automation comes last, and v1 factories mix craftsmanship and brute force. It models a factory operations lead choosing instrumentation, teaming redesign, or production-logic encoding; it abstracts away specific cell layouts, robot embodiments, labor relations, IP-security regimes, and capital constraints.

### Modeling choices

- The decision maker is a factory operations lead choosing one of three retrofit levers, matching the essay's prescription for plants, tools, and hardware to be redesigned around machine ergonomics.
- States are legacy human-ergonomic plant, instrumented human-machine teaming plant, and machine-ergonomic cellular plant, compressing the essay's sequencing from data collection to teaming to embodied production logic.
- Observations are human-centric friction, partial instrumentation/teaming, and machine-ergonomic readiness, chosen because local readiness pockets and tacit process knowledge make plant state hard to read directly.
- Actions are instrument for data collection, redesign for human-machine teaming, and encode production logic, mirroring the essay's three retrofit levers while noting automation comes last.
- Preference C rewards machine-ergonomic readiness over partial teaming and friction; D starts mostly legacy; E tilts toward teaming redesign because human-machine teaming is the visible story.

### Parameter rationale

- A sets s1 to emit o2 0.42 and o1 0.50 with o0 0.08 while s2 emits o1 0.28 and o2 0.67, encoding local readiness pockets that make s1 and s2 confusable; these are authored illustrative priors, never fitted probabilities.
- B makes instrumentation from s0 create legibility (s1 0.48), and from s1 sensor coverage optimized for RL/simulation tighten toward readiness (s2 0.38, s1 0.54) while re-instrumenting s2 disturbs working cells (s2 0.56, s1 0.38); all values are hand-authored illustrative priors.
- Teaming redesign u1 converts s1 into cellular readiness (s2 0.58) but disturbs s2 (s1 0.46), and encoding u2 holds readiness with slippage (s2 0.56, s1 0.38); C=(-1.55,0.25,1.35), D=(0.60,0.28,0.12), E=(0.31,0.41,0.28), and horizon 16 are authored illustrative priors.
- The 3x3x3 lens captures the essay's order-of-operations problem and disruption risk at maturity; it is not a factory throughput or labor-productivity estimate.

### Empirical anchors

- Share of production steps with machine-readable sensor/camera coverage and process data usable for RL or simulation, calibrating the instrumentation transition.
- Module reuse and reconfiguration time for cellular production cells, anchoring the teaming/cellular-readiness mechanism in B.
- Technician productivity, safety incident rates, and human-machine handoff measures, testing the essay's claim that teaming raises productivity and safety.
- Time and cost to onboard a robot policy or fleet-management workflow, measuring readiness and maturity transitions.

### Rival explanations

- Robot capability improvements may let plants automate without full machine-ergonomic retrofit, making the data-collection and teaming sequencing less binding.
- Human-centric lean manufacturing may remain more flexible than cellular composable cells for high-mix low-volume production, reversing the preference ordering.
- Worker resistance and IP-protection choices around cameras may slow instrumentation more than the model's transition probabilities imply.

### Policy reading

The model implies a staged retrofit: instrument a legacy plant to create legible process data, redesign cells and technician workflows for human-machine teaming once instrumentation exists, and encode production logic to hold cellular readiness at maturity; it cautions against teaming redesign while still legacy and against disruptive re-instrumentation or redesign at a working cellular plant. This breaks down when robots arrive faster than predicted, when IP or privacy rules restrict sensor placement, or when tacit knowledge cannot be embodied without losing flexibility.

### Revision conditions

- If factories retrofit sensors and cellular layouts simultaneously rather than sequentially, collapse or restructure the s1 intermediate state and revise B.
- If data collection for RL receives little use because robot policies are trained elsewhere, reduce the epistemic/pragmatic value of u0 and revise the prior.
- If disruption at mature cells proves smaller than modeled, raise the B self-loop for redesign/instrumentation at s2.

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
- It collapses overlapping retrofit levers (sensor placement, cellular layout, human-machine teaming, process encoding, and fleet management) into three actions and three hidden states.
- The readiness ladder is coarse, whereas the essay stresses that automation comes last and that v1 factories mix craftsmanship and brute force; s2 represents machine-ergonomic readiness, not full autonomy.
- Matrix entries and the 16-step horizon are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to factory or labor data.
- This v5.0.0 scholarship-enrichment pass strengthens RL/simulation sensor instrumentation from partial teaming and documents its disturbance risk at maturity; all five seeds 0-4 pass the recorded criteria, though belief entropy can remain high on some seeds.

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
