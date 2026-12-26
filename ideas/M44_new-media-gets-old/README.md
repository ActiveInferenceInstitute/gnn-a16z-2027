<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M44 — New media gets old (and that’s a good thing)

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

**Model 44 (M44) — Media-Cycle Position Tracker.** Six-panel evidence figure for the Big Idea “New media gets old (and that’s a good thing)” (Elena Burger; What We Buy, Watch, and Play), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M44/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Emerging format; s1 = Cycle apex; s2 = Democratized and renewed; o0 = Novelty signal; o1 = Apex saturation signal; o2 = Democratization and renewal signal; u0 = Ride the current format; u1 = Explain and democratize; u2 = Recycle and pioneer. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M44.png) · [vector PDF](../../manuscript/figures/models_pdf/M44.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M44/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M44/simulation.json`. Numbers (M44.1)–(M44.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M44

These equations instantiate the shared family definitions for **M44: Media-Cycle Position Tracker** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Emerging format`; `s_1 = Cycle apex`; `s_2 = Democratized and renewed`; `o_0 = Novelty signal`; `o_1 = Apex saturation signal`; `o_2 = Democratization and renewal signal`; `u_0 = Ride the current format`; `u_1 = Explain and democratize`; `u_2 = Recycle and pioneer`

**M44.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Ride the current format`, `Explain and democratize`, and `Recycle and pioneer`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.027255, 0.931214, 0.0415315)
\qquad \text{(M44.1)}
$$

**M44.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.14, 0.7, 0.16)
\qquad \text{(M44.2)}
$$

**M44.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-1.2, -2, 2.8)
\qquad \text{(M44.3)}
$$

**M44.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M44.4)}
$$

**M44.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.46, 0.28, 0.26)
\qquad \text{(M44.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Apex saturation signal” (index 1, C = -2.000); the prior is `D = (0.1400, 0.7000, 0.1600)` and the posterior after that observation is `q0 = (0.0273, 0.9312, 0.0415)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.940. Values are copied from [`evidence/worked_examples/M44.json`](../../evidence/worked_examples/M44.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Ride the current format | (0.122, 0.767, 0.111) | (0.176, 0.661, 0.163) | -1.079 | +0.218 | -0.861 | 0.460 | 1.88e-09 | yes (max \|Δ\| = 1.04e-07) |
| **u1 — Explain and democratize** (selected) | (0.084, 0.295, 0.621) | (0.233, 0.351, 0.415) | +0.181 | +0.245 | +0.426 | 0.280 | 1.0000 | yes (max \|Δ\| = 5.77e-08) |
| u2 — Recycle and pioneer | (0.306, 0.420, 0.273) | (0.320, 0.425, 0.255) | -0.520 | +0.329 | -0.191 | 0.260 | 4.77e-05 | yes (max \|Δ\| = 5.09e-08) |

Highest policy probability at t = 0: u1 — Explain and democratize, `q(π=u1) = 1.0000`, with EU = +0.181, IG = +0.245, and neg-EFE = +0.426 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Explain and democratize (matches highest-probability action: yes). Max |Δneg-EFE| = 1.04e-07; max |Δq(π)| = 2.18e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Explain and democratize”) and observation `o0` (“Novelty signal”), the predicted next state is `p1 = (0.0841, 0.2951, 0.6208)`, the unnormalized update is `(0.0606, 0.0236, 0.1490)`, and the posterior is `q1 = (0.2597, 0.1013, 0.6390)`. PyMDP's committed `simulation.beliefs[1]` is `(0.2597, 0.1013, 0.6390)`, with maximum absolute error 3.03e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The cycle position of a format is hidden — emerging s0, at its apex s1, or democratized and renewed s2 — and the creator only sees noisy novelty o0, saturation o1, and renewal o2 signals. The position is uncertain because revived old forms look novel, timeline ubiquity can be misread as renewal, familiarity reads as saturation, and observations lag the actual cycle turn.

### Epistemic value

Information gain comes from watching how the format's audience and imitator signals respond to positioning moves: explainers reveal whether saturation is really apex and ready to turn, while recycling/pioneering probes whether a next cycle exists; observations are lagged and noisy, so moves that surface saturation versus renewal signals help locate the cycle position before committing.

### Pragmatic value

C=(-1.2, -2.0, 2.8) strongly prefers democratization and renewal o2 over novelty o0 and apex saturation o1. Riding (u0) moves emerging formats toward the apex and keeps saturation locked in, explaining and democratizing (u1) converts apex saturation into renewal (0.64), and recycling and pioneering (u2) sustains renewal (0.58) and seeds a new emerging cycle (0.28).

### Policy reading

Design intent: ride the current format only when a cycle is still emerging s0, explain and democratize when belief favors apex saturation s1, and recycle and pioneer once democratized renewal s2 is believed, backing off when over-explaining or over-riding pulls the format back toward saturation. Observed seed-0 illustrative rollout: observations 102220002101 and actions [1,2,2,2,2,2,2,2,2,1,2,1] with counts u0/ride=0, u1/explain=3, u2/recycle=9 (max single-action share 0.750, preference gain 0.873); all seeds 0-4 pass thresholds in the v5 matrices.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Ride the current format = 0; u1 Explain and democratize = 3; u2 Recycle and pioneer = 9 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.512 |
| Max single-action share | 0.750 |
| Preference gain | +0.873 |
| Mean chosen expected utility (EU) | -0.025 |
| Mean chosen information gain (IG) | 0.261 |
| Mean chosen neg-EFE | 0.237 |
| Policy entropy (normalized mean) | 0.072 |
| Belief entropy, initial → final | 0.270 → 0.875 (reduction -0.605) |
| EFE recomputation max abs error | 2.47e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.750 ≤ 0.8); preference-gain check met (PG +0.873 > 0); EFE-consistency check met (max |Δneg-EFE| 2.47e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 2 |
| Max single-action share (behavioral criterion) | 0.833 (not met) | 0.750 (met) |
| Normalized action entropy | 0.410 | 0.512 |
| Preference gain (raw nats) | +0.067 | +0.873 |
| Mean chosen EU (raw nats) | 0.583 | -0.025 |
| Mean chosen IG | 0.324 | 0.261 |

Per-model analysis: [`evidence/active_inference/M44.json`](../../evidence/active_inference/M44.json). Recomputed from `evidence/models/M44/extracted.json`, `evidence/models/M44/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.512–0.618 (mean 0.560); preference gain +0.873–+1.540 (mean +1.166); max action share 0.583–0.750 (mean 0.683).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 3 / 9 | 2 | 0.512 | +0.873 | 0.750 | met |
| 1 | 0 / 5 / 7 | 2 | 0.618 | +1.073 | 0.583 | met |
| 2 | 0 / 4 / 8 | 2 | 0.579 | +1.140 | 0.667 | met |
| 3 | 0 / 4 / 8 | 2 | 0.579 | +1.206 | 0.667 | met |
| 4 | 0 / 3 / 9 | 2 | 0.512 | +1.540 | 0.750 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Ride the current format | u1 — Explain and democratize | u2 — Recycle and pioneer |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 108 (46.8%) | 123 (53.2%) |
| Best-IG grid points | 0 | 119 | 112 |
| Observed seed-0 action counts | 0 | 3 | 9 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.629); grid-optimal actions: u1 (Explain and democratize), u2 (Recycle and pioneer); observed seed-0 actions: u1 (Explain and democratize), u2 (Recycle and pioneer); unused in seed 0: u0 (Ride the current format); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.020 | 0.182 | +0.162 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.613 | 0.412 | -0.201 |
| Preference range `max C - min C` (raw nats) | 3.400 | 4.800 | +1.400 |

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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An illustrative media creator or programming lead choosing how to position a format in the cycle described by the essay: ride the current format, explain and democratize it, or recycle and pioneer. The source essay is a prediction about media cycles with no named individual actor; this decision maker is an illustrative stand-in for the creators the essay discusses.
- **Preference (`C`):** C=(-1.2, -2.0, 2.8) favors o2 democratization and renewal over o0 novelty over o1 apex saturation, encoding the essay's claim that getting old and democratized is good while apex saturation is the tiresome, hackneyed state.
- **Dynamics (`B`):** B encodes cycle-specific mechanisms with backfires. Riding (u0) grows emerging s0 toward apex s1 (0.64, s0 0.24, s2 0.12), locks in apex saturation from s1 (0.78, s0 0.12, s2 0.10), and re-saturates renewed work from s2 (s1 0.56, s2 0.34, s0 0.10). Explaining and democratizing (u1) accelerates saturation from emerging s0 (s1 0.50, s0 0.20, s2 0.30), converts apex saturation s1 into renewal s2 (0.64, s1 0.28, s0 0.08), and over-explains renewed s2 back toward saturation (s1 0.50, s2 0.40, s0 0.10). Recycling and pioneering (u2) is early from emerging s0 (s0 0.56, s1 0.18, s2 0.26) and apex s1 (s1 0.44, s0 0.30, s2 0.26), while sustaining renewal from s2 (0.58) and seeding the next emerging cycle (s0 0.28, s1 0.14).
- **Prior (`D`):** D=(0.14, 0.70, 0.16) places most mass on apex s1 because the essay predicts 2027 marks the apex of the current new-media cycle, while leaving mass on emerging formats and democratized renewal so the operator must infer whether the turn has already happened.
- **Key tradeoff:** At the apex, exploiting or explaining the current format versus recycling and pioneering the next cycle, and judging when saturation has already turned into democratized renewal; each move has a backfire when applied off-stage: riding re-saturates renewal, explaining accelerates saturation from emerging or over-explains renewal, and recycling is premature while the format is still emerging or at its apex.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Emerging format | A format is still new and scarce, surrounded by myth and not yet explained, imitated, or democratized. |
| 1 | Cycle apex | The format is at the top of the current new-media cycle, saturated, widely imitated, and surrounded by explainers and how-to guides. |
| 2 | Democratized and renewed | The format's mythologies are dead and it is accessible and familiar; old forms are being recycled or a new cycle is beginning to emerge. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Novelty signal | The format appears scarce, sacred, or ivory-tower, with little imitation, or a revived old form looks new again. |
| 1 | Apex saturation signal | The format is everywhere on the timeline and appears in explainers and how-to guides, feeling hackneyed or overexposed. |
| 2 | Democratization and renewal signal | The format feels familiar and accessible, and old or recycled forms are becoming new again. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Ride the current format | Keep exploiting the current new-media playbook; grows an emerging format toward the apex, locks in apex saturation, and re-saturates a renewed format. |
| 1 | Explain and democratize | Publish explainers and how-to guides that make the format more accessible and familiar; converts apex saturation into renewal, accelerates saturation from emerging formats, and over-explains a renewed format back toward saturation. |
| 2 | Recycle and pioneer | Revive an old form or build a next-cycle format, as everything old becomes new again; sustains renewal and seeds a new cycle but is early from emerging or apex states. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

The essay argues that 'old' can mean tiresome or hackneyed, but also that the mythologies around something are dead—meaning it has been democratized and made accessible rather than ivory-tower and sacred, which tech accomplishes by making the unobtainable familiar. It applies this to new media (launch videos, face-to-cam demos, podcasts, newsletters, charposts, ragebait) in which founders tell their own stories; explainers and how-to guides already make the current new-media assembly feel old, media moves in cycles like finance or real estate (with prior examples such as New Journalism and repeated pivots to video), 2027 marks the apex of the current cycle, and everyone then figures out what comes next. The model formalizes an illustrative creator or programming lead positioning a format across hidden emerging, apex, and democratized-renewed states; it compresses historical cycles and platform economics into a three-state process, omits revenue and algorithmic distribution, and treats the open-ended next format through recycling/pioneering transitions.

### Modeling choices

- Decision maker is an illustrative creator or programming lead, because the essay is a prediction about media cycles with no named actor; the stand-in operationalizes cycle positioning choices.
- States emerging, apex, and democratized-renewed capture the rise, saturation, and 'getting old is good' accessibility turn; three states are the minimum to separate scarcity, hackneyed saturation, and renewed familiarity.
- Observations novelty, saturation, and renewal are asymmetric and lagging because revived forms look novel, ubiquity can be misread as successful renewal, and familiarity reads as saturation.
- Actions ride, explain-and-democratize, and recycle-and-pioneer correspond to exploiting the current playbook, publishing explainers/how-to guides, and reviving old or pioneering next formats; B adds off-stage backfires.
- C=(-1.2, -2.0, 2.8) ranks democratized renewal highest, novelty second, and apex saturation worst to encode the essay's claim that getting old is good; D reflects the 2027 apex prediction, E reflects herd riding, and 12 steps allow a cycle turn.

### Parameter rationale

- A entries are authored illustrative priors, never fitted or estimated: emerging s0 emits novelty o0 0.72, saturation o1 0.12, renewal o2 0.16; apex s1 emits o1 0.82, o0 0.08, o2 0.10; renewed s2 emits renewal o2 0.60, novelty o0 0.24, saturation o1 0.16.
- B mechanisms are authored illustrative priors: riding u0 drives s0 to apex s1 .64 (s0 .24, s2 .12), locks s1 in .78 (s0 .12, s2 .10), and re-saturates s2 to s1 .56; explaining u1 accelerates saturation from s0 to s1 .50 (s0 .20, s2 .30), converts s1 to renewal s2 .64 (s1 .28, s0 .08), and over-explains s2 to s1 .50/s2 .40/s0 .10; recycling u2 is early from s0 (.56) and s1 (.44), sustains s2 .58 and seeds s0 .28.
- C=(-1.2, -2.0, 2.8) magnitudes are authored to encode a strong premium on democratic renewal and sharper distaste for hackneyed saturation than for scarce novelty; D=(0.14, 0.70, 0.16) encodes the essay's 2027 apex prediction; E=(0.46, 0.28, 0.26) encodes ride-the-wave habit; all illustrative rather than estimated.
- The 12-step horizon is an authored convenience for a single cycle turn and saturation feedback; it does not represent multi-year industry evolution or simultaneous competing formats.

### Empirical anchors

- Format adoption and imitation curves, timeline/search mention frequency, and audience familiarity or accessibility surveys tracking emerging, saturation, and renewal phases.
- Volume and cadence of explainers and how-to guides for a format, testing whether explaining accelerates saturation from emerging states and over-explains renewed formats.
- Revival indicators such as remakes, old-format re-entry, and 'everything old is new again' coverage, plus audience fatigue or hackneyed-content sentiment.
- Creator earnings, platform algorithm changes, and entry/exit of creators around cycle apex, to test whether media cycles are intrinsic or platform-driven.

### Rival explanations

- Media cycles may be driven mainly by platform algorithms, monetization, and distribution shocks rather than intrinsic mythology death; the model cannot separate algorithm push from audience satiety.
- Formats may not saturate cleanly; niche persistence and continuous adaptation may beat cycle turnover, and a three-state cycle may oversimplify branching or coexisting formats.
- Getting old may benefit audiences while harming creator economics or incumbents; the model's C treats democratized renewal as preferred without a revenue or profit state.

### Policy reading

The policy implies creators and programming leads should ride only while a format is emerging, shift to explainers when apex saturation is believed, and recycle or pioneer once democratized renewal arrives, treating saturation as a cue to prepare the next cycle rather than defend the old playbook. These implications break down if platform algorithms keep saturated formats profitable, if renewal does not actually improve audience access or creator outcomes, if 'what comes next' is genuinely novel rather than recycled, or if explainers do not accelerate familiarity.

### Revision conditions

- If longitudinal format data show no regular saturation-renewal cycles or cycles driven mainly by external platform shocks, add exogenous platform-event states and revise intrinsic B transitions.
- If democratized/renewed formats do not improve audience access or creator outcomes, revise C and the meaning of s2/o2.
- If historical cases show multiple coexisting formats or branching rather than a single apex, expand the state space beyond one cycle position.
- If explainers and how-to guides do not accelerate saturation from emerging states, retune A/B u1 rather than keeping the v5 acceleration mechanism.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `media_format_saturation_signal` | `attention` | Observation of how ubiquitous a media format is on timelines and in explainers, indicating cycle saturation. |
| `format_renewal_signal` | `information` | Observation of format familiarity, democratization, and old-format revival that marks a cycle turn. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `media_cycle_action` | `option` | A signal of whether the media operator rides the current format, explains and democratizes it, or recycles and pioneers a next-cycle format. |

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

- This is a coarse 3x3x3 categorical POMDP, revised in v4/v5 to give riding, explaining, and recycling distinct backfire-prone cycle mechanisms with stronger saturation/renewal stakes; it is not an empirical forecast or a test of the thesis.
- The source essay is a prediction about media cycles and names no decision maker; the creator or programming lead is an illustrative stand-in used to operationalize cycle positioning, not a claim about a specific actor or firm.
- The media cycle is compressed to three states and three actions; historical examples such as New Journalism and repeated pivots to video are not modeled separately, and the essay's open question about what comes next is represented by pioneering transitions.
- Preference ordering treats democratization/renewal as strongly preferred to saturation and novelty, following the essay's claim that getting old is good; matrix entries are illustrative priors, not fitted to media-audience data.
- The v5.0.0 enrichment increases C stakes and makes explaining emerging formats accelerate saturation, while adding a structured scholarship rationale; all reported diagnostics come from seeded illustrative runs and are not empirical measurements.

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
