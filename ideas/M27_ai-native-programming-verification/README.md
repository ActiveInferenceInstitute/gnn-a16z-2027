<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M27 — AI-native programming changes how we design and verify software (but leave more room for human programmers)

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

**Model 27 (M27) — Spec-Led Verification Workflow.** Six-panel evidence figure for the Big Idea “AI-native programming changes how we design and verify software (but leave more room for human programmers)” (Joachim Neu; Trust Under Fire), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M27/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_artifact(3: unverified_ai_code/checked_implementation/reviewed_spec) × s_grounding(4: generated_gap/generated_sound/reused_gap/reused_sound); o0–o5 = joint observations over o_verification_signal(3: bug_or_spec_gap/proof_check_pass/spec_adopted) × o_spec_clarity(2: ambiguous_intent/precise_spec); u0 = reuse_prove_fragments; u1 = generate_impl_proof; u2 = author_gatekeep_spec. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M27.png) · [vector PDF](../../manuscript/figures/models_pdf/M27.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M27/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M27/simulation.json`. Numbers (M27.1)–(M27.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M27

These equations instantiate the shared family definitions for **M27: Spec-Led Verification Workflow** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_artifact (Verification posture, 3 levels)`; `s_grounding (Provenance and spec grounding, 4 levels)`; `o_verification_signal (Verification signal, 3 levels)`; `o_spec_clarity (Spec clarity, 2 levels)`; `u_0 = reuse_prove_fragments`; `u_1 = generate_impl_proof`; `u_2 = author_gatekeep_spec`

**M27.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `reuse_prove_fragments`, `generate_impl_proof`, and `author_gatekeep_spec`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.08427, 0.06719, 0.1047, \ldots, 0.04987, 0.003641) \;[12 entries]
\qquad \text{(M27.1)}
$$

**M27.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.217, 0.124, 0.1798, \ldots, 0.0406, 0.0224) \;[12 entries]
\qquad \text{(M27.2)}
$$

**M27.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-5, -3, -0.8, 1.2, 2.6, 4.6)
\qquad \text{(M27.3)}
$$

**M27.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M27.4)}
$$

**M27.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.26, 0.5, 0.24)
\qquad \text{(M27.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o2` — “proof_check_pass × ambiguous_intent” (index 2, C = -0.800); the prior is `D = (0.2170, 0.1240, 0.1798, 0.0992, 0.0840, 0.0480, 0.0696, 0.0384, 0.0490, 0.0280, 0.0406, 0.0224)` and the posterior after that observation is `q0 = (0.0843, 0.0672, 0.1047, 0.0672, 0.2515, 0.0494, 0.2206, 0.0406, 0.0564, 0.0046, 0.0499, 0.0036)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -2.090. Values are copied from [`evidence/worked_examples/M27.json`](../../evidence/worked_examples/M27.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — reuse_prove_fragments | (0.039, 0.025, 0.128, 0.085, 0.077, 0.041, 0.247, 0.141, 0.034, 0.017, 0.107, 0.059) | (0.245, 0.098, 0.274, 0.208, 0.088, 0.086) | -0.866 | +0.391 | -0.474 | 0.260 | 0.1757 | yes (max \|Δ\| = 5.70e-08) |
| **u1 — generate_impl_proof** (selected) | (0.118, 0.091, 0.031, 0.023, 0.233, 0.197, 0.062, 0.051, 0.089, 0.065, 0.023, 0.017) | (0.239, 0.106, 0.253, 0.236, 0.078, 0.088) | -0.825 | +0.400 | -0.425 | 0.500 | 0.7450 | yes (max \|Δ\| = 4.36e-07) |
| u2 — author_gatekeep_spec | (0.132, 0.168, 0.054, 0.069, 0.092, 0.106, 0.038, 0.043, 0.098, 0.115, 0.040, 0.046) | (0.291, 0.136, 0.170, 0.192, 0.085, 0.127) | -0.959 | +0.440 | -0.519 | 0.240 | 0.0794 | yes (max \|Δ\| = 4.35e-07) |

Highest policy probability at t = 0: u1 — generate_impl_proof, `q(π=u1) = 0.7450`, with EU = -0.825, IG = +0.400, and neg-EFE = -0.425 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — generate_impl_proof (matches highest-probability action: yes). Max |Δneg-EFE| = 4.07e-07; max |Δq(π)| = 4.36e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“generate_impl_proof”) and observation `o0` (“bug_or_spec_gap × ambiguous_intent”), the predicted next state is `p1 = (0.1178, 0.0910, 0.0310, 0.0235, 0.2332, 0.1966, 0.0623, 0.0514, 0.0887, 0.0647, 0.0232, 0.0166)`, the unnormalized update is `(0.0872, 0.0415, 0.0219, 0.0101, 0.0436, 0.0066, 0.0097, 0.0015, 0.0133, 0.0004, 0.0032, 0.0001)`, and the posterior is `q1 = (0.3646, 0.1735, 0.0915, 0.0424, 0.1826, 0.0276, 0.0407, 0.0062, 0.0555, 0.0017, 0.0132, 0.0004)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3646, 0.1735, 0.0915, 0.0424, 0.1826, 0.0276, 0.0407, 0.0062, 0.0555, 0.0017, 0.0132, 0.0004)`, with maximum absolute error 2.87e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The team lead must infer verification posture s_artifact (unverified code, checked implementation, reviewed spec) and grounding s_grounding (generated/reused code crossed with spec gap/sound) from o_verification_signal and o_spec_clarity. Shallow proofs can pass on unverified code, checked code can still hide spec gaps, and a reviewed spec with a gap can falsely look precise.

### Epistemic value

Information gain comes from actions that reveal whether code is verified, whether specs are sound, and whether provenance helps or hurts: generation probes unverified code against proof checks, reuse-and-prove tests fragment provenance and interface gaps, and spec authoring/gatekeeping raises spec quality while risking drift if grounded in unverified code.

### Pragmatic value

C_verification_signal = (-4.0, 0.2, 3.6) strongly penalizes bugs/spec gaps and rewards spec adoption, while C_spec_clarity = (-1.0, 1.0) rewards precise specification. Generation converts unverified code to checked (0.76) but churns checked code (0.34 to unverified); reuse consolidates checked code (0.60) and extracts reviewed specs (0.28) while over-reuse erodes reviewed specs (0.30); spec authoring sustains reviewed specs (0.52) and improves spec soundness most (0.46 gap->sound) while risking drift from unverified code.

### Policy reading

Design intent: generate implementation-plus-proof to escape unverified code, reuse and prove fragments to consolidate checked implementations, and invest human gatekeeping in reviewed specs with high spec quality; over-reuse and spec authoring without code evidence are misaligned. In the seed-0 factored rollout the 10-step action counts are u0/u1/u2 = [1, 4, 5] with max single-action share 0.500, preference gain +2.050, action sequence [1,1,2,2,2,1,1,0,2,2], and joint-observation sequence [2,0,4,3,5,0,1,3,4,3]. All seeds 0-4 pass the recorded thresholds (max share 0.40-0.60, preference gain +0.750 to +2.950); implications break down if the modeled domain mechanisms or observations are falsified.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 10 steps |
| Action counts (seed 0) | u0 reuse_prove_fragments = 1; u1 generate_impl_proof = 4; u2 author_gatekeep_spec = 5 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.859 |
| Max single-action share | 0.500 |
| Preference gain | +2.050 |
| Mean chosen expected utility (EU) | -0.297 |
| Mean chosen information gain (IG) | 0.408 |
| Mean chosen neg-EFE | 0.111 |
| Policy entropy (normalized mean) | 0.414 |
| Belief entropy, initial → final | 0.855 → 0.784 (reduction +0.070) |
| EFE recomputation max abs error | 4.07e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +2.050 > 0); EFE-consistency check met (max |Δneg-EFE| 4.07e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Normalized action entropy | 0.000 | 0.859 |
| Preference gain (raw nats) | +1.068 | +2.050 |
| Mean chosen EU (raw nats) | 1.050 | -0.297 |
| Mean chosen IG | 0.119 | 0.408 |

Per-model analysis: [`evidence/active_inference/M27.json`](../../evidence/active_inference/M27.json). Recomputed from `evidence/models/M27/extracted.json`, `evidence/models/M27/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.817–0.960 (mean 0.888); preference gain +0.750–+2.950 (mean +1.690); max action share 0.400–0.600 (mean 0.520).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 1 / 4 / 5 | 3 | 0.859 | +2.050 | 0.500 | met |
| 1 | 6 / 3 / 1 | 3 | 0.817 | +1.330 | 0.600 | met |
| 2 | 4 / 4 / 2 | 3 | 0.960 | +0.750 | 0.400 | met |
| 3 | 5 / 3 / 2 | 3 | 0.937 | +1.370 | 0.500 | met |
| 4 | 6 / 2 / 2 | 3 | 0.865 | +2.950 | 0.600 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — reuse_prove_fragments | u1 — generate_impl_proof | u2 — author_gatekeep_spec |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 14 (6.1%) | 183 (79.2%) | 34 (14.7%) |
| Best-IG grid points | 7 | 0 | 224 |
| Observed seed-0 action counts | 1 | 4 | 5 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.579); grid-optimal actions: u0 (reuse_prove_fragments), u1 (generate_impl_proof), u2 (author_gatekeep_spec); observed seed-0 actions: u0 (reuse_prove_fragments), u1 (generate_impl_proof), u2 (author_gatekeep_spec); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.214 | 0.214 | 0.000 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.770 | 0.490 | -0.280 |
| Preference range `max C - min C` (raw nats) | 5.000 | 9.600 | +4.600 |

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

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** Software team lead, working with human specification reviewers, choosing how a component is specified, reused, implemented, and verified.
- **Preference (`C`, modality log-preferences):** C_verification_signal = (-4, 0.2, 3.6) over outcomes (bug_or_spec_gap, proof_check_pass, spec_adopted); C_spec_clarity = (-1, 1) over outcomes (ambiguous_intent, precise_spec); the composed joint preference sums all modality vectors.
- **Dynamics (`B`, factor transitions):** B_artifact is action-controlled over ['unverified_ai_code', 'checked_implementation', 'reviewed_spec']: u0 (from unverified_ai_code: unverified_ai_code 0.54, checked_implementation 0.36, reviewed_spec 0.10, from checked_implementation: unverified_ai_code 0.12, checked_implementation 0.60, reviewed_spec 0.28, from reviewed_spec: unverified_ai_code 0.30, checked_implementation 0.46, reviewed_spec 0.24); u1 (from unverified_ai_code: unverified_ai_code 0.16, checked_implementation 0.76, reviewed_spec 0.08, from checked_implementation: unverified_ai_code 0.36, checked_implementation 0.44, reviewed_spec 0.20, from reviewed_spec: unverified_ai_code 0.08, checked_implementation 0.44, reviewed_spec 0.48); u2 (from unverified_ai_code: unverified_ai_code 0.61, checked_implementation 0.16, reviewed_spec 0.23, from checked_implementation: unverified_ai_code 0.37, checked_implementation 0.34, reviewed_spec 0.29, from reviewed_spec: unverified_ai_code 0.15, checked_implementation 0.31, reviewed_spec 0.54). B_grounding is action-controlled over ['generated_gap', 'generated_sound', 'reused_gap', 'reused_sound']: u0 (from generated_gap: generated_gap 0.22, generated_sound 0.08, reused_gap 0.50, reused_sound 0.20, from generated_sound: generated_gap 0.10, generated_sound 0.20, reused_gap 0.24, reused_sound 0.46, from reused_gap: generated_gap 0.12, generated_sound 0.04, reused_gap 0.60, reused_sound 0.24, from reused_sound: generated_gap 0.05, generated_sound 0.11, reused_gap 0.29, reused_sound 0.55); u1 (from generated_gap: generated_gap 0.55, generated_sound 0.31, reused_gap 0.09, reused_sound 0.05, from generated_sound: generated_gap 0.24, generated_sound 0.62, reused_gap 0.04, reused_sound 0.10, from reused_gap: generated_gap 0.46, generated_sound 0.26, reused_gap 0.18, reused_sound 0.10, from reused_sound: generated_gap 0.20, generated_sound 0.52, reused_gap 0.08, reused_sound 0.20); u2 (from generated_gap: generated_gap 0.39, generated_sound 0.35, reused_gap 0.14, reused_sound 0.12, from generated_sound: generated_gap 0.15, generated_sound 0.59, reused_gap 0.05, reused_sound 0.21, from reused_gap: generated_gap 0.36, generated_sound 0.32, reused_gap 0.17, reused_sound 0.15, from reused_sound: generated_gap 0.14, generated_sound 0.54, reused_gap 0.06, reused_sound 0.26).
- **Prior (`D`, factor priors):** D_artifact = (0.62, 0.24, 0.14) over ['unverified_ai_code', 'checked_implementation', 'reviewed_spec']; D_grounding = (0.35, 0.2, 0.29, 0.16) over ['generated_gap', 'generated_sound', 'reused_gap', 'reused_sound']; factor priors compose into the joint prior over all joint states.
- **Habit (`E`, action prior):** E = (0.26, 0.5, 0.24) over actions (reuse_prove_fragments, generate_impl_proof, author_gatekeep_spec).
- **Key tradeoff:** Escaping AI slop quickly with generation-plus-proof versus consolidating checked code with reuse-and-prove fragments and investing human gatekeeping in reusable specs; spec authoring is risky when grounded in unverified code, and over-reuse can erode reviewed specs.
- **Horizon:** 10 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_artifact` | Verification posture | 3 | unverified_ai_code / checked_implementation / reviewed_spec | Formal status of the implementation and specification. |
| 1 | `s_grounding` | Provenance and spec grounding | 4 | generated_gap / generated_sound / reused_gap / reused_sound | Cross-product of code provenance (freshly generated vs reused open-source fragments) and specification quality (spec gap vs spec sound). |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_verification_signal` | Verification signal | 3 | bug_or_spec_gap / proof_check_pass / spec_adopted | Observed defect, proof result, or spec-adoption signal. |
| 1 | `o_spec_clarity` | Spec clarity | 2 | ambiguous_intent / precise_spec | Observed clarity of the specification. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Specification as ground truth | `institution` | A human-reviewed specification acts as the authoritative target against which implementations and proofs are judged. | s_artifact reviewed_spec level, s_grounding spec_sound levels, and o_verification_signal spec_adopted outcome. |
| AI proof harness | `instrument` | AI generates an implementation together with a machine-checkable proof, though a shallow harness can pass unverified code. | Action u1 generate_impl_proof and the false proof_check_pass probability (0.16) on unverified code in A_verification_signal. |
| Spec-intent drift | `failure_mode` | Bugs can enter through an ambiguous or heuristic specification that fails to capture human intent, even when code is proved against it. | s_grounding generated_gap and reused_gap levels, o_spec_clarity ambiguous_intent, and B_grounding gap->sound transition probabilities (0.32-0.66 by action). |
| Open-source fragment reuse | `action_lever` | Agents copy, adapt, and combine code fragments from repositories far beyond packaged libraries and prove the combined result. | Action u0 reuse_prove_fragments and s_grounding provenance transitions toward reused levels (0.70 fresh->reused, 0.84 reused stays). |
| Human gatekeeping review | `actor` | Humans carefully review contributions to reusable spec libraries because the spec is the ground truth. | Action u2 author_gatekeep_spec and B_grounding spec-quality transitions (u2 gap->sound 0.46, sound stays 0.78); C_spec_clarity rewards precise_spec. |
| Checked-code churn | `failure_mode` | Repeated generation can break an already verified implementation and return it to unverified status. | B_artifact u1 from checked_implementation: 0.34 to unverified_ai_code, 0.46 stays checked, 0.20 reviewed_spec. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | reuse_prove_fragments | Action reuse_prove_fragments acts through action slice u0: s_artifact: unverified_ai_code->unverified_ai_code 0.54; checked_implementation->checked_implementation 0.60; reviewed_spec->checked_implementation 0.46 \| s_grounding: generated_gap->reused_gap 0.50; generated_sound->reused_sound 0.46; reused_gap->reused_gap 0.60; reused_sound->reused_sound 0.55. |
| 1 | generate_impl_proof | Action generate_impl_proof acts through action slice u1: s_artifact: unverified_ai_code->checked_implementation 0.76; checked_implementation->checked_implementation 0.44; reviewed_spec->reviewed_spec 0.48 \| s_grounding: generated_gap->generated_gap 0.55; generated_sound->generated_sound 0.62; reused_gap->generated_gap 0.46; reused_sound->generated_sound 0.52. |
| 2 | author_gatekeep_spec | Action author_gatekeep_spec acts through action slice u2: s_artifact: unverified_ai_code->unverified_ai_code 0.61; checked_implementation->unverified_ai_code 0.37; reviewed_spec->reviewed_spec 0.54 \| s_grounding: generated_gap->generated_gap 0.39; generated_sound->generated_sound 0.59; reused_gap->generated_gap 0.36; reused_sound->generated_sound 0.54. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

This model formalizes the essay's argument that multiplying AI-written code creates pressure toward formal verification: AI can produce an implementation and a machine-checkable proof against a specification, humans move to declarative specs and gatekeeping of reusable spec libraries, agents reuse and adapt open-source fragments and prove the combined code meets the spec, and AI-assisted spec writing without careful oversight risks bugs entering through the spec itself. The decision situation is a team lead choosing among reusing/proving fragments, generating implementation plus proof, and authoring/gatekeeping specs. The model abstracts proof-assistant tooling, language design, and library governance into two state factors: a 3-level artifact posture and a 4-level grounding cross-product of code provenance and specification quality.

### Modeling choices

- The software team lead is the decision maker because the essay's division of labor still requires human choices about verification investment and spec review.
- Two state factors structure the model: s_artifact (unverified_ai_code, checked_implementation, reviewed_spec) captures verification posture and s_grounding (generated_gap, generated_sound, reused_gap, reused_sound) folds provenance and spec quality into one 4-level factor.
- Two observation modalities separate verification results (bug_or_spec_gap, proof_check_pass, spec_adopted) from specification clarity (ambiguous_intent, precise_spec), exposing both shallow proof passes and false confidence in a reviewed-but-gapped spec.
- Three actions encode the essay's concrete levers: reuse_prove_fragments, generate_impl_proof, and author_gatekeep_spec.
- A 12-joint-state, 6-joint-observation factored POMDP is small enough to simulate quickly while distinguishing spec quality from implementation proof status, which a flat 3-state model cannot.

### Parameter rationale

- A_verification_signal is authored so unverified code reads bugs 0.86 in generated_gap with shallow proof passes 0.08, checked code reads proof 0.68-0.78, and reviewed specs emit downstream proof traffic 0.30-0.36; A_spec_clarity lets reviewed_spec with a gap look precise 0.32, an illustrative false-confidence confusion; these are authored priors, never fitted numbers.
- B_artifact and B_grounding encode path dependence and reversals: generation converts unverified code (0.74) but churns checked code (0.34 to unverified), reuse consolidates checked code (0.60) and extracts specs (0.28) while over-reuse erodes reviewed specs (0.30), spec authoring sustains reviewed specs (0.66) but drifts from unverified code (0.56) and improves spec soundness most (0.66 gap->sound vs 0.32 reuse and 0.38 generation).
- C_verification_signal = (-4.0, 0.2, 3.6) and C_spec_clarity = (-1.0, 1.0) make spec review and proof verification the stakes while strongly penalizing bugs and ambiguity; all are illustrative stakes, not fitted utilities.
- D_artifact = (0.62, 0.24, 0.14), D_grounding = (0.352, 0.198, 0.288, 0.162), and E = (0.26, 0.50, 0.24) start mostly in generated_gap unverified code with a generation habit; all are authored illustrative priors.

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

Design intent: generate implementation-plus-proof to escape unverified code, reuse and prove fragments to consolidate checked implementations, and invest human gatekeeping in reviewed specs with high spec quality; over-reuse and spec authoring without code evidence are misaligned. In the seed-0 factored rollout the 10-step action counts are u0/u1/u2 = [1, 4, 5] with max single-action share 0.500, preference gain +2.050, action sequence [1,1,2,2,2,1,1,0,2,2], and joint-observation sequence [2,0,4,3,5,0,1,3,4,3]. All seeds 0-4 pass the recorded thresholds (max share 0.40-0.60, preference gain +0.750 to +2.950); implications break down if the modeled domain mechanisms or observations are falsified.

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

- This is a 12-joint-state, 6-joint-observation illustrative factored categorical POMDP (state factors s_artifact and s_grounding, observation modalities o_verification_signal and o_spec_clarity), not an empirical forecast or test of the 2027 thesis; all matrix entries are authored illustrative priors, not fitted estimates.
- The model compresses a rich real situation into two state factors and two observation modalities; the folded mechanisms (Specification as ground truth; AI proof harness; Spec-intent drift) are represented only through factor levels, transition entries, and custom-element notes.
- Seeds 0-4 all pass the recorded thresholds (max single-action share 0.40-0.60, preference gain +0.750 to +2.950); clearing these diagnostics does not establish real-world validity or a unique policy optimum.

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
