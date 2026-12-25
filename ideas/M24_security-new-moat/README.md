<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M24 — Security is the New Moat

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M24` |
| Number | 24 |
| GNN model name | Trust-Moat Investment Game |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | Trust Under Fire |
| Title | Security is the New Moat |
| Contributors | Joel de la Garza |
| Contributor team | Information Security |
| Source heading | Security is the New Moat |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--5) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 24 (M24) — Trust-Moat Investment Game](../../manuscript/figures/models/M24.png)

[Figure file](../../manuscript/figures/models/M24.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

Vendor leadership must infer the firm's true trust position: whether it is exposed and distrusted, investing in security, or has established a trust moat. Market and security signals are noisy and attacks are intermittent, so the durability of customer trust has to be inferred rather than observed directly.

### Epistemic value

Security investment and security telemetry reveal whether hardening is actually reducing exposure and earning customer confidence, while feature competition tests whether trust holds up; expected state information gain rewards actions that clarify whether the vendor has a durable moat or is quietly eroding it.

### Pragmatic value

C prefers a trusted protector (o2) over hardening visible but unproven (o1) over a breach or trust loss (o0). Security investment moves exposed vendors through hardening toward a trust moat, competing on features can leverage an established moat, and relying on obscurity erodes trust under cheap autonomous attacks.

### Policy reading

The policy should invest in security while exposed or still hardening, shift to competing on features once a trust moat is established, and return to security investment whenever observations suggest trust is slipping; relying on obscurity is the low-utility habit and should not be chosen.

## Idea and request

### Thesis

As AI models make hacking cheap and scalable and software easier to build, security through obscurity collapses and enterprise value accrues to vendors that customers trust to protect their assets and data, making trust the new moat.

### Request or prediction

de la Garza predicts that a Cambrian explosion in vulnerabilities and attacks, driven by capable AI models and open-weight penetration-testing tools, will make security investment decisive: companies that invest in security will thrive while those that do not will be overrun.

### Source excerpt

> Features can and will be copied, but earning and keeping customer trust will become the primary way to grow and protect your business.

Source: [Security is the New Moat](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--5) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. AI models can competently hack systems at a scale and cost that makes any potential vulnerability exploitable, ending security through obscurity.
2. Open-weight models moving toward zero cost and open-source penetration-testing harnesses make everything hackable cheaply and quickly.
3. As software becomes easier to build and cheaper to attack, features can be copied while customer trust cannot.
4. Enterprise value accrues to vendors customers trust to protect assets and data, so companies that invest in security thrive and those that do not are overrun.

### Bottleneck

Earning and keeping customer trust is the hard part: features can be copied, but trust must be built through security investment and sustained protection against autonomous attacks.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An enterprise software vendor's CEO or leadership team deciding how to invest in security and trust.
- **Preference (`C`):** C favors a trusted protector over hardening that is visible but unproven over a breach or trust loss: o2 is preferred to o1, which is preferred to o0.
- **Dynamics (`B`):** B makes relying on obscurity erode trust under cheap autonomous attacks, investing in security hardening moves exposed vendors into hardening and hardening into a trust moat, and competing on features is productive from an established trust moat but intermittently erodes trust when protection is taken for granted.
- **Prior (`D`):** D starts mostly on the exposed and distrusted state with some mass on security investment, reflecting the essay's premise that most systems were protected by obscurity before capable AI attackers.
- **Key tradeoff:** Investing in security and earning durable customer trust versus cutting security spend or competing on copyable features while autonomous attacks get cheaper.
- **Horizon:** 16 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Exposed and distrusted | Weak security and an exploitable surface are eroding customer trust as attacks scale. |
| 1 | Investing in security | Security investment is underway, hardening systems and building a track record of protection. |
| 2 | Trust moat established | Customers trust the vendor to protect assets and data, and that trust compounds as a durable moat. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Breach or trust loss | A vulnerability is exploited, customer trust is damaged, or churn risk rises. |
| 1 | Hardening visible but unproven | Security investments show progress, but customer trust is still being earned. |
| 2 | Trusted protector | Customers and the market recognize the vendor as a trusted protector of assets and data. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Rely on obscurity | Cut or avoid security investment and assume vulnerabilities stay hidden. |
| 1 | Invest in security hardening | Fund security engineering and protection of customer assets and data. |
| 2 | Compete on features | Spend on shipping features that rivals can copy rather than on building trust. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `attack_landscape_signal` | `risk` | Upstream observation of AI-enabled vulnerability discovery, exploit campaigns, or falling attack costs. |
| `customer_trust_signal` | `trust` | Upstream observation of customer confidence, churn, or willingness to entrust assets and data. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `security_investment_signal` | `resource` | A signal describing how much the vendor is investing in security hardening versus features or obscurity. |
| `trust_moat_signal` | `trust` | A signal that the vendor has earned customer trust as a durable competitive moat. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Vendors that invest in security retain and win customers after AI-enabled attack waves, while underinvesting rivals suffer breaches and trust loss, and trust becomes a measurable driver of enterprise value.
- **Failure signal:** Security investment does not translate into customer trust or retention, or features and distribution still determine enterprise value despite cheap large-scale attacks.
- **Observable metrics:**
  - security investment as a share of engineering spend
  - customer retention and trust after disclosed attacks
  - time to remediate vulnerabilities before exploitation
  - enterprise value or revenue growth attributable to trusted protection

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of whether security becomes the new moat.
- The model represents trust and security posture with only three hidden states and collapses security investment, obscurity, and feature competition into three actions.
- Matrix entries are illustrative priors chosen in the v2 Active Inference refinement to encode state-contingent trust building: security investment builds a moat, feature competition leverages but can erode it, and obscurity loses trust under autonomous attacks; they are not estimates fitted to security or market data.
- The model does not represent the specific Mythos release or the behavior of any particular vendor, attacker, or open-weight model.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 2 of 3 |
| Action counts (u0 / u1 / u2) | 0 / 7 / 9 |
| Normalized action entropy | 0.624 |
| Max single-action share | 0.562 |
| Preference gain | +1.276 |
| Mean chosen expected utility (EU) | 1.225 |
| Mean chosen information gain (IG) | 0.200 |
| Policy entropy (normalized mean) | 0.304 |
| Belief entropy, initial → final | 0.866 → 0.258 (reduction +0.608) |
| EFE recomputation max abs error | 2.15e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 2 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M24.json`](../../evidence/active_inference/M24.json). Recomputed from `evidence/models/M24/extracted.json`, `evidence/models/M24/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M24/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M24/simulation.json`
- Model evidence summary: `evidence/models/M24/summary.json`
- Active-inference analysis: `evidence/active_inference/M24.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
