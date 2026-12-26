<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M44 — New media gets old (and that’s a good thing)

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
| Code | `M44` |
| Number | 44 |
| GNN model name | Media-Cycle Position Tracker |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | New media gets old (and that’s a good thing) |
| Contributors | Elena Burger |
| Contributor team | New Media |
| Source heading | New media gets old (and that’s a good thing) |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--27) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 44 (M44) — Media-Cycle Position Tracker: six-panel evidence figure](../../manuscript/figures/models/M44.png)

**Model 44 (M44) — Media-Cycle Position Tracker.** Six-panel evidence figure for the Big Idea “New media gets old (and that’s a good thing)” (Elena Burger; What We Buy, Watch, and Play), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M44/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (4 action slices u0–u3; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_cycle_stage(3: emerging_format/cycle_apex/democratized_renewed) × s_mythology_access(2: sacred_scarce_myth/democratized_familiar); o0–o5 = joint observations over o_cycle_signal(3: novelty_signal/apex_saturation_signal/democratization_renewal_signal) × o_mythology_clue(2: sacred_or_elite_cue/familiar_accessible_cue); u0 = Ride current format; u1 = Explain and democratize; u2 = Recycle old format; u3 = Pioneer next-cycle format. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M44.png) · [vector PDF](../../manuscript/figures/models_pdf/M44.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M44/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M44/simulation.json`. Numbers (M44.1)–(M44.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M44

These equations instantiate the shared family definitions for **M44: Media-Cycle Position Tracker** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_cycle_stage (Cycle stage, 3 levels)`; `s_mythology_access (Mythology access, 2 levels)`; `o_cycle_signal (Cycle signal, 3 levels)`; `o_mythology_clue (Mythology clue, 2 levels)`; `u_0 = Ride current format`; `u_1 = Explain and democratize`; `u_2 = Recycle old format`; `u_3 = Pioneer next-cycle format`

**M44.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 4 actions are `Ride current format`, `Explain and democratize`, `Recycle old format`, and `Pioneer next-cycle format`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.00390576, 0.0136702, 0.249535, 0.683509, 0.0117173, 0.0376627)
\qquad \text{(M44.1)}
$$

**M44.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.056, 0.084, 0.28, 0.42, 0.064, 0.096)
\qquad \text{(M44.2)}
$$

**M44.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-1.8, 0.3, -2.7, -0.6, 2.1, 4.2)
\qquad \text{(M44.3)}
$$

**M44.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M44.4)}
$$

**M44.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{3} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.4, 0.24, 0.2, 0.16)
\qquad \text{(M44.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o3` — “apex_saturation_signal × familiar_accessible_cue” (index 3, C = -0.600); the prior is `D = (0.0560, 0.0840, 0.2800, 0.4200, 0.0640, 0.0960)` and the posterior after that observation is `q0 = (0.0039, 0.0137, 0.2495, 0.6835, 0.0117, 0.0377)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.264. Values are copied from [`evidence/worked_examples/M44.json`](../../evidence/worked_examples/M44.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Ride current format | (0.046, 0.075, 0.292, 0.475, 0.043, 0.070) | (0.081, 0.085, 0.220, 0.447, 0.053, 0.114) | -0.391 | +0.297 | -0.094 | 0.400 | 4.15e-12 | yes (max \|Δ\| = 3.86e-08) |
| **u1 — Explain and democratize** (selected) | (0.013, 0.070, 0.048, 0.247, 0.101, 0.521) | (0.059, 0.129, 0.084, 0.281, 0.077, 0.370) | +1.253 | +0.323 | +1.576 | 0.240 | 1.0000 | yes (max \|Δ\| = 1.53e-07) |
| u2 — Recycle old format | (0.129, 0.169, 0.175, 0.230, 0.128, 0.168) | (0.166, 0.141, 0.150, 0.271, 0.087, 0.186) | +0.138 | +0.428 | +0.566 | 0.200 | 8.01e-08 | yes (max \|Δ\| = 1.14e-08) |
| u3 — Pioneer next-cycle format | (0.152, 0.171, 0.164, 0.184, 0.154, 0.174) | (0.183, 0.148, 0.141, 0.240, 0.095, 0.194) | +0.203 | +0.426 | +0.629 | 0.160 | 1.75e-07 | yes (max \|Δ\| = 2.13e-08) |

Highest policy probability at t = 0: u1 — Explain and democratize, `q(π=u1) = 1.0000`, with EU = +1.253, IG = +0.323, and neg-EFE = +1.576 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Explain and democratize (matches highest-probability action: yes). Max |Δneg-EFE| = 1.53e-07; max |Δq(π)| = 1.68e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Explain and democratize”) and observation `o0` (“novelty_signal × sacred_or_elite_cue”), the predicted next state is `p1 = (0.0135, 0.0696, 0.0478, 0.2469, 0.1012, 0.5210)`, the unnormalized update is `(0.0080, 0.0239, 0.0026, 0.0030, 0.0130, 0.0083)`, and the posterior is `q1 = (0.1359, 0.4064, 0.0439, 0.0504, 0.2216, 0.1418)`. PyMDP's committed `simulation.beliefs[1]` is `(0.1359, 0.4064, 0.0439, 0.0504, 0.2216, 0.1418)`, with maximum absolute error 1.06e-07 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The creator cannot observe s_cycle_stage (emerging/apex/renewed) or s_mythology_access (sacred/familiar); it must infer both from noisy cycle signals and cultural-access clues where revived forms look novel, ubiquity looks renewed, and familiarity reads as saturation.

### Epistemic value

Information gain comes from watching audience, imitator, and explainer responses to positioning moves: explainers reveal whether saturation is really apex and ready to turn, while recycling/pioneering probes whether a next cycle or revival is viable.

### Pragmatic value

C strongly rewards democratization renewal, moderately values novelty, and penalizes saturation; explaining converts apex saturation into renewal, recycling/pioneering sustains renewal and seeds the next emerging cycle, and democratization moves mythology toward familiar accessibility.

### Policy reading

The policy implies creators should ride emerging formats, explain at apex, and recycle or pioneer toward renewal, treating saturation as a cue to prepare the next cycle rather than defend old playbooks. These implications break down if platform algorithms keep saturated formats profitable, if renewal does not improve audience access or creator outcomes, if "what comes next" is genuinely novel, or if explainers do not accelerate familiarity.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Ride current format = 0; u1 Explain and democratize = 8; u2 Recycle old format = 4; u3 Pioneer next-cycle format = 0 |
| Distinct actions (of 4, descriptive) | 2 |
| Normalized action entropy | 0.459 |
| Max single-action share | 0.667 |
| Preference gain | +0.864 |
| Mean chosen expected utility (EU) | 0.866 |
| Mean chosen information gain (IG) | 0.362 |
| Mean chosen neg-EFE | 1.228 |
| Policy entropy (normalized mean) | 0.123 |
| Belief entropy, initial → final | 0.481 → 0.490 (reduction -0.009) |
| EFE recomputation max abs error | 4.42e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.667 ≤ 0.8); preference-gain check met (PG +0.864 > 0); EFE-consistency check met (max |Δneg-EFE| 4.42e-07 ≤ 0.01); distinct-actions descriptive = 2/4 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 4) | 2 | 2 |
| Max single-action share (behavioral criterion) | 0.833 (not met) | 0.667 (met) |
| Normalized action entropy | 0.410 | 0.459 |
| Preference gain (raw nats) | +0.067 | +0.864 |
| Mean chosen EU (raw nats) | 0.583 | 0.866 |
| Mean chosen IG | 0.324 | 0.362 |

Per-model analysis: [`evidence/active_inference/M44.json`](../../evidence/active_inference/M44.json). Recomputed from `evidence/models/M44/extracted.json`, `evidence/models/M44/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.459–0.490 (mean 0.471); preference gain +0.589–+2.089 (mean +1.239); max action share 0.583–0.667 (mean 0.633).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 8 / 4 / 0 | 2 | 0.459 | +0.864 | 0.667 | met |
| 1 | 0 / 8 / 4 / 0 | 2 | 0.459 | +1.389 | 0.667 | met |
| 2 | 0 / 4 / 8 / 0 | 2 | 0.459 | +1.264 | 0.667 | met |
| 3 | 0 / 7 / 5 / 0 | 2 | 0.490 | +0.589 | 0.583 | met |
| 4 | 0 / 5 / 7 / 0 | 2 | 0.490 | +2.089 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Ride current format | u1 — Explain and democratize | u2 — Recycle old format | u3 — Pioneer next-cycle format |
| --- | ---: | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 205 (88.7%) | 26 (11.3%) | 0 (0.0%) |
| Best-IG grid points | 1 | 3 | 146 | 81 |
| Observed seed-0 action counts | 0 | 8 | 4 | 0 |

`n_optimal_actions = 2/4` (normalized simplex action entropy 0.254); grid-optimal actions: u1 (Explain and democratize), u2 (Recycle old format); observed seed-0 actions: u1 (Explain and democratize), u2 (Recycle old format); unused in seed 0: u0 (Ride current format), u3 (Pioneer next-cycle format); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 2 of 4 actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.020 | 0.125 | +0.106 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.613 | 0.517 | -0.096 |
| Preference range `max C - min C` (raw nats) | 3.400 | 6.900 | +3.500 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Media moves through cycles like finance or fashion: new media gets old when its mythologies die and its tools are democratized, and 2027 will mark the apex of the current new media cycle.

### Request or prediction

The essay predicts that 2027 will mark the apex of the current new media cycle, after which the cycle turns, the old becomes new again, and everyone figures out what comes next.

### Source excerpt

> The takeaway is that media, like finance, real estate, politics, and fashion, is subject to cycles. 2027 will mark the apex of the current new media cycle.

Source: [New media gets old (and that’s a good thing)](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--27) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. New media formats spread across timelines and become familiar as explainers and how-to guides teach people how to make them.
2. Familiarity kills the mythologies around a format, making it feel old and democratized rather than sacred or ivory-tower.
3. Getting old is good because it means the format is more accessible and less exclusive, even though it also means saturation.
4. Media history cycles through saturation and revival, as with repeated pivots to video and older forms such as New Journalism.
5. The current new media cycle reaches its apex in 2027, and the next turn is left for people to discover.

### Bottleneck

Reading the cycle position correctly and deciding how to act as the current new media format reaches its apex and saturates; the essay deliberately leaves what comes next open.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** An illustrative media creator or programming lead positions a format through a media cycle.
- **Preference (`C`, modality log-preferences):** C_cycle_signal=(-1.1, -2.0, 2.8) ranks democratization_renewal_signal highest, novelty_signal second, apex_saturation_signal worst; C_mythology_clue=(-0.7, 1.4) prefers familiar_accessible_cue, reflecting that getting old is good.
- **Dynamics (`B`, factor transitions):** B_cycle_stage (size 3): ride u0 grows emerging to apex 0.64, locks apex 0.78 and re-saturates renewed to apex 0.56; explain u1 accelerates saturation from emerging 0.50, converts apex to renewal 0.64, and over-explains renewed back to saturation 0.50; recycle u2 sustains renewed 0.62 and pulls emerging/apex partly toward renewal 0.24/0.28; pioneer u3 sustains renewed 0.50 and seeds new emerging cycle 0.34 from renewed and 0.32 from apex. B_mythology_access (size 2): explaining democratizes strongly (rule/familiar holds 0.72 from sacred, 0.88 from familiar), riding preserves sacredness more (0.66), while recycling/pioneering partly re-enchant sacredness (0.42/0.50 from familiar).
- **Prior (`D`, factor priors):** D_cycle_stage=(0.14, 0.70, 0.16) places most mass on cycle_apex because the essay predicts 2027 is the apex; D_mythology_access=(0.40, 0.60) starts slightly more democratized/familiar than sacred, giving joint prior concentrated on apex/familiar states.
- **Habit (`E`, action prior):** E=(0.40, 0.24, 0.20, 0.16) favors riding and explaining the current format over recycling or pioneering, reflecting creator herd momentum.
- **Key tradeoff:** At the apex, exploiting or explaining the current format versus recycling an old form or pioneering the next cycle; each move has off-stage backfires: riding re-saturates renewal, explaining accelerates saturation from emerging or over-explains renewal, and recycling/pioneering is early from apex or emerging states.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_cycle_stage` | Cycle stage | 3 | emerging_format / cycle_apex / democratized_renewed | Position in the media cycle: an emerging scarce format, the saturated hackneyed apex, or democratized/renewed media where old forms feel new again. |
| 1 | `s_mythology_access` | Mythology access | 2 | sacred_scarce_myth / democratized_familiar | Whether a format retains sacred/elite mythology or has had its mythologies killed by familiarity and democratization, making it accessible. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_cycle_signal` | Cycle signal | 3 | novelty_signal / apex_saturation_signal / democratization_renewal_signal | Observed cycle cue: scarcity/novelty, ubiquitous saturation/explainers, or democratized renewal and old-forms-as-new. |
| 1 | `o_mythology_clue` | Mythology clue | 2 | sacred_or_elite_cue / familiar_accessible_cue | Observed cultural-access cue: sacred/elite/ivory-tower aura versus familiar, accessible, democratized familiarity. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Mythology death / democratization | `state_mechanism` | Getting old means the mythologies around a thing are dead, making it democratized, accessible, and less ivory-tower or sacred, which the essay treats as good. | Mapped to s_mythology_access (sacred_scarce_myth vs democratized_familiar) and C_mythology_clue preference for familiar accessibility. |
| Explainer and how-to-guide wave | `feedback` | Explainers and how-to guides spread formats across timelines and make them feel familiar and old, driving apex saturation and renewal. | Action u1 explain and democratize in B_cycle_stage/B_mythology_access: converts apex to renewal, accelerates saturation from emerging, over-explains renewed. |
| 2027 cycle apex threshold | `threshold` | The essay predicts 2027 marks the apex of the current new-media cycle, after which the cycle turns and everyone figures out what comes next. | Encoded in D_cycle_stage=(0.14,0.70,0.16) concentrating prior on cycle_apex; horizon 12 tracks the turn. |
| Revival recycling loop | `feedback` | Everything old is inevitably new again; recycled forms can look novel and carry renewed accessibility while re-enchanting some mythology. | Action u2 recycle old format moves renewed toward renewal 0.62 and partly sacred 0.42; A_cycle_signal renewed emits novelty 0.24. |
| Platform algorithm and distribution | `constraint` | Media cycles may be amplified or distorted by platform algorithms and monetization, an alternative driver not endogenous to intrinsic mythology. | Only implicit in A_cycle_signal ambiguity and observational noise; not a separate factor in this two-factor model. |
| Creator herd momentum | `incentive` | Creators ride formats that are working, creating inertia at apex and making recycling/pioneering feel early before the turn. | Encoded in E=(0.40,0.24,0.20,0.16) favoring ride/explain and in B_cycle_stage u0/u1 churn. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Ride current format | Exploit the current playbook; grows emerging formats toward apex, locks in saturation at apex, and re-saturates renewed work. |
| 1 | Explain and democratize | Publish explainers and how-to guides; converts apex saturation into renewed accessibility but accelerates saturation from emerging formats and over-explains renewal. |
| 2 | Recycle old format | Revive an old form as new again; sustains renewal from renewed states but is early from emerging/apex and partly re-enchants sacredness. |
| 3 | Pioneer next-cycle format | Invent a next-cycle format; sustains renewal and seeds a new emerging cycle but fragments attention when applied from apex or early states. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

The essay reinterprets getting old as mythologies dying so a format becomes democratized, accessible, and familiar rather than ivory-tower or sacred; tech makes the unobtainable familiar. It describes new media (launch videos, demos, podcasts, newsletters, charposts, ragebait) where founders tell their stories, explains how explainers and how-to guides make formats feel old, notes media cycles like finance or real estate with precedents such as New Journalism and repeated pivots to video, and predicts 2027 marks the current cycle's apex before everyone figures out what comes next. The factored model separates cycle stage from mythology accessibility and cycle signals from cultural-access clues, adds recycle and pioneer as distinct actions, and omits platform algorithm economics, revenue, and multi-format coexistence.

### Modeling choices

- Decision maker is an illustrative creator or programming lead because the essay is a prediction about media cycles with no named actor; the stand-in operationalizes positioning choices.
- Exactly two state factors separate cycle position (s_cycle_stage: emerging_format/cycle_apex/democratized_renewed) from cultural mythology access (s_mythology_access: sacred_scarce_myth/democratized_familiar), giving 6 joint states that distinguish saturation from democratized accessibility.
- Two observation modalities separate cycle signals (o_cycle_signal: novelty_signal/apex_saturation_signal/democratization_renewal_signal) from mythology clues (o_mythology_clue: sacred_or_elite_cue/familiar_accessible_cue), with A conditionals depending on both factors.
- Four actions separate riding, explaining/democratizing, recycling old formats, and pioneering next-cycle formats, matching the essay's cycle turn and revival ideas.
- C ranks democratization renewal highest, novelty second, and saturation worst, with familiar accessibility preferred; D reflects the 2027 apex prediction; E encodes herd riding; 12 steps allow a cycle turn.

### Parameter rationale

- A_cycle_signal and A_mythology_clue are authored illustrative priors, never fitted: emerging/sacred emits novelty 0.78 and sacred cue 0.76; apex/familiar emits saturation 0.84 and familiar cue 0.80; renewed/familiar emits renewal 0.66, novelty 0.16 and familiar cue 0.90.
- B_cycle_stage and B_mythology_access are authored illustrative priors: ride locks apex 0.78 and re-saturates renewed 0.56; explain converts apex to renewal 0.64 but accelerates saturation from emerging 0.50 and over-explains renewed 0.50; recycle sustains renewed 0.62; pioneer sustains renewed 0.50 and seeds emerging 0.34/0.32; explain democratizes familiarity 0.72/0.88 while recycle/pioneer partly re-enchant sacredness.
- C_cycle_signal=(-1.1,-2.0,2.8) and C_mythology_clue=(-0.7,1.4) encode the essay's claim that getting old/democratized is good and apex saturation hackneyed; D_cycle_stage=(0.14,0.70,0.16) encodes the 2027 apex prediction; E=(0.40,0.24,0.20,0.16) encodes herd habits; all illustrative rather than estimated.
- The 12-step horizon is an authored convenience for a single cycle turn; it does not model long multi-year format evolution or coexisting formats.

### Empirical anchors

- Format adoption and imitation curves, timeline/search mention frequency, and audience familiarity or accessibility surveys across cycle phases.
- Volume and cadence of explainers and how-to guides for a format, testing whether explaining accelerates saturation and over-explains renewal.
- Revival indicators such as remakes, old-format re-entry, and "old is new again" coverage, plus audience fatigue or hackneyed-content sentiment.
- Creator earnings, platform algorithm changes, and creator entry/exit around cycle apex, testing intrinsic versus platform-driven cycles.

### Rival explanations

- Media cycles may be driven mainly by platform algorithms, monetization, and distribution shocks rather than intrinsic mythology death; the model cannot separate algorithm push from audience satiety.
- Formats may persist in niches and adapt continuously rather than saturate cleanly; a two-factor cycle model oversimplifies branching or coexisting formats.
- Getting old may benefit audiences while hurting creator economics or incumbents; the model treats democratized renewal as preferred without a revenue or profit factor.

### Policy reading

The policy implies creators should ride emerging formats, explain at apex, and recycle or pioneer toward renewal, treating saturation as a cue to prepare the next cycle rather than defend old playbooks. These implications break down if platform algorithms keep saturated formats profitable, if renewal does not improve audience access or creator outcomes, if "what comes next" is genuinely novel, or if explainers do not accelerate familiarity.

### Revision conditions

- If longitudinal format data show no regular saturation-renewal cycles or cycles driven mainly by external platform shocks, add platform-event factors and revise B.
- If democratized/renewed formats do not improve audience access or creator outcomes, revise C and s2/o2 semantics.
- If historical cases show branching or coexisting formats, expand beyond one cycle position.
- If explainers do not accelerate saturation, retune A/B instead of keeping the current explainer acceleration mechanism.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `media_format_saturation_signal` | `attention` | Observation of how ubiquitous a media format is on timelines and in explainers, indicating cycle saturation. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |
| `format_renewal_signal` | `information` | Observation of format familiarity, democratization, and old-format revival that marks a cycle turn. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `media_cycle_action` | `option` | A signal of whether the media operator rides the current format, explains and democratizes it, or recycles and pioneers a next-cycle format. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, the current new media format shows apex saturation by 2027, followed by measurable democratization and evidence that old or recycled formats re-enter the cycle.
- **Failure signal:** If tested, the current new media format keeps growing without saturation or cycle turn after 2027, or its maturation does not coincide with greater accessibility.
- **Observable metrics:**
  - share of new-media creators using a given format
  - volume of explainers and how-to guides for the format
  - timeline ubiquity or mentions of the format
  - rate of revival of prior media formats
  - audience familiarity or access with the format

## Assumptions and limits

- This is an illustrative factored categorical POMDP with exactly two state factors (joint states 6) and two observation modalities (joint observations 6), not a 3x3x3 model; it is a coarse formalization, not an empirical forecast or test of the thesis.
- Matrix entries are explicit authored illustrative priors chosen to encode the source's qualitative mechanisms and stakes, not fitted or estimated parameters from field data.
- The two-factor structure compresses several real mechanisms into levels and custom_elements; omitted feedback loops, institutions, and strategic actors are documented in custom_elements and scholarship.rival_explanations.
- All reported seed-0 rollout traces, action counts, preference gains, and multi-seed diagnostics come from seeded illustrative simulations of this model, not empirical measurements.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M44/extracted.json`](../../evidence/models/M44/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M44/simulation.json`](../../evidence/models/M44/simulation.json)
- Model evidence summary: [`evidence/models/M44/summary.json`](../../evidence/models/M44/summary.json)
- Active-inference analysis: [`evidence/active_inference/M44.json`](../../evidence/active_inference/M44.json)
- Worked two-step example: [`evidence/worked_examples/M44.json`](../../evidence/worked_examples/M44.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
