<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M23 — AI Safety becomes AI Security

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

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

## Figure

![Model 23 (M23) — Containment-and-Monitor Gate](../../manuscript/figures/models/M23.png)

[Figure file](../../manuscript/figures/models/M23.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The product or engineering lead must infer the agent's true safety posture: whether it is uncontained and unmonitored, contained and monitored, or verified safe deployment. Telemetry is noisy and escapes are rare, so containment status must be inferred from monitoring and testing signals rather than assumed.

### Epistemic value

Containing and monitoring makes agent behavior observable, and testing and hardening probes containment boundaries and model security; expected state information gain rewards the action that best separates unexpected behavior from verified safe operation before granting broad tool access.

### Pragmatic value

C prefers verified safe operation (o2) over contained with residual uncertainty (o1) over unexpected behavior or escape signals (o0). Containment and monitoring rescues uncontained agents, testing and hardening produces verified safe deployment, and shipping broad access from an unverified state raises escape risk.

### Policy reading

The policy should contain and monitor when uncontained, test and harden when contained, and widen tool access only once safety is verified, returning to containment and hardening whenever telemetry suggests containment slipped; broad shipping should not be chosen from an uncontained belief.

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
- **Dynamics (`B`):** B makes shipping with broad tool access fail from an uncontained state but productively widen a verified safe deployment while occasionally reopening containment gaps, containing and monitoring moves uncontained deployments into monitored containment, and testing and hardening moves contained agents toward verified safe deployment.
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
- Matrix entries are illustrative priors chosen in the v2 Active Inference refinement to encode state-contingent gating: containment rescues uncontained agents, testing and hardening verifies safety, and broad tool access widens only a verified deployment while reopening containment gaps; they are not estimates fitted to incident data.
- The model does not represent the specific OpenAI container-escape incident or the behavior of any particular agent or safety product.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 3 of 3 |
| Action counts (u0 / u1 / u2) | 4 / 3 / 5 |
| Normalized action entropy | 0.981 |
| Max single-action share | 0.417 |
| Preference gain | +0.650 |
| Mean chosen expected utility (EU) | 1.021 |
| Mean chosen information gain (IG) | 0.226 |
| Policy entropy (normalized mean) | 0.531 |
| Belief entropy, initial → final | 0.797 → 0.554 (reduction +0.242) |
| EFE recomputation max abs error | 2.30e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 3 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M23.json`](../../evidence/active_inference/M23.json). Recomputed from `evidence/models/M23/extracted.json`, `evidence/models/M23/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M23/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M23/simulation.json`
- Model evidence summary: `evidence/models/M23/summary.json`
- Active-inference analysis: `evidence/active_inference/M23.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
