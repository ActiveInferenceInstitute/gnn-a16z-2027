<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M10 — Unlocking multi-enterprise agents

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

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

![Model 10 (M10) — Verifiable Cross-Enterprise Delegation](../../manuscript/figures/models/M10.png)

[Figure file](../../manuscript/figures/models/M10.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The authorization gate must infer whether the presented authority is invalid or revoked (s[0]), ambiguous or partial (s[1]), or verifiably authorized within limits (s[2]), observing only noisy verification outcomes: verification failure (o[0]), a partial or ambiguous credential (o[1]), or valid delegation (o[2]). Evidence can be missing, stale, or only partially presented across company boundaries, so the true authority status is uncertain.

### Epistemic value

Verification checks and requests for complete credentials produce observations that separate stale or out-of-scope authority from genuinely delegated authority. Information gain IG(u)=I(S';O) rewards clarification that reduces ambiguity, while accepting self-reported authority produces little resolving evidence and risks treating an unverified claim as authorized.

### Pragmatic value

C prefers valid delegation o[2] over ambiguous credentials o[1] and verification failure o[0]. Denying or requesting proof u[0] moves invalid s[0] toward resolvable ambiguity s[1], and cryptographic verification u[2] moves ambiguous s[1] to verified s[2] and maintains s[2], while accepting self-report u[1] cannot reach preferred observations reliably.

### Policy reading

A reader should expect the gate to deny or require manual approval while belief is concentrated on invalid s[0], then switch to verifying signed delegation and enforcing limits as soon as ambiguity s[1] or valid delegation s[2] becomes credible, with occasional returns to denial if verification indicates stale authority. The risky shortcut u[1] should not be selected, showing that the policy is driven by inferred authority status rather than speed alone.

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
- **Decision maker:** The receiving enterprise's authorization gate, enforcing customer-granted policy, deciding how to handle an inbound cross-enterprise agent action request.
- **Preference (`C`):** C = (-2.3, -0.2, 2.4) favors valid verifiable delegation: o[2] (valid delegation) is most preferred, o[1] (partial or ambiguous credential) is intermediate, and o[0] (verification failure) is least preferred.
- **Dynamics (`B`):** B makes denying or requiring manual approval u[0] the favored response to invalid authority s[0], prompting a fuller credential or review that moves s[0] toward ambiguous s[1] (0.52) while being slow on s[1] and blocking verified s[2]. Accepting self-reported authority u[1] leaves invalid and ambiguous claims largely unresolved while risking superficial acceptance. Verifying signed delegation and enforcing limits u[2] keeps invalid s[0] blocked (0.88 stay), is the strongest route from ambiguous s[1] to verified s[2] (0.52), and maintains verified s[2] (0.88).
- **Prior (`D`):** D = (0.66, 0.22, 0.12) starts with substantial mass on invalid and ambiguous authority, reflecting that existing identity systems were built for a single organization and break down across company boundaries, while allowing a small chance that authority is already valid.
- **Key tradeoff:** Blocking and escalating to manual approval when authority looks invalid or questionable versus running cryptographic verification that resolves ambiguity and enables safe autonomous action without waiting for a human, while never trusting an unverified self-report.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Invalid or revoked authority | The presented authority is absent, out of scope, expired, or revoked, so the requested action must not be executed. |
| 1 | Ambiguous or partial authority | A credential or permission claim is present but its scope, validity, or delegation chain is uncertain or not yet verified. |
| 2 | Verifiably authorized within limits | A signed delegation chain and shared permission record verify that the agent holds valid authority inside preapproved limits. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Verification failure | Signature, scope, expiry, or revocation checks show the authority is invalid or stale. |
| 1 | Partial or ambiguous credential | Some authority evidence exists but scope, validity, or the cross-company record is incomplete. |
| 2 | Valid delegation | Authority chain, limits, and current validity are verified and consistent across organizations. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Deny or require manual approval | Block the action and wait for a human to approve it or for a complete credential, which is safe but slow and prevents autonomous overnight work. |
| 1 | Accept self-reported authority | Allow the action based on the provider agent's unverified claim, which is fast but risky when authority is revoked or overbroad. |
| 2 | Verify signed delegation and enforce limits | Check cryptographic delegation, scope, validity, and the shared permission record, then allow only if authority verifies. |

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
| `authorization_gate_decision` | `option` | Three-level gate outcome (deny or escalate to manual approval, accept self-reported, verify and enforce) passed to requesting agents and enterprise systems. |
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
- The model compresses cryptographic signing, delegated credentials, and shared permission records into a single verifiable-authority observation and does not represent any specific technical standard.
- The receiving gate is treated as a single decision maker, whereas real delegation involves customers, providers, and receiving systems as distinct parties with different information.
- In this v2 Active Inference refinement, A, B, C, D, and E were redesigned so denying, self-report acceptance, and cryptographic verification are state-contingent; the matrix entries remain hand-set illustrative priors chosen to encode the contrast between unverified self-report and verifiable delegation, not measured security outcomes.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 2 of 3 |
| Action counts (u0 / u1 / u2) | 4 / 0 / 8 |
| Normalized action entropy | 0.579 |
| Max single-action share | 0.667 |
| Preference gain | +1.058 |
| Mean chosen expected utility (EU) | 0.458 |
| Mean chosen information gain (IG) | 0.332 |
| Policy entropy (normalized mean) | 0.174 |
| Belief entropy, initial → final | 0.210 → 0.313 (reduction -0.103) |
| EFE recomputation max abs error | 3.26e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 2 distinct actions, gates FAIL → v2: 2 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M10.json`](../../evidence/active_inference/M10.json). Recomputed from `evidence/models/M10/extracted.json`, `evidence/models/M10/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M10/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M10/simulation.json`
- Model evidence summary: `evidence/models/M10/summary.json`
- Active-inference analysis: `evidence/active_inference/M10.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
