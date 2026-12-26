<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M16 — Phase ∞: The science + services convergence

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
| Code | `M16` |
| Number | 16 |
| GNN model name | Phase-Infinity Evidence Loop |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | Life, Reengineered |
| Title | Phase ∞: The science + services convergence |
| Contributors | Julie Yoo |
| Contributor team | Bio + Health |
| Source heading | Julie Yoo, Bio + Health: Phase ∞: The science + services convergence |
| Source | [source anchor](https://www.a16z.news/i/229501557/julie-yoo-bio-health-phase-the-science-services-convergence) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 16 (M16) — Phase-Infinity Evidence Loop: six-panel evidence figure](../../manuscript/figures/models/M16.png)

**Model 16 (M16) — Phase-Infinity Evidence Loop.** Six-panel evidence figure for the Big Idea “Phase ∞: The science + services convergence” (Julie Yoo; Life, Reengineered), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M16/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (4 action slices u0–u3; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_loop_stage(3: siloed_handoff/signal_captured/perpetual_evidence_loop) × s_readiness(4: both_gaps/endpoints_only/consent_only/both_ready); o0–o5 = joint observations over o_evidence(3: blind_handoff/real_world_signal/validated_evidence) × o_dataflow(2: fragmented_data/continuous_stream); u0 = Keep siloed handoff; u1 = Mine real-world data; u2 = Build Phase-Infinity bridge; u3 = Establish consent and endpoints. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M16.png) · [vector PDF](../../manuscript/figures/models_pdf/M16.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M16/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M16/simulation.json`. Numbers (M16.1)–(M16.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M16

These equations instantiate the shared family definitions for **M16: Phase-Infinity Evidence Loop** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_loop_stage (Evidence loop stage, 3 levels)`; `s_readiness (Consent and endpoint readiness, 4 levels)`; `o_evidence (Evidence readout, 3 levels)`; `o_dataflow (Data flow readout, 2 levels)`; `u_0 = Keep siloed handoff`; `u_1 = Mine real-world data`; `u_2 = Build Phase-Infinity bridge`; `u_3 = Establish consent and endpoints`

**M16.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 4 actions are `Keep siloed handoff`, `Mine real-world data`, `Build Phase-Infinity bridge`, and `Establish consent and endpoints`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.2225, 0.1519, 0.2235, \ldots, 0.02626, 0.005011) \;[12 entries]
\qquad \text{(M16.1)}
$$

**M16.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.2951, 0.1389, 0.1265, \ldots, 0.02856, 0.01344) \;[12 entries]
\qquad \text{(M16.2)}
$$

**M16.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.15, -1.3, -0.1, 0.75, 1.3, 2.15)
\qquad \text{(M16.3)}
$$

**M16.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M16.4)}
$$

**M16.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{3} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.44, 0.24, 0.18, 0.14)
\qquad \text{(M16.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “blind_handoff × continuous_stream” (index 1, C = -1.300); the prior is `D = (0.2951, 0.1389, 0.1265, 0.0595, 0.1142, 0.0538, 0.0490, 0.0230, 0.0666, 0.0314, 0.0286, 0.0134)` and the posterior after that observation is `q0 = (0.2225, 0.1519, 0.2235, 0.1144, 0.0751, 0.0395, 0.0510, 0.0183, 0.0497, 0.0229, 0.0263, 0.0050)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.783. Values are copied from [`evidence/worked_examples/M16.json`](../../evidence/worked_examples/M16.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Keep siloed handoff | (0.196, 0.112, 0.131, 0.070, 0.153, 0.086, 0.100, 0.052, 0.040, 0.022, 0.025, 0.013) | (0.343, 0.148, 0.227, 0.155, 0.066, 0.062) | -0.616 | +0.196 | -0.420 | 0.440 | 2.27e-04 | yes (max \|Δ\| = 2.61e-07) |
| u1 — Mine real-world data | (0.074, 0.095, 0.122, 0.152, 0.064, 0.081, 0.102, 0.124, 0.035, 0.042, 0.051, 0.059) | (0.256, 0.159, 0.198, 0.197, 0.073, 0.117) | -0.284 | +0.238 | -0.046 | 0.240 | 0.0491 | yes (max \|Δ\| = 2.14e-07) |
| u2 — Build Phase-Infinity bridge | (0.079, 0.138, 0.118, 0.199, 0.037, 0.063, 0.052, 0.085, 0.038, 0.063, 0.050, 0.078) | (0.283, 0.166, 0.182, 0.171, 0.074, 0.124) | -0.349 | +0.254 | -0.095 | 0.180 | 0.0170 | yes (max \|Δ\| = 9.48e-08) |
| **u3 — Establish consent and endpoints** (selected) | (0.012, 0.071, 0.060, 0.345, 0.009, 0.050, 0.042, 0.233, 0.005, 0.028, 0.023, 0.122) | (0.207, 0.176, 0.162, 0.220, 0.068, 0.166) | -0.081 | +0.252 | +0.172 | 0.140 | 0.9337 | yes (max \|Δ\| = 1.48e-07) |

Highest policy probability at t = 0: u3 — Establish consent and endpoints, `q(π=u3) = 0.9337`, with EU = -0.081, IG = +0.252, and neg-EFE = +0.172 (neg-EFE = EU + IG).
Sampled action at t = 0: u3 — Establish consent and endpoints (matches highest-probability action: yes). Max |Δneg-EFE| = 2.61e-07; max |Δq(π)| = 7.14e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u3` (“Establish consent and endpoints”) and observation `o0` (“blind_handoff × fragmented_data”), the predicted next state is `p1 = (0.0122, 0.0712, 0.0603, 0.3447, 0.0089, 0.0504, 0.0418, 0.2330, 0.0050, 0.0278, 0.0226, 0.1222)`, the unnormalized update is `(0.0082, 0.0400, 0.0231, 0.1040, 0.0022, 0.0087, 0.0046, 0.0104, 0.0010, 0.0032, 0.0011, 0.0007)`, and the posterior is `q1 = (0.0395, 0.1930, 0.1117, 0.5020, 0.0105, 0.0422, 0.0220, 0.0504, 0.0047, 0.0154, 0.0051, 0.0035)`. PyMDP's committed `simulation.beliefs[1]` is `(0.0395, 0.1930, 0.1117, 0.5020, 0.0105, 0.0422, 0.0220, 0.0504, 0.0047, 0.0154, 0.0051, 0.0035)`, with maximum absolute error 3.39e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The leader must infer the joint state of s_loop_stage (siloed_handoff, signal_captured, perpetual_evidence_loop) and s_readiness (both_gaps, endpoints_only, consent_only, both_ready) from o_evidence (blind_handoff, real_world_signal, validated_evidence) and o_dataflow (fragmented_data, continuous_stream). Direct-to-patient channels can surface signal even in siloed states, while validated evidence is rare without both consent and endpoints and even loops look noisy when readiness is incomplete.

### Epistemic value

Mining, bridge-building, consent/endpoint investment, and siloed handoff predict different factor mixtures: readiness investment probes governance and endpoint readiness, mining tests data-to-signal conversion, and bridge-building tests signal-to-loop conversion. Exact modality information gain is recomputed from the factored matrices in evidence rather than assumed.

### Pragmatic value

C_evidence = (-1.7, 0.35, 1.75) and C_dataflow = (-0.45, 0.4) reward validated evidence and continuous consented streams over blind handoffs and fragmented data. Siloed handoff is a low-cost baseline only when strongly siloed, mining and consent/endpoint investment build signal and readiness, and bridge-building converts signal into a loop; E = (0.44, 0.24, 0.18, 0.14) tilts toward siloed handoff.

### Policy reading

The intended behavior invests in consent and validated endpoints (u[3]), captures real-world signal through mining (u[1]), builds the Phase ∞ bridge (u[2]) once signal and readiness are credible, and keeps mining fresh data to feed a perpetual loop; treating siloed handoff as a permanent equilibrium or building the bridge before signal and readiness are ready are diagnostic failures. Exact seed traces and worked values are generated in evidence/worked_examples/M16.json and the manuscript table.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Keep siloed handoff = 0; u1 Mine real-world data = 0; u2 Build Phase-Infinity bridge = 4; u3 Establish consent and endpoints = 8 |
| Distinct actions (of 4, descriptive) | 2 |
| Normalized action entropy | 0.459 |
| Max single-action share | 0.667 |
| Preference gain | +0.817 |
| Mean chosen expected utility (EU) | 0.370 |
| Mean chosen information gain (IG) | 0.268 |
| Mean chosen neg-EFE | 0.638 |
| Policy entropy (normalized mean) | 0.455 |
| Belief entropy, initial → final | 0.848 → 0.635 (reduction +0.214) |
| EFE recomputation max abs error | 3.35e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.667 ≤ 0.8); preference-gain check met (PG +0.817 > 0); EFE-consistency check met (max |Δneg-EFE| 3.35e-07 ≤ 0.01); distinct-actions descriptive = 2/4 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 4) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.667 (met) |
| Normalized action entropy | 0.000 | 0.459 |
| Preference gain (raw nats) | +0.907 | +0.817 |
| Mean chosen EU (raw nats) | 0.882 | 0.370 |
| Mean chosen IG | 0.259 | 0.268 |

Per-model analysis: [`evidence/active_inference/M16.json`](../../evidence/active_inference/M16.json). Recomputed from `evidence/models/M16/extracted.json`, `evidence/models/M16/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.406–0.459 (mean 0.438); preference gain +0.746–+2.092 (mean +1.256); max action share 0.667–0.750 (mean 0.700).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 0 / 4 / 8 | 2 | 0.459 | +0.817 | 0.667 | met |
| 1 | 0 / 0 / 3 / 9 | 2 | 0.406 | +1.467 | 0.750 | met |
| 2 | 0 / 0 / 4 / 8 | 2 | 0.459 | +1.158 | 0.667 | met |
| 3 | 0 / 0 / 3 / 9 | 2 | 0.406 | +0.746 | 0.750 | met |
| 4 | 0 / 0 / 4 / 8 | 2 | 0.459 | +2.092 | 0.667 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Keep siloed handoff | u1 — Mine real-world data | u2 — Build Phase-Infinity bridge | u3 — Establish consent and endpoints |
| --- | ---: | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 0 (0.0%) | 12 (5.2%) | 219 (94.8%) |
| Best-IG grid points | 4 | 4 | 134 | 89 |
| Observed seed-0 action counts | 0 | 0 | 4 | 8 |

`n_optimal_actions = 2/4` (normalized simplex action entropy 0.147); grid-optimal actions: u2 (Build Phase-Infinity bridge), u3 (Establish consent and endpoints); observed seed-0 actions: u2 (Build Phase-Infinity bridge), u3 (Establish consent and endpoints); unused in seed 0: u0 (Keep siloed handoff), u1 (Mine real-world data); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 2 of 4 actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.259 | 0.190 | -0.069 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.738 | 0.586 | -0.152 |
| Preference range `max C - min C` (raw nats) | 3.500 | 4.300 | +0.800 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Recorded criteria were not met under 1 of 7 seed-0 one-factor perturbations:

- `a_mix_uniform_0.2`: lost `max_action_share` (action counts `0 / 0 / 2 / 10`, distinct actions 2, max share 0.833, preference gain +0.613).

The other 6 perturbation(s) preserved the recorded criteria. This is a selected one-factor fragility screen, not a global sensitivity analysis or posterior predictive check; see [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

In 2027 healthcare companies will cross the boundary between science and services, plugging scientific inquiry into continuous real-world health data so that care delivery becomes a perpetual evidence-generation machine for validating products and discovering new breakthroughs.

### Request or prediction

Predicts that in 2027 companies will collapse the distance between medical product development and real-world care delivery, turning the care delivery system into perpetual evidence-generation infrastructure, and argues the defining companies will productize the bridge between science and services.

### Source excerpt

> The defining healthcare companies of the next decade won’t choose between science and services - they’ll productize the bridge between the two.

Source: [Julie Yoo, Bio + Health: Phase ∞: The science + services convergence](https://www.a16z.news/i/229501557/julie-yoo-bio-health-phase-the-science-services-convergence) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Today product companies hand approved interventions to a care delivery system they cannot see into, losing visibility into real-world performance while rich real-world data goes unexploited.
2. Infinite Healthcare expands research capacity, consumers generate continuous high-resolution health signal, and direct-to-patient channels connect historically siloed manufacturers, patients, and clinicians.
3. Plugging scientific inquiry into those data streams creates a feedback loop that tests product hypotheses in the real world beyond narrow trial conditions, with appropriate consent, security, and privacy.
4. With validated measures, clear endpoints, and sound study design, research participation becomes built into everyday care (Phase ∞), making the services layer durable infrastructure for discovery and validation.

### Bottleneck

Turning continuous real-world health data into valid evidence requires validated measures, clear endpoints, sound study design, and appropriate consent, security, and privacy protections; clinical trial throughput is also a major bottleneck.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** A healthcare product or services company leader deciding among keeping a siloed handoff, mining real-world health data, building the Phase ∞ bridge, and establishing consent/validated endpoints.
- **Preference (`C`, modality log-preferences):** C_evidence = (-1.7, 0.35, 1.75) prefers validated_evidence over real_world_signal over blind_handoff, and C_dataflow = (-0.45, 0.4) prefers continuous_stream over fragmented_data; composed C sums both modality vectors.
- **Dynamics (`B`, factor transitions):** B_loop_stage (4 slices of 3x3) and B_readiness (4 slices of 4x4) encode action-conditioned evidence-loop mechanisms. Siloed handoff u[0] leaks signal from siloed (0.38) but decays captured signal (siloed 0.48) and loops (signal 0.52) while letting consent and endpoint readiness lapse; mining u[1] is slow from siloed (0.58) but converts signal->loop 0.52 and feeds loops (0.46) with partial readiness support; bridge u[2] stalls from siloed (0.70) but converts signal->loop 0.70 and supports endpoint validation; establishing consent/endpoints u[3] moves readiness toward both_ready most strongly while supporting loop persistence 0.56.
- **Prior (`D`, factor priors):** D_loop_stage = (0.62, 0.24, 0.14) starts mostly siloed and D_readiness = (0.476, 0.224, 0.204, 0.096) is the product prior over consent gap/ready and unvalidated/validated endpoints, starting mostly at both_gaps; the joint prior is their product, matching today's product-to-care handoff.
- **Habit (`E`, action prior):** E = (0.44, 0.24, 0.18, 0.14) over Keep siloed handoff, Mine real-world data, Build Phase-Infinity bridge, and Establish consent and endpoints tilts toward the familiar siloed handoff.
- **Key tradeoff:** Keeping a siloed handoff is a low-cost baseline using existing direct-to-patient channels but loses visibility and decays loops, mining and bridge-building create value only once signal and readiness exist, and consent/endpoint investment pays off only through later evidence conversion.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_loop_stage` | Evidence loop stage | 3 | siloed_handoff / signal_captured / perpetual_evidence_loop | Whether the organization is in a siloed product handoff, has captured real-world signal, or runs a perpetual evidence-generation loop embedded in care. |
| 1 | `s_readiness` | Consent and endpoint readiness | 4 | both_gaps / endpoints_only / consent_only / both_ready | Combined governance and measurement posture: consent gap with unvalidated measures, validated endpoints without consent, consent without validated endpoints, or both consent and validated endpoints ready. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_evidence` | Evidence readout | 3 | blind_handoff / real_world_signal / validated_evidence | Observed evidence readout: blind handoff/real-world invisibility, real-world signal or product hypothesis, or validated real-world evidence. |
| 1 | `o_dataflow` | Data flow readout | 2 | fragmented_data / continuous_stream | Observed data connectivity: fragmented/sparse data or a continuous consented real-world health data stream. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Phase-Infinity evidence loop | `feedback` | Research participation embedded in everyday care so care delivery continuously validates products and generates new hypotheses. | State factor s_loop_stage=perpetual_evidence_loop and joint B_loop_stage transitions. |
| Consent and privacy firewall | `constraint` | Appropriate consent, security, and privacy rights required before continuous health data can be used for inquiry. | Consent component of s_readiness levels (consent gap vs consent ready) driving A_dataflow fragmented vs continuous and u[3] readiness transitions. |
| Validated endpoint registry | `institution` | Validated measures, clear endpoints, and sound study design that make real-world observations usable as evidence. | Endpoint component of s_readiness levels (unvalidated vs validated) and o_evidence validated_evidence likelihood at both_ready. |
| Direct-to-patient channel (LillyDirect) | `instrument` | Channel shortening the path from manufacturer to patient and clinician, creating a novel connectivity point from historically siloed parts of the market. | u[0] Keep siloed handoff B_loop_stage slice where existing channels surface signal (siloed->signal 0.38) without building a full loop. |
| Infinite Healthcare trial capacity | `resource` | Expanded research capacity and trial throughput that make continuous evidence generation feasible across care delivery. | Supports s_loop_stage transitions under u[1]/u[3] and high preference for validated_evidence in C_evidence. |
| Real-world confounder bias | `observation_signal` | Uncontrolled real-world data confounds product performance with other care and process factors, requiring validated endpoints and study design. | A_evidence confusion probabilities especially when s_readiness lacks validated endpoints and o_dataflow is fragmented. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Keep siloed handoff | Preserve the approved product-to-care handoff and rely on existing direct-to-patient channels without new evidence infrastructure; low-cost baseline when strongly siloed but decays signal and loops. |
| 1 | Mine real-world data | Plug scientific inquiry into continuous health data streams with consent, security, and privacy; slow from siloed starts but converts captured signal and keeps a loop fed. |
| 2 | Build Phase-Infinity bridge | Productize the bridge between science and services by embedding research participation in everyday care; premature from siloed starts but converts captured signal strongly into a perpetual loop. |
| 3 | Establish consent and endpoints | Invest in consent/privacy governance and validated measures, clear endpoints, and sound study design so real-world data becomes usable evidence. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Julie Yoo's Phase ∞ convergence thesis: in 2027 healthcare companies should cross the boundary between science and services, collapsing medical product development and care delivery and turning the care system into a perpetual evidence-generation machine. Today product companies hand approved interventions to a care system they cannot see into, losing real-world performance visibility while rich real-world data goes unexploited; Infinite Healthcare expands research capacity, consumers generate continuous personal health signals through LLMs, wearables, biomarker tracking, and AI services, and direct-to-patient channels like LillyDirect create novel connectivity between siloed manufacturers, patients, and clinicians. Plugging scientific inquiry into those streams could test hypotheses in the real world, and with validated measures, clear endpoints, and sound study design, research participation becomes built into everyday care. The factored model separates loop stage from a four-level combined consent-and-endpoint readiness factor while abstracting privacy regulation, reimbursement, and clinical evidence standards into probabilities.

### Modeling choices

- Decision maker is a healthcare product or services company leader choosing among siloed handoff, real-world data mining, Phase ∞ bridge-building, and consent/endpoint establishment.
- Exactly two state factors: s_loop_stage (siloed_handoff, signal_captured, perpetual_evidence_loop) and s_readiness with four cross-product levels (both_gaps, endpoints_only, consent_only, both_ready), because valid evidence requires both consent/privacy readiness and validated measures/endpoints while staying within the renderer-compatible 2-factor contract.
- Observation modalities separate o_evidence (blind_handoff, real_world_signal, validated_evidence) from o_dataflow (fragmented_data, continuous_stream), because evidence quality and data connectivity are distinct noisy readouts.
- Four actions (Keep siloed handoff, Mine real-world data, Build Phase-Infinity bridge, Establish consent and endpoints) cover the essay's baseline, data inquiry, bridge productization, and governance/measurement investment.
- C_evidence and C_dataflow reward validated evidence and continuous streams; D_loop_stage starts siloed and D_readiness starts mostly both_gaps; E tilts toward siloed handoff; horizon 12 lets signal, readiness, and loop transitions interact.
- The two-factor decomposition keeps a 3x4 joint state space that makes governance/endpoint readiness explicit alongside loop stage; it is illustrative, not a clinical-evidence or market model.

### Parameter rationale

- A_evidence and A_dataflow are authored illustrative priors, never fitted rates: validated_evidence reaches 0.76 only at perpetual_evidence_loop with both_ready readiness, while signal_captured with both_gaps yields validated evidence 0.10; continuous_stream rises from 0.14 at siloed/both_gaps to 0.90 at loop/both_ready.
- B_loop_stage and B_readiness encode mechanisms: siloed handoff leaks signal from siloed 0.38 but decays signal/loops and erodes readiness; mining is slow from siloed 0.58 but converts signal->loop 0.52; bridge stalls from siloed 0.70 but converts signal->loop 0.70; establishing consent/endpoints moves readiness toward both_ready most strongly.
- C_evidence = (-1.7, 0.35, 1.75) and C_dataflow = (-0.45, 0.4) are authored stakes reflecting evidence value and data-fragmentation cost, not measured clinical or market utilities.
- D_loop_stage = (0.62, 0.24, 0.14), D_readiness = (0.476, 0.224, 0.204, 0.096), and E = (0.44, 0.24, 0.18, 0.14) are authored starting and habit priors, not fitted healthcare base rates; all probabilities are qualitative illustrations.

### Empirical anchors

- Share of products with real-world performance visibility after approval, and number of validated real-world evidence studies embedded in care delivery.
- Volume, completeness, and consent coverage of continuous health signals from wearables, LLMs, biomarker tracking, and care interactions.
- Time from real-world signal or product hypothesis to validated endpoint/study result, and how often real-world evidence changes labels, trials, or practice.
- Direct-to-patient channel reach and conversion, clinical trial enrollment throughput, and research participation rates in everyday care.

### Rival explanations

- Traditional randomized controlled trials may remain the only credible validation path and real-world observational data too confounded for causal claims; the model represents confounding only as noisy observations.
- Value may accrue to care systems, payers, or AI-enabled service providers rather than product manufacturers building the bridge; the model collapses the actor into a single product-or-services leader.
- Privacy, consent, or reimbursement rules may prevent the continuous data aggregation envisioned; governance appears only in the readiness factor rather than as strategic vetoes.
- Direct-to-patient channels might disintermediate clinicians rather than create an embedded research loop, which would change the state and action space.

### Policy reading

For healthcare product and services leaders, the factored model implies productizing consent, validated measures, and clear endpoints as shared infrastructure, capturing real-world signal before building a bridge from a fully siloed state, then converting signal into an embedded evidence loop and continuously feeding it with fresh data. Keeping a siloed handoff can be a reasonable low-cost baseline only when existing direct-to-patient channels are active and belief is strongly siloed, not a permanent equilibrium. These implications break down under confounding/selection bias, privacy regulation, misaligned reimbursement, or when controlled trials remain mandatory; the POMDP is a strategic-loop heuristic, not a clinical evidence standard.

### Revision conditions

- Evidence that real-world evidence embedded in care changes clinical endpoints, labels, or guidelines should calibrate s_loop_stage transitions and C_evidence stakes.
- If privacy regulation, consent friction, or data-quality audits show continuous aggregation infeasible, split or recalibrate the consent component of s_readiness and A_dataflow.
- Confounding or selection-bias studies showing real-world signals mislead product decisions should increase A_evidence noise or split the endpoint component into finer validity levels.
- If direct-to-patient channels disintermediate care systems or value accrues mainly to payers/service platforms, redesign the decision maker and loop factors.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `real_world_health_signal` | `information` | Observation of o_evidence and o_dataflow: continuous health data from consumers, monitoring devices, biomarker tracking, and care interactions plus trial/care evidence quality. |
| `trial_and_care_evidence` | `evidence` | Observation of validated measures, endpoints, and study results from trials and care delivery mapped to validated_evidence and continuous/fragmented stream levels. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `evidence_loop_stage` | `state` | Inferred loop stage and consent/endpoint readiness posture (3x4 joint states) for downstream discovery models. |
| `phase_infinity_bridge_action` | `option` | Chosen bridge action among Keep siloed handoff, Mine real-world data, Build Phase-Infinity bridge, and Establish consent and endpoints that downstream care and product models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Companies cross the science-services boundary and generate validated real-world evidence that both confirms product performance and surfaces new product hypotheses, with research participation embedded in everyday care.
- **Failure signal:** Product companies remain blind to real-world performance, real-world data stays unexploited, or evidence fails to meet validated measures, clear endpoints, and sound study design.
- **Observable metrics:**
  - share of products with real-world performance visibility after approval
  - number of validated real-world evidence studies embedded in care
  - real-world data volume and consent coverage
  - new product hypotheses generated from care data

## Assumptions and limits

- This is an illustrative factored categorical POMDP with exactly two state factors (3x4 = 12 joint states) and two observation modalities (3x2 joint observations); it is not an empirical forecast, not a 3x3x3 model, and not a test of the thesis.
- Factorized transitions assume loop stage and combined consent/endpoint readiness evolve conditionally independently given action; readiness is encoded as four cross-product levels rather than separate factors to satisfy the GNN PyMDP 2-state-factor contract.
- Clinical trial throughput, consumer data streams, direct-to-patient channels, and evidence governance compress into two factors and four actions; parameters are hand-set priors, not fitted clinical/market data.
- All A/B/C/D/E values are authored illustrative priors, not measured care or market probabilities; recorded evidence covers generated rollouts and worked examples.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M16/extracted.json`](../../evidence/models/M16/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M16/simulation.json`](../../evidence/models/M16/simulation.json)
- Model evidence summary: [`evidence/models/M16/summary.json`](../../evidence/models/M16/summary.json)
- Active-inference analysis: [`evidence/active_inference/M16.json`](../../evidence/active_inference/M16.json)
- Worked two-step example: [`evidence/worked_examples/M16.json`](../../evidence/worked_examples/M16.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
