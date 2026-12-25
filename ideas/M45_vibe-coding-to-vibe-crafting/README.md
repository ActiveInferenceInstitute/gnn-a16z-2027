<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M45 — We move from vibe-coding to vibe-crafting

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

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

## Figure

![Model 45 (M45) — Taste-Details Craft Loop](../../manuscript/figures/models/M45.png)

[Figure file](../../manuscript/figures/models/M45.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The maker cannot directly observe whether a draft is still default AI output (s0), has details in progress (s1), or is genuinely crafted work (s2), and must infer it from noisy slop, iteration, and finished-craft signals (o0/o1/o2). The stage is uncertain because machine tells, aesthetic sameness, and partial refinement can look alike, especially when a draft sits near the default register.

### Epistemic value

Observations o0/o1/o2 and the state-contingent transitions B[u] resolve the draft stage. Expected state information gain IG(u) = I(S';O) makes iterative pushing and carving attractive when the maker is unsure whether a draft is still generic or already has deliberate details, and sharpens the belief before committing the work to shipping.

### Pragmatic value

C prefers o2 (finished craft) over o1 (iteration) over o0 (slop), with log-preference values (-1.9, -0.1, 1.8). Pushing the model (u1) moves default output into details in progress, carving and finishing (u2) moves details into crafted work, and accepting and shipping (u0) sustains crafted work while occasionally starting the next default draft.

### Policy reading

The policy should read as a state-contingent craft loop: push the model out of its default register (u1) when belief favors default output s0, carve and finish details (u2) when belief favors details in progress s1, and accept and ship (u0) when belief favors crafted work s2 rather than over-carving. When a shipped work starts a new draft, the policy should switch back to pushing; when the draft stage is ambiguous, information gain should keep iterative probing in play instead of collapsing onto one action.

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
- **Preference (`C`):** C favors o2 (finished craft) over o1 (iteration) over o0 (slop), with log-preference values (-1.9, -0.1, 1.8), matching the move from vibe-coding to vibe-crafting.
- **Dynamics (`B`):** B is stage-matched to the craft loop. Pushing the model (u1) is best from default output (s0), moving a draft into details in progress (s1) with probability 0.50; carving and finishing (u2) is best from details in progress, moving the draft to crafted work (s2) with 0.52; accepting and shipping (u0) is best on crafted work, sustaining s2 with 0.82 while sometimes starting a new default draft (0.15 to s0). At the wrong stage the moves are mostly ineffective or regressive: u0 stays in default output with 0.85 from s0, and further pushing or carving on crafted work risks dropping back to details in progress (0.40 under u1, 0.37 under u2).
- **Prior (`D`):** D starts with most mass on the default output state, because AI-assisted creation begins from the model's averaged-out register and crafting is what pushes beyond it.
- **Key tradeoff:** The effort of repeatedly pushing and hand-finishing drafts versus accepting and shipping the current draft, plus knowing when a crafted piece should ship rather than be over-carved; the model also trades immediate craft gains against the information gained by probing an uncertain draft stage.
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
| 0 | Accept and ship current draft | Accept the draft as it stands and ship it; on default output this locks in slop, while on crafted work it ships the piece and can start the next draft. |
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
| `craft_iteration_action` | `option` | The chosen craft-loop move (accept and ship, push, or carve and finish) that can be passed downstream as a signal of revision effort. |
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

- This is a coarse 3x3x3 categorical POMDP, refined in the v2 Active Inference pass to make the craft loop state-contingent and to include an explicit accept-and-ship move; it is not an empirical forecast or a test of the thesis.
- The model compresses vibe-crafting into one three-state draft loop and folds the essay's two enabling trends (better models and better tool use) into the action priors rather than modeling them as separate dynamics.
- Matrix entries are illustrative priors chosen to encode the qualitative craft loop, not measured ratings of taste or craft quality.
- The source's examples across software, writing, art, film, music, games, and physical goods are represented by a single generic creator decision maker.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 3 of 3 |
| Action counts (u0 / u1 / u2) | 4 / 4 / 4 |
| Normalized action entropy | 1.000 |
| Max single-action share | 0.333 |
| Preference gain | +0.830 |
| Mean chosen expected utility (EU) | 0.190 |
| Mean chosen information gain (IG) | 0.292 |
| Policy entropy (normalized mean) | 0.250 |
| Belief entropy, initial → final | 0.734 → 0.573 (reduction +0.162) |
| EFE recomputation max abs error | 1.93e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 2 distinct actions, gates FAIL → v2: 3 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M45.json`](../../evidence/active_inference/M45.json). Recomputed from `evidence/models/M45/extracted.json`, `evidence/models/M45/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M45/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M45/simulation.json`
- Model evidence summary: `evidence/models/M45/summary.json`
- Active-inference analysis: `evidence/active_inference/M45.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
