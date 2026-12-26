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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.522006, 0.399181, 0.0788127)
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

At `t = 0` the observation is `o1` — “Testable lead” (index 1, C = +0.300); the prior is `D = (0.6000, 0.2600, 0.1400)` and the posterior after that observation is `q0 = (0.5220, 0.3992, 0.0788)` (`simulation.beliefs[0]`). Prior-predictive expected preference = 0.082. Values are copied from [`evidence/worked_examples/M19.json`](../../evidence/worked_examples/M19.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Run forward simulation | (0.416, 0.384, 0.201) | (0.278, 0.416, 0.306) | +0.258 | +0.155 | +0.413 | 0.500 | 6.04e-04 | yes (max \|Δ\| = 1.18e-07) |
| u1 — Ask inverse question | (0.216, 0.595, 0.189) | (0.249, 0.472, 0.279) | +0.275 | +0.153 | +0.428 | 0.300 | 4.63e-04 | yes (max \|Δ\| = 4.15e-08) |
| **u2 — Run fast physical check** (selected) | (0.391, 0.201, 0.408) | (0.225, 0.343, 0.432) | +0.728 | +0.205 | +0.933 | 0.200 | 0.9989 | yes (max \|Δ\| = 3.55e-08) |

Highest policy probability at t = 0: u2 — Run fast physical check, `q(π=u2) = 0.9989`, with EU = +0.728, IG = +0.205, and neg-EFE = +0.933 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Run fast physical check (matches highest-probability action: yes). Max |Δneg-EFE| = 1.18e-07; max |Δq(π)| = 2.77e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Run fast physical check”) and observation `o0` (“Ungrounded answer”), the predicted next state is `p1 = (0.3908, 0.2015, 0.4077)`, the unnormalized update is `(0.1641, 0.0524, 0.0082)`, and the posterior is `q1 = (0.7306, 0.2331, 0.0363)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7306, 0.2331, 0.0363)`, with maximum absolute error 3.46e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The research lead must infer whether the world model's current answer is an unverified guess s0, a checkable candidate s1, or a verified insight s2. Grounding is hidden because fluent model outputs can look like testable or verified answers, checks can be ambiguous, and verified insights continue to generate testable leads, so trust must be updated from noisy model and experiment readouts.

### Epistemic value

Inverse questioning (u1) is the broad candidate generator from s0, spreading predictions across ungrounded and checkable statuses so observations reveal whether a lead is noise or testable. Fast physical checks (u2) are highly diagnostic once a candidate is checkable s1, while forward simulation (u0) provides little new state information when the insight is already verified s2. Exact IG values depend on the committed priors and are generated in evidence.

### Pragmatic value

C = (-2.6, 0.3, 2.8) prefers verified answers o2 over testable leads o1 over ungrounded answers o0. Inverse questioning moves s0 toward s1 (0.66), a fast physical check converts s1 into s2 (0.78), and forward simulation preserves s2 (0.80); questioning from s2 risks disturbing verified insight (only 0.32 remains s2), and checking from s0 wastes effort on a vague guess (0.70 stays s0 with 0.10 misleading false-verification risk).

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
| Preference gain | +0.535 |
| Mean chosen expected utility (EU) | 1.038 |
| Mean chosen information gain (IG) | 0.201 |
| Mean chosen neg-EFE | 1.239 |
| Policy entropy (normalized mean) | 0.040 |
| Belief entropy, initial → final | 0.825 → 0.997 (reduction -0.172) |
| EFE recomputation max abs error | 1.85e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.535 > 0); EFE-consistency check met (max |Δneg-EFE| 1.85e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +1.088 | +0.535 |
| Mean chosen EU (raw nats) | 1.614 | 1.038 |
| Mean chosen IG | 0.176 | 0.201 |

Per-model analysis: [`evidence/active_inference/M19.json`](../../evidence/active_inference/M19.json). Recomputed from `evidence/models/M19/extracted.json`, `evidence/models/M19/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.579–0.618 (mean 0.610); preference gain +0.535–+1.885 (mean +1.081); max action share 0.583–0.667 (mean 0.600).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 5 / 0 / 7 | 2 | 0.618 | +0.535 | 0.583 | met |
| 1 | 7 / 0 / 5 | 2 | 0.618 | +1.676 | 0.583 | met |
| 2 | 5 / 0 / 7 | 2 | 0.618 | +0.535 | 0.583 | met |
| 3 | 5 / 0 / 7 | 2 | 0.618 | +0.776 | 0.583 | met |
| 4 | 8 / 0 / 4 | 2 | 0.579 | +1.885 | 0.667 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Run forward simulation | u1 — Ask inverse question | u2 — Run fast physical check |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 82 (35.5%) | 4 (1.7%) | 145 (62.8%) |
| Best-IG grid points | 86 | 7 | 138 |
| Observed seed-0 action counts | 5 | 0 | 7 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.665); grid-optimal actions: u0 (Run forward simulation), u1 (Ask inverse question), u2 (Run fast physical check); observed seed-0 actions: u0 (Run forward simulation), u2 (Run fast physical check); unused in seed 0: u1 (Ask inverse question); grid-optimal actions never observed (unexercised key actions): u1 (Ask inverse question); observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is policy-optimal on part of the belief simplex but unexercised at seed 0, while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.242 | 0.099 | -0.143 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.803 | 0.674 | -0.130 |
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
- **Dynamics (`B`):** B gives each tool a distinct causal signature. u0 forward simulation is assumption-locked from s0 (stays unverified 0.68), often too coarse to confirm s1 (s1 0.62, s2 0.24), and preserves verified s2 best (0.80). u1 inverse questioning is a candidate generator from s0 (checkable s1 0.66, noise s0 0.24, false-verified 0.10), refines s1 without physical confirmation (s1 0.54, s2 0.28, s0 0.18), and disturbs verified s2 (s2 0.32, s1 0.44, s0 0.24). u2 fast physical check is weak on vague s0 (0.70 stays s0 with a 0.10 misleading false-verification risk), converts checkable s1 to verified s2 (0.78), and reconfirms s2 less strongly than simulation (0.56).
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

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Scott Duke Kominers's argument that AI models have absorbed enough of the world's structure to develop expert-like intuition and act as world models, the opposite of simulation: instead of asking what happens if an experiment runs, researchers ask what would make an outcome happen and search over cheaply generated candidate answers. Kominers notes economics researchers already use LLMs to simulate preferences, beliefs, and decisions, expects natural-science progress in 2027, stresses that a world model is only as trustworthy as what it has absorbed and depends on machines reading and verifying more of the physical world, and expects first wins where answers can be checked quickly, such as self-driving labs, then direct answers about where to dig, what a compound does in the body, or dark matter. The model compresses this into three grounding states, three noisy model-and-check readouts, and three actions (forward simulation, inverse question, fast physical check); it omits domain physics, verification-speed heterogeneity, model training data, and multi-candidate search portfolios.

### Modeling choices

- The decision maker is a scientific research lead because the source's claim is about how researchers use world-model intuition to choose experiments and answers under uncertainty about grounding.
- Three hidden states distinguish an unverified guess, a checkable candidate, and a verified insight so that trust is tied to physical-world grounding rather than to fluency or confidence of model output.
- Observations are ungrounded answers, testable leads, and verified answers; treating them as noisy readouts captures the essay's warning that world-model intuition can be wrong or misleading until checked.
- Actions mirror the contrast between forward simulation and inverse questioning plus fast physical checking, which is the source's proposed research loop from cheap candidate search to quick verification.
- Preferences rank verified answers above testable leads above ungrounded answers; the prior starts mostly unverified, the habit prior favors conventional simulation, and a twelve-step horizon models repeated hypothesis-check cycles.

### Parameter rationale

- A's authored illustrative confusions encode overconfidence: fluent output from unverified s0 reads as a testable lead 0.34 or even a verified answer 0.24; a checkable candidate s1 reads as ungrounded 0.26, testable lead 0.60, or verified 0.14; verified s2 reads as verified 0.76 with testable-lead 0.22 and rare ungrounded 0.02.
- B's illustrative priors distinguish tools: forward simulation stays unverified 0.68 from s0 but preserves verified s2 0.80; inverse questioning turns s0 into checkable s1 0.66, refines s1 0.54 without physical confirmation, and disturbs verified s2 down to 0.32; fast physical checking wastes effort on s0 (0.70 stays s0 with 0.10 misleading false-verification risk), converts s1 to s2 0.78, and reconfirms s2 0.56.
- C=(-2.6, 0.3, 2.8) ranks verified answers far above testable leads and ungrounded answers; D=(0.60, 0.26, 0.14) starts with mostly unverified intuition and some checkable candidates; E=(0.50, 0.30, 0.20) reflects conventional-simulation habit over inverse questions and checks. All entries are authored illustrative priors, never fitted numbers.
- The 3x3x3 lens is useful because it keeps the essay's core epistemic progression—guess, checkable candidate, verified insight—while forcing explicit tradeoffs between cheap candidate generation, assumption-locked simulation, and physical verification.

### Empirical anchors

- Prospective calibration and hit rates of AI world-model proposals against subsequent experiments, measurements, or self-driving-lab checks.
- Fraction of inverse-question candidates that become testable and survive fast physical verification, plus cost and elapsed time per verified insight.
- Rates at which verified insights are later overturned, fail replication, or require re-checking, which probe the persistence of s2 and the disturbance effect of renewed questioning.
- Comparison of forward-simulation accuracy and cost against inverse-question plus physical-check workflows on matched scientific tasks.

### Rival explanations

- Improved conventional forward simulation with larger compute and better physical models could outperform inverse questioning, making world-model intuition a secondary heuristic rather than the primary route to answers.
- The bottleneck may be experimental instrumentation and domain coverage rather than candidate generation, in which case the hidden state should track verification capacity or measurement access rather than grounding alone.
- Fluent model outputs might reflect memorized patterns or benchmark leakage rather than general world structure, which would raise false-positive verified readouts and make the modeled s0-to-s2 transitions optimistic.

### Policy reading

For research leads and funders, the model implies using cheap inverse questions when grounding is uncertain, spending fast physical checks only on candidates that have become checkable, and reserving forward simulation for stress-testing and preserving verified insights. Institutionally it argues for tying trust and resources to physical verification rather than fluent model confidence. These implications break down where verification is slow or unavailable, where inverse questions systematically confabulate, or where simulation is cheaper and more reliable than checking.

### Revision conditions

- Empirical audits showing inverse questions rarely produce checkable leads beyond baseline methods, or that fast checks generate frequent misleading confirmations, should revise A and B.
- Evidence that forward simulation reliably verifies or extends insights across domains would raise u0's pragmatic role and reduce the value of inverse questioning.
- If verification bottlenecks or training-data provenance dominate outcomes, add states or observations for verification capacity and model grounding quality rather than keeping the three-state progression.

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
- Observation noise captures fluent false positives and ambiguous checks, and all matrix entries are hand-set illustrative priors authored for the v5 enriched redesign, not fitted to scientific-discovery data.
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
