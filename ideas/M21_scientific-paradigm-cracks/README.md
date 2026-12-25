<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M21 — Cracks in the scientific paradigm begin to show

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M21` |
| Number | 21 |
| GNN model name | Anomaly-Replication Paradigm Probe |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Life, Reengineered |
| Title | Cracks in the scientific paradigm begin to show |
| Contributors | Tom Hollands |
| Contributor team | New Media |
| Source heading | Tom Hollands, New Media: Cracks in the scientific paradigm begin to show |
| Source | [source anchor](https://www.a16z.news/i/229501557/tom-hollands-new-media-cracks-in-the-scientific-paradigm-begin-to-show) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 21 (M21) — Anomaly-Replication Paradigm Probe](../../manuscript/figures/models/M21.png)

[Figure file](../../manuscript/figures/models/M21.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The research lead must infer the epistemic status of an anomalous claim: whether it is a dismissible fringe anomaly, an independently replicated result, or a paradigm-crack anomaly that resists existing theory. Evidence is noisy and mixed, so the status must be inferred from partial replication signals.

### Epistemic value

Independent replication resolves whether a fringe claim is artifact or real, and theoretical reconciliation tests whether a replicated result genuinely resists existing explanations; expected state information gain rewards the probing action that most reduces uncertainty about the anomaly's status.

### Pragmatic value

C prefers firm replicated results (o2) over replication in progress (o1) over dismissible anomalies (o0). Replication moves fringe claims to replicated results, theoretical reconciliation moves replicated results to paradigm cracks, and dismissal pulls results back toward the fringe.

### Policy reading

The active-inference policy should replicate when the anomaly is still dismissed fringe, shift to theoretical reconciliation once a result is replicated, and continue confirming a paradigm crack rather than dismissing it; dismissal is the habit prior but has low expected utility, so the policy should almost never choose it.

## Idea and request

### Thesis

The current scientific paradigm of the Standard Model, general relativity, and a reductionist outlook has passed exacting tests but does not fit into one complete account of nature, and in 2027 unusual claims will become firm experimental results through independent replication and force new theories.

### Request or prediction

Hollands predicts that in 2027 some observations now dismissed as fringe will be independently replicated, draw serious scientific and media attention, and resist existing explanations, beginning a paradigm shift like the one special relativity brought about.

### Source excerpt

> I think 2027 will be the year cracks in the current scientific paradigm begin to show.

Source: [Tom Hollands, New Media: Cracks in the scientific paradigm begin to show](https://www.a16z.news/i/229501557/tom-hollands-new-media-cracks-in-the-scientific-paradigm-begin-to-show) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. The current paradigm combines the Standard Model and general relativity with a reductionist outlook yet leaves empirical data unreconciled with theory.
2. Clues come from observations now dismissed as fringe, such as candidate flashes in pre-Sputnik sky photographs, the Baltic Sea anomaly, and reported telepathy involving nonspeaking autistic people.
3. Independent replication turns some unusual claims into firm experimental results.
4. Replicated results that resist existing explanations draw serious attention and force new theories to account for them, starting a paradigm shift.

### Bottleneck

The binding constraint is independent replication: unusual claims remain fringe until multiple independent experiments confirm them as firm results, and only then can they resist existing explanations and force theoretical revision.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A scientific community lead or research program director deciding how to treat an anomalous observation.
- **Preference (`C`):** C favors firm replicated anomalies over replication in progress over dismissible anomalies: o2 (firm replicated result) is preferred to o1 (replication in progress), which is preferred to o0 (dismissible anomaly).
- **Dynamics (`B`):** B makes dismissal push anomalies back toward the fringe even when they have been replicated, independent replication converts fringe claims into replicated results and consolidates firm results, and theoretical reconciliation converts replicated results into paradigm cracks while being less effective on dismissed fringe claims.
- **Prior (`D`):** D starts mostly on the dismissed-fringe state with some mass on replication in progress, reflecting that the essay's candidate clues are currently dismissed as fringe.
- **Key tradeoff:** Dismissing unusual claims to protect normal science versus spending resources on independent replication and theory work that could expose a paradigm crack.
- **Horizon:** 20 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Dismissed fringe anomaly | The observation is treated as noise or artifact outside the current scientific paradigm. |
| 1 | Independently replicated result | The unusual claim has survived independent replication but still resists existing explanation. |
| 2 | Paradigm-crack anomaly | The replicated result forces theory revision and draws serious scientific and media attention. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Dismissible anomaly | A single-lab, low-credibility, or artifact-consistent report that the paradigm can dismiss. |
| 1 | Replication in progress | Independent groups are attempting replication with partial or mixed signal. |
| 2 | Firm replicated result | Independent replication confirms a result that existing theory cannot explain. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Dismiss as fringe | Treat the claim as noise and allocate no replication or theory resources to it. |
| 1 | Attempt independent replication | Run independent experiments to test whether the unusual claim is real. |
| 2 | Seek theoretical reconciliation | Try to explain the anomaly within existing theory or build a new theory that accounts for it. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `anomaly_claim_signal` | `evidence` | Upstream report of an unusual observation or claim that is not yet reconciled with current theory. |
| `independent_replication_signal` | `evidence` | Upstream observation of whether independent groups have replicated the claim and how firmly. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `replication_priority` | `attention` | A signal ranking which fringe claims deserve independent replication effort. |
| `paradigm_crack_signal` | `state` | A signal that a replicated anomaly resists existing explanations and demands theoretical revision. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** In 2027 several previously fringe claims are independently replicated, attract serious scientific and media attention, and resist existing explanations enough that new theoretical work is forced to account for them.
- **Failure signal:** Unusual claims fail independent replication or remain dismissed without rigorous tests, and no replicated anomaly resists the existing paradigm.
- **Observable metrics:**
  - number of fringe claims that pass independent replication
  - number of independent groups attempting replication
  - scientific and media attention devoted to replicated anomalies
  - number of new theoretical proposals that account for anomalies

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of whether a paradigm shift will occur in 2027.
- The model treats the specific fringe examples named in the essay only as generic anomalies and does not evaluate their scientific merit.
- Matrix entries are illustrative priors chosen in the v2 Active Inference refinement to encode state-contingent treatment of anomalies: replication converts fringe claims, theoretical reconciliation produces paradigm cracks, and dismissal pushes results back toward the fringe; they are not estimates fitted to scientific data.
- The model collapses a complex social process of scientific attention and theory change into three hidden states and three actions.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 2 of 3 |
| Action counts (u0 / u1 / u2) | 0 / 14 / 6 |
| Normalized action entropy | 0.556 |
| Max single-action share | 0.700 |
| Preference gain | +1.327 |
| Mean chosen expected utility (EU) | 0.953 |
| Mean chosen information gain (IG) | 0.222 |
| Policy entropy (normalized mean) | 0.420 |
| Belief entropy, initial → final | 0.256 → 0.353 (reduction -0.097) |
| EFE recomputation max abs error | 2.51e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 2 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M21.json`](../../evidence/active_inference/M21.json). Recomputed from `evidence/models/M21/extracted.json`, `evidence/models/M21/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M21/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M21/simulation.json`
- Model evidence summary: `evidence/models/M21/summary.json`
- Active-inference analysis: `evidence/active_inference/M21.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
