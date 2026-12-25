<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M27 — AI-native programming changes how we design and verify software (but leave more room for human programmers)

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
| Code | `M27` |
| Number | 27 |
| GNN model name | Spec-Led Verification Workflow |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | Trust Under Fire |
| Title | AI-native programming changes how we design and verify software (but leave more room for human programmers) |
| Contributors | Joachim Neu |
| Contributor team | Frontier |
| Source heading | AI-native programming changes how we design and verify software (but leave more room for human programmers) |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--8) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 27 (M27) — Spec-Led Verification Workflow: six-panel evidence figure](../../manuscript/figures/models/M27.png)

**Model 27 (M27) — Spec-Led Verification Workflow.** Six-panel evidence figure for the Big Idea “AI-native programming changes how we design and verify software (but leave more room for human programmers)” (Joachim Neu; Trust Under Fire), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M27/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Unverified AI-generated code; s1 = Machine-checked implementation; s2 = Reviewed reusable specification; o0 = Bug or spec gap; o1 = Proof check succeeds; o2 = Spec adopted and reviewed; u0 = Reuse and prove open-source fragments; u1 = Generate implementation and proof; u2 = Author and gatekeep reusable spec. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M27.png) · [vector PDF](../../manuscript/figures/models_pdf/M27.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M27/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M27/simulation.json`. Numbers (M27.1)–(M27.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M27

These equations instantiate the shared family definitions for **M27: Spec-Led Verification Workflow** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Unverified AI-generated code`; `s_1 = Machine-checked implementation`; `s_2 = Reviewed reusable specification`; `o_0 = Bug or spec gap`; `o_1 = Proof check succeeds`; `o_2 = Spec adopted and reviewed`; `u_0 = Reuse and prove open-source fragments`; `u_1 = Generate implementation and proof`; `u_2 = Author and gatekeep reusable spec`

**M27.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Reuse and prove open-source fragments`, `Generate implementation and proof`, and `Author and gatekeep reusable spec`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.925419, 0.0585997, 0.0159817)
\qquad \text{(M27.1)}
$$

**M27.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.64, 0.22, 0.14)
\qquad \text{(M27.2)}
$$

**M27.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.6, 0.3, 2.2)
\qquad \text{(M27.3)}
$$

**M27.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M27.4)}
$$

**M27.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.34, 0.36, 0.3)
\qquad \text{(M27.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Bug or spec gap” (index 0, C = -2.600); the prior is `D = (0.6400, 0.2200, 0.1400)` and the posterior after that observation is `q0 = (0.9254, 0.0586, 0.0160)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.853. Values are copied from [`evidence/worked_examples/M27.json`](../../evidence/worked_examples/M27.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Reuse and prove open-source fragments | (0.551, 0.339, 0.110) | (0.473, 0.330, 0.197) | -0.698 | +0.263 | -0.435 | 0.340 | 3.53e-06 | yes (max \|Δ\| = 1.51e-07) |
| **u1 — Generate implementation and proof** (selected) | (0.148, 0.725, 0.126) | (0.222, 0.505, 0.273) | +0.175 | +0.171 | +0.346 | 0.360 | 1.0000 | yes (max \|Δ\| = 7.97e-08) |
| u2 — Author and gatekeep reusable spec | (0.599, 0.187, 0.214) | (0.494, 0.269, 0.236) | -0.685 | +0.292 | -0.393 | 0.300 | 6.12e-06 | yes (max \|Δ\| = 6.08e-08) |

Highest policy probability at t = 0: u1 — Generate implementation and proof, `q(π=u1) = 1.0000`, with EU = +0.175, IG = +0.171, and neg-EFE = +0.346 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Generate implementation and proof (matches highest-probability action: yes). Max |Δneg-EFE| = 1.51e-07; max |Δq(π)| = 7.52e-09 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Generate implementation and proof”) and observation `o0` (“Bug or spec gap”), the predicted next state is `p1 = (0.1484, 0.7253, 0.1263)`, the unnormalized update is `(0.1128, 0.1015, 0.0076)`, and the posterior is `q1 = (0.5083, 0.4576, 0.0341)`. PyMDP's committed `simulation.beliefs[1]` is `(0.5083, 0.4576, 0.0341)`, with maximum absolute error 3.11e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The team lead must infer whether a component is unverified AI-generated code, a machine-checked implementation, or grounded in a reviewed reusable specification. Bug reports, proof checks, and spec-adoption signals are noisy and cross-contaminate: a checked implementation can still show interface bugs, a reviewed spec can emit proof-like checks, and churning code or specs can flip the posture.

### Epistemic value

Authoring and gatekeeping a reusable specification (u2) is the decisive probe: it maximizes IG at every one of the 231 grid beliefs (mean IG 0.316, above 0.272 for reuse-and-proof and 0.231 for generate-plus-proof) because spec review can resolve into a reviewed spec, checked code, or a spec-gap signal. Reuse-and-prove fragments (u0) and generate-plus-proof (u1) never maximize IG on the grid; their value is mainly pragmatic. At seed-0 t=0, u2's IG lead (0.292 vs u1 0.171) does not overcome u1's pragmatic advantage (neg-EFE 0.346 vs -0.393).

### Pragmatic value

C = (-2.6, 0.3, 2.2) strongly rewards a reviewed reusable specification and penalizes defects. At pure unverified code (s0) generating implementation-plus-proof wins (neg-EFE 0.349, p=1.000); at pure machine-checked implementation (s1) reuse-and-prove fragments sustains verification best (neg-EFE 0.462, p=0.841) while spec authoring risks regression (neg-EFE 0.327); at pure reviewed spec (s2) authoring and gatekeeping specs wins (neg-EFE 0.498, p=0.964) despite its information value. The seed-0 t=0 bug signal makes generation-plus-proof dominant (p=1.000), showing that pragmatic gain, not IG, drives the opening move.

### Policy reading

Design intent: generate implementation-plus-proof when unverified code is believed, reuse and prove fragments to retain a machine-checked implementation, and author or gatekeep a reusable specification when that ground truth is credible. All three actions are genuine essay levers, and the seed-0 rollout uses each: counts u0/u1/u2 = [1, 6, 3] over 10 steps with sequence [1, 1, 2, 1, 2, 1, 1, 0, 2, 1]. Generation-plus-proof dominates early after the bug signal, spec authoring appears as proof/spec evidence accumulates, and reuse-and-prove appears once for consolidation at t=7; all seeds 0-4 exercise three actions. Switches track proof checks, spec-adoption signals, and bug reports, with max single-action share 0.50-0.60.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 10 steps |
| Action counts (seed 0) | u0 Reuse and prove open-source fragments = 1; u1 Generate implementation and proof = 6; u2 Author and gatekeep reusable spec = 3 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.817 |
| Max single-action share | 0.600 |
| Preference gain | +0.563 |
| Mean chosen expected utility (EU) | 0.101 |
| Mean chosen information gain (IG) | 0.243 |
| Mean chosen neg-EFE | 0.344 |
| Policy entropy (normalized mean) | 0.530 |
| Belief entropy, initial → final | 0.277 → 0.903 (reduction -0.626) |
| EFE recomputation max abs error | 1.65e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.600 ≤ 0.8); preference-gain check met (PG +0.563 > 0); EFE-consistency check met (max |Δneg-EFE| 1.65e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.600 (met) |
| Normalized action entropy | 0.000 | 0.817 |
| Preference gain (raw nats) | +1.068 | +0.563 |
| Mean chosen EU (raw nats) | 1.050 | 0.101 |
| Mean chosen IG | 0.119 | 0.243 |

Per-model analysis: [`evidence/active_inference/M27.json`](../../evidence/active_inference/M27.json). Recomputed from `evidence/models/M27/extracted.json`, `evidence/models/M27/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.817–0.937 (mean 0.882); preference gain +0.183–+2.003 (mean +0.757); max action share 0.500–0.600 (mean 0.520).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 1 / 6 / 3 | 3 | 0.817 | +0.563 | 0.600 | met |
| 1 | 3 / 5 / 2 | 3 | 0.937 | +0.563 | 0.500 | met |
| 2 | 5 / 4 / 1 | 3 | 0.859 | +0.473 | 0.500 | met |
| 3 | 5 / 4 / 1 | 3 | 0.859 | +0.183 | 0.500 | met |
| 4 | 3 / 2 / 5 | 3 | 0.937 | +2.003 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Reuse and prove open-source fragments | u1 — Generate implementation and proof | u2 — Author and gatekeep reusable spec |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 26 (11.3%) | 153 (66.2%) | 52 (22.5%) |
| Best-IG grid points | 0 | 0 | 231 |
| Observed seed-0 action counts | 1 | 6 | 3 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.778); grid-optimal actions: u0 (Reuse and prove open-source fragments), u1 (Generate implementation and proof), u2 (Author and gatekeep reusable spec); observed seed-0 actions: u0 (Reuse and prove open-source fragments), u1 (Generate implementation and proof), u2 (Author and gatekeep reusable spec); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.214 | 0.117 | -0.096 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.770 | 0.563 | -0.207 |
| Preference range `max C - min C` (raw nats) | 5.000 | 4.800 | -0.200 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Recorded criteria were not met under 1 of 7 seed-0 one-factor perturbations:

- `a_mix_uniform_0.2`: lost `preference_gain` (action counts `3 / 6 / 1`, distinct actions 3, max share 0.600, preference gain -0.181).

The other 6 perturbation(s) preserved the recorded criteria. This is a selected one-factor fragility screen, not a global sensitivity analysis or posterior predictive check; see [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

As AI multiplies the amount of code written, pressure to avoid "AI slop" will push software toward widespread formal verification in which AI produces both implementations and machine-checkable proofs, while humans focus on declarative specifications and gatekeeping spec libraries.

### Request or prediction

In 2027, Neu expects AI to write implementations together with machine-checkable proofs against specifications, humans to move from imperative algorithms to declarative specs and spec review, and AI-native programming to leave more room for human programmers in different roles.

### Source excerpt

> AI makes widespread formal verification plausible at scale because it can produce both an implementation and a machine-checkable proof that the implementation satisfies some specification.

Source: [AI-native programming changes how we design and verify software (but leave more room for human programmers)](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--8) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. AI multiplies the amount of code written, so avoiding AI slop requires fewer bugs per line and creates pressure toward formal verification.
2. AI can produce both an implementation and a machine-checkable proof that the implementation satisfies a specification, making widespread formal verification plausible at scale.
3. Humans leave imperative algorithm-writing to AI and focus on declarative specifications that precisely express creator intent and user wants.
4. Agents reuse and adapt fragments from multiple open-source repositories and prove the combined code satisfies the spec, while humans gatekeep and review contributions to reusable spec libraries.
5. Existing languages and abstractions may prove a poor fit for specs, driving new tools, and as with compilers, more human programmers may be needed in different roles.

### Bottleneck

Specifications and oversight are the hard part: humans must express intent precisely and carefully review AI-assisted specs, because using AI as a heuristic spec writer without oversight risks bugs creeping back in by way of the spec, and current languages may fit specs poorly.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Software team lead, working with human specification reviewers, choosing how a component is specified, implemented, and verified in an AI-native programming workflow.
- **Preference (`C`):** C = (-2.6, 0.3, 2.2) ranks o2 spec adopted and reviewed (2.2) above o1 proof check succeeds (0.3) above o0 bug or spec gap (-2.6): a human-reviewed reusable specification is the highest-value ground truth, a proof check is a positive intermediate, and defects or spec gaps are strongly penalized.
- **Dynamics (`B`):** Generation-plus-proof (u1) is the fast route out of unverified slop (s0->s1 = 0.74) but over-generating churns a checked implementation; reuse-and-prove fragments (u0) is the safe retention move at a checked implementation (s1->s1 = 0.62) and a hedge that occasionally yields a reusable spec (s1->s2 = 0.22); authoring and gatekeeping specs (u2) creates reviewed ground truth from checked code (s1->s2 = 0.38) and only partially sustains it (s2->s2 = 0.40) unless the loop keeps producing and reviewing specs.
- **Prior (`D`):** D = (0.64, 0.22, 0.14) begins mostly in unverified AI-generated code under code-volume pressure, with a modest checked minority and a small reviewed-spec base.
- **Key tradeoff:** Avoiding AI slop by generating implementation-plus-proof quickly versus investing human review in reusable specs; reuse-and-prove fragments sits between them as a way to retain checked implementations without pretending the spec library is mature.
- **Horizon:** 10 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unverified AI-generated code | Implementation produced without a formally checked specification, carrying AI-slop bug risk. |
| 1 | Machine-checked implementation | AI generated an implementation together with a proof that it satisfies the specification. |
| 2 | Reviewed reusable specification | Human-gatekept specification in a spec library serves as ground truth for reuse and contributions. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Bug or spec gap | A defect, failed check, or ambiguous specification reveals risk of bugs creeping in; most likely from unverified AI code but also possible from a checked implementation or churned spec. |
| 1 | Proof check succeeds | Machine-checkable proof verifies the implementation against its specification; the main readout of a machine-checked implementation, with some cross-talk from reviewed specs. |
| 2 | Spec adopted and reviewed | A human-reviewed specification becomes reusable ground truth for downstream implementations; the cleanest readout of the reviewed-spec posture. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Reuse and prove open-source fragments | The essay's reuse lever: copy and adapt fragments from several repositories and prove the combined code satisfies the spec; mostly stalls on unverified code (s0->s0 = 0.58, s0->s1 = 0.32), sustains a checked implementation (s1->s1 = 0.62, s1->s2 = 0.22), and loses ground from a reviewed spec (s2->s0 = 0.32, s2->s1 = 0.42, s2->s2 = 0.26). |
| 1 | Generate implementation and proof | Have AI produce both the implementation and a machine-checkable proof against a specification; moves unverified code to a checked implementation (s0->s1 = 0.74), churns checked code somewhat (s1->s0 = 0.24, s1->s1 = 0.56), and extracts checked code from a reviewed spec (s2->s1 = 0.48). |
| 2 | Author and gatekeep reusable spec | Write or carefully review a declarative specification for a reusable spec library; mostly stalls on unverified code (s0->s0 = 0.62), carries spec-bug regression risk from a checked implementation (s1->s0 = 0.36, s1->s2 = 0.38), and partially sustains a reviewed reusable spec (s2->s2 = 0.40). |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `code_volume_signal` | `information` | Observation of AI-multiplied code output and the resulting bug pressure that motivates stronger verification. |
| `spec_intent_signal` | `state` | Observation of whether a declarative specification clearly captures human creator intent and user wants. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `verification_workflow_choice` | `option` | Three-level signal (reuse and prove open-source fragments u0, generate implementation with proof u1, or author and gatekeep a reusable spec u2) that downstream development-tool models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Formal verification becomes widespread, AI delivers implementations with machine-checkable proofs, and human effort shifts to authoring and gatekeeping specifications and reusable spec libraries.
- **Failure signal:** AI-written code remains largely unverified, proofs fail to keep pace with code volume, or specs drift from human intent so bugs enter through the spec.
- **Observable metrics:**
  - share of AI-written code accompanied by machine-checkable proofs
  - bugs per line in AI-generated software
  - number of reusable specifications maintained with human review
  - number of human programmers and share working on specifications

## Assumptions and limits

- This 3x3x3 workflow POMDP is hand-authored and illustrative rather than a forecast or empirical test of the 2027 prediction.
- Action u0 captures the essay's reuse-and-prove-open-source-fragments lever; the coarse state space cannot represent proof assistants, language design, or the social governance of spec libraries.
- Only three postures appear—unverified code, checked implementation, reviewed reusable spec—so spec drift from human intent is represented solely through the noisy bug/spec-gap readout.
- Seeds 0-4 all pass and exercise all three actions (max single-action share 0.50-0.60); these threshold checks are illustrative diagnostics, not evidence about real software-engineering outcomes.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M27/extracted.json`](../../evidence/models/M27/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M27/simulation.json`](../../evidence/models/M27/simulation.json)
- Model evidence summary: [`evidence/models/M27/summary.json`](../../evidence/models/M27/summary.json)
- Active-inference analysis: [`evidence/active_inference/M27.json`](../../evidence/active_inference/M27.json)
- Worked two-step example: [`evidence/worked_examples/M27.json`](../../evidence/worked_examples/M27.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
