<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M22 — The cyber stack (finally) gets rebuilt for efficacy

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M22` |
| Number | 22 |
| GNN model name | Continuous-Efficacy Defense Stack |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | Trust Under Fire |
| Title | The cyber stack (finally) gets rebuilt for efficacy |
| Contributors | Stephenie Zhang |
| Contributor team | Growth |
| Source heading | The cyber stack (finally) gets rebuilt for efficacy |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--3) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 22 (M22) — Continuous-Efficacy Defense Stack](../../manuscript/figures/models/M22.png)

[Figure file](../../manuscript/figures/models/M22.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The security lead must infer the true efficacy and exposure posture of the cyber stack: whether it is bloated and unproven, continuously tested, or lean and efficacy-proven. Procurement claims and coverage reports are noisy, so whether products actually stop attacks and contain damage has to be inferred from testing evidence.

### Epistemic value

Deploying defensive agent swarms produces continuous probing evidence that exposes gaps and reveals whether products stop attacks, contain damage, and close paths; expected state information gain favors testing when efficacy is unmeasured rather than adding more unproven tools.

### Pragmatic value

C prefers demonstrated efficacy with contained exposure (o2) over gaps exposed by testing (o1) over unproven coverage or expanding exposure (o0). Continuous testing moves the stack out of bloat, subtracting and narrowing converts a tested stack into a lean proven one, and buying another tool expands exposure.

### Policy reading

The policy should test continuously while stack efficacy is unproven, subtract and narrow once gaps are exposed, and return to continuous testing whenever the lean stack slips back toward exposed gaps; buying another tool is the habit prior but should be dominated by testing and subtraction because it worsens exposure.

## Idea and request

### Thesis

In 2027 the enterprise cyber stack will be rebuilt around machine-speed defensive agent swarms that continuously test and operate it, making efficacy measurable and forcing turnover toward fewer, proven products with narrower exposure.

### Request or prediction

Zhang predicts that tools built for human analysts, alert queues, and periodic assessments will give way to agentic defenses that continuously probe and operate the stack, and argues that rebuilding will require subtraction — retiring unnecessary products and narrowing connections — so every product justifies both its protection and the exposure it introduces.

### Source excerpt

> Efficacy will finally become continuously measurable, forcing a turnover in which products earn a place in the stack.

Source: [The cyber stack (finally) gets rebuilt for efficacy](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--3) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Offensive agents make tailored attacks cheap enough that previously uneconomical targets are now worth attacking.
2. Defensive swarms of agents face offensive swarms, continuously probing, learning, and adapting while operating the stack.
3. Continuous testing exposes whether products actually stop attacks, contain damage, and close paths, making efficacy measurable.
4. Measurable efficacy forces turnover in which products earn their place, and subtraction retires unnecessary tools and connections that expand attack surface.

### Bottleneck

Proving the whole system works is hard: procurement and coverage claims can add tools even when efficacy is unproven, and more tools with expanded permissions and connections can increase risk rather than reduce it.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A CISO or security engineering lead deciding how to evolve an enterprise cyber stack against agentic offense.
- **Preference (`C`):** C favors demonstrated efficacy with contained exposure over exposed gaps over unproven coverage: o2 is preferred to o1, which is preferred to o0.
- **Dynamics (`B`):** B makes buying another tool bloat the stack and expand exposure, deploying a defensive swarm moves the stack into continuous testing, and subtracting and narrowing moves a tested stack toward lean proven efficacy; from a lean proven stack, continued testing maintains measurable efficacy, subtraction keeps it narrow, and buying tools degrades back toward bloat.
- **Prior (`D`):** D starts mostly on the bloated unproven stack with some mass on continuous testing, reflecting the legacy stack of overlapping tools the essay describes.
- **Key tradeoff:** Adding tools to claim coverage versus subtracting products and connections and continuously testing the remaining stack to prove efficacy and narrow exposure.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Bloated unproven stack | Many overlapping tools with unmeasured efficacy and an expanded attack surface. |
| 1 | Continuously tested stack | Defensive agents are probing and operating the stack, exposing gaps and making efficacy measurable. |
| 2 | Lean efficacy-proven stack | Unnecessary products and connections are removed and every remaining product is justified by protection and bounded exposure. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unproven coverage or expanding exposure | Coverage is claimed but system efficacy is unknown or attack surface is growing. |
| 1 | Gaps exposed by testing | Continuous testing reveals products or paths that fail to stop attacks or over-expose the enterprise. |
| 2 | Efficacy demonstrated and exposure contained | Products stop attacks, contain damage, close paths, and keep reach narrow. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Buy another tool | Add another product to demonstrate coverage under the legacy procurement pattern. |
| 1 | Deploy defensive swarm to test | Continuously probe and operate the stack with defensive agents to expose whether it works. |
| 2 | Subtract and narrow | Retire unnecessary products, remove nonessential connections, and narrow what a compromised application can reach. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `offensive_activity_signal` | `risk` | Upstream observation of agentic attacks, newly disclosed bugs, or campaigns against the enterprise. |
| `continuous_efficacy_telemetry` | `evidence` | Upstream observation from defensive agents probing whether products stop attacks, contain damage, and close paths. |
| `stack_exposure_inventory` | `state` | Upstream inventory of products, permissions, and connections that define the attack surface. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `stack_subtraction_decision` | `option` | A signal to retire or retain products and connections based on measured efficacy and exposure. |
| `defensive_swarm_task` | `attention` | A signal directing defensive agents to probe specific products or paths in the stack. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Enterprises can continuously measure whether products stop attacks and contain damage, retire unnecessary tools and connections, and show a smaller justified stack with lower exposure and better attack outcomes.
- **Failure signal:** Stacks keep growing through procurement while efficacy remains unproven, or continuous testing does not change which products remain or reduce exposure.
- **Observable metrics:**
  - number of products and connections in the stack
  - measured attack-stop and damage-containment rates per product
  - time from gap discovery to product retirement or remediation
  - attack surface reachable from a compromised application

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of whether the cyber stack will be rebuilt in 2027.
- The model collapses procurement, continuous testing, and subtraction into three actions and represents stack efficacy with only three hidden states.
- Matrix entries are illustrative priors chosen in the v2 Active Inference refinement to encode state-contingent stack evolution: continuous testing moves out of bloat, subtraction produces lean proven efficacy, and buying tools expands exposure; they are not estimates fitted to security incident data.
- The model does not represent the adversarial arms race between offensive and defensive swarms beyond the observation and transition probabilities.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 2 of 3 |
| Action counts (u0 / u1 / u2) | 0 / 5 / 7 |
| Normalized action entropy | 0.618 |
| Max single-action share | 0.583 |
| Preference gain | +0.947 |
| Mean chosen expected utility (EU) | 1.002 |
| Mean chosen information gain (IG) | 0.249 |
| Policy entropy (normalized mean) | 0.400 |
| Belief entropy, initial → final | 0.832 → 0.772 (reduction +0.061) |
| EFE recomputation max abs error | 1.94e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 2 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M22.json`](../../evidence/active_inference/M22.json). Recomputed from `evidence/models/M22/extracted.json`, `evidence/models/M22/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M22/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M22/simulation.json`
- Model evidence summary: `evidence/models/M22/summary.json`
- Active-inference analysis: `evidence/active_inference/M22.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
