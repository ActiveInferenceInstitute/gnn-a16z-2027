<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M05 — Bits are the wedge, atoms are the prize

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
| Code | `M05` |
| Number | 5 |
| GNN model name | Bits-to-Atoms Crossing |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Intelligence Gets Physical |
| Title | Bits are the wedge, atoms are the prize |
| Contributors | Troy Kirwin |
| Contributor team | Speedrun |
| Source heading | Troy Kirwin, Speedrun: Bits are the wedge, atoms are the prize |
| Source | [source anchor](https://www.a16z.news/i/229501557/troy-kirwin-speedrun-bits-are-the-wedge-atoms-are-the-prize) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 5 (M05) — Bits-to-Atoms Crossing: six-panel evidence figure](../../manuscript/figures/models/M05.png)

**Model 5 (M05) — Bits-to-Atoms Crossing.** Six-panel evidence figure for the Big Idea “Bits are the wedge, atoms are the prize” (Troy Kirwin; Intelligence Gets Physical), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M05/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Bits-only wedge; s1 = Assisted atoms deployment; s2 = Owned autonomous operations; o0 = Bits-only traction; o1 = Partial-autonomy atoms; o2 = Autonomous physical work; u0 = Deepen the bits operating system; u1 = Deploy glasses and teleoperation; u2 = Deploy autonomous machine fleet. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M05.png) · [vector PDF](../../manuscript/figures/models_pdf/M05.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M05/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M05/simulation.json`. Numbers (M05.1)–(M05.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M05

These equations instantiate the shared family definitions for **M05: Bits-to-Atoms Crossing** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Bits-only wedge`; `s_1 = Assisted atoms deployment`; `s_2 = Owned autonomous operations`; `o_0 = Bits-only traction`; `o_1 = Partial-autonomy atoms`; `o_2 = Autonomous physical work`; `u_0 = Deepen the bits operating system`; `u_1 = Deploy glasses and teleoperation`; `u_2 = Deploy autonomous machine fleet`

**M05.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Deepen the bits operating system`, `Deploy glasses and teleoperation`, and `Deploy autonomous machine fleet`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.891403, 0.100383, 0.00821318)
\qquad \text{(M05.1)}
$$

**M05.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.66, 0.25, 0.09)
\qquad \text{(M05.2)}
$$

**M05.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-1.1, 0.15, 1.25)
\qquad \text{(M05.3)}
$$

**M05.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M05.4)}
$$

**M05.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.48, 0.3, 0.22)
\qquad \text{(M05.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Bits-only traction” (index 0, C = -1.100); the prior is `D = (0.6600, 0.2500, 0.0900)` and the posterior after that observation is `q0 = (0.8914, 0.1004, 0.0082)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.349. Values are copied from [`evidence/worked_examples/M05.json`](../../evidence/worked_examples/M05.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Deepen the bits operating system | (0.728, 0.209, 0.064) | (0.587, 0.270, 0.143) | -0.427 | +0.162 | -0.265 | 0.480 | 0.0014 | yes (max \|Δ\| = 1.57e-08) |
| **u1 — Deploy glasses and teleoperation** (selected) | (0.312, 0.562, 0.126) | (0.361, 0.366, 0.274) | 0.000 | +0.177 | +0.177 | 0.300 | 0.9950 | yes (max \|Δ\| = 2.68e-08) |
| u2 — Deploy autonomous machine fleet | (0.684, 0.195, 0.121) | (0.555, 0.273, 0.172) | -0.355 | +0.201 | -0.154 | 0.220 | 0.0037 | yes (max \|Δ\| = 7.13e-08) |

Highest policy probability at t = 0: u1 — Deploy glasses and teleoperation, `q(π=u1) = 0.9950`, with EU = 0.000, IG = +0.177, and neg-EFE = +0.177 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Deploy glasses and teleoperation (matches highest-probability action: yes). Max |Δneg-EFE| = 7.13e-08; max |Δq(π)| = 2.52e-09 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Deploy glasses and teleoperation”) and observation `o0` (“Bits-only traction”), the predicted next state is `p1 = (0.3116, 0.5623, 0.1261)`, the unnormalized update is `(0.2306, 0.1237, 0.0063)`, and the posterior is `q1 = (0.6395, 0.3431, 0.0175)`. PyMDP's committed `simulation.beliefs[1]` is `(0.6395, 0.3431, 0.0175)`, with maximum absolute error 5.97e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The founder cannot directly see whether the vertical has crossed into atoms: glasses and teleoperation footage still shows humans doing physical work, assisted s1 leaks to bits-only o0 (0.22) and to apparent autonomous o2 (0.32), and owned s2 still emits partial-autonomy o1 (0.33) for edge cases. Belief over bits-only, assisted, and autonomous stages must be inferred from noisy traction and deployment readouts.

### Epistemic value

Glasses/teleoperation transitions from bits-only spread outcomes across stages and reveal whether physical deployment is actually starting; accumulated footage makes the same action a stronger converter from assisted deployment to owned operations, while bits-OS work from autonomy tests orchestration dependence. Exact IG, EU, neg-EFE, and t=0/t=1 worked values are generated from the committed matrices in evidence/worked_examples/M05.json and evidence, not hard-coded here.

### Pragmatic value

C = (-1.10, 0.15, 1.25) ranks autonomous physical work above partial-autonomy atoms above bits-only traction. The rotated design makes glasses/teleoperation the expected-utility leader from pure s0, the autonomous fleet from assisted s1, and bits-OS orchestration from owned s2, with footage making teleoperation a stronger bridge from s1 after the v5 refinement; exact decompositions are generated in evidence/worked_examples/M05.json and evidence.

### Policy reading

The design is a crossing sequence with a late orchestration role: glasses and teleoperation cross out of bits-only, their accumulated weekly footage strengthens conversion from assisted deployment to owned operations, the autonomous fleet converts assisted deployment into owned operations, and bits-OS work is reserved as the orchestration layer that sustains autonomy while remaining a lock-in if chosen too early. The default seed-0 rollout exercises all three levers, and all five seeds 0-4 pass the recorded criteria; exact traces and metrics are generated in evidence, not hand-coded here.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 18 steps |
| Action counts (seed 0) | u0 Deepen the bits operating system = 9; u1 Deploy glasses and teleoperation = 5; u2 Deploy autonomous machine fleet = 4 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.944 |
| Max single-action share | 0.500 |
| Preference gain | +0.763 |
| Mean chosen expected utility (EU) | 0.406 |
| Mean chosen information gain (IG) | 0.145 |
| Mean chosen neg-EFE | 0.552 |
| Policy entropy (normalized mean) | 0.762 |
| Belief entropy, initial → final | 0.339 → 0.721 (reduction -0.382) |
| EFE recomputation max abs error | 1.48e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +0.763 > 0); EFE-consistency check met (max |Δneg-EFE| 1.48e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.944 (not met) | 0.500 (met) |
| Normalized action entropy | 0.195 | 0.944 |
| Preference gain (raw nats) | +1.639 | +0.763 |
| Mean chosen EU (raw nats) | 1.323 | 0.406 |
| Mean chosen IG | 0.142 | 0.145 |

Per-model analysis: [`evidence/active_inference/M05.json`](../../evidence/active_inference/M05.json). Recomputed from `evidence/models/M05/extracted.json`, `evidence/models/M05/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.625–0.966 (mean 0.880); preference gain +0.649–+1.171 (mean +0.864); max action share 0.444–0.556 (mean 0.500).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 9 / 5 / 4 | 3 | 0.944 | +0.763 | 0.500 | met |
| 1 | 6 / 3 / 9 | 3 | 0.921 | +0.841 | 0.500 | met |
| 2 | 9 / 4 / 5 | 3 | 0.944 | +0.894 | 0.500 | met |
| 3 | 6 / 4 / 8 | 3 | 0.966 | +0.649 | 0.444 | met |
| 4 | 10 / 0 / 8 | 2 | 0.625 | +1.171 | 0.556 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Deepen the bits operating system | u1 — Deploy glasses and teleoperation | u2 — Deploy autonomous machine fleet |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 48 (20.8%) | 113 (48.9%) | 70 (30.3%) |
| Best-IG grid points | 48 | 1 | 182 |
| Observed seed-0 action counts | 9 | 5 | 4 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.945); grid-optimal actions: u0 (Deepen the bits operating system), u1 (Deploy glasses and teleoperation), u2 (Deploy autonomous machine fleet); observed seed-0 actions: u0 (Deepen the bits operating system), u1 (Deploy glasses and teleoperation), u2 (Deploy autonomous machine fleet); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.390 | 0.325 | -0.065 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.744 | 0.641 | -0.103 |
| Preference range `max C - min C` (raw nats) | 4.200 | 2.350 | -1.850 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

In 2027, leading software founding teams will cross from bits into atoms, using software ownership of a vertical as the wedge and newly off-the-shelf hardware, robotic foundation models, and teleoperation to deploy machines without a hardware co-founder.

### Request or prediction

Kirwin predicts the strongest software teams will cross into the physical world in 2027 as robotic foundation models turn manipulation into an API, hardware becomes a catalog item, and teleoperation lets teams ship partial autonomy and improve weekly, starting with AI wearable glasses that guide frontline workers and collect training data.

### Source excerpt

> In 2027, the strongest software founding teams will start crossing the chasm into the physical world.

Source: [Troy Kirwin, Speedrun: Bits are the wedge, atoms are the prize](https://www.a16z.news/i/229501557/troy-kirwin-speedrun-bits-are-the-wedge-atoms-are-the-prize) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Software-native outsider founders already own the operating system of niche vertical businesses in bits—order flow, bill of parts, customer communications—plus distribution and trust.
2. Robotic foundation models turn manipulation into an API, off-the-shelf arms, quadrupeds, mobile bases, and humanoids become catalog items, and teleoperation lets teams ship at partial autonomy and improve weekly.
3. The stack removes the controls engineer, motion-planning PhD, and systems integrator, leaving perception, orchestration, integration, and distribution as software and operations work.
4. AI wearable glasses with real-time voice and vision become the first physical glimpse, guiding frontline workers while every hour of footage trains the robot that eventually does the job.
5. Vertical startups progress from selling software to selling knowledge work to owning and deploying the machines that do physical work.

### Bottleneck

Bits-to-atoms is the rarest trick in tech because it demands a different specialization: a team that can ship code is not inherently a team that can ship hardware, run a factory, or manage a fleet, and most earlier attempts failed.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Software-native founder in a niche vertical choosing the next step in crossing from bits into physical operations.
- **Preference (`C`):** C = (-1.10, 0.15, 1.25) favors machines doing physical work: o2 (autonomous physical work) is preferred to o1 (partial-autonomy atoms), which is preferred to o0 (bits-only traction).
- **Dynamics (`B`):** B separates the wedge from the crossing move and rotates which lever acts late. Bits OS u0 is sticky in s0 (s0 0.80, s1 0.16, s2 0.04), supports orchestration from s1 (s1 0.64, s2 0.22), and is the control plane that holds s2 best (s2 0.76, s1 0.20). Glasses/teleoperation u1 is the crossing wedge from s0 (s1 0.58, s0 0.34, s2 0.08); after the v5 refinement, weekly footage and teleoperation data improve conversion from s1 toward owned autonomy (s2 0.50, s1 0.42, s0 0.08); at s2 teleoperation tapers to edge cases (s2 0.56, s1 0.38). Autonomous fleet u2 stalls from s0 (s0 0.76), converts s1 into owned operations (s2 0.62, s1 0.32), and expands with execution risk at s2 (s2 0.68, s1 0.24, s0 0.08).
- **Prior (`D`):** D = (0.66, 0.25, 0.09) starts mostly in the bits-only wedge because software founding teams begin with software ownership and distribution, with residual uncertainty about field deployment activity so observations still redirect action.
- **Key tradeoff:** Using the bits operating system as the wedge while crossing into atoms with glasses and teleoperation that generate physical training data, converting assisted deployment into owned autonomous machines, and then deepening the bits OS as the orchestration layer at maturity versus over-investing in bits alone or jumping to a fleet before assisted deployment is evidenced.
- **Horizon:** 18 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Bits-only wedge | Team owns the vertical's software operating system and customer trust but has not deployed machines or collected physical operational data. |
| 1 | Assisted atoms deployment | Team deploys AI glasses or teleoperated machines at partial autonomy and accumulates footage; humans still do physical work, so readouts leak toward bits-only traction (o0 0.22) and partial demos can look autonomous (o2 0.32). |
| 2 | Owned autonomous operations | Team owns and deploys machines doing physical work with accumulated data, robotic foundation models, catalog hardware, and software orchestration; edge-case teleoperation still emits partial-autonomy o1 (0.33). |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Bits-only traction | Software adoption and vertical trust observed with little physical deployment; dominant at s0 (0.74) but also common at s1 (0.22) while humans still perform physical work. |
| 1 | Partial-autonomy atoms | Glasses-guided or teleoperated workflows shipping and generating training data with humans still doing physical work; ambiguous across stages (s1 0.46, s2 0.33, s0 0.21). |
| 2 | Autonomous physical work | Deployed machines perform physical work with software orchestration; most specific to s2 (0.62) though partial-autonomy demos at s1 can mimic it (0.32). |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Deepen the bits operating system | Strengthen ownership of order flow, bill of parts, customer communications, and other software systems of record; sticky in the bits-only wedge (s0 0.80) and becomes the orchestration control plane holding autonomy at s2 (s2 0.76). |
| 1 | Deploy glasses and teleoperation | Ship AI glasses with real-time voice/vision or teleoperation so frontline work ships at partial autonomy and generates training data; the crossing wedge from s0 (s1 0.58), stronger weekly-footage conversion from assisted s1 to owned autonomy (s2 0.50), and edge-case supervision at s2 (s2 0.56). |
| 2 | Deploy autonomous machine fleet | Commit to owned and operated machines using robotic foundation models and off-the-shelf hardware; premature from s0 (s0 0.76), converts assisted data into owned operations from s1 (s2 0.62), and carries execution risk at s2 (s2 0.68, s1 0.24). |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Troy Kirwin's bits-to-atoms crossing thesis: software-native teams already own vertical operating systems, distribution, and trust, while robotic foundation models, off-the-shelf arms/quadrupeds/mobile bases/humanoids, and teleoperation lower the hardware barrier; AI wearable glasses guiding frontline workers create footage that trains machines, and successful teams progress from software to knowledge work to owning/deploying machines that do physical work. It models a founder choosing bits-OS deepening, glasses/teleoperation, or autonomous fleet; it abstracts away capital intensity, vertical heterogeneity, regulation, and specific hardware embodiments.

### Modeling choices

- The decision maker is a software-native founder in a niche vertical choosing the next crossing step, following the essay's claim that strongest software teams will cross into physical operations.
- States are bits-only wedge, assisted atoms deployment, and owned autonomous operations, compressing the progression from software ownership through glasses/teleoperation to owned machines.
- Observations are bits-only traction, partial-autonomy atoms, and autonomous physical work, with video-driven confusions because humans still work in footage and edge-case teleoperation persists at autonomy.
- Actions are deepen bits OS, deploy glasses/teleoperation, and deploy autonomous fleet, matching the essay's wedge, data-engine, and prize-deployment steps while rotating which lever acts late.
- C values autonomous physical work above partial-autonomy atoms above bits-only traction; D starts mostly in the bits wedge; E reflects a software team's habit of shipping software.

### Parameter rationale

- A lets s1 emit bits-only-looking o0 0.22 and autonomous-looking o2 0.32 while s2 still emits partial-autonomy o1 0.33 and s0 emits bits-only o0 0.74; these asymmetric video/field confusions are illustrative priors, not estimated deployment rates.
- B makes glasses/teleoperation from s1 convert strongly to owned operations with weekly footage learning (s2 0.50, s1 0.42) after our v5 refinement, while bits OS stays sticky in s0 (0.80) and is the orchestration hold at s2 (0.76); fleet u2 is premature from s0 (0.76); all are hand-set priors.
- C=(-1.10,0.15,1.25), D=(0.66,0.25,0.09), E=(0.48,0.30,0.22), and horizon 18 are hand-set illustrative priors reflecting a software-wedge start, mild preference for physical deployment, and software habit; none are fitted numbers.
- The 3x3x3 lens captures how software distribution can be a wedge but not a substitute for field deployment; it is not an empirical startup-survival or fleet-economics model.

### Empirical anchors

- Share of vertical software teams with any physical deployment and time from bits-only product to first deployed machines, calibrating u1 transition and D.
- Hours of glasses and teleoperation footage collected per week and conversion into autonomous task success, anchoring the footage-as-training-data mechanism in B.
- Share of physical operations executed under partial versus full autonomy and frequency of edge-case teleoperation, testing the A confusion structure.
- Use of off-the-shelf hardware versus custom builds and controls-engineering headcount, measuring the claimed integration-burden reduction.

### Rival explanations

- Hardware specialists and systems integrators may retain a durable advantage because physical deployment, liability, and fleet maintenance remain harder than software orchestration.
- Software teams may license or partner rather than own autonomous fleets, making bits-OS ownership a durable complement rather than a late-stage hold lever.
- Vertical distribution and trust may be less transferable to physical operations than the essay assumes, especially where frontline labor relations matter.

### Policy reading

The model recommends using glasses and teleoperation to cross out of the bits-only wedge and generate physical training data, converting assisted deployment into an owned autonomous fleet once field data justify it, and reserving bits-OS work as the orchestration layer that holds autonomy at maturity. It warns that deepening bits alone locks in the wedge and premature fleets stall. This breaks down when capex is prohibitive, when third-party fleets capture the physical layer, or when vertical trust does not extend to operating machines.

### Revision conditions

- If software-native teams routinely buy autonomous fleets from hardware vendors rather than owning operations, revise the u2 ownership mechanism and states.
- If glasses footage proves non-transferable to autonomous control, weaken the u1 s1->s2 conversion and epistemic value.
- If bits-OS ownership creates only minor orchestration advantage at s2, lower the u0 s2 hold probability and revise the late-stage rotation.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `vertical_os_strength` | `information` | Observed ownership of the vertical's software operating system, order flow, customer communications, and distribution trust. |
| `autonomy_stack_readiness` | `capability` | Observed maturity of robotic foundation models, catalog hardware, teleoperation tooling, and AI wearable glasses available to the team. |
| `field_footage_signal` | `evidence` | Hours of glasses and teleoperation footage plus deployment outcomes available as training data for eventual autonomous machines. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `crossing_action_signal` | `option` | Chosen crossing step (deepen bits OS, deploy glasses/teleop, or deploy autonomous fleet) that robotics and fleet models can treat as an observation. |
| `crossing_stage_state` | `state` | Inferred bits-to-atoms crossing stage passed to robotics, hardware, and vertical-software models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Software-native teams with vertical distribution and trust deploy glasses, teleoperation, and then owned autonomous machines in the field without needing a hardware co-founder, while footage converts into improving autonomous performance.
- **Failure signal:** Software teams remain stuck in bits or stall in partial-autonomy pilots, unable to ship hardware, run a factory, or manage a fleet, repeating earlier failed crossings.
- **Observable metrics:**
  - share of vertical software teams with physical deployments
  - time from bits-only product to first deployed machines
  - hours of glasses and teleoperation footage collected
  - share of physical operations executed at partial or full autonomy
  - share of deployments using off-the-shelf hardware versus custom builds

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical startup-outcome model or a forecast for any specific vertical or team.
- It collapses distinct physical embodiments (wearable glasses, teleoperated arms, quadrupeds, mobile bases, humanoids, and fleets) into a single assisted-to-autonomous progression.
- It assumes robotic foundation models, catalog hardware, and teleoperation keep lowering integration burden; if those enablers stall, the transition probabilities overstate how easily teams cross.
- Capital intensity, regulation, failure and exit dynamics, and vertical heterogeneity are not modeled; matrix entries and the 18-step horizon are illustrative priors, not fitted to startup data.
- This v5.0.0 scholarship-enrichment pass strengthens footage-driven conversion from assisted deployment to owned autonomy; all five seeds 0-4 pass the recorded criteria, though some seeds may use fewer than three actions and belief entropy can rise after noisy readouts.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M05/extracted.json`](../../evidence/models/M05/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M05/simulation.json`](../../evidence/models/M05/simulation.json)
- Model evidence summary: [`evidence/models/M05/summary.json`](../../evidence/models/M05/summary.json)
- Active-inference analysis: [`evidence/active_inference/M05.json`](../../evidence/active_inference/M05.json)
- Worked two-step example: [`evidence/worked_examples/M05.json`](../../evidence/worked_examples/M05.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
