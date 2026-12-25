<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M43 — Research media as access

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M43` |
| Number | 43 |
| GNN model name | Lab-to-Media Distribution Funnel |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | Research media as access |
| Contributors | Steven Xiao |
| Contributor team | New Media |
| Source heading | Research media as access |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--26) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prescription` |
| Call to builders | no |

## Figure

![Model 43 (M43) — Lab-to-Media Distribution Funnel](../../manuscript/figures/models/M43.png)

[Figure file](../../manuscript/figures/models/M43.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The editor cannot directly observe a lab's funnel stage — whether its research is unmediated (s0), has access in progress (s1), or has realized distribution access (s2) — and must infer it from noisy audience signals: weak demand (o0), early engagement (o1), and strong demand proof (o2). The stage is uncertain because demand signals only give noisy likelihoods and lag the lab's actual media access.

### Epistemic value

Observations o0/o1/o2 and the state-contingent transition tensor B[u] resolve that uncertainty. The expected state information gain IG(u) = I(S';O) makes actions that spread the predicted stage distribution attractive when the editor is unsure which funnel stage the lab occupies, while sharpening the belief once evidence accumulates.

### Pragmatic value

C prefers o2 (strong demand proof) over o1 (early engagement) over o0 (weak demand), with log-preference values (-2.1, 0.4, 1.7). Actions move the lab along the funnel: direct pitches (u0) are strongest from unmediated research s0, originals packaging (u1) from access in progress s1, and MTS collaboration (u2) best sustains realized distribution s2.

### Policy reading

The policy should read as a state-contingent funnel: pitch labs directly (u0) when belief favors s0, extend the originals format (u1) when engagement shows access in progress (s1), and collaborate with MTS (u2) once distribution is realized (s2). If access drifts back to s1 or s0, the policy should switch back to packaging or direct pitching; when the stage is ambiguous, information gain should keep earlier probing actions in play rather than locking onto one action.

## Idea and request

### Thesis

Research media is an access business: demand for science communication is already proven, the prestige bar is low, and a media platform that gives labs a distribution platform can catch spinouts early, build talent relationships, and create brand goodwill.

### Request or prediction

The essay proposes that a media operator could build research media by going directly to labs and giving them a distribution platform for their research, as an extension of originals or as a collaboration with MTS, yielding spinout discovery, talent-scouting relationships, and brand goodwill.

### Source excerpt

> There’s a massive demand for good science communication and research media. PMF is there and YC is already entering the market with its Paper Club series (160k+ views).

Source: [Research media as access](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--26) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Demand for good science communication and research media is already large, with proof points such as YC's Paper Club series (160k+ views) and visible PMF.
2. Research labs have valuable research but lack the science-communication support and distribution platform to reach broad audiences.
3. The bar for prestige research media is low, so a credible format can go directly to labs and give them a distribution platform for their research, as an extension of originals or a collaboration with MTS.
4. That access helps catch spinouts early (for example, Tutor Intelligence out of MIT CSAIL and many spinouts from the Fluid Interfaces group at MIT Media Lab).
5. It also builds relationships early to scout emerging talent from BAIR, SAIL, the Baker Lab, and elsewhere, whether to fund them or place them at a portco, especially if the next big waves are in bio and physical AI; and it builds goodwill that attaches to the a16z brand.

### Bottleneck

Turning proven demand for research media into a repeatable format that gets labs to participate and actually gives their research distribution access, while the prestige media bar remains low and the strategic benefits (spinout discovery, talent scouting, and brand goodwill) require sustained lab access.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A research-media editor or platform lead deciding how to give a research lab a distribution platform.
- **Preference (`C`):** C favors o2 (strong demand proof) over o1 (early engagement) over o0 (weak demand signal), with log-preference values (-2.1, 0.4, 1.7).
- **Dynamics (`B`):** B is stage-matched so action suitability depends on the inferred funnel stage. Direct pitching (u0) is strongest at moving unmediated research (s0) into access in progress (s1) with probability 0.48 but mostly holds engaged labs at s1 (0.85). Extending the originals format (u1) is the strongest route from s1 to realized access (s2) at 0.52 while staying unmediated with 0.65 from s0. Collaborating with MTS (u2) best sustains realized access (0.82 at s2) but is mostly ineffective at s0 (0.70 staying) and weaker than originals packaging at s1 (0.27 moving to s2). Realized access can drift back to s1 (0.31 under u0, 0.42 under u1, 0.15 under u2), re-triggering earlier funnel steps.
- **Prior (`D`):** D is concentrated at s0 (unmediated research), reflecting the premise that labs need a platform to distribute their research.
- **Key tradeoff:** Matching editorial effort to the lab's actual funnel stage — direct lab pitch, originals-format packaging, or MTS collaboration — versus spending effort on an action that does not fit the current stage; the model also trades immediate demand gains against the information gained by probing an uncertain stage.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unmediated research | Research lab output exists but has no public media distribution or audience access. |
| 1 | Access in progress | The lab is engaged with the media platform and its research is being packaged for science communication and distribution. |
| 2 | Distribution access realized | The lab's research reaches a broad audience through the research-media platform. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Weak demand signal | Little audience engagement, awareness, or demand is visible for the lab's research. |
| 1 | Early engagement signal | Some audience traction or editorial progress is appearing around the research media piece. |
| 2 | Strong demand proof | Strong audience demand or a proof point like the large viewership cited in the essay. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Pitch labs directly | Go directly to research labs and offer them a distribution platform for their research. |
| 1 | Extend originals format | Produce a research-media piece as an extension of the originals format. |
| 2 | Collaborate with MTS | Use a collaboration with MTS to publish and distribute research media. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `research_lab_media_signal` | `information` | Upstream observation of research output readiness and willingness of a lab to participate in a media distribution platform. |
| `audience_demand_signal` | `attention` | Observation of audience demand and engagement for science communication and research media. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `media_distribution_action` | `option` | A three-way editorial decision signal (direct lab pitch, originals-format extension, or MTS collaboration) that downstream media models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, labs reached through direct research media show measurable gains in audience access and research distribution, and audience demand sustains the research-media format.
- **Failure signal:** If tested, research-media pieces fail to attract audiences, labs report no distribution gains, or the format cannot be sustained beyond one-off pieces.
- **Observable metrics:**
  - audience views or reach per research-media piece
  - number of labs given a direct distribution platform
  - share of research-media output produced through direct pitches, originals extension, or MTS collaboration
  - research distribution or communication gains reported by labs
  - spinouts caught early, talent-scouting relationships, and brand goodwill from lab access

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP, refined in the v2 Active Inference pass to make action suitability state-contingent; it is not an empirical forecast or a test of the thesis.
- The model compresses the proposal into three media actions and three funnel states; the source's three benefits (spinout discovery, talent scouting, and brand goodwill) are not modeled as separate states, and the MTS collaboration is represented only as a distribution path.
- Matrix entries are illustrative priors chosen to encode qualitative claims, not estimates fitted to audience, viewership, or lab data.
- The 160k+ views cited in the source is a single example from the source, not a modeled measurement.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 3 of 3 |
| Action counts (u0 / u1 / u2) | 4 / 2 / 6 |
| Normalized action entropy | 0.921 |
| Max single-action share | 0.500 |
| Preference gain | +0.448 |
| Mean chosen expected utility (EU) | 0.350 |
| Mean chosen information gain (IG) | 0.267 |
| Policy entropy (normalized mean) | 0.560 |
| Belief entropy, initial → final | 0.284 → 0.811 (reduction -0.527) |
| EFE recomputation max abs error | 2.07e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 2 distinct actions, gates PASS → v2: 3 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M43.json`](../../evidence/active_inference/M43.json). Recomputed from `evidence/models/M43/extracted.json`, `evidence/models/M43/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M43/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M43/simulation.json`
- Model evidence summary: `evidence/models/M43/summary.json`
- Active-inference analysis: `evidence/active_inference/M43.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
