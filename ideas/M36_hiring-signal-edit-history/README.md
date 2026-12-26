<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M36 — The hiring signal is in the edit history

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
| Code | `M36` |
| Number | 36 |
| GNN model name | Revision-History Talent Signal |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | The New Founder Class |
| Title | The hiring signal is in the edit history |
| Contributors | Charlie Keinath |
| Contributor team | Frontier |
| Source heading | The hiring signal is in the edit history |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--18) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 36 (M36) — Revision-History Talent Signal: six-panel evidence figure](../../manuscript/figures/models/M36.png)

**Model 36 (M36) — Revision-History Talent Signal.** Six-panel evidence figure for the Big Idea “The hiring signal is in the edit history” (Charlie Keinath; The New Founder Class), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M36/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_process(3: Opaque polished artifact/Revision behavior observed/Verified intervention judgment) × s_explanation(2: Surface rationale/Tradeoff + disconfirming evidence); o0–o5 = joint observations over o_evidence(3: Finished product only/Revision moves/rationale/Confirmed intervention judgment) × o_rationale(2: Vague justification/Tradeoff and disconfirming test stated); u0 = Judge finished artifact; u1 = Run revision interview; u2 = Center revision history in hiring. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M36.png) · [vector PDF](../../manuscript/figures/models_pdf/M36.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M36/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M36/simulation.json`. Numbers (M36.1)–(M36.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M36

These equations instantiate the shared family definitions for **M36: Revision-History Talent Signal** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_process (Process visibility, 3 levels)`; `s_explanation (Explanation depth, 2 levels)`; `o_evidence (Process evidence, 3 levels)`; `o_rationale (Rationale quality, 2 levels)`; `u_0 = Judge finished artifact`; `u_1 = Run revision interview`; `u_2 = Center revision history in hiring`

**M36.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Judge finished artifact`, `Run revision interview`, and `Center revision history in hiring`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.326891, 0.487838, 0.099058, 0.0428607, 0.0374219, 0.0059296)
\qquad \text{(M36.1)}
$$

**M36.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.5328, 0.1872, 0.148, 0.052, 0.0592, 0.0208)
\qquad \text{(M36.2)}
$$

**M36.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-3.4, -1.2, -0.6, 1.6, 1.6, 3.8)
\qquad \text{(M36.3)}
$$

**M36.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M36.4)}
$$

**M36.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.56, 0.31, 0.13)
\qquad \text{(M36.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Finished product only × Tradeoff and disconfirming test stated” (index 1, C = -1.200); the prior is `D = (0.5328, 0.1872, 0.1480, 0.0520, 0.0592, 0.0208)` and the posterior after that observation is `q0 = (0.3269, 0.4878, 0.0991, 0.0429, 0.0374, 0.0059)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -1.212. Values are copied from [`evidence/worked_examples/M36.json`](../../evidence/worked_examples/M36.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Judge finished artifact | (0.489, 0.265, 0.120, 0.056, 0.048, 0.022) | (0.391, 0.149, 0.224, 0.122, 0.065, 0.050) | -1.155 | +0.213 | -0.943 | 0.560 | 1.41e-13 | yes (max \|Δ\| = 2.28e-07) |
| **u1 — Run revision interview** (selected) | (0.049, 0.130, 0.166, 0.436, 0.066, 0.154) | (0.131, 0.119, 0.185, 0.301, 0.068, 0.195) | +0.633 | +0.310 | +0.944 | 0.310 | 0.9998 | yes (max \|Δ\| = 1.71e-07) |
| u2 — Center revision history in hiring | (0.152, 0.281, 0.113, 0.195, 0.104, 0.156) | (0.211, 0.151, 0.183, 0.213, 0.071, 0.171) | +0.096 | +0.358 | +0.454 | 0.130 | 1.65e-04 | yes (max \|Δ\| = 5.69e-08) |

Highest policy probability at t = 0: u1 — Run revision interview, `q(π=u1) = 0.9998`, with EU = +0.633, IG = +0.310, and neg-EFE = +0.944 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Run revision interview (matches highest-probability action: yes). Max |Δneg-EFE| = 2.28e-07; max |Δq(π)| = 5.73e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Run revision interview”) and observation `o0` (“Finished product only × Vague justification”), the predicted next state is `p1 = (0.0486, 0.1300, 0.1661, 0.4359, 0.0657, 0.1536)`, the unnormalized update is `(0.0282, 0.0317, 0.0455, 0.0146, 0.0104, 0.0005)`, and the posterior is `q1 = (0.2157, 0.2419, 0.3472, 0.1119, 0.0795, 0.0038)`. PyMDP's committed `simulation.beliefs[1]` is `(0.2157, 0.2419, 0.3472, 0.1119, 0.0795, 0.0038)`, with maximum absolute error 7.15e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The evaluator observes o_evidence (finished product only, revision moves/rationale, confirmed intervention judgment) and o_rationale (vague justification vs tradeoff and disconfirming test stated) while hidden factors are s_process (Opaque polished artifact, Revision behavior observed, Verified intervention judgment) and s_explanation (Surface rationale vs Tradeoff + disconfirming evidence). Polished artifacts mimic rationale 0.27–0.34, shallow rationale collapses observed process to finished-only 0.36, and verified judgment can still read as artifact-only 0.24 when explanation is shallow, so process visibility and explanation depth must be inferred jointly.

### Epistemic value

Two modalities keep rationale quality distinct from process evidence: A_evidence separates finished-only (0.66 opaque+shallow) from confirmed judgment (0.78 verified+deep), while A_rationale separates vague (0.66–0.88 shallow) from tradeoff+disconfirming (0.58–0.92 deep). Revision interview and centering spread predictions across process and explanation states; at prior D the one-step policy posterior is u1 revision interview ≈1.00 with u0/u2 ≈0.00.

### Pragmatic value

Joint preference sums C_evidence=(-2.4, 0.4, 2.6) and C_rationale=(-1.0, 1.2): confirmed judgment plus deep rationale is best (+3.8), revision rationale plus deep explanation +1.6, and finished-only plus vague justification worst (-3.4). u1 surfaces revision behavior and deep explanation; u2 converts observed behavior into verified judgment but erodes if repeated; u0 regresses toward opaque artifact reading.

### Policy reading

Design intent: run a revision interview (u1) under early uncertainty or when verification needs renewal, center revision history (u2) once observed revision behavior is inferred, and treat artifact judging (u0) as legacy habit. On seed 0 the policy realizes action trace 111111121212 with observation trace 105550135303, counts u0=0, u1=9, u2=3 (max share 0.750, preference gain +1.829, mean chosen IG 0.337). All seeds 0–4 pass thresholds; implications break down if revision exercises are coachable, unfair, or poorly predictive.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Judge finished artifact = 0; u1 Run revision interview = 9; u2 Center revision history in hiring = 3 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.512 |
| Max single-action share | 0.750 |
| Preference gain | +1.829 |
| Mean chosen expected utility (EU) | 1.236 |
| Mean chosen information gain (IG) | 0.337 |
| Mean chosen neg-EFE | 1.573 |
| Policy entropy (normalized mean) | 0.205 |
| Belief entropy, initial → final | 0.688 → 0.651 (reduction +0.037) |
| EFE recomputation max abs error | 3.10e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.750 ≤ 0.8); preference-gain check met (PG +1.829 > 0); EFE-consistency check met (max |Δneg-EFE| 3.10e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.750 (met) |
| Normalized action entropy | 0.000 | 0.512 |
| Preference gain (raw nats) | +1.130 | +1.829 |
| Mean chosen EU (raw nats) | 1.211 | 1.236 |
| Mean chosen IG | 0.285 | 0.337 |

Per-model analysis: [`evidence/active_inference/M36.json`](../../evidence/active_inference/M36.json). Recomputed from `evidence/models/M36/extracted.json`, `evidence/models/M36/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.512–0.618 (mean 0.560); preference gain +1.829–+3.362 (mean +2.482); max action share 0.583–0.750 (mean 0.683).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 9 / 3 | 2 | 0.512 | +1.829 | 0.750 | met |
| 1 | 0 / 9 / 3 | 2 | 0.512 | +2.396 | 0.750 | met |
| 2 | 0 / 8 / 4 | 2 | 0.579 | +2.296 | 0.667 | met |
| 3 | 0 / 8 / 4 | 2 | 0.579 | +2.529 | 0.667 | met |
| 4 | 0 / 7 / 5 | 2 | 0.618 | +3.362 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Judge finished artifact | u1 — Run revision interview | u2 — Center revision history in hiring |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 207 (89.6%) | 24 (10.4%) |
| Best-IG grid points | 1 | 17 | 213 |
| Observed seed-0 action counts | 0 | 9 | 3 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.304); grid-optimal actions: u1 (Run revision interview), u2 (Center revision history in hiring); observed seed-0 actions: u1 (Run revision interview), u2 (Center revision history in hiring); unused in seed 0: u0 (Judge finished artifact); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 2 of 3 actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.243 | 0.254 | +0.011 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.734 | 0.644 | -0.090 |
| Preference range `max C - min C` (raw nats) | 4.650 | 7.200 | +2.550 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

As AI makes it cheap to produce a polished strategy memo or working prototype, a candidate's finished work no longer distinguishes strong from weak applicants on paper. The decisions along the way—what a candidate investigates, keeps, changes, and the tradeoffs they accept—become the more revealing hiring signal, so interviews and evaluation shift toward revision and process.

### Request or prediction

Keinath expects frontier technology companies in 2027 to make a candidate's process and revision history more central in hiring, and points to revision-based interviews—such as giving candidates a plausible AI-generated answer with a consequential flaw and asking them to explain the tradeoff they accepted—as a way to observe how they think.

### Source excerpt

> For instance, recruiters and hiring managers can give candidates a plausible AI-generated answer with a consequential flaw. Watch what they investigate, what they keep, and what they change.

Source: [The hiring signal is in the edit history](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--18) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. AI lets both strong and weak candidates submit a polished strategy memo or working prototype, so finished outputs look the same on paper and stop revealing ability.
2. As with open source and crypto, which added more objective, machine-verifiable signals, AI requires expanding what and how companies identify and test talent.
3. Interviews built around revision, such as giving candidates a plausible AI-generated answer with a consequential flaw and watching what a candidate investigates, keeps, and changes, expose the decisions behind the output.
4. Asking candidates to explain the tradeoff they accepted and the evidence that would make them reconsider surfaces where they intervene and what questions they interrogate.
5. Frontier companies make process and revision history more central because as producing an answer gets cheaper, knowing where to intervene becomes more valuable.

### Bottleneck

Designing evaluation that genuinely reveals the process behind a polished artifact—when producing answers is cheap and finished work no longer separates strong from weak candidates—and making revision evidence central and comparable in hiring decisions.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** A recruiter or hiring manager choosing how to evaluate a candidate: score the finished artifact, run a revision-based interview, or make the candidate's revision history central to the hiring decision.
- **Preference (`C`, modality log-preferences):** C_evidence=(-2.4, 0.4, 2.6) ranks confirmed intervention judgment above revision moves/rationale above finished-product-only; C_rationale=(-1.0, 1.2) favors an explicit tradeoff and disconfirming test over vague justification. Jointly, confirmed judgment with deep rationale is best (+3.8), finished product only with vague justification worst (-3.4).
- **Dynamics (`B`, factor transitions):** B_process[u, next, prev] rows next: u0 artifact ((0.82,0.50,0.34),(0.13,0.36,0.44),(0.05,0.14,0.22)); u1 revision interview ((0.20,0.08,0.10),(0.64,0.44,0.42),(0.16,0.48,0.48)); u2 center revision history ((0.52,0.04,0.08),(0.32,0.18,0.50),(0.16,0.78,0.42)). B_explanation[u]: u0 ((0.84,0.50),(0.16,0.50)); u1 ((0.42,0.16),(0.58,0.84)); u2 ((0.54,0.22),(0.46,0.78)). Artifact judging keeps opacity 0.82 and regresses observed/verified process (0.50/0.34 to opaque); revision interviews surface revision behavior from opaque 0.64, verify judgment 0.48, and deepen explanation 0.58; centering revision history converts observed→verified 0.78 and deep explanation 0.78? (from observed? B_expl factor u2: shallow→deep 0.46, deep→deep 0.78) while repeated centering from verified erodes to observed 0.50 and can calcify.
- **Prior (`D`, factor priors):** D_process=(0.72, 0.20, 0.08) and D_explanation=(0.74, 0.26) start mostly opaque with surface rationale, matching candidates presenting polished outputs that look the same on paper.
- **Habit (`E`, action prior):** E=(0.56, 0.31, 0.13) tilts toward judging finished artifacts as the cheapest screen, with revision interviews second and centering revision history least habitual.
- **Key tradeoff:** Judging the finished artifact is cheap and habitual (E 0.56) but keeps process opaque (0.82) and regresses observed or verified process; revision interviews surface behavior (opaque→observed 0.64) and explanation depth (0.58) but can leave judgment unverified (0.48 observed); centering revision history converts observed behavior into verified judgment (0.78) but repeated centering without fresh interviews erodes verification (0.50 to observed) and calcifies. Polished artifacts can mimic rationale (A_evidence rationale 0.27/0.34 from opaque) and leave explanation vague (A_rationale vague 0.88/0.42), so process visibility and explanation depth must be inferred jointly.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_process` | Process visibility | 3 | Opaque polished artifact / Revision behavior observed / Verified intervention judgment | What evaluation has revealed about the candidate’s process: a polished output with opaque process, revision behavior observed under a flawed-answer exercise, or verified intervention judgment. |
| 1 | `s_explanation` | Explanation depth | 2 | Surface rationale / Tradeoff + disconfirming evidence | Whether the candidate explains only a surface rationale or explains the tradeoff they accepted and the evidence that would make them reconsider. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_evidence` | Process evidence | 3 | Finished product only / Revision moves/rationale / Confirmed intervention judgment | Observed process readout: finished product only, revision moves and rationale, or confirmed intervention judgment; polished artifacts can mimic rationale. |
| 1 | `o_rationale` | Rationale quality | 2 | Vague justification / Tradeoff and disconfirming test stated | Whether the explanation is a vague justification or states the accepted tradeoff and the evidence that would trigger reconsideration. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Flawed AI-generated answer | `instrument` | A plausible AI-generated answer with a consequential flaw used as the stimulus for a revision interview. | Action u1; B_process opaque→observed 0.64 and observed→verified 0.48; B_explanation shallow→deep 0.58. |
| Revision behavior trace | `observation_signal` | What the candidate investigates, keeps, and changes reveals decisions along the way that a finished artifact hides. | Modality o_evidence outcome Revision moves/rationale; A_evidence emits it 0.52/0.66 from observed process and 0.27/0.34 from opaque states. |
| Tradeoff and disconfirming evidence | `threshold` | The candidate explains the tradeoff accepted and the evidence that would make them reconsider, distinguishing deep judgment from surface polish. | State factor s_explanation and modality o_rationale; A_rationale emits deep explanation 0.92 at verified+deep vs 0.12 at opaque+shallow; C_rationale=(-1.0, 1.2). |
| Polished artifact delusion | `failure_mode` | Strong and weak candidates can submit the same polished memo or working prototype, making artifact-only evaluation opaque. | Action u0; B_process keeps opaque 0.82 and regresses observed 0.50/verified 0.34 to opaque; A_evidence finished-only 0.66/0.58 from opaque states. |
| Process-centered hiring | `institution` | Frontier companies make process and edit history more central in hiring as producing an answer becomes cheap. | Action u2; B_process observed→verified 0.78; B_explanation deep retention 0.78 while shallow→deep 0.46. |
| Centering calcification | `failure_mode` | Repeated centering of revision history without fresh interviews erodes verified judgment back into observed or opaque process. | B_process u2 from verified yields observed 0.50, verified 0.42, opaque 0.08; B_explanation u2 deep→shallow 0.22. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Judge finished artifact | Evaluate the polished strategy memo or working prototype alone, without seeing process; fast but hides the decisions along the way. |
| 1 | Run revision interview | Give the candidate a plausible AI-generated answer with a consequential flaw, watch what they investigate, keep, and change, and ask them to explain the tradeoff and what evidence would change their mind. |
| 2 | Center revision history in hiring | Examine edit and revision history directly and weight process evidence in advancing or hiring decisions. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Charlie Keinath’s argument that when AI lets strong and weak candidates submit similarly polished strategy memos or working prototypes, finished work stops telling enough and the decisions along the way become more revealing. The essay points to earlier technology shifts like open source and crypto that expanded how talent is identified and tested, and proposes interviews built around revision: give a candidate a plausible AI-generated answer with a consequential flaw, watch what they investigate, keep, and change, and ask them to explain the tradeoff they accepted and the evidence that would make them reconsider. It expects frontier companies to make process and revision history more central as producing answers gets cheaper. The factored model represents a recruiter choosing artifact judgment, revision interview, or revision-history-centered hiring over process visibility and explanation depth, with evidence and rationale modalities; it abstracts away fairness, legal constraints, interview validity, other process signals, and role-specific skills.

### Modeling choices

- The decision maker is a recruiter or hiring manager because the essay addresses how companies identify and test talent when finished work is cheap to produce.
- Two state factors separate process visibility (Opaque polished artifact, Revision behavior observed, Verified intervention judgment) from explanation depth (Surface rationale vs Tradeoff + disconfirming evidence), capturing the essay’s explicit tradeoff-and-reconsideration question.
- Two observation modalities separate process evidence (finished-only, revision moves/rationale, confirmed judgment) from rationale quality (vague vs tradeoff and disconfirming test stated), so polished artifacts that mimic rationale are distinguishable from deep explanations.
- Three actions—judge finished artifact, run revision interview, center revision history—mirror the legacy artifact screen, the proposed revision exercise, and the hiring emphasis the essay predicts.
- C_evidence=(-2.4, 0.4, 2.6) and C_rationale=(-1.0, 1.2) reward confirmed intervention judgment plus deep rationale; D starts opaque and shallow; E tilts toward artifact judging; horizon 12 and gamma 16 are conventions.

### Parameter rationale

- All entries are authored illustrative priors, not fitted psychometric parameters. A_evidence gives opaque states finished-only 0.66–0.58 and confirmed judgment only 0.07–0.08, observed+deep reads rationale 0.66, and verified+deep reads confirmed 0.78; A_rationale separates vague (0.66–0.88 shallow) from tradeoff+disconfirming (0.58–0.92 deep).
- B_process encodes artifact regression (opaque stay 0.82; observed→opaque 0.50), interview surfacing (opaque→observed 0.64; verified 0.48), and centering conversion (observed→verified 0.78) with erosion under repetition (verified→observed 0.50, verified stay 0.42). B_explanation encodes deep-explanation building under interview (0.58) and centering (0.46) with retention 0.84/0.78 and calcification decay 0.22 under repeated centering.
- C_evidence=(-2.4, 0.4, 2.6), C_rationale=(-1.0, 1.2), D_process=(0.72, 0.20, 0.08), D_explanation=(0.74, 0.26), and E=(0.56, 0.31, 0.13) are authored priors for stakes, opaque/shallow start, and artifact-screening habit.
- Horizon 12 and gamma 16 are interface conventions; the model is not a validated selection instrument and does not estimate predictive validity.

### Empirical anchors

- Predictive validity of revision-history or revision-exercise scores versus finished-artifact scores for later job performance, measured from hiring outcomes and performance reviews.
- Rate at which reviewers distinguish strong from weak candidates submitting identical or near-identical finished AI-assisted work, using blind artifact versus revision-transcript scoring.
- Candidate behaviors in a flawed-answer revision exercise—what they investigate, keep, change, and the tradeoff they explain—coded against later supervisor assessments of intervention judgment.
- Adoption of revision exercises or edit-history review in frontier-company hiring and cost or time per hire compared with artifact-only review.

### Rival explanations

- A credential-and-artifact account says polished work plus references and pedigree still predict performance and revision exercises add noise; the model treats artifact-only judgment as disfavored and cannot establish incremental validity without outcome data.
- A candidate-preparation account says savvy candidates can perform well in revision interviews without durable intervention judgment; s_process=Verified judgment treats displayed revision behavior as verified and omits strategic impression management.
- A fairness-and-access account says edit-history and process data favor candidates with visible digital traces or time to polish; the model abstracts away equity, privacy, and legal constraints.

### Policy reading

Contingent policies imply evaluators should run a revision interview under early uncertainty or when verification needs renewal, center revision history once revision behavior is observed, and stop treating finished artifacts alone as the main signal. For hiring institutions this supports flawed-answer revision exercises and edit-process review. Implications break down if revision exercises are coachable, unfair, or poorly predictive, or if artifact-only review plus work samples already captures relevant ability.

### Revision conditions

- If validation studies show finished-artifact scores predict performance as well as revision-history scores, revise the C weighting and the verified-judgment state.
- If candidates can game revision interviews or inter-rater reliability is low, weaken the sharp A_evidence verified readout and the 0.78 observed→verified conversion.
- If legal or fairness analysis rules out edit-history data for hiring, shift the policy implication toward structured work-sample tests rather than process-history screening.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `candidate_artifact_signal` | `capability` | Candidate's finished work, such as a polished strategy memo or working prototype, and its revision or edit history. |
| `revision_exercise_response` | `evidence` | Observable candidate moves in a revision exercise: what they investigate, keep, and change, plus the tradeoff and disconfirming evidence they explain. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `revision_screen_action` | `option` | The chosen evaluation approach (finished artifact, revision interview, or revision-history-centered decision) for downstream hiring models. |
| `process_evidence_signal` | `evidence` | Belief-updated readout of the candidate's intervention judgment and process quality as a hiring signal. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, revision-based evaluation would distinguish strong from weak candidates who submit similar finished AI-assisted work, and revision-history signals would predict on-the-job performance better than artifact-only review.
- **Failure signal:** Finished artifacts would remain as predictive of performance as revision evidence, or revision interviews would add noise and cost without separating candidate ability.
- **Observable metrics:**
  - predictive validity of finished-artifact scores versus revision-history scores for later performance
  - rate at which reviewers distinguish strong from weak candidates with identical finished outputs
  - share of frontier-company hiring processes that include revision exercises or edit-history review
  - candidate ability to identify consequential flaws and explain accepted tradeoffs
  - cost and time per hire of revision-based evaluation versus artifact review

## Assumptions and limits

- This is an illustrative factored categorical POMDP (2 state factors, 2 observation modalities, 3 actions, 6 joint states and 6 joint observations), not an empirical forecast or validated selection instrument.
- The model compresses the decisions behind work into process visibility and explanation depth and does not address validity, fairness, legal constraints, or other ways of getting at process.
- All matrix entries are authored illustrative priors encoding artifact mimicry, shallow-rationale collapse, interview surfacing, and centering calcification; they are not fitted to hiring data.
- Judging the finished artifact (u0) is a disfavored legacy habit, and repeated centering without fresh interviews is explicitly modeled as eroding verification; verified judgment is not treated as infallible.
- Seeds 0–4 are checked at horizon 12 and gamma 16; seed-0 traces are one illustrative draw; worked t=0/t=1 values are generated from the committed factorized matrices in evidence.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M36/extracted.json`](../../evidence/models/M36/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M36/simulation.json`](../../evidence/models/M36/simulation.json)
- Model evidence summary: [`evidence/models/M36/summary.json`](../../evidence/models/M36/summary.json)
- Active-inference analysis: [`evidence/active_inference/M36.json`](../../evidence/active_inference/M36.json)
- Worked two-step example: [`evidence/worked_examples/M36.json`](../../evidence/worked_examples/M36.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
