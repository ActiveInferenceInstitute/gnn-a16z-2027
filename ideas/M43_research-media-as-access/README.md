<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M43 — Research media as access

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
| Code | `M43` |
| Number | 43 |
| GNN model name | Lab-to-Media Distribution Funnel |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | Research media as access |
| Contributors | Steven Xiao |
| Contributor team | New Media |
| Source heading | Research media as access |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--26) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prescription` |
| Call to builders | no |

## Figure

![Model 43 (M43) — Lab-to-Media Distribution Funnel: six-panel evidence figure](../../manuscript/figures/models/M43.png)

**Model 43 (M43) — Lab-to-Media Distribution Funnel.** Six-panel evidence figure for the Big Idea “Research media as access” (Steven Xiao; What We Buy, Watch, and Play), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M43/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Unmediated research; s1 = Access in progress; s2 = Distribution access realized; o0 = Weak demand signal; o1 = Early engagement signal; o2 = Strong demand proof; u0 = Pitch labs directly; u1 = Extend originals format; u2 = Collaborate with MTS. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M43.png) · [vector PDF](../../manuscript/figures/models_pdf/M43.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M43/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M43/simulation.json`. Numbers (M43.1)–(M43.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M43

These equations instantiate the shared family definitions for **M43: Lab-to-Media Distribution Funnel** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Unmediated research`; `s_1 = Access in progress`; `s_2 = Distribution access realized`; `o_0 = Weak demand signal`; `o_1 = Early engagement signal`; `o_2 = Strong demand proof`; `u_0 = Pitch labs directly`; `u_1 = Extend originals format`; `u_2 = Collaborate with MTS`

**M43.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Pitch labs directly`, `Extend originals format`, and `Collaborate with MTS`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.787084, 0.201144, 0.0117726)
\qquad \text{(M43.1)}
$$

**M43.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.6, 0.26, 0.14)
\qquad \text{(M43.2)}
$$

**M43.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.1, 0.5, 2.3)
\qquad \text{(M43.3)}
$$

**M43.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M43.4)}
$$

**M43.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.3, 0.42, 0.28)
\qquad \text{(M43.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Weak demand signal” (index 0, C = -2.100); the prior is `D = (0.6000, 0.2600, 0.1400)` and the posterior after that observation is `q0 = (0.7871, 0.2011, 0.0118)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.767. Values are copied from [`evidence/worked_examples/M43.json`](../../evidence/worked_examples/M43.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Pitch labs directly** (selected) | (0.301, 0.529, 0.170) | (0.487, 0.334, 0.179) | -0.443 | +0.216 | -0.227 | 0.300 | 0.5590 | yes (max \|Δ\| = 6.52e-07) |
| u1 — Extend originals format | (0.518, 0.282, 0.200) | (0.544, 0.262, 0.194) | -0.564 | +0.253 | -0.311 | 0.420 | 0.2050 | yes (max \|Δ\| = 1.12e-07) |
| u2 — Collaborate with MTS | (0.411, 0.407, 0.182) | (0.517, 0.298, 0.184) | -0.512 | +0.235 | -0.277 | 0.280 | 0.2359 | yes (max \|Δ\| = 7.49e-07) |

Highest policy probability at t = 0: u0 — Pitch labs directly, `q(π=u0) = 0.5590`, with EU = -0.443, IG = +0.216, and neg-EFE = -0.227 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Pitch labs directly (matches highest-probability action: yes). Max |Δneg-EFE| = 1.48e-07; max |Δq(π)| = 7.49e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Pitch labs directly”) and observation `o0` (“Weak demand signal”), the predicted next state is `p1 = (0.3014, 0.5288, 0.1698)`, the unnormalized update is `(0.2351, 0.2432, 0.0085)`, and the posterior is `q1 = (0.4829, 0.4996, 0.0174)`. PyMDP's committed `simulation.beliefs[1]` is `(0.4829, 0.4996, 0.0174)`, with maximum absolute error 4.52e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The editor cannot directly observe whether a lab's research is unmediated s0, has access in progress s1, or has realized distribution access s2, and must infer the stage from noisy audience signals: weak demand o0, early engagement o1, and strong demand proof o2. The stage is uncertain because an in-progress lab can look weak while packaging stalls or look like early engagement, a single spike can look like strong proof, and follow-up pieces can decay into early or weak signals.

### Epistemic value

Information gain comes from format experiments that reveal whether a lab is actually engaged: direct pitches and originals pieces produce engagement or demand readouts that separate unmediated from in-progress and realized access, while MTS distribution tests whether broad reach can be sustained. Because the prestige bar is low, small editorial trials are informative about audience demand and lab willingness before committing further.

### Pragmatic value

C=(-2.1, 0.5, 2.3) prefers strong demand proof o2 over early engagement o1 over weak demand o0. Direct pitching moves unmediated research s0 into access in progress s1 (0.56) and deepens toward s2, originals packaging converts s1 into realized access s2 (0.50), and MTS collaboration best sustains s2 (0.58).

### Policy reading

Design intent: pitch labs directly when research is unmediated s0, extend the originals format when engagement is in progress s1 to convert it into strong proof, and collaborate with MTS once distribution access is realized s2; fall back when format saturation or weak demand pulls belief down. Observed seed-0 illustrative rollout: observations 001220012001 and actions [0,1,1,2,2,1,1,1,2,1,1,1] with counts u0/direct-pitch=1, u1/originals=8, u2/MTS=3 (max single-action share 0.667, preference gain 0.417); all seeds 0-4 pass thresholds in the revised matrices.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Pitch labs directly = 1; u1 Extend originals format = 8; u2 Collaborate with MTS = 3 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.750 |
| Max single-action share | 0.667 |
| Preference gain | +0.417 |
| Mean chosen expected utility (EU) | 0.054 |
| Mean chosen information gain (IG) | 0.295 |
| Mean chosen neg-EFE | 0.349 |
| Policy entropy (normalized mean) | 0.832 |
| Belief entropy, initial → final | 0.513 → 0.943 (reduction -0.431) |
| EFE recomputation max abs error | 2.32e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.667 ≤ 0.8); preference-gain check met (PG +0.417 > 0); EFE-consistency check met (max |Δneg-EFE| 2.32e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.500 (met) | 0.667 (met) |
| Normalized action entropy | 0.631 | 0.750 |
| Preference gain (raw nats) | +0.765 | +0.417 |
| Mean chosen EU (raw nats) | 0.899 | 0.054 |
| Mean chosen IG | 0.158 | 0.295 |

Per-model analysis: [`evidence/active_inference/M43.json`](../../evidence/active_inference/M43.json). Recomputed from `evidence/models/M43/extracted.json`, `evidence/models/M43/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.512–0.981 (mean 0.756); preference gain +0.351–+2.467 (mean +0.914); max action share 0.417–0.750 (mean 0.633).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 1 / 8 / 3 | 3 | 0.750 | +0.417 | 0.667 | met |
| 1 | 3 / 5 / 4 | 3 | 0.981 | +0.351 | 0.417 | met |
| 2 | 1 / 8 / 3 | 3 | 0.750 | +0.851 | 0.667 | met |
| 3 | 2 / 8 / 2 | 3 | 0.790 | +0.484 | 0.667 | met |
| 4 | 0 / 3 / 9 | 2 | 0.512 | +2.467 | 0.750 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Pitch labs directly | u1 — Extend originals format | u2 — Collaborate with MTS |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 78 (33.8%) | 77 (33.3%) | 76 (32.9%) |
| Best-IG grid points | 8 | 185 | 38 |
| Observed seed-0 action counts | 1 | 8 | 3 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 1.000); grid-optimal actions: u0 (Pitch labs directly), u1 (Extend originals format), u2 (Collaborate with MTS); observed seed-0 actions: u0 (Pitch labs directly), u1 (Extend originals format), u2 (Collaborate with MTS); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.201 | 0.095 | -0.106 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.789 | 0.490 | -0.300 |
| Preference range `max C - min C` (raw nats) | 3.800 | 4.400 | +0.600 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Research media is an access business: demand for science communication is already proven, the prestige bar is low, and a media platform that gives labs a distribution platform can catch spinouts early, build talent relationships, and create brand goodwill.

### Request or prediction

The essay proposes that a media operator could build research media by going directly to labs and giving them a distribution platform for their research, as an extension of originals or as a collaboration with MTS, yielding spinout discovery, talent-scouting relationships, and brand goodwill.

### Source excerpt

> There’s a massive demand for good science communication and research media. PMF is there and YC is already entering the market with its Paper Club series (160k+ views).

Source: [Research media as access](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--26) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Demand for good science communication and research media is already large, with proof points such as YC's Paper Club series (160k+ views) and visible PMF.
2. Research labs have valuable research but lack the science-communication support and distribution platform to reach broad audiences.
3. The bar for prestige research media is low, so a credible format can go directly to labs and give them a distribution platform for their research, as an extension of originals or a collaboration with MTS.
4. That access helps catch spinouts early (for example, Tutor Intelligence out of MIT CSAIL and many spinouts from the Fluid Interfaces group at MIT Media Lab).
5. It also builds relationships early to scout emerging talent from BAIR, SAIL, the Baker Lab, and elsewhere, whether to fund them or place them at a portco, especially if the next big waves are in bio and physical AI; and it builds goodwill that attaches to the a16z brand.

### Bottleneck

Turning proven demand for research media into a repeatable format that gets labs to participate and actually gives their research distribution access, while the prestige media bar remains low and the strategic benefits (spinout discovery, talent scouting, and brand goodwill) require sustained lab access.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An illustrative research-media editor or platform lead at an a16z-style media arm deciding how to give a research lab a distribution platform: pitch labs directly, extend the originals format, or collaborate with MTS.
- **Preference (`C`):** C=(-2.1, 0.5, 2.3) ranks o2 strong demand proof over o1 early engagement over o0 weak demand, reflecting the essay's proven demand for science communication and the strategic access payoff of realized distribution.
- **Dynamics (`B`):** B gives the editorial formats distinct mechanisms. Direct pitching (u0) is relationship-first: it moves unmediated s0 into access-in-progress s1 (0.56, s0 0.34, s2 0.10), deepens s1 toward realized s2 (0.42, s1 0.42, s0 0.16), and sustains s2 from s2 (0.56, s1 0.30, s0 0.14). Extending the originals format (u1) is packaging-first: mostly stalls s0 when lab access is absent (0.62 stay s0), converts engagement s1 into strong proof s2 (0.50, s1 0.36, s0 0.14), and saturates from s2 (0.46 stay s2, s1 0.38, s0 0.16). Collaborating with MTS (u2) is distribution-partner-first: slow from s0 (0.48 stay s0, s1 0.40, s2 0.12), builds from s1 (s1 0.44, s2 0.40, s0 0.16), and best sustains realized access from s2 (0.58, s1 0.32, s0 0.10).
- **Prior (`D`):** D=(0.60, 0.26, 0.14) concentrates on unmediated research s0, reflecting the premise that labs have valuable research but need a distribution platform, while leaving mass on access in progress and realized reach so funnel stage must be inferred from demand signals.
- **Key tradeoff:** Matching editorial effort to the lab's inferred funnel stage and access mechanism: direct pitching builds lab relationships, originals packaging converts engagement into proof but stalls without lab access and saturates realized formats, and MTS collaboration sustains distribution best but is slower from unmediated research.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unmediated research | Research lab output exists but has no public media distribution, audience access, or early scouting relationship with the media platform. |
| 1 | Access in progress | The lab is engaged with the media platform and its research is being packaged and clarified for science communication and distribution. |
| 2 | Distribution access realized | The lab's research reaches a broad audience through the research-media platform, opening early spinout discovery, talent-scouting relationships, and brand goodwill. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Weak demand signal | Little audience engagement, awareness, or demand is visible for the lab's research, though a slow lab can look like weak demand. |
| 1 | Early engagement signal | Some audience traction or editorial progress is appearing around the research media piece, though a single spike can be over-read as strong proof. |
| 2 | Strong demand proof | Strong audience demand or a proof point like the large Paper Club viewership cited in the essay, or a clear access payoff for the lab. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Pitch labs directly | Go directly to research labs and offer them a distribution platform for their research; relationship-first, strong from unmediated research, but slow to sustain reach on its own. |
| 1 | Extend originals format | Produce a research-media piece as an extension of the originals format; packaging-first, converts active engagement into proof, but stalls without lab access and saturates realized formats. |
| 2 | Collaborate with MTS | Use a collaboration with MTS to publish and distribute research media; distribution-partner-first, best sustains realized reach but slower from unmediated research. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `research_lab_media_signal` | `information` | Upstream observation of research output readiness and willingness of a lab to participate in a media distribution platform. |
| `audience_demand_signal` | `attention` | Observation of audience demand and engagement for science communication and research media. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `media_distribution_action` | `option` | A three-way editorial decision signal (direct lab pitch, originals-format extension, or MTS collaboration) that downstream media models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, labs reached through direct research media show measurable gains in audience access and research distribution, and audience demand sustains the research-media format.
- **Failure signal:** If tested, research-media pieces fail to attract audiences, labs report no distribution gains, or the format cannot be sustained beyond one-off pieces.
- **Observable metrics:**
  - audience views or reach per research-media piece
  - number of labs given a direct distribution platform
  - share of research-media output produced through direct pitches, originals extension, or MTS collaboration
  - research distribution or communication gains reported by labs
  - spinouts caught early, talent-scouting relationships, and brand goodwill from lab access

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP, revised in v4/v4.1 to give direct pitching, originals packaging, and MTS collaboration distinct state-contingent mechanisms and a unique seed-0 trace; it is not an empirical forecast or a test of the thesis.
- The model compresses the proposal into three media actions and three funnel states; the source's three benefits (spinout discovery, talent scouting, and brand goodwill) are folded into realized access rather than modeled as separate states.
- Matrix entries are illustrative priors chosen to encode qualitative claims, not estimates fitted to audience, viewership, or lab data; the 160k+ views cited in the source is a source example, not a modeled measurement.
- Belief entropy is not assumed to fall monotonically because noisy demand signals and format saturation can widen the posterior; all reported rollout diagnostics come from seeded illustrative runs and are not empirical estimates.
- The v4.1 revision makes in-progress labs noisy between weak demand and early engagement with rare strong-proof spikes, preventing overlap with other models' seed-0 traces; preference values and transitions remain explicit illustrative priors and exact t=0/t=1 values are generated in evidence.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M43/extracted.json`](../../evidence/models/M43/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M43/simulation.json`](../../evidence/models/M43/simulation.json)
- Model evidence summary: [`evidence/models/M43/summary.json`](../../evidence/models/M43/summary.json)
- Active-inference analysis: [`evidence/active_inference/M43.json`](../../evidence/active_inference/M43.json)
- Worked two-step example: [`evidence/worked_examples/M43.json`](../../evidence/worked_examples/M43.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
