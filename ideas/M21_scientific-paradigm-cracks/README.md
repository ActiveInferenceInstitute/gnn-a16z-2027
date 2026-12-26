<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M21 — Cracks in the scientific paradigm begin to show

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
| Code | `M21` |
| Number | 21 |
| GNN model name | Anomaly-Replication Paradigm Probe |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Life, Reengineered |
| Title | Cracks in the scientific paradigm begin to show |
| Contributors | Tom Hollands |
| Contributor team | New Media |
| Source heading | Tom Hollands, New Media: Cracks in the scientific paradigm begin to show |
| Source | [source anchor](https://www.a16z.news/i/229501557/tom-hollands-new-media-cracks-in-the-scientific-paradigm-begin-to-show) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 21 (M21) — Anomaly-Replication Paradigm Probe: six-panel evidence figure](../../manuscript/figures/models/M21.png)

**Model 21 (M21) — Anomaly-Replication Paradigm Probe.** Six-panel evidence figure for the Big Idea “Cracks in the scientific paradigm begin to show” (Tom Hollands; Life, Reengineered), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M21/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_epistemic_status(3: dismissed_fringe/replicated_contested/paradigm_crack) × s_evidence_context(4: single_lab_accommodated/single_lab_theory_strained/multi_lab_accommodated/multi_lab_theory_strained); o0–o5 = joint observations over o_replication_signal(3: dismissible_claim/replication_in_progress/firm_replicated_result) × o_theory_pressure(2: domesticated_explanation/unreconciled_tension); u0 = Dismiss as fringe; u1 = Attempt independent replication; u2 = Seek theoretical reconciliation. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M21.png) · [vector PDF](../../manuscript/figures/models_pdf/M21.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M21/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M21/simulation.json`. Numbers (M21.1)–(M21.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M21

These equations instantiate the shared family definitions for **M21: Anomaly-Replication Paradigm Probe** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_epistemic_status (Anomaly epistemic status, 3 levels)`; `s_evidence_context (Replication depth and theory-tension context, 4 levels)`; `o_replication_signal (Replication readout, 3 levels)`; `o_theory_pressure (Theory-pressure readout, 2 levels)`; `u_0 = Dismiss as fringe`; `u_1 = Attempt independent replication`; `u_2 = Seek theoretical reconciliation`

**M21.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Dismiss as fringe`, `Attempt independent replication`, and `Seek theoretical reconciliation`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.1449, 0.3382, 0.1394, \ldots, 0.001952, 0.001871) \;[12 entries]
\qquad \text{(M21.1)}
$$

**M21.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.2693, 0.1795, 0.1387, \ldots, 0.0204, 0.0136) \;[12 entries]
\qquad \text{(M21.2)}
$$

**M21.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.4, -0.9, -0.55, 0.95, 0.9, 2.4)
\qquad \text{(M21.3)}
$$

**M21.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M21.4)}
$$

**M21.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.46, 0.32, 0.22)
\qquad \text{(M21.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “dismissible_claim × unreconciled_tension” (index 1, C = -0.900); the prior is `D = (0.2693, 0.1795, 0.1387, 0.0925, 0.0871, 0.0581, 0.0449, 0.0299, 0.0396, 0.0264, 0.0204, 0.0136)` and the posterior after that observation is `q0 = (0.1449, 0.3382, 0.1394, 0.2091, 0.0417, 0.0538, 0.0236, 0.0265, 0.0092, 0.0097, 0.0020, 0.0019)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.506. Values are copied from [`evidence/worked_examples/M21.json`](../../evidence/worked_examples/M21.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Dismiss as fringe | (0.381, 0.217, 0.136, 0.076, 0.064, 0.036, 0.022, 0.012, 0.027, 0.015, 0.009, 0.005) | (0.369, 0.137, 0.220, 0.100, 0.102, 0.071) | -0.771 | +0.170 | -0.601 | 0.460 | 1.91e-08 | yes (max \|Δ\| = 8.68e-08) |
| **u1 — Attempt independent replication** (selected) | (0.046, 0.054, 0.091, 0.106, 0.078, 0.090, 0.152, 0.174, 0.033, 0.038, 0.064, 0.073) | (0.150, 0.114, 0.173, 0.204, 0.137, 0.223) | +0.295 | +0.233 | +0.528 | 0.320 | 0.9385 | yes (max \|Δ\| = 1.34e-07) |
| u2 — Seek theoretical reconciliation | (0.110, 0.151, 0.063, 0.086, 0.086, 0.117, 0.049, 0.065, 0.076, 0.100, 0.042, 0.055) | (0.191, 0.120, 0.177, 0.184, 0.125, 0.203) | +0.109 | +0.272 | +0.381 | 0.220 | 0.0615 | yes (max \|Δ\| = 5.18e-08) |

Highest policy probability at t = 0: u1 — Attempt independent replication, `q(π=u1) = 0.9385`, with EU = +0.295, IG = +0.233, and neg-EFE = +0.528 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Attempt independent replication (matches highest-probability action: yes). Max |Δneg-EFE| = 8.68e-08; max |Δq(π)| = 1.34e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Attempt independent replication”) and observation `o0` (“dismissible_claim × domesticated_explanation”), the predicted next state is `p1 = (0.0462, 0.0542, 0.0915, 0.1057, 0.0776, 0.0901, 0.1520, 0.1743, 0.0333, 0.0381, 0.0643, 0.0727)`, the unnormalized update is `(0.0244, 0.0189, 0.0389, 0.0272, 0.0106, 0.0069, 0.0136, 0.0072, 0.0010, 0.0004, 0.0005, 0.0001)`, and the posterior is `q1 = (0.1630, 0.1260, 0.2601, 0.1820, 0.0705, 0.0458, 0.0910, 0.0484, 0.0064, 0.0027, 0.0031, 0.0008)`. PyMDP's committed `simulation.beliefs[1]` is `(0.1630, 0.1260, 0.2601, 0.1820, 0.0705, 0.0458, 0.0910, 0.0484, 0.0064, 0.0027, 0.0031, 0.0008)`, with maximum absolute error 5.47e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The research lead must infer whether an anomaly is dismissed_fringe, replicated_contested, or a paradigm_crack and whether its evidence context is single-lab or multi-lab and theory-accommodated or strained, from noisy o_replication_signal and o_theory_pressure readouts. Fringe reports can look positive, failed replications look dismissible, and even cracks remain contested.

### Epistemic value

Independent replication is the central probe from dismissed fringe because it spreads outcomes across failed, ongoing, and firm results and builds multi-lab depth; theory reconciliation is more diagnostic once a replicated result exists because it tests whether the finding resists existing explanation. Exact IG and EFE values are generated from the committed matrices.

### Pragmatic value

C_replication_signal=(-1.8, 0.05, 1.5) prefers firm replicated results over replication in progress over dismissible claims, and C_theory_pressure=(-0.6, 0.9) prefers unreconciled tension. Replication moves fringe toward ongoing and firm results, theory work converts replicated results into paradigm cracks, and dismissal drives mass toward dismissible claims.

### Policy reading

The contingent policy should replicate when dismissed_fringe and single-lab/accommodated context dominate, turn to theoretical reconciliation when replicated_contested results strain theory, and return to replication to sustain a contested paradigm_crack rather than letting theory work domesticate it; dismissal is paradigm-protective bias. Noisy replication signals switch belief between contested and crack states; implications break down if candidate claims lack testable content or replication is methodologically biased, and exact traces and metrics come from generated evidence.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 20 steps |
| Action counts (seed 0) | u0 Dismiss as fringe = 0; u1 Attempt independent replication = 9; u2 Seek theoretical reconciliation = 11 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.626 |
| Max single-action share | 0.550 |
| Preference gain | +0.836 |
| Mean chosen expected utility (EU) | 0.571 |
| Mean chosen information gain (IG) | 0.236 |
| Mean chosen neg-EFE | 0.806 |
| Policy entropy (normalized mean) | 0.533 |
| Belief entropy, initial → final | 0.738 → 0.873 (reduction -0.134) |
| EFE recomputation max abs error | 2.87e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.550 ≤ 0.8); preference-gain check met (PG +0.836 > 0); EFE-consistency check met (max |Δneg-EFE| 2.87e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.550 (met) |
| Normalized action entropy | 0.000 | 0.626 |
| Preference gain (raw nats) | +1.387 | +0.836 |
| Mean chosen EU (raw nats) | 1.146 | 0.571 |
| Mean chosen IG | 0.192 | 0.236 |

Per-model analysis: [`evidence/active_inference/M21.json`](../../evidence/active_inference/M21.json). Recomputed from `evidence/models/M21/extracted.json`, `evidence/models/M21/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.589–0.631 (mean 0.621); preference gain +0.836–+1.784 (mean +1.229); max action share 0.500–0.650 (mean 0.550).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 9 / 11 | 2 | 0.626 | +0.836 | 0.550 | met |
| 1 | 0 / 11 / 9 | 2 | 0.626 | +1.199 | 0.550 | met |
| 2 | 0 / 13 / 7 | 2 | 0.589 | +1.339 | 0.650 | met |
| 3 | 0 / 10 / 10 | 2 | 0.631 | +0.989 | 0.500 | met |
| 4 | 0 / 10 / 10 | 2 | 0.631 | +1.784 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Dismiss as fringe | u1 — Attempt independent replication | u2 — Seek theoretical reconciliation |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 164 (71.0%) | 67 (29.0%) |
| Best-IG grid points | 33 | 0 | 198 |
| Observed seed-0 action counts | 0 | 9 | 11 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.548); grid-optimal actions: u1 (Attempt independent replication), u2 (Seek theoretical reconciliation); observed seed-0 actions: u1 (Attempt independent replication), u2 (Seek theoretical reconciliation); unused in seed 0: u0 (Dismiss as fringe); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 2 of 3 actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.347 | 0.174 | -0.172 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.787 | 0.619 | -0.168 |
| Preference range `max C - min C` (raw nats) | 4.000 | 4.800 | +0.800 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

The current scientific paradigm of the Standard Model, general relativity, and a reductionist outlook has passed exacting tests but does not fit into one complete account of nature, and in 2027 unusual claims will become firm experimental results through independent replication and force new theories.

### Request or prediction

Hollands predicts that in 2027 some observations now dismissed as fringe will be independently replicated, draw serious scientific and media attention, and resist existing explanations, beginning a paradigm shift like the one special relativity brought about.

### Source excerpt

> I think 2027 will be the year cracks in the current scientific paradigm begin to show.

Source: [Tom Hollands, New Media: Cracks in the scientific paradigm begin to show](https://www.a16z.news/i/229501557/tom-hollands-new-media-cracks-in-the-scientific-paradigm-begin-to-show) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. The current paradigm combines the Standard Model and general relativity with a reductionist outlook yet leaves empirical data unreconciled with theory.
2. Clues come from observations now dismissed as fringe, such as candidate flashes in pre-Sputnik sky photographs, the Baltic Sea anomaly, and reported telepathy involving nonspeaking autistic people.
3. Independent replication turns some unusual claims into firm experimental results.
4. Replicated results that resist existing explanations draw serious attention and force new theories to account for them, starting a paradigm shift.

### Bottleneck

The binding constraint is independent replication: unusual claims remain fringe until multiple independent experiments confirm them as firm results, and only then can they resist existing explanations and force theoretical revision.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** A scientific community lead or research program director deciding how to treat an anomalous observation that current scientific theory cannot explain, given replication depth and theoretical tension.
- **Preference (`C`, modality log-preferences):** C_replication_signal ranks firm_replicated_result over replication_in_progress over dismissible_claim, while C_theory_pressure ranks unreconciled_tension over domesticated_explanation. Additive preferences reward firm replicated anomalies that strain existing theory. Exact modality vectors: C_replication_signal=(-1.8, 0.05, 1.5), C_theory_pressure=(-0.6, 0.9); the joint preference C(o) is the sum across modalities.
- **Dynamics (`B`, factor transitions):** Dismissal u0 collapses all states toward dismissed_fringe; independent replication u1 moves fringe toward in-progress and firm results, strengthens replicated results toward a crack while leaving contestation, and reopens contestation at a crack; theoretical reconciliation u2 is speculative from fringe, crystallizes a replicated result into a paradigm crack, and can backslide or domesticate an established crack. B_evidence_context tracks replication depth and theory tension under each action. Exact action-conditioned factor transitions: B_epistemic_status u0 (Dismiss as fringe): dismissed_fringe->dismissed_fringe 0.86, replicated_contested->dismissed_fringe 0.58, paradigm_crack->dismissed_fringe 0.46. B_epistemic_status u1 (Attempt independent replication): dismissed_fringe->replicated_contested 0.5, replicated_contested->paradigm_crack 0.48, paradigm_crack->replicated_contested 0.62. B_epistemic_status u2 (Seek theoretical reconciliation): dismissed_fringe->dismissed_fringe 0.48, replicated_contested->paradigm_crack 0.8, paradigm_crack->replicated_contested 0.48. B_evidence_context u0 (Dismiss as fringe): single_lab_accommodated->single_lab_accommodated 0.6396, single_lab_theory_strained->single_lab_accommodated 0.4592, multi_lab_accommodated->single_lab_accommodated 0.4836, multi_lab_theory_strained->single_lab_accommodated 0.3472. B_evidence_context u1 (Attempt independent replication): single_lab_accommodated->multi_lab_accommodated 0.3364, single_lab_theory_strained->multi_lab_theory_strained 0.348, multi_lab_accommodated->multi_lab_accommodated 0.4524, multi_lab_theory_strained->multi_lab_theory_strained 0.468. B_evidence_context u2 (Seek theoretical reconciliation): single_lab_accommodated->single_lab_accommodated 0.4176, single_lab_theory_strained->single_lab_theory_strained 0.4752, multi_lab_accommodated->single_lab_accommodated 0.3016, multi_lab_theory_strained->single_lab_theory_strained 0.3432.
- **Prior (`D`, factor priors):** The epistemic-status prior starts mostly dismissed_fringe with smaller replicated and crack shares; the evidence-context prior starts most heavily in single-lab and theory-accommodated contexts, matching the essay's claim that candidate clues are currently dismissed. Exact factor priors: D_epistemic_status=(0.68, 0.22, 0.1), D_evidence_context=(0.396, 0.264, 0.204, 0.136).
- **Habit (`E`, action prior):** The habit prior favors dismissing anomalies, then independent replication, then theoretical reconciliation. Exact habit vector over actions: E=(0.46, 0.32, 0.22).
- **Key tradeoff:** Protecting normal science by dismissing unusual claims versus spending resources on independent replication and theory work; replication is the binding constraint that turns fringe claims into firm results, theory work only converts replicated results into paradigm cracks when evidence exists, and reconciling an established crack can backslide or domesticate it.
- **Horizon:** 20 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_epistemic_status` | Anomaly epistemic status | 3 | dismissed_fringe / replicated_contested / paradigm_crack | Anomaly epistemic status: dismissed_fringe, replicated_contested, or paradigm_crack that resists existing explanations. |
| 1 | `s_evidence_context` | Replication depth and theory-tension context | 4 | single_lab_accommodated / single_lab_theory_strained / multi_lab_accommodated / multi_lab_theory_strained | Combined replication depth and theory-tension context in four levels: single-lab or multi-lab independent replication crossed with theory accommodated or strained. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_replication_signal` | Replication readout | 3 | dismissible_claim / replication_in_progress / firm_replicated_result | Noisy replication readout across dismissible_claim, replication_in_progress, and firm_replicated_result; fringe reports can look positive and firm cracks remain contested. |
| 1 | `o_theory_pressure` | Theory-pressure readout | 2 | domesticated_explanation / unreconciled_tension | Noisy theory-pressure readout distinguishing domesticated_explanation from unreconciled_tension. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Independent Replication Bottleneck | `constraint` | Unusual claims remain fringe until multiple independent replications confirm them as firm experimental results. | s_evidence_context single-lab vs multi-lab levels and B_epistemic_status/B_evidence_context under u1. |
| Paradigm-Protective Dismissal Bias | `incentive` | Scientific communities tend to dismiss anomalies as fringe to protect the prevailing paradigm. | Habit vector E favoring dismissal and B_epistemic_status u0 collapse toward dismissed_fringe. |
| Theory-Tension Amplifier | `feedback` | Replicated results that resist existing explanations raise theoretical tension and force new theory work. | s_evidence_context theory_strained levels, A_theory_pressure, and B_epistemic_status u2. |
| Fringe-to-Firm Evidence Filter | `threshold` | A claim must pass independent replication to become a firm replicated result that draws attention. | s_epistemic_status levels and A_replication_signal conditional confusions, plus C_replication_signal stakes. |
| Replication-Contestation Loop | `state_mechanism` | Further replication can reopen contestation at a paradigm crack while theory work can domesticate or sharpen tension. | B_epistemic_status u1/u2 transitions between replicated_contested and paradigm_crack. |
| Scientific Community Gatekeeper | `actor` | Research program directors allocate replication and theory resources across dismissed, replicated, and crack states. | Decision maker controlling action u and reading o_replication_signal and o_theory_pressure. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Dismiss as fringe | Dismiss the claim as fringe and allocate no replication or theory resources; collapses states toward dismissed fringe and represents paradigm-protective bias. |
| 1 | Attempt independent replication | Attempt independent replication; central probe that turns fringe claims into replicated results and reopens contestation at an established crack. |
| 2 | Seek theoretical reconciliation | Seek theoretical reconciliation; crystallizes a paradigm crack from replicated results but is speculative from fringe and can normalize or backslide an established crack. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Tom Hollands's prediction that 2027 will show cracks in the current scientific paradigm of the Standard Model, general relativity, and a reductionist materialist outlook: exacting tests have passed, yet empirical data remain unreconciled and the theories do not form one complete account of nature. Drawing on special relativity's path from Faraday and Maxwell through Michelson-Morley to Einstein in 1905, Hollands expects clues from observations now dismissed as fringe—candidate flashes in pre-Sputnik sky photographs, the Baltic Sea anomaly, and reported telepathy involving nonspeaking autistic people—to become firm experimental results through independent replication, draw scientific and media attention, and resist existing explanations enough to force new theories. The factored model treats these examples only as generic anomalies in two state factors (epistemic status and a combined replication-depth/theory-tension context), two observation modalities (replication signal and theory pressure), and three actions (dismiss, replicate, seek theory reconciliation); it does not evaluate the scientific merit of the examples or model media, funding, and sociology in detail.

### Modeling choices

- A scientific community lead or research program director is the decision maker because the source emphasizes how the scientific community treats anomalous claims and allocates replication and theory work.
- Two state factors separate anomaly epistemic status (dismissed_fringe, replicated_contested, paradigm_crack) from a four-level replication-depth/theory-tension context, keeping 12 joint states and the essay's replication bottleneck explicit.
- Two observation modalities capture replication signal (dismissible, in progress, firm result) and theory pressure (domesticated vs unreconciled), with noise reflecting contested replications and noisy positive fringe reports.
- Actions are dismissal as fringe, independent replication, and theoretical reconciliation, mirroring the essay's central replication step and paradigm-protective dismissal response.
- Additive preferences reward firm replicated results and unreconciled theory tension; the prior starts dismissed and single-lab/accommodated; the habit prior favors dismissal; a twenty-step horizon allows repeated replication and theory cycles.

### Parameter rationale

- A_replication_signal and A_theory_pressure are authored illustrative priors, not fitted numbers: fringe reports emit noisy positive signals, failed or contested replication reads dismissible, replicated results emit firm and ongoing signals, cracks remain contested, and theory pressure rises with multi-lab replication depth and strained theory context.
- B_epistemic_status and B_evidence_context encode illustrative mechanisms: dismissal collapses toward dismissed_fringe; independent replication moves fringe toward in-progress and firm results, strengthens replicated results into a crack while leaving contestation, and reopens contestation at a crack; theory work crystallizes replicated results but can backslide or domesticate cracks.
- C_replication_signal=(-1.8, 0.05, 1.5) and C_theory_pressure=(-0.6, 0.9) reflect asymmetric stakes of dismissing a real anomaly versus producing firm replicated, theory-straining results; D and E=(0.46, 0.32, 0.22) are authored priors, never fitted estimates.
- The 12-state, 6-observation factored model makes the essay's replication bottleneck and theory-revision cycle explicit; custom elements are conceptual mappings, not fitted sociological parameters.

### Empirical anchors

- Independent replication attempts and success, failure, or mixed-outcome rates for anomalous claims, including pre-registered protocols and multi-lab designs.
- Expert-panel or audit ratings of whether a replicated anomaly resists existing theoretical explanation and whether new theory proposals account for it.
- Time from initial fringe report to independent replication, serious scientific attention, media coverage, and formal theory revision.
- Records of failed or contested replications and later reversals, probing whether replication-in-progress readouts are noisy or dismissal erases real signals.

### Rival explanations

- The named fringe claims may fail independent replication and prove to be artifacts, in which case dismissal would be pragmatically correct and the model's preference ordering would need revision.
- Paradigm cracks may come mainly from mainstream anomalies in established theory rather than fringe reports, changing the relevant starting state and the role of replication.
- Theory-laden interpretation or media amplification could mean replication alone is insufficient to create paradigm cracks, or conversely that theoretical reconciliation proceeds without new replication; the model cannot resolve these epistemologies from priors alone.

### Policy reading

For research funders and scientific leaders, the model implies taking reported anomalies seriously enough to attempt independent replication before dismissing them, and directing theoretical reconciliation work once replicated results resist explanation rather than endlessly repeating replication or letting theory work domesticate a contested crack. It supports institutional designs that fund replication and protect anomalous results from premature dismissal. These implications break down if candidate claims lack testable content, if replication is methodologically biased, or if media attention distorts evidence; the model does not adjudicate the scientific merit of Hollands's specific examples.

### Revision conditions

- Independent replications of the essay's cited fringe claims failing or succeeding should shift the prior D, A confusions, and dismissal-versus-replication transition values.
- Evidence that paradigm change is driven mostly by mainstream theory anomalies or theory-first work should revise the state factors and the role of replication.
- If theory reconciliation on an established crack reliably consolidates a new paradigm instead of backsliding, update B_epistemic_status and the policy reading.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `anomaly_claim_signal` | `evidence` | Upstream report of an unusual observation or claim that is not yet reconciled with current theory. |
| `independent_replication_signal` | `evidence` | Upstream observation of whether independent groups have replicated the claim and how firmly. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `replication_priority` | `attention` | A signal ranking which fringe claims deserve independent replication effort. |
| `paradigm_crack_signal` | `state` | A signal that a replicated anomaly resists existing explanations and demands theoretical revision. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** In 2027 several previously fringe claims are independently replicated, attract serious scientific and media attention, and resist existing explanations enough that new theoretical work is forced to account for them.
- **Failure signal:** Unusual claims fail independent replication or remain dismissed without rigorous tests, and no replicated anomaly resists the existing paradigm.
- **Observable metrics:**
  - number of fringe claims that pass independent replication
  - number of independent groups attempting replication
  - scientific and media attention devoted to replicated anomalies
  - number of new theoretical proposals that account for anomalies

## Assumptions and limits

- Illustrative factored categorical POMDP for anomaly replication and paradigm tension with two state factors (12 joint states), two observation modalities (6 joint observations), and three actions; not an empirical forecast or a 3x3x3 model.
- The specific fringe examples named in the essay appear only as generic anomalies and their scientific merit is not evaluated; media, funding, and sociological dynamics are collapsed into the four-level evidence context.
- Dismissal as fringe is modeled as paradigm-protective bias; custom elements are conceptual mappings to the factored matrices rather than additional numeric mechanisms.
- Matrix entries are hand-set illustrative priors not fitted to scientific replication data; EU, IG, and EFE behavior is reported from generated evidence.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M21/extracted.json`](../../evidence/models/M21/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M21/simulation.json`](../../evidence/models/M21/simulation.json)
- Model evidence summary: [`evidence/models/M21/summary.json`](../../evidence/models/M21/summary.json)
- Active-inference analysis: [`evidence/active_inference/M21.json`](../../evidence/active_inference/M21.json)
- Worked two-step example: [`evidence/worked_examples/M21.json`](../../evidence/worked_examples/M21.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
