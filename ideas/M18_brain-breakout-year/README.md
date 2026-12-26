<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M18 — The brain’s breakout year

> **Generated file (v6 catalog).** This page is generated from [`section.yaml`](section.yaml),
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml), and committed
> evidence under [`evidence/`](../../evidence/) by `scripts/build_repo.py`, including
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

**Model 18 (M18) — Brain-Interface Translation Cycle.** Six-panel evidence figure for the Big Idea “The brain’s breakout year” (Zak Doric; Life, Reengineered), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M18/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_translation(3: fortress_closed/early_human_evidence/scaled_translation) × s_evidence_base(4: limited_safety_sparse_data/limited_safety_high_resolution_data/established_safety_sparse_data/established_safety_high_resolution_data); o0–o5 = joint observations over o_evidence(3: access_barrier/early_human_signal/scaled_clinical_adoption) × o_decoding(2: decoding_limited/decoding_scalable); u0 = Advance delivery medicine; u1 = Advance invasive BCI implants; u2 = Advance noninvasive interfaces. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M18.png) · [vector PDF](../../manuscript/figures/models_pdf/M18.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M18/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M18/simulation.json`. Numbers (M18.1)–(M18.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M18

These equations instantiate the shared family definitions for **M18: Brain-Interface Translation Cycle** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_translation (Brain translation maturity, 3 levels)`; `s_evidence_base (Safety evidence and brain-data base, 4 levels)`; `o_evidence (Clinical translation readout, 3 levels)`; `o_decoding (Decoding and data leverage readout, 2 levels)`; `u_0 = Advance delivery medicine`; `u_1 = Advance invasive BCI implants`; `u_2 = Advance noninvasive interfaces`

**M18.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Advance delivery medicine`, `Advance invasive BCI implants`, and `Advance noninvasive interfaces`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.3614, 0.1417, 0.2215, \ldots, 0.002692, 0.0006333) \;[12 entries]
\qquad \text{(M18.1)}
$$

**M18.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.253, 0.119, 0.155, \ldots, 0.03618, 0.01702) \;[12 entries]
\qquad \text{(M18.2)}
$$

**M18.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.1, -0.5, -0.4, 1.2, 0.8, 2.4)
\qquad \text{(M18.3)}
$$

**M18.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M18.4)}
$$

**M18.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.34, 0.44, 0.22)
\qquad \text{(M18.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “access_barrier × decoding_limited” (index 0, C = -2.100); the prior is `D = (0.2530, 0.1190, 0.1550, 0.0730, 0.1096, 0.0516, 0.0672, 0.0316, 0.0590, 0.0278, 0.0362, 0.0170)` and the posterior after that observation is `q0 = (0.3614, 0.1417, 0.2215, 0.0869, 0.0871, 0.0326, 0.0386, 0.0139, 0.0102, 0.0029, 0.0027, 0.0006)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.546. Values are copied from [`evidence/worked_examples/M18.json`](../../evidence/worked_examples/M18.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Advance delivery medicine** (selected) | (0.050, 0.026, 0.036, 0.018, 0.247, 0.128, 0.176, 0.091, 0.089, 0.046, 0.062, 0.032) | (0.233, 0.145, 0.232, 0.175, 0.086, 0.129) | -0.066 | +0.185 | +0.119 | 0.340 | 0.9265 | yes (max \|Δ\| = 1.11e-07) |
| u1 — Advance invasive BCI implants | (0.090, 0.173, 0.097, 0.186, 0.040, 0.076, 0.042, 0.080, 0.037, 0.070, 0.038, 0.071) | (0.321, 0.154, 0.181, 0.129, 0.086, 0.130) | -0.288 | +0.224 | -0.064 | 0.440 | 0.0639 | yes (max \|Δ\| = 8.17e-08) |
| u2 — Advance noninvasive interfaces | (0.152, 0.118, 0.066, 0.051, 0.172, 0.133, 0.074, 0.057, 0.071, 0.054, 0.029, 0.023) | (0.310, 0.147, 0.217, 0.140, 0.083, 0.102) | -0.330 | +0.191 | -0.139 | 0.220 | 0.0096 | yes (max \|Δ\| = 1.19e-07) |

Highest policy probability at t = 0: u0 — Advance delivery medicine, `q(π=u0) = 0.9265`, with EU = -0.066, IG = +0.185, and neg-EFE = +0.119 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Advance delivery medicine (matches highest-probability action: yes). Max |Δneg-EFE| = 1.19e-07; max |Δq(π)| = 3.42e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Advance delivery medicine”) and observation `o0` (“access_barrier × decoding_limited”), the predicted next state is `p1 = (0.0500, 0.0259, 0.0356, 0.0185, 0.2468, 0.1280, 0.1759, 0.0912, 0.0888, 0.0459, 0.0616, 0.0318)`, the unnormalized update is `(0.0269, 0.0116, 0.0191, 0.0083, 0.0738, 0.0304, 0.0380, 0.0151, 0.0058, 0.0018, 0.0017, 0.0004)`, and the posterior is `q1 = (0.1154, 0.0499, 0.0821, 0.0355, 0.3169, 0.1305, 0.1631, 0.0648, 0.0247, 0.0078, 0.0074, 0.0019)`. PyMDP's committed `simulation.beliefs[1]` is `(0.1154, 0.0499, 0.0821, 0.0355, 0.3169, 0.1305, 0.1631, 0.0648, 0.0247, 0.0078, 0.0074, 0.0019)`, with maximum absolute error 2.29e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

A neurotechnology developer must infer how far brain translation has matured (fortress_closed, early_human_evidence, scaled_translation) and the combined safety-evidence/data context (limited or established safety crossed with sparse or high-resolution brain data) from noisy o_evidence and o_decoding readouts. Access barriers persist for other diseases, small studies can over-read early evidence, and decoding signals depend on data volume.

### Epistemic value

The three modalities spread outcomes differently across translation maturity and the safety/data context, so their readouts separate whether the fortress is open, whether human evidence is real, and whether decoding can scale. Invasive implants are broadly diagnostic because they couple translation conversion with high-resolution data generation; delivery and noninvasive probes are most informative near closed and scaled corners. Exact IG and EFE values are generated from the committed matrices.

### Pragmatic value

C_evidence=(-1.5, 0.2, 1.4) prefers scaled clinic adoption over early human signals over access barriers, and C_decoding=(-0.6, 1.0) prefers scalable decoding. Delivery medicine u0 opens fortress_closed toward early evidence, invasive implants u1 convert early evidence toward scaled translation at surgical risk, and noninvasive interfaces u2 sustain scaled translation and decoding leverage.

### Policy reading

The contingent policy should advance delivery medicine when fortress_closed and limited safety/data dominate, shift to invasive implants when early human evidence and safety evidence make conversion credible, and sustain scale with noninvasive interfaces when translation is scaled and decoding scalable, returning as noisy readouts shift belief. Implications break down if one modality generalizes across all diseases, if safety/regulatory risk dominates, or if trial endpoints do not track the modeled maturity and data factors; exact traces and metrics come from generated evidence.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Advance delivery medicine = 1; u1 Advance invasive BCI implants = 8; u2 Advance noninvasive interfaces = 3 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.750 |
| Max single-action share | 0.667 |
| Preference gain | +0.371 |
| Mean chosen expected utility (EU) | 0.366 |
| Mean chosen information gain (IG) | 0.243 |
| Mean chosen neg-EFE | 0.609 |
| Policy entropy (normalized mean) | 0.354 |
| Belief entropy, initial → final | 0.718 → 0.940 (reduction -0.222) |
| EFE recomputation max abs error | 2.71e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.667 ≤ 0.8); preference-gain check met (PG +0.371 > 0); EFE-consistency check met (max |Δneg-EFE| 2.71e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +0.572 | +0.371 |
| Mean chosen EU (raw nats) | 0.744 | 0.366 |
| Mean chosen IG | 0.290 | 0.243 |

Per-model analysis: [`evidence/active_inference/M18.json`](../../evidence/active_inference/M18.json). Recomputed from `evidence/models/M18/extracted.json`, `evidence/models/M18/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.618–0.836 (mean 0.704); preference gain +0.371–+1.621 (mean +0.828); max action share 0.500–0.750 (mean 0.650).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 1 / 8 / 3 | 3 | 0.750 | +0.371 | 0.667 | met |
| 1 | 2 / 9 / 1 | 3 | 0.657 | +0.371 | 0.750 | met |
| 2 | 1 / 6 / 5 | 3 | 0.836 | +1.104 | 0.500 | met |
| 3 | 1 / 9 / 2 | 3 | 0.657 | +0.671 | 0.750 | met |
| 4 | 0 / 7 / 5 | 2 | 0.618 | +1.621 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Advance delivery medicine | u1 — Advance invasive BCI implants | u2 — Advance noninvasive interfaces |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 19 (8.2%) | 183 (79.2%) | 29 (12.6%) |
| Best-IG grid points | 21 | 207 | 3 |
| Observed seed-0 action counts | 1 | 8 | 3 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.592); grid-optimal actions: u0 (Advance delivery medicine), u1 (Advance invasive BCI implants), u2 (Advance noninvasive interfaces); observed seed-0 actions: u0 (Advance delivery medicine), u1 (Advance invasive BCI implants), u2 (Advance noninvasive interfaces); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.191 | 0.082 | -0.108 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.715 | 0.548 | -0.167 |
| Preference range `max C - min C` (raw nats) | 3.000 | 4.500 | +1.500 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Recorded criteria were not met under 1 of 7 seed-0 one-factor perturbations:

- `c_scale_0.5`: lost `max_action_share` (action counts `1 / 11 / 0`, distinct actions 2, max share 0.917, preference gain +0.181).

The other 6 perturbation(s) preserved the recorded criteria. This is a selected one-factor fragility screen, not a global sensitivity analysis or posterior predictive check; see [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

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

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** A neurotechnology developer choosing which brain-interface modality—delivery medicine, invasive implants, or noninvasive interfaces—to advance as translation maturity, safety evidence, and brain-data volume change.
- **Preference (`C`, modality log-preferences):** C_evidence ranks scaled_clinical_adoption highest, early_human_signal next, and access_barrier lowest; C_decoding ranks decoding_scalable above decoding_limited. Additive preferences across modalities favor maturing translation and scalable decoding. Exact modality vectors: C_evidence=(-1.5, 0.2, 1.4), C_decoding=(-0.6, 1); the joint preference C(o) is the sum across modalities.
- **Dynamics (`B`, factor transitions):** Each modality has a distinct transition signature: delivery medicine opens a closed fortress but cannot hold broad scale; invasive implants are risky from a closed, low-evidence base yet convert early evidence strongly to scale and high-resolution data; noninvasive interfaces are slow from a closed fortress, improve with AI decoding, and sustain scaled adoption. B_evidence_base couples safety evidence and brain-data volume under each action. Exact action-conditioned factor transitions: B_translation u0 (Advance delivery medicine): fortress_closed->early_human_evidence 0.7, early_human_evidence->scaled_translation 0.54, scaled_translation->early_human_evidence 0.52. B_translation u1 (Advance invasive BCI implants): fortress_closed->fortress_closed 0.66, early_human_evidence->scaled_translation 0.74, scaled_translation->scaled_translation 0.44. B_translation u2 (Advance noninvasive interfaces): fortress_closed->fortress_closed 0.46, early_human_evidence->scaled_translation 0.5, scaled_translation->scaled_translation 0.58. B_evidence_base u0 (Advance delivery medicine): limited_safety_sparse_data->limited_safety_sparse_data 0.4896, limited_safety_high_resolution_data->limited_safety_sparse_data 0.34, established_safety_sparse_data->established_safety_sparse_data 0.4176, established_safety_high_resolution_data->established_safety_sparse_data 0.29. B_evidence_base u1 (Advance invasive BCI implants): limited_safety_sparse_data->limited_safety_high_resolution_data 0.348, limited_safety_high_resolution_data->limited_safety_high_resolution_data 0.464, established_safety_sparse_data->established_safety_high_resolution_data 0.408, established_safety_high_resolution_data->established_safety_high_resolution_data 0.544. B_evidence_base u2 (Advance noninvasive interfaces): limited_safety_sparse_data->limited_safety_sparse_data 0.4836, limited_safety_high_resolution_data->limited_safety_high_resolution_data 0.4524, established_safety_sparse_data->limited_safety_sparse_data 0.3472, established_safety_high_resolution_data->limited_safety_high_resolution_data 0.3248.
- **Prior (`D`, factor priors):** The translation prior starts at fortress_closed, and the evidence-base prior starts most heavily in limited-safety/sparse-data contexts, reflecting the essay's premise that the brain has been hard to access and treat. Exact factor priors: D_translation=(0.6, 0.26, 0.14), D_evidence_base=(0.4216, 0.1984, 0.2584, 0.1216).
- **Habit (`E`, action prior):** The habit prior favors visible delivery medicine and invasive implants with human data over skeptical noninvasive interfaces. Exact habit vector over actions: E=(0.34, 0.44, 0.22).
- **Key tradeoff:** Choosing which modality to advance as translation maturity changes: delivery medicine opens a closed fortress but is disease-specific; invasive implants convert early evidence into scale and data but carry surgical/reliability risk when safety evidence is limited; noninvasive interfaces scale through AI decoding and consumer adoption but are slow from a closed, data-sparse start.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_translation` | Brain translation maturity | 3 | fortress_closed / early_human_evidence / scaled_translation | Brain translation maturity from fortress_closed through early_human_evidence to scaled_translation, driving which modality's access and evidence mechanisms are relevant. |
| 1 | `s_evidence_base` | Safety evidence and brain-data base | 4 | limited_safety_sparse_data / limited_safety_high_resolution_data / established_safety_sparse_data / established_safety_high_resolution_data | Combined human safety/target-engagement evidence and brain-data volume in four levels: limited or established safety crossed with sparse or high-resolution human brain data. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_evidence` | Clinical translation readout | 3 | access_barrier / early_human_signal / scaled_clinical_adoption | Noisy clinical translation readout across access_barrier, early_human_signal, and scaled_clinical_adoption; one modality's success does not open access for all diseases and small studies can over-read early signals. |
| 1 | `o_decoding` | Decoding and data leverage readout | 2 | decoding_limited / decoding_scalable | Noisy readout of whether decoding and data leverage remain decoding_limited or become decoding_scalable through AI models and high-resolution brain data. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Brain-Fortress Access Gate | `constraint` | Access barriers persist across diseases and modalities even after one route opens the brain. | s_translation fortress_closed level, A_evidence access_barrier confusions, and D_translation prior. |
| Blood-Brain Barrier Shuttle | `action_lever` | Brain shuttles and chemogenetics replace repeated spinal taps or neurosurgery with less invasive delivery. | Action u0 advance delivery medicine and B_translation transitions from fortress_closed. |
| Chronic Implant Data Flywheel | `feedback` | Chronic human implants restore function and generate high-resolution brain data that feeds further discovery. | s_evidence_base high-resolution levels, B_evidence_base u1, and A_decoding. |
| Noninvasive Decoding Scaling Laws | `state_mechanism` | Better AI models and scaling laws improve EEG/MEG and silent-speech decoding outside the skull. | A_decoding decoding_scalable readout and B_translation/B_evidence_base under u2. |
| Surgical Safety Risk | `failure_mode` | Invasive implants carry surgical and device-reliability risk, especially when human safety evidence is limited. | B_translation u1 stays fortress_closed from closed starts and B_evidence_base u1 limited-safety transitions. |
| Clinical Trial Translation Clock | `threshold` | Progress from early human evidence to scaled products depends on clinical trial and regulatory maturation. | s_translation scaled_translation level, C_evidence scaled_clinical_adoption stakes, and horizon 12. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Advance delivery medicine | Advance brain-delivery medicine such as shuttles, chemogenetics, or genetic medicines; best at opening a closed fortress but disease-specific and requires repeat dosing. |
| 1 | Advance invasive BCI implants | Advance invasive BCI implants; converts early evidence strongly into scale and high-resolution data but carries surgical and reliability risk from a closed, low-evidence start. |
| 2 | Advance noninvasive interfaces | Advance noninvasive interfaces such as EEG/MEG decoding, silent speech, and consumer telepathy; slow from a closed fortress, improves with AI decoding, and sustains scaled adoption. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Zak Doric's prediction that AI, neural interfaces, and drug delivery will open the brain's fortress and produce a 2027 wave of companies and products: optogenetics and chemogenetics for circuit-specific modulation, brain shuttles that replace repeated spinal taps or neurosurgery with subcutaneous injections (with early human target engagement reported by Arrowhead), shuttled genetic medicines advancing in Alzheimer's and neurodegenerative trials, chronic invasive BCIs from Neuralink, Paradromics, and Synchron restoring function and generating high-resolution brain data, and noninvasive EEG/MEG decoding improved by AI scaling laws toward consumer telepathy and silent-speech interfaces. The factored model compresses the portfolio into two state factors (translation maturity and a combined safety-evidence/brain-data base), two observation modalities (clinical translation and decoding leverage), and three modality actions; it leaves out modality subfields, trial design, company-specific assets, capital constraints, ethics, and regulatory pathways.

### Modeling choices

- A neurotechnology developer choosing which modality to advance is the decision maker because the essay presents multiple technical routes opening access to the brain rather than a single clinical-trial decision.
- Two state factors track translation maturity (fortress_closed, early_human_evidence, scaled_translation) and a four-level safety-evidence/brain-data base, preserving the essay's access, safety, and data-flywheel mechanisms in 12 joint states.
- Two observation modalities capture clinical translation (access barrier, early signal, scaled adoption) and decoding/data leverage (limited vs scalable); both are noisy because access barriers persist and early evidence can be over-read.
- Actions are delivery medicine, invasive implants, and noninvasive interfaces, each with a distinct home stage, risk profile, and data-generation effect in the source rather than interchangeable progress levers.
- Additive preferences reward scaled translation and scalable decoding; the prior starts closed with limited safety and sparse data; the habit prior favors visible delivery and implant data; a twelve-step horizon covers an early translation cycle.

### Parameter rationale

- A_evidence and A_decoding are authored illustrative priors, not fitted numbers: access_barrier remains probable under early evidence because opening one modality does not open the brain for all diseases; early signals persist at scaled translation and can be over-read from closed states; decoding_scalable rises with high-resolution data.
- B_translation and B_evidence_base encode modality mechanisms as illustrative priors: delivery medicine opens fortress_closed but decays at broad scale; invasive implants risk staying closed when safety evidence is low, convert early evidence strongly at high safety, and accumulate high-resolution data; noninvasive interfaces are slow from low-evidence/data starts and sustain scale through decoding.
- C_evidence=(-1.5, 0.2, 1.4) and C_decoding=(-0.6, 1.0) reflect asymmetric stakes of access barriers, early evidence, scaled translation, and decoding scalability; D and E=(0.34, 0.44, 0.22) are hand-set priors, never fitted estimates.
- The 12-state, 6-observation factored lens keeps the essay's three modality levers comparable while explicitly representing safety and brain-data context; custom elements such as the blood-brain barrier shuttle and implant data flywheel map directly to matrices.

### Empirical anchors

- Clinical trial progression, target-engagement biomarkers, and regulatory milestones for shuttled genetic medicines and chemogenetic or optogenetic therapies.
- Numbers of chronic implants placed, surgical and device-reliability adverse events, and high-resolution neural-data yield from human implant studies.
- EEG/MEG and silent-speech decoding accuracy, latency, and generalization across users for noninvasive interfaces, together with consumer adoption measures.
- Procedure burden and access metrics such as lumbar puncture or neurosurgery rates versus subcutaneous dosing, and elapsed time from first human evidence to multi-site scale-up.

### Rival explanations

- One modality, such as brain-shuttle delivery medicine, could scale across many neurological diseases and dominate all maturity stages, making stage-contingent modality sequencing less important than modeled.
- Noninvasive decoding or invasive implants could advance faster than the essay's sequence implies, or noninvasive interfaces might prove unable to scale without invasive training data, reversing the modeled conversion mechanisms.
- Trial economics, manufacturing, and regulatory strategy may drive which modality advances rather than shared translation maturity and safety/data context; the model cannot separate these institutional factors from its factors.

### Policy reading

For a neurotechnology developer or investor, the model implies matching modality to translation maturity and safety/data context: use delivery medicine to open a closed fortress, shift to invasive implants when human safety evidence and early signals make conversion credible, and sustain scaled translation with noninvasive interfaces, returning to earlier modalities when noisy readouts shift belief. It warns against premature invasive risk from closed, low-evidence starts and against expecting one modality to hold every stage. Implications break down if one platform proves broadly general, if safety or manufacturing constraints dominate, or if trial endpoints do not track the modeled factors.

### Revision conditions

- Clinical results showing a single delivery or implant modality sustains broad multi-disease scale would raise its scaled_translation persistence and reduce modality switching.
- Evidence that access barriers fall globally once one modality succeeds, or that early evidence rarely persists at scale, should revise A_evidence confusion probabilities.
- If noninvasive decoding scaling stalls or invasive implant safety improves markedly, revise B_translation/B_evidence_base transitions and revisit C or D.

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

- Illustrative factored categorical POMDP for brain-interface translation with two state factors (12 joint states), two observation modalities (6 joint observations), and three modality actions; not an empirical forecast or a 3x3x3 model.
- Modality subfields, clinical trial design, company-specific assets, manufacturing, capital, ethics, and regulatory pathways are collapsed or omitted; matrix entries are hand-set illustrative priors not fitted to clinical, neural, or market data.
- Combining safety evidence and brain-data volume into one four-level factor keeps PyMDP rendering tractable but forces those mechanisms to share transitions; custom elements remain conceptual mappings rather than additional numeric parameters.
- EU, IG, and EFE behavior and trace metrics depend on the committed illustrative priors and are reported only from generated evidence.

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
