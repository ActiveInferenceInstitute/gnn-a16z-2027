<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M27 — AI-native programming changes how we design and verify software (but leave more room for human programmers)

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M27` |
| Number | 27 |
| GNN model name | Spec-Led Verification Workflow |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | Trust Under Fire |
| Title | AI-native programming changes how we design and verify software (but leave more room for human programmers) |
| Contributors | Joachim Neu |
| Contributor team | Frontier |
| Source heading | AI-native programming changes how we design and verify software (but leave more room for human programmers) |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--8) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Idea and request

### Thesis

As AI multiplies the amount of code written, pressure to avoid "AI slop" will push software toward widespread formal verification in which AI produces both implementations and machine-checkable proofs, while humans focus on declarative specifications and gatekeeping spec libraries.

### Request or prediction

In 2027, Neu expects AI to write implementations together with machine-checkable proofs against specifications, humans to move from imperative algorithms to declarative specs and spec review, and AI-native programming to leave more room for human programmers in different roles.

### Source excerpt

> AI makes widespread formal verification plausible at scale because it can produce both an implementation and a machine-checkable proof that the implementation satisfies some specification.

Source: [AI-native programming changes how we design and verify software (but leave more room for human programmers)](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--8) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. AI multiplies the amount of code written, so avoiding AI slop requires fewer bugs per line and creates pressure toward formal verification.
2. AI can produce both an implementation and a machine-checkable proof that the implementation satisfies a specification, making widespread formal verification plausible at scale.
3. Humans leave imperative algorithm-writing to AI and focus on declarative specifications that precisely express creator intent and user wants.
4. Agents reuse and adapt fragments from multiple open-source repositories and prove the combined code satisfies the spec, while humans gatekeep and review contributions to reusable spec libraries.
5. Existing languages and abstractions may prove a poor fit for specs, driving new tools, and as with compilers, more human programmers may be needed in different roles.

### Bottleneck

Specifications and oversight are the hard part: humans must express intent precisely and carefully review AI-assisted specs, because using AI as a heuristic spec writer without oversight risks bugs creeping back in by way of the spec, and current languages may fit specs poorly.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Software team lead choosing how a component is specified, implemented, and verified in an AI-native programming workflow.
- **Preference (`C`):** C favors a reviewed reusable specification as ground truth: o2 (spec adopted and reviewed) is preferred to o1 (proof check succeeds), which is preferred to o0 (bug or spec gap).
- **Dynamics (`B`):** B makes shipping unverified code keep or pull the workflow toward unverified code, drives generation of an implementation with proof toward the machine-checked state, and moves authoring or gatekeeping a spec toward the reviewed reusable specification state; reviewed specs persist under continued work.
- **Prior (`D`):** D starts mostly in unverified AI-generated code with smaller mass on machine-checked implementations and reviewed specs, reflecting the essay's starting pressure of AI-multiplied code volume and emerging formal verification.
- **Key tradeoff:** Shipping AI-written code quickly without verification versus investing in precise specifications, machine-checkable proofs, and human gatekeeping that keeps the spec trustworthy as ground truth.
- **Horizon:** 10 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unverified AI-generated code | Implementation produced without a formally checked specification, carrying AI-slop bug risk. |
| 1 | Machine-checked implementation | AI generated an implementation together with a proof that it satisfies the specification. |
| 2 | Reviewed reusable specification | Human-gatekept specification in a spec library serves as ground truth for reuse and contributions. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Bug or spec gap | A defect, failed check, or ambiguous specification reveals risk of bugs creeping in. |
| 1 | Proof check succeeds | Machine-checkable proof verifies the implementation against its specification. |
| 2 | Spec adopted and reviewed | A human-reviewed specification becomes reusable ground truth for downstream implementations. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Ship AI-written code unverified | Let AI write code directly without a formal specification or machine-checkable proof. |
| 1 | Generate implementation and proof | Have AI produce both the implementation and a machine-checkable proof against a specification. |
| 2 | Author and gatekeep reusable spec | Write or carefully review a declarative specification for a reusable spec library. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `code_volume_signal` | `information` | Observation of AI-multiplied code output and the resulting bug pressure that motivates stronger verification. |
| `spec_intent_signal` | `state` | Observation of whether a declarative specification clearly captures human creator intent and user wants. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `verification_workflow_choice` | `option` | Three-level signal (ship unverified code, generate implementation with proof, or author and gatekeep a reusable spec) that downstream development-tool models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Formal verification becomes widespread, AI delivers implementations with machine-checkable proofs, and human effort shifts to authoring and gatekeeping specifications and reusable spec libraries.
- **Failure signal:** AI-written code remains largely unverified, proofs fail to keep pace with code volume, or specs drift from human intent so bugs enter through the spec.
- **Observable metrics:**
  - share of AI-written code accompanied by machine-checkable proofs
  - bugs per line in AI-generated software
  - number of reusable specifications maintained with human review
  - number of human programmers and share working on specifications

## Assumptions and limits

- This is a coarse 3x3x3 illustrative model of the decision structure in the essay, not an empirical forecast or a test of the 2027 prediction.
- The model collapses AI-native practices (spec authoring, proof generation, library gatekeeping, and tooling change) into three actions and three states and does not model proof-assistant or language semantics.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to software-engineering or verification data.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M27/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
