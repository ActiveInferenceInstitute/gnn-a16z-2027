<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M21 — Cracks in the scientific paradigm begin to show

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

**Model 21 (M21) — Anomaly-Replication Paradigm Probe.** Six-panel evidence figure for the Big Idea “Cracks in the scientific paradigm begin to show” (Tom Hollands; Life, Reengineered), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M21/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Dismissed fringe anomaly; s1 = Independently replicated result; s2 = Paradigm-crack anomaly; o0 = Dismissible anomaly; o1 = Replication in progress; o2 = Firm replicated result; u0 = Dismiss as fringe; u1 = Attempt independent replication; u2 = Seek theoretical reconciliation. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M21.png) · [vector PDF](../../manuscript/figures/models_pdf/M21.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M21/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M21/simulation.json`. Numbers (M21.1)–(M21.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M21

These equations instantiate the shared family definitions for **M21: Anomaly-Replication Paradigm Probe** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Dismissed fringe anomaly`; `s_1 = Independently replicated result`; `s_2 = Paradigm-crack anomaly`; `o_0 = Dismissible anomaly`; `o_1 = Replication in progress`; `o_2 = Firm replicated result`; `u_0 = Dismiss as fringe`; `u_1 = Attempt independent replication`; `u_2 = Seek theoretical reconciliation`

**M21.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Dismiss as fringe`, `Attempt independent replication`, and `Seek theoretical reconciliation`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.924829, 0.0669704, 0.00820045)
\qquad \text{(M21.1)}
$$

**M21.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.7, 0.21, 0.09)
\qquad \text{(M21.2)}
$$

**M21.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.8, 0.35, 2.6)
\qquad \text{(M21.3)}
$$

**M21.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M21.4)}
$$

**M21.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.5, 0.33, 0.17)
\qquad \text{(M21.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Dismissible anomaly” (index 0, C = -2.800); the prior is `D = (0.7000, 0.2100, 0.0900)` and the posterior after that observation is `q0 = (0.9248, 0.0670, 0.0082)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.494. Values are copied from [`evidence/worked_examples/M21.json`](../../evidence/worked_examples/M21.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Dismiss as fringe | (0.838, 0.115, 0.047) | (0.504, 0.303, 0.193) | -0.803 | +0.079 | -0.724 | 0.500 | 7.19e-09 | yes (max \|Δ\| = 1.05e-07) |
| **u1 — Attempt independent replication** (selected) | (0.322, 0.496, 0.181) | (0.264, 0.377, 0.360) | +0.328 | +0.145 | +0.473 | 0.330 | 0.9795 | yes (max \|Δ\| = 1.42e-07) |
| u2 — Seek theoretical reconciliation | (0.451, 0.334, 0.215) | (0.317, 0.349, 0.334) | +0.103 | +0.169 | +0.273 | 0.170 | 0.0205 | yes (max \|Δ\| = 1.12e-07) |

Highest policy probability at t = 0: u1 — Attempt independent replication, `q(π=u1) = 0.9795`, with EU = +0.328, IG = +0.145, and neg-EFE = +0.473 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Attempt independent replication (matches highest-probability action: yes). Max |Δneg-EFE| = 1.42e-07; max |Δq(π)| = 1.08e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Attempt independent replication”) and observation `o0` (“Dismissible anomaly”), the predicted next state is `p1 = (0.3225, 0.4963, 0.1812)`, the unnormalized update is `(0.1870, 0.0695, 0.0072)`, and the posterior is `q1 = (0.7091, 0.2634, 0.0275)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7091, 0.2634, 0.0275)`, with maximum absolute error 2.84e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The research lead must infer whether an anomalous claim is a dismissed fringe anomaly s0, an independently replicated result s1, or a paradigm-crack anomaly s2. Status is hidden because fringe reports can look positive, failed replications look dismissible, and even an established crack remains contested and reads as replication in progress.

### Epistemic value

Independent replication (u1) is the central probe: from fringe s0 it spreads outcomes across failed, ongoing, and firm results, reducing uncertainty about whether a claim is real; theory work (u2) is more diagnostic once a replicated result s1 exists because it tests whether the finding resists existing explanation. Dismissing (u0) collapses to the least-preferred observation and provides little resolving evidence; exact IG values depend on the committed priors and are generated in evidence.

### Pragmatic value

C = (-2.8, 0.35, 2.6) prefers firm replicated results o2 over replication in progress o1 over dismissible anomalies o0. Replication moves fringe s0 toward ongoing and firm results (s1 0.50, s2 0.16), theory work converts replicated s1 into a crack s2 0.68, and dismissal drives mass to o0 (s0 0.86 from s0, 0.58 from s1); further replication at s2 reopens contestation (s1 0.54).

### Policy reading

Design intent: independently replicate (u1) when belief favors dismissed fringe s0, seek theoretical reconciliation (u2) when a replicated result s1 appears, and return to replication (u1) to sustain a contested paradigm crack s2 rather than letting theory work domesticate it; dismissing as fringe (u0) is modeled as paradigm-protective bias misaligned with the preference ordering. Noisy replication signals switch belief between s1 and s2; exact rollout traces and threshold metrics are generated by the evidence pipeline.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 20 steps |
| Action counts (seed 0) | u0 Dismiss as fringe = 0; u1 Attempt independent replication = 11; u2 Seek theoretical reconciliation = 9 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.626 |
| Max single-action share | 0.550 |
| Preference gain | +1.181 |
| Mean chosen expected utility (EU) | 0.767 |
| Mean chosen information gain (IG) | 0.132 |
| Mean chosen neg-EFE | 0.899 |
| Policy entropy (normalized mean) | 0.514 |
| Belief entropy, initial → final | 0.266 → 0.820 (reduction -0.554) |
| EFE recomputation max abs error | 1.78e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.550 ≤ 0.8); preference-gain check met (PG +1.181 > 0); EFE-consistency check met (max |Δneg-EFE| 1.78e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +1.387 | +1.181 |
| Mean chosen EU (raw nats) | 1.146 | 0.767 |
| Mean chosen IG | 0.192 | 0.132 |

Per-model analysis: [`evidence/active_inference/M21.json`](../../evidence/active_inference/M21.json). Recomputed from `evidence/models/M21/extracted.json`, `evidence/models/M21/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.613–0.631 (mean 0.626); preference gain +1.069–+2.149 (mean +1.469); max action share 0.500–0.600 (mean 0.530).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 11 / 9 | 2 | 0.626 | +1.181 | 0.550 | met |
| 1 | 0 / 12 / 8 | 2 | 0.613 | +1.069 | 0.600 | met |
| 2 | 0 / 10 / 10 | 2 | 0.631 | +1.564 | 0.500 | met |
| 3 | 0 / 10 / 10 | 2 | 0.631 | +1.384 | 0.500 | met |
| 4 | 0 / 10 / 10 | 2 | 0.631 | +2.149 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Dismiss as fringe | u1 — Attempt independent replication | u2 — Seek theoretical reconciliation |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 162 (70.1%) | 69 (29.9%) |
| Best-IG grid points | 89 | 0 | 142 |
| Observed seed-0 action counts | 0 | 11 | 9 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.555); grid-optimal actions: u1 (Attempt independent replication), u2 (Seek theoretical reconciliation); observed seed-0 actions: u1 (Attempt independent replication), u2 (Seek theoretical reconciliation); unused in seed 0: u0 (Dismiss as fringe); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.347 | 0.219 | -0.128 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.787 | 0.661 | -0.126 |
| Preference range `max C - min C` (raw nats) | 4.000 | 5.400 | +1.400 |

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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A scientific community lead or research program director deciding how to treat an anomalous observation that current scientific theory cannot explain.
- **Preference (`C`):** C = (-2.8, 0.35, 2.6) favors firm replicated results over replication in progress over dismissible anomalies: o2 most preferred, o1 next, o0 least; asymmetric magnitudes reflect the high cost of dismissing a real anomaly and the value of firm replicated results.
- **Dynamics (`B`):** B encodes dismissal, replication, and theory mechanisms. u0 dismissal collapses every state toward dismissed fringe (s0 to s0 0.86; s1 to s0 0.58; s2 to s0 0.46). u1 independent replication moves fringe s0 toward ongoing replication (0.50), firm results (0.16), and failed replication (0.34); strengthens replicated s1 into a crack (0.46) while staying contested (0.44); and at crack s2 reopens contestation (s1 0.54, s2 0.30, s0 0.16). u2 theoretical reconciliation is speculative from s0 (s0 0.48, s1 0.34, s2 0.18), crystallizes a crack from replicated s1 (s2 0.68), and from crack s2 backslides or domesticates the anomaly (s1 0.46, s2 0.32, s0 0.22).
- **Prior (`D`):** D = (0.70, 0.21, 0.09) starts mostly on the dismissed-fringe state with smaller replicated and crack mass, reflecting that the essay's candidate clues are currently dismissed as fringe.
- **Key tradeoff:** Protecting normal science by dismissing unusual claims versus spending resources on independent replication and theory work; replication is the binding constraint that turns fringe claims into firm results, and theory work only converts a replicated result into a paradigm crack when evidence already exists, while trying to reconcile an established crack can backslide.
- **Horizon:** 20 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Dismissed fringe anomaly | The observation is treated as noise or artifact outside the current paradigm; occasional positive reports can look like early replication. |
| 1 | Independently replicated result | The unusual claim has survived independent replication and resists existing explanation, but replication remains contested and has not yet forced a paradigm crack. |
| 2 | Paradigm-crack anomaly | Replicated results resist existing explanations, draw serious scientific and media attention, and force theory revision; the crack remains contested and is read as ongoing replication. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Dismissible anomaly | A single-lab, low-credibility, or artifact-consistent report that the paradigm can dismiss; can also arise from failed replications in s1. |
| 1 | Replication in progress | Independent groups are attempting replication with partial or mixed signal; persists at s2 because replication remains contested and theory work reopens questions. |
| 2 | Firm replicated result | Independent replication confirms a result existing theory cannot explain; can be noisily suggested by fringe reports. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Dismiss as fringe | Treat the claim as noise and allocate no replication or theory resources; collapses all states toward dismissed fringe and represents paradigm-protective bias. |
| 1 | Attempt independent replication | Run independent experiments to test whether the unusual claim is real; central probe that turns fringe into replicated results and reopens contestation at an established crack. |
| 2 | Seek theoretical reconciliation | Try to explain the anomaly within existing theory or build a new theory; crystallizes a paradigm crack from replicated results but is speculative from fringe and can normalize or backslide an established crack. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Tom Hollands's prediction that 2027 will show cracks in the current scientific paradigm of the Standard Model, general relativity, and a reductionist materialist outlook: exacting tests have passed, yet empirical data remain unreconciled and the theories do not form one complete account of nature. Drawing on special relativity's path from Faraday and Maxwell through Michelson-Morley to Einstein in 1905, Hollands expects clues from observations now dismissed as fringe—candidate flashes in pre-Sputnik sky photographs, the Baltic Sea anomaly, and reported telepathy involving nonspeaking autistic people—to become firm experimental results through independent replication, draw serious scientific and media attention, and resist existing explanations enough to force new theories. The model treats these examples only as generic anomalies in three epistemic-status states, three noisy replication readouts, and three actions (dismiss as fringe, attempt independent replication, seek theoretical reconciliation); it does not evaluate the scientific merit of the examples or model media, funding, and sociological dynamics in detail.

### Modeling choices

- A scientific community lead or research program director is the decision maker because the source emphasizes how the scientific community treats anomalous claims and allocates replication and theory work.
- Three hidden states capture dismissed fringe anomaly, independently replicated result, and paradigm-crack anomaly, matching the essay's progression from fringe dismissal through replication to theory-forcing anomalies.
- Observations are dismissible anomaly, replication in progress, and firm replicated result; noise captures contested replications, noisy positive fringe reports, and the need for replication to become firm.
- Actions are dismiss as fringe, attempt independent replication, and seek theoretical reconciliation, mirroring the essay's claim that replication is the binding step toward theory change while dismissal is the prevailing paradigm-protective response.
- Preferences rank firm replicated results above replication in progress above dismissible anomalies; the prior starts mostly dismissed, habit favors dismissal, and a twenty-step horizon allows repeated replication and theory-reconciliation cycles.

### Parameter rationale

- A's illustrative confusions: fringe reports emit noisy positive signals o1 0.28 and o2 0.14 from s0; failed or contested replication reads dismissible o0 0.14 from s1 while replicated s1 emits firm o2 0.40 and ongoing o1 0.46; crack s2 remains contested o1 0.32 with firm o2 0.64 and rare dismissible 0.04.
- B's illustrative priors: dismissal collapses every state toward dismissed fringe (s0 0.86, s1 to s0 0.58, s2 to s0 0.46); replication moves s0 to ongoing 0.50/firm 0.16/failed 0.34, strengthens s1 into crack 0.46 while contested 0.44, and reopens contestation at s2 (s1 0.54, s2 0.30, s0 0.16); theory reconciliation is speculative from s0 (s0 0.48), crystallizes s1 into s2 0.68, and backslides from s2 (s1 0.46, s2 0.32).
- C=(-2.8, 0.35, 2.6) encodes high cost of dismissing a real anomaly and value of firm replicated results; D=(0.70, 0.21, 0.09) starts at dismissed fringe matching the essay's present; E=(0.50, 0.33, 0.17) reflects paradigm-protective dismissal bias. All are hand-set illustrative priors, never fitted numbers.
- The 3x3x3 lens makes the essay's central bottleneck—independent replication turning fringe claims into theory-relevant results—explicit while keeping dismissal and theory work as real actions.

### Empirical anchors

- Independent replication attempts and success, failure, or mixed-outcome rates for anomalous claims, including pre-registered protocols and multi-lab designs.
- Expert-panel or audit ratings of whether a replicated anomaly resists existing theoretical explanation and whether new theory proposals account for it.
- Time from initial fringe report to independent replication, serious scientific attention, media coverage, and formal theory revision.
- Records of failed or contested replications and later reversals, which probe whether replication-in-progress readouts are noisy or whether dismissal erases real signals.

### Rival explanations

- The named fringe claims may fail independent replication and prove to be artifacts, in which case dismissal would be pragmatically correct and the model's C ordering of dismissal as worst would need revision.
- Paradigm cracks may come mainly from mainstream anomalies in established theory rather than fringe reports, changing the relevant starting state and the role of replication.
- Theory-laden interpretation or media amplification could mean replication alone is insufficient to create paradigm cracks, or conversely that theoretical reconciliation can proceed without new replication; the model cannot resolve these epistemologies from priors alone.

### Policy reading

For research funders and scientific leaders, the model implies taking reported anomalies seriously enough to attempt independent replication before dismissing them, and directing theoretical reconciliation work once replicated results resist explanation rather than endlessly repeating replication or letting theory work domesticate a contested crack. It supports institutional designs that fund replication and protect anomalous results from premature dismissal. These implications break down if candidate claims lack testable content, if replication is methodologically biased, or if media attention distorts evidence; the model does not adjudicate the scientific merit of Hollands's specific examples.

### Revision conditions

- Independent replications of the essay's cited fringe claims failing or succeeding should shift the prior D, observation confusions in A, and the dismissal-versus-replication transition values.
- Evidence that paradigm change is driven mostly by mainstream theory anomalies or by theory-first work should revise the state space and the role of replication.
- If theory reconciliation on an established crack reliably consolidates a new paradigm instead of backsliding, update B's s2 theory transitions and the policy reading.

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

- Coarse 3x3x3 illustrative POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of whether a paradigm shift will occur in 2027.
- The specific fringe examples named in the essay only appear as generic anomalies and their scientific merit is not evaluated; the model collapses a complex social process of scientific attention and theory change into three hidden states and three actions.
- Dismissing as fringe (u0) is modeled as paradigm-protective bias misaligned with the stated preference ordering; this is an illustrative choice to represent dismissal inertia, not a claim that dismissal has no role in normal science.
- Observation confusions (contested replication persisting at a crack, noisy positive fringe reports) and transition numbers are hand-set illustrative priors authored for the v5 enriched redesign, not fitted to scientific replication data; EU, IG, and EFE behavior is reported from generated evidence.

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
