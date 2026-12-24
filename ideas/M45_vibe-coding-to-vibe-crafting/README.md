<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M45 — We move from vibe-coding to vibe-crafting

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M45` |
| Number | 45 |
| GNN model name | Taste-Details Craft Loop |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | We move from vibe-coding to vibe-crafting |
| Contributors | Robert Hackett |
| Contributor team | Frontier |
| Source heading | We move from vibe-coding to vibe-crafting |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--28) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Idea and request

### Thesis

In 2027 AI-assisted creation moves from vibe-coding to vibe-crafting: better models and more skilled users let amateurs sweat the details and produce works that seem tasteful, intentional, and professional.

### Request or prediction

The essay predicts that most people will encounter extraordinary AI-made works in 2027, as creators push models out of their default register and carve out intricate, irreplicable works.

### Source excerpt

> “Vibecoding” gave amateurs a way to make software without mastering the technical details. “Vibecrafting” will let them sweat the details and make exactly whatever it is they have in mind, even in fields where they previously had little-to-no experience.

Source: [We move from vibe-coding to vibe-crafting](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--28) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Better models make AI output harder to dismiss as slop and raise the ceiling of what a first draft can be.
2. More people learn to push models out of their averaged-out default register, the generic voice that sands off the edges.
3. Creators sweat the details, adding careful choices and personal quirks that read as discernment and intention rather than machine tells.
4. The resulting works feel crafted and professional, so audiences notice taste instead of the odd details that give away the machine.
5. Creative output expands across software, writing, art, film, music, games, and physical goods such as devices, apparel, furniture, and instruments.

### Bottleneck

The averaged-out default register of the models and the determination required to push past it; accepting the first output leaves creators stuck with generic aesthetic sameness.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An AI-assisted maker deciding how to move a draft out of the default AI register and into a crafted work.
- **Preference (`C`):** C favors o2 (finished craft) over o1 (iteration) over o0 (slop), with log-preference values (-2.3, -0.2, 2.5), matching the move from vibe-coding to vibe-crafting.
- **Dynamics (`B`):** B makes accepting the default output nearly absorbing in the default state, while pushing the model moves a default draft toward details in progress and carving and finishing moves a detailed draft to crafted work; crafted work is sticky under every action.
- **Prior (`D`):** D starts with most mass on the default output state, because AI-assisted creation begins from the model's averaged-out register and crafting is what pushes beyond it.
- **Key tradeoff:** The effort of repeatedly pushing and hand-finishing drafts versus accepting the model's first-pass output, which is faster but leaves the generic slop register.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Default AI output | The draft sits in the model's averaged-out default register with a generic, roboticized sheen. |
| 1 | Details in progress | The maker is pushing the model out of its default register and iterating on specific details. |
| 2 | Crafted work | The work is intricate and irreplicable, with deliberate details and personal quirks that read as professional. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Slop signal | The output shows machine tells, aesthetic sameness, or generic default choices. |
| 1 | Iteration signal | The draft shows emerging deliberate choices and partial refinement. |
| 2 | Finished craft signal | The work reads as tasteful, intentional, and finished to a professional standard. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Accept default output | Ship the model's first-pass output as-is. |
| 1 | Push model out of default | Use better prompting and iteration to push the model past its averaged-out register. |
| 2 | Carve and finish details | Hand-finish the work with careful choices and personal quirks until it is lapidary. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `model_output_draft_signal` | `information` | Observation of the AI draft's current quality and whether machine tells or default-register voice are present. |
| `tool_skill_signal` | `capability` | Observation of the creator's skill at working with models to push past the default aesthetic. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `craft_iteration_action` | `option` | The chosen craft-loop move (accept, push, or carve and finish) that can be passed downstream as a signal of revision effort. |
| `work_taste_signal` | `outcome` | An outcome signal of whether the work carries intentional taste and personal quirks rather than slop. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, AI-assisted creators who iterate and hand-finish details produce works rated as tasteful, intentional, and professional at higher rates than those who accept default outputs.
- **Failure signal:** If tested, AI outputs remain dominated by generic slop and machine tells, and effortful iteration does not yield works audiences perceive as crafted.
- **Observable metrics:**
  - share of AI-made works rated as tasteful or professional by audiences
  - number of revision iterations before shipping a work
  - rate of user-reported personal quirks or intentional choices
  - audience detection of machine tells versus discernment

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of the thesis.
- The model compresses vibe-crafting into one three-state draft loop and folds the essay's two enabling trends (better models and better tool use) into the action priors rather than modeling them as separate dynamics.
- Matrix entries are illustrative priors chosen to encode the qualitative craft loop, not measured ratings of taste or craft quality.
- The source's examples across software, writing, art, film, music, games, and physical goods are represented by a single generic creator decision maker.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M45/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
