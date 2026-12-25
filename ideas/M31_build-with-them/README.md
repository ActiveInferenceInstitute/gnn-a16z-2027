<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M31 — Build with them, not for them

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
| Code | `M31` |
| Number | 31 |
| GNN model name | Design-Partner Discovery Loop |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | The New Founder Class |
| Title | Build with them, not for them |
| Contributors | Marcus Segal |
| Contributor team | Speedrun |
| Source heading | Build with them, not for them |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--13) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prescription` |
| Call to builders | yes |

## Figure

![Model 31 (M31) — Design-Partner Discovery Loop: six-panel evidence figure](../../manuscript/figures/models/M31.png)

**Model 31 (M31) — Design-Partner Discovery Loop.** Six-panel evidence figure for the Big Idea “Build with them, not for them” (Marcus Segal; The New Founder Class), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M31/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Speculative whiteboard build; s1 = Partner-shaped learning; s2 = Validated pull; o0 = Thin or no sign-up; o1 = Partner engagement; o2 = Paid pull and expansion; u0 = Build from the whiteboard; u1 = Co-build with a design partner; u2 = Test paid pull. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M31.png) · [vector PDF](../../manuscript/figures/models_pdf/M31.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M31/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M31/simulation.json`. Numbers (M31.1)–(M31.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M31

These equations instantiate the shared family definitions for **M31: Design-Partner Discovery Loop** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Speculative whiteboard build`; `s_1 = Partner-shaped learning`; `s_2 = Validated pull`; `o_0 = Thin or no sign-up`; `o_1 = Partner engagement`; `o_2 = Paid pull and expansion`; `u_0 = Build from the whiteboard`; `u_1 = Co-build with a design partner`; `u_2 = Test paid pull`

**M31.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Build from the whiteboard`, `Co-build with a design partner`, and `Test paid pull`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.926125, 0.0635576, 0.0103178)
\qquad \text{(M31.1)}
$$

**M31.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.68, 0.22, 0.1)
\qquad \text{(M31.2)}
$$

**M31.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.4, 0.3, 2.1)
\qquad \text{(M31.3)}
$$

**M31.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M31.4)}
$$

**M31.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.45, 0.35, 0.2)
\qquad \text{(M31.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Thin or no sign-up” (index 0, C = -2.400); the prior is `D = (0.6800, 0.2200, 0.1000)` and the posterior after that observation is `q0 = (0.9261, 0.0636, 0.0103)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.722. Values are copied from [`evidence/worked_examples/M31.json`](../../evidence/worked_examples/M31.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Build from the whiteboard | (0.759, 0.147, 0.094) | (0.526, 0.323, 0.151) | -0.850 | +0.175 | -0.675 | 0.450 | 5.07e-07 | yes (max \|Δ\| = 5.54e-08) |
| **u1 — Co-build with a design partner** (selected) | (0.321, 0.461, 0.218) | (0.287, 0.461, 0.252) | -0.023 | +0.269 | +0.247 | 0.350 | 1.0000 | yes (max \|Δ\| = 7.19e-08) |
| u2 — Test paid pull | (0.668, 0.198, 0.134) | (0.475, 0.345, 0.180) | -0.659 | +0.221 | -0.438 | 0.200 | 9.94e-06 | yes (max \|Δ\| = 1.10e-07) |

Highest policy probability at t = 0: u1 — Co-build with a design partner, `q(π=u1) = 1.0000`, with EU = -0.023, IG = +0.269, and neg-EFE = +0.247 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Co-build with a design partner (matches highest-probability action: yes). Max |Δneg-EFE| = 1.10e-07; max |Δq(π)| = 7.19e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Co-build with a design partner”) and observation `o0` (“Thin or no sign-up”), the predicted next state is `p1 = (0.3208, 0.4614, 0.2178)`, the unnormalized update is `(0.2118, 0.0646, 0.0109)`, and the posterior is `q1 = (0.7372, 0.2249, 0.0379)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7372, 0.2249, 0.0379)`, with maximum absolute error 3.74e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The founder cannot directly observe whether the product is still a whiteboard guess, is being shaped by a committed design partner's real workflow, or has reached validated pull with paid contracts and expansion; partner and prospect responses are noisy signals (o0, o1, o2), so the evidence position must be inferred before choosing the next loop action.

### Epistemic value

Co-building with a design partner (u1) has the highest mean state information gain over the 21x21 belief simplex (mean IG 0.270) and is IG-maximal at pure speculative and partner-learning beliefs and in 112/231 grid beliefs, because its mixed transitions spread predicted state mass across states that A distinguishes. Testing paid pull (u2) is slightly more informative at the skeptical prior D (IG 0.291 vs 0.273) and on 91/231 grid beliefs because it separates stalled, converted, and eroded outcomes; u1 is still selected at D because its pragmatic EU is much higher (0.073 vs -0.245). Whiteboard building (u0) is IG-optimal on 28/231 grid beliefs but is never EFE-optimal.

### Pragmatic value

C=(-2.4, 0.3, 2.1) prefers paid pull and expansion (o2) over partner engagement (o1) and penalizes thin or no sign-up (o0). Co-building moves speculative mass toward partner-shaped learning and sustains validated pull, while testing paid pull converts partner-shaped learning into validated pull; u0 keeps or regresses mass toward speculative build.

### Policy reading

The intended discovery loop pairs co-building (u1) with early or sustained-pull beliefs and paid-pull testing (u2) with inferred partner-shaped learning; whiteboard building (u0) is a dominated foil. The seed-0 rollout actually took u1 seven times and u2 five times ([1,1,2,2,1,1,1,2,1,2,2,1], max share 0.583, policy entropy 0.26), and its switches track noisy observations that shift belief between speculative/validated and partner-shaped states rather than a fixed cycle. No step selected u0 because it is never EFE-optimal on the 231-point simplex grid; across seeds 0-4 the worst single-action share is 0.583.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Build from the whiteboard = 0; u1 Co-build with a design partner = 7; u2 Test paid pull = 5 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.618 |
| Max single-action share | 0.583 |
| Preference gain | +0.497 |
| Mean chosen expected utility (EU) | 0.410 |
| Mean chosen information gain (IG) | 0.254 |
| Mean chosen neg-EFE | 0.664 |
| Policy entropy (normalized mean) | 0.263 |
| Belief entropy, initial → final | 0.267 → 0.589 (reduction -0.322) |
| EFE recomputation max abs error | 1.79e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.497 > 0); EFE-consistency check met (max |Δneg-EFE| 1.79e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 2 |
| Max single-action share (behavioral criterion) | 0.833 (not met) | 0.583 (met) |
| Normalized action entropy | 0.410 | 0.618 |
| Preference gain (raw nats) | +0.847 | +0.497 |
| Mean chosen EU (raw nats) | 0.797 | 0.410 |
| Mean chosen IG | 0.276 | 0.254 |

Per-model analysis: [`evidence/active_inference/M31.json`](../../evidence/active_inference/M31.json). Recomputed from `evidence/models/M31/extracted.json`, `evidence/models/M31/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.618–0.631 (mean 0.626); preference gain +0.497–+1.921 (mean +1.262); max action share 0.500–0.583 (mean 0.533).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 7 / 5 | 2 | 0.618 | +0.497 | 0.583 | met |
| 1 | 0 / 5 / 7 | 2 | 0.618 | +1.472 | 0.583 | met |
| 2 | 0 / 6 / 6 | 2 | 0.631 | +1.321 | 0.500 | met |
| 3 | 0 / 6 / 6 | 2 | 0.631 | +1.097 | 0.500 | met |
| 4 | 0 / 6 / 6 | 2 | 0.631 | +1.921 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Build from the whiteboard | u1 — Co-build with a design partner | u2 — Test paid pull |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 124 (53.7%) | 107 (46.3%) |
| Best-IG grid points | 28 | 112 | 91 |
| Observed seed-0 action counts | 0 | 7 | 5 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.628); grid-optimal actions: u1 (Co-build with a design partner), u2 (Test paid pull); observed seed-0 actions: u1 (Co-build with a design partner), u2 (Test paid pull); unused in seed 0: u0 (Build from the whiteboard); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.188 | 0.110 | -0.078 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.710 | 0.624 | -0.086 |
| Preference range `max C - min C` (raw nats) | 4.500 | 4.500 | 0.000 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

AI makes it cheap enough to ship a working prototype in a weekend that founders should sign design partners or pilots first and write code second, letting a real customer shape the product from the first commit. Building alongside committed partners compresses the feedback loop, supplies real workflow evidence, and produces the earliest signs of product-market pull.

### Request or prediction

Segal describes and recommends flipping the old build-first, sell-second playbook: founders sign design partners or paid pilots first, co-build a working prototype with a real customer, treat partner conversations as the cheapest market test, and aim for three to five committed partners with agreed success metrics that unlock paid contracts.

### Source excerpt

> More and more of the founders we see in Speedrun sign design partners or pilots first and write code second. The customer shapes the product from the first commit.

Source: [Build with them, not for them](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--13) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. AI lowers the cost of shipping a working prototype to a weekend, so a founder can co-build with a real prospective customer instead of guessing at an MVP first.
2. Signing design partners or paid pilots first gives the founder real documents, edge cases, workflows, and data that shape the product from the first commit, while the founder stays keeper of the product vision and treats feedback as evidence rather than instructions.
3. Hours-long feedback loops, where a partner flags a bug in the morning and an agent-assisted team ships a fix by dinner, turn partner evidence into improvements faster than a whiteboard can.
4. Design partners and paid pilots double as sales references, making a pre-seed or seed round easier to raise than a thin demo and a deck alone.
5. Pitching a prototype or free pilot to many prospects tests demand cheaply; partners who bring peers, expand usage, or fight to keep the product are the earliest signs of product-market fit.

### Bottleneck

Knowing what to build has become the hard part: the founder must pick three to five committed partners, agree up front on success metrics that unlock a paid contract, stay keeper of the product vision while treating feedback as evidence rather than instructions, and avoid the four design-partner risks—the loudest partner quietly taking over the roadmap, one-off custom work leaving a tool nobody else wants, friendly partners who never sign a contract, and a Fortune 500 partner whose procurement cycle and security review can eat a quarter or two.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Founder of a pre-seed or seed-stage startup choosing how to run the next cycle of the design-partner discovery loop: keep building from the whiteboard, co-build with a committed design partner, or test paid pull against agreed success metrics.
- **Preference (`C`):** C=(-2.4, 0.3, 2.1) ranks validated pull (o2, paid pull and expansion) above partner engagement (o1) and penalizes thin or no sign-up (o0): o0 < o1 < o2.
- **Dynamics (`B`):** B makes whiteboard building (u0) keep speculative build at s0 (0.78) and pull partner-shaped or validated states back to s0 (0.51 and 0.41). Co-building (u1) uses spread, probe-like transitions: from s0 it puts 0.46 on s1 and nonzero mass on all three states, from s1 it puts 0.48 on s1 and 0.47 on s2, and from s2 it renews s1 (0.47) while sustaining s2 (0.41). Testing paid pull (u2) stalls from s0 (0.72 to s0), converts s1 to validated pull (0.76 to s2), and over-pressures s2 back into partner-shaped learning (0.71 to s1). The u1 slice is the most informative on average because its mixed columns preserve spread across states the A matrix can distinguish.
- **Prior (`D`):** D=(0.68, 0.22, 0.10) starts near speculative build with meaningful uncertainty because the founder begins without a committed design partner or real workflow evidence.
- **Key tradeoff:** Co-building with a partner generates the most state information and sustains validated pull, but converting to paid pull is the pragmatic move once partner-shaped learning is inferred; repeated paid-pull testing without partner renewal erodes validated pull back into partner-shaped learning. Whiteboard building (u0) is a deliberate dominated foil: it is never EFE-optimal on the belief simplex and keeps the loop in low-preference speculation.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Speculative whiteboard build | The product is built on the founder's whiteboard assumptions with no committed design partner or real workflow evidence yet. |
| 1 | Partner-shaped learning | A committed design partner is using a working prototype and feeding real documents, edge cases, and workflow evidence back into fast iterations. |
| 2 | Validated pull | Partners pay, expand usage, bring peers, or ask to roll out across their company, the earliest signs of product-market fit. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Thin or no sign-up | Prospects decline a pilot or offer only polite, uncommitted feedback, signaling weak demand that the founder needs to investigate. |
| 1 | Partner engagement | A partner shares real documents, edge cases, and data, flags bugs, and iterates through an hours-long feedback loop. |
| 2 | Paid pull and expansion | A partner signs a paid contract, expands usage, refers peers, or asks to roll the product out across the company. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Build from the whiteboard | Keep building a speculative MVP on the founder's own assumptions before finding a committed customer; an illustrative dominated foil for the old build-first playbook. |
| 1 | Co-build with a design partner | Recruit committed design partners and ship a working prototype and daily fixes alongside their real workflow; the probe action in the early, uncertain region. |
| 2 | Test paid pull | Pitch a prototype or free pilot to many prospects and convert committed partners against agreed success metrics into paid contracts and rollout. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `partner_workflow_evidence` | `evidence` | Upstream signals of partner usage, real documents, edge cases, bug reports, and workflow pain that update beliefs about product evidence. |
| `prospect_demand_signal` | `market` | Observable response from prospects such as pilot sign-ups, declines, paid commitments, or rollout requests that this model treats as observations of demand. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `partner_loop_action` | `option` | The chosen loop action (whiteboard build, co-build with a partner, or test paid pull) as a three-level decision signal for downstream product and go-to-market models. |
| `pull_evidence_signal` | `evidence` | Belief-updated indicator of validated pull (paid contract, expansion, peer referrals) that downstream fundraising or hiring models can consume. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, founders running a design-partner-first loop would show faster time to a working prototype, higher conversion from partner or pilot to paid contract, and earlier product-market-fit signals than founders who build first and sell second.
- **Failure signal:** Founders following the loop would spend months on one-off custom work without paid conversion, remain dependent on a single loud partner, or show no better outcomes than build-first teams.
- **Observable metrics:**
  - time from first partner conversation to working prototype
  - number of committed design partners signed before writing core code
  - conversion rate from design partner or free pilot to paid contract
  - days from partner bug report to shipped fix
  - rate of partner-driven usage expansion or peer referrals

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of whether design-partner-first building outperforms other approaches.
- The model collapses the founder's many levers (recruiting partners, scoping pilots, pricing, saying no, and protecting the roadmap) into three actions and three latent states.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims and were re-authored in v3 with model-specific A/B dynamics and v2 Active Inference terms; they are not estimates fitted to startup or product-discovery data.
- Whiteboard building (u0) is a deliberate illustrative foil: it is never EFE-optimal on the 21x21 belief simplex and is not selected on the seed-0 rollout; the essay's four design-partner risks are represented only indirectly as transition and observation uncertainty.
- This model card reports one seeded trajectory (seed 0) alongside checks on seeds 0-4 at horizon 12 and gamma 16; the trajectory is illustrative rather than a unique optimum, and validated pull is assumed to decay unless sustained by partner contact or pitching.
- On seed 0 the posterior belief entropy rises from 0.27 to 0.59 (and varies across seeds 0-4) because partner/prospect readouts are noisy and the horizon-1 policy does not plan to reduce future uncertainty; this is a side effect of exploration and observation noise, not a claim that the founder becomes more certain.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M31/extracted.json`](../../evidence/models/M31/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M31/simulation.json`](../../evidence/models/M31/simulation.json)
- Model evidence summary: [`evidence/models/M31/summary.json`](../../evidence/models/M31/summary.json)
- Active-inference analysis: [`evidence/active_inference/M31.json`](../../evidence/active_inference/M31.json)
- Worked two-step example: [`evidence/worked_examples/M31.json`](../../evidence/worked_examples/M31.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
