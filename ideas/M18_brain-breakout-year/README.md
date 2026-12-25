<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M18 — The brain’s breakout year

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
| Code | `M18` |
| Number | 18 |
| GNN model name | Brain-Interface Translation Cycle |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Life, Reengineered |
| Title | The brain’s breakout year |
| Contributors | Zak Doric |
| Contributor team | Bio + Health |
| Source heading | Zak Doric, Bio + Health: The brain’s breakout year |
| Source | [source anchor](https://www.a16z.news/i/229501557/zak-doric-bio-health-the-brains-breakout-year) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 18 (M18) — Brain-Interface Translation Cycle: six-panel evidence figure](../../manuscript/figures/models/M18.png)

**Model 18 (M18) — Brain-Interface Translation Cycle.** Six-panel evidence figure for the Big Idea “The brain’s breakout year” (Zak Doric; Life, Reengineered), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M18/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Fortress closed; s1 = Early human evidence; s2 = Scaled translation; o0 = Access barrier; o1 = Early human evidence; o2 = Scaled translation; u0 = Advance brain-delivery medicine; u1 = Advance invasive BCI implants; u2 = Advance noninvasive interfaces. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M18.png) · [vector PDF](../../manuscript/figures/models_pdf/M18.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M18/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M18/simulation.json`. Numbers (M18.1)–(M18.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M18

These equations instantiate the shared family definitions for **M18: Brain-Interface Translation Cycle** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Fortress closed`; `s_1 = Early human evidence`; `s_2 = Scaled translation`; `o_0 = Access barrier`; `o_1 = Early human evidence`; `o_2 = Scaled translation`; `u_0 = Advance brain-delivery medicine`; `u_1 = Advance invasive BCI implants`; `u_2 = Advance noninvasive interfaces`

**M18.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Advance brain-delivery medicine`, `Advance invasive BCI implants`, and `Advance noninvasive interfaces`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.957823, 0.037415, 0.00476191)
\qquad \text{(M18.1)}
$$

**M18.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.64, 0.22, 0.14)
\qquad \text{(M18.2)}
$$

**M18.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2, 0.5, 2.2)
\qquad \text{(M18.3)}
$$

**M18.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M18.4)}
$$

**M18.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.37, 0.35, 0.28)
\qquad \text{(M18.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Access barrier” (index 0, C = -2.000); the prior is `D = (0.6400, 0.2200, 0.1400)` and the posterior after that observation is `q0 = (0.9578, 0.0374, 0.0048)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.657. Values are copied from [`evidence/worked_examples/M18.json`](../../evidence/worked_examples/M18.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Advance brain-delivery medicine** (selected) | (0.157, 0.729, 0.113) | (0.214, 0.516, 0.270) | +0.426 | +0.275 | +0.700 | 0.370 | 0.9999 | yes (max \|Δ\| = 1.40e-07) |
| u1 — Advance invasive BCI implants | (0.653, 0.258, 0.089) | (0.603, 0.245, 0.153) | -0.747 | +0.384 | -0.363 | 0.350 | 3.89e-08 | yes (max \|Δ\| = 2.01e-07) |
| u2 — Advance noninvasive interfaces | (0.445, 0.458, 0.098) | (0.439, 0.360, 0.201) | -0.255 | +0.416 | +0.161 | 0.280 | 1.34e-04 | yes (max \|Δ\| = 1.28e-07) |

Highest policy probability at t = 0: u0 — Advance brain-delivery medicine, `q(π=u0) = 0.9999`, with EU = +0.426, IG = +0.275, and neg-EFE = +0.700 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Advance brain-delivery medicine (matches highest-probability action: yes). Max |Δneg-EFE| = 2.01e-07; max |Δq(π)| = 4.37e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Advance brain-delivery medicine”) and observation `o0` (“Access barrier”), the predicted next state is `p1 = (0.1573, 0.7294, 0.1133)`, the unnormalized update is `(0.1384, 0.0729, 0.0023)`, and the posterior is `q1 = (0.6479, 0.3414, 0.0106)`. PyMDP's committed `simulation.beliefs[1]` is `(0.6479, 0.3414, 0.0106)`, with maximum absolute error 1.47e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

A neurotechnology developer must judge how far the brain's fortress has opened from indirect signals only. Access barriers, early human evidence, and scaled translation readouts are noisy, and the starting belief is mostly closed fortress, so stage and modality fit must be inferred together.

### Epistemic value

Invasive implants are the information leader over most of the simplex (167/231 grid points; grid-mean IG 0.422, vs 0.394 for noninvasive interfaces and 0.330 for delivery medicine) because their outcome spread crosses separable early-evidence and scaled readouts. The corners have their own IG leaders—noninvasive decoding at pure s0 (0.406 vs 0.354 for implants and 0.269 for delivery) and delivery medicine at pure s2 (0.381 vs 0.346 for implants and 0.260 for noninvasive)—so the policy sometimes accepts slightly lower immediate IG for much higher EU.

### Pragmatic value

C = (-2.0, 0.50, 2.2) prefers scaled translation over early human evidence over access barriers. At pure s0 delivery medicine is the pragmatic winner (EU 0.404, policy 1.0 vs -0.311 for noninvasive and -0.842 for implants) because it opens the fortress; at pure s1 invasive implants convert human evidence into scale (EU 1.464); at pure s2 noninvasive interfaces sustain adoption and AI decoding (EU 1.257).

### Policy reading

Designed behavior sequences modalities with the translation cycle: delivery medicine opens the closed fortress, invasive implants convert early human evidence into scale, noninvasive interfaces sustain adoption, and earlier modalities return when the cycle decays. The seed-0 rollout trace 0-0-1-2-2-0-1-1-2-1-0-1 produces counts u0=4, u1=5, u2=3 (mean chosen EU 1.006, IG 0.283), so all three modalities are exercised and no action is a foil. Fixating on one modality or scaling before human evidence appears would indicate the model is not tracking translation maturity.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Advance brain-delivery medicine = 4; u1 Advance invasive BCI implants = 5; u2 Advance noninvasive interfaces = 3 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.981 |
| Max single-action share | 0.417 |
| Preference gain | +0.891 |
| Mean chosen expected utility (EU) | 1.006 |
| Mean chosen information gain (IG) | 0.283 |
| Mean chosen neg-EFE | 1.289 |
| Policy entropy (normalized mean) | 0.210 |
| Belief entropy, initial → final | 0.173 → 0.351 (reduction -0.178) |
| EFE recomputation max abs error | 2.01e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.417 ≤ 0.8); preference-gain check met (PG +0.891 > 0); EFE-consistency check met (max |Δneg-EFE| 2.01e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.500 (met) | 0.417 (met) |
| Normalized action entropy | 0.631 | 0.981 |
| Preference gain (raw nats) | +0.572 | +0.891 |
| Mean chosen EU (raw nats) | 0.744 | 1.006 |
| Mean chosen IG | 0.290 | 0.283 |

Per-model analysis: [`evidence/active_inference/M18.json`](../../evidence/active_inference/M18.json). Recomputed from `evidence/models/M18/extracted.json`, `evidence/models/M18/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.579–0.981 (mean 0.847); preference gain +0.891–+2.291 (mean +1.421); max action share 0.417–0.667 (mean 0.533).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 4 / 5 / 3 | 3 | 0.981 | +0.891 | 0.417 | met |
| 1 | 1 / 7 / 4 | 3 | 0.808 | +1.516 | 0.583 | met |
| 2 | 3 / 6 / 3 | 3 | 0.946 | +1.099 | 0.500 | met |
| 3 | 2 / 6 / 4 | 3 | 0.921 | +1.307 | 0.500 | met |
| 4 | 0 / 4 / 8 | 2 | 0.579 | +2.291 | 0.667 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Advance brain-delivery medicine | u1 — Advance invasive BCI implants | u2 — Advance noninvasive interfaces |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 68 (29.4%) | 74 (32.0%) | 89 (38.5%) |
| Best-IG grid points | 32 | 167 | 32 |
| Observed seed-0 action counts | 4 | 5 | 3 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.994); grid-optimal actions: u0 (Advance brain-delivery medicine), u1 (Advance invasive BCI implants), u2 (Advance noninvasive interfaces); observed seed-0 actions: u0 (Advance brain-delivery medicine), u1 (Advance invasive BCI implants), u2 (Advance noninvasive interfaces); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.191 | 0.212 | +0.021 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.715 | 0.716 | +0.001 |
| Preference range `max C - min C` (raw nats) | 3.000 | 4.200 | +1.200 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

In 2027 advances in AI, neural interfaces, and drug delivery will open the brain's fortress, producing a wave of companies and products that expand the ability to understand, treat, and interact with the brain across genetic medicines, brain shuttles, invasive and noninvasive BCIs.

### Request or prediction

Predicts a 2027 wave of new companies and products built around an expanding ability to understand, treat, and interact with the brain, including shuttled medicines entering or advancing through clinical trials, chronic BCI implants reaching more people, and progress toward consumer noninvasive interfaces.

### Source excerpt

> In 2027, we expect a wave of new companies and products built around an expanding ability to understand, treat, and interact with the brain.

Source: [Zak Doric, Bio + Health: The brain’s breakout year](https://www.a16z.news/i/229501557/zak-doric-bio-health-the-brains-breakout-year) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Advances in AI, neural interfaces, and drug delivery lower the barriers that have made the brain a fortress.
2. Brain shuttles could replace risky spinal taps or neurosurgery with simple injections, moving shuttled genetic medicines into clinical trials for Alzheimer's and other neurodegenerative diseases.
3. Chronic BCI implants in human studies help people with paralysis and generate high-resolution brain data that can resolve fundamental neuroscience questions and reveal new therapeutic targets.
4. Better AI models and scaling laws improve noninvasive EEG and MEG decoding, opening consumer applications such as telepathy and silent-speech interfaces.

### Bottleneck

Access to the brain remains risky and technically hard: bypassing the blood-brain barrier has required spinal taps or neurosurgery, implants must reach more people to generate data, and noninvasive decoding has long faced skepticism about how much neural information can be read outside the skull.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A neurotechnology company or brain-interface developer deciding which modality of the brain translation cycle to advance.
- **Preference (`C`):** C = (-2.0, 0.50, 2.2) favors scaled translation: o2 (scaled translation) most preferred, o1 (early human evidence) next, and o0 (access barrier) least preferred.
- **Dynamics (`B`):** B encodes action-conditioned progress along the translation cycle. u0 delivery medicine opens the fortress s0 toward s1 (next s1 0.74), advances some early evidence s1 toward s2 (next s2 0.56, s1 0.48), but cannot hold scaled s2 (next s0 0.22, s1 0.56, s2 0.22). u1 invasive implants is risky from s0 (stays s0 0.68), converts s1 strongly to s2 (0.78), and only partly sustains s2 (next s2 0.48, s1 0.40). u2 noninvasive interfaces is slower from s0 (next s1 0.46), competitive from s1 (next s2 0.48, s1 0.42), and sustains scaled s2 through adoption and better AI decoding (next s2 0.64, s1 0.30).
- **Prior (`D`):** D = (0.64, 0.22, 0.14) starts mostly in the fortress-closed state, reflecting the essay's premise that the brain has been hard to access and treat.
- **Key tradeoff:** Concentrating investment in one modality (delivery medicine, invasive implants, or noninvasive interfaces) versus the long, risky path from early human evidence to scaled translation and discovery; each stage of that path favors a different modality, so sequencing matters more than picking a single winner in advance.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Fortress closed | Brain access is limited, delivery requires risky procedures, implants are early, and noninvasive decoding is doubted. |
| 1 | Early human evidence | A modality shows human evidence of target engagement, chronic implants are in human studies, or better AI improves decoding. |
| 2 | Scaled translation | A growing wave of products and high-volume human brain data unlocks fundamental discoveries and restored function. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Access barrier | Brain remains a fortress with risky delivery, early implants, or skeptical noninvasive decoding. |
| 1 | Early human evidence | First human target engagement, chronic implants in human studies, or improved AI decoding. |
| 2 | Scaled translation | Growing clinical or consumer adoption and high-volume brain data unlocking discoveries and restored function. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Advance brain-delivery medicine | Develop brain shuttles, chemogenetics, and genetic medicines that reach the brain less invasively. |
| 1 | Advance invasive BCI implants | Bring chronic implants into more human studies to restore function and collect high-resolution brain data. |
| 2 | Advance noninvasive interfaces | Improve EEG and MEG decoding, silent-speech, and consumer telepathy systems with better AI models. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `brain_access_evidence` | `evidence` | Human evidence of target engagement, implant safety, or decoding performance across brain-interface modalities. |
| `neural_data_stream` | `information` | High-resolution human brain recordings and clinical trial observations generated as interfaces reach more people. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `brain_modality_investment` | `option` | The chosen modality to advance (delivery medicine, invasive BCI, or noninvasive interface) that downstream neurotech models can treat as an observation. |
| `translation_maturity_stage` | `state` | The inferred stage of the brain translation cycle (fortress closed, early human evidence, or scaled translation). |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** In 2027 a growing wave of shuttled medicines enters or advances through trials, chronic implants reach more people, noninvasive decoding improves, and new brain data yields discoveries or restored function.
- **Failure signal:** Brain access remains risky and early, shuttled medicines stall in trials, implants do not scale, or noninvasive decoding fails to deliver consumer applications.
- **Observable metrics:**
  - number of shuttled medicines entering or advancing through clinical trials
  - number of people with chronic BCI implants
  - noninvasive decoding accuracy for EEG, MEG, and silent speech
  - volume of high-resolution human brain data collected

## Assumptions and limits

- Coarse 3x3x3 illustrative POMDP of the brain translation cycle, not an empirical forecast of neurotech adoption or a test of the thesis; seeds 0-4 pass the recorded behavioral, preference-gain, and EFE-consistency checks.
- Delivery medicine, invasive implants, noninvasive decoding, chemogenetics, and neuroscience discovery collapse into three states and actions; all three are EFE-optimal on nonempty belief regions (u0 66, u1 72, u2 93 of 231 grid points), so none is a dominated foil.
- Probabilities and preferences are hand-set qualitative priors, not fitted to clinical, neural, or market data; the epistemic prose reports the computed grid ranking rather than assuming one modality is universally informative.
- Company names, the 2026 Nobel Prize, and specific trial expectations from the essay are not represented numerically in the model.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M18/extracted.json`](../../evidence/models/M18/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M18/simulation.json`](../../evidence/models/M18/simulation.json)
- Model evidence summary: [`evidence/models/M18/summary.json`](../../evidence/models/M18/summary.json)
- Active-inference analysis: [`evidence/active_inference/M18.json`](../../evidence/active_inference/M18.json)
- Worked two-step example: [`evidence/worked_examples/M18.json`](../../evidence/worked_examples/M18.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
