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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.324365, 0.591928, 0.083707)
\qquad \text{(M19.1)}
$$

**M19.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.62, 0.24, 0.14)
\qquad \text{(M19.2)}
$$

**M19.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.2, 0.4, 2.4)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.42, 0.34, 0.24)
\qquad \text{(M19.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Testable lead” (index 1, C = +0.400); the prior is `D = (0.6200, 0.2400, 0.1400)` and the posterior after that observation is `q0 = (0.3244, 0.5919, 0.0837)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.693. Values are copied from [`evidence/worked_examples/M19.json`](../../evidence/worked_examples/M19.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Run forward simulation | (0.398, 0.436, 0.166) | (0.430, 0.370, 0.200) | -0.316 | +0.274 | -0.042 | 0.420 | 6.68e-05 | yes (max \|Δ\| = 1.54e-07) |
| u1 — Ask inverse question | (0.254, 0.385, 0.360) | (0.334, 0.348, 0.319) | +0.170 | +0.300 | +0.470 | 0.340 | 0.1970 | yes (max \|Δ\| = 2.83e-07) |
| **u2 — Run fast physical check** (selected) | (0.308, 0.190, 0.501) | (0.352, 0.249, 0.399) | +0.281 | +0.299 | +0.580 | 0.240 | 0.8029 | yes (max \|Δ\| = 2.56e-07) |

Highest policy probability at t = 0: u2 — Run fast physical check, `q(π=u2) = 0.8029`, with EU = +0.281, IG = +0.299, and neg-EFE = +0.580 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Run fast physical check (matches highest-probability action: yes). Max |Δneg-EFE| = 1.54e-07; max |Δq(π)| = 2.83e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Run fast physical check”) and observation `o0` (“Ungrounded answer”), the predicted next state is `p1 = (0.3081, 0.1904, 0.5015)`, the unnormalized update is `(0.2403, 0.0419, 0.0702)`, and the posterior is `q1 = (0.6819, 0.1189, 0.1992)`. PyMDP's committed `simulation.beliefs[1]` is `(0.6819, 0.1189, 0.1992)`, with maximum absolute error 1.40e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The research lead must infer how far an AI world model's answer is actually grounded against the physical world: whether it is an unverified guess, a checkable candidate, or a verified insight. The true grounding status is hidden because observations are noisy readouts of the answer and cannot directly distinguish a plausible artifact from a real lead.

### Epistemic value

Inverse questioning (u1) has the highest mean expected state information gain over a 21x21 belief-simplex grid (0.298 versus 0.274 for u0 and 0.278 for u2), is IG-maximal at every pure grounding state, and wins IG on 126 of 231 grid beliefs because its answer can land across all three statuses. At the prior D it is essentially tied with u2 on IG (0.303 versus 0.305), and on some mixed beliefs a fast check is slightly more diagnostic; the epistemic term therefore supports u1 near the ungrounded corner rather than being the sole reason for choosing it.

### Pragmatic value

C=(-2.2, 0.4, 2.4) prefers verified answers (o2) over testable leads (o1) over ungrounded answers (o0). Inverse questions spread an unverified guess across all three statuses (s2=0.34 from s0), fast physical checks convert a checkable candidate to a verified insight with probability 0.71, and forward simulation preserves a verified insight with probability 0.76.

### Policy reading

Design intent: choose u1 at pure s0 (p=1.000), u2 at pure s1 (p=1.000), and u0 at pure s2 (p=0.924). On the seed-0 12-step rollout all three actions are exercised (u0=6, u1=4, u2=2; max share 0.50), with switches following the noisy observations as the belief moves among grounding states; the top-versus-second policy margin is at least 0.20 at every step. Across seeds 0-4 every run uses all three actions (maximum share <=0.583) and passes the recorded criteria. None of the three tools is a foil: forward simulation is the conservative choice when the belief favors verified insight.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Run forward simulation = 6; u1 Ask inverse question = 4; u2 Run fast physical check = 2 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.921 |
| Max single-action share | 0.500 |
| Preference gain | +1.226 |
| Mean chosen expected utility (EU) | 0.544 |
| Mean chosen information gain (IG) | 0.258 |
| Mean chosen neg-EFE | 0.801 |
| Policy entropy (normalized mean) | 0.336 |
| Belief entropy, initial → final | 0.804 → 0.550 (reduction +0.254) |
| EFE recomputation max abs error | 1.71e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +1.226 > 0); EFE-consistency check met (max |Δneg-EFE| 1.71e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Normalized action entropy | 0.000 | 0.921 |
| Preference gain (raw nats) | +1.088 | +1.226 |
| Mean chosen EU (raw nats) | 1.614 | 0.544 |
| Mean chosen IG | 0.176 | 0.258 |

Per-model analysis: [`evidence/active_inference/M19.json`](../../evidence/active_inference/M19.json). Recomputed from `evidence/models/M19/extracted.json`, `evidence/models/M19/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.873–0.946 (mean 0.919); preference gain +0.843–+1.993 (mean +1.466); max action share 0.417–0.583 (mean 0.500).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 6 / 4 / 2 | 3 | 0.921 | +1.226 | 0.500 | met |
| 1 | 6 / 2 / 4 | 3 | 0.921 | +1.826 | 0.500 | met |
| 2 | 6 / 3 / 3 | 3 | 0.946 | +1.443 | 0.500 | met |
| 3 | 5 / 5 / 2 | 3 | 0.936 | +0.843 | 0.417 | met |
| 4 | 7 / 2 / 3 | 3 | 0.873 | +1.993 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Run forward simulation | u1 — Ask inverse question | u2 — Run fast physical check |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 23 (10.0%) | 100 (43.3%) | 108 (46.8%) |
| Best-IG grid points | 42 | 126 | 63 |
| Observed seed-0 action counts | 6 | 4 | 2 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.863); grid-optimal actions: u0 (Run forward simulation), u1 (Ask inverse question), u2 (Run fast physical check); observed seed-0 actions: u0 (Run forward simulation), u1 (Ask inverse question), u2 (Run fast physical check); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.242 | 0.267 | +0.025 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.803 | 0.596 | -0.207 |
| Preference range `max C - min C` (raw nats) | 4.500 | 4.600 | +0.100 |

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
- **Decision maker:** A scientific research lead using an AI world model to turn a question into a verified discovery.
- **Preference (`C`):** C=(-2.2, 0.4, 2.4) favors verified answers over testable leads over ungrounded answers: o2 (verified answer) is preferred to o1 (testable lead), which is preferred to o0 (ungrounded answer).
- **Dynamics (`B`):** B makes forward simulation preserve the current grounding state, with column s2 keeping s2 at 0.76. Inverse questioning spreads its answer across all three statuses from every starting belief (columns s0=(0.30,0.36,0.34), s1=(0.24,0.40,0.36), s2=(0.18,0.38,0.44)) and can disturb a verified insight, so it is a broad information probe as well as a candidate generator. Fast physical checks cannot ground an unverified guess on their own (column s0 keeps s0 at 0.70), convert a checkable candidate into a verified insight (column s1 has s2=0.71), and reconfirm a verified insight less strongly than simulation (column s2 has s2=0.66 with 0.22 leak to s1).
- **Prior (`D`):** D=(0.62, 0.24, 0.14) starts mostly on the unverified-guess state with a smaller share on checkable candidates and verified insights, reflecting that a world model's intuition must still be grounded before it can be trusted.
- **Key tradeoff:** Using cheap inverse questions to generate and search over candidates when grounding is uncertain versus paying for fast physical checks to turn testable candidates into verified insights, then maintaining verified insights through grounded forward simulation.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unverified guess | The world model's answer is plausible but has not been grounded or checked against the physical world. |
| 1 | Checkable candidate | The answer points to a concrete prediction or experiment that can be tested quickly. |
| 2 | Verified insight | The answer survived physical-world verification and can be trusted and searched over. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Ungrounded answer | The model output conflicts with data, cannot be checked, or looks like an artifact of absorbed noise. |
| 1 | Testable lead | The answer is coherent and points to a concrete experiment or check that has not yet been run. |
| 2 | Verified answer | An experiment or fast physical check confirms the world model's prediction. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Run forward simulation | Ask "What happens if...?" and work through a conventional forward simulation or trial. |
| 1 | Ask inverse question | Ask "What would make this happen?" to query the world model for candidate causes or solutions. |
| 2 | Run fast physical check | Test the candidate quickly in the physical world, for example through a self-driving lab. |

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

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of whether AI will develop trustworthy world-model intuition.
- The model collapses forward simulation, inverse questioning, and physical verification into three actions and represents trust in a world model with only three hidden states.
- Matrix entries are illustrative priors authored for the v2/v3 Active Inference refinement, with observation noise and transition geometry specific to this idea; they are not estimates fitted to scientific discovery data.
- All three actions are retained as genuine alternatives (none is an intentionally dominated foil); seeds 0-4 were checked for robustness and all pass, but the policy margins are consequences of the illustrative priors rather than empirical behavior.
- The model does not represent the specific domains Kominers names (preference simulation, self-driving labs, drug discovery, dark matter); it stays at the level of a generic research question.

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
