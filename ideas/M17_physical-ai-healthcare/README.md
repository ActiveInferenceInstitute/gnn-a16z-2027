<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M17 — The physical AI revolution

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

**Model 17 (M17) — Hospital Physical-AI Task Router.** Six-panel evidence figure for the Big Idea “The physical AI revolution” (Eva Steinman, Daisy Wolf; Life, Reengineered), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M17/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Human-only bottleneck; s1 = Partial physical-AI assistance; s2 = Scaled physical-AI task coverage; o0 = Staffing constraint; o1 = Partial automation value; o2 = Expanded care supply; u0 = Keep human-only; u1 = Deploy partial physical AI; u2 = Scale across tasks. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M17.png) · [vector PDF](../../manuscript/figures/models_pdf/M17.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M17/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M17/simulation.json`. Numbers (M17.1)–(M17.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M17

These equations instantiate the shared family definitions for **M17: Hospital Physical-AI Task Router** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Human-only bottleneck`; `s_1 = Partial physical-AI assistance`; `s_2 = Scaled physical-AI task coverage`; `o_0 = Staffing constraint`; `o_1 = Partial automation value`; `o_2 = Expanded care supply`; `u_0 = Keep human-only`; `u_1 = Deploy partial physical AI`; `u_2 = Scale across tasks`

**M17.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Keep human-only`, `Deploy partial physical AI`, and `Scale across tasks`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.465275, 0.462292, 0.0724329)
\qquad \text{(M17.1)}
$$

**M17.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.52, 0.31, 0.17)
\qquad \text{(M17.2)}
$$

**M17.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-1.8, 0.6, 2)
\qquad \text{(M17.3)}
$$

**M17.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M17.4)}
$$

**M17.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.52, 0.33, 0.15)
\qquad \text{(M17.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Partial automation value” (index 1, C = +0.600); the prior is `D = (0.5200, 0.3100, 0.1700)` and the posterior after that observation is `q0 = (0.4653, 0.4623, 0.0724)` (`simulation.beliefs[0]`). Prior-predictive expected preference = 0.170. Values are copied from [`evidence/worked_examples/M17.json`](../../evidence/worked_examples/M17.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Keep human-only | (0.729, 0.196, 0.075) | (0.377, 0.458, 0.165) | -0.073 | +0.095 | +0.022 | 0.520 | 4.22e-06 | yes (max \|Δ\| = 3.78e-08) |
| u1 — Deploy partial physical AI | (0.126, 0.645, 0.228) | (0.193, 0.550, 0.257) | +0.498 | +0.174 | +0.671 | 0.330 | 0.0873 | yes (max \|Δ\| = 1.05e-08) |
| **u2 — Scale across tasks** (selected) | (0.293, 0.244, 0.463) | (0.216, 0.387, 0.398) | +0.638 | +0.229 | +0.867 | 0.150 | 0.9127 | yes (max \|Δ\| = 4.22e-08) |

Highest policy probability at t = 0: u2 — Scale across tasks, `q(π=u2) = 0.9127`, with EU = +0.638, IG = +0.229, and neg-EFE = +0.867 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Scale across tasks (matches highest-probability action: yes). Max |Δneg-EFE| = 3.78e-08; max |Δq(π)| = 4.22e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Scale across tasks”) and observation `o0` (“Staffing constraint”), the predicted next state is `p1 = (0.2935, 0.2439, 0.4626)`, the unnormalized update is `(0.1350, 0.0439, 0.0370)`, and the posterior is `q1 = (0.6252, 0.2033, 0.1714)`. PyMDP's committed `simulation.beliefs[1]` is `(0.6252, 0.2033, 0.1714)`, with maximum absolute error 2.54e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

Hospital operations must infer whether a task is truly a human-only bottleneck, a working partial physical-AI assistance arrangement, or scaled physical-AI coverage. Staffing signals persist across states, vendor pilots can report partial value from a task that is still effectively human-only, and scheduling or billing gains can mimic expanded supply, so task readiness is never directly observed.

### Epistemic value

Deploying partial physical AI (u1) and scaling (u2) spread predicted observations differently across bottleneck, partial-value, and expanded-supply readouts; piloting reduces uncertainty about whether value is real, while scaling tests whether partial assistance converts into system coverage. The epistemic term rewards actions whose outcomes separate automation postures, weighed against the pragmatic risk of pilot stall and premature scale-up; exact IG values are generated from the committed matrices.

### Pragmatic value

C = (-1.8, 0.6, 2.0) rewards expanded care supply most, partial automation value next, and staffing constraints least. u1 moves a human-only bottleneck toward partial assistance (s0 to s1 0.70) and sustains scaled coverage with human-in-loop work (s2 0.72), u2 converts tested partial assistance into coverage (s1 to s2 0.76), and u0 preserves the bottleneck (s0 to s0 0.88); premature u2 from s0 can fall back to s0 (0.54).

### Policy reading

Design intent: pilot partial physical AI (u1) when belief favors human-only bottleneck s0, scale across tasks (u2) when partial automation value s1 is evident, and return to u1 to sustain scaled coverage s2 with human oversight; keeping tasks human-only (u0) is a status-quo inertia action misaligned with the stated preference ordering. Noisy observations move belief among s0/s1/s2 and switch between u1 and u2; exact rollout traces and threshold metrics are generated by the evidence pipeline from the committed matrices.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Keep human-only = 0; u1 Deploy partial physical AI = 7; u2 Scale across tasks = 5 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.618 |
| Max single-action share | 0.583 |
| Preference gain | +0.097 |
| Mean chosen expected utility (EU) | 0.811 |
| Mean chosen information gain (IG) | 0.207 |
| Mean chosen neg-EFE | 1.017 |
| Policy entropy (normalized mean) | 0.238 |
| Belief entropy, initial → final | 0.822 → 0.693 (reduction +0.129) |
| EFE recomputation max abs error | 2.07e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.097 > 0); EFE-consistency check met (max |Δneg-EFE| 2.07e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +0.626 | +0.097 |
| Mean chosen EU (raw nats) | 0.631 | 0.811 |
| Mean chosen IG | 0.298 | 0.207 |

Per-model analysis: [`evidence/active_inference/M17.json`](../../evidence/active_inference/M17.json). Recomputed from `evidence/models/M17/extracted.json`, `evidence/models/M17/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.512–0.631 (mean 0.602); preference gain +0.097–+1.247 (mean +0.723); max action share 0.500–0.750 (mean 0.583).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 7 / 5 | 2 | 0.618 | +0.097 | 0.583 | met |
| 1 | 0 / 9 / 3 | 2 | 0.512 | +1.163 | 0.750 | met |
| 2 | 0 / 6 / 6 | 2 | 0.631 | +0.297 | 0.500 | met |
| 3 | 0 / 6 / 6 | 2 | 0.631 | +0.813 | 0.500 | met |
| 4 | 0 / 7 / 5 | 2 | 0.618 | +1.247 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Keep human-only | u1 — Deploy partial physical AI | u2 — Scale across tasks |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 140 (60.6%) | 91 (39.4%) |
| Best-IG grid points | 0 | 38 | 193 |
| Observed seed-0 action counts | 0 | 7 | 5 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.610); grid-optimal actions: u1 (Deploy partial physical AI), u2 (Scale across tasks); observed seed-0 actions: u1 (Deploy partial physical AI), u2 (Scale across tasks); unused in seed 0: u0 (Keep human-only); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.216 | 0.025 | -0.190 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.735 | 0.687 | -0.048 |
| Preference range `max C - min C` (raw nats) | 2.900 | 3.800 | +0.900 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Recorded criteria were not met under 1 of 7 seed-0 one-factor perturbations:

- `b_mix_uniform_0.2`: lost `preference_gain` (action counts `0 / 6 / 6`, distinct actions 2, max share 0.500, preference gain -0.020).

The other 6 perturbation(s) preserved the recorded criteria. This is a selected one-factor fragility screen, not a global sensitivity analysis or posterior predictive check; see [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A hospital operations leader or task router deciding how to route a hands-on clinical or behind-the-scenes care task among human-only staffing, partial physical AI, or scaling physical AI across tasks.
- **Preference (`C`):** C = (-1.8, 0.6, 2.0) favors expanded care supply: o2 (expanded care supply) is most preferred, o1 (partial automation value) next, and o0 (staffing constraint) least preferred; magnitudes reflect the stakes of relieving staffing caps and returning physician hours versus over-reading partial pilots.
- **Dynamics (`B`):** B encodes three distinct mechanisms. u0 keep human-only preserves staffing inertia (s0 to s0 0.88; s1 reverts to s0 0.62; s2 decays to s0/s1 0.46/0.40). u1 deploy partial physical AI moves s0 to s1 0.70 with 0.16 pilot-purgatory stall, sustains s1 0.66 with 0.24 scale spillover, and sustains s2 0.72 with human-in-loop oversight. u2 scale across tasks backfires from s0 (s0 0.54, s1 0.28, s2 0.18), converts s1 strongly to s2 0.76, and strains s2 with oversight spillover (s2 0.38, s1 0.42, s0 0.20).
- **Prior (`D`):** D = (0.52, 0.31, 0.17) starts mostly in the human-only bottleneck, with substantial partial-pilot weight and smaller scaled weight, reflecting scarce hands-on staff alongside a few physical-AI pilots.
- **Key tradeoff:** Relieving expensive, hard-to-staff hands-on tasks quickly by piloting partial physical AI and scaling once tested, versus avoiding premature scale-up and oversight backfire; keeping tasks human-only preserves staffing constraints, while partial deployment must be paired with scaling and maintenance to sustain coverage.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Human-only bottleneck | Hands-on task is performed entirely by scarce, expensive staff; staffing constraints cap how many patients the system and physicians can see, even when temporary staffing or scheduling gains mask the bottleneck. |
| 1 | Partial physical-AI assistance | General-purpose robot models and cheaper hardware automate part of a clinical or behind-the-scenes task alongside staff, returning some physician hours while leaving supervision and residual staffing constraints. |
| 2 | Scaled physical-AI task coverage | Physical AI spreads across many hands-on tasks with human-in-the-loop oversight, expanding care supply, though scaling introduces technician and oversight capacity limits. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Staffing constraint | Staffing shortage, hard-to-fill roles, or supervision burden; persists noisily under partial or scaled automation because licensed staff and new technical roles remain scarce. |
| 1 | Partial automation value | Vendor pilot dashboards and partial task completion suggest value; can be overstated when a task is still effectively human-only or a pilot stalls before scaling. |
| 2 | Expanded care supply | Higher patient throughput or expanded care supply; can be mimicked by scheduling or billing gains before hands-on automation is truly scaled. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Keep human-only | Keep the hands-on task human-only, preserving staffing constraints and status-quo workflows; modeled as a status-quo inertia action misaligned with the preference ordering. |
| 1 | Deploy partial physical AI | Pilot and run partial physical AI on the task; converts a human-only bottleneck into assisted work but can stall in pilot purgatory or narrow a scaled stack. |
| 2 | Scale across tasks | Scale physical AI across clinical and behind-the-scenes tasks; converts tested partial assistance into coverage but risks oversight backfire or premature use from human-only bottlenecks. |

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

- Coarse 3x3x3 illustrative POMDP of physical-AI task routing, not a forecast of hospital robotics adoption or a test of the thesis; all probabilities and preferences are hand-set illustrative priors.
- Hands-on clinical and behind-the-scenes tasks, robot capability, hardware cost, staffing constraints, and oversight capacity collapse into three states and three actions; the essay's builder call is not represented as another agent.
- Action u0 (keep human-only) is modeled as a status-quo inertia foil misaligned with the stated preference ordering; it preserves staffing constraints and is not a recommended routing choice in this model, though real hospitals may retain human-only tasks for safety or acuity reasons outside the model.
- Observation confusions (persistent staffing signals, vendor-pilot partial value, scheduling or billing supply gains) and transition numbers were authored for the v4 situation-specific redesign; EU, IG, and EFE behavior depends on these priors and is reported only from generated evidence, not asserted as empirical findings.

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
