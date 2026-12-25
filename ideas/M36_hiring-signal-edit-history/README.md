<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M36 — The hiring signal is in the edit history

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M36` |
| Number | 36 |
| GNN model name | Revision-History Talent Signal |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | The New Founder Class |
| Title | The hiring signal is in the edit history |
| Contributors | Charlie Keinath |
| Contributor team | Frontier |
| Source heading | The hiring signal is in the edit history |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--18) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 36 (M36) — Revision-History Talent Signal](../../manuscript/figures/models/M36.png)

[Figure file](../../manuscript/figures/models/M36.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

A recruiter or hiring manager cannot directly observe whether a candidate's polished artifact conceals an opaque process, whether revision behavior has actually been surfaced under a flawed-answer exercise, or whether intervention judgment is verified; finished outputs and revision moves are noisy readouts (o0, o1, o2), so process evidence must be inferred before choosing an evaluation action.

### Epistemic value

Running a revision interview (u1) with a plausible AI-generated answer containing a consequential flaw exposes what the candidate investigates, keeps, changes, and the tradeoff they accept; information gain IG(u)=I(S';O) measures how much those revision moves and rationale distinguish strong process from a merely polished artifact.

### Pragmatic value

C=(-2.2, 0.35, 2.45) prefers confirmed intervention judgment (o2) over revision moves and rationale (o1) and penalizes the finished product alone (o0); the revision interview shifts the evaluation from opaque output into observed revision behavior, centering revision history converts observed behavior into verified intervention judgment, and continuing interviews sustains verification, while judging the finished artifact keeps or regresses to opaque process.

### Policy reading

The policy should read as a two-stage process evaluation: from polished output with opaque process it runs a revision interview (u1) rather than judging the artifact (u0); once revision moves and rationale are inferred it shifts to centering revision history in hiring (u2); once intervention judgment is verified it returns to revision interviews (u1) to sustain the signal, switching back to centering revision history (u2) when verification erodes toward observed behavior. Finished-artifact judging (u0) should rarely be selected because polished outputs no longer separate candidates.

## Idea and request

### Thesis

As AI makes it cheap to produce a polished strategy memo or working prototype, a candidate's finished work no longer distinguishes strong from weak applicants on paper. The decisions along the way—what a candidate investigates, keeps, changes, and the tradeoffs they accept—become the more revealing hiring signal, so interviews and evaluation shift toward revision and process.

### Request or prediction

Keinath expects frontier technology companies in 2027 to make a candidate's process and revision history more central in hiring, and points to revision-based interviews—such as giving candidates a plausible AI-generated answer with a consequential flaw and asking them to explain the tradeoff they accepted—as a way to observe how they think.

### Source excerpt

> For instance, recruiters and hiring managers can give candidates a plausible AI-generated answer with a consequential flaw. Watch what they investigate, what they keep, and what they change.

Source: [The hiring signal is in the edit history](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--18) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. AI lets both strong and weak candidates submit a polished strategy memo or working prototype, so finished outputs look the same on paper and stop revealing ability.
2. As with open source and crypto, which added more objective, machine-verifiable signals, AI requires expanding what and how companies identify and test talent.
3. Interviews built around revision, such as giving a plausible AI-generated answer with a consequential flaw and watching what a candidate investigates, keeps, and changes, expose the decisions behind the output.
4. Asking candidates to explain the tradeoff they accepted and the evidence that would make them reconsider surfaces where they intervene and what questions they interrogate.
5. Frontier companies make process and revision history more central because as producing an answer gets cheaper, knowing where to intervene becomes more valuable.

### Bottleneck

Designing evaluation that genuinely reveals the process behind a polished artifact—when producing answers is cheap and finished work no longer separates strong from weak candidates—and making revision evidence central and comparable in hiring decisions.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A recruiter or hiring manager choosing how to evaluate a candidate: score the finished artifact, run a revision-based interview, or make the candidate's revision history central to the hiring decision.
- **Preference (`C`):** C favors verified intervention judgment: o2 (intervention judgment confirmed) is most preferred, o1 (revision moves and rationale) next, and o0 (finished product only) least, consistent with C=(-2.2, 0.35, 2.45).
- **Dynamics (`B`):** B encodes the evaluation path: judging only the finished artifact (u0) keeps or regresses the candidate toward the opaque-process state; the revision interview (u1) shifts an opaque-process candidate strongly into observed revision behavior (0.78) and sustains verified intervention judgment (0.54) while partly renewing observed revisions (0.42); centering revision history (u2) stalls from an opaque artifact (0.70 back to s0), converts observed revisions into verified intervention judgment (0.80), and, when applied again without a fresh revision interview, erodes back toward observed revisions (0.55).
- **Prior (`D`):** D=(0.70, 0.22, 0.08) starts with most mass on the opaque-process state and meaningful uncertainty, reflecting the essay's starting point that candidates present finished products that look the same on paper.
- **Key tradeoff:** Finished artifacts are fast to compare but conceal whether a candidate can reason through consequential flaws, whereas revision interviews and edit-history review cost more effort and process design but distinguish strong from weak candidates as answer production gets cheaper; centering revision history without fresh revision interviews erodes verified judgment back to observed behavior.
- **Horizon:** 9 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Polished output, opaque process | The candidate has produced a finished memo or prototype whose process is unobserved, so a strong and a weak candidate look identical on paper. |
| 1 | Revision behavior observed | The candidate's decisions under revision—what they investigate, keep, change, and the tradeoff they accept—are being surfaced and explained. |
| 2 | Verified intervention judgment | Revision evidence shows the candidate knows where to intervene and what questions to interrogate, making process and edit history a central hiring signal. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Finished product only | A polished strategy memo or working prototype with no window into the decisions behind it. |
| 1 | Revision moves and rationale | The candidate investigates, keeps, changes, or defends parts of a flawed AI-generated answer and explains the tradeoff accepted and the evidence that would change their mind. |
| 2 | Intervention judgment confirmed | The candidate's revision history reliably reveals where to intervene and what to interrogate, distinguishing strong from weak process. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Judge the finished artifact | Evaluate the candidate on the polished memo or prototype alone, as it appears on paper. |
| 1 | Run a revision interview | Give the candidate a plausible AI-generated answer with a consequential flaw, watch what they investigate, keep, and change, and ask them to explain the tradeoff they accepted and the evidence that would make them reconsider. |
| 2 | Center revision history in hiring | Examine the candidate's edit and revision history directly and weight process evidence in advancing or hiring decisions. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `candidate_artifact_signal` | `capability` | Candidate's finished work, such as a polished strategy memo or working prototype, and its revision or edit history. |
| `revision_exercise_response` | `evidence` | Observable candidate moves in a revision exercise: what they investigate, keep, and change, plus the tradeoff and disconfirming evidence they explain. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `revision_screen_action` | `option` | The chosen evaluation approach (finished artifact, revision interview, or revision-history-centered decision) for downstream hiring models. |
| `process_evidence_signal` | `evidence` | Belief-updated readout of the candidate's intervention judgment and process quality as a hiring signal. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, revision-based evaluation would distinguish strong from weak candidates who submit similar finished AI-assisted work, and revision-history signals would predict on-the-job performance better than artifact-only review.
- **Failure signal:** Finished artifacts would remain as predictive of performance as revision evidence, or revision interviews would add noise and cost without separating candidate ability.
- **Observable metrics:**
  - predictive validity of finished-artifact scores versus revision-history scores for later performance
  - rate at which reviewers distinguish strong from weak candidates with identical finished outputs
  - share of frontier-company hiring processes that include revision exercises or edit-history review
  - candidate ability to identify consequential flaws and explain accepted tradeoffs
  - cost and time per hire of revision-based evaluation versus artifact review

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP formalizing the decision structure of the essay; it is not an empirical forecast or a validated selection instrument.
- The model compresses several ways of getting at the process behind products into three actions and three latent states and treats process quality as a single latent dimension.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims and were re-parameterized in the v2 Active Inference refinement so that evaluation actions depend on inferred process-evidence status; they are not estimates fitted to hiring or performance-prediction data.
- The model does not address the validity, fairness, or legal constraints of using revision history and process data in employment decisions.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 2 of 3 |
| Action counts (u0 / u1 / u2) | 0 / 5 / 4 |
| Normalized action entropy | 0.625 |
| Max single-action share | 0.556 |
| Preference gain | +0.780 |
| Mean chosen expected utility (EU) | 0.807 |
| Mean chosen information gain (IG) | 0.264 |
| Policy entropy (normalized mean) | 0.053 |
| Belief entropy, initial → final | 0.244 → 0.203 (reduction +0.040) |
| EFE recomputation max abs error | 2.26e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 2 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M36.json`](../../evidence/active_inference/M36.json). Recomputed from `evidence/models/M36/extracted.json`, `evidence/models/M36/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M36/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M36/simulation.json`
- Model evidence summary: `evidence/models/M36/summary.json`
- Active-inference analysis: `evidence/active_inference/M36.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
