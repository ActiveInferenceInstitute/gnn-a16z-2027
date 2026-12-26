<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M17 — The physical AI revolution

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
| Code | `M17` |
| Number | 17 |
| GNN model name | Hospital Physical-AI Task Router |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Life, Reengineered |
| Title | The physical AI revolution |
| Contributors | Eva Steinman, Daisy Wolf |
| Contributor team | Bio + Health |
| Source heading | Eva Steinman & Daisy Wolf, Bio + Health: The physical AI revolution |
| Source | [source anchor](https://www.a16z.news/i/229501557/eva-steinman-and-daisy-wolf-bio-health-the-physical-ai-revolution) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | yes |

## Figure

![Model 17 (M17) — Hospital Physical-AI Task Router: six-panel evidence figure](../../manuscript/figures/models/M17.png)

**Model 17 (M17) — Hospital Physical-AI Task Router.** Six-panel evidence figure for the Big Idea “The physical AI revolution” (Eva Steinman, Daisy Wolf; Life, Reengineered), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M17/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_automation(3: human_only/partial_ai/scaled_ai) × s_task_context(4: routine_with_thin_oversight/routine_with_adequate_oversight/high_acuity_with_thin_oversight/high_acuity_with_adequate_oversight); o0–o5 = joint observations over o_staffing(3: severe_shortage/stretched_staffing/relieved_staffing) × o_delivery(2: unproven_or_pilot/verified_care_gain); u0 = Keep human-only; u1 = Pilot partial physical AI; u2 = Scale across tasks. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M17.png) · [vector PDF](../../manuscript/figures/models_pdf/M17.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M17/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M17/simulation.json`. Numbers (M17.1)–(M17.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M17

These equations instantiate the shared family definitions for **M17: Hospital Physical-AI Task Router** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_automation (Task automation posture, 3 levels)`; `s_task_context (Task acuity and oversight context, 4 levels)`; `o_staffing (Staffing pressure readout, 3 levels)`; `o_delivery (Care-value evidence, 2 levels)`; `u_0 = Keep human-only`; `u_1 = Pilot partial physical AI`; `u_2 = Scale across tasks`

**M17.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Keep human-only`, `Pilot partial physical AI`, and `Scale across tasks`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.1617, 0.1323, 0.1266, \ldots, 0.03711, 0.0175) \;[12 entries]
\qquad \text{(M17.1)}
$$

**M17.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.1978, 0.1618, 0.1432, \ldots, 0.02772, 0.02268) \;[12 entries]
\qquad \text{(M17.2)}
$$

**M17.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.3, -0.55, -0.65, 1.1, 0.55, 2.3)
\qquad \text{(M17.3)}
$$

**M17.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M17.4)}
$$

**M17.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.45, 0.33, 0.22)
\qquad \text{(M17.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “severe_shortage × verified_care_gain” (index 1, C = -0.550); the prior is `D = (0.1978, 0.1618, 0.1432, 0.1172, 0.0829, 0.0679, 0.0601, 0.0491, 0.0383, 0.0313, 0.0277, 0.0227)` and the posterior after that observation is `q0 = (0.1617, 0.1323, 0.1266, 0.1035, 0.1225, 0.0925, 0.0782, 0.0702, 0.0458, 0.0121, 0.0371, 0.0175)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.744. Values are copied from [`evidence/worked_examples/M17.json`](../../evidence/worked_examples/M17.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Keep human-only | (0.242, 0.173, 0.186, 0.136, 0.062, 0.042, 0.047, 0.034, 0.026, 0.018, 0.020, 0.014) | (0.451, 0.087, 0.238, 0.081, 0.083, 0.061) | -0.964 | +0.188 | -0.777 | 0.450 | 1.19e-08 | yes (max \|Δ\| = 1.50e-07) |
| **u1 — Pilot partial physical AI** (selected) | (0.023, 0.044, 0.019, 0.036, 0.124, 0.238, 0.099, 0.193, 0.043, 0.080, 0.035, 0.067) | (0.165, 0.109, 0.210, 0.219, 0.107, 0.191) | +0.164 | +0.214 | +0.378 | 0.330 | 0.9180 | yes (max \|Δ\| = 1.39e-07) |
| u2 — Scale across tasks | (0.124, 0.051, 0.109, 0.045, 0.095, 0.038, 0.084, 0.034, 0.160, 0.064, 0.139, 0.056) | (0.254, 0.098, 0.180, 0.129, 0.128, 0.211) | -0.057 | +0.309 | +0.252 | 0.220 | 0.0820 | yes (max \|Δ\| = 1.64e-07) |

Highest policy probability at t = 0: u1 — Pilot partial physical AI, `q(π=u1) = 0.9180`, with EU = +0.164, IG = +0.214, and neg-EFE = +0.378 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Pilot partial physical AI (matches highest-probability action: yes). Max |Δneg-EFE| = 1.50e-07; max |Δq(π)| = 1.64e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Pilot partial physical AI”) and observation `o0` (“severe_shortage × unproven_or_pilot”), the predicted next state is `p1 = (0.0229, 0.0438, 0.0185, 0.0358, 0.1236, 0.2378, 0.0992, 0.1927, 0.0433, 0.0802, 0.0355, 0.0669)`, the unnormalized update is `(0.0125, 0.0239, 0.0109, 0.0211, 0.0229, 0.0181, 0.0250, 0.0231, 0.0022, 0.0004, 0.0031, 0.0013)`, and the posterior is `q1 = (0.0758, 0.1451, 0.0664, 0.1283, 0.1394, 0.1098, 0.1517, 0.1405, 0.0135, 0.0023, 0.0190, 0.0080)`. PyMDP's committed `simulation.beliefs[1]` is `(0.0758, 0.1451, 0.0664, 0.1283, 0.1394, 0.1098, 0.1517, 0.1405, 0.0135, 0.0023, 0.0190, 0.0080)`, with maximum absolute error 2.52e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The router must infer both the portfolio automation posture (human_only, partial_ai, or scaled_ai) and the task acuity/oversight context (routine or high-acuity crossed with thin or adequate oversight) from noisy o_staffing and o_delivery readouts; vendor pilots and scheduling gains can mimic partial value or relief, and scaling strain is hidden.

### Epistemic value

Piloting partial AI and scaling produce distinct spreads across o_staffing and o_delivery and separate automation and task-context hypotheses; observation noise encourages pilot or scale probes, but information gain is weighed against pilot-purgatory risk and oversight spillover. Exact IG and EFE values are generated from the committed matrices.

### Pragmatic value

Actions that move s_automation toward partial_ai or scaled_ai while preserving adequate oversight and routine context are rewarded: C_staffing favors relieved over stretched over severe shortage and C_delivery favors verified_care_gain over unproven_or_pilot. u1 moves human_only toward partial_ai and can build oversight, u2 converts tested partial_ai to scaled_ai but risks thin-oversight/high-acuity spillback, and u0 preserves the bottleneck.

### Policy reading

The contingent policy should pilot partial physical AI when human_only and constrained context dominate, scale across tasks when partial_ai value and adequate task context are inferred, and return to piloting or human oversight when readouts show exception or supervision strain; u0 is status-quo inertia and is rarely selected. Implications break down if task-level heterogeneity or capital constraints dominate; exact traces and metrics come from generated evidence.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Keep human-only = 0; u1 Pilot partial physical AI = 7; u2 Scale across tasks = 5 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.618 |
| Max single-action share | 0.583 |
| Preference gain | +0.736 |
| Mean chosen expected utility (EU) | 0.416 |
| Mean chosen information gain (IG) | 0.244 |
| Mean chosen neg-EFE | 0.660 |
| Policy entropy (normalized mean) | 0.270 |
| Belief entropy, initial → final | 0.929 → 0.753 (reduction +0.177) |
| EFE recomputation max abs error | 3.27e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.736 > 0); EFE-consistency check met (max |Δneg-EFE| 3.27e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 2 |
| Max single-action share (behavioral criterion) | 0.583 (met) | 0.583 (met) |
| Normalized action entropy | 0.618 | 0.618 |
| Preference gain (raw nats) | +0.626 | +0.736 |
| Mean chosen EU (raw nats) | 0.631 | 0.416 |
| Mean chosen IG | 0.298 | 0.244 |

Per-model analysis: [`evidence/active_inference/M17.json`](../../evidence/active_inference/M17.json). Recomputed from `evidence/models/M17/extracted.json`, `evidence/models/M17/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.512–0.618 (mean 0.581); preference gain +0.736–+1.832 (mean +1.167); max action share 0.583–0.750 (mean 0.650).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 7 / 5 | 2 | 0.618 | +0.736 | 0.583 | met |
| 1 | 0 / 8 / 4 | 2 | 0.579 | +1.194 | 0.667 | met |
| 2 | 0 / 9 / 3 | 2 | 0.512 | +1.027 | 0.750 | met |
| 3 | 0 / 5 / 7 | 2 | 0.618 | +1.048 | 0.583 | met |
| 4 | 0 / 8 / 4 | 2 | 0.579 | +1.832 | 0.667 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Keep human-only | u1 — Pilot partial physical AI | u2 — Scale across tasks |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 183 (79.2%) | 48 (20.8%) |
| Best-IG grid points | 28 | 9 | 194 |
| Observed seed-0 action counts | 0 | 7 | 5 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.465); grid-optimal actions: u1 (Pilot partial physical AI), u2 (Scale across tasks); observed seed-0 actions: u1 (Pilot partial physical AI), u2 (Scale across tasks); unused in seed 0: u0 (Keep human-only); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 2 of 3 actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.216 | 0.160 | -0.056 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.735 | 0.591 | -0.144 |
| Preference range `max C - min C` (raw nats) | 2.900 | 4.600 | +1.700 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

General-purpose robot models and cheaper hardware are making many hands-on clinical and behind-the-scenes hospital tasks automatable for the first time; even partial automation creates real value by relieving expensive, hard-to-staff roles and giving physicians back hours for judgment and care.

### Request or prediction

Predicts that in 2027 physical AI will spread across the hands-on tasks that determine how much care a health system can deliver, and invites builders working on physical AI for healthcare, in or out of the operating room, to get in touch.

### Source excerpt

> In 2027, we expect physical AI to spread across the many hands-on tasks that quietly determine how much care a health system can deliver.

Source: [Eva Steinman & Daisy Wolf, Bio + Health: The physical AI revolution](https://www.a16z.news/i/229501557/eva-steinman-and-daisy-wolf-bio-health-the-physical-ai-revolution) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Medical knowledge is easier to access than ever, but someone still has to deliver care through many small hands-on clinical and behind-the-scenes tasks.
2. Those tasks together determine how many patients a health system and doctor can actually see, and the roles are expensive and incredibly hard to staff.
3. General-purpose robot models and cheaper hardware make many of these tasks automatable for the first time.
4. Even partial automation creates real value, gives physicians back hours for judgment and care only they can provide, and expands the supply of medicine.

### Bottleneck

The hands-on tasks are numerous and varied across clinical and behind-the-scenes settings, and the roles are expensive and hard to staff; automation must work reliably enough in practice to return physician hours and expand care supply.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** A hospital operations leader or task router deciding how to route hands-on clinical and behind-the-scenes care tasks among human-only staffing, partial physical-AI pilots, and scaling physical AI across tasks while managing task acuity and oversight capacity.
- **Preference (`C`, modality log-preferences):** C_staffing rewards relieved_staffing over stretched_staffing and severe_shortage, while C_delivery rewards verified_care_gain over unproven_or_pilot; the joint preference is additive across observation modalities and puts the largest stakes on relieving staffing bottlenecks with verified care value. Exact modality vectors: C_staffing=(-1.6, 0.05, 1.25), C_delivery=(-0.7, 1.05); the joint preference C(o) is the sum across modalities.
- **Dynamics (`B`, factor transitions):** Action-conditioned factors separate automation progress from task-context strain: keeping human-only preserves staffing inertia and thin oversight; pilot partial AI moves human-only work toward partial assistance but can stall and only slowly builds oversight; scaling converts tested partial assistance to scaled coverage but can backfire from human-only starts and degrade task context toward thin oversight and high-acuity exceptions. Exact action-conditioned factor transitions: B_automation u0 (Keep human-only): human_only->human_only 0.86, partial_ai->human_only 0.64, scaled_ai->human_only 0.48. B_automation u1 (Pilot partial physical AI): human_only->partial_ai 0.72, partial_ai->partial_ai 0.66, scaled_ai->scaled_ai 0.58. B_automation u2 (Scale across tasks): human_only->human_only 0.56, partial_ai->scaled_ai 0.74, scaled_ai->scaled_ai 0.6. B_task_context u0 (Keep human-only): routine_with_thin_oversight->routine_with_thin_oversight 0.648, routine_with_adequate_oversight->routine_with_adequate_oversight 0.54, high_acuity_with_thin_oversight->high_acuity_with_thin_oversight 0.6336, high_acuity_with_adequate_oversight->high_acuity_with_adequate_oversight 0.528. B_task_context u1 (Pilot partial physical AI): routine_with_thin_oversight->routine_with_adequate_oversight 0.4756, routine_with_adequate_oversight->routine_with_adequate_oversight 0.6232, high_acuity_with_thin_oversight->high_acuity_with_adequate_oversight 0.464, high_acuity_with_adequate_oversight->high_acuity_with_adequate_oversight 0.608. B_task_context u2 (Scale across tasks): routine_with_thin_oversight->routine_with_thin_oversight 0.5304, routine_with_adequate_oversight->routine_with_thin_oversight 0.4216, high_acuity_with_thin_oversight->high_acuity_with_thin_oversight 0.5148, high_acuity_with_adequate_oversight->high_acuity_with_thin_oversight 0.4092.
- **Prior (`D`, factor priors):** The automation prior starts mostly at human_only with smaller partial and scaled shares; the task-context prior starts more often in routine or high-acuity contexts with thin oversight, reflecting scarce hands-on staff and supervision constraints. Exact factor priors: D_automation=(0.62, 0.26, 0.12), D_task_context=(0.319, 0.261, 0.231, 0.189).
- **Habit (`E`, action prior):** The habit prior leans toward keeping tasks human-only and cautious partial pilots, underweighting scale across tasks. Exact habit vector over actions: E=(0.45, 0.33, 0.22).
- **Key tradeoff:** Relieving hard-to-staff hands-on care by piloting and scaling physical AI versus avoiding pilot purgatory and oversight/acuity backfire; partial assistance already creates value, but scaling too early from human-only or high-acuity/thin-oversight contexts strains supervision and care quality.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_automation` | Task automation posture | 3 | human_only / partial_ai / scaled_ai | Portfolio automation posture: human_only bottleneck tasks, partial_ai assistance in pilots, or scaled_ai deployment across tasks; transitions depend on the chosen routing action. |
| 1 | `s_task_context` | Task acuity and oversight context | 4 | routine_with_thin_oversight / routine_with_adequate_oversight / high_acuity_with_thin_oversight / high_acuity_with_adequate_oversight | Combined task acuity and oversight context over four levels: routine or high-acuity exceptions crossed with thin or adequate oversight capacity, capturing whether automation strain and exceptions remain manageable. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_staffing` | Staffing pressure readout | 3 | severe_shortage / stretched_staffing / relieved_staffing | Noisy operational readout of staffing pressure across severe_shortage, stretched_staffing, and relieved_staffing; vendor pilots and scheduling/billing gains can distort it. |
| 1 | `o_delivery` | Care-value evidence | 2 | unproven_or_pilot / verified_care_gain | Noisy readout of whether care-value evidence is unproven_or_pilot or a verified_care_gain, shaped by automation posture, task context, and oversight. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Physical-AI Task Router | `actor` | Hospital operations leader routing hands-on clinical and back-office tasks across adoption options. | Decision maker controlling action u and reading o_staffing and o_delivery. |
| Pilot Purgatory Threshold | `threshold` | Stalled partial-automation pilot stage where deployments neither revert cleanly nor scale to care coverage. | Encoded in B_automation under u1 and delayed partial_ai to scaled_ai conversion; reflected in o_delivery. |
| Oversight Capacity Spillover | `state_mechanism` | Scaling and fast deployment consume supervision and technical-role capacity, worsening high-acuity and thin-oversight contexts. | s_task_context levels and B_task_context transitions under u1/u2, observed through o_staffing. |
| Vendor Pilot Dashboard | `observation_signal` | Vendor or pilot metrics that can make human-only tasks look partially automated or valuable before care supply expands. | Asymmetric confusions in A_delivery and A_staffing from human_only and thin-oversight task contexts. |
| High-Acuity Human Fallback | `constraint` | High-acuity exceptions require human judgment and limit safe automation even when routine tasks scale. | high_acuity levels of s_task_context and preference stakes in C_staffing/C_delivery. |
| Care Supply Feedback Loop | `feedback` | Returned physician hours and relieved staffing feed back into expanded care supply and further adoption. | o_delivery verified_care_gain and additive C_delivery/C_staffing preferences. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Keep human-only | Keep tasks human-only, preserving staffing constraints and status-quo workflows; modeled as a status-quo inertia lever. |
| 1 | Pilot partial physical AI | Pilot partial physical AI on selected tasks; converts human-only work to partial assistance but can stall in pilot purgatory and only slowly improves oversight. |
| 2 | Scale across tasks | Scale physical AI across tasks; converts tested partial assistance into scaled coverage but can backfire from human-only starts and strain thin oversight or high-acuity exceptions. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Eva Steinman and Daisy Wolf's claim that in 2027 physical AI will spread across the hands-on clinical and behind-the-scenes tasks that determine how many patients a health system can see: capturing an ultrasound, drawing blood, helping a patient out of bed, assisting a surgeon, dispensing and verifying medications, moving supplies and lab samples, and sterilizing instruments. Because these roles are expensive and hard to staff, general-purpose robot models and cheaper hardware make even partial automation valuable by returning physician hours and expanding care supply. The factored model uses two state factors (automation posture and task acuity/oversight context), two noisy observation modalities (staffing pressure and care-value evidence), and three routing actions; it deliberately abstracts task-level heterogeneity, capital and maintenance costs, liability, regulatory approval, and multi-task scheduling.

### Modeling choices

- The decision maker is a hospital operations leader or task router because the essay frames adoption as many task-level choices across clinical and back-office work rather than one hospital-wide switch.
- Two state factors separate automation posture (human_only, partial_ai, scaled_ai) from task acuity and oversight context (four levels crossing routine/high-acuity with thin/adequate oversight), yielding 12 joint states while keeping the model renderable and traceable.
- Two observation modalities capture staffing pressure (severe, stretched, relieved) and care-value evidence (unproven/pilot vs verified gain), matching the essay's chain from hard-to-staff roles to returned physician hours and expanded supply.
- Actions keep tasks human-only, pilot partial physical AI, or scale across tasks; these encode the practical routing choices implied by general-purpose robots, cheaper hardware, and human oversight.
- Additive preferences reward relieved staffing and verified care gain, the prior starts mostly human_only with constrained task context, the habit prior biases human-only/pilots, and a twelve-step horizon approximates a pilot-to-scale review cycle.

### Parameter rationale

- A_staffing and A_delivery are authored illustrative priors, not fitted numbers: vendor pilots and scheduling gains can emit partial-value or relief signals from human_only or thin-oversight contexts, while partial and scaled automation still emit stretched or severe staffing readouts when high-acuity exceptions or thin oversight persist.
- B_automation and B_task_context map the essay's adoption path: human-only routing preserves staffing bottlenecks; partial pilots move human_only toward partial_ai with stall risk; scaling converts tested partial_ai toward scaled_ai but backfires from human_only and shifts thin or high-acuity contexts toward exceptions; all transition probabilities are hand-set illustrations.
- C_staffing=(-1.6, 0.05, 1.25) and C_delivery=(-0.7, 1.05) encode the essay's asymmetric stakes by rewarding relieved staffing and verified care gains over shortages and unproven pilots; D and E=(0.45, 0.33, 0.22) are authored priors for the human-only bottleneck and status-quo bias, never estimated parameters.
- The joint model has 12 states and 6 observations via two factors and two modalities; custom elements such as pilot purgatory, oversight spillover, and high-acuity fallback are conceptual mappings to these matrices rather than extra fitted mechanisms.

### Empirical anchors

- Task-level staffing vacancy rates, overtime, agency-labor use, and time-to-fill for the hands-on roles physical AI is meant to relieve.
- Robot-assisted task completion rates, exception and human-intervention rates, adverse-event reports, and measured clinician hours returned per week during pilots.
- Operational throughput and quality measures such as patients seen per clinician, operating-room turnaround, medication dispensing and verification errors, and instrument sterilization cycle times.
- Utilization, maintenance, and downtime logs plus oversight staffing per deployed robot to test whether scaling creates the modeled oversight spillover or decay.

### Rival explanations

- Rapid general-purpose robot capability could skip a durable partial-assistance stage, making the pilot-to-scale sequencing and human-in-the-loop oversight mechanism less important than modeled.
- Hospital adoption may be gated primarily by reimbursement, liability, and regulatory approval rather than task automation posture and oversight context, so the relevant hidden factors would be institutional.
- Staff shortages could be so acute that partial automation only fills gaps without expanding care supply, altering the preference stakes and the value mapping from partial_ai to scaled_ai.

### Policy reading

For hospital operations, the model implies conditional routing: pilot partial physical AI where human_only bottlenecks and thin oversight dominate, scale across tasks only once partial-automation value and adequate task context are credible, and return to human-in-the-loop piloting or human-only exceptions when high-acuity or supervision strain appears. It cautions against both status-quo drift and premature scaling into thin oversight. These implications break down if tasks require individual routing rather than joint posture/context factors, if capital or liability dominates clinical benefit, or if autonomous robots change the modeled transitions.

### Revision conditions

- Empirical pilots showing robot-assisted tasks do not return clinician hours or increase exceptions and supervision burden should lower partial_ai-to-scaled transitions and reshape C or D.
- Evidence that scaled multi-task deployments do not exhibit oversight spillover or task-context degradation would raise scale persistence and weaken the maintenance role assigned to piloting.
- Adoption data showing staffing constraints disappear under partial assistance, or that high-acuity tasks automate safely, would require revising A confusions and the task-context levels.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `task_automation_readiness` | `capability` | Observed readiness of general-purpose robot models and hardware for a given hands-on clinical or behind-the-scenes task. |
| `staffing_constraint_signal` | `resource` | Observed staffing cost and shortage pressure for hands-on roles that physical AI could relieve. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `physical_ai_routing_decision` | `option` | The chosen routing decision (human-only, partial physical AI, or scale across tasks) that downstream staffing and capacity models can treat as an observation. |
| `care_capacity_signal` | `outcome` | The expected effect on physician hours returned and patients seen per health system. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Physical AI spreads across hands-on clinical and behind-the-scenes tasks in 2027, even partial automation returns physician hours, and health systems can see more patients.
- **Failure signal:** Physical AI deployments fail to work reliably in hands-on tasks or do not relieve staffing constraints or expand care supply.
- **Observable metrics:**
  - number of hands-on tasks with physical AI deployed
  - physician hours returned per week
  - patients seen per health system or doctor
  - cost and staffing gap for automated roles

## Assumptions and limits

- Illustrative factored categorical POMDP for physical-AI task routing with two state factors (12 joint states), two observation modalities (6 joint observations), and three actions; not an empirical forecast or a 3x3x3 model.
- Task heterogeneity, robot capability, capital and maintenance costs, regulatory approval, and liability are collapsed or omitted; matrix entries are hand-set illustrative priors, never fitted to hospital operations or robotics data.
- Action u0 keep human-only is modeled as status-quo inertia misaligned with the stated preferences; real hospitals may retain human-only tasks for safety or acuity reasons outside the model.
- Custom elements are conceptual mappings to the factored matrices rather than additional numeric parameters; EU, IG, and EFE behavior and trace metrics depend on these priors and are reported only from generated evidence.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M17/extracted.json`](../../evidence/models/M17/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M17/simulation.json`](../../evidence/models/M17/simulation.json)
- Model evidence summary: [`evidence/models/M17/summary.json`](../../evidence/models/M17/summary.json)
- Active-inference analysis: [`evidence/active_inference/M17.json`](../../evidence/active_inference/M17.json)
- Worked two-step example: [`evidence/worked_examples/M17.json`](../../evidence/worked_examples/M17.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
