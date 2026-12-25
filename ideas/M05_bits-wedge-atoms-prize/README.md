<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M05 — Bits are the wedge, atoms are the prize

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M05` |
| Number | 5 |
| GNN model name | Bits-to-Atoms Crossing |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Intelligence Gets Physical |
| Title | Bits are the wedge, atoms are the prize |
| Contributors | Troy Kirwin |
| Contributor team | Speedrun |
| Source heading | Troy Kirwin, Speedrun: Bits are the wedge, atoms are the prize |
| Source | [source anchor](https://www.a16z.news/i/229501557/troy-kirwin-speedrun-bits-are-the-wedge-atoms-are-the-prize) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 5 (M05) — Bits-to-Atoms Crossing](../../manuscript/figures/models/M05.png)

[Figure file](../../manuscript/figures/models/M05.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

A software-native founder cannot directly observe whether the vertical startup has truly crossed into atoms or is only accumulating software traction; observations are bits-only traction, partial-autonomy atoms, or autonomous physical work, and deployment data are sparse, so the true crossing stage must be inferred.

### Epistemic value

Deploying glasses and teleoperation spreads predicted outcomes across bits-only, assisted, and autonomous stages and generates training data, so it carries high expected state information gain I(S';O) when the crossing stage is uncertain; field footage and partial-autonomy readouts resolve whether the team is ready to own machines.

### Pragmatic value

C = (-1.15, 0.17, 1.08) prefers autonomous physical work over partial-autonomy atoms over bits-only traction. Autonomous fleet deployment converts an assisted team into owned autonomous operations and expands them once owned, while deepening the bits operating system alone yields the least preferred observation at maturity.

### Policy reading

The policy should deploy glasses and teleoperation when the team is bits-only or the crossing is uncertain, commit to an autonomous fleet once assisted deployment is evidenced, and keep expanding owned operations at maturity with a residual teleoperation share, because assisted deployment stays within a small expected-free-energy margin of fleet expansion; renewed bits-OS work should appear only if observations fall back toward bits-only traction.

## Idea and request

### Thesis

In 2027, leading software founding teams will cross from bits into atoms, using software ownership of a vertical as the wedge and newly off-the-shelf hardware, robotic foundation models, and teleoperation to deploy machines without a hardware co-founder.

### Request or prediction

Kirwin predicts the strongest software teams will cross into the physical world in 2027 as robotic foundation models turn manipulation into an API, hardware becomes a catalog item, and teleoperation lets teams ship partial autonomy and improve weekly, starting with AI wearable glasses that guide frontline workers and collect training data.

### Source excerpt

> In 2027, the strongest software founding teams will start crossing the chasm into the physical world.

Source: [Troy Kirwin, Speedrun: Bits are the wedge, atoms are the prize](https://www.a16z.news/i/229501557/troy-kirwin-speedrun-bits-are-the-wedge-atoms-are-the-prize) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Software-native outsider founders already own the operating system of niche vertical businesses in bits—order flow, bill of parts, customer communications—plus distribution and trust.
2. Robotic foundation models turn manipulation into an API, off-the-shelf arms, quadrupeds, mobile bases, and humanoids become catalog items, and teleoperation lets teams ship at partial autonomy and improve weekly.
3. The stack removes the controls engineer, motion-planning PhD, and systems integrator, leaving perception, orchestration, integration, and distribution as software and operations work.
4. AI wearable glasses with real-time voice and vision become the first physical glimpse, guiding frontline workers while every hour of footage trains the robot that eventually does the job.
5. Vertical startups progress from selling software to selling knowledge work to owning and deploying the machines that do physical work.

### Bottleneck

Bits-to-atoms is the rarest trick in tech because it demands a different specialization: a team that can ship code is not inherently a team that can ship hardware, run a factory, or manage a fleet, and most earlier attempts failed.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Software-native founder in a niche vertical choosing the next step in crossing from bits into physical operations.
- **Preference (`C`):** C = (-1.15, 0.17, 1.08) favors machines doing physical work: o2 (autonomous physical work) is preferred to o1 (partial-autonomy atoms), which is preferred to o0 (bits-only traction).
- **Dynamics (`B`):** B makes deepening the bits operating system sticky in a bits-only team (0.89 on s0) and a losing move once atoms are owned (only 0.35 on s2, with 0.46 slipping back to assisted deployment); deploying glasses and teleoperation moves a bits-only team into assisted deployment with physical training data (0.64) and tapers at autonomy (0.53 on s2); deploying an autonomous fleet stalls from bits-only (0.47 on s1, only 0.20 on s2), converts an assisted team into owned operations (0.54 on s2 from s1), and expands a mature fleet (0.77 on s2).
- **Prior (`D`):** D = (0.75, 0.18, 0.07) starts mostly in the bits-only wedge state because software founding teams begin with software ownership and distribution, with residual uncertainty about field deployment activity so observation still redirects action.
- **Key tradeoff:** Deepening the bits operating system as the native software wedge, deploying glasses and teleoperation to accumulate physical data at partial autonomy, and committing to an autonomous fleet only after assisted deployment, versus over-investing in bits alone or jumping straight to owned machines.
- **Horizon:** 18 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Bits-only wedge | Team owns the vertical's software operating system and customer trust but has not yet deployed machines or collected physical operational data. |
| 1 | Assisted atoms deployment | Team deploys AI wearable glasses or teleoperated machines at partial autonomy, guiding frontline workers and accumulating training data weekly. |
| 2 | Owned autonomous operations | Team owns and deploys machines that perform physical work using accumulated data, robotic foundation models, catalog hardware, and software orchestration. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Bits-only traction | Software adoption and vertical trust are observed, with little or no physical deployment data or machine operations. |
| 1 | Partial-autonomy atoms | Glasses-guided or teleoperated workflows are shipping and generating footage and training data, with humans still doing the physical work. |
| 2 | Autonomous physical work | Deployed machines perform the physical work with software orchestration and fleet operations. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Deepen the bits operating system | Strengthen ownership of order flow, bill of parts, customer communications, and other software systems of record in the vertical. |
| 1 | Deploy glasses and teleoperation | Ship AI wearable glasses with real-time voice and vision or teleoperation so frontline work ships at partial autonomy and generates training data. |
| 2 | Deploy autonomous machine fleet | Commit to owned and operated machines using robotic foundation models and off-the-shelf hardware to perform physical work. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `vertical_os_strength` | `information` | Observed ownership of the vertical's software operating system, order flow, customer communications, and distribution trust. |
| `autonomy_stack_readiness` | `capability` | Observed maturity of robotic foundation models, catalog hardware, teleoperation tooling, and AI wearable glasses available to the team. |
| `field_footage_signal` | `evidence` | Hours of glasses and teleoperation footage plus deployment outcomes available as training data for eventual autonomous machines. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `crossing_action_signal` | `option` | Chosen crossing step (deepen bits OS, deploy glasses/teleop, or deploy autonomous fleet) that robotics and fleet models can treat as an observation. |
| `crossing_stage_state` | `state` | Inferred bits-to-atoms crossing stage passed to robotics, hardware, and vertical-software models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Software-native teams with vertical distribution and trust deploy glasses, teleoperation, and then owned autonomous machines in the field without needing a hardware co-founder, while footage converts into improving autonomous performance.
- **Failure signal:** Software teams remain stuck in bits or stall in partial-autonomy pilots, unable to ship hardware, run a factory, or manage a fleet, repeating earlier failed crossings.
- **Observable metrics:**
  - share of vertical software teams with physical deployments
  - time from bits-only product to first deployed machines
  - hours of glasses and teleoperation footage collected
  - share of physical operations executed at partial or full autonomy
  - share of deployments using off-the-shelf hardware versus custom builds

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical startup-outcome model or a forecast for any specific vertical or team.
- It collapses distinct physical embodiments—wearable glasses, teleoperated arms, quadrupeds, mobile bases, humanoids, and fleets—into a single assisted-to-autonomous progression.
- It assumes robotic foundation models, catalog hardware, and teleoperation keep lowering integration burden; if those enablers stall, the transition probabilities overstate how easily teams cross.
- Capital intensity, regulation, failure and exit dynamics, and vertical heterogeneity are not modeled; matrix entries and the 18-step horizon are illustrative priors, not fitted to startup data.
- This v2 Active Inference refinement makes bits-OS, glasses/teleoperation, and autonomous-fleet actions state-contingent and adds an explicit pragmatic/epistemic decomposition; probabilities remain illustrative priors designed to show belief-contingent switching, not fitted startup outcomes.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 3 of 3 |
| Action counts (u0 / u1 / u2) | 5 / 4 / 9 |
| Normalized action entropy | 0.944 |
| Max single-action share | 0.500 |
| Preference gain | +0.654 |
| Mean chosen expected utility (EU) | 0.302 |
| Mean chosen information gain (IG) | 0.350 |
| Policy entropy (normalized mean) | 0.558 |
| Belief entropy, initial → final | 0.174 → 0.340 (reduction -0.165) |
| EFE recomputation max abs error | 1.81e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 2 distinct actions, gates FAIL → v2: 3 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M05.json`](../../evidence/active_inference/M05.json). Recomputed from `evidence/models/M05/extracted.json`, `evidence/models/M05/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M05/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M05/simulation.json`
- Model evidence summary: `evidence/models/M05/summary.json`
- Active-inference analysis: `evidence/active_inference/M05.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
