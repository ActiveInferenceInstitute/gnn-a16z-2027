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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.921736, 0.0709985, 0.00726593)
\qquad \text{(M33.1)}
$$

**M33.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.74, 0.19, 0.07)
\qquad \text{(M33.2)}
$$

**M33.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.6, 0.4, 2.2)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.58, 0.27, 0.15)
\qquad \text{(M33.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Silence or slow pipeline” (index 0, C = -2.600); the prior is `D = (0.7400, 0.1900, 0.0700)` and the posterior after that observation is `q0 = (0.9217, 0.0710, 0.0073)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.736. Values are copied from [`evidence/worked_examples/M33.json`](../../evidence/worked_examples/M33.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Work the manual list** (selected) | (0.269, 0.522, 0.209) | (0.266, 0.462, 0.273) | +0.094 | +0.189 | +0.283 | 0.580 | 0.9524 | yes (max \|Δ\| = 7.96e-08) |
| u1 — Invoke the permissioned call | (0.305, 0.541, 0.154) | (0.288, 0.470, 0.242) | -0.030 | +0.173 | +0.144 | 0.270 | 0.0475 | yes (max \|Δ\| = 4.14e-08) |
| u2 — List publicly for sale | (0.548, 0.338, 0.113) | (0.396, 0.398, 0.206) | -0.416 | +0.166 | -0.250 | 0.150 | 4.85e-05 | yes (max \|Δ\| = 4.68e-08) |

Highest policy probability at t = 0: u0 — Work the manual list, `q(π=u0) = 0.9524`, with EU = +0.094, IG = +0.189, and neg-EFE = +0.283 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Work the manual list (matches highest-probability action: yes). Max |Δneg-EFE| = 7.96e-08; max |Δq(π)| = 3.69e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Work the manual list”) and observation `o0` (“Silence or slow pipeline”), the predicted next state is `p1 = (0.2687, 0.5221, 0.2092)`, the unnormalized update is `(0.1612, 0.0940, 0.0105)`, and the posterior is `q1 = (0.6069, 0.3538, 0.0394)`. PyMDP's committed `simulation.beliefs[1]` is `(0.6069, 0.3538, 0.0394)`, with maximum absolute error 5.21e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The founder cannot directly observe whether the round is unmatched and invisible to matching capital, in a private permissioned match with verified information, or answered by terms and bidders; silence, qualified engagement, and bids are noisy and delayed market readouts (o0, o1, o2), so the round's stage must be inferred before choosing a route to market.

### Epistemic value

Invoking the permissioned call (u1) is IG-maximal at the prior D, at pure matched and cleared states, and in 190/231 grid beliefs (highest mean IG 0.214), because its spread transitions clarify whether verification and staging are producing attention or terms; manual list-building (u0) is IG-optimal on 41/231 grid beliefs, while public listing (u2) is IG-optimal on 0/231 grid beliefs and is never EFE-optimal.

### Pragmatic value

C=(-2.6, 0.4, 2.2) prefers terms and bidders (o2) over qualified engagement (o1) and penalizes silence or a slow pipeline (o0). Manual list-building is the pragmatic first step from pure unmatched s0 (EFE margin 0.189) and sustains cleared terms at s2; the permissioned call converts an inferred match at s1 into terms; public listing is pragmatically dominated because its leakage erodes matched and cleared states.

### Policy reading

The intended route works the manual list (u0) from an unmatched round or cleared terms, switches to the private permissioned call (u1) once a verified match is inferred, and treats public listing (u2) as a dominated foil because visible for-sale leakage erodes the round. In the seed-0 rollout u0 and u1 split 7/5 ([0,0,0,1,0,0,1,1,0,1,0,1], max share 0.583, policy entropy 0.34), with switches driven by noisy silence/engagement/term signals across discover-verify-stage-close; u2 never appeared and is EFE-dominated on all 231 simplex-grid points. The largest action share across seeds 0-4 is 0.583.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Work the manual list = 7; u1 Invoke the permissioned call = 5; u2 List publicly for sale = 0 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.618 |
| Max single-action share | 0.583 |
| Preference gain | +0.336 |
| Mean chosen expected utility (EU) | 0.371 |
| Mean chosen information gain (IG) | 0.208 |
| Mean chosen neg-EFE | 0.578 |
| Policy entropy (normalized mean) | 0.337 |
| Belief entropy, initial → final | 0.272 → 0.709 (reduction -0.437) |
| EFE recomputation max abs error | 1.48e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.336 > 0); EFE-consistency check met (max |Δneg-EFE| 1.48e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +1.576 | +0.336 |
| Mean chosen EU (raw nats) | 0.949 | 0.371 |
| Mean chosen IG | 0.301 | 0.208 |

Per-model analysis: [`evidence/active_inference/M33.json`](../../evidence/active_inference/M33.json). Recomputed from `evidence/models/M33/extracted.json`, `evidence/models/M33/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.618–0.631 (mean 0.626); preference gain +0.336–+1.786 (mean +1.166); max action share 0.500–0.583 (mean 0.533).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 7 / 5 / 0 | 2 | 0.618 | +0.336 | 0.583 | met |
| 1 | 6 / 6 / 0 | 2 | 0.631 | +1.635 | 0.500 | met |
| 2 | 5 / 7 / 0 | 2 | 0.618 | +1.086 | 0.583 | met |
| 3 | 6 / 6 / 0 | 2 | 0.631 | +0.986 | 0.500 | met |
| 4 | 6 / 6 / 0 | 2 | 0.631 | +1.786 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Work the manual list | u1 — Invoke the permissioned call | u2 — List publicly for sale |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 158 (68.4%) | 73 (31.6%) | 0 (0.0%) |
| Best-IG grid points | 41 | 190 | 0 |
| Observed seed-0 action counts | 7 | 5 | 0 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.568); grid-optimal actions: u0 (Work the manual list), u1 (Invoke the permissioned call); observed seed-0 actions: u0 (Work the manual list), u1 (Invoke the permissioned call); unused in seed 0: u2 (List publicly for sale); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.309 | 0.070 | -0.239 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.735 | 0.619 | -0.116 |
| Preference range `max C - min C` (raw nats) | 5.100 | 4.800 | -0.300 |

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
- **Preference (`C`):** C=(-2.6, 0.4, 2.2) ranks terms and bidders (o2) above qualified investor engagement (o1) and penalizes silence or a slow pipeline (o0): o0 < o1 < o2.
- **Dynamics (`B`):** B encodes the round's staging cycle. Working the manual list (u0) slowly moves an unmatched round toward a match (0.52 to s1), mostly stays in a match (0.56 in s1) while progressing slowly (0.31 to s2), and sustains cleared terms (0.39 in s2). The permissioned call (u1) uses spread, probe-like transitions: from s0 it is mixed (0.32/0.56/0.12), from s1 it converts a match into terms (0.58 to s2), and from s2 it renews the next milestone by returning mass to s0/s1 (0.37/0.35) while keeping 0.28 in s2. Public listing (u2) leaks the for-sale signal, pushes heavily back toward s0 (0.56/0.40/0.52 from s0/s1/s2), and is never EFE-optimal.
- **Prior (`D`):** D=(0.74, 0.19, 0.07) starts with most mass on the unmatched state and meaningful uncertainty, reflecting the manual list-and-email starting point of a seed round before any verified matching call exists.
- **Key tradeoff:** Manual list-building is the pragmatic first step from an unmatched, unverified round and can sustain cleared terms, but it is slow; the permissioned call is the highest-mean-IG action, converts an inferred match into terms, and renews staging for the next milestone at the cost of relying on a matching layer that must be built. Public listing is a deliberate dominated foil: the essay treats being visibly for sale as a bad signal, and in the matrices u2 is never EFE-optimal (0/231 grid beliefs) and never IG-optimal.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unmatched round | The round is not in front of matching capital; the founder is manually building lists and waiting on emails or is invisible to investors. |
| 1 | Permissioned match in progress | Verified company information reaches matching investors through the private call; discovery, verification, and staging unfold without public exposure. |
| 2 | Capital answers at the milestone | Matching investors bid or sign standard terms when the company hits its milestone, clearing the round. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Silence or slow pipeline | Few or no responses arrive and the manual process drags on with no verified match. |
| 1 | Qualified investor engagement | Relevant investors examine the same verified company, request diligence, or stage into first-believer or lead conversations. |
| 2 | Terms and bidders | Bidders respond, a standard term sheet or self-signing SAFE appears, and the round clears. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Work the manual list | Build an investor list, send warm emails, assemble verified company data, and handle close follow-through by hand; the slow pre-2027 route that is competitive in the unmatched corner and when sustaining cleared terms. |
| 1 | Invoke the permissioned call | State what the company has and needs through a private, verified, permissioned matching call that only relevant investors see, staging first believers, leads, and multistage funds and renewing the next milestone after close. |
| 2 | List publicly for sale | Expose the raise to an open market or public listing where anyone can see the company is for sale; an illustrative dominated foil because the essay treats being visibly for sale as a bad signal that leaks and erodes the round. |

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
- The model collapses the essay's discover, verify, stage, and close workflow into three actions and three latent states and does not model individual investor agents.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims and were re-authored in v3 with model-specific A/B dynamics and v2 Active Inference terms; they are not estimates fitted to fundraising or venture data.
- Public listing (u2) is a deliberate dominated foil chosen to match the essay's claim that being visibly for sale is a bad signal: it is never EFE-optimal and never IG-optimal on the 21x21 belief simplex and is not selected on the seed-0 rollout. The model keeps the manual-list action competitive in the unmatched corner and for close follow-through as an illustrative simplification, not a claim that manual outreach matches the permissioned call.
- The horizon was extended from 8 to 12 steps in v3 to represent a full discover-verify- stage-close cycle and avoid coarse 1/8 action-share steps; seeds 0-4 were checked at horizon 12 and gamma 16, and the seed-0 trace is one seeded draw rather than a unique optimum. The Demo Day prototype figures cited in the essay (roughly 2K investors, 9K+ introductions, and 80 companies) describe the author's event and are not encoded as model parameters.
- On seed 0 the posterior belief entropy rises from 0.27 to 0.71 (and varies across seeds 0-4) because silence/engagement readouts are noisy and the horizon-1 policy does not plan beyond one step; the rising entropy is an explicit side effect rather than a claim that the founder becomes more certain.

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
