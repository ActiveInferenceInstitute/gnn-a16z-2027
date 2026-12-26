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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.311167, 0.519448, 0.169385)
\qquad \text{(M27.1)}
$$

**M27.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.62, 0.23, 0.15)
\qquad \text{(M27.2)}
$$

**M27.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.9, 0.4, 2.5)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.24, 0.52, 0.24)
\qquad \text{(M27.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Proof check succeeds” (index 1, C = +0.400); the prior is `D = (0.6200, 0.2300, 0.1500)` and the posterior after that observation is `q0 = (0.3112, 0.5194, 0.1694)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -1.210. Values are copied from [`evidence/worked_examples/M27.json`](../../evidence/worked_examples/M27.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Reuse and prove open-source fragments** (selected) | (0.242, 0.483, 0.274) | (0.329, 0.486, 0.186) | -0.295 | +0.244 | -0.051 | 0.240 | 0.6975 | yes (max \|Δ\| = 3.01e-07) |
| u1 — Generate implementation and proof | (0.262, 0.525, 0.213) | (0.344, 0.497, 0.159) | -0.403 | +0.240 | -0.163 | 0.520 | 0.2511 | yes (max \|Δ\| = 2.50e-07) |
| u2 — Author and gatekeep reusable spec | (0.388, 0.246, 0.366) | (0.411, 0.371, 0.218) | -0.497 | +0.283 | -0.214 | 0.240 | 0.0513 | yes (max \|Δ\| = 2.46e-07) |

Highest policy probability at t = 0: u0 — Reuse and prove open-source fragments, `q(π=u0) = 0.6975`, with EU = -0.295, IG = +0.244, and neg-EFE = -0.051 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Reuse and prove open-source fragments (matches highest-probability action: yes). Max |Δneg-EFE| = 2.50e-07; max |Δq(π)| = 3.01e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Reuse and prove open-source fragments”) and observation `o0` (“Bug or spec gap”), the predicted next state is `p1 = (0.2422, 0.4833, 0.2745)`, the unnormalized update is `(0.1937, 0.0967, 0.0384)`, and the posterior is `q1 = (0.5892, 0.2940, 0.1169)`. PyMDP's committed `simulation.beliefs[1]` is `(0.5892, 0.2940, 0.1169)`, with maximum absolute error 1.63e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The team lead must infer whether a component is unverified AI-generated code, a machine-checked implementation, or grounded in a reviewed reusable specification. Unverified code can pass a shallow auto-generated proof check (0.16); a checked implementation still shows spec or integration gaps (o0 = 0.20); a reviewed spec produces many downstream passing proof checks (o1 = 0.36) as well as human-review gap signals (0.14); and churning code or specs can flip the posture.

### Epistemic value

Information gain comes from actions that spread predicted next-state mass across postures the likelihood only partly separates. Reuse-and-prove fragments can resolve into checked code, unverified code, or a reusable spec; spec authoring can resolve into spec drift, checked code, or a reviewed spec; generate-plus-proof can resolve into checked code, lingering unverified code, or a spec extraction. Because proof checks and spec-adoption signals cross-contaminate, the lead learns posture by watching whether proof passes repeat, whether human review finds gaps, and whether reuse produces drift.

### Pragmatic value

C = (-2.9, 0.4, 2.5) strongly rewards a reviewed reusable specification, modestly rewards a passing proof check, and strongly penalizes bugs or spec gaps. Generating implementation-plus-proof is the pragmatic fast route out of unverified code (s0->s1 = 0.68); reuse-and-prove fragments is the pragmatic consolidator on a machine-checked implementation (s1->s1 = 0.58, s1->s2 = 0.30); authoring and gatekeeping is the sustaining move on a reviewed spec (s2->s2 = 0.64) but risks spec drift from unverified code (s0->s0 = 0.58) and regression from checked code.

### Policy reading

Design intent: generate implementation-plus-proof when unverified code is believed, reuse and prove open-source fragments to consolidate a machine-checked implementation, and author or gatekeep a reusable specification when that ground truth is credible. On seed 0 the 10-step rollout uses all three actions with counts u0/u1/u2 = [5, 3, 2], max single-action share 0.500, preference gain +1.040, action sequence [0,1,0,0,2,1,1,0,2,0], and observation sequence [1,0,1,1,2,0,0,1,2,1]; switches track bug/spec-gap, proof-check, and spec-adoption readouts. Seeds 0-4 all pass the recorded thresholds (max share 0.50-0.80, preference gain +0.170 to +1.910); seed 1 sits at the 0.80 max-share threshold boundary, noted as a residual diagnostic rather than hidden.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 10 steps |
| Action counts (seed 0) | u0 Reuse and prove open-source fragments = 5; u1 Generate implementation and proof = 3; u2 Author and gatekeep reusable spec = 2 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.937 |
| Max single-action share | 0.500 |
| Preference gain | +1.040 |
| Mean chosen expected utility (EU) | -0.136 |
| Mean chosen information gain (IG) | 0.222 |
| Mean chosen neg-EFE | 0.086 |
| Policy entropy (normalized mean) | 0.443 |
| Belief entropy, initial → final | 0.914 → 0.819 (reduction +0.095) |
| EFE recomputation max abs error | 2.50e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +1.040 > 0); EFE-consistency check met (max |Δneg-EFE| 2.50e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.500 (met) |
| Normalized action entropy | 0.000 | 0.937 |
| Preference gain (raw nats) | +1.068 | +1.040 |
| Mean chosen EU (raw nats) | 1.050 | -0.136 |
| Mean chosen IG | 0.119 | 0.222 |

Per-model analysis: [`evidence/active_inference/M27.json`](../../evidence/active_inference/M27.json). Recomputed from `evidence/models/M27/extracted.json`, `evidence/models/M27/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.455–0.937 (mean 0.795); preference gain +0.170–+1.910 (mean +0.914); max action share 0.500–0.800 (mean 0.580).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 5 / 3 / 2 | 3 | 0.937 | +1.040 | 0.500 | met |
| 1 | 8 / 2 / 0 | 2 | 0.455 | +0.950 | 0.800 | met |
| 2 | 4 / 5 / 1 | 3 | 0.859 | +0.170 | 0.500 | met |
| 3 | 5 / 4 / 1 | 3 | 0.859 | +0.500 | 0.500 | met |
| 4 | 6 / 2 / 2 | 3 | 0.865 | +1.910 | 0.600 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Reuse and prove open-source fragments | u1 — Generate implementation and proof | u2 — Author and gatekeep reusable spec |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 77 (33.3%) | 120 (51.9%) | 34 (14.7%) |
| Best-IG grid points | 32 | 0 | 199 |
| Observed seed-0 action counts | 5 | 3 | 2 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.900); grid-optimal actions: u0 (Reuse and prove open-source fragments), u1 (Generate implementation and proof), u2 (Author and gatekeep reusable spec); observed seed-0 actions: u0 (Reuse and prove open-source fragments), u1 (Generate implementation and proof), u2 (Author and gatekeep reusable spec); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.214 | 0.193 | -0.021 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.770 | 0.512 | -0.258 |
| Preference range `max C - min C` (raw nats) | 5.000 | 5.400 | +0.400 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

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
- **Decision maker:** Software team lead, working with human specification reviewers, choosing how a component is specified, implemented, reused, and verified in an AI-native programming workflow.
- **Preference (`C`):** C = (-2.9, 0.4, 2.5) ranks o2 spec adopted and reviewed (2.5) above o1 proof check succeeds (0.4) above o0 bug or spec gap (-2.9): a human-reviewed reusable specification is the highest-value ground truth, a proof check is a positive intermediate, and defects or spec gaps are strongly penalized.
- **Dynamics (`B`):** Generation-plus-proof (u1) is the fast route out of unverified slop (s0->s1 = 0.68) but over-generating churns a checked implementation (s1->s0 = 0.34); reuse-and-prove fragments (u0) consolidates checked code and extracts reusable interfaces (s1->s1 = 0.58, s1->s2 = 0.30) while over-reuse erodes a reviewed spec (s2->s0 = 0.18); authoring and gatekeeping specs (u2) is the sustaining move on a reviewed spec (s2->s2 = 0.64) but risks spec drift from unverified code (s0->s0 = 0.58) and spec-bug regression from checked code (s1->s0 = 0.36, s1->s2 = 0.34). A encodes false proof passes on unverified code (0.16), checked-code spec gaps (0.20), and downstream proof traffic from a reviewed spec (0.36).
- **Prior (`D`):** D = (0.62, 0.23, 0.15) begins mostly in unverified AI-generated code under code-volume pressure, with a modest checked minority and a small reviewed-spec base.
- **Key tradeoff:** Avoiding AI slop by generating implementation-plus-proof quickly versus investing human review in reusable specs; reuse-and-prove fragments consolidates checked implementations and can extract interfaces without pretending the spec library is mature, while spec authoring is risky before code evidence exists.
- **Horizon:** 10 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unverified AI-generated code | Implementation produced without a formally checked specification, carrying AI-slop bug risk. |
| 1 | Machine-checked implementation | AI generated an implementation together with a machine-checkable proof that it satisfies the specification, though the specification or integration may still harbor gaps. |
| 2 | Reviewed reusable specification | Human-gatekept specification in a reusable library serves as ground truth for downstream implementations and contributions. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Bug or spec gap | A defect, failed check, or ambiguous specification reveals risk of bugs creeping in; dominant from unverified AI code (0.80), but integration or spec gaps can surface from checked code (0.20) and human spec review can uncover gaps (0.14). |
| 1 | Proof check succeeds | Machine-checkable proof verifies the implementation against its specification; dominant from a checked implementation (0.72), but a shallow auto-generated proof harness can pass on unverified code (0.16) and downstream proofs are discharged against a reviewed spec (0.36). |
| 2 | Spec adopted and reviewed | A human-reviewed reusable specification is adopted as ground truth; dominant from the reviewed-spec posture (0.50), while checked code can be reused as a de facto reference (0.08) and unverified code can carry plausible docs (0.04). |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Reuse and prove open-source fragments | Reuse and prove open-source fragments: adapt code from several repositories and prove the combined code satisfies the spec; partially converts unverified code (s0->s1 = 0.40, s0->s0 = 0.48), consolidates a checked implementation and extracts reusable interfaces (s1->s1 = 0.58, s1->s2 = 0.30, s1->s0 = 0.12), and over-reuse or spec drift erodes a reviewed spec (s2->s0 = 0.18, s2->s1 = 0.34, s2->s2 = 0.48). |
| 1 | Generate implementation and proof | Generate an implementation and machine-checkable proof with AI; the fast route out of unverified code (s0->s1 = 0.68, s0->s0 = 0.22), churns a checked implementation when repeated (s1->s0 = 0.34, s1->s1 = 0.46, s1->s2 = 0.20), and turns a reviewed spec into checked code while the spec remains ground truth (s2->s1 = 0.44, s2->s2 = 0.46, s2->s0 = 0.10). |
| 2 | Author and gatekeep reusable spec | Author and gatekeep a reusable specification with human review; heuristic spec-writing without an implementation risks spec drift from intent (s0->s0 = 0.58, s0->s2 = 0.26, s0->s1 = 0.16), reviewing checked code yields a spec with spec-bug regression risk (s1->s2 = 0.34, s1->s0 = 0.36, s1->s1 = 0.30), and maintaining/gatekeeping sustains a reviewed reusable spec (s2->s2 = 0.64, s2->s1 = 0.24, s2->s0 = 0.12). |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

This model formalizes the essay's argument that multiplying AI-written code creates pressure toward formal verification: AI can produce an implementation and a machine-checkable proof against a specification, humans move to declarative specs and gatekeeping of reusable spec libraries, agents reuse and adapt open-source fragments far beyond packaged libraries and prove the combined code meets the spec, and AI-assisted spec writing without careful oversight risks bugs entering through the spec itself. The decision situation is a team lead choosing among reuse-and-prove fragments, generate implementation plus proof, and author/gatekeep specifications. The model abstracts away proof-assistant tooling, language and abstraction design, library governance, and the predicted increase in human programming roles.

### Modeling choices

- The software team lead is the decision maker because the essay's division of labor still requires human choices about verification investment and spec review.
- Three hidden states capture the essay's progression from AI slop to verified code to a reviewed reusable spec that acts as ground truth.
- Three observations map to the visible signals—bug or spec gap, proof check passing, and spec adoption/review—while allowing shallow proofs and downstream proof traffic to create confusion.
- Three actions encode the essay's concrete levers: reuse and prove open-source fragments, generate implementation plus proof, and author and gatekeep reusable specifications.
- A 3x3x3 POMDP is useful because it makes spec-as-ground-truth distinct from code-level proof and captures the inversion risk where a weak spec lets proved code still be wrong, while remaining an illustrative lens.

### Parameter rationale

- A is authored so unverified code can pass a shallow proof harness (0.16), checked code still exposes spec gaps (0.20), and a reviewed spec emits downstream proofs (0.36) while still containing review-discovered gaps (0.14); these are authored illustrative priors, not fitted or estimated numbers.
- B encodes path dependence and reversal: generation moves unverified code to checked code (0.68) but churns checked implementations (s1->s0 = 0.34), reuse consolidates checked code and extracts specs (0.30) while over-reuse erodes specs (s2->s0 = 0.18), and spec authoring sustains reviewed specs (0.64) while heuristic spec-writing from unverified code risks drift (s0->s0 = 0.58).
- C = (-2.9, 0.4, 2.5) makes bugs/spec gaps the strongest penalty and a reviewed reusable spec the highest value, consistent with the essay's warning that AI slop and spec bugs threaten the verification thesis.
- D = (0.62, 0.23, 0.15) and E = (0.24, 0.52, 0.24) start mostly in unverified AI code with a habit of asking AI for another implementation-plus-proof before investing in spec review; all are illustrative priors, never fitted estimates.

### Empirical anchors

- Share of AI-written production code carrying machine-checkable proofs, and defects per line in proved versus unproved code.
- Incidence of spec defects or spec-intent drift caught after a proof check succeeds, including failed downstream integration despite local proofs.
- Number and reuse rate of reviewed specifications in shared libraries, and time spent on human gatekeeping and review of spec contributions.
- Observed reuse of open-source fragments in AI-generated code and the proof effort needed to establish that combined fragments meet a specification.

### Rival explanations

- An AI-first automation story holds that Agents can generate specs and proofs well enough without human gatekeeping; the model allows heuristic spec writing to cause spec drift but cannot represent long-run learning or trust in AI reviewers.
- A testing-first story holds that conventional tests and code review are sufficient substitutes for formal proofs; the model has no testing action and cannot compare test coverage against proof strength outside the proof-pass confusion.
- A reuse-first story holds that library composition solves verification; the model includes reuse-and-prove but abstracts package provenance, licensing, dependency drift, and adversarial open-source contributions.

### Policy reading

The contingent policy implies teams should generate implementation-plus-proof to escape unverified code quickly, use reuse-and-prove fragments to consolidate checked code and extract interfaces, and invest human gatekeeping only where a reviewed reusable spec can become ground truth; it also warns that authoring specs before code evidence or over-reusing fragments can create spec drift. For institutional design it suggests funding spec libraries and reviewer roles as separate infrastructure rather than treating proof checks as self-sufficient. The implications weaken if AI can reliably self-review specs, if proof checks become much harder to spoof, or if cost-per-proof changes relative to human review.

### Revision conditions

- Evidence that auto-generated proof harnesses rarely pass on unverified code would lower the o1-from-s0 confusion entry and reduce the value of independent proof inspection.
- Measurements showing spec libraries and open-source reuse are highly curated with low drift would raise reuse-and-prove reliability and weaken the s2 erosion entry for u0.
- Evidence that human review rarely catches spec-intent bugs or that AI reviewers match human gatekeeping would change the spec-authoring transition and the bug/spec-gap observation model.
- New evidence about how code volume affects bug rates and verification cost would be needed to calibrate C stakes and the prior over unverified code.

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
- Only three postures appear—unverified code, checked implementation, reviewed reusable spec—so spec drift from human intent is represented solely through noisy readouts and authored likelihood confusions.
- Seeds 0-4 all pass the recorded thresholds (max share 0.50-0.80, preference gain +0.170 to +1.910), though seed 1 reaches the 0.80 max-share boundary and seed 2's preference gain (+0.170) is modest; these diagnostics do not establish software-engineering outcomes.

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
