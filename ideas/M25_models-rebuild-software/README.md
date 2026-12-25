<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M25 — The models that broke our software will rebuild it

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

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

## Figure

![Model 25 (M25) — Specification-First Software Rebuild](../../manuscript/figures/models/M25.png)

[Figure file](../../manuscript/figures/models/M25.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The security lead cannot see a component's remediation posture directly: exposure, a holding containment boundary, and a passing proof are noisy readouts of whether the code is still vulnerable legacy, a specification-first rebuild, or isolated but un-patchable infrastructure.

### Epistemic value

Isolation and rebuilding are also probes: an isolation trial reveals whether the component is critical and un-patchable, a proof attempt reveals whether it can be rebuilt from a formal specification, and the expected state information gain is largest while the remediation posture is still ambiguous.

### Pragmatic value

C = (-2.0, 0.2, 1.8) ranks a passing proof above a containment boundary and both above exposure, so actions earn pragmatic value by isolating vulnerable legacy code, rebuilding the contained system into a spec-proven posture, and sustaining that proof with incremental patching.

### Policy reading

Read the trajectory as a containment-then-rebuild cycle: isolate while the belief is dominated by vulnerable legacy code, rebuild from the formal specification once containment holds, and patch to sustain the proof, returning to isolation whenever new exposure evidence revives the vulnerable posture. The Active Inference signature is this belief-driven switching across all three remediation modes rather than one globally preferred action.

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
- **Preference (`C`):** C favors a proof-verified posture: o2 (security proof passes) is ranked above o1 (containment boundary holding), which is ranked above o0 (vulnerability or attack exposure); C = (-2.0, 0.2, 1.8) keeps a passing proof as the clear target while containment still earns positive value.
- **Dynamics (`B`):** B makes isolation the route out of vulnerable legacy code (s0 to s2 with 0.78), makes a formal-specification rebuild the route from isolated infrastructure into a spec-proven posture (s2 to s1 with 0.58), makes patching the action that sustains a proven component (s1 to s1 with 0.90) while eroding isolation (s2 to s0 with 0.60), and makes patching or rebuilding an un-triaged component mostly stall in s0 (0.84 and 0.76); rebuilding an already-proven component churns it (s1 to s0 with 0.28).
- **Prior (`D`):** D = (0.64, 0.12, 0.24) starts mostly in vulnerable legacy code with a minority already isolated and little on spec-proven rebuilds, matching the essay's premise that decades of human-written code and aging critical infrastructure carry buried flaws.
- **Key tradeoff:** Committing to containment first versus rebuilding immediately, then choosing when a contained legacy system is ready for a specification-first rewrite and how much continued patching the proof-verified component needs.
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

- This coarse 3x3x3 illustrative model was refined in v2 for genuine Active Inference behavior with state-contingent remediation actions and belief-driven switching; it is not an empirical forecast or a test of whether the 2027 prediction will come true.
- The model collapses three distinct remediation modes (patching, formal-spec rewrite with proofs, and isolation) into three states and three actions and cannot represent the full software, firmware, and hardware stack.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to vulnerability or verification data.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 3 of 3 |
| Action counts (u0 / u1 / u2) | 3 / 4 / 5 |
| Normalized action entropy | 0.981 |
| Max single-action share | 0.417 |
| Preference gain | +0.560 |
| Mean chosen expected utility (EU) | 0.549 |
| Mean chosen information gain (IG) | 0.311 |
| Policy entropy (normalized mean) | 0.090 |
| Belief entropy, initial → final | 0.240 → 0.295 (reduction -0.055) |
| EFE recomputation max abs error | 1.52e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 3 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M25.json`](../../evidence/active_inference/M25.json). Recomputed from `evidence/models/M25/extracted.json`, `evidence/models/M25/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M25/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M25/simulation.json`
- Model evidence summary: `evidence/models/M25/summary.json`
- Active-inference analysis: `evidence/active_inference/M25.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
