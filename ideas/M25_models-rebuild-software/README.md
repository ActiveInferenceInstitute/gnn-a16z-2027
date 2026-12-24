<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M25 — The models that broke our software will rebuild it

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M25` |
| Number | 25 |
| GNN model name | Specification-First Software Rebuild |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | Trust Under Fire |
| Title | The models that broke our software will rebuild it |
| Contributors | Dan Boneh, Ittai Abraham |
| Contributor team | Frontier |
| Source heading | The models that broke our software will rebuild it |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--6) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Idea and request

### Thesis

Models that became exceedingly good at finding software vulnerabilities will lead the rebuild of the computing stack in 2027: fixing flaws, rewriting components from formal specifications with proven security properties, and designing isolation for critical infrastructure that cannot be patched.

### Request or prediction

In 2027 models will fix vulnerabilities and rewrite software from scratch when appropriate, build new code from formal specifications with machine-checked proofs of security properties, and design isolation mechanisms for aging critical infrastructure, extending the rebuild from applications to operating systems, hypervisors, firmware, and hardware designs.

### Source excerpt

> In short, 2027 will be the year models become part of the solution to the mess they created in 2026, as we start rebuilding our computing infrastructure.

Source: [The models that broke our software will rebuild it](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--6) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Models that are exceedingly good at finding vulnerabilities can locate flaws buried across decades of human-written code and aging critical infrastructure.
2. Models fix vulnerabilities and, where appropriate, rewrite components from scratch to eliminate entire classes of bugs instead of patching them one by one.
3. New code is built from formal specifications, and models prove that it satisfies specific security properties.
4. For critical infrastructure that cannot be upgraded or patched, models design isolation mechanisms that protect it from external attacks.
5. The rebuild expands from applications to operating systems, hypervisors, firmware, and hardware designs because securing applications alone leaves vulnerable foundations beneath them.

### Bottleneck

Decades of human-written code have buried flaws throughout the stack, and aging critical infrastructure cannot simply be upgraded or patched; rebuilding safely requires formal specifications, proofs of security properties, and isolation for foundations that remain un-upgradable.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Security engineering lead choosing how to remediate a vulnerable computing component in the software and critical-infrastructure stack.
- **Preference (`C`):** C favors a proof-verified rebuild: o2 (security proof passes) is preferred to o1 (containment boundary holding), which is preferred to o0 (vulnerability or attack exposure).
- **Dynamics (`B`):** B makes patching incremental (vulnerable code mostly stays vulnerable), makes a formal-specification rebuild move vulnerable code into the spec-proven state, and makes isolation move legacy infrastructure into the isolated state while proven and isolated postures persist under continued effort.
- **Prior (`D`):** D starts mostly in vulnerable legacy code with some mass already on isolated critical infrastructure and little on spec-proven rebuilds, matching the essay's premise that decades of human-written code and aging critical infrastructure carry buried flaws.
- **Key tradeoff:** Spending effort on incremental patching that leaves classes of bugs alive versus committing to specification-first rewrites with proofs, or building isolation for critical systems that cannot be patched at all.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Vulnerable legacy code | Decades-old human-written code with buried flaws and entire classes of bugs still present. |
| 1 | Spec-proven rebuild | Component rewritten from a formal specification with models proving it satisfies specific security properties. |
| 2 | Isolated legacy infrastructure | Critical infrastructure that cannot be upgraded or patched, protected by an isolation mechanism designed for it. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Vulnerability or attack exposure | Evidence of unfixed flaws, sandbox escapes, or external attack paths against the component. |
| 1 | Containment boundary holding | Observation that an isolation mechanism is shielding an un-patchable legacy system from external attacks. |
| 2 | Security proof passes | Machine-checked proof shows that rebuilt code satisfies its specified security properties. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Patch vulnerabilities | Fix discovered flaws in existing code without rebuilding the component from a formal specification. |
| 1 | Rebuild from formal specification | Rewrite the component from scratch against a formal spec and have models prove its security properties. |
| 2 | Design isolation mechanism | Build an isolation layer around critical infrastructure that cannot be upgraded or patched. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `vulnerability_exposure_signal` | `risk` | Observation of newly found vulnerabilities or exploit paths in human-written code that tells the rebuild lead what needs remediation. |
| `remediation_constraint_signal` | `state` | Observation of whether a component can be upgraded or must be isolated because it is aging critical infrastructure that cannot be patched. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `remediation_mode_decision` | `option` | Three-level signal (patch in place, rebuild from formal spec with proofs, or design isolation) that downstream verification and infrastructure models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Models reliably find and fix vulnerabilities, rewrite components from formal specifications with machine-checked security proofs, and deploy isolation that protects un-patchable critical infrastructure from attacks.
- **Failure signal:** Rewrites fail to prove their security properties, bugs keep recurring in patched legacy code, or attacks bypass isolation of critical infrastructure.
- **Observable metrics:**
  - share of rebuilt code carrying machine-checked security proofs
  - count and severity of vulnerabilities in patched versus rebuilt components
  - number of un-patchable critical systems protected by designed isolation
  - breadth of rebuild across applications, operating systems, hypervisors, firmware, and hardware designs

## Assumptions and limits

- This is a coarse 3x3x3 illustrative model of the decision structure in the essay, not an empirical forecast or a test of whether the 2027 prediction will come true.
- The model collapses three distinct remediation modes (patching, formal-spec rewrite with proofs, and isolation) into three states and three actions and cannot represent the full software, firmware, and hardware stack.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to vulnerability or verification data.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M25/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
