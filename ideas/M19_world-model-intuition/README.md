<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M19 — AI will start to see straight to the answer

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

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
- **Dynamics (`B`):** B makes forward simulation slow and mostly stuck in unverified or checkable states, inverse questions cheaply generate checkable candidates, and fast physical checks convert candidates into verified insights; verified insights tend to persist under every action.
- **Prior (`D`):** D starts mostly on the unverified-guess state with some mass on checkable candidates, reflecting that a world model's intuition must still be grounded before it can be trusted.
- **Key tradeoff:** Trusting the world model's cheap inverse answers and searching over them versus spending on physical verification to make sure the answers are actually right.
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
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims about verification speed and grounding, not estimates fitted to scientific discovery data.
- The model does not represent the specific domains Kominers names (preference simulation, self-driving labs, drug discovery, dark matter); it stays at the level of a generic research question.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M19/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
