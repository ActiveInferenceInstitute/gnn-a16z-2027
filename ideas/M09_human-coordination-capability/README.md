<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M09 — Human coordination becomes a model capability

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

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
- **Preference (`C`):** C favors aligned adoption: o2 (aligned adoption) is preferred to o1 (responsive engagement), which is preferred to o0 (stalled and misaligned).
- **Dynamics (`B`):** B makes autonomous pushing mostly stall in the blocked state, makes calling the right human the strongest single route from blocked to engagement and from engagement to aligned adoption, and makes parallel stakeholder outreach especially effective at turning engagement into diffusion while remaining modest when no human has engaged yet.
- **Prior (`D`):** D starts with most mass on the coordination-blocked state, matching the premise that enterprises face coordination-bound work that existing model intelligence alone does not unlock.
- **Key tradeoff:** Continuing to push autonomously through software tools versus spending model capability on persuading and coordinating the humans who hold authority and can change incentives.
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
- Matrix entries are hand-set illustrative priors, not estimates from enterprise change programs or diffusion studies.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M09/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
