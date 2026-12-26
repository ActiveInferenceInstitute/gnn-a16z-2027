<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M33 — The fundraise becomes a function call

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

**Model 33 (M33) — Permissioned Seed-Round Matching.** Six-panel evidence figure for the Big Idea “The fundraise becomes a function call” (Andrew Lee; The New Founder Class), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M33/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_round(3: Unmatched/invisible/Permissioned match staging/Cleared terms/bidders) × s_verification(2: Unverified profile/System-verified data); o0–o5 = joint observations over o_market(3: Silence/slow pipeline/Qualified investor engagement/Terms and bidders) × o_evidence(2: Proxy/résumé claims/Connected-system verification); u0 = Work manual list & close; u1 = Invoke permissioned call; u2 = List publicly for sale. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M33.png) · [vector PDF](../../manuscript/figures/models_pdf/M33.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M33/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M33/simulation.json`. Numbers (M33.1)–(M33.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M33

These equations instantiate the shared family definitions for **M33: Permissioned Seed-Round Matching** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_round (Round matching stage, 3 levels)`; `s_verification (Verification depth, 2 levels)`; `o_market (Market response, 3 levels)`; `o_evidence (Evidence provenance, 2 levels)`; `u_0 = Work manual list & close`; `u_1 = Invoke permissioned call`; `u_2 = List publicly for sale`

**M33.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Work manual list & close`, `Invoke permissioned call`, and `List publicly for sale`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.305924, 0.551979, 0.0664835, 0.0564785, 0.014059, 0.00507567)
\qquad \text{(M33.1)}
$$

**M33.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.5616, 0.1584, 0.1482, 0.0418, 0.0702, 0.0198)
\qquad \text{(M33.2)}
$$

**M33.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-3.1, -1.3, -0.2, 1.6, 1.2, 3)
\qquad \text{(M33.3)}
$$

**M33.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M33.4)}
$$

**M33.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.6, 0.28, 0.12)
\qquad \text{(M33.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Silence/slow pipeline × Connected-system verification” (index 1, C = -1.300); the prior is `D = (0.5616, 0.1584, 0.1482, 0.0418, 0.0702, 0.0198)` and the posterior after that observation is `q0 = (0.3059, 0.5520, 0.0665, 0.0565, 0.0141, 0.0051)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -1.069. Values are copied from [`evidence/worked_examples/M33.json`](../../evidence/worked_examples/M33.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Work manual list & close | (0.193, 0.230, 0.186, 0.212, 0.090, 0.089) | (0.204, 0.197, 0.158, 0.243, 0.070, 0.127) | -0.067 | +0.522 | +0.455 | 0.600 | 3.41e-05 | yes (max \|Δ\| = 6.11e-08) |
| **u1 — Invoke permissioned call** (selected) | (0.039, 0.180, 0.103, 0.468, 0.039, 0.169) | (0.082, 0.207, 0.091, 0.382, 0.038, 0.200) | +0.718 | +0.428 | +1.146 | 0.280 | 1.0000 | yes (max \|Δ\| = 3.09e-07) |
| u2 — List publicly for sale | (0.231, 0.160, 0.212, 0.147, 0.147, 0.103) | (0.235, 0.155, 0.183, 0.193, 0.098, 0.136) | -0.133 | +0.532 | +0.399 | 0.120 | 2.77e-06 | yes (max \|Δ\| = 9.55e-08) |

Highest policy probability at t = 0: u1 — Invoke permissioned call, `q(π=u1) = 1.0000`, with EU = +0.718, IG = +0.428, and neg-EFE = +1.146 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Invoke permissioned call (matches highest-probability action: yes). Max |Δneg-EFE| = 3.09e-07; max |Δq(π)| = 1.14e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Invoke permissioned call”) and observation `o0` (“Silence/slow pipeline × Proxy/résumé claims”), the predicted next state is `p1 = (0.0395, 0.1805, 0.1031, 0.4685, 0.0392, 0.1692)`, the unnormalized update is `(0.0236, 0.0105, 0.0364, 0.0082, 0.0027, 0.0003)`, and the posterior is `q1 = (0.2891, 0.1281, 0.4451, 0.1009, 0.0336, 0.0033)`. PyMDP's committed `simulation.beliefs[1]` is `(0.2891, 0.1281, 0.4451, 0.1009, 0.0336, 0.0033)`, with maximum absolute error 5.19e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The founder observes two modalities: o_market (silence/slow pipeline, qualified engagement, terms and bidders) and o_evidence (proxy/résumé claims vs connected-system verification), while the hidden factors are s_round (Unmatched/invisible, Permissioned match staging, Cleared terms/bidders) and s_verification (Unverified profile, System-verified data). Privacy makes staging+verified emit silence 0.22, slow manual emails emit engagement 0.26 from unmatched+unverified, and cleared terms with signing delays emit engagement 0.18, so both stage and verification must be inferred.

### Epistemic value

Splitting evidence provenance from market response makes verification depth directly informative: A_evidence separates connected verification (0.90–0.96) from proxy claims (0.70–0.88) across all round stages. The permissioned call raises verification (0.72 unverified→verified) and spreads round predictions across staging and cleared states, while public listing spreads stage widely but degrades verification. At the prior D the one-step policy posterior is u1 permissioned call ≈1.00, u0/u2 ≈0.00.

### Pragmatic value

Joint preference sums C_market=(-2.2, 0.7, 2.1) and C_evidence=(-0.9, 0.9), so terms with verified data is best (+3.0), qualified engagement with verified data (+1.6) beats proxy-only engagement (-0.2), and silence with proxy claims is worst (-3.1). u1 verifies and stages; u0 converts staging to cleared and sustains cleared terms; u2 leaks stage and degrades verification.

### Policy reading

Design intent: invoke the permissioned call (u1) while unmatched or staging and evidence is unverified, use manual close work (u0) when terms and bidders need a signer or cleared terms need sustaining, and treat public listing (u2) as leakage-heavy except possibly in a narrow unmatched corner. On seed 0 the policy realizes action trace 110101110011 with observation trace 105451135313, counts u0=4, u1=8, u2=0 (max share 0.667, preference gain +1.627, mean chosen IG 0.470). All seeds 0–4 pass thresholds; implications break down if verification or private calls are not trusted or if public listing does not carry adverse signal.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Work manual list & close = 4; u1 Invoke permissioned call = 8; u2 List publicly for sale = 0 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.579 |
| Max single-action share | 0.667 |
| Preference gain | +1.627 |
| Mean chosen expected utility (EU) | 1.138 |
| Mean chosen information gain (IG) | 0.470 |
| Mean chosen neg-EFE | 1.608 |
| Policy entropy (normalized mean) | 0.196 |
| Belief entropy, initial → final | 0.625 → 0.518 (reduction +0.107) |
| EFE recomputation max abs error | 3.09e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.667 ≤ 0.8); preference-gain check met (PG +1.627 > 0); EFE-consistency check met (max |Δneg-EFE| 3.09e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +1.576 | +1.627 |
| Mean chosen EU (raw nats) | 0.949 | 1.138 |
| Mean chosen IG | 0.301 | 0.470 |

Per-model analysis: [`evidence/active_inference/M33.json`](../../evidence/active_inference/M33.json). Recomputed from `evidence/models/M33/extracted.json`, `evidence/models/M33/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.512–0.618 (mean 0.568); preference gain +1.627–+3.185 (mean +2.194); max action share 0.583–0.750 (mean 0.667).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 4 / 8 / 0 | 2 | 0.579 | +1.627 | 0.667 | met |
| 1 | 5 / 7 / 0 | 2 | 0.618 | +2.469 | 0.583 | met |
| 2 | 3 / 9 / 0 | 2 | 0.512 | +1.994 | 0.750 | met |
| 3 | 3 / 9 / 0 | 2 | 0.512 | +1.694 | 0.750 | met |
| 4 | 7 / 5 / 0 | 2 | 0.618 | +3.185 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Work manual list & close | u1 — Invoke permissioned call | u2 — List publicly for sale |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 12 (5.2%) | 219 (94.8%) | 0 (0.0%) |
| Best-IG grid points | 192 | 26 | 13 |
| Observed seed-0 action counts | 4 | 8 | 0 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.186); grid-optimal actions: u0 (Work manual list & close), u1 (Invoke permissioned call); observed seed-0 actions: u0 (Work manual list & close), u1 (Invoke permissioned call); unused in seed 0: u2 (List publicly for sale); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 2 of 3 actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.309 | 0.267 | -0.042 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.735 | 0.695 | -0.040 |
| Preference range `max C - min C` (raw nats) | 5.100 | 6.100 | +1.000 |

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

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** Founder of a seed-stage company choosing how to bring her round to market: work the manual list and close follow-through, invoke the private verified permissioned matching call, or list publicly for sale (an illustrative dominated foil).
- **Preference (`C`, modality log-preferences):** C_market=(-2.2, 0.7, 2.1) ranks terms and bidders above qualified engagement above silence; C_evidence=(-0.9, 0.9) favors connected-system verification over proxy claims. Jointly, terms with verified data is best (+3.0), silence with proxy claims worst (-3.1), and qualified engagement with verified data (+1.6) beats qualified engagement with unverified claims (-0.2).
- **Dynamics (`B`, factor transitions):** B_round[u, next, prev] rows next state: u0 manual ((0.48,0.08,0.06),(0.40,0.40,0.30),(0.12,0.52,0.64)); u1 permissioned ((0.24,0.08,0.22),(0.60,0.40,0.40),(0.16,0.52,0.38)); u2 public ((0.38,0.48,0.30),(0.36,0.34,0.46),(0.26,0.18,0.24)). B_verification[u] (rows next unverified/verified, cols previous): u0 ((0.80,0.26),(0.20,0.74)); u1 ((0.28,0.12),(0.72,0.88)); u2 ((0.86,0.42),(0.14,0.58)). The permissioned call moves unmatched→staging 0.60 and verifies unverified data 0.72 but from cleared terms renews the next milestone by returning to staging 0.40; manual close and permissioned staging both clear terms at 0.52 from staging while manual sustains cleared terms at 0.64; public listing leaks staging→unmatched 0.48 and cleared→unmatched 0.30 and degrades verified data 0.42.
- **Prior (`D`, factor priors):** D_round=(0.72, 0.19, 0.09) and D_verification=(0.78, 0.22) start mostly unmatched with unverified data, matching a founder who begins with a manual list and emails before any connected data or permissioned call exists.
- **Habit (`E`, action prior):** E=(0.60, 0.28, 0.12) reflects the entrenched habit of manual list-building and email outreach, with permissioned calls second and public listing least habitual.
- **Key tradeoff:** Manual list work is slow for discovery from unmatched rounds (0.48 stays unmatched) but provides close follow-through and signing that sustains cleared terms (0.64) and clears staging at 0.52. The permissioned call is the discovery and verification engine (unmatched→staging 0.60; unverified→verified 0.72) and renews the next milestone, but private staging often looks silent (A_market silence 0.22 at staging+verified) and repeated calls at cleared terms can churn stage. Public listing broadcasts noisily but leaks for-sale weakness, pushing staging back to unmatched 0.48 and degrading verification. The founder must infer both round stage and verification depth from separate modalities.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_round` | Round matching stage | 3 | Unmatched/invisible / Permissioned match staging / Cleared terms/bidders | Whether the seed round is invisible to matching capital, being staged privately through the verified permissioned call, or answered with terms and bidders at a milestone. |
| 1 | `s_verification` | Verification depth | 2 | Unverified profile / System-verified data | Whether the company is still represented by unverified profile claims or has connected billing, bank, cap-table, repository, and usage data once. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_market` | Market response | 3 | Silence/slow pipeline / Qualified investor engagement / Terms and bidders | Delayed market readout: silence or slow manual pipeline, qualified investor engagement, or terms and bidders at a milestone; private staging often looks silent. |
| 1 | `o_evidence` | Evidence provenance | 2 | Proxy/résumé claims / Connected-system verification | Whether the observed company evidence looks like proxy or résumé claims or like connected-system verified numbers. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Private permissioned call | `action_lever` | A private, verified, permissioned matching call that joins a verified company to relevant investors while remaining invisible to outsiders. | Action u1; B_round moves unmatched to staging 0.60 and B_verification moves unverified to verified 0.72. |
| Privacy-induced false silence | `observation_signal` | Because the call is private and permissioned, an actively staging match often produces no visible market noise. | A_market emits silence o0 with 0.42 at staging+unverified and 0.22 at staging+verified, while A_evidence still reads connected-system verification 0.92. |
| Connect-once data layer | `instrument` | Founder connects billing, bank, cap table, repositories, hiring pages, and usage once so nobody asks whether the number is true. | State factor s_verification; B_verification under u1 retains verified data at 0.88 and converts unverified to verified at 0.72. |
| Public for-sale leakage | `failure_mode` | Open listing makes the company visibly for sale, attracting noisy bids while eroding matched and cleared rounds. | Action u2; B_round sends staging to unmatched 0.48 and cleared to unmatched 0.30 with only 0.24 staying cleared; B_verification degrades verified to unverified at 0.42. |
| Person who signs | `constraint` | Standard terms, a self-signing SAFE, and close follow-through still require a person to sign, maintaining manual close work as essential. | Action u0; B_round from staging clears at 0.52 and from cleared sustains cleared at 0.64; u1 clearing from staging is also 0.52. |
| Milestone Wednesday refresh | `feedback` | A company that hits its milestone on Tuesday can get bidders on Wednesday; after close, the next milestone triggers a renewed call. | B_round under u1 from cleared returns to staging 0.40 and unmatched 0.22 while keeping cleared 0.38; A_market rewards cleared+verified with terms 0.78. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Work manual list & close | Build an investor list, send warm emails, and handle diligence and close follow-through and signing by hand; slow for discovery from unmatched rounds but important for closing and sustaining cleared terms. |
| 1 | Invoke permissioned call | State what the company has and needs through a private, verified, permissioned matching call that stages matching investors and renews at the next milestone. |
| 2 | List publicly for sale | Expose the raise to an open listing where the company is visibly for sale; noisy broadcast can generate activity but leaks a bad signal and erodes matched and cleared rounds. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Andrew Lee’s argument that seed fundraising shifts from a manual months-long list-and-email process toward a private, verified, permissioned call where founders state what they have and need and capital answers. The source describes discover, verify (connect billing, bank, and cap table once), stage (first believer, seed lead, and multistage fund see the same verified company the same day), and close (standard terms, a self-signing SAFE, and a person who signs), notes that the call is private and permissioned rather than a public listing because being visibly for sale is a bad signal, and mentions a milestone on Tuesday producing bidders on Wednesday. The factored model represents founder route choice over round stage and verification depth with separate market-response and evidence-provenance modalities; it abstracts away investor-side ranking, protocol/API mechanics, term bargaining, and individual investor agents.

### Modeling choices

- The founder is the decision maker because the essay addresses how founders choose to raise, while investors appear as noisy market responses realized through the observation modalities.
- Two state factors separate round matching stage (Unmatched, Permissioned staging, Cleared terms) from verification depth (Unverified profile vs System-verified data), because the essay treats connected data as a reusable foundation distinct from staging.
- Two observation modalities separate market response (silence, qualified engagement, terms) from evidence provenance (proxy claims vs connected verification), capturing privacy-induced false silence and making verification inferable.
- Three actions—manual list and close, permissioned call, and public listing—match the old workflow, the new call, and the listing the essay explicitly rejects; C_market/C_evidence reward terms plus verified data; D and E encode the manual, unverified starting habit.
- Joint state and observation spaces each have six combinations, keeping the model small enough to inspect while representing round stage and verification separately; horizon 12 covers discover-verify-stage-close plus milestone refresh.

### Parameter rationale

- All parameters are authored illustrative priors, not fitted estimates. A_market keeps staging private (silence 0.22 at staging+verified, 0.42 at staging+unverified) and makes terms+verified decisive (0.78); A_evidence makes connected verification readable at 0.90–0.96 versus proxy claims at 0.70–0.88.
- B_round encodes slow manual discovery (0.48 stay unmatched from unmatched) and strong close/sustain (0.52 staging→cleared, 0.64 cleared retention), permissioned staging (0.60 unmatched→staging, 0.52 staging→cleared) with milestone renewal from cleared (0.40 staging, 0.22 unmatched), and public-listing leakage (0.48 staging→unmatched, 0.30 cleared→unmatched). B_verification encodes connect-once verification under u1 (0.72 unverified→verified, 0.88 retention) and degradation under public listing (0.42 verified→unverified).
- C_market=(-2.2, 0.7, 2.1), C_evidence=(-0.9, 0.9), D_round=(0.72, 0.19, 0.09), D_verification=(0.78, 0.22), and E=(0.60, 0.28, 0.12) are authored priors for stakes, the manual unverified start, and the manual habit.
- Horizon 12 and gamma 16 are interface conventions; Demo Day figures cited in the essay are context, not model parameters.

### Empirical anchors

- Time from first investor contact to qualified conversations, term sheets, and signed documents for founders using manual outreach versus private matching channels, measured from fundraising CRM or platform logs.
- Response and conversion rates when verified company data (billing, bank, cap-table, usage) is connected once versus shared piecemeal, and whether qualified engagement predicts term sheets.
- Leakage or negative-selection indicators when a raise becomes publicly visible compared with private permissioned matching, such as bidder quality, renegotiation frequency, or withdrawal rates.
- Milestone-to-response latency in days between a verifiable company update and new investor engagement or bids.

### Rival explanations

- A relationship-finance account says fundraising remains driven mainly by warm introductions and partner judgment, with software only speeding logistics; the model lets manual and permissioned routes compete but cannot separate network access from verification quality.
- An adverse-selection account says public listing is bad mainly because it signals weak bargaining position rather than because of leakage dynamics; the model represents listing as stage erosion plus evidence degradation and noise.
- A market-structure account attributes outcomes to investor concentration and terms rather than discovery costs; investor theses, pricing, and term bargaining are abstracted.

### Policy reading

Contingent policies imply founders should invoke the private permissioned call while unmatched or staging and evidence unverified, use manual close work when terms need a signer or cleared terms need sustaining, and avoid public listing except possibly in a narrow unmatched corner. For platforms this supports private verified routing and close tooling rather than open for-sale boards. Implications break down if investors distrust private calls, if public listing does not erode terms, or if manual relationships dominate verification.

### Revision conditions

- If founders using private verified matching still rely on manual close work and get outcomes similar to public listing, the B_round and B_verification priors for u0, u1, and u2 should be revised.
- If public listings do not lower bid quality or increase renegotiation once verified metrics are attached, the leakage and evidence-degradation terms for u2 should be weakened.
- If investor-thesis matching rather than verification is the binding constraint, add an explicit investor-match factor and separate verification from staging.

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

- This is an illustrative factored categorical POMDP (2 state factors, 2 observation modalities, 3 actions, 6 joint states and 6 joint observations), not an empirical forecast or fundraising outcome study.
- The model collapses discover, verify, stage, and close into three actions and does not represent individual investor agents, protocol APIs, verification failures, or term bargaining.
- All matrix entries are authored illustrative priors encoding the essay’s qualitative mechanisms; they are not fitted to fundraising or venture data.
- Public listing (u2) is not a universal dummy foil: it has noisy broadcast information but its leakage erodes stage and verification; manual work (u0) remains competitive for close and sustain.
- Seeds 0–4 are checked at horizon 12 and gamma 16; seed-0 traces are one illustrative draw; worked t=0/t=1 values are generated from the committed factorized matrices in evidence.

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
