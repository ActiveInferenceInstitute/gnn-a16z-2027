<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M33 — The fundraise becomes a function call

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
| Code | `M33` |
| Number | 33 |
| GNN model name | Permissioned Seed-Round Matching |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | The New Founder Class |
| Title | The fundraise becomes a function call |
| Contributors | Andrew Lee |
| Contributor team | Speedrun |
| Source heading | The fundraise becomes a function call |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--15) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 33 (M33) — Permissioned Seed-Round Matching: six-panel evidence figure](../../manuscript/figures/models/M33.png)

**Model 33 (M33) — Permissioned Seed-Round Matching.** Six-panel evidence figure for the Big Idea “The fundraise becomes a function call” (Andrew Lee; The New Founder Class), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M33/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Unmatched round; s1 = Permissioned match in progress; s2 = Capital answers at the milestone; o0 = Silence or slow pipeline; o1 = Qualified investor engagement; o2 = Terms and bidders; u0 = Work the manual list; u1 = Invoke the permissioned call; u2 = List publicly for sale. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M33.png) · [vector PDF](../../manuscript/figures/models_pdf/M33.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M33/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M33/simulation.json`. Numbers (M33.1)–(M33.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M33

These equations instantiate the shared family definitions for **M33: Permissioned Seed-Round Matching** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Unmatched round`; `s_1 = Permissioned match in progress`; `s_2 = Capital answers at the milestone`; `o_0 = Silence or slow pipeline`; `o_1 = Qualified investor engagement`; `o_2 = Terms and bidders`; `u_0 = Work the manual list`; `u_1 = Invoke the permissioned call`; `u_2 = List publicly for sale`

**M33.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Work the manual list`, `Invoke the permissioned call`, and `List publicly for sale`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.91147, 0.0850654, 0.0034642)
\qquad \text{(M33.1)}
$$

**M33.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.74, 0.17, 0.09)
\qquad \text{(M33.2)}
$$

**M33.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.5, 0.8, 2.4)
\qquad \text{(M33.3)}
$$

**M33.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M33.4)}
$$

**M33.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.64, 0.25, 0.11)
\qquad \text{(M33.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Silence or slow pipeline” (index 0, C = -2.500); the prior is `D = (0.7400, 0.1700, 0.0900)` and the posterior after that observation is `q0 = (0.9115, 0.0851, 0.0035)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.718. Values are copied from [`evidence/worked_examples/M33.json`](../../evidence/worked_examples/M33.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Work the manual list | (0.413, 0.443, 0.144) | (0.382, 0.454, 0.164) | -0.200 | +0.224 | +0.024 | 0.640 | 0.0016 | yes (max \|Δ\| = 3.29e-08) |
| **u1 — Invoke the permissioned call** (selected) | (0.188, 0.595, 0.216) | (0.280, 0.506, 0.215) | +0.221 | +0.242 | +0.463 | 0.250 | 0.6883 | yes (max \|Δ\| = 1.60e-07) |
| u2 — List publicly for sale | (0.341, 0.368, 0.291) | (0.320, 0.421, 0.260) | +0.161 | +0.303 | +0.464 | 0.110 | 0.3102 | yes (max \|Δ\| = 1.76e-07) |

Highest policy probability at t = 0: u1 — Invoke the permissioned call, `q(π=u1) = 0.6883`, with EU = +0.221, IG = +0.242, and neg-EFE = +0.463 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Invoke the permissioned call (matches highest-probability action: yes). Max |Δneg-EFE| = 1.76e-07; max |Δq(π)| = 1.60e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Invoke the permissioned call”) and observation `o0` (“Silence or slow pipeline”), the predicted next state is `p1 = (0.1882, 0.5955, 0.2163)`, the unnormalized update is `(0.1205, 0.1548, 0.0043)`, and the posterior is `q1 = (0.4308, 0.5537, 0.0155)`. PyMDP's committed `simulation.beliefs[1]` is `(0.4308, 0.5537, 0.0155)`, with maximum absolute error 3.33e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The founder cannot directly observe whether the round is unmatched and invisible to matching capital (s0), in a private verified permissioned match (s1), or answered by capital with terms and bidders (s2). Silence can mean either an unmatched pipeline or a quiet permissioned match (o0 is emitted 0.26 of the time from s1), slow manual emails can look like qualified engagement (o1 0.30 from s0), and signing delays can read as mere engagement (o1 from s2 is 0.26), so round stage must be inferred before choosing a route to market.

### Epistemic value

All three actions spread predicted states across the noisy readouts. Over the 231-point grid at gamma 16, policy argmax splits u0 109, u1 115, u2 7; mean IG is 0.294 for u0, 0.289 for u1, 0.290 for u2; IG-maximal counts are u0 125, u1 60, u2 46. At the prior D the policy posterior is (0.013, 0.951, 0.036).

### Pragmatic value

C=(-2.5, 0.8, 2.4) prefers terms and bidders (o2) over qualified engagement (o1) and penalizes silence (o0). The permissioned call (u1) moves an unmatched round into a verified match and same-day staging (0.62 s1 from s0; 0.60 s2 from s1) and renews the next milestone after close; manual follow-through (u0) converts engagement into terms (0.38 to s2 from s1) and sustains cleared terms (0.64 s2 from s2); public listing (u2) erodes matched and cleared states through for-sale leakage and is pragmatically dominated outside the narrow unmatched corner.

### Policy reading

Design intent: invoke the private permissioned call (u1) while the round is unmatched or a match is believed, switch to manual close follow-through (u0) once terms and bidders need a person to sign, and treat public listing (u2) as a leakage-heavy gamble that wins policy argmax only in a narrow unmatched corner. On seed 0 the realized action sequence is [1,1,1,0,0,1,1,1,0,0,1,1], counts u0=4, u1=8, u2=0 (max share 0.667, preference gain +0.818, mean chosen IG 0.286, observation trace 001220112101); switches follow noisy silence, engagement, and term readouts across discover-verify-stage-close. Across the 231-point grid policy argmax splits 109 manual, 115 permissioned call, and 7 public listing.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Work the manual list = 4; u1 Invoke the permissioned call = 8; u2 List publicly for sale = 0 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.579 |
| Max single-action share | 0.667 |
| Preference gain | +0.818 |
| Mean chosen expected utility (EU) | 0.799 |
| Mean chosen information gain (IG) | 0.286 |
| Mean chosen neg-EFE | 1.085 |
| Policy entropy (normalized mean) | 0.234 |
| Belief entropy, initial → final | 0.286 → 0.743 (reduction -0.458) |
| EFE recomputation max abs error | 3.29e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.667 ≤ 0.8); preference-gain check met (PG +0.818 > 0); EFE-consistency check met (max |Δneg-EFE| 3.29e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.667 (met) |
| Normalized action entropy | 0.000 | 0.579 |
| Preference gain (raw nats) | +1.576 | +0.818 |
| Mean chosen EU (raw nats) | 0.949 | 0.799 |
| Mean chosen IG | 0.301 | 0.286 |

Per-model analysis: [`evidence/active_inference/M33.json`](../../evidence/active_inference/M33.json). Recomputed from `evidence/models/M33/extracted.json`, `evidence/models/M33/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.512–0.618 (mean 0.581); preference gain +0.818–+2.452 (mean +1.608); max action share 0.583–0.750 (mean 0.650).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 4 / 8 / 0 | 2 | 0.579 | +0.818 | 0.667 | met |
| 1 | 8 / 4 / 0 | 2 | 0.579 | +2.043 | 0.667 | met |
| 2 | 5 / 7 / 0 | 2 | 0.618 | +1.227 | 0.583 | met |
| 3 | 5 / 7 / 0 | 2 | 0.618 | +1.502 | 0.583 | met |
| 4 | 9 / 3 / 0 | 2 | 0.512 | +2.452 | 0.750 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Work the manual list | u1 — Invoke the permissioned call | u2 — List publicly for sale |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 109 (47.2%) | 115 (49.8%) | 7 (3.0%) |
| Best-IG grid points | 125 | 60 | 46 |
| Observed seed-0 action counts | 4 | 8 | 0 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.735); grid-optimal actions: u0 (Work the manual list), u1 (Invoke the permissioned call), u2 (List publicly for sale); observed seed-0 actions: u0 (Work the manual list), u1 (Invoke the permissioned call); unused in seed 0: u2 (List publicly for sale); grid-optimal actions never observed (unexercised key actions): u2 (List publicly for sale); observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is policy-optimal on part of the belief simplex but unexercised at seed 0, while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.309 | 0.167 | -0.142 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.735 | 0.673 | -0.062 |
| Preference range `max C - min C` (raw nats) | 5.100 | 4.900 | -0.200 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

In 2027 a seed round becomes a private, verified, permissioned function call: the founder states what she has and what she needs, and matching capital answers, replacing three months of manual list-building and email. Unlike a public listing, the call is invisible to everyone else, so founders are not visibly for sale and investors compete on judging well rather than hearing first.

### Request or prediction

Lee predicts that founders will raise seed rounds the way they spin up a server—state what you have, state what you need, and capital answers—through a private, verified, permissioned call that joins investor agents and founder agents, with a discover-verify-stage-close workflow, Demo Day no longer the only day, and a company that hits its milestone on Tuesday receiving bidders on Wednesday.

### Source excerpt

> A founder will raise a seed round the way she spins up a server: state what you have, state what you need, and capital answers.

Source: [The fundraise becomes a function call](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--15) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Investors already ask for an API rather than a deck and founders want a protocol their agents can call, so the missing piece is the call that joins them.
2. Discover: the investor describes the company she wants in a sentence and agents find it in repos, hiring pages, and customer reviews before any database does.
3. Verify: the founder connects billing, bank, and cap table once, and nobody asks whether the number is true.
4. Stage: a first believer, a seed lead, and a multistage fund see the same company the same day and each take the piece they are built for.
5. Close: a standard term sheet, a SAFE that chases its own signature, and a person who signs clear the round, while the call stays private, verified, and permissioned so the company is never visibly for sale.

### Bottleneck

Building the private, verified, and permissioned call that joins founder agents and investor agents through discover, verify, stage, and close without turning the round into a public listing, where being visibly for sale is a bad signal and the missing layer is the call itself.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Founder of a seed-stage company choosing how to bring her round to market: work the manual list and close follow-through, invoke the private verified permissioned matching call, or list publicly for sale (an illustrative dominated foil).
- **Preference (`C`):** C=(-2.5, 0.8, 2.4) ranks terms and bidders (o2) above qualified investor engagement (o1) and penalizes silence or a slow pipeline (o0): o0 < o1 < o2. Qualified engagement is valued positively because staging first believers and leads is progress, while silence and slow manual waiting are costly.
- **Dynamics (`B`):** B encodes a discover-verify-stage-close cycle with a milestone refresh. Manual list work and close follow-through (u0) is slow from s0 (0.44 s0, 0.44 s1, 0.12 s2), converts engagement to terms from s1 (0.38 to s2, 0.48 s1), and sustains cleared terms from s2 (0.64 s2, 0.30 s1, 0.06 s0). The permissioned call (u1) verifies and stages from s0 (0.62 s1, 0.18 s2, 0.20 s0), stages same-day from s1 (0.60 s2, 0.34 s1), and renews the next milestone from s2 (0.24 s0, 0.42 s1, 0.34 s2). Public listing (u2) leaks the for-sale signal: from s1 it pushes back to s0 (0.46 s0, 0.34 s1, 0.20 s2) and from s2 it invites renegotiation (0.28 s0, 0.44 s1, 0.28 s2); from s0 it broadcasts noise across all states (0.33/0.37/0.30), high in information gain but low in quality.
- **Prior (`D`):** D=(0.74, 0.17, 0.09) starts mostly on the unmatched manual round with meaningful uncertainty, matching the essay's picture of founders building lists and waiting on emails before any permissioned call exists.
- **Key tradeoff:** Manual list-building is slow and habitually familiar (E[u0]=0.64) but needed for close follow-through and sustaining terms; the permissioned call is the discovery, verification, and staging engine that converts an unmatched or matched round and renews at the next milestone; public listing is mostly a leakage trap because being visibly for sale is a bad signal, though noisy broadcast information can make it briefly EFE-competitive in a narrow unmatched corner (7 of 231 grid beliefs at gamma 16). Because private staging often looks like silence (A[o0|s1]=0.26), the founder must infer the round's true stage rather than react to visible noise.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unmatched round | The round is not in front of matching capital: the founder is manually building lists, sending emails, and waiting, and no verified permissioned match exists yet. |
| 1 | Permissioned match in progress | Verified company facts from billing, bank, cap table, repositories, hiring pages, and reviews reach relevant investors through the private permissioned call; discovery, verification, and staging proceed without public exposure, so the match can look silent from outside. |
| 2 | Capital answers at the milestone | Matching investors—first believer, seed lead, multistage fund—answer at the milestone with bidders or standard terms and a person signs, clearing the round. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Silence or slow pipeline | Few or no responses arrive and the manual process drags on, or a private permissioned match is still staging quietly without a public signal (A[o0\|s1]=0.26). |
| 1 | Qualified investor engagement | Relevant investors examine the same verified company, request diligence, or stage into first-believer or lead conversations; signing delays inside a cleared round can also read this way (A[o1\|s2]=0.26). |
| 2 | Terms and bidders | Bidders respond, a standard term sheet or self-signing SAFE appears, and the round clears at the milestone. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Work the manual list | Build an investor list, send warm emails, assemble verified company data, and handle close follow-through and signing by hand; slow for discovery from unmatched s0, but important for converting engagement to terms and sustaining cleared terms at s2. |
| 1 | Invoke the permissioned call | State what the company has and needs through a private, verified, permissioned matching call that only relevant investors see, staging first believers, leads, and multistage funds and renewing the next milestone after close. |
| 2 | List publicly for sale | Expose the raise to an open market or public listing where anyone can see the company is visibly for sale; leakage erodes matched and cleared rounds, with only a narrow high-uncertainty unmatched corner where its noisy broadcast information makes it EFE-competitive. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Andrew Lee's argument that seed fundraising shifts from a manual months-long list-and-email process toward a private, verified, permissioned call where founders state what they have and need and capital answers. The source's workflow includes discover (agents find companies in repositories, hiring pages, and customer reviews), verify (connect billing, bank, and cap table once), stage (first believer, seed lead, and multistage fund see the same company the same day), and close (standard terms, a self-signing SAFE, and a person who signs). It describes the prototype at a16z speedrun's Demo Day (roughly 2K investors requesting 9K+ introductions to 80 companies) and states that the call is not a public listing because being visibly for sale is a bad signal, while a milestone on Tuesday can produce bidders on Wednesday. The model compresses this into a founder choosing manual list/close, permissioned call, or public listing over three round-matching states; it abstracts away investor-side ranking, protocol/API mechanics, term negotiation, and multi-investor cap-table assembly.

### Modeling choices

- The founder is the decision maker because the essay's prescription addresses founders choosing how to raise, while investor agents appear only as noisy market responses.
- The three hidden states are round-stage states (unmatched, permissioned match in progress, capital answers at the milestone) because the essay's mechanism is staging a verified company in front of matching capital until terms clear.
- The observations separate silence/slow pipeline, qualified investor engagement, and terms/bidders, including privacy-induced false silence; this reflects the essay's claim that the permissioned call is invisible to outsiders and that market responses are delayed.
- The actions contrast the manual list plus close follow-through, the private verified permissioned call, and public listing for sale, matching the essay's central contrast between the old process, the new call, and the listing it explicitly rejects.
- C ranks terms and bidders above qualified engagement above silence; D starts mostly unmatched to reflect the manual starting point; E tilts toward manual list-building as the entrenched habit; horizon 12 covers a discover-verify-stage-close cycle plus milestone refresh.

### Parameter rationale

- The likelihood confusions are authored illustrative priors: a permissioned match often reads as silence (0.26) because the call is private, unmatched rounds emit slow-email engagement noise (0.30), and cleared rounds with signing delays read as qualified engagement (0.26). These values encode the essay's qualitative noise story and are not estimated from fundraising data.
- The transition entries are authored illustrative priors: manual work is slow from s0 (0.44 stays unmatched, 0.44 to match) but sustains cleared terms at s2 (0.64 s2, 0.30 s1) through a person who signs; the permissioned call stages from s0 (0.62 to s1) and s1 (0.60 to s2) and refreshes the next milestone from s2; public listing leaks back to unmatched from matched and cleared states (0.46 and 0.28 to s0). They are hand-set to encode mechanisms and side effects, not fitted numbers.
- C=(-2.5, 0.8, 2.4), D=(0.74, 0.17, 0.09), and E=(0.64, 0.25, 0.11) are authored priors capturing the stakes of silence versus terms, the manual-round starting point, and the habit of building lists and sending emails; they are illustrative, not observed distributions.
- The horizon of 12 and gamma of 16 are simulation conventions for the 3x3x3 POMDP interface; the Demo Day figures in the essay are context for the idea, not parameters of this model.

### Empirical anchors

- Time from first investor contact to qualified conversations, term sheets, and signed documents for founders using manual outreach versus private matching channels, measured from fundraising CRM or platform logs.
- Response and conversion rates when verified company data (billing, bank, cap-table, product usage) is connected once versus shared piecemeal, and whether qualified engagement predicts term sheets.
- Leakage or negative-selection indicators when a raise becomes publicly visible compared with private permissioned matching, such as bidder quality, renegotiation frequency, or withdrawal rates.
- Milestone-to-response latency, such as days between a verifiable company update and new investor engagement or bids, which could test the milestone-refresh dynamic.

### Rival explanations

- A standard relationship-finance account says fundraising remains primarily driven by warm introductions and partner judgment, with software only speeding logistics; the model allows manual and permissioned routes to compete but cannot separate network access from verification quality.
- An adverse-selection account says public listing is bad mainly because it signals weak bargaining position rather than because of leakage dynamics; the model represents public listing as state-eroding leakage and information gain, so it cannot distinguish signaling from information leakage.
- A market-structure account attributes outcomes to investor concentration and terms rather than discovery costs; the model abstracts away investor theses, pricing, and term bargaining, so it cannot adjudicate between protocol efficiency and bargaining-power explanations.

### Policy reading

The model's contingent policy implies that founders should invoke the private permissioned call while unmatched or once a verified match is plausible, use manual close follow-through when terms and bidders need a person to sign, and avoid public listing except possibly in a narrow unmatched corner where noisy broadcast information might briefly help. For platform and institutional design, it supports building private verified routing and close tooling rather than open for-sale boards. These implications depend on the authored leakage transitions and privacy-noise entries; they break down if investors distrust private calls, if public listing does not actually erode matched rounds, or if manual relationship work dominates verification in practice.

### Revision conditions

- If observed founders using private verified matching still rely heavily on manual close work and get similar outcomes to public listing, the transition parameters for u0, u1, and u2 should be re-estimated or restructured.
- If public listings do not lower subsequent bid quality or increase renegotiation once verified metrics are attached, the leakage assumptions for u2 should be weakened.
- If the major bottleneck proves to be investor thesis matching rather than founder verification, the state space should add an investor-match dimension and separate the verification and staging stages currently compressed into s1.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `verified_company_state` | `evidence` | Verified company facts from billing, bank, cap table, repository, hiring pages, and customer reviews that feed matching. |
| `investor_thesis_query` | `market` | An investor's stated description of the company she wants and the capital she can deploy, expressed as a callable query. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `permissioned_round_call` | `option` | The founder's chosen route to market (manual outreach, permissioned call, or public listing) as a three-level action signal for downstream fundraising models. |
| `verified_match_outcome` | `outcome` | Whether the round is unmatched, in permissioned matching, or cleared with terms and bidders, as an observation for cap-table or pricing models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, founders using a permissioned matching call would reach qualified investors and signed terms faster than manual outreach without the negative signal of a public listing, and match quality would predict round outcomes better than speed of access.
- **Failure signal:** Permissioned calls would produce slower or lower-quality matches than manual outreach or public listings, or founders would still need to be visibly for sale to attract capital.
- **Observable metrics:**
  - time from initiating a raise to qualified investor conversations and signed terms
  - share of round introductions from a permissioned call versus manual outreach or public listing
  - investor conversion rate from seeing the verified company to committing a meeting or term sheet
  - number of bidders or term sheets responding within days of a milestone
  - leakage rate of confidential raise information

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast of fundraising outcomes.
- The model collapses discover, verify, stage, and close into three actions and three latent states and does not model individual investor agents, verification technology failures, or reputation dynamics beyond listing leakage.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative mechanism; they are not estimates fitted to fundraising or venture data. Privacy-induced false silence (A[o0|s1]=0.26) and signing-delay engagement noise (A[o1|s2]=0.26) are simplifying illustrative confusions.
- Public listing (u2) is not a universal dummy foil: its noisy broadcast wins policy argmax only in a narrow unmatched corner (7 of 231 grid beliefs), while its leakage erodes matched and cleared states elsewhere; manual list work (u0) is kept genuinely competitive for close follow-through and sustaining terms as an illustrative simplification, not a claim that manual outreach matches the permissioned call.
- Seeds 0-4 are checked at horizon 12 and gamma 16; the seed-0 trace is one seeded draw, not a unique optimum. The Demo Day prototype figures cited in the essay (roughly 2K investors, 9K+ introductions, 80 companies) describe the author's event and are not encoded as model parameters; t=0/t=1 worked values are generated under evidence/worked_examples/M33.json.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M33/extracted.json`](../../evidence/models/M33/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M33/simulation.json`](../../evidence/models/M33/simulation.json)
- Model evidence summary: [`evidence/models/M33/summary.json`](../../evidence/models/M33/summary.json)
- Active-inference analysis: [`evidence/active_inference/M33.json`](../../evidence/active_inference/M33.json)
- Worked two-step example: [`evidence/worked_examples/M33.json`](../../evidence/worked_examples/M33.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
