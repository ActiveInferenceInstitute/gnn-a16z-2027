<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M36 — The hiring signal is in the edit history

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

**Model 36 (M36) — Revision-History Talent Signal.** Six-panel evidence figure for the Big Idea “The hiring signal is in the edit history” (Charlie Keinath; The New Founder Class), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M36/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Polished output, opaque process; s1 = Revision behavior observed; s2 = Verified intervention judgment; o0 = Finished product only; o1 = Revision moves and rationale; o2 = Intervention judgment confirmed; u0 = Judge the finished artifact; u1 = Run a revision interview; u2 = Center revision history in hiring. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M36.png) · [vector PDF](../../manuscript/figures/models_pdf/M36.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M36/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M36/simulation.json`. Numbers (M36.1)–(M36.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M36

These equations instantiate the shared family definitions for **M36: Revision-History Talent Signal** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Polished output, opaque process`; `s_1 = Revision behavior observed`; `s_2 = Verified intervention judgment`; `o_0 = Finished product only`; `o_1 = Revision moves and rationale`; `o_2 = Intervention judgment confirmed`; `u_0 = Judge the finished artifact`; `u_1 = Run a revision interview`; `u_2 = Center revision history in hiring`

**M36.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Judge the finished artifact`, `Run a revision interview`, and `Center revision history in hiring`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.878788, 0.117845, 0.003367)
\qquad \text{(M36.1)}
$$

**M36.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.72, 0.2, 0.08)
\qquad \text{(M36.2)}
$$

**M36.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.6, 0.5, 2.9)
\qquad \text{(M36.3)}
$$

**M36.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M36.4)}
$$

**M36.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.58, 0.3, 0.12)
\qquad \text{(M36.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Finished product only” (index 0, C = -2.600); the prior is `D = (0.7200, 0.2000, 0.0800)` and the posterior after that observation is `q0 = (0.8788, 0.1178, 0.0034)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.603. Values are copied from [`evidence/worked_examples/M36.json`](../../evidence/worked_examples/M36.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Judge the finished artifact | (0.763, 0.158, 0.079) | (0.488, 0.361, 0.151) | -0.652 | +0.142 | -0.510 | 0.580 | 2.39e-07 | yes (max \|Δ\| = 3.04e-07) |
| **u1 — Run a revision interview** (selected) | (0.203, 0.601, 0.196) | (0.290, 0.441, 0.269) | +0.247 | +0.234 | +0.481 | 0.300 | 0.9580 | yes (max \|Δ\| = 1.90e-07) |
| u2 — Center revision history in hiring | (0.462, 0.307, 0.231) | (0.359, 0.363, 0.279) | +0.058 | +0.285 | +0.343 | 0.120 | 0.0420 | yes (max \|Δ\| = 2.98e-07) |

Highest policy probability at t = 0: u1 — Run a revision interview, `q(π=u1) = 0.9580`, with EU = +0.247, IG = +0.234, and neg-EFE = +0.481 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Run a revision interview (matches highest-probability action: yes). Max |Δneg-EFE| = 3.04e-07; max |Δq(π)| = 7.24e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Run a revision interview”) and observation `o0` (“Finished product only”), the predicted next state is `p1 = (0.2031, 0.6005, 0.1964)`, the unnormalized update is `(0.1178, 0.1682, 0.0039)`, and the posterior is `q1 = (0.4064, 0.5801, 0.0135)`. PyMDP's committed `simulation.beliefs[1]` is `(0.4064, 0.5801, 0.0135)`, with maximum absolute error 7.69e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

A recruiter or hiring manager cannot directly observe whether a candidate's polished artifact conceals an opaque process (s0), whether revision behavior has actually been surfaced under a flawed-answer exercise (s1), or whether intervention judgment is verified (s2). Polished artifacts can mimic fluent rationale (o1 0.34 from s0), shallow rationale can collapse observed revision behavior to finished product (o0 0.28 from s1), and verified judgment reads sharply as confirmed judgment (o2 0.86 from s2) with some visible process (o1 0.12) and rare artifact-only misreading (o0 0.02), so process evidence must be inferred before choosing an evaluation action.

### Epistemic value

The revision interview (u1) and centering revision history (u2) spread predicted states across the process readouts. Over the 231-point grid at gamma 16, policy argmax splits u0 0, u1 125, u2 106; mean IG is 0.214 for u0, 0.299 for u1, 0.315 for u2; IG-maximal counts are u0 0, u1 67, u2 164. At the prior D the policy posterior is (0.000, 0.840, 0.160).

### Pragmatic value

C=(-2.6, 0.5, 2.9) prefers confirmed intervention judgment (o2) over revision moves and rationale (o1) and penalizes the finished product alone (o0). The revision interview shifts evaluation from opaque output into observed revision behavior (0.62 to s1 from s0), centering revision history converts observed behavior into verified intervention judgment (0.76 to s2 from s1), and continuing interviews sustains verification; judging the finished artifact keeps or regresses to opaque process.

### Policy reading

Design intent: run a revision interview (u1) under early uncertainty or when verification needs renewal, center revision history in hiring (u2) once observed revision behavior is inferred, and keep finished-artifact judging (u0) as a disfavored legacy habit (never policy-argmax on the 231-point grid; policy argmax: u1 125, u2 106, u0 0). On seed 0 the realized action sequence is [1,2,1,1,1,2,2,1,1,2,2,2], counts u0=0, u1=6, u2=6 (max share 0.500, preference gain +1.069, mean chosen IG 0.323, observation trace 002220122101); switches follow noisy artifact/revision readouts rather than fixed cycling.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Judge the finished artifact = 0; u1 Run a revision interview = 6; u2 Center revision history in hiring = 6 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.631 |
| Max single-action share | 0.500 |
| Preference gain | +1.069 |
| Mean chosen expected utility (EU) | 1.004 |
| Mean chosen information gain (IG) | 0.323 |
| Mean chosen neg-EFE | 1.327 |
| Policy entropy (normalized mean) | 0.056 |
| Belief entropy, initial → final | 0.350 → 0.914 (reduction -0.564) |
| EFE recomputation max abs error | 3.17e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +1.069 > 0); EFE-consistency check met (max |Δneg-EFE| 3.17e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.500 (met) |
| Normalized action entropy | 0.000 | 0.631 |
| Preference gain (raw nats) | +1.130 | +1.069 |
| Mean chosen EU (raw nats) | 1.211 | 1.004 |
| Mean chosen IG | 0.285 | 0.323 |

Per-model analysis: [`evidence/active_inference/M36.json`](../../evidence/active_inference/M36.json). Recomputed from `evidence/models/M36/extracted.json`, `evidence/models/M36/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.579–0.631 (mean 0.616); preference gain +1.069–+2.503 (mean +1.826); max action share 0.500–0.667 (mean 0.567).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 6 / 6 | 2 | 0.631 | +1.069 | 0.500 | met |
| 1 | 0 / 7 / 5 | 2 | 0.618 | +2.244 | 0.583 | met |
| 2 | 0 / 8 / 4 | 2 | 0.579 | +1.469 | 0.667 | met |
| 3 | 0 / 6 / 6 | 2 | 0.631 | +1.844 | 0.500 | met |
| 4 | 0 / 7 / 5 | 2 | 0.618 | +2.503 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Judge the finished artifact | u1 — Run a revision interview | u2 — Center revision history in hiring |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 125 (54.1%) | 106 (45.9%) |
| Best-IG grid points | 0 | 67 | 164 |
| Observed seed-0 action counts | 0 | 6 | 6 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.628); grid-optimal actions: u1 (Run a revision interview), u2 (Center revision history in hiring); observed seed-0 actions: u1 (Run a revision interview), u2 (Center revision history in hiring); unused in seed 0: u0 (Judge the finished artifact); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.243 | 0.194 | -0.049 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.734 | 0.655 | -0.078 |
| Preference range `max C - min C` (raw nats) | 4.650 | 5.500 | +0.850 |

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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A recruiter or hiring manager choosing how to evaluate a candidate: score the finished artifact, run a revision-based interview, or make the candidate's revision history central to the hiring decision.
- **Preference (`C`):** C=(-2.6, 0.5, 2.9) ranks confirmed intervention judgment (o2) above revision moves and rationale (o1) and heavily penalizes the finished product alone (o0): o0 < o1 < o2. Revision behavior is worth something on its own, but verified intervention judgment is the essay's core hiring signal.
- **Dynamics (`B`):** B encodes a surface-verify-refresh evaluation path. Judging only the finished artifact (u0) keeps opaque process in s0 (0.80), regresses observed revisions to artifact-only (0.50 to s0, 0.36 s1, 0.14 s2 from s1), and erodes verified judgment (0.34 s0, 0.44 s1, 0.22 s2 from s2). A revision interview (u1) surfaces revisions from s0 (0.62 to s1, 0.16 s2, 0.22 s0), keeps mass across observed revisions and verified judgment from s1 (0.46 s1, 0.46 s2, 0.08 s0), and refreshes verification from s2 (0.44 s1, 0.46 s2, 0.10 s0). Centering revision history (u2) stalls less from opaque process (0.52 s0, 0.32 s1, 0.16 s2), converts observed revisions into verified judgment from s1 (0.76 to s2, 0.20 s1, 0.04 s0), and repeated centering without a fresh interview calcifies/erodes from s2 (0.56 to s1, 0.32 s2, 0.12 s0).
- **Prior (`D`):** D=(0.72, 0.20, 0.08) starts mostly on the opaque-process state with meaningful uncertainty, reflecting the essay's starting point that candidates present finished products that look the same on paper.
- **Key tradeoff:** Finished artifacts are fast to compare and habitual (E[u0]=0.58) but conceal process and are never policy-argmax on the 231-point grid; the revision interview is the highest-information move that surfaces what a candidate investigates, keeps, and changes, while centering revision history converts observed revisions into verified intervention judgment. Repeated centering without fresh revision interviews calcifies back to observed behavior. Judging the finished artifact (u0) is a deliberate disfavored legacy habit: it is never policy-argmax on the grid (u1 125, u2 106, u0 0).
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Polished output, opaque process | The candidate has produced a finished memo or prototype whose process is unobserved, so a strong and a weak candidate look identical on paper. |
| 1 | Revision behavior observed | The candidate's decisions under revision—what they investigate, keep, change, and the tradeoff they accept—are being surfaced and explained, though shallow rationale can collapse back into finished-product reading. |
| 2 | Verified intervention judgment | Revision evidence shows the candidate knows where to intervene and what questions to interrogate, making process and edit history a central hiring signal. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Finished product only | A polished strategy memo or working prototype with no window into the decisions behind it; shallow rationale can collapse observed revisions back to a finished-product readout (A[o0\|s1]=0.28), though verified judgment rarely reads this way (A[o0\|s2]=0.02). |
| 1 | Revision moves and rationale | The candidate investigates, keeps, changes, or defends parts of a flawed AI-generated answer and explains the tradeoff accepted and the evidence that would change their mind; polished artifacts can imitate this fluency (A[o1\|s0]=0.34). |
| 2 | Intervention judgment confirmed | The candidate's revision history reliably reveals where to intervene and what to interrogate, distinguishing strong from weak process; process rationale remains visible (A[o1\|s2]=0.28). |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Judge the finished artifact | Evaluate the candidate on the polished memo or prototype alone, as it appears on paper; the legacy artifact-only habit that conceals process and regresses observed revisions or verified judgment back toward opacity. |
| 1 | Run a revision interview | Give the candidate a plausible AI-generated answer with a consequential flaw, watch what they investigate, keep, and change, and ask them to explain the accepted tradeoff and the evidence that would make them reconsider. |
| 2 | Center revision history in hiring | Examine the candidate's edit and revision history directly and weight process evidence in advancing or hiring decisions; converts observed revision behavior into verified intervention judgment, but repeated centering without a fresh interview calcifies. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Charlie Keinath's argument that when AI lets strong and weak candidates submit similarly polished strategy memos or working prototypes, finished work stops telling enough and the decisions along the way become more revealing. The essay points to earlier technology shifts such as open source and crypto that expanded how talent is identified and tested, and proposes interviews built around revision: give a candidate a plausible AI-generated answer with a consequential flaw, watch what they investigate, keep, and change, and ask them to explain the tradeoff they accepted and the evidence that would make them reconsider. It also mentions that producing an answer is getting cheaper while knowing where to intervene and what questions to interrogate is becoming more valuable, and expects frontier technology companies to make process and revision history more central in hiring. The model compresses this into a recruiter or hiring manager choosing among judging the finished artifact, running a revision interview, and centering revision history in hiring over opaque-process, revision-observed, and verified-intervention-judgment states; it abstracts away candidate fairness and legal constraints, interview validity, other process signals, and role-specific skill requirements.

### Modeling choices

- The decision maker is a recruiter or hiring manager because the essay addresses how companies identify and test talent when finished work is cheap to produce.
- The three hidden states track what evaluation has revealed about process (polished output with opaque process, revision behavior observed, verified intervention judgment) because the essay's distinction is between finished-product polish and revealed decision process.
- The three observations separate finished-product-only readouts, revision moves and rationale, and confirmed intervention judgment; polished artifacts can mimic rationale and verified judgment can still be misread as artifact-only.
- The three actions—judge the finished artifact, run a revision interview with a flawed AI-generated answer, and center revision history in hiring—mirror the legacy artifact screen and the essay's proposed revision-based evaluation and hiring emphasis.
- C strongly penalizes finished-product-only evaluation and rewards confirmed intervention judgment; D starts mostly opaque to reflect today's artifact-screening baseline; E tilts toward judging finished artifacts as the cheap habit; horizon 12 covers surface, verify, and refresh cycles.

### Parameter rationale

- The A entries are authored illustrative priors: opaque polished output reads as finished product at 0.58 but can mimic revision rationale at 0.34, observed revision behavior reads as rationale at 0.58 with shallow-rationale collapse at 0.28, and verified judgment reads sharply as confirmed judgment at 0.86 with rare artifact-only misreading at 0.02. They encode the essay's warning that polished outputs can fake process signals and are not fitted psychometric parameters.
- The B entries are authored illustrative priors: artifact judging keeps opacity (0.80 s0) and regresses revisions or verification, the revision interview surfaces revisions from s0 (0.62 to s1) and refreshes verification from s2 (0.46 s2, 0.44 s1), and centering revision history can surface some process even without a live interview (0.52 s0, 0.32 s1, 0.16 s2) but converts observed revisions strongly to verified judgment (0.76 to s2 from s1) and calcifies under repetition from s2 (0.56 to s1). These are authored mechanism priors, not estimated transition rates.
- C=(-2.6, 0.5, 2.9), D=(0.72, 0.20, 0.08), and E=(0.58, 0.30, 0.12) are authored priors representing the high cost of artifact-only hiring, the mostly opaque starting evaluation, and the habit of judging finished work; they are illustrative, not fitted selection weights.
- The horizon of 12 and gamma of 16 are simulation conventions for the POMDP interface; the model is not a validated selection instrument and does not estimate predictive validity.

### Empirical anchors

- Predictive validity of revision-history or revision-exercise scores versus finished-artifact scores for later job performance, measured from hiring outcomes and performance reviews.
- Rate at which reviewers distinguish strong from weak candidates who submit identical or near-identical finished AI-assisted work, using blind scoring of artifact versus revision transcript.
- Candidate behaviors in a flawed-answer revision exercise—what they investigate, keep, change, and the tradeoff they explain—coded against later supervisor assessments of intervention judgment.
- Adoption of revision exercises or edit-history review in frontier-company hiring processes, and cost or time per hire compared with artifact-only review.

### Rival explanations

- A credential-and-artifact account says polished work plus references and pedigree still predict performance and that revision exercises add cost and noise; the model treats artifact-only judgment as a disfavored habit and cannot establish incremental validity without outcome data.
- A candidate-preparation account says savvy candidates can learn to perform well in revision interviews without having durable intervention judgment; the model's s2 state treats displayed revision behavior as verified judgment and does not represent strategic impression management.
- A fairness-and-access account says edit-history and process data favor candidates with more visible digital traces or time to polish; the model abstracts away equity, privacy, and legal constraints in using revision history for hiring.

### Policy reading

The model's contingent policy implies that evaluators should run a revision interview under early uncertainty or when verification needs renewal, center revision history in decisions once revision behavior is observed, and stop treating the finished artifact alone as the main signal. For hiring institutions, it supports designing flawed-answer revision exercises and examining edit processes rather than relying only on polished outputs. These implications depend on the authored link between observed revision behavior and on-the-job judgment; they break down if revision exercises are coachable, unfair, or poorly predictive, or if artifact-only review plus work samples already captures the relevant ability.

### Revision conditions

- If validation studies show finished-artifact scores predict performance as well as or better than revision-history scores, the C weighting and the verified-judgment state should be reconsidered.
- If candidates can readily game revision interviews or if inter-rater reliability is low, the sharp A readout for verified judgment and the strong s1-to-s2 conversion should be weakened.
- If legal or fairness analysis rules out edit-history data for employment decisions, the model's policy implication should shift toward structured work-sample tests rather than process-history screening.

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

- This is a coarse 3x3x3 categorical POMDP formalizing the decision structure of the essay; it is not an empirical forecast or a validated selection instrument.
- The model compresses several ways of getting at the process behind products into three actions and three latent states and treats process quality as a single latent dimension; it does not address validity, fairness, or legal constraints of using revision history in employment decisions.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative mechanism; they are not estimates fitted to hiring or performance-prediction data. Artifact-fluency false positives (A[o1|s0]=0.34), shallow-rationale collapse (A[o0|s1]=0.28), and sharp confirmed-judgment readout (A[o2|s2]=0.86) are simplifying illustrative choices, not empirical accuracy claims.
- Judging the finished artifact (u0) is a deliberately disfavored legacy habit and is never policy-argmax on the 231-point grid; the revision readout from observed revision behavior (0.58) is a simplifying modeling choice, not an empirical claim about interview validity.
- Seeds 0-4 are checked at horizon 12 and gamma 16; the seed-0 trace is one seeded draw, not a unique optimum; t=0/t=1 worked values are generated under evidence/worked_examples/M36.json.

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
