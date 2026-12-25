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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.910284, 0.0787746, 0.0109409)
\qquad \text{(M21.1)}
$$

**M21.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.64, 0.24, 0.12)
\qquad \text{(M21.2)}
$$

**M21.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.2, 0.4, 2.2)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.44, 0.32, 0.24)
\qquad \text{(M21.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Dismissible anomaly” (index 0, C = -2.200); the prior is `D = (0.6400, 0.2400, 0.1200)` and the posterior after that observation is `q0 = (0.9103, 0.0788, 0.0109)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.701. Values are copied from [`evidence/worked_examples/M21.json`](../../evidence/worked_examples/M21.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Dismiss as fringe | (0.854, 0.109, 0.037) | (0.687, 0.205, 0.108) | -1.193 | +0.132 | -1.061 | 0.440 | 4.26e-11 | yes (max \|Δ\| = 1.87e-07) |
| **u1 — Attempt independent replication** (selected) | (0.330, 0.365, 0.305) | (0.338, 0.338, 0.323) | +0.103 | +0.348 | +0.451 | 0.320 | 0.9895 | yes (max \|Δ\| = 6.27e-08) |
| u2 — Seek theoretical reconciliation | (0.391, 0.402, 0.207) | (0.388, 0.353, 0.259) | -0.141 | +0.326 | +0.184 | 0.240 | 0.0105 | yes (max \|Δ\| = 7.00e-08) |

Highest policy probability at t = 0: u1 — Attempt independent replication, `q(π=u1) = 0.9895`, with EU = +0.103, IG = +0.348, and neg-EFE = +0.451 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Attempt independent replication (matches highest-probability action: yes). Max |Δneg-EFE| = 1.87e-07; max |Δq(π)| = 6.27e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Attempt independent replication”) and observation `o0` (“Dismissible anomaly”), the predicted next state is `p1 = (0.3299, 0.3653, 0.3047)`, the unnormalized update is `(0.2573, 0.0658, 0.0152)`, and the posterior is `q1 = (0.7606, 0.1944, 0.0450)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7606, 0.1944, 0.0450)`, with maximum absolute error 4.01e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The research lead must infer the epistemic status of an anomalous claim: whether it is a dismissible fringe anomaly, an independently replicated result, or a paradigm-crack anomaly that resists existing theory. Evidence is noisy and mixed, so the status must be inferred from partial replication signals rather than observed directly.

### Epistemic value

Independent replication (u1) is IG-maximal at pure fringe s0 (0.349) and pure replicated-result s1 (0.333), wins IG on 86 of 231 belief-simplex grid points, and has mean IG 0.322, essentially tied with theoretical reconciliation u2 (0.324) while clearly above dominated dismissal u0 (0.248). On mixed beliefs u2 is slightly more informative on average because attempting reconciliation can reveal whether a claim resists existing theory; at pure crack s2 the IG maximum is actually u0 (0.315), but u0 is pragmatically dominated and u1 is chosen on expected utility (0.430 versus -0.153 for u2) plus strong IG (0.268).

### Pragmatic value

C=(-2.2, 0.4, 2.2) prefers firm replicated results (o2) over replication in progress (o1) over dismissible anomalies (o0). Replication moves a fringe claim into replicated or crack outcomes (s2=0.30 from s0), theoretical reconciliation converts a replicated result into a paradigm crack with probability 0.76, and dismissal drives almost all mass to o0 (s0=0.88 from s0), making u0 dominated.

### Policy reading

Design intent: replicate at pure fringe s0 (p=0.998), seek theoretical reconciliation at pure replicated-result s1 (p=1.000), and continue confirming a paradigm crack with replication at pure s2 (p=1.000); dismiss as fringe (u0) is a deliberately dominated illustrative status-quo foil that is never optimal on the 21x21 grid and is not selected in any seed-0-4 rollout. On the seed-0 20-step rollout u1=12 and u2=8 (linear max share 0.60), switching as noisy observations move the belief between replicated-results and crack states; across seeds 0-4 counts are [0,12,8], [0,13,7], [0,11,9], [0,12,8], [0,11,9], all runs pass the recorded criteria with max share <=0.65, and seed-0 top-versus-second policy margins are at least 0.60.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 20 steps |
| Action counts (seed 0) | u0 Dismiss as fringe = 0; u1 Attempt independent replication = 12; u2 Seek theoretical reconciliation = 8 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.613 |
| Max single-action share | 0.600 |
| Preference gain | +1.041 |
| Mean chosen expected utility (EU) | 0.489 |
| Mean chosen information gain (IG) | 0.303 |
| Mean chosen neg-EFE | 0.792 |
| Policy entropy (normalized mean) | 0.122 |
| Belief entropy, initial → final | 0.305 → 0.660 (reduction -0.355) |
| EFE recomputation max abs error | 2.10e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.600 ≤ 0.8); preference-gain check met (PG +1.041 > 0); EFE-consistency check met (max |Δneg-EFE| 2.10e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.600 (met) |
| Normalized action entropy | 0.000 | 0.613 |
| Preference gain (raw nats) | +1.387 | +1.041 |
| Mean chosen EU (raw nats) | 1.146 | 0.489 |
| Mean chosen IG | 0.192 | 0.303 |

Per-model analysis: [`evidence/active_inference/M21.json`](../../evidence/active_inference/M21.json). Recomputed from `evidence/models/M21/extracted.json`, `evidence/models/M21/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.589–0.626 (mean 0.613); preference gain +1.041–+1.961 (mean +1.313); max action share 0.550–0.650 (mean 0.590).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 12 / 8 | 2 | 0.613 | +1.041 | 0.600 | met |
| 1 | 0 / 13 / 7 | 2 | 0.589 | +1.091 | 0.650 | met |
| 2 | 0 / 11 / 9 | 2 | 0.626 | +1.431 | 0.550 | met |
| 3 | 0 / 12 / 8 | 2 | 0.613 | +1.041 | 0.600 | met |
| 4 | 0 / 11 / 9 | 2 | 0.626 | +1.961 | 0.550 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Dismiss as fringe | u1 — Attempt independent replication | u2 — Seek theoretical reconciliation |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 130 (56.3%) | 101 (43.7%) |
| Best-IG grid points | 5 | 86 | 140 |
| Observed seed-0 action counts | 0 | 12 | 8 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.624); grid-optimal actions: u1 (Attempt independent replication), u2 (Seek theoretical reconciliation); observed seed-0 actions: u1 (Attempt independent replication), u2 (Seek theoretical reconciliation); unused in seed 0: u0 (Dismiss as fringe); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.347 | 0.237 | -0.110 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.787 | 0.611 | -0.176 |
| Preference range `max C - min C` (raw nats) | 4.000 | 4.400 | +0.400 |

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
- **Decision maker:** A scientific community lead or research program director deciding how to treat an anomalous observation.
- **Preference (`C`):** C=(-2.2, 0.4, 2.2) favors firm replicated anomalies over replication in progress over dismissible anomalies: o2 (firm replicated result) is preferred to o1 (replication in progress), which is preferred to o0 (dismissible anomaly).
- **Dynamics (`B`):** B makes dismissal collapse every state toward dismissed fringe (columns s0, s1, s2 reach s0 at 0.88, 0.60, and 0.50). Independent replication spreads outcomes across all three statuses (columns s0=(0.34,0.36,0.30), s1=(0.24,0.40,0.36), s2=(0.14,0.56,0.30)), and on an established crack it often reopens the replicated-result state s1. Theoretical reconciliation is weak on dismissed fringe (s0=0.42), converts a replicated result into a paradigm crack with probability 0.76, and on an established crack mostly falls back to fringe or replicated states (column s2=(0.36,0.48,0.16)).
- **Prior (`D`):** D=(0.64, 0.24, 0.12) starts mostly on the dismissed-fringe state with smaller mass on independently replicated results and paradigm cracks, reflecting that the essay's candidate clues are currently dismissed as fringe.
- **Key tradeoff:** Dismissing unusual claims to protect normal science versus spending resources on independent replication and theory work that could expose a paradigm crack; dismissal is retained as an illustrative dominated status-quo foil.
- **Horizon:** 20 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Dismissed fringe anomaly | The observation is treated as noise or artifact outside the current scientific paradigm. |
| 1 | Independently replicated result | The unusual claim has survived independent replication but still resists existing explanation. |
| 2 | Paradigm-crack anomaly | The replicated result forces theory revision and draws serious scientific and media attention. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Dismissible anomaly | A single-lab, low-credibility, or artifact-consistent report that the paradigm can dismiss. |
| 1 | Replication in progress | Independent groups are attempting replication with partial or mixed signal. |
| 2 | Firm replicated result | Independent replication confirms a result that existing theory cannot explain. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Dismiss as fringe | Treat the claim as noise and allocate no replication or theory resources to it. |
| 1 | Attempt independent replication | Run independent experiments to test whether the unusual claim is real. |
| 2 | Seek theoretical reconciliation | Try to explain the anomaly within existing theory or build a new theory that accounts for it. |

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

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of whether a paradigm shift will occur in 2027.
- The model treats the specific fringe examples named in the essay only as generic anomalies and does not evaluate their scientific merit.
- Dismiss as fringe (u0) is a deliberately dominated illustrative status-quo foil: it concentrates probability on the least-preferred observation and is never optimal on the 21x21 belief simplex (grid best-EFE count 0/231). It is included to represent paradigm-protective dismissal bias, not as a recommended strategy.
- Matrix entries are illustrative priors authored for the v2/v3 Active Inference refinement, with observation noise and transition geometry specific to this idea; seeds 0-4 were checked and all pass, but the numbers are not fitted to scientific replication data.
- The model collapses a complex social process of scientific attention and theory change into three hidden states and three actions.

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
