<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M19 — AI will start to see straight to the answer

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M19` |
| Number | 19 |
| GNN model name | Inverse-Question World Model |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Life, Reengineered |
| Title | AI will start to see straight to the answer |
| Contributors | Scott Duke Kominers |
| Contributor team | Frontier |
| Source heading | Scott Duke Kominers, Frontier: AI will start to see straight to the answer |
| Source | [source anchor](https://www.a16z.news/i/229501557/scott-duke-kominers-frontier-ai-will-start-to-see-straight-to-the-answer) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 19 (M19) — Inverse-Question World Model](../../manuscript/figures/models/M19.png)

[Figure file](../../manuscript/figures/models/M19.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The research lead must infer how far an AI world model's answer is actually grounded against the physical world: whether it is an unverified guess, a checkable candidate, or a verified insight. The true grounding status is hidden because observations are noisy readouts of the answer and cannot directly distinguish a plausible artifact from a real lead.

### Epistemic value

Inverse questions cheaply surface whether a vague intuition can be turned into a concrete testable lead, and fast physical checks resolve whether a candidate is real; expected state information gain rewards actions whose observations would sharply separate unverified guesses from verified insights.

### Pragmatic value

C prefers verified answers (o2) over testable leads (o1) over ungrounded answers (o0). Inverse questions move unverified guesses toward checkable candidates, physical checks move candidates to verified insights, and grounded forward simulation keeps verified insights stable.

### Policy reading

The policy should switch with belief rather than lock onto one tool: ask an inverse question when grounding is uncertain, pay for a fast physical check once a candidate is testable, and refine with forward simulation when an insight is already verified, returning to checks if verification slips.

## Idea and request

### Thesis

AI models now absorb enough structure about the world to act as world models that answer inverse questions — "What would make this happen?" — and see straight to solutions without running a simulation, provided their answers can be checked against the physical world.

### Request or prediction

Kominers predicts that in 2027 AI world models will move from economics-style high-throughput simulation into the natural sciences, first guiding which experiments to run and then answering directly where to dig, what a compound will do in the body, or eventually what dark matter is.

### Source excerpt

> That means we can begin to treat them as world models: systems that can tell us how things will turn out without our having to try them — the opposite of simulation.

Source: [Scott Duke Kominers, Frontier: AI will start to see straight to the answer](https://www.a16z.news/i/229501557/scott-duke-kominers-frontier-ai-will-start-to-see-straight-to-the-answer) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. AI models embed enough of the world's structure in their weights to form an intuitive world model.
2. The world model can answer inverse questions ("What would make this happen?") instead of only forward "What happens if...?" simulations.
3. Cheap candidate answers can be searched over and checked quickly where verification is fast, as self-driving labs already do.
4. Verified answers build trust and let the model answer more directly in domains where the physical world can confirm or refute it.

### Bottleneck

A world model is only as trustworthy as what it has absorbed, so progress depends on machines reading and verifying more of the physical world and on fast checks that catch wrong answers before they are trusted.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A scientific research lead using an AI world model to turn a question into a verified discovery.
- **Preference (`C`):** C favors verified answers over testable leads over ungrounded answers: o2 (verified answer) is preferred to o1 (testable lead), which is preferred to o0 (ungrounded answer).
- **Dynamics (`B`):** B makes forward simulation preserve a verified insight while leaving unverified guesses stuck, inverse questions cheaply convert unverified guesses into checkable candidates, and fast physical checks convert checkable candidates into verified insights while mostly failing on ungrounded guesses; from a verified insight, grounded forward simulation maintains verification best while inverse questions and repeated checks branch back toward checkable candidates.
- **Prior (`D`):** D starts mostly on the unverified-guess state with some mass on checkable candidates, reflecting that a world model's intuition must still be grounded before it can be trusted.
- **Key tradeoff:** Using cheap inverse questions to generate and search over candidates when grounding is uncertain versus paying for fast physical checks to turn candidates into verified insights, then maintaining verified insights through grounded forward simulation.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unverified guess | The world model's answer is plausible but has not been grounded or checked against the physical world. |
| 1 | Checkable candidate | The answer points to a concrete prediction or experiment that can be tested quickly. |
| 2 | Verified insight | The answer survived physical-world verification and can be trusted and searched over. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Ungrounded answer | The model output conflicts with data, cannot be checked, or looks like an artifact of absorbed noise. |
| 1 | Testable lead | The answer is coherent and points to a concrete experiment or check that has not yet been run. |
| 2 | Verified answer | An experiment or fast physical check confirms the world model's prediction. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Run forward simulation | Ask "What happens if...?" and work through a conventional forward simulation or trial. |
| 1 | Ask inverse question | Ask "What would make this happen?" to query the world model for candidate causes or solutions. |
| 2 | Run fast physical check | Test the candidate quickly in the physical world, for example through a self-driving lab. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `physical_world_verification_signal` | `evidence` | Upstream observation of whether a model answer has been checked against experiments, measurements, or physical-world data. |
| `domain_structure_coverage` | `information` | Upstream signal describing how much of the relevant physical domain the world model has absorbed and can represent. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `inverse_question_candidate` | `option` | A candidate cause, location, or solution proposed by the world model that downstream lab or search models can test. |
| `verification_priority` | `attention` | A signal ranking which candidate answers should be checked first because fast verification is available. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** AI world models propose inverse answers that survive fast physical checks at a materially higher rate than forward simulation or expert guesswork, and verified answers accumulate into trusted direct answers in natural-science domains.
- **Failure signal:** Model answers fail physical checks, cannot be verified at useful speed, or remain confined to domains where no cheap check exists, so researchers cannot trust them without running the full simulation or experiment anyway.
- **Observable metrics:**
  - fraction of inverse-question answers confirmed by subsequent experiments
  - time and cost from question to verified answer
  - number of candidate answers searched per verified discovery
  - share of natural-science experiments initiated from world-model suggestions

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of whether AI will develop trustworthy world-model intuition.
- The model collapses forward simulation, inverse questioning, and physical verification into three actions and represents trust in a world model with only three hidden states.
- Matrix entries are illustrative priors chosen in the v2 Active Inference refinement to encode state-contingent verification: inverse questions generate checkable candidates, fast physical checks verify them, and grounded forward simulation maintains verified insights; they are not estimates fitted to scientific discovery data.
- The model does not represent the specific domains Kominers names (preference simulation, self-driving labs, drug discovery, dark matter); it stays at the level of a generic research question.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 3 of 3 |
| Action counts (u0 / u1 / u2) | 4 / 2 / 6 |
| Normalized action entropy | 0.921 |
| Max single-action share | 0.500 |
| Preference gain | +0.795 |
| Mean chosen expected utility (EU) | 1.122 |
| Mean chosen information gain (IG) | 0.263 |
| Policy entropy (normalized mean) | 0.226 |
| Belief entropy, initial → final | 0.791 → 0.928 (reduction -0.137) |
| EFE recomputation max abs error | 2.16e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 3 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M19.json`](../../evidence/active_inference/M19.json). Recomputed from `evidence/models/M19/extracted.json`, `evidence/models/M19/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M19/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M19/simulation.json`
- Model evidence summary: `evidence/models/M19/summary.json`
- Active-inference analysis: `evidence/active_inference/M19.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
