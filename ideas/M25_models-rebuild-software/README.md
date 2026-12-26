<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M25 — The models that broke our software will rebuild it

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
| Code | `M25` |
| Number | 25 |
| GNN model name | Specification-First Software Rebuild |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | Trust Under Fire |
| Title | The models that broke our software will rebuild it |
| Contributors | Dan Boneh, Ittai Abraham |
| Contributor team | Frontier |
| Source heading | The models that broke our software will rebuild it |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--6) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 25 (M25) — Specification-First Software Rebuild: six-panel evidence figure](../../manuscript/figures/models/M25.png)

**Model 25 (M25) — Specification-First Software Rebuild.** Six-panel evidence figure for the Big Idea “The models that broke our software will rebuild it” (Dan Boneh, Ittai Abraham; Trust Under Fire), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M25/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_repair(3: vulnerable_legacy/spec_proven_rebuild/isolated_boundary) × s_context(4: app_quiet/app_attacked/infra_quiet/infra_attacked); o0–o5 = joint observations over o_security_signal(3: exposure_event/containment_holding/proof_passes) × o_service_state(2: service_disrupted/service_available); u0 = Patch vulnerabilities; u1 = Rebuild from formal specification; u2 = Design isolation mechanism. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M25.png) · [vector PDF](../../manuscript/figures/models_pdf/M25.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M25/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M25/simulation.json`. Numbers (M25.1)–(M25.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M25

These equations instantiate the shared family definitions for **M25: Specification-First Software Rebuild** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_repair (Repair posture, 3 levels)`; `s_context (Deployment context, 4 levels)`; `o_security_signal (Security signal, 3 levels)`; `o_service_state (Service state, 2 levels)`; `u_0 = Patch vulnerabilities`; `u_1 = Rebuild from formal specification`; `u_2 = Design isolation mechanism`

**M25.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Patch vulnerabilities`, `Rebuild from formal specification`, and `Design isolation mechanism`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.3966, 0.2144, 0.1803, \ldots, 0.009961, 0.01079) \;[12 entries]
\qquad \text{(M25.1)}
$$

**M25.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.2816, 0.128, 0.1536, \ldots, 0.0528, 0.0264) \;[12 entries]
\qquad \text{(M25.2)}
$$

**M25.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-3.4, -2.2, -0.4, 0.8, 1.6, 2.8)
\qquad \text{(M25.3)}
$$

**M25.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M25.4)}
$$

**M25.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.48, 0.3, 0.22)
\qquad \text{(M25.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “exposure_event × service_available” (index 1, C = -2.200); the prior is `D = (0.2816, 0.1280, 0.1536, 0.0768, 0.0616, 0.0280, 0.0336, 0.0168, 0.0968, 0.0440, 0.0528, 0.0264)` and the posterior after that observation is `q0 = (0.3966, 0.2144, 0.1803, 0.1093, 0.0063, 0.0114, 0.0044, 0.0068, 0.0269, 0.0229, 0.0100, 0.0108)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.628. Values are copied from [`evidence/worked_examples/M25.json`](../../evidence/worked_examples/M25.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Patch vulnerabilities | (0.341, 0.150, 0.175, 0.078, 0.060, 0.029, 0.032, 0.016, 0.054, 0.025, 0.027, 0.013) | (0.064, 0.540, 0.032, 0.195, 0.031, 0.138) | -0.825 | +0.245 | -0.580 | 0.480 | 4.33e-10 | yes (max \|Δ\| = 1.28e-07) |
| **u1 — Rebuild from formal specification** (selected) | (0.112, 0.085, 0.058, 0.043, 0.213, 0.159, 0.112, 0.082, 0.051, 0.039, 0.027, 0.020) | (0.047, 0.295, 0.037, 0.165, 0.097, 0.359) | +0.467 | +0.330 | +0.797 | 0.300 | 0.9999 | yes (max \|Δ\| = 8.71e-08) |
| u2 — Design isolation mechanism | (0.153, 0.058, 0.078, 0.029, 0.054, 0.023, 0.029, 0.012, 0.270, 0.104, 0.137, 0.052) | (0.046, 0.313, 0.076, 0.349, 0.041, 0.175) | -0.042 | +0.262 | +0.220 | 0.220 | 7.24e-05 | yes (max \|Δ\| = 7.73e-08) |

Highest policy probability at t = 0: u1 — Rebuild from formal specification, `q(π=u1) = 0.9999`, with EU = +0.467, IG = +0.330, and neg-EFE = +0.797 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Rebuild from formal specification (matches highest-probability action: yes). Max |Δneg-EFE| = 1.28e-07; max |Δq(π)| = 5.18e-09 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Rebuild from formal specification”) and observation `o0` (“exposure_event × service_disrupted”), the predicted next state is `p1 = (0.1118, 0.0848, 0.0583, 0.0431, 0.2127, 0.1586, 0.1121, 0.0816, 0.0514, 0.0392, 0.0266, 0.0198)`, the unnormalized update is `(0.0066, 0.0060, 0.0054, 0.0048, 0.0023, 0.0069, 0.0030, 0.0069, 0.0013, 0.0019, 0.0008, 0.0012)`, and the posterior is `q1 = (0.1408, 0.1269, 0.1146, 0.1027, 0.0488, 0.1457, 0.0644, 0.1457, 0.0280, 0.0400, 0.0163, 0.0262)`. PyMDP's committed `simulation.beliefs[1]` is `(0.1408, 0.1269, 0.1146, 0.1027, 0.0488, 0.1457, 0.0644, 0.1457, 0.0280, 0.0400, 0.0163, 0.0262)`, with maximum absolute error 3.84e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The lead must infer both the repair posture s_repair (vulnerable legacy, spec-proven rebuild, isolated boundary) and deployment context s_context (app/infra crossed with quiet/attacked threat) from o_security_signal and o_service_state. Segmented legacy emits false containment, isolated systems emit wrapper proofs and residual attack exposure, and rebuild or isolation can disrupt service, so no single signal proves security posture.

### Epistemic value

Information gain comes from actions whose transition slices spread predicted mass across repair postures and contexts that the two modalities separate: rebuilding can resolve into proof, residual exposure, or partial repair; isolation can reveal whether a boundary holds or leaks exposure; patching probes whether proofs persist under maintenance. Service-state observations add a second independent readout of operational side effects.

### Pragmatic value

C_security_signal = (-2.6, 0.4, 2.4) strongly penalizes exposure and rewards proof, while C_service_state = (-0.8, 0.4) penalizes disruption and rewards availability. Rebuilding (u1) converts legacy to proof (s_repair 0.60), patching (u0) sustains proven rebuild (0.76) but churns proofs and erodes isolation, isolation (u2) wraps legacy (0.56) and sustains isolated systems (0.76); actions also shift threat activation and service disruption probabilities.

### Policy reading

Design intent: rebuild from formal specification when vulnerable legacy is believed, patch to sustain a credible proof while accepting churn, and design or maintain isolation when isolated un-patchable infrastructure is likely; tolerate temporary service disruption only where security value warrants. In the seed-0 factored rollout the 12-step action counts are u0/u1/u2 = [3, 3, 6] with max single-action share 0.500, preference gain +0.378, action sequence [1,1,0,0,0,2,1,2,2,2,2,2], and joint-observation sequence [1,0,5,5,5,0,1,2,3,3,1,3]. All seeds 0-4 pass the recorded thresholds (max share 0.42-0.67, preference gain +0.378 to +1.728); implications break down if the modeled domain mechanisms or observations are falsified.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Patch vulnerabilities = 3; u1 Rebuild from formal specification = 3; u2 Design isolation mechanism = 6 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.946 |
| Max single-action share | 0.500 |
| Preference gain | +0.378 |
| Mean chosen expected utility (EU) | 0.493 |
| Mean chosen information gain (IG) | 0.278 |
| Mean chosen neg-EFE | 0.772 |
| Policy entropy (normalized mean) | 0.293 |
| Belief entropy, initial → final | 0.671 → 0.675 (reduction -0.004) |
| EFE recomputation max abs error | 2.95e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +0.378 > 0); EFE-consistency check met (max |Δneg-EFE| 2.95e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Normalized action entropy | 0.000 | 0.946 |
| Preference gain (raw nats) | +1.263 | +0.378 |
| Mean chosen EU (raw nats) | 1.277 | 0.493 |
| Mean chosen IG | 0.201 | 0.278 |

Per-model analysis: [`evidence/active_inference/M25.json`](../../evidence/active_inference/M25.json). Recomputed from `evidence/models/M25/extracted.json`, `evidence/models/M25/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.750–0.981 (mean 0.907); preference gain +0.378–+1.728 (mean +1.041); max action share 0.417–0.667 (mean 0.500).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 3 / 3 / 6 | 3 | 0.946 | +0.378 | 0.500 | met |
| 1 | 1 / 3 / 8 | 3 | 0.750 | +1.028 | 0.667 | met |
| 2 | 3 / 5 / 4 | 3 | 0.981 | +0.578 | 0.417 | met |
| 3 | 6 / 4 / 2 | 3 | 0.921 | +1.494 | 0.500 | met |
| 4 | 5 / 2 / 5 | 3 | 0.936 | +1.728 | 0.417 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Patch vulnerabilities | u1 — Rebuild from formal specification | u2 — Design isolation mechanism |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 10 (4.3%) | 63 (27.3%) | 158 (68.4%) |
| Best-IG grid points | 94 | 133 | 4 |
| Observed seed-0 action counts | 3 | 3 | 6 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.683); grid-optimal actions: u0 (Patch vulnerabilities), u1 (Rebuild from formal specification), u2 (Design isolation mechanism); observed seed-0 actions: u0 (Patch vulnerabilities), u1 (Rebuild from formal specification), u2 (Design isolation mechanism); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.253 | 0.061 | -0.192 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.775 | 0.628 | -0.147 |
| Preference range `max C - min C` (raw nats) | 5.000 | 6.200 | +1.200 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Recorded criteria were not met under 2 of 7 seed-0 one-factor perturbations:

- `a_mix_uniform_0.2`: lost `max_action_share` (action counts `0 / 1 / 11`, distinct actions 2, max share 0.917, preference gain +0.012).
- `d_mix_uniform_0.3`: lost `max_action_share` (action counts `0 / 1 / 11`, distinct actions 2, max share 0.917, preference gain +0.255).

The other 5 perturbation(s) preserved the recorded criteria. This is a selected one-factor fragility screen, not a global sensitivity analysis or posterior predictive check; see [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Models that became exceedingly good at finding software vulnerabilities will lead the rebuild of the computing stack in 2027: fixing flaws, rewriting components from formal specifications with proven security properties, and designing isolation for critical infrastructure that cannot be patched.

### Request or prediction

In 2027 models will fix vulnerabilities and rewrite software from scratch when appropriate, build new code from formal specifications with machine-checked proofs of security properties, and design isolation mechanisms for aging critical infrastructure, extending the rebuild from applications to operating systems, hypervisors, firmware, and hardware designs.

### Source excerpt

> In short, 2027 will be the year models become part of the solution to the mess they created in 2026, as we start rebuilding our computing infrastructure.

Source: [The models that broke our software will rebuild it](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--6) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Models that are exceedingly good at finding vulnerabilities can locate flaws buried across decades of human-written code and aging critical infrastructure.
2. Models fix vulnerabilities and, where appropriate, rewrite components from scratch to eliminate entire classes of bugs instead of patching them one by one.
3. New code is built from formal specifications, and models prove that it satisfies specific security properties.
4. For critical infrastructure that cannot be upgraded or patched, models design isolation mechanisms that protect it from external attacks.
5. The rebuild expands from applications to operating systems, hypervisors, firmware, and hardware designs because securing applications alone leaves vulnerable foundations beneath them.

### Bottleneck

Decades of human-written code have buried flaws throughout the stack, and aging critical infrastructure cannot simply be upgraded or patched; rebuilding safely requires formal specifications, proofs of security properties, and isolation for foundations that remain un-upgradable.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** Security engineering lead choosing how to remediate a component in the software and critical-infrastructure stack across applications and aging infrastructure.
- **Preference (`C`, modality log-preferences):** C_security_signal = (-2.6, 0.4, 2.4) over outcomes (exposure_event, containment_holding, proof_passes); C_service_state = (-0.8, 0.4) over outcomes (service_disrupted, service_available); the composed joint preference sums all modality vectors.
- **Dynamics (`B`, factor transitions):** B_repair is action-controlled over ['vulnerable_legacy', 'spec_proven_rebuild', 'isolated_boundary']: u0 (from vulnerable_legacy: vulnerable_legacy 0.78, spec_proven_rebuild 0.12, isolated_boundary 0.10, from spec_proven_rebuild: vulnerable_legacy 0.16, spec_proven_rebuild 0.76, isolated_boundary 0.08, from isolated_boundary: vulnerable_legacy 0.54, spec_proven_rebuild 0.08, isolated_boundary 0.38); u1 (from vulnerable_legacy: vulnerable_legacy 0.28, spec_proven_rebuild 0.60, isolated_boundary 0.12, from spec_proven_rebuild: vulnerable_legacy 0.32, spec_proven_rebuild 0.56, isolated_boundary 0.12, from isolated_boundary: vulnerable_legacy 0.52, spec_proven_rebuild 0.12, isolated_boundary 0.36); u2 (from vulnerable_legacy: vulnerable_legacy 0.34, spec_proven_rebuild 0.10, isolated_boundary 0.56, from spec_proven_rebuild: vulnerable_legacy 0.16, spec_proven_rebuild 0.66, isolated_boundary 0.18, from isolated_boundary: vulnerable_legacy 0.12, spec_proven_rebuild 0.12, isolated_boundary 0.76). B_context is action-controlled over ['app_quiet', 'app_attacked', 'infra_quiet', 'infra_attacked']: u0 (from app_quiet: app_quiet 0.82, app_attacked 0.14, infra_quiet 0.03, infra_attacked 0.01, from app_attacked: app_quiet 0.38, app_attacked 0.56, infra_quiet 0.04, infra_attacked 0.02, from infra_quiet: app_quiet 0.02, app_attacked 0.01, infra_quiet 0.84, infra_attacked 0.13, from infra_attacked: app_quiet 0.03, app_attacked 0.02, infra_quiet 0.38, infra_attacked 0.57); u1 (from app_quiet: app_quiet 0.66, app_attacked 0.30, infra_quiet 0.03, infra_attacked 0.01, from app_attacked: app_quiet 0.34, app_attacked 0.60, infra_quiet 0.04, infra_attacked 0.02, from infra_quiet: app_quiet 0.02, app_attacked 0.01, infra_quiet 0.66, infra_attacked 0.31, from infra_attacked: app_quiet 0.03, app_attacked 0.02, infra_quiet 0.36, infra_attacked 0.59); u2 (from app_quiet: app_quiet 0.84, app_attacked 0.12, infra_quiet 0.03, infra_attacked 0.01, from app_attacked: app_quiet 0.44, app_attacked 0.52, infra_quiet 0.03, infra_attacked 0.01, from infra_quiet: app_quiet 0.02, app_attacked 0.01, infra_quiet 0.86, infra_attacked 0.11, from infra_attacked: app_quiet 0.03, app_attacked 0.02, infra_quiet 0.44, infra_attacked 0.51).
- **Prior (`D`, factor priors):** D_repair = (0.64, 0.14, 0.22) over ['vulnerable_legacy', 'spec_proven_rebuild', 'isolated_boundary']; D_context = (0.44, 0.2, 0.24, 0.12) over ['app_quiet', 'app_attacked', 'infra_quiet', 'infra_attacked']; factor priors compose into the joint prior over all joint states.
- **Habit (`E`, action prior):** E = (0.48, 0.3, 0.22) over actions (Patch vulnerabilities, Rebuild from formal specification, Design isolation mechanism).
- **Key tradeoff:** Choosing between two repair endpoints (formal-spec rebuild with proofs versus isolation for un-patchable infrastructure) while using patches to sustain proofs without churning them or eroding an isolation boundary, and with asymmetric false-containment, wrapper-proof, and residual-exposure readouts.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_repair` | Repair posture | 3 | vulnerable_legacy / spec_proven_rebuild / isolated_boundary | Posture of the component along the essay's repair routes. |
| 1 | `s_context` | Deployment context | 4 | app_quiet / app_attacked / infra_quiet / infra_attacked | Cross-product of target layer (application vs aging critical infrastructure) and threat state (dormant exposure vs active attack). |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_security_signal` | Security signal | 3 | exposure_event / containment_holding / proof_passes | Diagnostic security readout combining vulnerability exposure, containment, and proof checks. |
| 1 | `o_service_state` | Service state | 2 | service_disrupted / service_available | Operational continuity of the component during remediation. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Formal proof gate | `threshold` | A component is only rated proven when a machine-checked proof against its specification passes, not merely when a rebuild attempt starts. | Controls the proof_passes outcome of o_security_signal and the likelihood contrast between s_repair proven_rebuild and legacy_code. |
| Un-patchable critical infrastructure | `constraint` | Aging infrastructure that cannot be upgraded or patched normally, forcing isolation rather than patching as its terminal repair route. | Encoded in s_context levels infra_quiet and infra_attacked, and in the s_repair transition side effects of u0 patch and u2 isolation. |
| Segmentation false containment | `observation_signal` | Firewalls and network segmentation can make vulnerable legacy code emit containment_holding even while vulnerabilities remain buried. | Raises containment_holding probability in A_security_signal when s_repair is legacy_code (0.28 in infra_quiet, 0.19 in app_quiet). |
| Isolation wrapper proof | `failure_mode` | Proofs of an isolation wrapper or interface can pass without proving the legacy core that cannot be patched. | Raises proof_passes probability in A_security_signal for s_repair isolated_boundary (0.16-0.22) instead of pure exposure. |
| Patch regression on proven code | `failure_mode` | Incremental patches on an already proven rebuild can break verification coverage and return code to legacy risk. | Sets B_repair u0 proven_rebuild -> legacy_code to 0.16 and reduces proven_rebuild persistence to 0.76. |
| Service continuity constraint | `constraint` | Rebuilding or isolating critical components can disrupt live service, so operational availability trades against security posture. | o_service_state with C_service_state = (-0.8, 0.4) and lower service_available probability for proven or isolated critical infrastructure. |
| Patch-first security reflex | `incentive` | Security teams habitually reach for incremental patching before formal rebuild or isolation, even when patching is misaligned. | E = (0.48, 0.30, 0.22) and D_repair legacy weight 0.64 bias early action selection toward u0. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Patch vulnerabilities | Action Patch vulnerabilities acts through action slice u0: s_repair: vulnerable_legacy->vulnerable_legacy 0.78; spec_proven_rebuild->spec_proven_rebuild 0.76; isolated_boundary->vulnerable_legacy 0.54 \| s_context: app_quiet->app_quiet 0.82; app_attacked->app_attacked 0.56; infra_quiet->infra_quiet 0.84; infra_attacked->infra_attacked 0.57. |
| 1 | Rebuild from formal specification | Action Rebuild from formal specification acts through action slice u1: s_repair: vulnerable_legacy->spec_proven_rebuild 0.60; spec_proven_rebuild->spec_proven_rebuild 0.56; isolated_boundary->vulnerable_legacy 0.52 \| s_context: app_quiet->app_quiet 0.66; app_attacked->app_attacked 0.60; infra_quiet->infra_quiet 0.66; infra_attacked->infra_attacked 0.59. |
| 2 | Design isolation mechanism | Action Design isolation mechanism acts through action slice u2: s_repair: vulnerable_legacy->isolated_boundary 0.56; spec_proven_rebuild->spec_proven_rebuild 0.66; isolated_boundary->isolated_boundary 0.76 \| s_context: app_quiet->app_quiet 0.84; app_attacked->app_attacked 0.52; infra_quiet->infra_quiet 0.86; infra_attacked->infra_attacked 0.51. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

This model formalizes the essay's 2027 software-rebuild scenario: models that became extremely good at finding vulnerabilities now help repair decades of human-written code by fixing flaws, rewriting components from formal specifications with proofs of security properties, and designing isolation mechanisms for critical infrastructure that cannot be upgraded or patched. The decision situation is a security lead allocating effort among patching, specification-first rebuild with proofs, and isolation across both applications and aging infrastructure under latent or active threat. The model deliberately abstracts the operating-system, hypervisor, firmware, and hardware layers, proof-assistant tooling, and organizational constraints into two state factors: a 3-level repair posture and a 4-level deployment-context cross-product of application vs critical infrastructure and quiet vs attacked threat.

### Modeling choices

- A security engineering lead is the decision maker because the essay's three remediation routes must be sequenced around hidden posture rather than chosen once from a known inventory.
- Two state factors structure the model: s_repair (legacy_code, proven_rebuild, isolated_boundary) captures the repair posture and s_context (app_quiet, app_attacked, infra_quiet, infra_attacked) folds target layer and threat pressure into one 4-level factor.
- Two observation modalities separate security diagnostics (exposure_event, containment_holding, proof_passes) from operational continuity (service_disrupted, service_available), allowing false containment and service disruption to trade off.
- Three actions encode the essay's concrete levers: patch_vulnerabilities, rebuild_from_formal_spec with proofs, and design_isolation.
- A 12-joint-state, 6-joint-observation factored POMDP is the smallest architecture that separates two terminal repair endpoints and two target layers under noisy signals while remaining auditable and fast to simulate.

### Parameter rationale

- A_security_signal is authored so legacy reads as contained under segmentation (0.19 app_quiet, 0.28 infra_quiet), isolated boundaries can emit wrapper proofs (0.16-0.22) and residual attack exposure (0.26-0.30), and proven rebuilds read proof most (0.77-0.82 quiet); these are illustrative authored priors, never fitted or estimated numbers.
- B_repair and B_context encode side effects and reversals: patching sustains proofs (.76) but churns them (.16 to legacy) and erodes isolation (.54 to legacy), rebuilding converts legacy to proof (.60) while collapsing isolation (.52 to legacy), isolation sustains boundaries (.76), and rebuilding or isolating critical infrastructure raises threat activation or service disruption.
- C_security_signal = (-2.6, 0.4, 2.4) and C_service_state = (-0.8, 0.4) make exposure costly, proof the primary target, and service availability a counterweight; all are authored illustrative stakes, not fitted utilities.
- D_repair = (0.64, 0.14, 0.22), D_context = (0.44, 0.20, 0.24, 0.12), and E = (0.48, 0.30, 0.22) start near vulnerable legacy applications with a patch-first habit; these are authored illustrative priors, not measured distributions.

### Empirical anchors

- Severity and count of publicly or internally disclosed vulnerabilities in legacy components versus components rebuilt from formal specifications.
- Coverage and failure rate of machine-checked proofs on rebuilt code, including whether proofs cover wrapper interfaces or the legacy core.
- Measured containment escapes or attack attempts that still reach isolated un-patchable infrastructure during red-team or operational monitoring.
- Tracking of patch-induced regressions in already verified components and of unintended boundary erosion when maintenance is attempted on isolated critical systems.

### Rival explanations

- A pure replacement story holds that rebuilding with specification and proofs dominates patching everywhere; the model can represent this when legacy-to-proof transitions and proof durability are high, but it cannot distinguish that from contextual gains from staged patching.
- A containment-first story holds that isolation is sufficient for all legacy systems; the model can only compare isolation's containment readout against residual exposure and proof value and cannot test whether isolation creates new operational attack surface.
- A tool-automation story holds that vulnerability discovery and repair scale independently of posture; the model attributes costs to action-state mismatches and cannot examine tool capability, cost, or labor constraints directly.

### Policy reading

Design intent: rebuild from formal specification when vulnerable legacy is believed, patch to sustain a credible proof while accepting churn, and design or maintain isolation when isolated un-patchable infrastructure is likely; tolerate temporary service disruption only where security value warrants. In the seed-0 factored rollout the 12-step action counts are u0/u1/u2 = [3, 3, 6] with max single-action share 0.500, preference gain +0.378, action sequence [1,1,0,0,0,2,1,2,2,2,2,2], and joint-observation sequence [1,0,5,5,5,0,1,2,3,3,1,3]. All seeds 0-4 pass the recorded thresholds (max share 0.42-0.67, preference gain +0.378 to +1.728); implications break down if the modeled domain mechanisms or observations are falsified.

### Revision conditions

- Evidence that formal proofs in practice cover most critical properties with low specification-drift cost would revise the proof-churn and wrapper-proof parameters upward for rebuild.
- Measurements showing isolation boundaries withstand maintenance and can be upgraded without collapse would weaken the s2-to-legacy erosion entries and make isolation less risky.
- Data showing patch-induced proof regressions are rare or automatically repaired would reduce the patch churn entry on s1 and could change the preferred policy on proven components.
- Evidence that legacy stacks can be partially rebuilt without churning verified code would suggest splitting the rebuild action or adding a fourth hybrid posture.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `vulnerability_exposure_signal` | `risk` | Observation of newly found vulnerabilities or exploit paths in human-written code that tells the rebuild lead what needs remediation. |
| `remediation_constraint_signal` | `state` | Observation of whether a component can be upgraded or must be isolated because it is aging critical infrastructure that cannot be patched. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `remediation_mode_decision` | `option` | Three-level signal (patch in place u0, rebuild from formal spec with proofs u1, or design isolation u2) that downstream verification and infrastructure models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Models reliably find and fix vulnerabilities, rewrite components from formal specifications with machine-checked security proofs, and deploy isolation that protects un-patchable critical infrastructure from attacks.
- **Failure signal:** Rewrites fail to prove their security properties, bugs keep recurring in patched legacy code, or attacks bypass isolation of critical infrastructure.
- **Observable metrics:**
  - share of rebuilt code carrying machine-checked security proofs
  - count and severity of vulnerabilities in patched versus rebuilt components
  - number of un-patchable critical systems protected by designed isolation
  - breadth of rebuild across applications, operating systems, hypervisors, firmware, and hardware designs

## Assumptions and limits

- This is a 12-joint-state, 6-joint-observation illustrative factored categorical POMDP (state factors s_repair and s_context, observation modalities o_security_signal and o_service_state), not an empirical forecast or test of the 2027 thesis; all matrix entries are authored illustrative priors, not fitted estimates.
- The model compresses a rich real situation into two state factors and two observation modalities; the folded mechanisms (Formal proof gate; Un-patchable critical infrastructure; Segmentation false containment) are represented only through factor levels, transition entries, and custom-element notes.
- Seeds 0-4 all pass the recorded thresholds (max single-action share 0.42-0.67, preference gain +0.378 to +1.728); clearing these diagnostics does not establish real-world validity or a unique policy optimum.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M25/extracted.json`](../../evidence/models/M25/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M25/simulation.json`](../../evidence/models/M25/simulation.json)
- Model evidence summary: [`evidence/models/M25/summary.json`](../../evidence/models/M25/summary.json)
- Active-inference analysis: [`evidence/active_inference/M25.json`](../../evidence/active_inference/M25.json)
- Worked two-step example: [`evidence/worked_examples/M25.json`](../../evidence/worked_examples/M25.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
