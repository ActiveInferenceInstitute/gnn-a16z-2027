<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M19 — AI will start to see straight to the answer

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
| Code | `M19` |
| Number | 19 |
| GNN model name | Inverse-Question World Model |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Life, Reengineered |
| Title | AI will start to see straight to the answer |
| Contributors | Scott Duke Kominers |
| Contributor team | Frontier |
| Source heading | Scott Duke Kominers, Frontier: AI will start to see straight to the answer |
| Source | [source anchor](https://www.a16z.news/i/229501557/scott-duke-kominers-frontier-ai-will-start-to-see-straight-to-the-answer) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 19 (M19) — Inverse-Question World Model: six-panel evidence figure](../../manuscript/figures/models/M19.png)

**Model 19 (M19) — Inverse-Question World Model.** Six-panel evidence figure for the Big Idea “AI will start to see straight to the answer” (Scott Duke Kominers; Life, Reengineered), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M19/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Unverified guess; s1 = Checkable candidate; s2 = Verified insight; o0 = Ungrounded answer; o1 = Testable lead; o2 = Verified answer; u0 = Run forward simulation; u1 = Ask inverse question; u2 = Run fast physical check. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M19.png) · [vector PDF](../../manuscript/figures/models_pdf/M19.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M19/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M19/simulation.json`. Numbers (M19.1)–(M19.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M19

These equations instantiate the shared family definitions for **M19: Inverse-Question World Model** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Unverified guess`; `s_1 = Checkable candidate`; `s_2 = Verified insight`; `o_0 = Ungrounded answer`; `o_1 = Testable lead`; `o_2 = Verified answer`; `u_0 = Run forward simulation`; `u_1 = Ask inverse question`; `u_2 = Run fast physical check`

**M19.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Run forward simulation`, `Ask inverse question`, and `Run fast physical check`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.765661, 0.226218, 0.00812065)
\qquad \text{(M19.1)}
$$

**M19.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.6, 0.26, 0.14)
\qquad \text{(M19.2)}
$$

**M19.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.6, 0.3, 2.8)
\qquad \text{(M19.3)}
$$

**M19.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M19.4)}
$$

**M19.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.5, 0.3, 0.2)
\qquad \text{(M19.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Ungrounded answer” (index 0, C = -2.600); the prior is `D = (0.6000, 0.2600, 0.1400)` and the posterior after that observation is `q0 = (0.7657, 0.2262, 0.0081)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.033. Values are copied from [`evidence/worked_examples/M19.json`](../../evidence/worked_examples/M19.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Run forward simulation | (0.553, 0.325, 0.122) | (0.343, 0.406, 0.251) | -0.068 | +0.112 | +0.044 | 0.500 | 0.0223 | yes (max \|Δ\| = 5.17e-08) |
| u1 — Ask inverse question | (0.226, 0.631, 0.143) | (0.292, 0.477, 0.231) | +0.031 | +0.131 | +0.162 | 0.300 | 0.0889 | yes (max \|Δ\| = 2.87e-07) |
| **u2 — Run fast physical check** (selected) | (0.577, 0.196, 0.227) | (0.317, 0.364, 0.318) | +0.176 | +0.156 | +0.332 | 0.200 | 0.8889 | yes (max \|Δ\| = 2.86e-07) |

Highest policy probability at t = 0: u2 — Run fast physical check, `q(π=u2) = 0.8889`, with EU = +0.176, IG = +0.156, and neg-EFE = +0.332 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Run fast physical check (matches highest-probability action: yes). Max |Δneg-EFE| = 1.47e-07; max |Δq(π)| = 2.87e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Run fast physical check”) and observation `o0` (“Ungrounded answer”), the predicted next state is `p1 = (0.5766, 0.1965, 0.2269)`, the unnormalized update is `(0.2537, 0.0589, 0.0045)`, and the posterior is `q1 = (0.7999, 0.1858, 0.0143)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7999, 0.1858, 0.0143)`, with maximum absolute error 4.91e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The research lead must infer whether the world model's current answer is an unverified guess s0, a checkable candidate s1, or a verified insight s2. Grounding is hidden because fluent model outputs can look like testable or verified answers, checks can be ambiguous, and verified insights continue to generate testable leads, so trust must be updated from noisy model and experiment readouts.

### Epistemic value

Inverse questioning (u1) is the broad candidate generator from s0, spreading predictions across ungrounded and checkable statuses so observations reveal whether a lead is noise or testable. Fast physical checks (u2) are highly diagnostic once a candidate is checkable s1, while forward simulation (u0) provides little new state information when the insight is already verified s2. Exact IG values depend on the committed priors and are generated in evidence.

### Pragmatic value

C = (-2.6, 0.3, 2.8) prefers verified answers o2 over testable leads o1 over ungrounded answers o0. Inverse questioning moves s0 toward s1 (0.66), a fast physical check converts s1 into s2 (0.78), and forward simulation preserves s2 (0.80); questioning from s2 risks disturbing verified insight (only 0.32 remains s2), and checking from s0 wastes effort on a vague guess (0.74 stays s0).

### Policy reading

Design intent: ask inverse questions (u1) when belief concentrates on unverified s0, run a fast physical check (u2) once belief favors a checkable candidate s1, and preserve verified insight with forward simulation (u0) at s2; noisy observations switch the belief among grounding states and thus among tools. Exact rollout traces and threshold metrics are generated by the evidence pipeline from the committed matrices.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Run forward simulation = 5; u1 Ask inverse question = 0; u2 Run fast physical check = 7 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.618 |
| Max single-action share | 0.583 |
| Preference gain | +0.408 |
| Mean chosen expected utility (EU) | 0.861 |
| Mean chosen information gain (IG) | 0.200 |
| Mean chosen neg-EFE | 1.062 |
| Policy entropy (normalized mean) | 0.124 |
| Belief entropy, initial → final | 0.528 → 0.999 (reduction -0.472) |
| EFE recomputation max abs error | 1.83e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.408 > 0); EFE-consistency check met (max |Δneg-EFE| 1.83e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.583 (met) |
| Normalized action entropy | 0.000 | 0.618 |
| Preference gain (raw nats) | +1.088 | +0.408 |
| Mean chosen EU (raw nats) | 1.614 | 0.861 |
| Mean chosen IG | 0.176 | 0.200 |

Per-model analysis: [`evidence/active_inference/M19.json`](../../evidence/active_inference/M19.json). Recomputed from `evidence/models/M19/extracted.json`, `evidence/models/M19/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.512–0.618 (mean 0.589); preference gain +0.408–+1.758 (mean +1.045); max action share 0.583–0.750 (mean 0.633).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 5 / 0 / 7 | 2 | 0.618 | +0.408 | 0.583 | met |
| 1 | 8 / 0 / 4 | 2 | 0.579 | +1.308 | 0.667 | met |
| 2 | 7 / 0 / 5 | 2 | 0.618 | +0.858 | 0.583 | met |
| 3 | 5 / 0 / 7 | 2 | 0.618 | +0.891 | 0.583 | met |
| 4 | 9 / 0 / 3 | 2 | 0.512 | +1.758 | 0.750 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Run forward simulation | u1 — Ask inverse question | u2 — Run fast physical check |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 88 (38.1%) | 6 (2.6%) | 137 (59.3%) |
| Best-IG grid points | 94 | 10 | 127 |
| Observed seed-0 action counts | 5 | 0 | 7 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.703); grid-optimal actions: u0 (Run forward simulation), u1 (Ask inverse question), u2 (Run fast physical check); observed seed-0 actions: u0 (Run forward simulation), u2 (Run fast physical check); unused in seed 0: u1 (Ask inverse question); grid-optimal actions never observed (unexercised key actions): u1 (Ask inverse question); observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is policy-optimal on part of the belief simplex but unexercised at seed 0, while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.242 | 0.076 | -0.166 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.803 | 0.641 | -0.162 |
| Preference range `max C - min C` (raw nats) | 4.500 | 5.400 | +0.900 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

AI models now absorb enough structure about the world to act as world models that answer inverse questions — "What would make this happen?" — and see straight to solutions without running a simulation, provided their answers can be checked against the physical world.

### Request or prediction

Kominers predicts that in 2027 AI world models will move from economics-style high-throughput simulation into the natural sciences, first guiding which experiments to run and then answering directly where to dig, what a compound will do in the body, or eventually what dark matter is.

### Source excerpt

> That means we can begin to treat them as world models: systems that can tell us how things will turn out without our having to try them — the opposite of simulation.

Source: [Scott Duke Kominers, Frontier: AI will start to see straight to the answer](https://www.a16z.news/i/229501557/scott-duke-kominers-frontier-ai-will-start-to-see-straight-to-the-answer) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. AI models embed enough of the world's structure in their weights to form an intuitive world model.
2. The world model can answer inverse questions ("What would make this happen?") instead of only forward "What happens if...?" simulations.
3. Cheap candidate answers can be searched over and checked quickly where verification is fast, as self-driving labs already do.
4. Verified answers build trust and let the model answer more directly in domains where the physical world can confirm or refute it.

### Bottleneck

A world model is only as trustworthy as what it has absorbed, so progress depends on machines reading and verifying more of the physical world and on fast checks that catch wrong answers before they are trusted.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A scientific research lead using an AI world model to turn a question into a verified discovery by choosing among forward simulation, inverse questioning, and fast physical checking.
- **Preference (`C`):** C = (-2.6, 0.3, 2.8) favors verified answers over testable leads over ungrounded answers: o2 (verified answer) most preferred, o1 (testable lead) next, and o0 (ungrounded answer) least preferred; asymmetric magnitudes reflect the high value of grounded insight and the cost of acting on an ungrounded guess.
- **Dynamics (`B`):** B gives each tool a distinct causal signature. u0 forward simulation is assumption-locked from s0 (stays unverified 0.68), often too coarse to confirm s1 (s1 0.62, s2 0.24), and preserves verified s2 best (0.80). u1 inverse questioning is a candidate generator from s0 (checkable s1 0.66, noise s0 0.24, false-verified 0.10), refines s1 without physical confirmation (s1 0.54, s2 0.28, s0 0.18), and disturbs verified s2 (s2 0.32, s1 0.44, s0 0.24). u2 fast physical check is weak on vague s0 (0.74 stays s0), converts checkable s1 to verified s2 (0.78), and reconfirms s2 less strongly than simulation (0.56).
- **Prior (`D`):** D = (0.60, 0.26, 0.14) starts mostly on the unverified-guess state with substantial checkable-candidate mass and a smaller verified share, reflecting that a world model's intuition must be grounded before it can be trusted.
- **Key tradeoff:** Using cheap inverse questions to search broadly over candidate answers when grounding is uncertain versus paying for fast physical checks to verify a checkable candidate and preserving verified insight with forward simulation; questioning too much churns candidates and disturbs grounded knowledge, while simulating early locks in unverified assumptions.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unverified guess | The world model's answer is fluent and plausible, but it has not been grounded or checked against the physical world; confident output can masquerade as a verified answer. |
| 1 | Checkable candidate | The answer points to a concrete prediction, experiment, or location that can be tested quickly in the physical world or a self-driving lab. |
| 2 | Verified insight | The answer survived physical-world verification and can be trusted, searched over, and extended to direct answers; verification remains provisional as new predictions arise. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Ungrounded answer | The answer conflicts with data, cannot be checked, or looks like absorbed noise or a vague guess. |
| 1 | Testable lead | A coherent answer pointing to a concrete experiment or check that has not yet been run; can arise from an ungrounded guess when the world model sounds fluent. |
| 2 | Verified answer | An experiment or fast physical check confirms the world model's prediction; can be falsely suggested by confident but unchecked model output. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Run forward simulation | Ask 'What happens if...?' and work through a conventional forward simulation; slow and assumption-locked but good at stress-testing and preserving verified insights. |
| 1 | Ask inverse question | Ask 'What would make this happen?' to query the world model for candidate causes or solutions; cheap and broad, but can confabulate plausible leads and disturb verified insights. |
| 2 | Run fast physical check | Test a candidate quickly in the physical world, for example with a self-driving lab; decisive when a candidate is checkable but uninformative on a vague unverified guess. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `physical_world_verification_signal` | `evidence` | Upstream observation of whether a model answer has been checked against experiments, measurements, or physical-world data. |
| `domain_structure_coverage` | `information` | Upstream signal describing how much of the relevant physical domain the world model has absorbed and can represent. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `inverse_question_candidate` | `option` | A candidate cause, location, or solution proposed by the world model that downstream lab or search models can test. |
| `verification_priority` | `attention` | A signal ranking which candidate answers should be checked first because fast verification is available. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** AI world models propose inverse answers that survive fast physical checks at a materially higher rate than forward simulation or expert guesswork, and verified answers accumulate into trusted direct answers in natural-science domains.
- **Failure signal:** Model answers fail physical checks, cannot be verified at useful speed, or remain confined to domains where no cheap check exists, so researchers cannot trust them without running the full simulation or experiment anyway.
- **Observable metrics:**
  - fraction of inverse-question answers confirmed by subsequent experiments
  - time and cost from question to verified answer
  - number of candidate answers searched per verified discovery
  - share of natural-science experiments initiated from world-model suggestions

## Assumptions and limits

- Coarse 3x3x3 illustrative POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of whether AI will develop trustworthy world-model intuition.
- The model collapses forward simulation, inverse questioning, and physical verification or self-driving labs into three actions and represents grounding with only three hidden states; the specific domains Kominers names (preference simulation, drug discovery, dark matter) are not represented.
- Observation noise captures fluent false positives and ambiguous checks, and all matrix entries are hand-set illustrative priors authored for the v4 situation-specific redesign, not fitted to scientific-discovery data.
- All three tools are retained as genuine alternatives with state-contingent roles; EU, IG, and EFE behavior and realized action use depend on the committed priors and are reported from generated evidence rather than asserted as empirical behavior.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M19/extracted.json`](../../evidence/models/M19/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M19/simulation.json`](../../evidence/models/M19/simulation.json)
- Model evidence summary: [`evidence/models/M19/summary.json`](../../evidence/models/M19/summary.json)
- Active-inference analysis: [`evidence/active_inference/M19.json`](../../evidence/active_inference/M19.json)
- Worked two-step example: [`evidence/worked_examples/M19.json`](../../evidence/worked_examples/M19.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
