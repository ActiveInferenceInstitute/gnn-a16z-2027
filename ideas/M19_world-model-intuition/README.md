<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M19 — AI will start to see straight to the answer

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

**Model 19 (M19) — Inverse-Question World Model.** Six-panel evidence figure for the Big Idea “AI will start to see straight to the answer” (Scott Duke Kominers; Life, Reengineered), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M19/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_grounding(3: unverified_guess/checkable_candidate/verified_insight) × s_verification_context(4: slow_brittle_verification/slow_grounded_verification/fast_brittle_verification/fast_grounded_verification); o0–o5 = joint observations over o_answer(3: ungrounded_answer/testable_lead/verified_answer) × o_calibration(2: confabulation_prone/calibrated_grounding); u0 = Run forward simulation; u1 = Ask inverse question; u2 = Run fast physical check. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M19.png) · [vector PDF](../../manuscript/figures/models_pdf/M19.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M19/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M19/simulation.json`. Numbers (M19.1)–(M19.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M19

These equations instantiate the shared family definitions for **M19: Inverse-Question World Model** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_grounding (Answer grounding status, 3 levels)`; `s_verification_context (Verification access and model calibration context, 4 levels)`; `o_answer (Model answer readout, 3 levels)`; `o_calibration (Model calibration readout, 2 levels)`; `u_0 = Run forward simulation`; `u_1 = Ask inverse question`; `u_2 = Run fast physical check`

**M19.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Run forward simulation`, `Ask inverse question`, and `Run fast physical check`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.1891, 0.11, 0.2323, \ldots, 0.007643, 0.002408) \;[12 entries]
\qquad \text{(M19.1)}
$$

**M19.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.1656, 0.1104, 0.1944, \ldots, 0.04212, 0.02808) \;[12 entries]
\qquad \text{(M19.2)}
$$

**M19.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.6, -0.9, -0.7, 1, 0.7, 2.4)
\qquad \text{(M19.3)}
$$

**M19.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M19.4)}
$$

**M19.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.46, 0.3, 0.24)
\qquad \text{(M19.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o2` — “testable_lead × confabulation_prone” (index 2, C = -0.700); the prior is `D = (0.1656, 0.1104, 0.1944, 0.1296, 0.0745, 0.0497, 0.0875, 0.0583, 0.0359, 0.0239, 0.0421, 0.0281)` and the posterior after that observation is `q0 = (0.1891, 0.1100, 0.2323, 0.1338, 0.0989, 0.0535, 0.1052, 0.0556, 0.0083, 0.0033, 0.0076, 0.0024)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.373. Values are copied from [`evidence/worked_examples/M19.json`](../../evidence/worked_examples/M19.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Run forward simulation | (0.188, 0.141, 0.096, 0.072, 0.136, 0.101, 0.069, 0.051, 0.056, 0.041, 0.028, 0.021) | (0.228, 0.064, 0.277, 0.140, 0.160, 0.130) | -0.280 | +0.239 | -0.041 | 0.460 | 0.0013 | yes (max \|Δ\| = 6.63e-08) |
| u1 — Ask inverse question | (0.063, 0.057, 0.054, 0.048, 0.177, 0.158, 0.150, 0.134, 0.046, 0.041, 0.039, 0.035) | (0.152, 0.076, 0.274, 0.201, 0.138, 0.158) | +0.021 | +0.204 | +0.225 | 0.300 | 0.0609 | yes (max \|Δ\| = 1.69e-07) |
| **u2 — Run fast physical check** (selected) | (0.063, 0.109, 0.113, 0.195, 0.026, 0.045, 0.046, 0.079, 0.044, 0.076, 0.075, 0.128) | (0.195, 0.066, 0.217, 0.149, 0.142, 0.231) | +0.084 | +0.326 | +0.410 | 0.240 | 0.9378 | yes (max \|Δ\| = 1.31e-07) |

Highest policy probability at t = 0: u2 — Run fast physical check, `q(π=u2) = 0.9378`, with EU = +0.084, IG = +0.326, and neg-EFE = +0.410 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Run fast physical check (matches highest-probability action: yes). Max |Δneg-EFE| = 1.31e-07; max |Δq(π)| = 1.69e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Run fast physical check”) and observation `o0` (“ungrounded_answer × confabulation_prone”), the predicted next state is `p1 = (0.0632, 0.1091, 0.1132, 0.1952, 0.0263, 0.0451, 0.0460, 0.0789, 0.0444, 0.0756, 0.0752, 0.1278)`, the unnormalized update is `(0.0250, 0.0430, 0.0379, 0.0653, 0.0030, 0.0056, 0.0048, 0.0087, 0.0002, 0.0005, 0.0003, 0.0005)`, and the posterior is `q1 = (0.1281, 0.2205, 0.1943, 0.3352, 0.0156, 0.0289, 0.0247, 0.0447, 0.0012, 0.0025, 0.0016, 0.0026)`. PyMDP's committed `simulation.beliefs[1]` is `(0.1281, 0.2205, 0.1943, 0.3352, 0.0156, 0.0289, 0.0247, 0.0447, 0.0012, 0.0025, 0.0016, 0.0026)`, with maximum absolute error 2.84e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The research lead must infer whether the answer is unverified_guess, checkable_candidate, or verified_insight and whether the verification context is slow or fast and the world model brittle or grounded, using noisy o_answer and o_calibration readouts. Fluent model outputs can mimic verified answers, checks can be ambiguous, and calibration depends on absorbed physical-world verification.

### Epistemic value

Inverse questioning is informative from unverified guesses because it spreads predictions across ungrounded and checkable statuses; fast physical checks are diagnostic once a candidate is checkable and also build access and calibration; forward simulation adds little information when insight is already verified. Exact IG and EFE values are generated from the committed matrices.

### Pragmatic value

C_answer=(-1.8, 0.1, 1.5) prefers verified answers over testable leads over ungrounded answers, and C_calibration=(-0.8, 0.9) prefers calibrated grounding. Inverse questioning moves unverified guesses toward checkable candidates, fast checks convert checkable candidates to verified insight and can improve verification access/calibration, and forward simulation preserves verified insight.

### Policy reading

The contingent policy should ask inverse questions when unverified_guess and slow/brittle context dominate, use fast physical checks when a candidate is checkable and verification can ground the model, and use forward simulation to preserve or stress-test verified insight; noisy readouts shift belief among grounding and verification contexts. Implications break down where verification is slow or unavailable, where inverse questions systematically confabulate, or where simulation is cheaper and more reliable; exact traces and metrics come from generated evidence.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Run forward simulation = 4; u1 Ask inverse question = 1; u2 Run fast physical check = 7 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.808 |
| Max single-action share | 0.583 |
| Preference gain | +0.473 |
| Mean chosen expected utility (EU) | 0.587 |
| Mean chosen information gain (IG) | 0.277 |
| Mean chosen neg-EFE | 0.864 |
| Policy entropy (normalized mean) | 0.141 |
| Belief entropy, initial → final | 0.829 → 0.877 (reduction -0.048) |
| EFE recomputation max abs error | 2.75e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.473 > 0); EFE-consistency check met (max |Δneg-EFE| 2.75e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.583 (met) |
| Normalized action entropy | 0.000 | 0.808 |
| Preference gain (raw nats) | +1.088 | +0.473 |
| Mean chosen EU (raw nats) | 1.614 | 0.587 |
| Mean chosen IG | 0.176 | 0.277 |

Per-model analysis: [`evidence/active_inference/M19.json`](../../evidence/active_inference/M19.json). Recomputed from `evidence/models/M19/extracted.json`, `evidence/models/M19/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.600); normalized action entropy 0.512–0.836 (mean 0.686); preference gain +0.473–+2.007 (mean +1.120); max action share 0.500–0.750 (mean 0.633).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 4 / 1 / 7 | 3 | 0.808 | +0.473 | 0.583 | met |
| 1 | 5 / 0 / 7 | 2 | 0.618 | +0.898 | 0.583 | met |
| 2 | 9 / 1 / 2 | 3 | 0.657 | +1.290 | 0.750 | met |
| 3 | 5 / 1 / 6 | 3 | 0.836 | +0.932 | 0.500 | met |
| 4 | 9 / 0 / 3 | 2 | 0.512 | +2.007 | 0.750 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Run forward simulation | u1 — Ask inverse question | u2 — Run fast physical check |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 48 (20.8%) | 10 (4.3%) | 173 (74.9%) |
| Best-IG grid points | 43 | 27 | 161 |
| Observed seed-0 action counts | 4 | 1 | 7 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.618); grid-optimal actions: u0 (Run forward simulation), u1 (Ask inverse question), u2 (Run fast physical check); observed seed-0 actions: u0 (Run forward simulation), u1 (Ask inverse question), u2 (Run fast physical check); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.242 | 0.095 | -0.147 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.803 | 0.637 | -0.166 |
| Preference range `max C - min C` (raw nats) | 4.500 | 5.000 | +0.500 |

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

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** A scientific research lead using an AI world model to turn a question into a grounded discovery by choosing among forward simulation, inverse questioning, and fast physical checking as grounding and verification context change.
- **Preference (`C`, modality log-preferences):** C_answer ranks verified_answer highest, testable_lead next, and ungrounded_answer lowest; C_calibration ranks calibrated_grounding above confabulation_prone. Additive preferences reward grounded answers and calibrated world-model behavior. Exact modality vectors: C_answer=(-1.8, 0.1, 1.5), C_calibration=(-0.8, 0.9); the joint preference C(o) is the sum across modalities.
- **Dynamics (`B`, factor transitions):** Forward simulation u0 is assumption-locked from unverified guesses yet preserves verified insights; inverse questioning u1 generates checkable candidates from guesses, refines candidates without confirming them, and disturbs verified insights; fast physical checks u2 are weak on vague unverified guesses with some misleading false-verification risk, convert checkable candidates strongly to verified insights, and reconfirm verified insights less strongly than simulation. B_verification_context tracks access to fast verification and model calibration under each tool. Exact action-conditioned factor transitions: B_grounding u0 (Run forward simulation): unverified_guess->unverified_guess 0.68, checkable_candidate->checkable_candidate 0.62, verified_insight->verified_insight 0.8. B_grounding u1 (Ask inverse question): unverified_guess->checkable_candidate 0.66, checkable_candidate->checkable_candidate 0.54, verified_insight->checkable_candidate 0.44. B_grounding u2 (Run fast physical check): unverified_guess->unverified_guess 0.7, checkable_candidate->verified_insight 0.78, verified_insight->verified_insight 0.56. B_verification_context u0 (Run forward simulation): slow_brittle_verification->slow_brittle_verification 0.5016, slow_grounded_verification->slow_grounded_verification 0.4408, fast_brittle_verification->slow_brittle_verification 0.3828, fast_grounded_verification->slow_grounded_verification 0.3364. B_verification_context u1 (Ask inverse question): slow_brittle_verification->slow_brittle_verification 0.396, slow_grounded_verification->slow_grounded_verification 0.396, fast_brittle_verification->fast_brittle_verification 0.336, fast_grounded_verification->fast_grounded_verification 0.336. B_verification_context u2 (Run fast physical check): slow_brittle_verification->slow_grounded_verification 0.336, slow_grounded_verification->slow_grounded_verification 0.456, fast_brittle_verification->fast_grounded_verification 0.4704, fast_grounded_verification->fast_grounded_verification 0.6384.
- **Prior (`D`, factor priors):** The grounding prior starts mostly at unverified_guess with substantial checkable-candidate mass and a small verified share; the verification-context prior starts most heavily in slow and brittle contexts, reflecting limited fast labs and imperfect model absorption. Exact factor priors: D_grounding=(0.6, 0.27, 0.13), D_verification_context=(0.276, 0.184, 0.324, 0.216).
- **Habit (`E`, action prior):** The habit prior favors conventional forward simulation over inverse questioning and physical checks. Exact habit vector over actions: E=(0.46, 0.3, 0.24).
- **Key tradeoff:** Cheap inverse questions search broadly over candidates when grounding is uncertain versus paying for fast physical checks that can verify a checkable candidate, and preserving verified insights with forward simulation without locking in unverified assumptions or letting questioning disturb grounded knowledge.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_grounding` | Answer grounding status | 3 | unverified_guess / checkable_candidate / verified_insight | Grounding status of the current answer: unverified_guess, checkable_candidate, or verified_insight; updated through physical checks and model reasoning. |
| 1 | `s_verification_context` | Verification access and model calibration context | 4 | slow_brittle_verification / slow_grounded_verification / fast_brittle_verification / fast_grounded_verification | Combined verification access and model calibration context in four levels: slow or fast_lab_verification crossed with brittle_absorbed_model or grounded_world_model. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_answer` | Model answer readout | 3 | ungrounded_answer / testable_lead / verified_answer | Noisy model-answer readout across ungrounded_answer, testable_lead, and verified_answer; fluent outputs can masquerade as testable or verified answers. |
| 1 | `o_calibration` | Model calibration readout | 2 | confabulation_prone / calibrated_grounding | Noisy calibration readout distinguishing confabulation_prone model behavior from calibrated_grounding, shaped by grounding and verification context. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Inverse-Question Search Loop | `action_lever` | Cheaply querying the world model for candidate causes or solutions instead of running forward simulations. | Action u1 and B_grounding transitions from unverified_guess toward checkable_candidate. |
| Self-Driving Lab Verifier | `instrument` | Fast physical checking loop that tests concrete candidate predictions in the physical world. | Action u2; s_verification_context fast_lab levels and B_verification_context under u2. |
| Confident Confabulation Trap | `failure_mode` | Fluent world-model outputs can look like testable leads or verified answers before physical verification. | A_answer false-positive mass from unverified_guess and brittle calibration; B_grounding u2 false-verification risk from s0. |
| World-Model Absorption Deficit | `state_mechanism` | A world model is only as trustworthy as the physical-world structure it has absorbed and verified. | s_verification_context brittle vs grounded levels, A_calibration, and B_verification_context transitions. |
| Physical-World Verification Barrier | `constraint` | Some domains permit quick physical checks while others require slow verification or remain hard to test. | s_verification_context slow vs fast levels and B_verification_context prior/transition mechanics. |
| Cheap Candidate Discovery | `resource` | Cheap inverse-question generation lets researchers search over many candidates before committing to checks. | B_grounding u1 candidate-generating transitions and C_answer preference for testable/verified answers. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Run forward simulation | Run a conventional forward simulation from assumptions; slow and assumption-locked but preserves verified insight and stress-tests it. |
| 1 | Ask inverse question | Ask the world model an inverse question such as what would make this happen; cheap broad candidate generation that can confabulate and disturb verified insights. |
| 2 | Run fast physical check | Run a fast physical check in a self-driving-lab loop; weak on vague guesses and occasionally misleading, but converts checkable candidates to verified insights. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Scott Duke Kominers's argument that AI models have absorbed enough world structure to develop expert-like intuition and act as world models, the opposite of simulation: researchers ask what would make an outcome happen and search over cheap candidate answers instead of only running forward simulations. Kominers notes economics researchers already use LLMs to simulate preferences, beliefs, and decisions, expects natural-science progress in 2027, stresses that a world model is only as trustworthy as what it has absorbed and depends on machines reading and verifying more of the physical world, and expects first wins where answers can be checked quickly, such as self-driving labs. The factored model uses two state factors (grounding status and a combined verification-access/model-calibration context), two observation modalities (answer quality and model calibration), and three actions (forward simulation, inverse question, fast physical check); it omits domain physics, verification-speed heterogeneity beyond two regimes, training-data provenance, and multi-candidate portfolios.

### Modeling choices

- The decision maker is a scientific research lead because the essay concerns how researchers use world-model intuition to choose experiments and answers under uncertainty about grounding.
- Two state factors separate grounding status (unverified_guess, checkable_candidate, verified_insight) from verification access and model calibration (four levels), keeping 12 joint states and preserving the essay's coupling between checking infrastructure and model trust.
- Two observation modalities capture answer grounding (ungrounded, testable lead, verified answer) and model calibration (confabulation-prone vs calibrated); noisy readouts encode confident false positives and ambiguous checks.
- Actions are forward simulation, inverse questioning, and fast physical checking, mirroring the contrast between simulation and inverse questions plus the essay's emphasis on quick physical verification.
- Additive preferences reward verified answers and calibrated grounding; the prior starts unverified and slow/brittle; the habit prior favors conventional simulation; a twelve-step horizon models repeated hypothesis-check cycles.

### Parameter rationale

- A_answer and A_calibration are authored illustrative priors, not fitted numbers: unverified guesses emit testable-lead or verified-answer readouts more often when calibration is brittle, checkable candidates look ungrounded under ambiguous checks, and calibrated grounding is less visible under slow verification.
- B_grounding and B_verification_context encode tool-specific mechanisms as illustrations: forward simulation stays unverified from guesses but preserves verified insight; inverse questioning turns guesses into checkable candidates while disturbing verified insight; fast checks are weak on vague guesses with misleading verification risk, convert candidates strongly, and improve fast/grounded verification context.
- C_answer=(-1.8, 0.1, 1.5) and C_calibration=(-0.8, 0.9) reflect the asymmetric stakes of false grounded answers versus verified calibrated insight; D and E=(0.46, 0.30, 0.24) are hand-set priors, never estimated parameters.
- The 12-state, 6-observation factored model makes the essay's guess-to-check loop and physical-world grounding mechanism explicit; custom elements are conceptual mappings, not fitted mechanisms.

### Empirical anchors

- Prospective calibration and hit rates of AI world-model proposals against subsequent experiments, measurements, or self-driving-lab checks.
- Fraction of inverse-question candidates that become testable and survive fast physical verification, plus cost and elapsed time per verified insight.
- Rates at which verified insights are later overturned, fail replication, or require re-checking, probing persistence of verified_insight and disturbance by renewed questioning.
- Comparison of forward-simulation accuracy and cost against inverse-question plus physical-check workflows on matched scientific tasks.

### Rival explanations

- Improved conventional forward simulation could outperform inverse questioning, making world-model intuition a secondary heuristic rather than the primary route to answers.
- The bottleneck may be experimental instrumentation and domain coverage rather than candidate generation, so the hidden state should track verification capacity or measurement access more finely.
- Fluent model outputs might reflect memorized patterns or benchmark leakage rather than general world structure, raising false-positive verified readouts and making modeled grounding transitions optimistic.

### Policy reading

For research leads and funders, the model implies using cheap inverse questions when unverified_guess and weak verification context dominate, spending fast physical checks only when candidates are checkable and can ground the model, and reserving forward simulation for preserving or stress-testing verified insights. Institutionally it argues for tying trust and resources to physical verification rather than fluent model confidence. These implications break down where verification is slow or unavailable, where inverse questions systematically confabulate, or where simulation is cheaper and more reliable than checking.

### Revision conditions

- Empirical audits showing inverse questions rarely produce checkable leads beyond baselines, or that fast checks generate frequent misleading confirmations, should revise A and B.
- Evidence that forward simulation reliably verifies or extends insights would raise u0's pragmatic role and reduce the value of inverse questioning.
- If verification bottlenecks or training-data provenance dominate outcomes, add finer verification-access or model-grounding factors rather than keeping the combined context.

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

- Illustrative factored categorical POMDP for world-model grounding with two state factors (12 joint states), two observation modalities (6 joint observations), and three actions; not an empirical forecast or a 3x3x3 model.
- Domain physics, verification-speed heterogeneity beyond slow vs fast, model training data, and multi-candidate search portfolios are collapsed or omitted; matrix entries are hand-set illustrative priors not fitted to scientific-discovery data.
- Combining verification access and model calibration into one four-level factor keeps PyMDP rendering tractable while coupling those mechanisms; custom elements are conceptual mappings rather than extra numeric parameters.
- All three tools remain genuine alternatives with state-contingent roles; EU, IG, and EFE behavior and trace metrics depend on the committed priors and are reported only from generated evidence.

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
