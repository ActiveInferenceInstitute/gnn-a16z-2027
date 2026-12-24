<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M26 — Cryptography gets built for change

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M26` |
| Number | 26 |
| GNN model name | Crypto-Agility Upgrade Planner |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | Trust Under Fire |
| Title | Cryptography gets built for change |
| Contributors | Ittai Abraham, Justin Thaler |
| Contributor team | Frontier |
| Source heading | Cryptography gets built for change |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--7) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Idea and request

### Thesis

Cryptography will move from fixed, decades-long designs to systems built for change, treating uncertainty about assumptions as an ordinary design constraint through wider security margins, algorithm agility, and defense in depth, and spurring flexible cryptographic hardware.

### Request or prediction

In 2027 cryptographic systems are expected to adopt security margins wide enough to absorb better attacks, agility so a weakened algorithm can be replaced, and defense in depth layering multiple approaches; because fixed-algorithm secure chips and hardware security modules cannot be patched like software, a new generation of flexible cryptographic hardware should follow.

### Source excerpt

> When a cryptographic system is built with agility as a first-order design priority, a weakened assumption would then mean nothing more than a scheduled upgrade.

Source: [Cryptography gets built for change](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--7) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Every cryptosystem rests on assumptions that may turn out to be wrong, and no one knows when unconditional cryptography will arrive.
2. Treating assumption risk as a default design constraint leads designers to widen security margins so systems can absorb better attacks.
3. Systems add agility so a weakened algorithm can be replaced in ongoing release cycles rather than after years-long redesigns.
4. Defense in depth layers multiple cryptographic approaches so one broken assumption does not compromise the whole system.
5. Since keys live in secure chips and hardware security modules built around fixed algorithms, the shift produces demand for more flexible cryptographic hardware, turning a weakened assumption into a scheduled upgrade.

### Bottleneck

Hardware is the catch: keys often live in secure chips and hardware security modules built around a fixed set of algorithms that cannot be patched the way software can, limiting how fast a weakened algorithm can be replaced.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Cryptography platform owner or security architect deciding how to harden a deployed cryptographic system against assumption failure.
- **Preference (`C`):** C favors cleanly absorbed changes: o2 (upgrade absorbed cleanly) is preferred to o1 (hedge absorbing pressure), which is preferred to o0 (assumption under stress).
- **Dynamics (`B`):** B makes widening margins mostly harden a rigid design into the hardened state, layering defense in depth moves it further toward hardened resilience, and building agility and flexible hardware moves both rigid and hardened systems toward the agile state; agile designs persist under every action.
- **Prior (`D`):** D starts mostly in the rigid assumption-bound state, reflecting the essay's premise that cryptographic assumptions and designs were historically chosen once and left alone for decades, with smaller mass on hardened and agile designs.
- **Key tradeoff:** Paying now to widen margins, layer defenses, and especially build algorithm agility and flexible hardware before an assumption breaks, versus keeping a fixed-algorithm design whose hardware cannot be patched if it does.
- **Horizon:** 14 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Rigid assumption-bound design | Cryptosystem chosen once around a fixed algorithm with narrow margins and no practical replacement path. |
| 1 | Hardened but not agile | Wider margins or layered defenses absorb pressure, but the algorithm remains hard to replace. |
| 2 | Agile and resilient design | Replaceable algorithms, defense in depth, and flexible hardware make assumption failure a routine upgrade. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Assumption under stress | Evidence that a cryptographic assumption is weakening or facing better attacks. |
| 1 | Hedge absorbing pressure | Margins or layered cryptography hold without a confirmed break of the underlying assumption. |
| 2 | Upgrade absorbed cleanly | A scheduled replacement or layered fallback handles a weakened assumption without compromising the system. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Widen security margins | Increase security margins on the current algorithm to absorb better attacks. |
| 1 | Layer defense in depth | Combine multiple cryptographic approaches so one broken assumption does not compromise the whole system. |
| 2 | Build agility and flexible hardware | Make algorithms replaceable, including in secure chips and hardware security modules, so upgrades are routine. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `assumption_risk_signal` | `risk` | Observation of attacks or cryptanalytic progress that weakens a cryptographic assumption used by the system. |
| `hardware_agility_constraint` | `state` | Observation of whether keys live in fixed-algorithm secure chips or hardware security modules that cannot be patched like software. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `crypto_upgrade_path` | `option` | Three-level signal (widen margins, layer defense in depth, or build algorithm agility and flexible hardware) that downstream hardware and security models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Cryptographic systems ship with wide margins, replaceable algorithms, and layered defenses at ordinary release cadence, and a weakened algorithm is replaced through a scheduled upgrade rather than a crisis.
- **Failure signal:** Systems remain tied to fixed assumptions and un-patchable hardware, so a weakened algorithm cannot be replaced without breaking deployments.
- **Observable metrics:**
  - time from weakened assumption to replacement algorithm in production
  - number of independent cryptographic approaches layered in a system
  - share of deployed secure chips and hardware security modules that support algorithm agility
  - security margin maintained against improved attacks

## Assumptions and limits

- This is a coarse 3x3x3 illustrative model of the decision structure in the essay, not an empirical forecast or a test of the 2027 prediction.
- The model collapses three design responses (margins, defense in depth, and agility with flexible hardware) into three actions and cannot represent the cryptographic or hardware details of any real deployment.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to cryptanalysis or hardware adoption data.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M26/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
