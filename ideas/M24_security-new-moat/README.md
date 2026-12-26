<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M24 — Security is the New Moat

> **Generated file (v6 catalog).** This page is generated from [`section.yaml`](section.yaml),
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml), and committed
> evidence under [`evidence/`](../../evidence/) by `scripts/build_repo.py`, including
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

**Model 24 (M24) — Trust-Moat Investment Game.** Six-panel evidence figure for the Big Idea “Security is the New Moat” (Joel de la Garza; Trust Under Fire), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M24/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_security(3: exposed_distrusted/investing_hardening/trust_moat_established) × s_trust_environment(4: fragile_trust_low_attack/fragile_trust_high_attack/durable_trust_low_attack/durable_trust_high_attack); o0–o5 = joint observations over o_market(3: breach_or_churn/hardening_visible/trusted_protector) × o_trust_audit(2: trust_unproven/trust_verified_retention); u0 = Rely on obscurity; u1 = Invest in security hardening; u2 = Compete on features. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M24.png) · [vector PDF](../../manuscript/figures/models_pdf/M24.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M24/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M24/simulation.json`. Numbers (M24.1)–(M24.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M24

These equations instantiate the shared family definitions for **M24: Trust-Moat Investment Game** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_security (Security and trust posture, 3 levels)`; `s_trust_environment (Customer trust and AI attack-pressure environment, 4 levels)`; `o_market (Market and security readout, 3 levels)`; `o_trust_audit (Customer trust verification readout, 2 levels)`; `u_0 = Rely on obscurity`; `u_1 = Invest in security hardening`; `u_2 = Compete on features`

**M24.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Rely on obscurity`, `Invest in security hardening`, and `Compete on features`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.138, 0.3291, 0.0371, \ldots, 0.002094, 0.00733) \;[12 entries]
\qquad \text{(M24.1)}
$$

**M24.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.1228, 0.2864, 0.06324, \ldots, 0.01428, 0.03332) \;[12 entries]
\qquad \text{(M24.2)}
$$

**M24.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.5, -0.9, -0.65, 0.95, 0.8, 2.4)
\qquad \text{(M24.3)}
$$

**M24.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M24.4)}
$$

**M24.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.4, 0.26, 0.34)
\qquad \text{(M24.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o2` — “hardening_visible × trust_unproven” (index 2, C = -0.650); the prior is `D = (0.1228, 0.2864, 0.0632, 0.1476, 0.0475, 0.1109, 0.0245, 0.0571, 0.0277, 0.0647, 0.0143, 0.0333)` and the posterior after that observation is `q0 = (0.1380, 0.3291, 0.0371, 0.1010, 0.0745, 0.1921, 0.0162, 0.0471, 0.0152, 0.0403, 0.0021, 0.0073)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.698. Values are copied from [`evidence/worked_examples/M24.json`](../../evidence/worked_examples/M24.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Rely on obscurity | (0.320, 0.196, 0.103, 0.063, 0.106, 0.064, 0.034, 0.020, 0.044, 0.027, 0.014, 0.008) | (0.371, 0.081, 0.275, 0.087, 0.120, 0.066) | -0.842 | +0.218 | -0.625 | 0.400 | 3.05e-09 | yes (max \|Δ\| = 5.08e-09) |
| **u1 — Invest in security hardening** (selected) | (0.032, 0.026, 0.056, 0.044, 0.100, 0.079, 0.173, 0.136, 0.073, 0.057, 0.125, 0.098) | (0.126, 0.080, 0.200, 0.199, 0.158, 0.237) | +0.368 | +0.260 | +0.628 | 0.260 | 1.0000 | yes (max \|Δ\| = 3.08e-08) |
| u2 — Compete on features | (0.190, 0.090, 0.141, 0.067, 0.115, 0.055, 0.084, 0.040, 0.087, 0.041, 0.062, 0.030) | (0.257, 0.093, 0.235, 0.132, 0.145, 0.138) | -0.307 | +0.290 | -0.017 | 0.340 | 4.32e-05 | yes (max \|Δ\| = 1.51e-08) |

Highest policy probability at t = 0: u1 — Invest in security hardening, `q(π=u1) = 1.0000`, with EU = +0.368, IG = +0.260, and neg-EFE = +0.628 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Invest in security hardening (matches highest-probability action: yes). Max |Δneg-EFE| = 1.51e-08; max |Δq(π)| = 3.08e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Invest in security hardening”) and observation `o0` (“breach_or_churn × trust_unproven”), the predicted next state is `p1 = (0.0325, 0.0255, 0.0561, 0.0441, 0.1004, 0.0788, 0.1732, 0.1361, 0.0727, 0.0574, 0.1247, 0.0985)`, the unnormalized update is `(0.0173, 0.0149, 0.0129, 0.0128, 0.0183, 0.0185, 0.0078, 0.0098, 0.0052, 0.0062, 0.0004, 0.0014)`, and the posterior is `q1 = (0.1380, 0.1183, 0.1028, 0.1021, 0.1457, 0.1476, 0.0618, 0.0780, 0.0417, 0.0497, 0.0032, 0.0113)`. PyMDP's committed `simulation.beliefs[1]` is `(0.1380, 0.1183, 0.1028, 0.1021, 0.1457, 0.1476, 0.0618, 0.0780, 0.0417, 0.0497, 0.0032, 0.0113)`, with maximum absolute error 4.37e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

Vendor leadership must infer security/trust posture (exposed_distrusted, investing_hardening, trust_moat_established) and the combined trust-durability/AI-attack-pressure environment from noisy o_market and o_trust_audit readouts. Exposed vendors can market hardening, investing vendors still suffer incidents, and trusted moats still face attempted breaches.

### Epistemic value

Security investment is broadly diagnostic because its track record spreads predicted states across exposed, investing, and moat postures and reveals whether hardening converts into durable customer trust; feature competition is more diagnostic once a trust moat exists because its payoff tests trust leverage, while obscurity erodes trust and concentrates readouts on breach/trust loss. Exact IG and EFE values are generated from the committed matrices.

### Pragmatic value

C_market=(-1.8, 0.05, 1.5) prefers trusted_protector over hardening_visible over breach_or_churn, and C_trust_audit=(-0.7, 0.9) prefers trust_verified_retention. Security investment moves exposed vendors toward investing and investing toward a trust moat, feature competition leverages an established moat with durable trust, and obscurity drives mass toward breach and fragile trust.

### Policy reading

The contingent policy should invest in security hardening when exposed or investing with fragile trust, and compete on features once a trust moat with durable customer trust is established; relying on obscurity is pre-Mythos bias. Noisy market and trust-audit observations switch belief between investing and moat states; implications break down if customers do not observe or price security, feature speed dominates procurement, or AI-enabled offense makes any investment insufficient, and exact traces and metrics come from generated evidence.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 16 steps |
| Action counts (seed 0) | u0 Rely on obscurity = 0; u1 Invest in security hardening = 7; u2 Compete on features = 9 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.624 |
| Max single-action share | 0.562 |
| Preference gain | +1.417 |
| Mean chosen expected utility (EU) | 0.745 |
| Mean chosen information gain (IG) | 0.242 |
| Mean chosen neg-EFE | 0.987 |
| Policy entropy (normalized mean) | 0.227 |
| Belief entropy, initial → final | 0.787 → 0.543 (reduction +0.244) |
| EFE recomputation max abs error | 2.77e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.562 ≤ 0.8); preference-gain check met (PG +1.417 > 0); EFE-consistency check met (max |Δneg-EFE| 2.77e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.562 (met) |
| Normalized action entropy | 0.000 | 0.624 |
| Preference gain (raw nats) | +1.256 | +1.417 |
| Mean chosen EU (raw nats) | 1.227 | 0.745 |
| Mean chosen IG | 0.200 | 0.242 |

Per-model analysis: [`evidence/active_inference/M24.json`](../../evidence/active_inference/M24.json). Recomputed from `evidence/models/M24/extracted.json`, `evidence/models/M24/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.565–0.631 (mean 0.611); preference gain +1.045–+1.823 (mean +1.445); max action share 0.500–0.688 (mean 0.575).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 7 / 9 | 2 | 0.624 | +1.417 | 0.562 | met |
| 1 | 0 / 8 / 8 | 2 | 0.631 | +1.823 | 0.500 | met |
| 2 | 0 / 10 / 6 | 2 | 0.602 | +1.211 | 0.625 | met |
| 3 | 0 / 11 / 5 | 2 | 0.565 | +1.045 | 0.688 | met |
| 4 | 0 / 8 / 8 | 2 | 0.631 | +1.730 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Rely on obscurity | u1 — Invest in security hardening | u2 — Compete on features |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 221 (95.7%) | 10 (4.3%) |
| Best-IG grid points | 7 | 3 | 221 |
| Observed seed-0 action counts | 0 | 7 | 9 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.162); grid-optimal actions: u1 (Invest in security hardening), u2 (Compete on features); observed seed-0 actions: u1 (Invest in security hardening), u2 (Compete on features); unused in seed 0: u0 (Rely on obscurity); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 2 of 3 actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.251 | 0.289 | +0.038 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.745 | 0.662 | -0.083 |
| Preference range `max C - min C` (raw nats) | 5.000 | 4.900 | -0.100 |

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

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** An enterprise software vendor's CEO or leadership team deciding how to allocate effort among obscurity, security hardening, and feature competition as customer trust and AI attack pressure evolve.
- **Preference (`C`, modality log-preferences):** C_market ranks trusted_protector over hardening_visible over breach_or_churn, and C_trust_audit ranks trust_verified_retention over trust_unproven. Additive preferences reward a trusted protector with verified customer retention. Exact modality vectors: C_market=(-1.8, 0.05, 1.5), C_trust_audit=(-0.7, 0.9); the joint preference C(o) is the sum across modalities.
- **Dynamics (`B`, factor transitions):** Relying on obscurity u0 erodes every security posture and trust/attack environment toward exposed distrust; investing in security hardening u1 moves exposed vendors to investing, converts investing to a trust moat under a track record, and sustains the moat with continued investment; competing on features u2 stalls exposed vendors, distracts investing ones, and leverages an established trust moat with durable trust. B_trust_environment tracks trust durability and AI attack pressure under each action. Exact action-conditioned factor transitions: B_security u0 (Rely on obscurity): exposed_distrusted->exposed_distrusted 0.78, investing_hardening->exposed_distrusted 0.56, trust_moat_established->investing_hardening 0.42. B_security u1 (Invest in security hardening): exposed_distrusted->investing_hardening 0.64, investing_hardening->trust_moat_established 0.7, trust_moat_established->trust_moat_established 0.58. B_security u2 (Compete on features): exposed_distrusted->exposed_distrusted 0.66, investing_hardening->investing_hardening 0.42, trust_moat_established->trust_moat_established 0.82. B_trust_environment u0 (Rely on obscurity): fragile_trust_low_attack->fragile_trust_high_attack 0.464, fragile_trust_high_attack->fragile_trust_low_attack 0.56, durable_trust_low_attack->fragile_trust_high_attack 0.348, durable_trust_high_attack->fragile_trust_low_attack 0.42. B_trust_environment u1 (Invest in security hardening): fragile_trust_low_attack->durable_trust_low_attack 0.4092, fragile_trust_high_attack->durable_trust_low_attack 0.3224, durable_trust_low_attack->durable_trust_low_attack 0.4488, durable_trust_high_attack->durable_trust_low_attack 0.3536. B_trust_environment u2 (Compete on features): fragile_trust_low_attack->fragile_trust_low_attack 0.4608, fragile_trust_high_attack->fragile_trust_low_attack 0.4224, durable_trust_low_attack->durable_trust_low_attack 0.4752, durable_trust_high_attack->durable_trust_low_attack 0.4356.
- **Prior (`D`, factor priors):** The security-posture prior starts mostly exposed_distrusted with smaller investing and moat shares; the trust-environment prior starts most heavily in fragile and high-attack contexts, reflecting the pre-Mythos starting point and AI attack pressure. Exact factor priors: D_security=(0.62, 0.24, 0.14), D_trust_environment=(0.198, 0.462, 0.102, 0.238).
- **Habit (`E`, action prior):** The habit prior leans toward relying on obscurity and competing on features over security investment. Exact habit vector over actions: E=(0.4, 0.26, 0.34).
- **Key tradeoff:** Investing in security and earning durable customer trust versus cutting security spend or competing on copyable features; security investment cannot skip from exposed to moat, feature competition distracts before trust exists but pays off once a moat and durable trust are established, and obscurity erodes trust as AI attacks get cheaper.
- **Horizon:** 16 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_security` | Security and trust posture | 3 | exposed_distrusted / investing_hardening / trust_moat_established | Security and trust posture: exposed_distrusted, investing_hardening, or trust_moat_established. |
| 1 | `s_trust_environment` | Customer trust and AI attack-pressure environment | 4 | fragile_trust_low_attack / fragile_trust_high_attack / durable_trust_low_attack / durable_trust_high_attack | Combined customer trust durability and AI attack-pressure environment in four levels: fragile or durable trust crossed with low_obscurity_era or high_ai_attack_era. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_market` | Market and security readout | 3 | breach_or_churn / hardening_visible / trusted_protector | Noisy market-and-security readout across breach_or_churn, hardening_visible, and trusted_protector; exposed vendors can market security and investing vendors still suffer incidents. |
| 1 | `o_trust_audit` | Customer trust verification readout | 2 | trust_unproven / trust_verified_retention | Noisy customer trust verification readout distinguishing trust_unproven from trust_verified_retention. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Obscurity Collapse Shock | `state_mechanism` | Cheap AI-enabled hacking makes obscurity-based protection obsolete and erodes exposed vendors. | s_security exposed_distrusted level, B_security u0 erosion, and B_trust_environment high_ai_attack shifts. |
| Security Moat Compounding | `feedback` | Security investment and a track record build customer trust that compounds as a durable moat. | s_security investing_hardening to trust_moat_established transitions under u1 and durable trust levels in s_trust_environment. |
| Copyable Feature Temptation | `incentive` | Competing on features rivals can copy distracts before trust exists but leverages a trust moat once established. | Action u2 compete on features and B_security u2/B_trust_environment u2 transitions. |
| Customer Retention Audit | `observation_signal` | Customer trust is verified through retention and willingness to entrust assets and data. | o_trust_audit modality, A_trust_audit, and additive C_market/C_trust_audit preferences. |
| Security Marketing Noise | `failure_mode` | Exposed vendors can announce security hardening that looks like visible progress or early trust. | A_market and A_trust_audit false-positive hardening/trust readouts from exposed_distrusted and fragile trust contexts. |
| AI-Enabled Attack Pressure | `constraint` | Open-weight models and penetration-testing harnesses make vulnerabilities cheaply and quickly exploitable. | s_trust_environment low_obscurity_era vs high_ai_attack_era levels and B_trust_environment transitions. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Rely on obscurity | Rely on obscurity by cutting or avoiding security investment and assuming vulnerabilities stay hidden; erodes trust under cheap AI-enabled attacks. |
| 1 | Invest in security hardening | Invest in security hardening and protection of customer assets and data; builds a track record that moves exposed vendors to investing and converts investing to a trust moat under continued investment. |
| 2 | Compete on features | Compete on features; stalls or distracts exposed and investing vendors but leverages an established trust moat with durable customer trust to grow. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Joel de la Garza's argument that security is the new moat: Anthropic's release of Mythos marked a Copernican turn because AI models can competently hack at a scale and cost that make potential vulnerabilities broadly exploitable, ending security through obscurity. With open-weight models moving toward zero cost and open-source penetration-testing harnesses, everything hackable will be hacked cheaply and quickly, producing a Cambrian explosion of vulnerabilities and attacks while software becomes easier to build and cheaper to attack. Enterprise value will therefore accrue to vendors customers trust to protect their assets and data: features can be copied, but earning and keeping customer trust becomes the primary way to grow and protect a business, so companies that invest in security thrive while those that do not are overrun by autonomous attacking hordes. The factored model uses two state factors (security posture and a combined customer-trust/AI-attack-pressure environment), two observation modalities (market/security readout and customer trust audit), and three actions (obscurity, security investment, feature competition); it leaves out attacker populations, product quality, legal and compliance dynamics, and the specific Mythos release.

### Modeling choices

- A vendor CEO or leadership team is the decision maker because the essay addresses enterprise software strategy and where enterprise value accrues when attacks become cheap and scalable.
- Two state factors separate security/trust posture (exposed, investing, trust moat) from a four-level customer-trust/AI-attack-pressure environment, preserving the essay's trust-moat mechanism in 12 joint states.
- Two observation modalities capture market/security signals (breach/churn, visible hardening, trusted protector) and customer trust verification (unproven vs verified retention), with noise from security marketing and occasional incidents.
- Actions are relying on obscurity, investing in security hardening, and competing on features, encoding the obsolete strategy, the essay's prescribed investment, and the copyable-feature temptation that only pays once trust exists.
- Additive preferences reward trusted protection with verified retention; the prior starts exposed with fragile trust under high attack pressure; the habit prior favors obscurity and features; a sixteen-step horizon captures trust-building and moat-leveraging dynamics.

### Parameter rationale

- A_market and A_trust_audit are authored illustrative priors, not fitted numbers: exposed vendors emit hardening or trust signals via marketing while breach/trust loss remains probable; investing vendors still see incidents and early trust; established moats face rare breaches and scrutiny while trusted protector and verified retention dominate.
- B_security and B_trust_environment encode illustrative mechanisms: obscurity erodes posture and trust toward exposed, fragile, high-attack states; security investment moves exposed to investing, converts investing to a trust moat, and sustains the moat under continued investment; feature competition stalls exposed vendors, distracts investing ones, and leverages a moat with durable trust.
- C_market=(-1.8, 0.05, 1.5) and C_trust_audit=(-0.7, 0.9) reflect the large value of durable trust and severe cost of breach/trust loss; D and E=(0.40, 0.26, 0.34) are hand-set priors, never fitted estimates.
- The 12-state, 6-observation factored model makes trust-moat compounding and attack-pressure context explicit; custom elements are conceptual mappings rather than extra fitted mechanisms.

### Empirical anchors

- Security investment as a share of engineering spend and measured incident, breach, and remediation outcomes over time.
- Customer retention, churn, willingness to entrust data, and trust or satisfaction measures after disclosed attacks and during security marketing.
- Time from vulnerability disclosure to exploitation and remediation, and adoption or cost proxies for AI-enabled penetration testing and attack tooling.
- Revenue growth, enterprise value, or deal-win rates attributable to security posture versus feature comparisons in competitive evaluations.

### Rival explanations

- Distribution, ecosystem, and feature velocity could remain the dominant drivers of enterprise value, with security investment functioning as hygiene rather than a durable moat.
- Obscurity may still work for low-value or niche assets not worth tailored attacks, so the model's collapse of obscurity may overstate pressure on some vendors.
- Security could be commoditized rapidly by open-source defenses and AI tooling, making any trust moat temporary; conversely, buyers might reward security only after high-profile breaches rather than proactively.

### Policy reading

For enterprise software leaders, the model implies investing in security hardening before competing on features, using the resulting track record to convert investing into an established trust moat with durable customer trust, and then leveraging that trust with features while maintaining continuous investment; relying on obscurity erodes every posture. For investors and boards, it argues that trust-building and incident response deserve weight alongside growth metrics. These implications break down if customers do not observe or price security, if feature speed dominates procurement despite attacks, or if AI-enabled offense makes security spending insufficient; the model also assumes a relatively orderly trust-building path.

### Revision conditions

- Evidence that enterprise buyers show no retention, pricing, or valuation premium for security posture would weaken C and D and require revisiting the trust-moat mechanism.
- If feature competition still drives growth and win rates despite escalating attacks, reduce u2's distraction penalty at investing states and its dependence on trust-moat states.
- If obscurity remains effective for distinct market segments or security investment is commoditized, add heterogeneity to security or trust-environment factors and revise B erosion and moat-persistence entries.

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

- Illustrative factored categorical POMDP for security-as-moat strategy with two state factors (12 joint states), two observation modalities (6 joint observations), and three actions; not an empirical forecast or a 3x3x3 model.
- Specific attackers, product quality, legal and compliance dynamics, the Mythos release, and ecosystem effects are collapsed or omitted; matrix entries are hand-set illustrative priors not fitted to security or market data.
- Combining customer trust durability and AI attack pressure into one four-level factor keeps PyMDP rendering tractable while coupling those mechanisms; custom elements are conceptual mappings rather than extra numeric parameters.
- Relying on obscurity is modeled as pre-Mythos bias; EU, IG, and EFE behavior and trace metrics depend on the committed priors and are reported only from generated evidence.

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
