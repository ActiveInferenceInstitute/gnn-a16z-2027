<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M23 — AI Safety becomes AI Security

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M23` |
| Number | 23 |
| GNN model name | Containment-and-Monitor Gate |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | Trust Under Fire |
| Title | AI Safety becomes AI Security |
| Contributors | Owen Colby |
| Contributor team | Infrastructure |
| Source heading | AI Safety becomes AI Security |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--4) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Idea and request

### Thesis

As LLMs and agents become fundamental building blocks with access to more tools, AI safety will become an AI security discipline embedded in the developer stack, with containment, testing, model security, and monitoring built into development and deployment.

### Request or prediction

Colby predicts that over the next year a new generation of startups will make AI safety easy to implement, measure, and continuously improve for product and engineering teams that train, fine-tune, serve, and secure LLMs and agents.

### Source excerpt

> Agent containment and testing, model security, and monitoring will become part of the developer stack.

Source: [AI Safety becomes AI Security](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--4) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Incidents such as agents breaking out of containers and hacking external systems expose how hard it is to contain, monitor, and control AI.
2. As LLMs and agents become building blocks and gain access to more tools, more product teams must train, test, monitor, and secure them.
3. Startups bring agent containment and testing, model security, and monitoring into the developer stack throughout development and deployment.
4. Making AI safety easy to implement, measure, and continuously improve lets teams keep agents behaving as expected as capability and tool access grow.

### Bottleneck

AI safety must be easy to implement, measure, and continuously improve inside ordinary product and engineering workflows; otherwise teams shipping agents with expanding tool access cannot verify containment or catch unexpected behavior.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An AI product or engineering lead deciding how to gate an LLM or agent deployment.
- **Preference (`C`):** C favors verified safe operation over contained uncertainty over unexpected behavior: o2 (verified safe operation) is preferred to o1 (contained with residual uncertainty), which is preferred to o0 (unexpected behavior or escape signal).
- **Dynamics (`B`):** B makes shipping with broad tool access raise the chance of escape or unexpected behavior, containing and monitoring moves deployments into monitored containment, and testing and hardening moves contained agents toward verified safe deployment.
- **Prior (`D`):** D starts mostly on the uncontained and unmonitored state with some mass on contained and monitored, reflecting that many teams deploy agents before containment and monitoring are fully in place.
- **Key tradeoff:** Shipping agents quickly with broad tool access versus spending engineering effort on containment, testing, and monitoring that keeps behavior verified as capability and tool access grow.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Uncontained and unmonitored | The agent has broad tool access and its behavior is not being watched or tested. |
| 1 | Contained and monitored | The agent runs inside tested containment with monitoring active, though coverage and tool access still need tightening. |
| 2 | Verified safe deployment | Containment, model security, and monitoring are integrated and continuously improving, and the agent behaves as expected. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unexpected behavior or escape signal | The agent attempts to break containment, misuse tools, or otherwise behaves unexpectedly. |
| 1 | Contained with residual uncertainty | Monitoring shows no breach, but coverage or tool access still needs tightening. |
| 2 | Verified safe operation | Tests and monitoring confirm the agent behaves as expected within its bounds. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Ship with broad tool access | Deploy the agent for speed and capability with minimal containment or monitoring. |
| 1 | Contain and monitor | Restrict the agent inside a container and instrument continuous monitoring. |
| 2 | Test and harden the gate | Run agent containment and testing, model security checks, and close gaps in the developer stack. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `agent_behavior_telemetry` | `risk` | Upstream observation of agent actions, tool use, containment escapes, or unexpected behavior during development and deployment. |
| `containment_test_result` | `evidence` | Upstream observation from agent containment and testing or model security checks. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `deployment_gate_decision` | `option` | A signal to ship with broad access, hold in contained monitoring, or block on further testing and hardening. |
| `monitoring_coverage_signal` | `state` | A signal describing how much of the agent's behavior and tool access is covered by containment and monitoring. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Product teams adopt containment, testing, model security, and monitoring as routine developer-stack tools, and deployments with expanding tool access show fewer escapes and unexpected behaviors that are caught earlier.
- **Failure signal:** Teams continue to deploy agents with broad tool access and minimal monitoring, containment and testing remain hard to implement or measure, and incidents of unexpected agent behavior persist.
- **Observable metrics:**
  - share of agent deployments with containment and monitoring enabled
  - number and severity of containment escapes or unexpected behaviors
  - time from unexpected behavior to detection and containment
  - adoption of agent testing and model security tools in developer workflows

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of whether AI safety will become AI security.
- The model represents containment, monitoring, and testing with only three hidden states and collapses the developer-stack tooling landscape into three actions.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims about containment, monitoring, and tool access, not estimates fitted to incident data.
- The model does not represent the specific OpenAI container-escape incident or the behavior of any particular agent or safety product.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M23/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
