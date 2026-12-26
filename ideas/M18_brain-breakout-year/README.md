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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.743888, 0.238076, 0.0180361)
\qquad \text{(M18.1)}
$$

**M18.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.58, 0.27, 0.15)
\qquad \text{(M18.2)}
$$

**M18.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.4, 0.4, 2.6)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.35, 0.43, 0.22)
\qquad \text{(M18.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Access barrier” (index 0, C = -2.400); the prior is `D = (0.5800, 0.2700, 0.1500)` and the posterior after that observation is `q0 = (0.7439, 0.2381, 0.0180)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.619. Values are copied from [`evidence/worked_examples/M18.json`](../../evidence/worked_examples/M18.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Advance brain-delivery medicine** (selected) | (0.126, 0.631, 0.243) | (0.373, 0.391, 0.236) | -0.124 | +0.151 | +0.028 | 0.350 | 0.9388 | yes (max \|Δ\| = 4.43e-08) |
| u1 — Advance invasive BCI implants | (0.519, 0.232, 0.249) | (0.449, 0.327, 0.224) | -0.366 | +0.189 | -0.178 | 0.430 | 0.0432 | yes (max \|Δ\| = 3.33e-08) |
| u2 — Advance noninvasive interfaces | (0.378, 0.410, 0.212) | (0.435, 0.354, 0.211) | -0.353 | +0.163 | -0.191 | 0.220 | 0.0180 | yes (max \|Δ\| = 9.96e-08) |

Highest policy probability at t = 0: u0 — Advance brain-delivery medicine, `q(π=u0) = 0.9388`, with EU = -0.124, IG = +0.151, and neg-EFE = +0.028 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Advance brain-delivery medicine (matches highest-probability action: yes). Max |Δneg-EFE| = 9.96e-08; max |Δq(π)| = 4.43e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Advance brain-delivery medicine”) and observation `o0` (“Access barrier”), the predicted next state is `p1 = (0.1257, 0.6314, 0.2429)`, the unnormalized update is `(0.0805, 0.2778, 0.0146)`, and the posterior is `q1 = (0.2158, 0.7451, 0.0391)`. PyMDP's committed `simulation.beliefs[1]` is `(0.2158, 0.7451, 0.0391)`, with maximum absolute error 5.24e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

A neurotechnology developer must infer how far the brain's fortress has opened—whether the situation is fortress closed s0, early human evidence s1, or scaled translation s2—from noisy access, evidence, and adoption signals. Access barriers persist for other diseases even after one modality succeeds, early evidence is over-readable from small studies, and scaled readouts can reflect publicity or demos, so maturity and modality fit must be inferred jointly.

### Epistemic value

Delivery medicine (u0), invasive implants (u1), and noninvasive interfaces (u2) spread outcomes differently across the three maturity states, so each modality's readouts can reduce uncertainty about whether the fortress is open, whether early evidence is real, or whether scale has arrived. Invasive implants are broadly diagnostic because their outcome distribution straddles early-evidence and scaled states, while delivery and noninvasive probes are most informative near the closed and scaled corners; exact IG values should be read from generated evidence.

### Pragmatic value

C = (-2.4, 0.4, 2.6) prefers scaled translation o2 over early human evidence o1 over access barriers o0. Delivery medicine opens s0 toward s1 (0.72), invasive implants convert s1 to s2 (0.76), and noninvasive interfaces sustain s2 (0.52) while being slow from s0 (0.48 stays s0); premature invasive implants from s0 are risky (0.68 stays s0).

### Policy reading

Design intent: advance brain-delivery medicine (u0) when belief favors the closed fortress s0, switch to invasive implants (u1) when early human evidence s1 appears, and sustain scaled translation with noninvasive interfaces (u2) at s2, returning to earlier modalities as noisy observations pull the belief back. No single modality is intended to dominate all stages; exact rollout traces and threshold metrics are generated by the evidence pipeline from the committed matrices.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Advance brain-delivery medicine = 1; u1 Advance invasive BCI implants = 7; u2 Advance noninvasive interfaces = 4 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.808 |
| Max single-action share | 0.583 |
| Preference gain | +0.353 |
| Mean chosen expected utility (EU) | 0.310 |
| Mean chosen information gain (IG) | 0.208 |
| Mean chosen neg-EFE | 0.518 |
| Policy entropy (normalized mean) | 0.441 |
| Belief entropy, initial → final | 0.577 → 0.999 (reduction -0.421) |
| EFE recomputation max abs error | 2.02e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.353 > 0); EFE-consistency check met (max |Δneg-EFE| 2.02e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.500 (met) | 0.583 (met) |
| Normalized action entropy | 0.631 | 0.808 |
| Preference gain (raw nats) | +0.572 | +0.353 |
| Mean chosen EU (raw nats) | 0.744 | 0.310 |
| Mean chosen IG | 0.290 | 0.208 |

Per-model analysis: [`evidence/active_inference/M18.json`](../../evidence/active_inference/M18.json). Recomputed from `evidence/models/M18/extracted.json`, `evidence/models/M18/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.618–0.836 (mean 0.764); preference gain +0.353–+1.936 (mean +1.023); max action share 0.500–0.667 (mean 0.583).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 1 / 7 / 4 | 3 | 0.808 | +0.353 | 0.583 | met |
| 1 | 1 / 7 / 4 | 3 | 0.808 | +0.769 | 0.583 | met |
| 2 | 1 / 5 / 6 | 3 | 0.836 | +1.186 | 0.500 | met |
| 3 | 1 / 8 / 3 | 3 | 0.750 | +0.869 | 0.667 | met |
| 4 | 0 / 7 / 5 | 2 | 0.618 | +1.936 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Advance brain-delivery medicine | u1 — Advance invasive BCI implants | u2 — Advance noninvasive interfaces |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 49 (21.2%) | 126 (54.5%) | 56 (24.2%) |
| Best-IG grid points | 10 | 194 | 27 |
| Observed seed-0 action counts | 1 | 7 | 4 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.913); grid-optimal actions: u0 (Advance brain-delivery medicine), u1 (Advance invasive BCI implants), u2 (Advance noninvasive interfaces); observed seed-0 actions: u0 (Advance brain-delivery medicine), u1 (Advance invasive BCI implants), u2 (Advance noninvasive interfaces); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.191 | 0.071 | -0.120 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.715 | 0.542 | -0.173 |
| Preference range `max C - min C` (raw nats) | 3.000 | 5.000 | +2.000 |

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
- **Decision maker:** A neurotechnology company or brain-interface developer deciding which modality of the brain translation cycle to advance as access, evidence, and scale change.
- **Preference (`C`):** C = (-2.4, 0.4, 2.6) favors scaled translation: o2 (scaled translation) most preferred, o1 (early human evidence) next, and o0 (access barrier) least preferred; asymmetric magnitudes reflect how costly persistent access barriers are relative to the large payoff of scaled translation.
- **Dynamics (`B`):** B gives each modality a distinct mechanism and risk. u0 delivery medicine opens s0 toward s1 (0.72), advances a subset of s1 to s2 (0.56), but cannot hold broad scale from s2 (s2 0.30, s1 0.56) because delivery is disease-specific. u1 invasive implants carries surgical and reliability risk from s0 (s0 0.68), converts s1 strongly to s2 (0.76) via chronic implants and high-resolution data, and only partly sustains s2 (0.46). u2 noninvasive interfaces is slow from s0 (s0 0.48, s1 0.42), lifts from s1 to s2 (0.54) with AI decoding, and sustains scaled adoption with s2 0.52 and s1 0.40.
- **Prior (`D`):** D = (0.58, 0.27, 0.15) starts mostly in the fortress-closed state with smaller early-evidence and scaled shares, reflecting the essay's premise that the brain has been hard to access and treat.
- **Key tradeoff:** Choosing which modality to advance as the translation cycle matures: delivery medicine opens a closed fortress but cannot sustain broad scale alone, invasive implants convert early human evidence to scaled translation but are risky before human safety data exist, and noninvasive interfaces scale through AI decoding and consumer adoption only after early evidence reduces skepticism.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Fortress closed | Brain access is limited, delivery requires risky procedures, implants are early, and noninvasive decoding faces skepticism; access barriers dominate the readout. |
| 1 | Early human evidence | A modality shows first human target engagement, chronic implants are in human studies, or better AI improves decoding; access barriers can persist for other diseases and modalities. |
| 2 | Scaled translation | A growing wave of shuttled medicines, implants, or consumer interfaces and high-volume brain data unlock fundamental discoveries and restored function. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Access barrier | Reported barriers to brain access; persists in s1 because opening one modality does not open the brain for all diseases, and can be mimicked by early-stage hype. |
| 1 | Early human evidence | Human evidence of target engagement, implant safety, or improved decoding; over-readable from small studies in s0 and continuously generated at s2. |
| 2 | Scaled translation | Scaled clinical or consumer adoption; can be over-read from trial publicity or consumer demos in s1. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Advance brain-delivery medicine | Develop brain shuttles, chemogenetics, and genetic medicines that cross the blood-brain barrier less invasively; best at opening a closed fortress but disease-specific and requires repeat dosing. |
| 1 | Advance invasive BCI implants | Bring chronic implants into more human studies to restore function and collect high-resolution data; converts early evidence to scale but carries surgical and reliability risk from a closed start. |
| 2 | Advance noninvasive interfaces | Improve EEG/MEG decoding, silent-speech, and consumer interfaces with better AI models; slow from a closed fortress, competitive at early evidence, and strongest at sustaining scaled adoption. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Zak Doric's prediction that AI, neural interfaces, and drug delivery will open the brain's fortress and produce a 2027 wave of companies and products: optogenetics and chemogenetics for circuit-specific modulation, brain shuttles that replace repeated spinal taps or neurosurgery with subcutaneous injections (with early human target engagement reported by Arrowhead), shuttled genetic medicines advancing in Alzheimer's and neurodegenerative trials, chronic invasive BCIs from Neuralink, Paradromics, and Synchron restoring function and generating high-resolution human brain data, and noninvasive EEG/MEG decoding improved by AI scaling laws toward consumer telepathy and silent-speech interfaces. The model compresses this portfolio into three translation-maturity states and three modality actions (delivery medicine, invasive implants, noninvasive interfaces); it leaves out modality subfields, clinical trial design, company-specific assets, capital constraints, ethics, and regulatory pathways.

### Modeling choices

- A neurotechnology developer choosing which modality to advance is the decision maker because the source presents multiple technical routes opening access to the brain rather than a single clinical trial decision.
- Three hidden states track translation maturity: fortress closed, early human evidence, and scaled translation, matching the essay's movement from risky access to human evidence to a wave of products and high-volume brain data.
- Observations are an access barrier, early human evidence, and scaled translation; these are noisy because one modality's success does not open access for other diseases and early evidence can be over-read from small studies or publicity.
- The actions are delivery medicine, invasive BCI implants, and noninvasive interfaces, each with a different home stage and risk profile in the source rather than being interchangeable progress levers.
- Preferences rank scaled translation over early human evidence over access barriers; the prior starts mostly closed, the habit prior favors visible delivery and implant data over skeptical noninvasive decoding, and a twelve-step horizon covers an early translation cycle.

### Parameter rationale

- A's authored illustrative confusions encode modality-specific ambiguity: access barrier persists at 0.44 under early human evidence s1 because opening one route does not open the brain for everyone; early evidence remains 0.32 at scaled s2 and can be over-read at 0.28 from closed s0 via preclinical or small-study publicity.
- B gives each modality a distinct causal profile as illustrative priors: delivery medicine opens s0 to s1 at 0.72 but holds only s2 0.30 from s2; invasive implants carry risk from s0 (0.68 stays s0), convert s1 to s2 at 0.76, and sustain s2 0.46; noninvasive interfaces are slow from s0 (0.48 stays s0), lift s1 to s2 at 0.54, and sustain s2 0.52.
- C=(-2.4, 0.4, 2.6) reflects the asymmetric stakes of persistent access barriers and scaled translation; D=(0.58, 0.27, 0.15) starts at the closed fortress; E=(0.35, 0.43, 0.22) encodes habit bias toward delivery and implant data over skeptical noninvasive interfaces. All are hand-set illustrative priors, not fitted estimates.
- The horizon and 3x3x3 lens keep translations comparable across modalities while preserving the source's key point that the right modality depends on maturity stage and carries different failure modes.

### Empirical anchors

- Clinical trial progression, target-engagement biomarkers, and regulatory milestones for shuttled genetic medicines and chemogenetic or optogenetic therapies.
- Numbers of chronic implants placed, surgical and device-reliability adverse events, and high-resolution neural-data yield from human implant studies.
- EEG/MEG and silent-speech decoding accuracy, latency, and generalization across users for noninvasive interfaces, together with consumer adoption measures.
- Procedure burden and access metrics such as lumbar puncture or neurosurgery rates versus subcutaneous dosing, and elapsed time from first human evidence to multi-site scale-up.

### Rival explanations

- One modality, such as brain-shuttle delivery medicine, could scale across many neurological diseases and dominate all maturity stages, making stage-contingent modality sequencing less important than the model suggests.
- Noninvasive decoding or invasive implants could advance faster than the essay's sequence implies, or noninvasive interfaces might prove unable to scale without invasive training data, reversing the modeled s1-to-s2 comparisons.
- Trial economics, manufacturing, and regulatory strategy may drive which modality advances rather than shared translation maturity; the model cannot separate these institutional factors from its three-state translation cycle.

### Policy reading

For a neurotechnology developer or investor, the model implies matching modality to translation maturity: use delivery medicine to open a closed fortress, shift to invasive implants when human evidence and safety data make conversion to scale credible, and sustain scaled translation with noninvasive or consumer interfaces, returning to earlier modalities when noisy readouts pull belief back. It warns against premature invasive risk from a closed state and against expecting one modality to hold every stage. Implications break down if one platform proves broadly general, if safety or manufacturing constraints dominate, or if trial endpoints do not track the modeled maturity states.

### Revision conditions

- Clinical results showing a single delivery or implant modality sustains broad multi-disease scale would require raising its s2 persistence and reducing modality switching.
- Evidence that access barriers fall globally once one modality succeeds, or that early evidence rarely persists at scale, should revise A's confusion probabilities.
- If noninvasive decoding scaling stalls or invasive implant safety improves markedly, revise B's modality-specific risk and conversion entries and revisit C and D.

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

- Coarse 3x3x3 illustrative POMDP of the brain translation cycle, not an empirical forecast of neurotech adoption or a test of the thesis; all probabilities and preferences are hand-set illustrative priors.
- Delivery medicine, invasive implants, noninvasive decoding, chemogenetics, and neuroscience discovery collapse into three states and three actions; company names, the 2026 Nobel Prize, and specific trial expectations from the essay are not represented numerically.
- Each modality is modeled as carrying its own stage-specific risk (delivery disease-specificity, implant surgical and reliability risk, noninvasive skepticism); the matrices are illustrative decision geometry, not clinical evidence about any named company or trial.
- Observation confusions (persistent access barriers, continuous early evidence, hype-driven scale readouts) and transition numbers were authored for the v5 enriched redesign; EU, IG, and EFE behavior depends on these priors and is reported only from generated evidence.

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
