<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M10 — Unlocking multi-enterprise agents

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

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
- **Preference (`C`):** C favors valid verifiable delegation: o2 (valid delegation) is preferred to o1 (partial or ambiguous credential), which is preferred to o0 (verification failure).
- **Dynamics (`B`):** B makes denying or requiring manual approval slow to resolve ambiguity and likely to keep expired authority blocked, makes accepting self-reported authority fast but prone to leave invalid or ambiguous authority unverified, and makes cryptographic verification the strongest route from partial authority to verifiably authorized execution while correctly keeping invalid authority blocked.
- **Prior (`D`):** D starts with substantial mass on invalid and ambiguous authority because existing identity systems were built for a single organization and break down across company boundaries.
- **Key tradeoff:** Fast autonomous execution based on provider claims or blanket denial versus cryptographic verification of delegated authority and limits that enables safe action without waiting for a human.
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
| 0 | Deny or require manual approval | Block the action and wait for a human to approve it, which is safe but slow and prevents autonomous overnight work. |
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
- Matrix entries are hand-set illustrative priors chosen to encode the contrast between unverified self-report and verifiable delegation, not measured security outcomes.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M10/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
