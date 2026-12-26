<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M16 — Phase ∞: The science + services convergence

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

**Model 16 (M16) — Phase-Infinity Evidence Loop.** Six-panel evidence figure for the Big Idea “Phase ∞: The science + services convergence” (Julie Yoo; Life, Reengineered), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M16/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Siloed handoff; s1 = Real-world signal captured; s2 = Perpetual evidence-generation machine; o0 = Blind handoff; o1 = Real-world signal; o2 = Validated real-world evidence; u0 = Keep siloed handoff; u1 = Mine real-world data; u2 = Build Phase ∞ bridge. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M16.png) · [vector PDF](../../manuscript/figures/models_pdf/M16.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M16/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M16/simulation.json`. Numbers (M16.1)–(M16.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M16

These equations instantiate the shared family definitions for **M16: Phase-Infinity Evidence Loop** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Siloed handoff`; `s_1 = Real-world signal captured`; `s_2 = Perpetual evidence-generation machine`; `o_0 = Blind handoff`; `o_1 = Real-world signal`; `o_2 = Validated real-world evidence`; `u_0 = Keep siloed handoff`; `u_1 = Mine real-world data`; `u_2 = Build Phase ∞ bridge`

**M16.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Keep siloed handoff`, `Mine real-world data`, and `Build Phase ∞ bridge`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.871795, 0.0829562, 0.0452489)
\qquad \text{(M16.1)}
$$

**M16.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.68, 0.2, 0.12)
\qquad \text{(M16.2)}
$$

**M16.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-1.7, 0.35, 1.75)
\qquad \text{(M16.3)}
$$

**M16.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M16.4)}
$$

**M16.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.5, 0.24, 0.26)
\qquad \text{(M16.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Blind handoff” (index 0, C = -1.700); the prior is `D = (0.6800, 0.2000, 0.1200)` and the posterior after that observation is `q0 = (0.8718, 0.0830, 0.0452)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.537. Values are copied from [`evidence/worked_examples/M16.json`](../../evidence/worked_examples/M16.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Keep siloed handoff** (selected) | (0.488, 0.420, 0.093) | (0.442, 0.432, 0.126) | -0.381 | +0.185 | -0.196 | 0.500 | 0.6093 | yes (max \|Δ\| = 2.61e-07) |
| u1 — Mine real-world data | (0.520, 0.362, 0.118) | (0.457, 0.403, 0.140) | -0.390 | +0.195 | -0.196 | 0.240 | 0.2935 | yes (max \|Δ\| = 1.11e-07) |
| u2 — Build Phase ∞ bridge | (0.626, 0.220, 0.154) | (0.505, 0.334, 0.161) | -0.460 | +0.190 | -0.270 | 0.260 | 0.0973 | yes (max \|Δ\| = 1.79e-07) |

Highest policy probability at t = 0: u0 — Keep siloed handoff, `q(π=u0) = 0.6093`, with EU = -0.381, IG = +0.185, and neg-EFE = -0.196 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Keep siloed handoff (matches highest-probability action: yes). Max |Δneg-EFE| = 1.32e-07; max |Δq(π)| = 2.61e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Keep siloed handoff”) and observation `o0` (“Blind handoff”), the predicted next state is `p1 = (0.4876, 0.4197, 0.0927)`, the unnormalized update is `(0.3316, 0.0923, 0.0185)`, and the posterior is `q1 = (0.7494, 0.2087, 0.0419)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7494, 0.2087, 0.0419)`, with maximum absolute error 3.04e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

A healthcare product or services leader cannot see directly whether the organization is stuck in a siloed handoff (s[0]), has captured real-world signal (s[1]), or runs a perpetual evidence loop (s[2]). Observations are noisy evidence readouts—blind handoffs, real-world signals, validated evidence—and existing direct-to-patient channels can surface signal even from a siloed state (0.24) while validated evidence is rare even after signal capture (0.07 in s1) and blind handoffs can still occur in a loop (0.20 in s2).

### Epistemic value

Mining, bridge-building, and siloed handoff produce different evidence readouts; mining tests real-world data hypotheses, bridge-building tests whether validated endpoints convert signal into durable evidence, and a siloed baseline reveals how much existing channels surface. Exact information-gain rankings are recomputed from these matrices in evidence rather than assumed.

### Pragmatic value

C = (-1.7, 0.35, 1.75) prefers validated real-world evidence o[2] over real-world signal o[1] over blind handoff o[0]. Keeping the siloed handoff u[0] is the low-cost move when belief is strongly siloed and existing direct-to-patient channels are the only active link; building the Phase ∞ bridge u[2] converts captured signal s[1] into a perpetual loop s[2]; mining real-world data u[1] keeps a running loop fed from s[2]; the habit prior E = (0.50, 0.24, 0.26) tilts toward the familiar siloed handoff.

### Policy reading

The intended behavior is a science-services loop: avoid premature bridge-building from a fully siloed state, capture real-world signal, build the Phase ∞ bridge once signal exists, then keep mining fresh real-world data to feed the loop; treating the siloed handoff as a comfortable permanent equilibrium or building the bridge before any signal is captured are the diagnostic failure modes. The institutional implication is to productize consent, validated measures, and clear endpoints as shared infrastructure so research participation can be embedded in care rather than run as a separate campaign. Exact seed-0 to seed-4 traces and t=0/t=1 worked values are generated in evidence/worked_examples/M16.json and the manuscript table.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Keep siloed handoff = 1; u1 Mine real-world data = 7; u2 Build Phase ∞ bridge = 4 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.808 |
| Max single-action share | 0.583 |
| Preference gain | +0.212 |
| Mean chosen expected utility (EU) | 0.068 |
| Mean chosen information gain (IG) | 0.230 |
| Mean chosen neg-EFE | 0.298 |
| Policy entropy (normalized mean) | 0.638 |
| Belief entropy, initial → final | 0.424 → 0.761 (reduction -0.337) |
| EFE recomputation max abs error | 1.82e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.212 > 0); EFE-consistency check met (max |Δneg-EFE| 1.82e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.583 (met) |
| Normalized action entropy | 0.000 | 0.808 |
| Preference gain (raw nats) | +0.907 | +0.212 |
| Mean chosen EU (raw nats) | 0.882 | 0.068 |
| Mean chosen IG | 0.259 | 0.230 |

Per-model analysis: [`evidence/active_inference/M16.json`](../../evidence/active_inference/M16.json). Recomputed from `evidence/models/M16/extracted.json`, `evidence/models/M16/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.600); normalized action entropy 0.618–0.836 (mean 0.740); preference gain +0.212–+1.129 (mean +0.660); max action share 0.500–0.583 (mean 0.550).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 1 / 7 / 4 | 3 | 0.808 | +0.212 | 0.583 | met |
| 1 | 0 / 6 / 6 | 2 | 0.631 | +1.129 | 0.500 | met |
| 2 | 1 / 7 / 4 | 3 | 0.808 | +0.617 | 0.583 | met |
| 3 | 1 / 6 / 5 | 3 | 0.836 | +0.383 | 0.500 | met |
| 4 | 0 / 7 / 5 | 2 | 0.618 | +0.958 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Keep siloed handoff | u1 — Mine real-world data | u2 — Build Phase ∞ bridge |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 10 (4.3%) | 100 (43.3%) | 121 (52.4%) |
| Best-IG grid points | 3 | 202 | 26 |
| Observed seed-0 action counts | 1 | 7 | 4 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.762); grid-optimal actions: u0 (Keep siloed handoff), u1 (Mine real-world data), u2 (Build Phase ∞ bridge); observed seed-0 actions: u0 (Keep siloed handoff), u1 (Mine real-world data), u2 (Build Phase ∞ bridge); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.259 | 0.062 | -0.198 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.738 | 0.512 | -0.225 |
| Preference range `max C - min C` (raw nats) | 3.500 | 3.450 | -0.050 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A healthcare product or services company leader deciding whether to keep a siloed product handoff, mine real-world health data, or productize the Phase ∞ bridge between science and services.
- **Preference (`C`):** C = (-1.7, 0.35, 1.75) favors validated real-world evidence: o[2] (validated real-world evidence) most preferred, o[1] (real-world signal) next, and o[0] (blind handoff) least preferred.
- **Dynamics (`B`):** B encodes action-conditioned movement around the evidence loop. Keeping the siloed handoff u[0] relies on existing direct-to-patient channels from siloed s[0] (next s0=0.50, s1=0.42, s2=0.08), loses momentum from captured signal s[1] (s0=0.46, s1=0.34, s2=0.20), and lets a perpetual loop decay from s[2] (s0=0.30, s1=0.56, s2=0.14). Mining real-world data u[1] is slow from siloed s[0] because consent and endpoints take time (s0=0.58, s1=0.36, s2=0.06), supports captured signal s[1] partially (s0=0.14, s1=0.34, s2=0.52), and keeps a perpetual loop fed from s[2] with fresh data and new hypotheses (s0=0.06, s1=0.44, s2=0.50). Building the Phase ∞ bridge u[2] is premature from s[0] (s0=0.70, s1=0.22, s2=0.08), converts captured signal s[1] strongly into s[2] (s0=0.10, s1=0.18, s2=0.72), and sustains the bridge infrastructure from s[2] (s0=0.16, s1=0.30, s2=0.54).
- **Prior (`D`):** D = (0.68, 0.20, 0.12) starts mostly in the siloed-handoff state, reflecting the essay's description of today's product companies losing sight of real-world performance while retaining some chance that signal or a loop already exists.
- **Key tradeoff:** Investing in the consent, validated measures, endpoints, and partnerships needed to mine data and build the Phase ∞ bridge versus relying on the low-cost siloed product handoff and existing direct-to-patient channels that leave real-world performance mostly invisible; the bridge is only useful once signal is captured, and a running loop must keep mining fresh data.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Siloed handoff | Product is developed and handed to care delivery with no visibility into real-world performance and unexploited real-world data, though approved direct-to-patient channels may still exist. |
| 1 | Real-world signal captured | Continuous health data and direct-to-patient channels are being mined for product hypotheses and real-world performance, but validated endpoints and embedded research are not yet in place. |
| 2 | Perpetual evidence-generation machine | Research participation is built into everyday care with validated measures and endpoints, making care delivery a perpetual engine for discovery and validation. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Blind handoff | Real-world product performance is invisible and real-world data points remain unexploited; can still occur when consent or endpoints fail in a loop. |
| 1 | Real-world signal | Continuous health data or direct-to-patient channels surface novel insights or product hypotheses, and can appear weakly even in a siloed handoff. |
| 2 | Validated real-world evidence | Validated measures and clear endpoints produce durable evidence that validates products and identifies new breakthroughs, though early validation claims can be confounded. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Keep siloed handoff | Keep the siloed product-to-care handoff and rely on existing direct-to-patient channels; low-cost baseline that surfaces some signal from a fully siloed state but lets captured signal and evidence loops decay. |
| 1 | Mine real-world data | Plug scientific inquiry into continuous health data streams with appropriate consent, security, and privacy; slow to set up from a siloed state, feeds a running evidence loop with fresh data and new hypotheses. |
| 2 | Build Phase ∞ bridge | Productize the bridge between science and services by embedding research participation in everyday care; premature from a fully siloed state, converts captured signal into a perpetual evidence machine, and sustains its infrastructure. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Julie Yoo's Phase ∞ convergence thesis: in 2027 healthcare companies should cross the boundary between science and services, collapsing the distance between medical product development and real-world care delivery and turning the care system into a perpetual evidence-generation machine. Today product companies hand approved interventions to a care system they cannot see into, losing real-world performance visibility while rich real-world data goes unexploited; Infinite Healthcare expands research capacity while consumers generate continuous personal health signals through LLMs, wearables, biomarker tracking, and AI-enabled services, and direct-to-patient channels like LillyDirect connect historically siloed manufacturers, patients, and clinicians. Plugging scientific inquiry into those streams promises real-world hypothesis testing beyond narrow trials, and with validated measures, clear endpoints, and sound study design, research participation becomes built into everyday care. The model captures the evidence-loop stages and data/bridge decisions while abstracting privacy, consent governance, reimbursement, and clinical evidence validity into coarse probabilities.

### Modeling choices

- Decision maker: a healthcare product or services company leader choosing whether to keep a siloed handoff, mine real-world data, or build the Phase ∞ bridge, because the essay's prescription is to productize the bridge between science and services.
- States s[0..2]: siloed handoff, real-world signal captured, and perpetual evidence-generation machine, matching the essay's contrast between invisible handoff, untapped real-world data, and embedded research in care.
- Observations o[0..2]: blind handoff, real-world signal, and validated real-world evidence, because data streams can surface signals without yet producing validated endpoints and trials/evidence readouts can be confounded.
- Actions u[0..2]: keep siloed handoff, mine real-world data with consent/security/privacy, and build the Phase ∞ bridge embedding research in care, covering the status quo, data inquiry, and productized bridge.
- Preference and priors: C values validated real-world evidence over raw signal over blind handoff; D starts mostly siloed; E tilts toward the familiar siloed handoff, reflecting organizational inertia.
- Horizon 12: enough for signal capture, bridge-building, loop feeding, and decay to interact while remaining a coarse strategic-loop model.

### Parameter rationale

- A is an authored illustrative likelihood: existing direct-to-patient channels can surface real-world signal even from siloed s0 (o[1] 0.24), validated evidence is rare after mere signal capture until endpoints are embedded (o[2] 0.07 in s1), and even a perpetual machine can look blind when consent or endpoints fail (o[0] 0.20 in s2) while showing signal at o[1] 0.18; these are qualitative readout priors, not fitted rates.
- B encodes action mechanisms and risks: keeping siloed handoff relies on existing direct channels from s0 but loses momentum and decays loops, mining data is slow from s0 because consent/endpoints take time but keeps a loop fed, and bridge-building stalls from s0 (s0 0.70) yet converts captured signal s1 strongly into s2 (s2 0.72).
- C = (-1.7, 0.35, 1.75), D = (0.68, 0.20, 0.12), and E = (0.50, 0.24, 0.26) are authored stakes, starting-point, and habit priors reflecting evidence value, siloed defaults, and organizational inertia, not estimated market or clinical utilities.
- All confusion and transition numbers are authored illustrative priors designed to represent consent, endpoint, and evidence-loop friction, never fitted clinical or market parameters.

### Empirical anchors

- Share of products with real-world performance visibility after approval and number of validated real-world evidence studies embedded in care delivery.
- Volume, completeness, and consent coverage of continuous health signals from wearables, LLMs, biomarker tracking, and care interactions.
- Time from a real-world signal or product hypothesis to a validated endpoint or study result, and how often real-world evidence changes labels, trials, or clinical practice.
- Direct-to-patient channel reach and conversion, plus clinical trial enrollment throughput and research participation rates in everyday care.

### Rival explanations

- Traditional randomized controlled trials may remain the only credible validation path and real-world observational data too confounded or biased for causal claims; the model represents confounding only through noisy observations.
- Value may accrue to care systems, payers, or AI-enabled service providers rather than product manufacturers building the bridge; the model collapses the actor into a single product-or-services leader.
- Privacy, consent, and security constraints or reimbursement rules may prevent the continuous data aggregation the essay envisions; governance is folded into transition noise rather than modeled as strategic vetoes.
- Direct-to-patient channels might bypass care systems and disintermediate clinicians rather than create an embedded research loop, which would change the states and actions.

### Policy reading

For healthcare product and services leaders, the model implies productizing consent, validated measures, and clear endpoints as shared infrastructure, starting by capturing real-world signal rather than building a bridge from a fully siloed state, then converting signal into an embedded evidence loop and continuously feeding it with fresh data. It also implies that keeping a siloed handoff can be a reasonable low-cost baseline only when existing direct-to-patient channels are active and belief is strongly siloed, not a permanent equilibrium. These implications break down under confounding and selection bias, privacy regulation, misaligned reimbursement incentives, or when evidence standards require controlled trials; the POMDP is a strategic-loop heuristic, not a clinical evidence standard.

### Revision conditions

- Evidence that real-world evidence studies embedded in care actually change clinical endpoints, labels, or guidelines should calibrate the s1-to-s2 transitions and C stakes.
- If privacy regulation, consent friction, or data-quality audits show continuous aggregation is infeasible, the model should add governance and trust states and revise the mining and bridge actions.
- Confounding or selection-bias studies showing real-world signals mislead product decisions should increase observation noise and add a validity state beyond validated/unvalidated.
- If direct-to-patient channels disintermediate care systems or value accrues mainly to payers or service platforms, the decision maker and state space should be redesigned around that actor.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `real_world_health_signal` | `information` | Continuous high-resolution health data from consumers, monitoring devices, biomarker tracking, and care interactions. |
| `trial_and_care_evidence` | `evidence` | Validated measures, endpoints, and study results from trials and care delivery that indicate evidence quality. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `evidence_loop_stage` | `state` | The inferred position in the science-services evidence loop (siloed, signal captured, or perpetual evidence) for downstream discovery models. |
| `phase_infinity_bridge_action` | `option` | The chosen bridge action (stay siloed, mine data, or build the Phase ∞ bridge) that downstream care and product models can treat as an observation. |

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

- Tight 3x3x3 illustrative POMDP of the Phase ∞ evidence loop; it is not a forecast of healthcare market structure or a test of the thesis.
- Action u[0] (keep siloed handoff) is no longer a globally dominated foil: it has a low-cost baseline role when belief is strongly siloed and existing direct-to-patient channels can surface limited signal, but it decays captured signal and perpetual loops.
- Clinical trial throughput, consumer data streams, direct-to-patient channels, and evidence governance collapse into three states and actions; parameters are hand-set priors, not fitted to clinical or market data.
- Consent, security, and privacy stay background requirements folded into transition probabilities rather than explicit states or actions; recorded evidence covers generated rollouts and worked examples, not measured care or market outcomes.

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
