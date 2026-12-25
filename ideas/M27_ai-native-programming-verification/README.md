<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M27 — AI-native programming changes how we design and verify software (but leave more room for human programmers)

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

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

## Figure

![Model 27 (M27) — Spec-Led Verification Workflow](../../manuscript/figures/models/M27.png)

[Figure file](../../manuscript/figures/models/M27.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The software lead cannot directly observe whether code is unverified AI slop, a machine-checked implementation, or grounded in a human-reviewed reusable specification; bug reports, proof checks, and spec-adoption signals are noisy indicators that must be integrated into a belief over workflow posture.

### Epistemic value

Generating a proof and authoring or gatekeeping a spec yield different verification readouts, so information gain rewards moves that reveal whether the missing ingredient is a machine-checkable proof or a reviewed specification; failed checks and spec gaps point directly at what must be fixed next.

### Pragmatic value

C ranks o[2] reviewed spec adoption above o[1] a successful proof check above o[0] a bug or spec gap; generating implementation and proof moves unverified code to a checked implementation, authoring and gatekeeping specs creates reusable ground truth, and proof generation from that spec sustains verification.

### Policy reading

The policy should generate implementation-plus-proof when belief is dominated by unverified code, author and gatekeep a reusable spec when only a checked implementation is believed, and return to proof generation once the spec is reviewed; unverified shipping should remain a dominated shortcut while switching tracks observed proof and spec evidence.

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
- **Dynamics (`B`):** B makes shipping unverified code erode checked implementations and reviewed specs, makes generating an implementation plus proof move unverified code toward the machine-checked state and sustain verification from a reviewed spec with occasional drift to checked-only posture, and makes authoring or gatekeeping a spec turn a checked implementation into a reviewed reusable specification.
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

- This coarse 3x3x3 illustrative model was refined in v2 for genuine Active Inference behavior with state-contingent verification actions and belief-driven switching; it is not an empirical forecast or a test of the 2027 prediction.
- The model collapses AI-native practices (spec authoring, proof generation, library gatekeeping, and tooling change) into three actions and three states and does not model proof-assistant or language semantics.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to software-engineering or verification data.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 2 of 3 |
| Action counts (u0 / u1 / u2) | 0 / 7 / 3 |
| Normalized action entropy | 0.556 |
| Max single-action share | 0.700 |
| Preference gain | +0.936 |
| Mean chosen expected utility (EU) | 0.755 |
| Mean chosen information gain (IG) | 0.256 |
| Policy entropy (normalized mean) | 0.222 |
| Belief entropy, initial → final | 0.248 → 0.309 (reduction -0.060) |
| EFE recomputation max abs error | 1.77e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 2 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M27.json`](../../evidence/active_inference/M27.json). Recomputed from `evidence/models/M27/extracted.json`, `evidence/models/M27/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M27/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M27/simulation.json`
- Model evidence summary: `evidence/models/M27/summary.json`
- Active-inference analysis: `evidence/active_inference/M27.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
