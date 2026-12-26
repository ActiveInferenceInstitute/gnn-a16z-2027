<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M25 — The models that broke our software will rebuild it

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

**Model 25 (M25) — Specification-First Software Rebuild.** Six-panel evidence figure for the Big Idea “The models that broke our software will rebuild it” (Dan Boneh, Ittai Abraham; Trust Under Fire), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M25/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Vulnerable legacy code; s1 = Spec-proven rebuild; s2 = Isolated legacy infrastructure; o0 = Vulnerability or attack exposure; o1 = Containment boundary holding; o2 = Security proof passes; u0 = Patch vulnerabilities; u1 = Rebuild from formal specification; u2 = Design isolation mechanism. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M25.png) · [vector PDF](../../manuscript/figures/models_pdf/M25.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M25/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M25/simulation.json`. Numbers (M25.1)–(M25.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M25

These equations instantiate the shared family definitions for **M25: Specification-First Software Rebuild** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Vulnerable legacy code`; `s_1 = Spec-proven rebuild`; `s_2 = Isolated legacy infrastructure`; `o_0 = Vulnerability or attack exposure`; `o_1 = Containment boundary holding`; `o_2 = Security proof passes`; `u_0 = Patch vulnerabilities`; `u_1 = Rebuild from formal specification`; `u_2 = Design isolation mechanism`

**M25.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Patch vulnerabilities`, `Rebuild from formal specification`, and `Design isolation mechanism`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.898876, 0.0192616, 0.081862)
\qquad \text{(M25.1)}
$$

**M25.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.64, 0.12, 0.24)
\qquad \text{(M25.2)}
$$

**M25.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.5, 0.4, 2.3)
\qquad \text{(M25.3)}
$$

**M25.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M25.4)}
$$

**M25.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.46, 0.3, 0.24)
\qquad \text{(M25.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Vulnerability or attack exposure” (index 0, C = -2.500); the prior is `D = (0.6400, 0.1200, 0.2400)` and the posterior after that observation is `q0 = (0.8989, 0.0193, 0.0819)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.700. Values are copied from [`evidence/worked_examples/M25.json`](../../evidence/worked_examples/M25.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Patch vulnerabilities | (0.676, 0.131, 0.193) | (0.517, 0.300, 0.184) | -0.749 | +0.224 | -0.525 | 0.460 | 1.02e-09 | yes (max \|Δ\| = 1.43e-07) |
| **u1 — Rebuild from formal specification** (selected) | (0.300, 0.562, 0.138) | (0.279, 0.247, 0.474) | +0.493 | +0.303 | +0.796 | 0.300 | 1.0000 | yes (max \|Δ\| = 1.90e-08) |
| u2 — Design isolation mechanism | (0.338, 0.112, 0.549) | (0.339, 0.447, 0.214) | -0.178 | +0.220 | +0.042 | 0.240 | 4.63e-06 | yes (max \|Δ\| = 6.40e-09) |

Highest policy probability at t = 0: u1 — Rebuild from formal specification, `q(π=u1) = 1.0000`, with EU = +0.493, IG = +0.303, and neg-EFE = +0.796 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Rebuild from formal specification (matches highest-probability action: yes). Max |Δneg-EFE| = 1.43e-07; max |Δq(π)| = 1.90e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Rebuild from formal specification”) and observation `o0` (“Vulnerability or attack exposure”), the predicted next state is `p1 = (0.3004, 0.5616, 0.1380)`, the unnormalized update is `(0.2103, 0.0449, 0.0235)`, and the posterior is `q1 = (0.7546, 0.1612, 0.0842)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7546, 0.1612, 0.0842)`, with maximum absolute error 5.22e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The lead never directly sees whether a component is vulnerable legacy code, a spec-proven rebuild, or isolated un-patchable infrastructure. Readouts overlap asymmetrically: legacy behind segmentation can emit a false containment signal (0.23), isolated infrastructure can present proofs of its wrapper rather than its legacy core (0.19), rebuilt code still shows residual exposure (0.08), and every action can move the component between postures before the next readout.

### Epistemic value

Information gain comes from actions whose transition slices spread predicted next-state mass across postures that A separates only partially. Rebuilding from specification can resolve into proof, lingering exposure, or containment-leaning partial repair; isolation design can resolve into a holding boundary, lingering legacy, or a wrapper-proof readout; patching mostly preserves the current posture but can cross into legacy when an isolation boundary breaks. Because false containment and wrapper proofs blur the likelihood, resolving those ambiguities requires observing outcomes across remediation attempts rather than trusting a single proof or containment readout.

### Pragmatic value

C = (-2.5, 0.4, 2.3) pays for a passing proof, gives modest positive value to containment, and strongly penalizes exposure. Patching is the pragmatic sustainer once a proof is credible; rebuilding from a formal specification is the route out of legacy into a proven rebuild; isolation design is the sustaining move for isolated un-patchable infrastructure, while patching erodes that boundary and rebuilding risks collapsing it. No single action is an unconditional ladder step because each has a state where it is misaligned.

### Policy reading

Design intent: rebuild from formal specification when vulnerable legacy is believed, patch to sustain a credible proof, and design or maintain isolation when isolated un-patchable infrastructure is believed. In the diagnostic seed-0 rollout the 12-step action counts are u0/u1/u2 = [4, 5, 3] with max single-action share 0.417 and preference gain +0.525; switches follow exposure, proof, and containment readouts rather than a fixed cycle. All seeds 0-4 pass the recorded thresholds and exercise all three actions (max share 0.42-0.67, preference gain +0.525 to +1.492); these are illustrative diagnostics, not a claim of a unique optimum.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Patch vulnerabilities = 4; u1 Rebuild from formal specification = 5; u2 Design isolation mechanism = 3 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.981 |
| Max single-action share | 0.417 |
| Preference gain | +0.525 |
| Mean chosen expected utility (EU) | 0.521 |
| Mean chosen information gain (IG) | 0.263 |
| Mean chosen neg-EFE | 0.784 |
| Policy entropy (normalized mean) | 0.181 |
| Belief entropy, initial → final | 0.343 → 0.578 (reduction -0.235) |
| EFE recomputation max abs error | 1.86e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.417 ≤ 0.8); preference-gain check met (PG +0.525 > 0); EFE-consistency check met (max |Δneg-EFE| 1.86e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.417 (met) |
| Normalized action entropy | 0.000 | 0.981 |
| Preference gain (raw nats) | +1.263 | +0.525 |
| Mean chosen EU (raw nats) | 1.277 | 0.521 |
| Mean chosen IG | 0.201 | 0.263 |

Per-model analysis: [`evidence/active_inference/M25.json`](../../evidence/active_inference/M25.json). Recomputed from `evidence/models/M25/extracted.json`, `evidence/models/M25/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.750–0.981 (mean 0.872); preference gain +0.525–+1.492 (mean +1.150); max action share 0.417–0.667 (mean 0.550).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 4 / 5 / 3 | 3 | 0.981 | +0.525 | 0.417 | met |
| 1 | 7 / 4 / 1 | 3 | 0.808 | +1.400 | 0.583 | met |
| 2 | 1 / 3 / 8 | 3 | 0.750 | +0.850 | 0.667 | met |
| 3 | 6 / 3 / 3 | 3 | 0.946 | +1.484 | 0.500 | met |
| 4 | 3 / 2 / 7 | 3 | 0.873 | +1.492 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Patch vulnerabilities | u1 — Rebuild from formal specification | u2 — Design isolation mechanism |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 24 (10.4%) | 105 (45.5%) | 102 (44.2%) |
| Best-IG grid points | 56 | 175 | 0 |
| Observed seed-0 action counts | 4 | 5 | 3 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.869); grid-optimal actions: u0 (Patch vulnerabilities), u1 (Rebuild from formal specification), u2 (Design isolation mechanism); observed seed-0 actions: u0 (Patch vulnerabilities), u1 (Rebuild from formal specification), u2 (Design isolation mechanism); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.253 | 0.109 | -0.143 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.775 | 0.629 | -0.146 |
| Preference range `max C - min C` (raw nats) | 5.000 | 4.800 | -0.200 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Security engineering lead choosing how to remediate a component in the software and critical-infrastructure stack, balancing two distinct repair endpoints—formal-spec rebuild with proofs and isolation for un-patchable systems—against incremental patching.
- **Preference (`C`):** C = (-2.5, 0.4, 2.3) ranks o2 security proof (2.3) above o1 containment holding (0.4) above o0 vulnerability exposure (-2.5): a proof-verified component is the primary target, containment is a modestly positive fallback, and exposure is strongly penalized.
- **Dynamics (`B`):** B encodes three state-contingent remediation regimes rather than one ladder: patching sustains a proven rebuild (s1->s1 = 0.78) but stalls on legacy (s0->s0 = 0.70) and tears down isolation when applied to un-patchable infrastructure (s2->s0 = 0.54); rebuilding converts legacy to proof (s0->s1 = 0.60) but churns proven code (s1->s0 = 0.32) and collapses isolated systems (s2->s0 = 0.52); isolation design wraps legacy (s0->s2 = 0.54), distracts from proven code (s1->s0 = 0.16, s1->s1 = 0.66), and sustains isolated infrastructure (s2->s2 = 0.74). A carries asymmetric false-containment leakage from legacy (0.23) and wrapper-proof leakage from isolated systems (0.19).
- **Prior (`D`):** D = (0.64, 0.12, 0.24) starts mostly in vulnerable legacy code with a small spec-proven minority and a substantial aging un-patchable isolated segment, matching the essay's buried-flaw backlog plus critical infrastructure that cannot be upgraded.
- **Key tradeoff:** Choosing between two different remediation endpoints—formal-spec rebuild with proofs versus isolation for un-upgradable infrastructure—while using incremental patching to sustain a proof without letting patch attempts erode an isolation boundary.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Vulnerable legacy code | Decades-old human-written code with buried flaws and entire classes of bugs still present. |
| 1 | Spec-proven rebuild | Component rewritten from a formal specification with models proving it satisfies specific security properties. |
| 2 | Isolated legacy infrastructure | Critical infrastructure that cannot be upgraded or patched, protected by an isolation boundary designed around it. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Vulnerability or attack exposure | Evidence of unfixed flaws, sandbox escapes, or external attack paths; dominant from vulnerable legacy code (0.70) but also leaks from isolated systems under residual attack (0.17) and rebuilt code with residual new-code bugs (0.08). |
| 1 | Containment boundary holding | Containment boundary holding; dominant readout of isolated un-patchable infrastructure (0.64), but legacy behind segmentation can look contained (0.23) and a spec-proven rebuild shows little containment telemetry (0.16). |
| 2 | Security proof passes | Machine-checked security proof passes; dominant readout of a spec-proven rebuild (0.76), but shallow checks on legacy (0.07) and proofs of an isolation wrapper rather than its legacy core (0.19) can mislead. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Patch vulnerabilities | Patch vulnerabilities incrementally; sustains a proof best at s1 (s1->s1 = 0.78, s1->s0 = 0.14) and is mostly stuck on legacy (s0->s0 = 0.70), but patching un-patchable isolated infrastructure erodes the boundary back to vulnerable legacy (s2->s0 = 0.54, s2->s2 = 0.36). |
| 1 | Rebuild from formal specification | Rewrite the component from a formal spec with proofs; the main route from legacy to proof (s0->s1 = 0.60, s0->s2 = 0.12) but repeated rebuilding churns proven code (s1->s0 = 0.32, s1->s1 = 0.56) and risks collapsing isolated infrastructure back to legacy (s2->s0 = 0.52, s2->s1 = 0.14). |
| 2 | Design isolation mechanism | Design an isolation mechanism for un-patchable infrastructure; converts legacy into isolation (s0->s2 = 0.54, s0->s0 = 0.36), is mostly a redundant distraction on proven code (s1->s1 = 0.66, s1->s0 = 0.16, s1->s2 = 0.18), and sustains isolation (s2->s2 = 0.74, s2->s0 = 0.14). |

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

- This coarse 3x3x3 POMDP hand-codes the software-rebuild decision structure rather than forecasting the 2027 outcome or testing the thesis; A/B/C/D/E are author priors, not fitted estimates.
- Patching, proof-backed rebuild, and isolation collapse into three actions and three postures, omitting the application, OS, hypervisor, firmware, and hardware layering of the real stack.
- Spec-proven rebuild and isolation are modeled as alternative terminal postures instead of one maturity ladder; the asymmetric false-containment (o1 from s0) and wrapper-proof (o2 from s2) likelihood entries are illustrative priors.
- Seeds 0-4 all pass the recorded thresholds (max single-action share 0.42-0.67, preference gain +0.525 to +1.492); clearing these diagnostics does not establish external validity or a unique policy optimum.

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
