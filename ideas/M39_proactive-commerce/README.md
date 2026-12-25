<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M39 — Agents and devices unlock ‘proactive commerce’: buy before you ask

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M39` |
| Number | 39 |
| GNN model name | Pre-Intent Proactive Commerce |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | Agents and devices unlock ‘proactive commerce’: buy before you ask |
| Contributors | Noah Levine |
| Contributor team | Frontier |
| Source heading | Agents and devices unlock ‘proactive commerce’: buy before you ask |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--22) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 39 (M39) — Pre-Intent Proactive Commerce](../../manuscript/figures/models/M39.png)

[Figure file](../../manuscript/figures/models/M39.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The proactive shopping agent cannot directly observe whether its context is under-informed s[0], signal-rich but ambiguous s[1], or confirmed s[2]; it must infer context sufficiency from noisy device-derived observations o[0..2] before acting without an explicit request.

### Epistemic value

Suggesting from device signals (u[1]) elicits and reveals whether an inferred need is plausible, while proactive buying (u[2]) reveals a match or mismatch; expected state information gain IG(u)=I(S';O) rewards actions that reduce ambiguity about context before or during purchase.

### Pragmatic value

C prefers well-matched proactive purchase o[2] over plausible suggestion o[1] over mismatched or uncertain need o[0]; u[1] builds context toward confirmation, u[2] converts confirmed needs into matched purchases, and waiting u[0] lets context decay.

### Policy reading

A reader should see the agent alternate between u[1] to gather and clarify device context and u[2] to execute purchases once the need is likely confirmed; an agent that only waited or bought blindly would not be using the belief-contingent policy that the C ordering and transition structure imply.

## Idea and request

### Thesis

Once AI agents receive rich context from wearables, cameras, fridges, and other devices, shopping can begin before a person searches, and people may adopt data-capturing devices because they make their agents more effective.

### Request or prediction

The contributor predicts that in 2027 people may more willingly embrace devices and modalities that capture data because better-informed agents are more effective, unlocking proactive commerce in which purchases start from device observations and inferred needs rather than expressed intent.

### Source excerpt

> Once an agent can get all those signals, then the shopping can start before anyone goes searching. Call it “proactive commerce”: A wearable picks up a change in skin or sleep and suggests a product to address it.

Source: [Agents and devices unlock ‘proactive commerce’: buy before you ask](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--22) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Wearables, smart glasses, smart mirrors, in-home cameras, and connected fridges give an agent a fuller picture of a person's body, home, habits, and wardrobe.
2. People weigh privacy concerns against the benefits of a better-informed agent, so the agent's effectiveness becomes the reason to adopt data-capturing devices.
3. With those signals, the agent infers needs and suggests or purchases products before anyone goes searching, starting from what the device observes.
4. As more purchases begin with an agent's recommendation, merchants adapt and brands gain an incentive to build bespoke, made-to-order products matched to personalized agent signals.

### Bottleneck

Getting enough rich, trusted context from devices for an agent to infer needs accurately before intent is expressed, while people weigh privacy concerns around data capture against the benefits of a more effective agent.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A proactive shopping agent acting for a person, choosing whether to wait for an explicit request, suggest a product from device signals, or buy proactively based on inferred need.
- **Preference (`C`):** C is a log-preference over observations with the ordering o0 < o1 < o2: o2 (well-matched proactive purchase) is preferred to o1 (plausible product suggestion), which is preferred to o0 (mismatched or uncertain need), so a purchase that fits the inferred need is the pragmatic target.
- **Dynamics (`B`):** B is state-contingent: waiting for explicit requests (u[0]) keeps context sparse or lets it decay toward under-informed s[0]; suggesting from device signals (u[1]) builds context from s[0] toward ambiguous or confirmed need, clarifies s[1], and can occasionally confirm strongly enough to support a purchase; buying proactively (u[2]) reliably converts confirmed s[2] into a matched purchase, mostly persists in confirmed context, is risky from ambiguous s[1], and mostly mismatches from under-informed s[0].
- **Prior (`D`):** D places most mass on the under-informed state, echoing the essay's premise that agents are only as good as the context they have and that most current agent use runs through a chat window, but it leaves meaningful mass on signal-rich and confirmed-context states so the agent must infer how much it actually knows.
- **Key tradeoff:** Capturing more personal data through devices to make the agent effective and acting before intent versus respecting privacy concerns and avoiding mismatched or unwanted proactive purchases. The timing is state contingent: suggesting is the informative way to test an inferred need, while buying only pays off once device evidence has actually confirmed that need. Acting before intent therefore requires inferring whether device context is truly confirmed or still ambiguous.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Under-informed context | The agent has sparse signals about the person's body, home, and habits, so it cannot reliably infer what they need. |
| 1 | Signal-rich ambiguous need | Devices supply useful sleep, skin, inventory, or room signals, but the right product or action is not yet clear. |
| 2 | Inferred need confirmed | Rich context pins down a specific need, such as a replenishment, sleep or skin change, or furniture fit, that a purchase can address. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Mismatched or uncertain need | Little usable signal arrives or the inferred need does not fit the person's habits, yielding an unhelpful outcome. |
| 1 | Plausible product suggestion | Device signals point to a candidate product or reorder that plausibly addresses an observed change. |
| 2 | Well-matched proactive purchase | A purchase initiated from observed and inferred context fits the person's body, home, and habits with no expressed intent. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Wait for explicit request | Work from a chat window and act only after the person searches or states intent. |
| 1 | Suggest from device signals | Use device observations to propose a product or reorder for the person to approve. |
| 2 | Buy proactively | Execute a purchase or reorder from inferred need before the person asks. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `device_context_signal` | `state` | Observation of sleep, diet, home, wardrobe, and fridge signals from wearables, glasses, mirrors, cameras, and connected appliances. |
| `privacy_acceptance_signal` | `trust` | Observation of the person's willingness to adopt data-capturing devices and modalities in exchange for a more effective agent. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `proactive_purchase_action` | `option` | Three-level shopping action (wait, suggest, buy proactively) that merchant and assistant models can treat as an observation. |
| `inferred_need_signal` | `market` | Personalized need signal inferred from device context that brands and merchants can use to adapt offerings and design. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** A growing share of purchases starts from device-observed context without an explicit search, device adoption rises because agents become more effective, and merchants and brands adapt with bespoke or made-to-order products matched to agent signals.
- **Failure signal:** Privacy concerns block adoption of data-capturing devices, proactive purchases are frequently mismatched or unwanted, and commerce remains initiated by explicit user search.
- **Observable metrics:**
  - share of purchases initiated by an agent before explicit search
  - adoption rate of wearables, cameras, smart fridges, and other context devices
  - acceptance and return rates for proactive suggestions and purchases
  - share of merchant offerings that are bespoke or made-to-order

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP formalizing the decision structure of the essay; it is not an empirical forecast or a test of whether proactive commerce spreads in 2027.
- Privacy costs and device adoption are represented implicitly in the prior, habit prior, and tradeoff rather than as explicit states or observations.
- The model omits the merchant-side feedback loop in which brands redesign products around agent signals, as well as payments, trust, and data governance.
- Matrix entries are explicit illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to consumer or retail data.
- The v2 refinement adds context-building, purchase-reset, and ambiguity-risk dynamics plus the active_inference reading, so the policy switches between suggesting and proactive buying as beliefs change; the entries remain illustrative priors rather than fitted estimates.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 2 of 3 |
| Action counts (u0 / u1 / u2) | 0 / 8 / 4 |
| Normalized action entropy | 0.579 |
| Max single-action share | 0.667 |
| Preference gain | +0.594 |
| Mean chosen expected utility (EU) | 0.866 |
| Mean chosen information gain (IG) | 0.262 |
| Policy entropy (normalized mean) | 0.219 |
| Belief entropy, initial → final | 0.796 → 0.669 (reduction +0.127) |
| EFE recomputation max abs error | 3.14e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 2 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M39.json`](../../evidence/active_inference/M39.json). Recomputed from `evidence/models/M39/extracted.json`, `evidence/models/M39/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M39/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M39/simulation.json`
- Model evidence summary: `evidence/models/M39/summary.json`
- Active-inference analysis: `evidence/active_inference/M39.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
