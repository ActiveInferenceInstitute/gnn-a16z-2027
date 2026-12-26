<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M04 — The next killer model use case is physical design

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
| Code | `M04` |
| Number | 4 |
| GNN model name | Physical Design Verification Loop |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Intelligence Gets Physical |
| Title | The next killer model use case is physical design |
| Contributors | Shangda Xu |
| Contributor team | Growth |
| Source heading | Shangda Xu, Growth: The next killer model use case is physical design |
| Source | [source anchor](https://www.a16z.news/i/229501557/shangda-xu-growth-the-next-killer-model-use-case-is-physical-design) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 4 (M04) — Physical Design Verification Loop: six-panel evidence figure](../../manuscript/figures/models/M04.png)

**Model 4 (M04) — Physical Design Verification Loop.** Six-panel evidence figure for the Big Idea “The next killer model use case is physical design” (Shangda Xu; Intelligence Gets Physical), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M04/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 3 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (4 action slices u0–u3; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_verification_stage(3: unverified_design/digitally_verified/physically_validated) × s_rules_and_physical_base(4: incomplete_stable/incomplete_nondeterministic/spelled_out_stable/spelled_out_nondeterministic); o0–o11 = joint observations over o_verification_readout(3: rule_failures/digital_checks_pass/physical_test_confirms) × o_rule_audit_signal(2: rules_ambiguous/rules_spelled_out) × o_prototype_yield(2: prototype_fails_variance/working_prototype_measured); u0 = Edit and check CAD loop; u1 = Codify design rules; u2 = Simulate with world model; u3 = Build, measure, and test. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M04.png) · [vector PDF](../../manuscript/figures/models_pdf/M04.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M04/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M04/simulation.json`. Numbers (M04.1)–(M04.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M04

These equations instantiate the shared family definitions for **M04: Physical Design Verification Loop** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_verification_stage (Verification stage, 3 levels)`; `s_rules_and_physical_base (Rules and physical variance base, 4 levels)`; `o_verification_readout (Verification readout, 3 levels)`; `o_rule_audit_signal (Rule audit signal, 2 levels)`; `o_prototype_yield (Prototype yield signal, 2 levels)`; `u_0 = Edit and check CAD loop`; `u_1 = Codify design rules`; `u_2 = Simulate with world model`; `u_3 = Build, measure, and test`

**M04.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 4 actions are `Edit and check CAD loop`, `Codify design rules`, `Simulate with world model`, and `Build, measure, and test`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.3908, 0.1552, 0.0455, \ldots, 0.001716, 0.0009598) \;[12 entries]
\qquad \text{(M04.1)}
$$

**M04.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.2661, 0.1035, 0.1371, \ldots, 0.03182, 0.01238) \;[12 entries]
\qquad \text{(M04.2)}
$$

**M04.3 Expected utility.**

The log-preference vector $C$ ranks the 12 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{11} q_u(o)\,C[o], \qquad C = (-1.8, -1.15, -1.2, -0.55, -0.35, 0.3, 0.25, 0.9, 1.35, 2, 1.95, 2.6)
\qquad \text{(M04.3)}
$$

**M04.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{11} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M04.4)}
$$

**M04.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{3} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.32, 0.2, 0.22, 0.26)
\qquad \text{(M04.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o4` — “digital_checks_pass × rules_ambiguous × prototype_fails_variance” (index 4, C = -0.350); the prior is `D = (0.2661, 0.1035, 0.1371, 0.0533, 0.1473, 0.0573, 0.0759, 0.0295, 0.0618, 0.0240, 0.0318, 0.0124)` and the posterior after that observation is `q0 = (0.3908, 0.1552, 0.0455, 0.0177, 0.2186, 0.1024, 0.0183, 0.0077, 0.0262, 0.0151, 0.0017, 0.0010)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.281. Values are copied from [`evidence/worked_examples/M04.json`](../../evidence/worked_examples/M04.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Edit and check CAD loop | (0.130, 0.065, 0.028, 0.014, 0.350, 0.177, 0.073, 0.036, 0.070, 0.037, 0.014, 0.007) | (0.176, 0.056, 0.069, 0.030, 0.226, 0.099, 0.093, 0.051, 0.078, 0.055, 0.036, 0.031) | -0.095 | +0.286 | +0.191 | 0.320 | 0.0024 | yes (max \|Δ\| = 2.27e-08) |
| **u1 — Codify design rules** (selected) | (0.055, 0.027, 0.145, 0.072, 0.091, 0.046, 0.237, 0.120, 0.038, 0.020, 0.097, 0.051) | (0.093, 0.032, 0.145, 0.071, 0.100, 0.049, 0.159, 0.107, 0.041, 0.038, 0.075, 0.090) | +0.209 | +0.387 | +0.597 | 0.200 | 0.9739 | yes (max \|Δ\| = 7.51e-08) |
| u2 — Simulate with world model | (0.237, 0.117, 0.065, 0.032, 0.181, 0.093, 0.047, 0.024, 0.108, 0.057, 0.027, 0.014) | (0.219, 0.050, 0.088, 0.030, 0.202, 0.074, 0.084, 0.042, 0.076, 0.061, 0.036, 0.037) | -0.172 | +0.383 | +0.211 | 0.220 | 0.0022 | yes (max \|Δ\| = 1.89e-08) |
| u3 — Build, measure, and test | (0.237, 0.117, 0.087, 0.042, 0.120, 0.062, 0.042, 0.021, 0.134, 0.070, 0.045, 0.024) | (0.211, 0.047, 0.097, 0.032, 0.181, 0.066, 0.084, 0.043, 0.078, 0.070, 0.042, 0.049) | -0.095 | +0.437 | +0.342 | 0.260 | 0.0215 | yes (max \|Δ\| = 2.13e-07) |

Highest policy probability at t = 0: u1 — Codify design rules, `q(π=u1) = 0.9739`, with EU = +0.209, IG = +0.387, and neg-EFE = +0.597 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Codify design rules (matches highest-probability action: yes). Max |Δneg-EFE| = 2.13e-07; max |Δq(π)| = 8.03e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Codify design rules”) and observation `o0` (“rule_failures × rules_ambiguous × prototype_fails_variance”), the predicted next state is `p1 = (0.0555, 0.0274, 0.1455, 0.0717, 0.0913, 0.0463, 0.2372, 0.1198, 0.0378, 0.0197, 0.0973, 0.0505)`, the unnormalized update is `(0.0238, 0.0136, 0.0153, 0.0085, 0.0118, 0.0082, 0.0054, 0.0033, 0.0013, 0.0012, 0.0005, 0.0004)`, and the posterior is `q1 = (0.2554, 0.1454, 0.1641, 0.0911, 0.1270, 0.0874, 0.0580, 0.0359, 0.0142, 0.0123, 0.0050, 0.0042)`. PyMDP's committed `simulation.beliefs[1]` is `(0.2554, 0.1454, 0.1641, 0.0911, 0.1270, 0.0874, 0.0580, 0.0359, 0.0142, 0.0123, 0.0050, 0.0042)`, with maximum absolute error 4.64e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

Verification stage, rule coverage, and physical variance are hidden: unverified designs can pass digital checks through rule gaps (o1 false positives in A_verification_readout), digitally verified designs can fail due to non-determinism, and the uncontrolled physical-variance factor adds persistent noise. Joint belief spans 12 combinations of s_verification_stage and s_rules_and_physical_base.

### Epistemic value

CAD edit-check and rule codification test the rule side, simulation tests physical risks from partial verification, and build-measure-test tests physical survival under non-determinism; rule-audit and prototype-yield modalities separate missing rules from true physical failure. Exact IG/EU values are generated in evidence, not hard-coded here.

### Pragmatic value

C_verification_readout=(-1.40,0.05,1.75), C_rule_audit_signal=(-0.20,0.40), and C_prototype_yield=(-0.20,0.45) sum across modalities, strongly valuing physical test confirmation over digital passes. Exact decompositions are generated in evidence.

### Policy reading

Contingent policy should edit-check and codify rules on unverified designs, use simulation to catch physical risks before expensive builds, and commit to build-measure-test when digitally verified; repeated edits or builds at the validated frontier can churn or regress under non-determinism. Exact seed traces and metrics belong to generated evidence.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 17 variables, 20 connections; horizon 14 steps |
| Action counts (seed 0) | u0 Edit and check CAD loop = 0; u1 Codify design rules = 5; u2 Simulate with world model = 4; u3 Build, measure, and test = 5 |
| Distinct actions (of 4, descriptive) | 3 |
| Normalized action entropy | 0.789 |
| Max single-action share | 0.357 |
| Preference gain | +0.774 |
| Mean chosen expected utility (EU) | 0.636 |
| Mean chosen information gain (IG) | 0.360 |
| Mean chosen neg-EFE | 0.996 |
| Policy entropy (normalized mean) | 0.512 |
| Belief entropy, initial → final | 0.693 → 0.500 (reduction +0.193) |
| EFE recomputation max abs error | 4.99e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.357 ≤ 0.8); preference-gain check met (PG +0.774 > 0); EFE-consistency check met (max |Δneg-EFE| 4.99e-07 ≤ 0.01); distinct-actions descriptive = 3/4 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 4) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.357 (met) |
| Normalized action entropy | 0.000 | 0.789 |
| Preference gain (raw nats) | +0.955 | +0.774 |
| Mean chosen EU (raw nats) | 1.135 | 0.636 |
| Mean chosen IG | 0.221 | 0.360 |

Per-model analysis: [`evidence/active_inference/M04.json`](../../evidence/active_inference/M04.json). Recomputed from `evidence/models/M04/extracted.json`, `evidence/models/M04/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.644–0.789 (mean 0.730); preference gain +0.774–+1.706 (mean +1.107); max action share 0.357–0.643 (mean 0.486).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 5 / 4 / 5 | 3 | 0.789 | +0.774 | 0.357 | met |
| 1 | 0 / 2 / 3 / 9 | 3 | 0.644 | +0.988 | 0.643 | met |
| 2 | 0 / 3 / 6 / 5 | 3 | 0.765 | +1.149 | 0.429 | met |
| 3 | 0 / 5 / 3 / 6 | 3 | 0.765 | +0.917 | 0.429 | met |
| 4 | 0 / 2 / 8 / 4 | 3 | 0.689 | +1.706 | 0.571 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Edit and check CAD loop | u1 — Codify design rules | u2 — Simulate with world model | u3 — Build, measure, and test |
| --- | ---: | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 3 (1.3%) | 149 (64.5%) | 17 (7.4%) | 62 (26.8%) |
| Best-IG grid points | 0 | 17 | 18 | 196 |
| Observed seed-0 action counts | 0 | 5 | 4 | 5 |

`n_optimal_actions = 4/4` (normalized simplex action entropy 0.638); grid-optimal actions: u0 (Edit and check CAD loop), u1 (Codify design rules), u2 (Simulate with world model), u3 (Build, measure, and test); observed seed-0 actions: u1 (Codify design rules), u2 (Simulate with world model), u3 (Build, measure, and test); unused in seed 0: u0 (Edit and check CAD loop); grid-optimal actions never observed (unexercised key actions): u0 (Edit and check CAD loop); observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 3 of 4 actions in its seed-0 rollout; the unused action is policy-optimal on part of the belief simplex but unexercised at seed 0, while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.217 | 0.176 | -0.041 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.758 | 0.554 | -0.204 |
| Preference range `max C - min C` (raw nats) | 4.400 | 4.400 | 0.000 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

In 2027, electrical and mechanical engineering will get the fast edit-check-retry loop that made coding LLMs' first killer use case, limited by the slower, costlier, and less deterministic physical world.

### Request or prediction

Xu predicts AI-assisted physical design loops will let engineers explore far more design options by editing designs, running spelled-out CAD and electrical checks in seconds, and retrying, with better simulation catching problems before costly builds.

### Source excerpt

> AI can edit a design, run those checks, and try again, letting engineers explore options they’d never have had time to consider.

Source: [Shangda Xu, Growth: The next killer model use case is physical design](https://www.a16z.news/i/229501557/shangda-xu-growth-the-next-killer-model-use-case-is-physical-design) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Coding had abundant training code and could test and retry in seconds, enabling a fast LLM improvement loop.
2. CAD and chip layouts are verifiable when design rules are spelled out, such as alignment, collision, and fixed dimensions.
3. AI can edit a design, run those checks, and try again, letting engineers explore options they would never have had time to consider.
4. The physical world is less deterministic and closer-to-product verification requires slow, costly build-measure-test loops with human expertise.
5. Better simulation and world models catch problems such as an overheating board before building, lowering the cost of reaching a working prototype and making small-batch products viable.

### Bottleneck

The physical world is less deterministic than software—the same file on the same machine can produce slightly different parts—and verification grows slower, costlier, and more expert-dependent closer to a finished product.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** Physical-design engineer or AI design agent choosing which verification step to take next in the edit-check-test loop for an electrical or mechanical design.
- **Preference (`C`, modality log-preferences):** Joint preference sums modality log-preferences so a joint outcome is preferred according to the sum of its modality outcomes: C_verification_readout=(-1.4, 0.05, 1.75) ranks 0:rule_failures < 1:digital_checks_pass < 2:physical_test_confirms; C_rule_audit_signal=(-0.2, 0.4) ranks 0:rules_ambiguous < 1:rules_spelled_out; C_prototype_yield=(-0.2, 0.45) ranks 0:prototype_fails_variance < 1:working_prototype_measured. Contrasts across modalities encode the stakes of the situation.
- **Dynamics (`B`, factor transitions):** The CAD edit-check loop fixes rule violations on unverified designs but churns validated ones, codifying design rules makes checks verifiable, simulation catches physical risks without validating atoms, and build-measure-test converts digital verification into physical validation while non-deterministic parts risk regression. B_verification_stage over ['unverified_design', 'digitally_verified', 'physically_validated']: u0 Edit and check CAD loop: unverified_design->(0.30, 0.62, 0.08), digitally_verified->(0.14, 0.68, 0.18), physically_validated->(0.10, 0.52, 0.38); u1 Codify design rules: unverified_design->(0.42, 0.46, 0.12), digitally_verified->(0.12, 0.58, 0.30), physically_validated->(0.06, 0.30, 0.64); u2 Simulate with world model: unverified_design->(0.68, 0.24, 0.08), digitally_verified->(0.10, 0.54, 0.36), physically_validated->(0.04, 0.24, 0.72); u3 Build, measure, and test: unverified_design->(0.74, 0.18, 0.08), digitally_verified->(0.08, 0.34, 0.58), physically_validated->(0.10, 0.38, 0.52) B_rules_and_physical_base over ['incomplete_stable', 'incomplete_nondeterministic', 'spelled_out_stable', 'spelled_out_nondeterministic']: u0 Edit and check CAD loop: incomplete_stable->(0.74, 0.16, 0.08, 0.02), incomplete_nondeterministic->(0.27, 0.63, 0.03, 0.07), spelled_out_stable->(0.10, 0.02, 0.72, 0.16), spelled_out_nondeterministic->(0.04, 0.08, 0.26, 0.62); u1 Codify design rules: incomplete_stable->(0.25, 0.05, 0.57, 0.13), incomplete_nondeterministic->(0.09, 0.21, 0.21, 0.49), spelled_out_stable->(0.05, 0.01, 0.77, 0.17), spelled_out_nondeterministic->(0.02, 0.04, 0.28, 0.66); u2 Simulate with world model: incomplete_stable->(0.71, 0.15, 0.11, 0.03), incomplete_nondeterministic->(0.26, 0.60, 0.04, 0.10), spelled_out_stable->(0.10, 0.02, 0.72, 0.16), spelled_out_nondeterministic->(0.04, 0.08, 0.26, 0.62); u3 Build, measure, and test: incomplete_stable->(0.66, 0.14, 0.16, 0.04), incomplete_nondeterministic->(0.24, 0.56, 0.06, 0.14), spelled_out_stable->(0.11, 0.03, 0.71, 0.15), spelled_out_nondeterministic->(0.04, 0.10, 0.26, 0.60)
- **Prior (`D`, factor priors):** The joint prior is the product of independent factor priors (renormalized if needed): D_verification_stage=(0.56, 0.31, 0.13) over 0=unverified_design, 1=digitally_verified, 2=physically_validated; D_rules_and_physical_base=(0.4752, 0.1848, 0.2448, 0.0952) over 0=incomplete_stable, 1=incomplete_nondeterministic, 2=spelled_out_stable, 3=spelled_out_nondeterministic, representing the situation's starting point before any observations.
- **Habit (`E`, action prior):** E=(0.32, 0.2, 0.22, 0.26) is a non-uniform habit prior over actions u0=Edit and check CAD loop, u1=Codify design rules, u2=Simulate with world model, u3=Build, measure, and test. Habit tilts toward fast CAD edit-check loops and rule work, echoing the software coding-loop analogy.
- **Key tradeoff:** Fast cheap digital checks and simulation cycles versus slow costly non-deterministic build-measure-test loops that alone establish physical validation; rule gaps and physical variance make both digital passes and physical failures noisy.
- **Horizon:** 14 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_verification_stage` | Verification stage | 3 | unverified_design / digitally_verified / physically_validated | Whether the design is unverified, digitally verified, or physically validated. |
| 1 | `s_rules_and_physical_base` | Rules and physical variance base | 4 | incomplete_stable / incomplete_nondeterministic / spelled_out_stable / spelled_out_nondeterministic | Combined rule coverage and exogenous physical manufacturing variance (rule coverage is action-conditioned; variance persists as an exogenous component). |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_verification_readout` | Verification readout | 3 | rule_failures / digital_checks_pass / physical_test_confirms | Noisy verification signal mixing false digital passes, non-deterministic failures, and physical confirmation. |
| 1 | `o_rule_audit_signal` | Rule audit signal | 2 | rules_ambiguous / rules_spelled_out | Whether the rule set is spelled out enough for verifiable CAD checks. |
| 2 | `o_prototype_yield` | Prototype yield signal | 2 | prototype_fails_variance / working_prototype_measured | Whether real build and measurement yield a working prototype. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Spelled-out rulebook | `instrument` | Alignment, collision, dimension, and electrical rules make CAD behavior machine-verifiable. | State factor s_rules_and_physical_base and action u1 Codify design rules. |
| Rule-gap false digital pass | `failure_mode` | Incomplete rule sets let an unverified design pass digital checks. | A_verification_readout o1 false-positive mass when s_rules_and_physical_base is incomplete. |
| Physical non-determinism | `state_mechanism` | The same design file on the same machine can produce slightly different parts, making physical validation noisy. | Uncontrolled factor s_rules_and_physical_base with fixed B_rules_and_physical_base and A_prototype_yield penalty. |
| Fast CAD edit-check loop | `feedback` | AI edits a design and reruns spelled-out checks in seconds, exploring more options quickly. | Action u0 Edit and check CAD loop and B_verification_stage u0. |
| Overheating board simulation | `instrument` | Better simulation and world models catch thermal or electrical problems before building. | Action u2 Simulate with world model and A_verification_readout transitions. |
| Slow expert prototype test | `resource` | Closer to product, build-measure-test gets slower, costlier, and more dependent on human expertise. | Action u3 Build, measure, and test and high-stakes C_verification_readout. |
| Small-batch prototype economics | `threshold` | Cheaper paths to a working prototype make products for a few hundred customers viable. | C_verification_readout and C_prototype_yield preference stakes. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Edit and check CAD loop | Have AI edit the design and rerun spelled-out geometric or electrical checks in seconds. |
| 1 | Codify design rules | Spell out alignment, collision, dimension, and electrical rules so machines can verify them. |
| 2 | Simulate with world model | Use simulation to catch thermal or electrical problems before building. |
| 3 | Build, measure, and test | Commit to a slow, costly physical prototype loop with real parts and human expertise. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Shangda Xu's argument that physical design is the next coding-like AI use case: CAD and chip-layout checks are verifiable when rules are spelled out (alignment, collision, fixed dimensions), so AI can edit-check-retry in seconds and explore more designs, while physical verification is slower, costlier, less deterministic (the same file can yield slightly different parts), and more dependent on human expertise closer to product; better simulation and world models catch problems like overheating before builds and cheaper prototypes can make small-batch products viable. It models an engineer or AI design agent choosing CAD loop, simulation, or build-measure-test; it abstracts away specific EDA/MCAD tools, rule complexity, prototyping costs, and certification regimes. In v6 the model is a factored categorical POMDP with state factors s_verification_stage (3 levels: unverified_design, digitally_verified, physically_validated), s_rules_and_physical_base (4 levels: incomplete_stable, incomplete_nondeterministic, spelled_out_stable, spelled_out_nondeterministic), observation modalities o_verification_readout (3 levels), o_rule_audit_signal (2 levels), o_prototype_yield (2 levels), and actions u0=Edit and check CAD loop, u1=Codify design rules, u2=Simulate with world model, u3=Build, measure, and test.

### Modeling choices

- The decision maker is a physical-design engineer or AI design agent choosing the next verification step in the edit-check-test loop.
- Two state factors separate verification stage (3) and a combined rules/physical-variance base (4: incomplete/spelled-out rules crossed with stable/nondeterministic parts), giving 12 joint states while keeping physical non-determinism as a persistent component.
- Three modalities separate verification readout (3), rule audit signal (2), and prototype yield (2) for 12 joint observations, making false digital passes and noisy physical failures explicit.
- Four actions distinguish CAD edit-check, codifying rules, simulation with world models, and build-measure-test because the essay contrasts fast verifiable CAD loops with slower physical prototypes.
- C strongly prices physical confirmation above digital passes and failures, D starts mostly unverified, and E favors CAD/rule work; the factored lens makes rule-gap and variance risks explicit while omitting detailed EDA/MCAD tool semantics.

### Parameter rationale

- Observation confusions are authored illustrative priors: o_verification_readout maps state (0, 0) to (0.58, 0.37, 0.05) and state (2, 3) to (0.13, 0.23, 0.64); o_rule_audit_signal maps state (0, 0) to (0.86, 0.14) and state (2, 3) to (0.14, 0.86); o_prototype_yield maps state (0, 0) to (0.86, 0.14) and state (2, 3) to (0.44, 0.56). These A matrices define 3 conditionally independent modalities across 2 factors and are hand-set, never fitted or estimated numbers.
- Transition mechanisms are hand-authored: B_verification_stage action 0 sends level0->(0.30, 0.62, 0.08) and level2->(0.10, 0.52, 0.38), action 1 sends level0->(0.42, 0.46, 0.12) and level2->(0.06, 0.30, 0.64); B_rules_and_physical_base action 0 sends level0->(0.74, 0.16, 0.08, 0.02) and level3->(0.04, 0.08, 0.26, 0.62), action 1 sends level0->(0.25, 0.05, 0.57, 0.13) and level3->(0.02, 0.04, 0.28, 0.66). Each controlled B tensor uses action slices with rows next state and columns previous state and is an illustrative prior, not estimated data.
- Preference stakes use C_verification_readout=(-1.4, 0.05, 1.75) C_rule_audit_signal=(-0.2, 0.4) C_prototype_yield=(-0.2, 0.45); D_verification_stage=(0.56, 0.31, 0.13) D_rules_and_physical_base=(0.4752, 0.1848, 0.2448, 0.0952); E=(0.32, 0.2, 0.22, 0.26). These are authored illustrative log-preferences, priors, and habits, not fitted numbers.
- The factored model has 2 state factors (12 joint states), 3 observation modalities (12 joint observations), 4 actions, and horizon 14; the 3x3x3 flat lens is intentionally replaced to expose cross-factor mechanisms, while still being an illustrative coarse model, not an empirical forecast.

### Empirical anchors

- Time and cost per CAD edit-check cycle versus simulation and physical build-test cycles, anchoring the B transition effort assumptions.
- Defect escape rate from spelled-out rule checks and simulation to physical builds, calibrating the false-positive A entries.
- Variation in dimensions or performance across repeated builds from the same design file, anchoring physical non-determinism and s2 regression risk.
- Number of design options explored per engineer-hour and cost to reach a working prototype, testing whether faster digital loops expand exploration as the essay predicts.

### Rival explanations

- Physical verification may remain dominated by certification and test standards that cannot be compressed by AI edit-check loops, making simulation and builds strictly sequential rather than substitutable.
- Digital checks may become so comprehensive that physical prototypes are rarely needed except for final qualification, weakening the distinctive value of physical validation.
- Human expertise and tacit test know-how rather than simulation quality may be the main bottleneck, which the three-action model only reflects through noisy outcomes.

### Policy reading

The model implies using fast CAD edit-check loops and rule codification to resolve verifiable defects, simulation to catch thermal/electrical risks before fabrication, and build-measure-test to reach physical validation, while avoiding unnecessary churn or repeated builds at the validated frontier. These implications break down when explicit rule coverage is incomplete, when certification demands physical tests regardless of simulation, or when non-determinism is too small or too large for the assumed transitions.

### Revision conditions

- If field data show digital rule checks catch nearly all defects before build, reduce the A false-pass rate and the marginal value of physical builds.
- If repeated builds at the validated frontier are more deterministic than assumed, raise the s2 build success and lower simulation hold advantages.
- If simulation models improve enough to substitute for build-test cycles, shift the B simulation transitions and the C valuation of physical confirmation.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `cad_rule_check_result` | `evidence` | Results of spelled-out electrical and mechanical CAD checks such as timing, alignment, collision, and dimension rules. |
| `simulation_prediction_signal` | `information` | Predictions from simulation or world models about physical behavior such as thermal risk before a prototype is built. |
| `physical_test_measurement` | `evidence` | Measurements returned from real-world build and test of a physical prototype. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `design_iteration_action` | `option` | Chosen next loop action (AI edit-and-check, simulation, or physical build/test) that prototype and manufacturing models can treat as an observation. |
| `design_verification_stage` | `state` | Inferred verification stage of the design passed to downstream tooling and prototype-economics models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** AI edit-check and simulation loops explore many more design options at low cost, catch defects before fabrication, and reduce physical build-test cycles needed to reach a working prototype so small-batch products become viable.
- **Failure signal:** Physical non-determinism and verification gaps hide defects until expensive real-world builds, so physical loops stay slow and costly and prototype economics do not improve.
- **Observable metrics:**
  - time from design edit to verified rule check
  - number of physical build-test cycles per working prototype
  - cost to reach a working prototype
  - defect escape rate from digital checks and simulation to physical build
  - number of design options explored per engineer-hour

## Assumptions and limits

- This is a coarse illustrative factored categorical POMDP (schema 2.0, 12 joint states, 12 joint observations, 4 actions), not a 3x3x3 model, an empirical forecast, or a test of the thesis.
- All observation likelihoods, transition probabilities, preferences, priors, habits, and horizon values are hand-set illustrative priors chosen to encode the essay's qualitative mechanisms; they are not fitted or estimated from field data.
- State factors and observation modalities are conditionally independent given the action and joint state by construction (product A and B), which simplifies real-world correlations and omits detailed institutional, financial, and technical constraints.
- Simulation behavior (distinct actions, preference gain, and seed traces) diagnoses the authored matrices under a horizon-1 PyMDP policy with gamma=16 and is not evidence of real-world efficacy; exact traces and metrics belong to generated evidence.
- Custom elements describe domain mechanisms narratively and map them to factors, modalities, actions, or parameters; they are not extra latent variables in the numerical model.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M04/extracted.json`](../../evidence/models/M04/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M04/simulation.json`](../../evidence/models/M04/simulation.json)
- Model evidence summary: [`evidence/models/M04/summary.json`](../../evidence/models/M04/summary.json)
- Active-inference analysis: [`evidence/active_inference/M04.json`](../../evidence/active_inference/M04.json)
- Worked two-step example: [`evidence/worked_examples/M04.json`](../../evidence/worked_examples/M04.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
