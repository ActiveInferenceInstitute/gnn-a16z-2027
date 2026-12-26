<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M10 — Unlocking multi-enterprise agents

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
| Code | `M10` |
| Number | 10 |
| GNN model name | Verifiable Cross-Enterprise Delegation |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | The Company That Learns |
| Title | Unlocking multi-enterprise agents |
| Contributors | Christian Crowley |
| Contributor team | Frontier |
| Source heading | Christian Crowley, Frontier: Unlocking multi-enterprise agents |
| Source | [source anchor](https://www.a16z.news/i/229501557/christian-crowley-frontier-unlocking-multi-enterprise-agents) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 10 (M10) — Verifiable Cross-Enterprise Delegation: six-panel evidence figure](../../manuscript/figures/models/M10.png)

**Model 10 (M10) — Verifiable Cross-Enterprise Delegation.** Six-panel evidence figure for the Big Idea “Unlocking multi-enterprise agents” (Christian Crowley; The Company That Learns), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M10/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (4 action slices u0–u3; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_authority(3: revoked/ambiguous/verified) × s_revocation(2: stale_record/fresh_revocation_record); o0–o5 = joint observations over o_credential(3: verification_fail/partial_credential/valid_delegation) × o_record(2: revocation_unclear/revocation_clear); u0 = Deny or manual approval; u1 = Challenge fresh proof; u2 = Verify and enforce; u3 = Refresh revocation registry. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M10.png) · [vector PDF](../../manuscript/figures/models_pdf/M10.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M10/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M10/simulation.json`. Numbers (M10.1)–(M10.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M10

These equations instantiate the shared family definitions for **M10: Verifiable Cross-Enterprise Delegation** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_authority (Authority status, 3 levels)`; `s_revocation (Revocation record freshness, 2 levels)`; `o_credential (Credential verification readout, 3 levels)`; `o_record (Revocation record readout, 2 levels)`; `u_0 = Deny or manual approval`; `u_1 = Challenge fresh proof`; `u_2 = Verify and enforce`; `u_3 = Refresh revocation registry`

**M10.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 4 actions are `Deny or manual approval`, `Challenge fresh proof`, `Verify and enforce`, and `Refresh revocation registry`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.300036, 0.0073207, 0.566197, 0.0409959, 0.0828056, 0.0026449)
\qquad \text{(M10.1)}
$$

**M10.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.4588, 0.1612, 0.1776, 0.0624, 0.1036, 0.0364)
\qquad \text{(M10.2)}
$$

**M10.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-3.1, -2.25, -0.7, 0.15, 2, 2.85)
\qquad \text{(M10.3)}
$$

**M10.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M10.4)}
$$

**M10.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{3} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.46, 0.26, 0.18, 0.1)
\qquad \text{(M10.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o2` — “partial_credential × revocation_unclear” (index 2, C = -0.700); the prior is `D = (0.4588, 0.1612, 0.1776, 0.0624, 0.1036, 0.0364)` and the posterior after that observation is `q0 = (0.3000, 0.0073, 0.5662, 0.0410, 0.0828, 0.0026)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.774. Values are copied from [`evidence/worked_examples/M10.json`](../../evidence/worked_examples/M10.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Deny or manual approval | (0.157, 0.102, 0.249, 0.166, 0.195, 0.132) | (0.150, 0.181, 0.155, 0.158, 0.170, 0.185) | -0.089 | +0.439 | +0.351 | 0.460 | 0.0099 | yes (max \|Δ\| = 1.03e-07) |
| **u1 — Challenge fresh proof** (selected) | (0.110, 0.185, 0.086, 0.147, 0.173, 0.299) | (0.108, 0.242, 0.081, 0.152, 0.128, 0.290) | +0.170 | +0.499 | +0.670 | 0.260 | 0.9264 | yes (max \|Δ\| = 8.06e-08) |
| u2 — Verify and enforce | (0.226, 0.105, 0.215, 0.108, 0.231, 0.116) | (0.180, 0.184, 0.145, 0.126, 0.187, 0.177) | -0.176 | +0.413 | +0.238 | 0.180 | 6.40e-04 | yes (max \|Δ\| = 2.43e-08) |
| u3 — Refresh revocation registry | (0.054, 0.252, 0.055, 0.263, 0.065, 0.311) | (0.067, 0.299, 0.062, 0.210, 0.072, 0.289) | +0.078 | +0.483 | +0.561 | 0.100 | 0.0630 | yes (max \|Δ\| = 5.63e-08) |

Highest policy probability at t = 0: u1 — Challenge fresh proof, `q(π=u1) = 0.9264`, with EU = +0.170, IG = +0.499, and neg-EFE = +0.670 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Challenge fresh proof (matches highest-probability action: yes). Max |Δneg-EFE| = 1.03e-07; max |Δq(π)| = 5.67e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Challenge fresh proof”) and observation `o0` (“verification_fail × revocation_unclear”), the predicted next state is `p1 = (0.1103, 0.1850, 0.0859, 0.1475, 0.1726, 0.2987)`, the unnormalized update is `(0.0492, 0.0093, 0.0121, 0.0050, 0.0296, 0.0024)`, and the posterior is `q1 = (0.4577, 0.0867, 0.1121, 0.0461, 0.2753, 0.0222)`. PyMDP's committed `simulation.beliefs[1]` is `(0.4577, 0.0867, 0.1121, 0.0461, 0.2753, 0.0222)`, with maximum absolute error 5.28e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The authorization gate must infer the joint state of s_authority (revoked, ambiguous, verified) and s_revocation (stale_record, fresh_revocation_record) from o_credential (verification_fail, partial_credential, valid_delegation) and o_record (revocation_unclear, revocation_clear). Stale revoked credentials can appear valid (0.26) while stale records cause false failures for verified authority (0.26), so a single check cannot certify cross-company authority.

### Epistemic value

Challenges and registry refreshes produce different evidence across factors: Challenge fresh proof tests authority and pulls freshness (0.62), Refresh registry isolates s_revocation (stale->fresh 0.82), and automated verification reveals scope only conditional on existing freshness. Exact modality information gain is recomputed from the factored matrices in evidence rather than assumed.

### Pragmatic value

C_credential = (-2.6, -0.2, 2.5) and C_record = (-0.5, 0.35) reward verified delegation with clear revocation and penalize verification failure and ambiguity. Manual containment is pragmatic for revoked authority, fresh-proof challenge for ambiguity, automated enforcement for verified/fresh authority, and registry refresh when staleness dominates; E = (0.46, 0.26, 0.18, 0.10) tilts toward manual approval.

### Policy reading

The intended policy blocks or manually reviews revoked authority, challenges ambiguous claims for fresh signed proof, verifies and enforces automatically when authority and freshness are credible, and periodically refreshes shared revocation records so future checks remain accurate. Premature automated acceptance of stale valid-looking credentials or endless manual queues are diagnostic failures; exact seed traces and worked values are generated in evidence/worked_examples/M10.json and the manuscript table.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Deny or manual approval = 3; u1 Challenge fresh proof = 2; u2 Verify and enforce = 0; u3 Refresh revocation registry = 7 |
| Distinct actions (of 4, descriptive) | 3 |
| Normalized action entropy | 0.692 |
| Max single-action share | 0.583 |
| Preference gain | +0.694 |
| Mean chosen expected utility (EU) | 0.379 |
| Mean chosen information gain (IG) | 0.422 |
| Mean chosen neg-EFE | 0.802 |
| Policy entropy (normalized mean) | 0.354 |
| Belief entropy, initial → final | 0.598 → 0.551 (reduction +0.047) |
| EFE recomputation max abs error | 3.21e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.694 > 0); EFE-consistency check met (max |Δneg-EFE| 3.21e-07 ≤ 0.01); distinct-actions descriptive = 3/4 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 4) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.917 (not met) | 0.583 (met) |
| Normalized action entropy | 0.261 | 0.692 |
| Preference gain (raw nats) | +1.348 | +0.694 |
| Mean chosen EU (raw nats) | 1.416 | 0.379 |
| Mean chosen IG | 0.242 | 0.422 |

Per-model analysis: [`evidence/active_inference/M10.json`](../../evidence/active_inference/M10.json). Recomputed from `evidence/models/M10/extracted.json`, `evidence/models/M10/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.594–0.777 (mean 0.669); preference gain +0.694–+2.228 (mean +1.425); max action share 0.417–0.667 (mean 0.567).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 3 / 2 / 0 / 7 | 3 | 0.692 | +0.694 | 0.583 | met |
| 1 | 1 / 3 / 0 / 8 | 3 | 0.594 | +1.957 | 0.667 | met |
| 2 | 3 / 5 / 0 / 4 | 3 | 0.777 | +1.011 | 0.417 | met |
| 3 | 1 / 4 / 0 / 7 | 3 | 0.640 | +1.236 | 0.583 | met |
| 4 | 1 / 4 / 0 / 7 | 3 | 0.640 | +2.228 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Deny or manual approval | u1 — Challenge fresh proof | u2 — Verify and enforce | u3 — Refresh revocation registry |
| --- | ---: | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 33 (14.3%) | 91 (39.4%) | 0 (0.0%) | 107 (46.3%) |
| Best-IG grid points | 63 | 94 | 73 | 1 |
| Observed seed-0 action counts | 3 | 2 | 0 | 7 |

`n_optimal_actions = 3/4` (normalized simplex action entropy 0.722); grid-optimal actions: u0 (Deny or manual approval), u1 (Challenge fresh proof), u3 (Refresh revocation registry); observed seed-0 actions: u0 (Deny or manual approval), u1 (Challenge fresh proof), u3 (Refresh revocation registry); unused in seed 0: u2 (Verify and enforce); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 3 of 4 actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.281 | 0.117 | -0.164 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.774 | 0.585 | -0.189 |
| Preference range `max C - min C` (raw nats) | 4.800 | 5.950 | +1.150 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Recorded criteria were not met under 1 of 7 seed-0 one-factor perturbations:

- `c_scale_0.5`: lost `preference_gain` (action counts `3 / 7 / 1 / 1`, distinct actions 4, max share 0.583, preference gain -0.090).

The other 6 perturbation(s) preserved the recorded criteria. This is a selected one-factor fragility screen, not a global sensitivity analysis or posterior predictive check; see [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

As agents act across company boundaries, enterprises will need a shared way to verify who authorized an action, what limits apply, and whether authority is still valid; whoever makes cross-enterprise delegation verifiable will unlock work businesses are still unwilling to hand over to agents.

### Request or prediction

Christian Crowley predicts that in 2027 enterprises will need verifiable delegation for multi-enterprise agents, and that products fitting existing enterprise systems by using signing, delegated authority, and shared permission records will make verifiable delegation a foundational layer of enterprise AI.

### Source excerpt

> Whoever makes delegation verifiable across company boundaries will unlock the work businesses are still unwilling to hand over.

Source: [Christian Crowley, Frontier: Unlocking multi-enterprise agents](https://www.a16z.news/i/229501557/christian-crowley-frontier-unlocking-multi-enterprise-agents) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Agents abstract who does the work, so a request may come from a customer, a provider, or software acting on its own across company boundaries.
2. Existing identity systems were built for one organization vouching for its own people and break down when authority passes between companies and on to software.
3. The customer grants a precise level of authority, the provider operates the agent, and the receiving system enforces the limits.
4. Cryptographic signing, delegated authority, and shared permission records let independent organizations verify permissions and validity without one company controlling the record.
5. With verifiable delegation, receiving systems can let agents ship authorized fixes within preapproved limits, even at 3 a.m., instead of waiting for a human approval.

### Bottleneck

A consistent cross-company way to verify agent permissions, scope limits, and validity that fits existing enterprise systems, especially before the first enterprise agents act on authority that should have been revoked.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** The receiving enterprise's authorization gate enforcing customer-granted policy and shared permission records when an inbound cross-enterprise provider agent requests authority to act.
- **Preference (`C`, modality log-preferences):** C_credential = (-2.6, -0.2, 2.5) strongly prefers valid_delegation over partial_credential over verification_fail, and C_record = (-0.5, 0.35) penalizes unclear revocation records and rewards clear ones; composed C sums both modality vectors.
- **Dynamics (`B`, factor transitions):** B_authority (4 action slices of 3x3) and B_revocation (4 slices of 2x2) encode distinct gate mechanisms. Deny/manual approval u[0] keeps revoked at revoked (0.56) and resolves ambiguous to verified only 0.44 but stalls verified (verified->ambiguous 0.50); Challenge fresh proof u[1] resolves ambiguous->verified 0.68 and pulls freshness 0.62; Verify and enforce u[2] sustains verified 0.72 but only partially resolves ambiguous (0.46) and does not refresh stale records (0.30); Refresh registry u[3] turns stale records fresh 0.82 and clarifies ambiguity (0.48) without validating revoked authority (revoked stays revoked 0.78).
- **Prior (`D`, factor priors):** D_authority = (0.62, 0.24, 0.14) starts mostly revoked or ambiguous, reflecting single-organization identity systems breaking across company boundaries, and D_revocation = (0.74, 0.26) starts mostly stale because cross-company revocation propagation lags.
- **Habit (`E`, action prior):** E = (0.46, 0.26, 0.18, 0.10) over manual approval, fresh-proof challenge, automated verification, and registry refresh favors familiar manual denial/approval and under-weights shared-record maintenance.
- **Key tradeoff:** Manual denial and fresh-proof challenges contain false-valid risk but add queue or round-trip latency, automated verification sustains authorized 3 a.m. actions only when revocation records are fresh, and refreshing shared records is a slow infrastructure investment whose benefit appears in later gate decisions.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_authority` | Authority status | 3 | revoked / ambiguous / verified | Whether the presented cross-enterprise authority is invalid or revoked, ambiguous or partial, or verifiably authorized within preapproved limits. |
| 1 | `s_revocation` | Revocation record freshness | 2 | stale_record / fresh_revocation_record | Whether the receiving gate's view of the shared revocation and permission record is stale or freshly synchronized with the issuer and customer. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_credential` | Credential verification readout | 3 | verification_fail / partial_credential / valid_delegation | Observed result of signature, scope, expiry, and delegation checks on the presented credential. |
| 1 | `o_record` | Revocation record readout | 2 | revocation_unclear / revocation_clear | Observed status of the shared revocation record: unclear/stale or clearly resolved for the presented credential. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Signed delegation chain | `instrument` | Customer-granted, provider-operated signed scope and limits that the receiving system verifies before executing a cross-enterprise agent action. | Primary evidence for s_authority via o_credential and A_credential; target of Verify and enforce u[2]. |
| Shared revocation registry | `institution` | Cross-company permission and revocation record not controlled by any single firm, meant to prevent revoked authority from passing as valid. | State factor s_revocation, modality o_record, and action u[3] Refresh revocation registry with its factor transition. |
| 3 a.m. preapproved scope | `threshold` | Autonomous overnight fix allowed only when scope, limits, and validity verify inside preapproved bounds without waiting for a human. | High preference in C_credential valid_delegation (2.5) and fast maintenance under u[2] Verify and enforce. |
| Manual approval queue | `constraint` | Human review that safely blocks suspicious actions but introduces delay and lets time-sensitive credentials expire. | Action u[0] Deny or manual approval and its slow B_authority/B_revocation transitions (verified->ambiguous 0.50). |
| Revocation propagation lag | `state_mechanism` | Delay between revocation at the customer or issuer and freshness at the receiving gate, making stale records dangerous. | Factor s_revocation=stale_record, A_credential false-valid entries (o_credential valid 0.26 for revoked/stale), and o_record unclear readouts. |
| Clock-skew false failure | `observation_signal` | Format or clock mismatch can make a valid signed credential fail or look partial at a cross-company gate. | A_credential verification_fail probabilities in verified states (0.26 stale, 0.10 fresh) and noisy o_record readouts. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Deny or manual approval | Block the action and queue a human reviewer; safe containment for invalid authority but slow and stalls valid overnight work. |
| 1 | Challenge fresh proof | Send an interactive challenge to the provider or issuer for fresh signed proof, scope, and revocation status; resolves ambiguity at the cost of latency. |
| 2 | Verify and enforce | Automated cryptographic verification of the delegation chain, scope, limits, and shared permission record with immediate enforcement. |
| 3 | Refresh revocation registry | Synchronize and update the shared cross-company revocation and permission record so later gate checks observe fresher status. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Christian Crowley's prediction and prescription that cross-enterprise agents need verifiable delegation: who authorized an action, what limits apply, whether authority is still valid, and how authority passes from customer to provider's agent and on to a receiving system. The essay's case is an external provider agent investigating a production incident that can read logs and propose a fix but needs approval to change the system, with the bigger opportunity being an authorized 3 a.m. fix inside preapproved limits without waiting for a human; it points to signing, delegated authority, and shared permission records no single company controls, and warns about agents acting on revoked authority. The factored model separates authority validity from revocation-record freshness to capture that enforcement depends on both, while abstracting specific cryptographic standards, key compromise, and governance disputes.

### Modeling choices

- Decision maker is the receiving enterprise's authorization gate, because the essay locates enforcement in the receiving system while customer grants scope and provider operates the agent.
- State factors separate s_authority (revoked, ambiguous, verified) from s_revocation (stale_record, fresh_revocation_record), because a valid credential can fail or a revoked one pass depending on revocation-record freshness.
- Observation modalities separate o_credential (verification_fail, partial_credential, valid_delegation) from o_record (revocation_unclear, revocation_clear), reflecting distinct signature/scope checks and shared-record readouts.
- Four actions (Deny or manual approval, Challenge fresh proof, Verify and enforce, Refresh revocation registry) span containment, interactive resolution, automated enforcement, and infrastructure maintenance.
- C_credential and C_record encode asymmetric security stakes and record clarity; D_authority/D_revocation start mostly revoked and stale; E favors manual approval; horizon 12 lets challenge latency and expiry appear.
- Factoring authority from revocation freshness makes explicit why automated verification can be right for verified/fresh authority yet dangerous under stale records, and why registry refresh is an action rather than a passive check; it remains an illustrative model.

### Parameter rationale

- A_credential and A_record are authored illustrative priors, never fitted security rates: revoked/stale credentials falsely look valid 0.26, verified/fresh authority yields valid_delegation 0.78, and stale records are unclear even for verified authority 0.66.
- B_authority and B_revocation encode mechanisms and side effects: manual approval stalls verified authority (verified->ambiguous 0.50), challenge resolves ambiguity (0.68) and pulls freshness (0.62), automated verification sustains verified 0.72 but does not refresh stale records (0.30), and registry refresh turns stale records fresh 0.82.
- C_credential = (-2.6, -0.2, 2.5) and C_record = (-0.5, 0.35) are authored stakes reflecting costly security failure and valuable valid delegation/clear records, not measured loss functions.
- D_authority = (0.62, 0.24, 0.14), D_revocation = (0.74, 0.26), and E = (0.46, 0.26, 0.18, 0.10) are authored starting and habit priors, not measured enterprise incidence; all probabilities are qualitative illustrations.

### Empirical anchors

- False-accept rate on revoked/out-of-scope credentials and false-reject rate on valid delegation in cross-company test traffic, stratified by revocation-record freshness.
- Share of cross-enterprise agent actions resolved without manual approval, challenge-response latency and resolution rate, and revocation propagation lag between organizations.
- Manual review queue time and expiry rate for verified credentials, and registry synchronization latency after refresh actions.
- Audit coverage of signed delegation and counts of blocked or reversed actions attempted on invalid authority.

### Rival explanations

- A centralized identity provider or bilateral enterprise agreements might deliver sufficient verification without shared cross-company records; the gate model is agnostic about trust substrate.
- For low-risk actions reputation, insurance, or post-hoc audit may be cheaper than pre-execution verification; the model treats all decisions as pre-execution and may overstate verification demand.
- Failures attributed to authority verification may instead come from compromised provider keys or policy-engine bugs; the hidden states abstract these into authority and revocation states.
- Human approval may remain preferable for high-stakes actions even with sound verification; the model captures this as habit/latency tradeoff but omits accountability and liability directly.

### Policy reading

For platform and security designers, the factored model implies a graduated gate plus explicit registry maintenance: fail closed on revoked authority, challenge ambiguous credentials, reserve automated enforcement for verified authority with fresh revocation records, and fund shared-record synchronization because stale records make both false-valid and false-failure errors more likely. It also implies measuring false-accept and false-reject asymmetrically and not treating manual queues as automatically safe. These implications break down under key compromise, adversarial replay, or governance disputes not captured by the two factors; the model is an illustrative design probe, not certification.

### Revision conditions

- Empirical measurements of false-valid, false-reject, and revocation lag across real cross-company transactions should replace A_credential/A_record probabilities and test whether two factors suffice.
- If standardized delegation formats, revocation registries, or confidential attestations make verification and refresh cheap, revise B_authority/B_revocation latency and refresh transitions.
- Adversarial evidence of key compromise, credential replay, or confused-deputy attacks should add compromise/deception states beyond authority and revocation freshness.
- If audits show manual approval systematically safer or costlier than modeled, recalibrate u[0] transitions, E, and the stakes in C_credential/C_record.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `delegation_credential_signal` | `trust` | Observation of o_credential and o_record: signed delegation chain, requested action scope, and shared revocation-record clarity for the inbound agent request. |
| `action_request_scope` | `state` | Observation of the requested cross-enterprise action and preapproved limit scope that the provider agent claims. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `authorization_gate_decision` | `option` | Chosen gate action across Deny or manual approval, Challenge fresh proof, Verify and enforce, and Refresh revocation registry for requesting agents and enterprise systems. |
| `enforcement_receipt` | `evidence` | Record of credential and revocation verification results that supports auditability and shared permission records across organizations. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Cross-enterprise agent actions are verified and executed inside preapproved limits without manual approval, including in emergencies, and revoked or out-of-scope authority is reliably blocked.
- **Failure signal:** Agents act on expired or revoked authority, or enterprises keep routing every cross-company agent action through slow manual approval because verification cannot fit existing systems.
- **Observable metrics:**
  - share of cross-enterprise agent actions resolved without manual approval
  - rate of actions taken on revoked or out-of-scope authority
  - time to authorize a cross-company action
  - share of delegations with verifiable scope and validity

## Assumptions and limits

- This is an illustrative factored categorical POMDP with two state factors (3x2 joint states) and two observation modalities (3x2 joint observations); it is not an empirical forecast, not a 3x3x3 model, and not a test of the thesis.
- Factorized B transitions assume authority status and revocation-record freshness evolve conditionally independently given action; real cross-company trust, key compromise, and governance coupling are richer.
- The model compresses cryptographic signing, delegated credentials, and shared records into two factors and does not represent any specific technical standard or liability regime.
- All A/B/C/D/E values are authored illustrative priors, not fitted security or market probabilities; recorded evidence covers generated rollouts and worked examples, not measured security outcomes.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M10/extracted.json`](../../evidence/models/M10/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M10/simulation.json`](../../evidence/models/M10/simulation.json)
- Model evidence summary: [`evidence/models/M10/summary.json`](../../evidence/models/M10/summary.json)
- Active-inference analysis: [`evidence/active_inference/M10.json`](../../evidence/active_inference/M10.json)
- Worked two-step example: [`evidence/worked_examples/M10.json`](../../evidence/worked_examples/M10.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
