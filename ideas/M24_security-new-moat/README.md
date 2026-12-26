<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M24 — Security is the New Moat

> **Generated file (v3 catalog).** This page is generated from [`section.yaml`](section.yaml),
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml), and committed
> v3 evidence under [`evidence/`](../../evidence/) by `scripts/build_repo.py`, including
> auto-numbered instantiated equations, a worked two-step example, the Active Inference
> reading, and v3 robustness/state-contingency/scale-free diagnostics. Do not edit it by hand:
> edit `section.yaml` (and `model.gnn.md` for GNN matrices), regenerate evidence, then rerun
> the builder.

[Ideas catalog](../README.md) · [Formalisms](../../docs/formalisms.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Robustness](../../docs/robustness_analysis.md) · [State contingency](../../docs/state_contingency_analysis.md) · [Visualization](../../docs/visualization.md) · [Claims and limits](../../docs/claims_and_limits.md)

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

![Model 24 (M24) — Trust-Moat Investment Game: six-panel evidence figure](../../manuscript/figures/models/M24.png)

**Model 24 (M24) — Trust-Moat Investment Game.** Six-panel evidence figure for the Big Idea “Security is the New Moat” (Joel de la Garza; Trust Under Fire), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M24/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Exposed and distrusted; s1 = Investing in security; s2 = Trust moat established; o0 = Breach or trust loss; o1 = Hardening visible but unproven; o2 = Trusted protector; u0 = Rely on obscurity; u1 = Invest in security hardening; u2 = Compete on features. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M24.png) · [vector PDF](../../manuscript/figures/models_pdf/M24.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M24/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M24/simulation.json`. Numbers (M24.1)–(M24.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M24

These equations instantiate the shared family definitions for **M24: Trust-Moat Investment Game** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Exposed and distrusted`; `s_1 = Investing in security`; `s_2 = Trust moat established`; `o_0 = Breach or trust loss`; `o_1 = Hardening visible but unproven`; `o_2 = Trusted protector`; `u_0 = Rely on obscurity`; `u_1 = Invest in security hardening`; `u_2 = Compete on features`

**M24.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Rely on obscurity`, `Invest in security hardening`, and `Compete on features`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.567888, 0.349138, 0.0829741)
\qquad \text{(M24.1)}
$$

**M24.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.62, 0.24, 0.14)
\qquad \text{(M24.2)}
$$

**M24.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.5, 0.15, 2.75)
\qquad \text{(M24.3)}
$$

**M24.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M24.4)}
$$

**M24.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.42, 0.25, 0.33)
\qquad \text{(M24.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “Hardening visible but unproven” (index 1, C = +0.150); the prior is `D = (0.6200, 0.2400, 0.1400)` and the posterior after that observation is `q0 = (0.5679, 0.3491, 0.0830)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.153. Values are copied from [`evidence/worked_examples/M24.json`](../../evidence/worked_examples/M24.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Rely on obscurity | (0.672, 0.233, 0.095) | (0.392, 0.375, 0.233) | -0.285 | +0.114 | -0.171 | 0.420 | 4.92e-08 | yes (max \|Δ\| = 7.60e-08) |
| **u1 — Invest in security hardening** (selected) | (0.171, 0.465, 0.364) | (0.185, 0.389, 0.426) | +0.766 | +0.147 | +0.913 | 0.250 | 0.9998 | yes (max \|Δ\| = 2.15e-07) |
| u2 — Compete on features | (0.459, 0.313, 0.227) | (0.303, 0.375, 0.322) | +0.185 | +0.166 | +0.351 | 0.330 | 1.64e-04 | yes (max \|Δ\| = 1.30e-07) |

Highest policy probability at t = 0: u1 — Invest in security hardening, `q(π=u1) = 0.9998`, with EU = +0.766, IG = +0.147, and neg-EFE = +0.913 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Invest in security hardening (matches highest-probability action: yes). Max |Δneg-EFE| = 2.15e-07; max |Δq(π)| = 1.18e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Invest in security hardening”) and observation `o0` (“Breach or trust loss”), the predicted next state is `p1 = (0.1709, 0.4650, 0.3641)`, the unnormalized update is `(0.0888, 0.0744, 0.0218)`, and the posterior is `q1 = (0.4800, 0.4020, 0.1180)`. PyMDP's committed `simulation.beliefs[1]` is `(0.4800, 0.4020, 0.1180)`, with maximum absolute error 4.28e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

Vendor leadership must infer the firm's true trust position—exposed and distrusted s0, investing in security s1, or trust moat established s2. Market and security signals are noisy because exposed vendors can announce hardening, investing vendors still suffer occasional incidents, and a trusted moat still faces attempted breaches, so durability of customer trust must be inferred rather than observed directly.

### Epistemic value

Security investment (u1) is broadly diagnostic because its track record spreads predicted trust positions across exposed, investing, and moat states and reveals whether hardening is converting into customer trust. Competing on features (u2) is more informative once a moat exists because its payoff tests whether trust leverages growth, while relying on obscurity (u0) erodes trust and concentrates readouts on the least-preferred breach state; exact IG values depend on the committed priors and are generated in evidence.

### Pragmatic value

C = (-2.5, 0.15, 2.75) prefers a trusted protector o2 over hardening visible but unproven o1 over a breach or trust loss o0. Security investment moves exposed s0 to investing s1 (0.60) and converts investing s1 to trust moat s2 (0.64), feature competition leverages an established moat s2 (0.74), and relying on obscurity drives mass toward breach or trust loss (s0 to s0 0.78; s1 and s2 erode to s0 0.56 and 0.40).

### Policy reading

Design intent: invest in security hardening (u1) when belief favors exposed s0 or investing s1, and compete on features (u2) once the trust moat s2 is established; relying on obscurity (u0) is modeled as a pre-Mythos status-quo bias misaligned with the preference ordering. Noisy trust and incident observations move belief between s1 and s2 and switch the policy between u1 and u2; exact rollout traces and threshold metrics are generated by the evidence pipeline from the committed matrices.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 16 steps |
| Action counts (seed 0) | u0 Rely on obscurity = 0; u1 Invest in security hardening = 8; u2 Compete on features = 8 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.631 |
| Max single-action share | 0.500 |
| Preference gain | +1.103 |
| Mean chosen expected utility (EU) | 1.105 |
| Mean chosen information gain (IG) | 0.138 |
| Mean chosen neg-EFE | 1.243 |
| Policy entropy (normalized mean) | 0.286 |
| Belief entropy, initial → final | 0.815 → 0.446 (reduction +0.369) |
| EFE recomputation max abs error | 2.79e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.500 ≤ 0.8); preference-gain check met (PG +1.103 > 0); EFE-consistency check met (max |Δneg-EFE| 2.79e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.500 (met) |
| Normalized action entropy | 0.000 | 0.631 |
| Preference gain (raw nats) | +1.256 | +1.103 |
| Mean chosen EU (raw nats) | 1.227 | 1.105 |
| Mean chosen IG | 0.200 | 0.138 |

Per-model analysis: [`evidence/active_inference/M24.json`](../../evidence/active_inference/M24.json). Recomputed from `evidence/models/M24/extracted.json`, `evidence/models/M24/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.602–0.631 (mean 0.608); preference gain +0.941–+2.091 (mean +1.303); max action share 0.500–0.625 (mean 0.600).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 8 / 8 | 2 | 0.631 | +1.103 | 0.500 | met |
| 1 | 0 / 10 / 6 | 2 | 0.602 | +1.435 | 0.625 | met |
| 2 | 0 / 10 / 6 | 2 | 0.602 | +0.941 | 0.625 | met |
| 3 | 0 / 10 / 6 | 2 | 0.602 | +0.944 | 0.625 | met |
| 4 | 0 / 6 / 10 | 2 | 0.602 | +2.091 | 0.625 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Rely on obscurity | u1 — Invest in security hardening | u2 — Compete on features |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 207 (89.6%) | 24 (10.4%) |
| Best-IG grid points | 13 | 0 | 218 |
| Observed seed-0 action counts | 0 | 8 | 8 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.304); grid-optimal actions: u1 (Invest in security hardening), u2 (Compete on features); observed seed-0 actions: u1 (Invest in security hardening), u2 (Compete on features); unused in seed 0: u0 (Rely on obscurity); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.251 | 0.210 | -0.041 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.745 | 0.687 | -0.059 |
| Preference range `max C - min C` (raw nats) | 5.000 | 5.250 | +0.250 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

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
- **Decision maker:** An enterprise software vendor's CEO or leadership team deciding how to allocate effort among security hardening, feature competition, and obscurity as AI-enabled attacks make vulnerabilities cheaply exploitable.
- **Preference (`C`):** C = (-2.5, 0.15, 2.75) favors a trusted protector over hardening visible but unproven over a breach or trust loss: o2 most preferred, o1 next, o0 least; magnitudes reflect the large enterprise value of durable trust and the severe cost of breach or trust loss.
- **Dynamics (`B`):** B encodes three trust mechanisms. u0 rely on obscurity erodes every state toward exposed s0 (s0 stays 0.78; s1 erodes to s0 0.56; s2 erodes to s0 0.40, s1 0.42). u1 invest in security cannot skip from exposed to moat: s0 moves to investing s1 (0.60), s1 builds a track record and converts to trust moat s2 (0.64), and s2 sustains the moat 0.60 with continued investment. u2 compete on features stalls exposed s0 (0.64), distracts investing s1 (s1 0.46, s0 0.26, s2 0.28), and leverages an established trust moat s2 best (0.74, s1 0.20, s0 0.06).
- **Prior (`D`):** D = (0.62, 0.24, 0.14) starts mostly on the exposed and distrusted state with smaller investing and moat shares, reflecting the essay's premise that most systems were protected by obscurity before capable AI attackers.
- **Key tradeoff:** Investing in security and earning durable customer trust versus cutting security spend or competing on copyable features; security investment cannot skip from exposed to moat, feature competition distracts before trust exists but pays off once a moat is established, and relying on obscurity erodes trust as attacks get cheaper.
- **Horizon:** 16 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Exposed and distrusted | Weak security and an exploitable surface are eroding customer trust as AI-enabled attacks scale; vendors may still announce security hardening that remains unproven. |
| 1 | Investing in security | Security investment is underway, hardening systems and building a track record; hardening is visible but customer trust is not yet established and occasional incidents still occur. |
| 2 | Trust moat established | Customers trust the vendor to protect assets and data, and that trust compounds as a durable moat even as breaches and scrutiny continue. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Breach or trust loss | A vulnerability is exploited, customer trust is damaged, or churn risk rises; occasional incidents can still occur at s1 or s2. |
| 1 | Hardening visible but unproven | Security investments show visible progress, but customer trust is still being earned; exposed vendors can mimic this with announcements. |
| 2 | Trusted protector | Customers and the market recognize the vendor as a trusted protector of assets and data; can be noisily suggested by security marketing from exposed vendors. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Rely on obscurity | Cut or avoid security investment and assume vulnerabilities stay hidden; obscurity erodes every trust posture under cheap AI attacks and is modeled as a status-quo bias action misaligned with preferences. |
| 1 | Invest in security hardening | Fund security engineering and protection of customer assets and data; moves exposed s0 into investing s1, builds a track record that converts s1 to trust moat s2, and sustains the moat with continued investment. |
| 2 | Compete on features | Spend on shipping features rivals can copy rather than building trust; stalls or distracts exposed and investing vendors but leverages an established trust moat at s2 to grow. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Joel de la Garza's argument that security is the new moat: Anthropic's release of Mythos marked a Copernican turn because AI models can competently hack at a scale and cost that make potential vulnerabilities broadly exploitable, ending security through obscurity. With open-weight models moving toward zero cost and open-source penetration-testing harnesses, everything hackable will be hacked cheaply and quickly, producing a Cambrian explosion of vulnerabilities and attacks while software becomes easier to build and cheaper to attack. Enterprise value will therefore accrue to vendors customers trust to protect their assets and data: features can be copied, but earning and keeping customer trust becomes the primary way to grow and protect a business, so companies that invest in security thrive while those that do not are overrun by autonomous attacking hordes. The model compresses this into three trust positions, three noisy market-and-security readouts, and three actions (rely on obscurity, invest in security hardening, compete on features); it leaves out attacker populations, product quality, legal and compliance dynamics, and the specific Mythos release.

### Modeling choices

- A vendor CEO or leadership team is the decision maker because the essay addresses enterprise software strategy and where enterprise value accrues when attacks become cheap and scalable.
- Three hidden states capture exposed and distrusted, investing in security with visible but unproven hardening, and a trust moat established, matching the essay's path from obscurity-dependent weakness through investment to durable customer trust.
- Observations are breach or trust loss, hardening visible but unproven, and trusted protector; they are noisy because exposed vendors can market security and investing vendors still suffer occasional incidents.
- Actions are rely on obscurity, invest in security hardening, and compete on features, encoding the obsolete strategy, the essay's prescribed investment, and the copyable-feature temptation that only pays once trust exists.
- Preferences rank a trusted protector above visible unproven hardening above breach or trust loss; the prior starts mostly exposed, habit favors obscurity and feature competition, and a sixteen-step horizon captures trust-building and moat-leveraging dynamics.

### Parameter rationale

- A's illustrative confusions: exposed s0 can emit visible hardening o1 0.34 and trust o2 0.14 through announcements while breach or trust loss is 0.52; investing s1 still sees incidents o0 0.16, hardening o1 0.54, and early trust o2 0.30; established moat s2 faces rare breach or scrutiny o0 0.06, o1 0.22 while trusted protector o2 is 0.72.
- B's illustrative mechanisms: obscurity erodes every state toward exposed s0 (s0 0.78; s1 erodes to s0 0.56; s2 erodes to s0 0.40 and s1 0.42); security investment moves s0 to investing s1 at 0.60, converts s1 to trust moat s2 at 0.64, and sustains s2 at 0.60; feature competition stalls s0 at 0.64, distracts s1 (s1 0.46, s0 0.26, s2 0.28), and leverages moat s2 at 0.74.
- C=(-2.5, 0.15, 2.75) reflects the large value of durable trust and severe cost of breach or trust loss; D=(0.62, 0.24, 0.14) starts mostly exposed; E=(0.42, 0.25, 0.33) encodes obscurity and feature bias over security investment. All entries are hand-set illustrative priors, never fitted estimates.
- The 3x3x3 lens makes the essay's central strategic claim explicit: security investment builds an observable track record that can become a trust moat, while feature competition only leverages trust after it exists and obscurity collapses under cheap AI attacks.

### Empirical anchors

- Security investment as a share of engineering spend and measured incident, breach, and remediation outcomes over time.
- Customer retention, churn, willingness to entrust data, and trust or satisfaction measures after disclosed attacks and during security marketing.
- Time from vulnerability disclosure to exploitation and remediation, and adoption or cost proxies for AI-enabled penetration testing and attack tooling.
- Revenue growth, enterprise value, or deal-win rates attributable to security posture versus feature comparisons in competitive evaluations.

### Rival explanations

- Distribution, ecosystem, and feature velocity could remain the dominant drivers of enterprise value, with security investment functioning as hygiene rather than a durable moat.
- Obscurity may still work for low-value or niche assets that are not worth tailored attacks, so the model's collapse of obscurity may overstate pressure on some vendors.
- Security could be commoditized rapidly by open-source defenses and AI tooling, making any trust moat temporary; conversely, buyers might reward security only after high-profile breaches rather than proactively, which the observation and preference model does not capture.

### Policy reading

For enterprise software leaders, the model implies investing in security hardening before competing on features, using the resulting track record to convert investing into an established trust moat, and then leveraging that trust with features while maintaining continuous investment; relying on obscurity erodes every posture. For investors and boards, it argues that trust-building and incident response deserve weight alongside growth metrics. These implications break down if customers do not observe or price security, if feature speed dominates procurement despite attacks, or if AI-enabled offense makes security spending insufficient; the model also assumes a relatively orderly trust-building path.

### Revision conditions

- Evidence that enterprise buyers show no retention, pricing, or valuation premium for security posture would weaken C and D and require revisiting the trust-moat mechanism.
- If feature competition still drives growth and win rates despite escalating attacks, reduce u2's distraction penalty at s1 and its dependence on s2 trust.
- If obscurity remains effective for distinct market segments or security investment is commoditized, add heterogeneity to states or revise B's erosion and moat-persistence entries.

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

- Coarse 3x3x3 illustrative POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of whether security becomes the new moat.
- The model represents trust and security posture with only three hidden states and collapses security investment, obscurity, and feature competition into three actions; the specific Mythos release and the behavior of any particular vendor, attacker, or open-weight model are not represented.
- Relying on obscurity (u0) is modeled as a pre-Mythos status-quo bias or foil misaligned with the stated preference ordering; this is an illustrative choice, not a claim that obscurity never has a niche.
- Observation confusions (security marketing from exposed vendors, occasional incidents during investing and moat states) and transition numbers are hand-set illustrative priors authored for the v5 enriched redesign, not fitted to security or market data; EU, IG, and EFE behavior is reported from generated evidence.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M24/extracted.json`](../../evidence/models/M24/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M24/simulation.json`](../../evidence/models/M24/simulation.json)
- Model evidence summary: [`evidence/models/M24/summary.json`](../../evidence/models/M24/summary.json)
- Active-inference analysis: [`evidence/active_inference/M24.json`](../../evidence/active_inference/M24.json)
- Worked two-step example: [`evidence/worked_examples/M24.json`](../../evidence/worked_examples/M24.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
