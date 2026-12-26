<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M10 — Unlocking multi-enterprise agents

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

**Model 10 (M10) — Verifiable Cross-Enterprise Delegation.** Six-panel evidence figure for the Big Idea “Unlocking multi-enterprise agents” (Christian Crowley; The Company That Learns), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M10/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Invalid or revoked authority; s1 = Ambiguous or partial authority; s2 = Verifiably authorized within limits; o0 = Verification failure; o1 = Partial or ambiguous credential; o2 = Valid delegation; u0 = Deny or require manual approval; u1 = Challenge and request fresh signed proof; u2 = Verify signed delegation and enforce limits. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M10.png) · [vector PDF](../../manuscript/figures/models_pdf/M10.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M10/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M10/simulation.json`. Numbers (M10.1)–(M10.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M10

These equations instantiate the shared family definitions for **M10: Verifiable Cross-Enterprise Delegation** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Invalid or revoked authority`; `s_1 = Ambiguous or partial authority`; `s_2 = Verifiably authorized within limits`; `o_0 = Verification failure`; `o_1 = Partial or ambiguous credential`; `o_2 = Valid delegation`; `u_0 = Deny or require manual approval`; `u_1 = Challenge and request fresh signed proof`; `u_2 = Verify signed delegation and enforce limits`

**M10.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Deny or require manual approval`, `Challenge and request fresh signed proof`, and `Verify signed delegation and enforce limits`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.878661, 0.0718905, 0.0494484)
\qquad \text{(M10.1)}
$$

**M10.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.66, 0.21, 0.13)
\qquad \text{(M10.2)}
$$

**M10.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.6, -0.2, 2.5)
\qquad \text{(M10.3)}
$$

**M10.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M10.4)}
$$

**M10.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.5, 0.28, 0.22)
\qquad \text{(M10.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Verification failure” (index 0, C = -2.600); the prior is `D = (0.6600, 0.2100, 0.1300)` and the posterior after that observation is `q0 = (0.8787, 0.0719, 0.0494)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.745. Values are copied from [`evidence/worked_examples/M10.json`](../../evidence/worked_examples/M10.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Deny or require manual approval** (selected) | (0.426, 0.425, 0.149) | (0.404, 0.313, 0.283) | -0.407 | +0.200 | -0.207 | 0.500 | 0.9996 | yes (max \|Δ\| = 2.87e-07) |
| u1 — Challenge and request fresh signed proof | (0.697, 0.195, 0.108) | (0.545, 0.200, 0.255) | -0.818 | +0.157 | -0.661 | 0.280 | 3.91e-04 | yes (max \|Δ\| = 1.88e-09) |
| u2 — Verify signed delegation and enforce limits | (0.807, 0.104, 0.090) | (0.601, 0.155, 0.244) | -0.986 | +0.111 | -0.874 | 0.220 | 1.01e-05 | yes (max \|Δ\| = 1.99e-07) |

Highest policy probability at t = 0: u0 — Deny or require manual approval, `q(π=u0) = 0.9996`, with EU = -0.407, IG = +0.200, and neg-EFE = -0.207 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Deny or require manual approval (matches highest-probability action: yes). Max |Δneg-EFE| = 2.87e-07; max |Δq(π)| = 4.02e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Deny or require manual approval”) and observation `o0` (“Verification failure”), the predicted next state is `p1 = (0.4257, 0.4249, 0.1495)`, the unnormalized update is `(0.2980, 0.0765, 0.0299)`, and the posterior is `q1 = (0.7369, 0.1891, 0.0739)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7369, 0.1891, 0.0739)`, with maximum absolute error 2.67e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The authorization gate must infer whether the presented authority is invalid or revoked (s[0]), ambiguous or partial (s[1]), or verifiably authorized within preapproved limits (s[2]), observing only noisy verification outcomes: failure (o[0]), partial or ambiguous credential (o[1]), or valid delegation (o[2]). Most revoked credentials fail verification (o[0] 0.70 in s0), but a stale credential can look valid when revocation is not queried (o[2] 0.20 in s0), and clock skew or format mismatch can make valid authority fail (o[0] 0.20 in s2), so no single readout settles authority status.

### Epistemic value

Challenges and verification checks produce evidence that separates invalid, partial, and valid authority over time: fresh-proof challenge u[1] is designed to resolve ambiguous s[1], automated verification u[2] tests revocation and scope against shared records, and manual review u[0] gathers human confirmation; exact information-gain values are recomputed from these matrices in evidence rather than assumed.

### Pragmatic value

C = (-2.6, -0.2, 2.5) prefers verified delegation o[2] over partial credentials o[1] and penalizes verification failures o[0]. Denial/manual review u[0] is the pragmatic containment move from invalid s[0], fresh-proof challenge u[1] is the pragmatic resolution move from ambiguous s[1], and automated verification u[2] is the pragmatic move from verified s[2]; the habit prior E = (0.50, 0.28, 0.22) tilts toward familiar manual approval.

### Policy reading

The intended policy is belief-contingent: contain invalid authority with denial or manual review, challenge ambiguous credentials for fresh signed proof, and verify and enforce limits automatically once authority is credible; false-valid stale credentials make premature automated acceptance the diagnostic failure, while endless manual queues stall authorized overnight work. Institutional design should pair high-assurance revocation records with graduated challenges so low-risk work can proceed while crisp limits bind. Exact seed-0 to seed-4 traces and t=0/t=1 worked values are generated in evidence/worked_examples/M10.json and the manuscript table.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Deny or require manual approval = 6; u1 Challenge and request fresh signed proof = 6; u2 Verify signed delegation and enforce limits = 0 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.631 |
| Max single-action share | 0.500 |
| Preference gain | +0.245 |
| Mean chosen expected utility (EU) | -0.002 |
| Mean chosen information gain (IG) | 0.188 |
| Mean chosen neg-EFE | 0.186 |
| Policy entropy (normalized mean) | 0.424 |
| Belief entropy, initial → final | 0.411 → 0.607 (reduction -0.196) |
| EFE recomputation max abs error | 2.87e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +0.245 > 0); EFE-consistency check met (max |Δneg-EFE| 2.87e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 2 |
| Max single-action share (behavioral criterion) | 0.917 (not met) | 0.500 (met) |
| Normalized action entropy | 0.261 | 0.631 |
| Preference gain (raw nats) | +1.348 | +0.245 |
| Mean chosen EU (raw nats) | 1.416 | -0.002 |
| Mean chosen IG | 0.242 | 0.188 |

Per-model analysis: [`evidence/active_inference/M10.json`](../../evidence/active_inference/M10.json). Recomputed from `evidence/models/M10/extracted.json`, `evidence/models/M10/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.631–0.981 (mean 0.823); preference gain +0.245–+1.520 (mean +0.780); max action share 0.417–0.667 (mean 0.533).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 6 / 6 / 0 | 2 | 0.631 | +0.245 | 0.500 | met |
| 1 | 3 / 8 / 1 | 3 | 0.750 | +1.270 | 0.667 | met |
| 2 | 5 / 4 / 3 | 3 | 0.981 | +0.445 | 0.417 | met |
| 3 | 3 / 6 / 3 | 3 | 0.946 | +0.420 | 0.500 | met |
| 4 | 4 / 7 / 1 | 3 | 0.808 | +1.520 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Deny or require manual approval | u1 — Challenge and request fresh signed proof | u2 — Verify signed delegation and enforce limits |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 91 (39.4%) | 122 (52.8%) | 18 (7.8%) |
| Best-IG grid points | 136 | 30 | 65 |
| Observed seed-0 action counts | 6 | 6 | 0 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.822); grid-optimal actions: u0 (Deny or require manual approval), u1 (Challenge and request fresh signed proof), u2 (Verify signed delegation and enforce limits); observed seed-0 actions: u0 (Deny or require manual approval), u1 (Challenge and request fresh signed proof); unused in seed 0: u2 (Verify signed delegation and enforce limits); grid-optimal actions never observed (unexercised key actions): u2 (Verify signed delegation and enforce limits); observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is policy-optimal on part of the belief simplex but unexercised at seed 0, while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.281 | 0.048 | -0.233 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.774 | 0.510 | -0.265 |
| Preference range `max C - min C` (raw nats) | 4.800 | 5.100 | +0.300 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** The receiving enterprise's authorization gate enforcing customer-granted policy and shared permission records when an inbound cross-enterprise agent requests authority to act.
- **Preference (`C`):** C = (-2.6, -0.2, 2.5) favors valid verifiable delegation: o[2] (valid delegation) is most preferred, o[1] (partial or ambiguous credential) is intermediate, and o[0] (verification failure) is least preferred.
- **Dynamics (`B`):** B encodes three distinct gate mechanisms. Deny or require manual approval u[0] safely confirms or shunts invalid authority (next s0=0.46, s1=0.42, s2=0.12 from s0), resolves ambiguous authority slowly from s1 (s2=0.42, s1=0.46, s0=0.12), and stalls verified authority from s2 so credentials expire (s0=0.26, s1=0.46, s2=0.28). Fresh-proof challenge u[1] mostly confirms invalid authority from s0 (s0=0.78, s1=0.18, s2=0.04), is the strongest route from ambiguous s1 to verified s2 (s2=0.64, s1=0.28, s0=0.08), and adds re-challenge latency at s2 (s2=0.54, s1=0.34, s0=0.12). Automated verification and enforcement u[2] rejects invalid authority from s0 (s0=0.90, s1=0.07, s2=0.03), resolves partial checks only partially from s1 (s2=0.44, s1=0.42, s0=0.14), and best maintains verified delegation at s2 (s2=0.64, s1=0.24, s0=0.12) against expiry and revocation drift.
- **Prior (`D`):** D = (0.66, 0.21, 0.13) starts mostly in invalid or revoked authority, reflecting that existing identity systems were built for one organization vouching for its own people and that inbound cross-company requests often lack complete verifiable authority, while retaining residual ambiguity and verified-delegation mass.
- **Key tradeoff:** Blocking or escalating to manual approval is safe from invalid authority but stalls valid overnight work, while fresh-proof challenges resolve ambiguity at the cost of delay and automated cryptographic verification sustains valid authority best; stale or revoked credentials can masquerade as valid, so premature acceptance is costly.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Invalid or revoked authority | The presented authority is absent, out of scope, expired, or revoked, so the requested action must not execute; superficial checks can still be fooled by stale credentials. |
| 1 | Ambiguous or partial authority | A credential or permission claim exists, or a manual fixable partial chain exists, but its scope, validity, or delegation chain across companies is uncertain or incomplete. |
| 2 | Verifiably authorized within limits | A signed delegation chain and shared permission record verify that the provider's agent holds valid authority inside preapproved limits for this action. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Verification failure | Signature, scope, expiry, or revocation checks fail, though clock skew or format mismatch can make valid authority look failed. |
| 1 | Partial or ambiguous credential | Some authority evidence exists but scope, validity, or the cross-company record is incomplete; cached attestations can also make ambiguous authority look valid. |
| 2 | Valid delegation | Authority chain, limits, and current validity are verified and consistent across organizations, though a revoked credential can look valid if revocation is not checked. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Deny or require manual approval | Block the action in a manual review queue: safe containment for invalid authority, slow resolution for ambiguous requests, but stalls verified authority and lets credentials expire. |
| 1 | Challenge and request fresh signed proof | Send an interactive challenge to the provider or issuer for fresh signed proof, scope, and revocation status; resolves ambiguity best but adds latency to valid authority. |
| 2 | Verify signed delegation and enforce limits | Run cryptographic verification of the signed delegation chain, scope, limits, and shared permission record, and enforce limits automatically; sustains verified authority best but cannot repair partial credentials. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Christian Crowley's prediction and prescription that cross-enterprise agents need verifiable delegation: who authorized an action, what limits apply, whether authority is still valid, and how authority passes from a customer to a provider's agent and on to a receiving system. The essay's motivating case is an external provider agent investigating a production incident that can read logs and propose a fix but needs approval before changing the system, with the bigger opportunity being an authorized 3 a.m. fix inside preapproved limits without waiting for a human. It points to signing, delegated authority, and shared permission records that no single company controls, and warns about agents acting on revoked authority. The model isolates the receiving gate's decision under noisy verification readouts while abstracting away specific cryptographic standards, policy languages, key-compromise recovery, and multi-party governance.

### Modeling choices

- Decision maker: the receiving enterprise's authorization gate, because the essay locates enforcement in the receiving system while the customer grants scope and the provider operates the agent.
- States s[0..2]: invalid or revoked authority, ambiguous or partial authority, and verifiably authorized within preapproved limits, matching the essay's core distinction between stale/out-of-scope authority and valid delegation.
- Observations o[0..2]: verification failure, partial or ambiguous credential, and valid delegation, because signatures, scope checks, revocation checks, and cross-company records yield exactly these practical gate readouts.
- Actions u[0..2]: deny or require manual approval, challenge for fresh signed proof, and verify signed delegation and enforce limits automatically, spanning safe containment, interactive resolution, and autonomous enforcement.
- Preference and priors: C strongly penalizes failure and rewards valid delegation, D starts mostly invalid because single-organization identity systems break across boundaries, and E favors manual approval over cryptographic automation as the familiar enterprise habit.
- Horizon 12: enough steps for challenge-response, manual queue latency, expiry, and revocation drift to appear while keeping the gate model coarse.

### Parameter rationale

- A is an authored illustrative likelihood, not fitted data: revoked authority mostly fails verification (o[0] 0.70 in s0) yet a stale credential can look valid when revocation is not queried (o[2] 0.20); ambiguous authority yields partial credentials (0.58) with a premature valid-looking readout (0.24); valid authority suffers false failures (0.20) and partial reads (0.16).
- B encodes side effects and reversals: manual review can resolve ambiguous cases slowly but stalls valid authority so credentials expire; fresh-proof challenge resolves s1 best but adds latency at s2; automated verification sustains s2 best but cannot repair partial credentials.
- C = (-2.6, -0.2, 2.5), D = (0.66, 0.21, 0.13), and E = (0.50, 0.28, 0.22) are authored stakes and priors: they encode asymmetric security cost, an inbound-request starting mix, and manual-approval habit rather than estimated loss functions.
- All probabilities are illustrative qualitative statements about false-valid risk, cross-company ambiguity, and gate mechanisms; they are never measured incidence rates or vendor benchmarks.

### Empirical anchors

- False-accept rate on revoked, expired, or out-of-scope credentials and false-reject rate on valid delegation in cross-company test traffic.
- Share of cross-enterprise agent actions resolved without manual approval, including emergency or overnight actions, versus time spent in manual review queues.
- Challenge-response latency and resolution rate for ambiguous credentials, plus revocation propagation lag between customer, provider, and receiving systems.
- Audit coverage of signed delegated authority and counts of actions attempted on invalid authority that were blocked or reversed.

### Rival explanations

- A centralized identity provider or bilateral enterprise agreement might deliver sufficient verification without shared cross-company records or blockchain-like infrastructure; this gate model is agnostic about the trust substrate.
- For low-risk actions, reputation, insurance, or post-hoc audit may be cheaper than strict pre-execution verification; the model treats every gate decision as pre-execution and may overstate verification demand.
- Many failures attributed to authority verification may instead come from compromised provider keys, misconfigured policy engines, or compromised agents; the hidden state abstracts these into invalid or ambiguous authority.
- Human approval may remain preferable for high-stakes actions even if verification is technically sound; the model represents this as a habit and latency tradeoff but does not model accountability or liability directly.

### Policy reading

For platform and security designers, the policy pattern implies a graduated gate: fail closed on clearly invalid authority, use challenges to resolve ambiguity, and reserve high-trust automated enforcement for credentials whose scope and revocation status verify against shared records. It also implies that a good gate must measure false-valid and false-failure asymmetrically and should not treat manual queues as automatically safe because expiry and latency create their own risk. These implications break down under key compromise, adversarial credential replay, or governance disputes that are not captured by three authority states; the model is an illustrative design probe, not a certification method.

### Revision conditions

- Empirical measurements of false-valid, false-reject, and revocation lag across real cross-company agent transactions should replace the illustrative A probabilities and reveal whether one ambiguity state is enough.
- If standardized delegation formats, revocation registries, or confidential-computing attestations make verification cheap and immediate, the B latency and expiry mechanisms should be revised.
- Adversarial or red-team evidence of credential replay, key compromise, or confused-deputy attacks should expand the state space beyond invalid/ambiguous/valid to include compromise and deception.
- If audits show manual approval is systematically safer or costlier than modeled, E and the manual-review transitions should be recalibrated to reflect organizational incentives and liability.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `delegation_credential_signal` | `trust` | Signed credential or shared permission record describing who authorized the action, scope limits, and validity. |
| `action_request_scope` | `state` | Description of the requested cross-enterprise action and the preapproved limits the provider agent claims. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `authorization_gate_decision` | `option` | Three-level gate outcome (deny or require manual approval, challenge and request fresh signed proof, verify signed delegation and enforce limits) passed to requesting agents and enterprise systems. |
| `enforcement_receipt` | `evidence` | Record of the verification result and applied limits that supports auditability and shared permission records across organizations. |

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

- This is a coarse 3x3x3 illustrative categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of the thesis.
- The model compresses cryptographic signing, delegated credentials, and shared permission records into verifiable-authority states and observations and does not represent any specific technical standard.
- The receiving gate is treated as a single decision maker, whereas real delegation involves customers, providers, and receiving systems as distinct parties with different information.
- In this v5 refinement, A, B, C, D, and E are hand-set illustrative priors: revoked credentials can look valid when revocation is not queried, valid authority can suffer false verification failures, and manual review can surface fixable partial chains; recorded evidence covers generated rollouts and worked examples, not measured security outcomes.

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
