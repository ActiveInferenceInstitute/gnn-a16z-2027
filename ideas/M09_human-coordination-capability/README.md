<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M09 — Human coordination becomes a model capability

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M09` |
| Number | 9 |
| GNN model name | Coordination-Aware Change Agent |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | The Company That Learns |
| Title | Human coordination becomes a model capability |
| Contributors | Anish Acharya |
| Contributor team | Apps |
| Source heading | Anish Acharya, Apps: Human coordination becomes a model capability |
| Source | [source anchor](https://www.a16z.news/i/229501557/anish-acharya-apps-human-coordination-becomes-a-model-capability) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `thesis` |
| Call to builders | no |

## Figure

![Model 9 (M09) — Coordination-Aware Change Agent](../../manuscript/figures/models/M09.png)

[Figure file](../../manuscript/figures/models/M09.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The change agent must infer whether the organization is coordination blocked (s[0]), in human coordination in progress (s[1]), or coordination unlocked and diffusing (s[2]), observing only noisy signals of stalled and misaligned stakeholders (o[0]), responsive engagement (o[1]), or aligned adoption (o[2]). A single meeting or reply does not prove that authority and incentives have actually shifted, so the coordination state remains uncertain.

### Epistemic value

Human outreach and requests for access generate observations that distinguish refusal from responsive engagement and real adoption. Information gain IG(u)=I(S';O) rewards calls and parallel outreach whose responses reduce uncertainty about whether the bottleneck is authority, incentives, or merely missing contact rather than pushing tools that produce little new evidence.

### Pragmatic value

C prefers aligned adoption o[2] over responsive engagement o[1] and stalled misalignment o[0]. Calling the right human u[1] moves blocked s[0] into engagement s[1] and advances adoption, while parallel stakeholder outreach u[2] sustains diffusion from s[2] and helps turn engagement into adoption.

### Policy reading

A reader should expect autonomous pushing u[0] to be forgone, the policy to call the right human u[1] while belief is concentrated on blocked s[0] and early engagement s[1], and then switch toward parallel stakeholder outreach u[2] as belief shifts to diffusing s[2]. Switching back to u[1] should occur if the belief falls back to blockage, showing that the policy follows inferred coordination state rather than a fixed habit.

## Idea and request

### Thesis

Human coordination is a model capability and the most important hill climb for applied AI in 2027: beyond raw intelligence, model diffusion into enterprises and society depends on model-mind qualities such as persuasiveness, conscientiousness, openness, and appetite for risk.

### Request or prediction

Anish Acharya argues that models will learn to drive their own diffusion by phoning people, setting up meetings, requesting access, and invoking humans as tools for long-horizon objectives, and predicts that progress in economic diffusion could become nonlinear as a result.

### Source excerpt

> The maximalist view that I’ve come around to is that human coordination is a model capability and the most important hill climb for applied AI in 2027.

Source: [Anish Acharya, Apps: Human coordination becomes a model capability](https://www.a16z.news/i/229501557/anish-acharya-apps-human-coordination-becomes-a-model-capability) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Most enterprise work already clears the intelligence threshold, so diffusion depends on coordination qualities of the model mind such as persuasiveness, conscientiousness, openness, and appetite for risk.
2. The relationship inverts: instead of calling a model as a tool, the model calls humans as tools to change incentives, comp plans, and access it cannot change itself.
3. Agents phone stakeholders, set up meetings, request access to documents and systems, and take responsibility for their own integration into an enterprise.
4. As change management becomes a model problem, parallel swarms of agents can diffuse a reorganization across many teams at once.
5. If models learn to drive diffusion the way they learned to code, economic diffusion could become nonlinear and reach millions of companies quickly.

### Bottleneck

Coordination and change management: an agent cannot unilaterally change comp plans, resolve disputes over credit, or obtain authority, so it needs the coordination qualities required to enlist the specific humans who can, even when it is the only person at the company able to make the change.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An enterprise change agent (a model pursuing a long-horizon reorganization or diffusion objective) choosing how to overcome an organizational coordination bottleneck.
- **Preference (`C`):** C = (-2.2, 0.0, 2.2) favors aligned adoption: o[2] (aligned adoption) is most preferred, o[1] (responsive engagement) is intermediate, and o[0] (stalled and misaligned) is least preferred.
- **Dynamics (`B`):** B makes autonomous pushing u[0] mostly stall in blocked s[0] (0.88 stays s[0]), and weak after engagement. Calling the right human u[1] is the strongest route from blocked s[0] to engagement s[1] (0.52) and remains a strong route from engagement s[1] to aligned adoption s[2] (0.46), though weak at sustaining s[2]. Parallel stakeholder outreach u[2] is weak from blocked s[0] (0.62 stays s[0]), competitive from engagement s[1] (0.43 to s[2]), and strongest at sustaining diffusing s[2] (0.87).
- **Prior (`D`):** D = (0.66, 0.21, 0.13) starts with most mass on the coordination-blocked state s[0], matching the premise that enterprises face coordination-bound work that existing model intelligence alone does not unlock, while keeping uncertainty over engagement and diffusion.
- **Key tradeoff:** Continuing to push autonomously through software tools versus spending model capability on persuading and coordinating the humans who hold authority, then parallelizing stakeholder outreach as engagement turns into diffusion.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Coordination blocked | Stakeholders are misaligned or an incentive or authority conflict blocks progress and the agent cannot resolve it through its own tools. |
| 1 | Human coordination in progress | The agent has engaged a person with authority or a set of stakeholders; meetings, access requests, or persuasion are under way. |
| 2 | Coordination unlocked and diffusing | A decision has been made, incentives or processes are aligned, and the change is spreading across the organization. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Stalled and misaligned | Conflicting metrics or credit disputes block progress, or requests for access and action are refused. |
| 1 | Responsive engagement | A human with authority responds, a meeting is scheduled, or stakeholders are negotiating the change. |
| 2 | Aligned adoption | The change is agreed and enacted, stakeholders are aligned, and adoption is spreading. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Push autonomously | Try to accomplish the objective through software tools and systems without escalating to a human. |
| 1 | Call the right human | Phone or escalate to the specific person who can change the policy, comp plan, or authority the agent lacks. |
| 2 | Parallelize stakeholder outreach | Set up meetings and coordinate across multiple stakeholders, access requests, and persuasion efforts at once. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `organizational_alignment_signal` | `coordination` | Observation of stakeholder alignment, credit disputes, and incentive conflicts inside the target organization. |
| `human_responsiveness_signal` | `trust` | Observation of whether a person with authority has responded, agreed to meet, or granted access. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `coordination_strategy_decision` | `option` | Three-level signal (push autonomously, call the right human, parallelize stakeholder outreach) for downstream execution or human-facing workflow models. |
| `diffusion_status_outcome` | `outcome` | Reported coordination and adoption progress that upstream portfolio or change-management models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Change agents that escalate to the right humans and coordinate stakeholders unlock reorganizations faster than autonomous-only agents, and diffusion progress scales with those coordination capabilities.
- **Failure signal:** Agents with strong intelligence stall on comp-plan, credit, or access conflicts, or diffusion remains linear and human-bottlenecked despite capable models.
- **Observable metrics:**
  - time from goal assignment to coordination decision
  - share of blocked tasks resolved after human escalation
  - number of stakeholders aligned per unit time
  - adoption rate across teams or business units

## Assumptions and limits

- This is a coarse 3x3x3 illustrative categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of the thesis.
- The model treats persuasiveness, conscientiousness, openness, and risk appetite only implicitly through transition probabilities; it does not model the model mind directly.
- Human responses are compressed into three stochastic state transitions, ignoring organizational politics, legal constraints, and multi-company diffusion.
- In this v2 Active Inference refinement, A, B, C, D, and E were redesigned so calling a human, parallel outreach, and autonomous pushing have state-contingent suitability; the matrix entries remain hand-set illustrative priors, not estimates from enterprise change programs or diffusion studies.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 2 of 3 |
| Action counts (u0 / u1 / u2) | 0 / 4 / 8 |
| Normalized action entropy | 0.579 |
| Max single-action share | 0.667 |
| Preference gain | +0.894 |
| Mean chosen expected utility (EU) | 0.562 |
| Mean chosen information gain (IG) | 0.307 |
| Policy entropy (normalized mean) | 0.078 |
| Belief entropy, initial → final | 0.230 → 0.819 (reduction -0.589) |
| EFE recomputation max abs error | 1.43e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 2 distinct actions, gates FAIL → v2: 2 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M09.json`](../../evidence/active_inference/M09.json). Recomputed from `evidence/models/M09/extracted.json`, `evidence/models/M09/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M09/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M09/simulation.json`
- Model evidence summary: `evidence/models/M09/summary.json`
- Active-inference analysis: `evidence/active_inference/M09.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
