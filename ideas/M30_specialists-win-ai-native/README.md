<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M30 — Why specialists will win in AI-native startups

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
| Code | `M30` |
| Number | 30 |
| GNN model name | Spiky-Specialist Team Assembly |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | The New Founder Class |
| Title | Why specialists will win in AI-native startups |
| Contributors | Tom Hammer |
| Contributor team | Speedrun |
| Source heading | Why specialists will win in AI-native startups |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--12) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | yes |

## Figure

![Model 30 (M30) — Spiky-Specialist Team Assembly: six-panel evidence figure](../../manuscript/figures/models/M30.png)

**Model 30 (M30) — Spiky-Specialist Team Assembly.** Six-panel evidence figure for the Big Idea “Why specialists will win in AI-native startups” (Tom Hammer; The New Founder Class), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M30/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Consensus generalist team; s1 = Spiky specialist hired; s2 = AI-leveraged specialist team; o0 = Consensus output; o1 = Specialist edge visible; o2 = Specialist-as-generalist outperformance; u0 = Hire a consensus generalist; u1 = Hire a spiky specialist; u2 = Equip the specialist with AI leverage. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M30.png) · [vector PDF](../../manuscript/figures/models_pdf/M30.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M30/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M30/simulation.json`. Numbers (M30.1)–(M30.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M30

These equations instantiate the shared family definitions for **M30: Spiky-Specialist Team Assembly** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Consensus generalist team`; `s_1 = Spiky specialist hired`; `s_2 = AI-leveraged specialist team`; `o_0 = Consensus output`; `o_1 = Specialist edge visible`; `o_2 = Specialist-as-generalist outperformance`; `u_0 = Hire a consensus generalist`; `u_1 = Hire a spiky specialist`; `u_2 = Equip the specialist with AI leverage`

**M30.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Hire a consensus generalist`, `Hire a spiky specialist`, and `Equip the specialist with AI leverage`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.852941, 0.126697, 0.020362)
\qquad \text{(M30.1)}
$$

**M30.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.58, 0.24, 0.18)
\qquad \text{(M30.2)}
$$

**M30.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.4, 0.3, 2.6)
\qquad \text{(M30.3)}
$$

**M30.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M30.4)}
$$

**M30.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.42, 0.34, 0.24)
\qquad \text{(M30.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Consensus output” (index 0, C = -2.400); the prior is `D = (0.5800, 0.2400, 0.1800)` and the posterior after that observation is `q0 = (0.8529, 0.1267, 0.0204)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.682. Values are copied from [`evidence/worked_examples/M30.json`](../../evidence/worked_examples/M30.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Hire a consensus generalist | (0.773, 0.162, 0.065) | (0.653, 0.231, 0.116) | -1.194 | +0.152 | -1.043 | 0.420 | 4.03e-08 | yes (max \|Δ\| = 2.19e-07) |
| **u1 — Hire a spiky specialist** (selected) | (0.233, 0.604, 0.163) | (0.360, 0.418, 0.222) | -0.163 | +0.198 | +0.035 | 0.340 | 0.9985 | yes (max \|Δ\| = 1.46e-07) |
| u2 — Equip the specialist with AI leverage | (0.566, 0.231, 0.203) | (0.518, 0.273, 0.209) | -0.619 | +0.267 | -0.352 | 0.240 | 0.0015 | yes (max \|Δ\| = 2.04e-07) |

Highest policy probability at t = 0: u1 — Hire a spiky specialist, `q(π=u1) = 0.9985`, with EU = -0.163, IG = +0.198, and neg-EFE = +0.035 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Hire a spiky specialist (matches highest-probability action: yes). Max |Δneg-EFE| = 2.19e-07; max |Δq(π)| = 2.42e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Hire a spiky specialist”) and observation `o0` (“Consensus output”), the predicted next state is `p1 = (0.2328, 0.6038, 0.1635)`, the unnormalized update is `(0.1816, 0.1691, 0.0098)`, and the posterior is `q1 = (0.5037, 0.4690, 0.0272)`. PyMDP's committed `simulation.beliefs[1]` is `(0.5037, 0.4690, 0.0272)`, with maximum absolute error 2.11e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The startup founder cannot directly observe whether the team is a consensus generalist group, a spiky specialist hire, or an AI-leveraged specialist team. Consensus-sounding output can come from a spiky hire where its weaknesses show, a visible spike can appear in a leveraged team, and broad outperformance is a noisy readout of whether AI coverage actually worked.

### Epistemic value

Over 231 grid beliefs, equipping the specialist with AI leverage (u2) maximizes IG at 223 of them (mean IG 0.273, versus 0.231 for spiky hiring and 0.203 for consensus hiring), because AI deployment reveals whether weaknesses are covered across surrounding work or the team remains a spiky hire alone. Spiky hiring (u1) maximizes IG only in a narrow 7/231 mixed-belief pocket, and consensus hiring (u0) on 1/231; in the seed-0 t=0 consensus posterior (q=(0.853, 0.127, 0.020)), AI leverage has higher IG (0.267 vs 0.198 for spiky hiring and 0.152 for consensus hiring) but spiky hiring dominates neg-EFE pragmatically.

### Pragmatic value

C = (-2.4, 0.3, 2.6) values specialist-as-generalist outperformance most, a visible specialist edge modestly, and consensus output strongly negatively. At pure consensus team (s0) hiring a spiky specialist wins (neg-EFE 0.043, p=1.000); at pure spiky hire (s1) equipping with AI leverage wins (neg-EFE 1.060, p=1.000); at pure AI-leveraged team (s2) further spiky hiring wins (neg-EFE 1.011, p=1.000) over re-equipping (0.196). Consensus hiring trails at each pure posture and every grid belief; in the seed-0 t=0 mixture spiky hiring (0.035, p=0.999) beats AI leverage (-0.352) and consensus hiring (-1.043).

### Policy reading

Design intent: hire a spiky specialist when consensus output dominates, equip that specialist with AI leverage when a visible edge signals uncovered weaknesses, and hire further spiky specialists once the team is AI-leveraged; hiring consensus generalists is an explicitly documented incumbent-style foil. On the seed-0 trace consensus hiring never appears (u0=0) and the 16-step policy balances both genuine actions: counts u0/u1/u2 = [0, 9, 7], sequence [1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 2, 2, 1, 1, 1, 1]. Spiky hires and AI-leverage deployments alternate as consensus, edge, and outperformance readouts change the belief; seeds 0-4 all clear the thresholds with max share 0.50-0.62 and preference gain at least 0.85.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 16 steps |
| Action counts (seed 0) | u0 Hire a consensus generalist = 0; u1 Hire a spiky specialist = 9; u2 Equip the specialist with AI leverage = 7 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.624 |
| Max single-action share | 0.562 |
| Preference gain | +1.145 |
| Mean chosen expected utility (EU) | 0.326 |
| Mean chosen information gain (IG) | 0.256 |
| Mean chosen neg-EFE | 0.582 |
| Policy entropy (normalized mean) | 0.065 |
| Belief entropy, initial → final | 0.434 → 0.454 (reduction -0.020) |
| EFE recomputation max abs error | 2.84e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.562 ≤ 0.8); preference-gain check met (PG +1.145 > 0); EFE-consistency check met (max |Δneg-EFE| 2.84e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 2 |
| Max single-action share (behavioral criterion) | 0.875 (not met) | 0.562 (met) |
| Normalized action entropy | 0.343 | 0.624 |
| Preference gain (raw nats) | +1.420 | +1.145 |
| Mean chosen EU (raw nats) | 1.269 | 0.326 |
| Mean chosen IG | 0.151 | 0.256 |

Per-model analysis: [`evidence/active_inference/M30.json`](../../evidence/active_inference/M30.json). Recomputed from `evidence/models/M30/extracted.json`, `evidence/models/M30/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.602–0.631 (mean 0.617); preference gain +0.857–+2.107 (mean +1.261); max action share 0.500–0.625 (mean 0.575).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 9 / 7 | 2 | 0.624 | +1.145 | 0.562 | met |
| 1 | 0 / 6 / 10 | 2 | 0.602 | +1.338 | 0.625 | met |
| 2 | 0 / 6 / 10 | 2 | 0.602 | +0.857 | 0.625 | met |
| 3 | 0 / 8 / 8 | 2 | 0.631 | +0.857 | 0.500 | met |
| 4 | 0 / 9 / 7 | 2 | 0.624 | +2.107 | 0.562 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Hire a consensus generalist | u1 — Hire a spiky specialist | u2 — Equip the specialist with AI leverage |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 137 (59.3%) | 94 (40.7%) |
| Best-IG grid points | 1 | 7 | 223 |
| Observed seed-0 action counts | 0 | 9 | 7 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.615); grid-optimal actions: u1 (Hire a spiky specialist), u2 (Equip the specialist with AI leverage); observed seed-0 actions: u1 (Hire a spiky specialist), u2 (Equip the specialist with AI leverage); unused in seed 0: u0 (Hire a consensus generalist); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.273 | 0.229 | -0.044 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.706 | 0.545 | -0.160 |
| Preference range `max C - min C` (raw nats) | 5.200 | 5.000 | -0.200 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

AI agents let spiky specialists operate as generalists while keeping their unique non-consensus edge, so AI-native startups that hire uncomfortably spiky specialists for the narrow problem they must win will outperform incumbents that rely on consensus hiring and generic AI answers.

### Request or prediction

Hammer expects 2027 to be the year of the specialist and advises founders to exploit startups' structural hiring advantage by recruiting spiky specialists whose towering strength fits the narrow problem, using AI to reduce the cost of their weaknesses.

### Source excerpt

> Generalists think AI agents are turning them into specialists. I think the bigger opportunity runs counter: agents let specialists operate as generalists, while maintaining their unique edge.

Source: [Why specialists will win in AI-native startups](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--12) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Language models can sound authoritative outside the user's expertise, but in a specialist's own narrow domain their answers often have subtle gaps or are merely consensus, providing no alpha.
2. Startups have a structural advantage over incumbents: they can stomach glaring weaknesses to hire uncomfortably spiky people whose exceptional strength aligns with the narrow problem they must solve.
3. AI-native companies make that tradeoff more palatable by reducing the cost of the specialist's weaknesses.
4. A specialist with exceptional judgment and unique opinions in a narrow technical domain can use AI to be very good at surrounding work while continuing to outperform consensus thinking where the startup needs an edge.
5. Teams built around such specialists capture an edge incumbents cannot replicate, making 2027 the year of the specialist.

### Bottleneck

Incumbents' consensus-driven hiring filters out spiky candidates, and generalist AI answers in a specialist domain are plausible at best or subtly wrong at worst; startups must identify true spikes matched to the narrow problem and pair them with AI to cover weaknesses.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** AI-native startup founder deciding whom to hire and how to support a spiky specialist with AI leverage.
- **Preference (`C`):** C = (-2.4, 0.3, 2.6) ranks o2 specialist-as-generalist outperformance (2.6) above o1 visible specialist edge (0.3) above o0 consensus output (-2.4): broad specialist outperformance is the target, a visible spike is only modestly positive, and consensus output is strongly penalized.
- **Dynamics (`B`):** Spiky hiring (u1) moves a consensus team to a specialist hire (s0->s1 = 0.62) and sustains an AI-leveraged team through further spiky hiring (s2->s2 = 0.58); AI leverage (u2) converts a spiky hire into an AI-leveraged team (s1->s2 = 0.62) but is unproductive once already leveraged (s2->s1 = 0.48, s2->s2 = 0.24); consensus hiring (u0) dilutes both a spiky hire and a leveraged team back toward consensus and is a deliberately dominated foil.
- **Prior (`D`):** D = (0.58, 0.24, 0.18) starts mostly with a consensus generalist team, some probability on a spiky hire, and little on an AI-leveraged team, reflecting typical startup teams before founders deliberately hire and support spiky specialists.
- **Key tradeoff:** Hiring consensus generalists through a safe, balanced process versus tolerating glaring weaknesses to hire a spiky specialist and then investing in AI leverage so their exceptional strength can operate at generalist breadth.
- **Horizon:** 16 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Consensus generalist team | Balanced hires with no glaring weaknesses and no exceptional edge produce consensus output. |
| 1 | Spiky specialist hired | An uncomfortably spiky specialist with towering narrow judgment and glaring weaknesses is on board. |
| 2 | AI-leveraged specialist team | AI covers the specialist's weaknesses across surrounding work so the specialist operates as a generalist. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Consensus output | Plausible but consensus-grade results with no differentiated alpha; the main readout of a consensus team, but a spiky hire can also look consensus-like where its weaknesses show. |
| 1 | Specialist edge visible | Exceptional narrow judgment shows while surrounding weaknesses are also apparent; the main readout of a spiky hire with residual noise from leveraged teams. |
| 2 | Specialist-as-generalist outperformance | Unique non-consensus judgment plus broad AI-enabled execution beats consensus thinking; the cleanest readout of an AI-leveraged specialist team. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Hire a consensus generalist | Illustrative incumbent-style foil: pick a balanced hire without glaring weaknesses; keeps a consensus team in place (s0->s0 = 0.82), dilutes a spiky hire (s1->s0 = 0.52), and dilutes an AI-leveraged team (s2->s0 = 0.40, s2->s1 = 0.44, s2->s2 = 0.16); neg-EFE-optimal on 0/231 grid beliefs and never selected on seed 0. |
| 1 | Hire a spiky specialist | Commit to a candidate whose exceptional spike fits the narrow problem despite glaring weaknesses; moves a consensus team to a specialist hire (s0->s1 = 0.62), is poor without AI support once a spiky hire exists (s1->s0 = 0.34, s1->s1 = 0.54, s1->s2 = 0.12), and sustains an AI-leveraged team through further spiky hiring (s2->s2 = 0.58). |
| 2 | Equip the specialist with AI leverage | Deploy AI agents across surrounding work to reduce weakness cost; has little effect on a consensus team (s0->s0 = 0.64), converts a spiky hire into an AI-leveraged team (s1->s2 = 0.62), and is less productive once the team is already leveraged (s2->s1 = 0.48, s2->s0 = 0.20, s2->s2 = 0.24). |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `candidate_spike_signal` | `capability` | Observation of a candidate's towering strength and glaring weaknesses relative to the narrow problem the startup must solve. |
| `ai_leverage_readiness` | `resource` | Observation of how well AI agents can cover the non-specialist work surrounding a specialist's domain. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `team_assembly_choice` | `option` | Three-level signal (hire consensus generalist u0, hire spiky specialist u1, or equip specialist with AI leverage u2) that downstream hiring and organization models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** AI-native startups that pair spiky specialists with AI leverage outperform consensus-hiring teams on the narrow problems they target, and specialists operate effectively across adjacent generalist work.
- **Failure signal:** Spiky hires fail because weaknesses overwhelm the team, AI fails to cover surrounding work, or consensus teams match them with no edge.
- **Observable metrics:**
  - performance of AI-native teams relative to consensus-hired incumbents
  - breadth of work a spiky specialist covers with AI support
  - time to hire and retain spiky specialists
  - rate of non-consensus answers providing alpha in the startup's target domain

## Assumptions and limits

- This 3x3x3 hiring POMDP is a qualitative toy model rather than a forecast or empirical test of the claim that 2027 will be the year of the specialist; all matrix values are hand-chosen priors.
- Consensus hiring (u0) is an intentional incumbent-style foil rather than a recommended move; it is never neg-EFE-optimal among the 231 grid beliefs and never chosen during seed 0, whereas spiky hiring (u1) and AI leverage (u2) are the essay's genuine actions.
- Team composition, hiring process, and AI coverage collapse into three postures, omitting individual personalities, org design, and labor-market dynamics.
- Seeds 0-4 all pass (max single-action share 0.50-0.62, preference gain at least 0.85); these threshold checks do not show that spiky-specialist teams outperform in practice.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M30/extracted.json`](../../evidence/models/M30/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M30/simulation.json`](../../evidence/models/M30/simulation.json)
- Model evidence summary: [`evidence/models/M30/summary.json`](../../evidence/models/M30/summary.json)
- Active-inference analysis: [`evidence/active_inference/M30.json`](../../evidence/active_inference/M30.json)
- Worked two-step example: [`evidence/worked_examples/M30.json`](../../evidence/worked_examples/M30.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
