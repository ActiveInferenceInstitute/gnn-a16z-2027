<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M24 — Security is the New Moat

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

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
- **Dynamics (`B`):** B makes relying on obscurity erode trust under cheap autonomous attacks, investing in security hardening moves the vendor toward a trust moat, and competing on features leaves trust vulnerable because features can be copied.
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
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims about cheap attacks and trust as a moat, not estimates fitted to security or market data.
- The model does not represent the specific Mythos release or the behavior of any particular vendor, attacker, or open-weight model.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M24/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
