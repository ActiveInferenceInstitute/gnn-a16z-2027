<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M34 — Revenue is the new pre-seed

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
| Code | `M34` |
| Number | 34 |
| GNN model name | Traction-First Seed Screen |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | The New Founder Class |
| Title | Revenue is the new pre-seed |
| Contributors | Jacqueline Young |
| Contributor team | Speedrun |
| Source heading | Revenue is the new pre-seed |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--16) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 34 (M34) — Traction-First Seed Screen: six-panel evidence figure](../../manuscript/figures/models/M34.png)

**Model 34 (M34) — Traction-First Seed Screen.** Six-panel evidence figure for the Big Idea “Revenue is the new pre-seed” (Jacqueline Young; The New Founder Class), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M34/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_screen(3: Unverified proxy match/Verified traction/Traction-backed commitment) × s_diligence(2: Thin diligence/Deep system-level diligence); o0–o5 = joint observations over o_signal(3: Proxy-only signal/Verified traction numbers/Traction-backed meeting or check) × o_identity(2: Anonymous/name hidden/Founder name revealed); u0 = Screen on proxies; u1 = Verify traction numbers; u2 = Commit to a meeting or early check. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M34.png) · [vector PDF](../../manuscript/figures/models_pdf/M34.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M34/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M34/simulation.json`. Numbers (M34.1)–(M34.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M34

These equations instantiate the shared family definitions for **M34: Traction-First Seed Screen** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_screen (Screening basis, 3 levels)`; `s_diligence (Diligence depth, 2 levels)`; `o_signal (Screening signal, 3 levels)`; `o_identity (Founder identity visibility, 2 levels)`; `u_0 = Screen on proxies`; `u_1 = Verify traction numbers`; `u_2 = Commit to a meeting or early check`

**M34.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Screen on proxies`, `Verify traction numbers`, and `Commit to a meeting or early check`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.772306, 0.168149, 0.0490625, 0.00347562, 0.00684592, 0.000160908)
\qquad \text{(M34.1)}
$$

**M34.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.5928, 0.1672, 0.1248, 0.0352, 0.0624, 0.0176)
\qquad \text{(M34.2)}
$$

**M34.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.7, -1.1, -0.2, 1.4, 1.7, 3.3)
\qquad \text{(M34.3)}
$$

**M34.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M34.4)}
$$

**M34.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.64, 0.24, 0.12)
\qquad \text{(M34.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Proxy-only signal × Anonymous/name hidden” (index 0, C = -2.700); the prior is `D = (0.5928, 0.1672, 0.1248, 0.0352, 0.0624, 0.0176)` and the posterior after that observation is `q0 = (0.7723, 0.1681, 0.0491, 0.0035, 0.0068, 0.0002)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.956. Values are copied from [`evidence/worked_examples/M34.json`](../../evidence/worked_examples/M34.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Screen on proxies | (0.636, 0.204, 0.096, 0.030, 0.027, 0.008) | (0.471, 0.038, 0.356, 0.045, 0.069, 0.022) | -1.134 | +0.123 | -1.011 | 0.640 | 2.73e-11 | yes (max \|Δ\| = 2.14e-07) |
| **u1 — Verify traction numbers** (selected) | (0.058, 0.133, 0.194, 0.441, 0.053, 0.120) | (0.147, 0.034, 0.452, 0.163, 0.083, 0.120) | +0.239 | +0.331 | +0.570 | 0.240 | 1.0000 | yes (max \|Δ\| = 1.63e-07) |
| u2 — Commit to a meeting or early check | (0.418, 0.225, 0.145, 0.077, 0.089, 0.046) | (0.370, 0.044, 0.357, 0.079, 0.079, 0.072) | -0.635 | +0.279 | -0.356 | 0.120 | 1.83e-07 | yes (max \|Δ\| = 1.94e-07) |

Highest policy probability at t = 0: u1 — Verify traction numbers, `q(π=u1) = 1.0000`, with EU = +0.239, IG = +0.331, and neg-EFE = +0.570 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Verify traction numbers (matches highest-probability action: yes). Max |Δneg-EFE| = 2.14e-07; max |Δq(π)| = 5.53e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Verify traction numbers”) and observation `o0` (“Proxy-only signal × Anonymous/name hidden”), the predicted next state is `p1 = (0.0584, 0.1334, 0.1941, 0.4413, 0.0531, 0.1197)`, the unnormalized update is `(0.0333, 0.0587, 0.0334, 0.0191, 0.0025, 0.0005)`, and the posterior is `q1 = (0.2259, 0.3979, 0.2264, 0.1293, 0.0173, 0.0032)`. PyMDP's committed `simulation.beliefs[1]` is `(0.2259, 0.3979, 0.2264, 0.1293, 0.0173, 0.0032)`, with maximum absolute error 2.51e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The investor’s screening agent observes o_signal (proxy-only signal, verified traction numbers, traction-backed meeting/check) and o_identity (anonymous vs founder name revealed) while hidden factors are s_screen (Unverified proxy match, Verified traction, Traction-backed commitment) and s_diligence (Thin vs Deep system-level diligence). Proxy matches emit pseudo-traction 0.34–0.42 and remain anonymous 0.88–0.95; commitments can still show proxy chatter 0.16–0.35 and split commitment vs re-verification, so verification depth must be inferred alongside screening basis.

### Epistemic value

Two modalities make diligence and identity separately informative: A_signal traction rises from 0.66 (verified+thin) to 0.84 (verified+deep), and A_identity reveals founder name only at commitment (0.70/0.92). Verification raises diligence (0.66 thin→deep) and screening basis; commitment spreads predictions across commitment and traction. At prior D the one-step policy posterior is u1 verify traction ≈1.00, u0/u2 ≈0.00.

### Pragmatic value

Joint preference sums C_signal=(-2.0, 0.5, 2.4) and C_identity=(-0.7, 0.9): meeting/check plus revealed name is best (+3.3), verified traction plus revealed name +1.4, proxy-only anonymous worst (-2.7). u1 moves proxy matches into verified traction and deep diligence; u2 converts verified traction into commitment and reveals the name; u0 regresses toward opaque proxies.

### Policy reading

Design intent: verify traction (u1) while the screen is proxy-based or diligence is thin, commit to a meeting or early check (u2) once verified traction is inferred, and treat proxy screening (u0) as legacy habit. On seed 0 the policy realizes action trace 11211112121211 with observation trace 00455013520255, counts u0=0, u1=10, u2=4 (max share 0.714, preference gain +1.478, mean chosen IG 0.399). All seeds 0–4 pass; implications break down if proxy signals remain informative or verification is noisy or gameable.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 14 steps |
| Action counts (seed 0) | u0 Screen on proxies = 0; u1 Verify traction numbers = 10; u2 Commit to a meeting or early check = 4 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.545 |
| Max single-action share | 0.714 |
| Preference gain | +1.478 |
| Mean chosen expected utility (EU) | 0.920 |
| Mean chosen information gain (IG) | 0.399 |
| Mean chosen neg-EFE | 1.319 |
| Policy entropy (normalized mean) | 0.085 |
| Belief entropy, initial → final | 0.392 → 0.298 (reduction +0.094) |
| EFE recomputation max abs error | 3.19e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.714 ≤ 0.8); preference-gain check met (PG +1.478 > 0); EFE-consistency check met (max |Δneg-EFE| 3.19e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 2 |
| Max single-action share (behavioral criterion) | 0.857 (not met) | 0.714 (met) |
| Normalized action entropy | 0.373 | 0.545 |
| Preference gain (raw nats) | +2.008 | +1.478 |
| Mean chosen EU (raw nats) | 1.182 | 0.920 |
| Mean chosen IG | 0.267 | 0.399 |

Per-model analysis: [`evidence/active_inference/M34.json`](../../evidence/active_inference/M34.json). Recomputed from `evidence/models/M34/extracted.json`, `evidence/models/M34/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.545–0.631 (mean 0.602); preference gain +1.478–+2.964 (mean +1.961); max action share 0.500–0.714 (mean 0.600).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 10 / 4 | 2 | 0.545 | +1.478 | 0.714 | met |
| 1 | 0 / 8 / 6 | 2 | 0.622 | +1.878 | 0.571 | met |
| 2 | 0 / 9 / 5 | 2 | 0.593 | +1.835 | 0.643 | met |
| 3 | 0 / 7 / 7 | 2 | 0.631 | +1.649 | 0.500 | met |
| 4 | 0 / 8 / 6 | 2 | 0.622 | +2.964 | 0.571 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Screen on proxies | u1 — Verify traction numbers | u2 — Commit to a meeting or early check |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 199 (86.1%) | 32 (13.9%) |
| Best-IG grid points | 0 | 98 | 133 |
| Observed seed-0 action counts | 0 | 10 | 4 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.366); grid-optimal actions: u1 (Verify traction numbers), u2 (Commit to a meeting or early check); observed seed-0 actions: u1 (Verify traction numbers), u2 (Commit to a meeting or early check); unused in seed 0: u0 (Screen on proxies); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 2 of 3 actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.410 | 0.246 | -0.163 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.751 | 0.603 | -0.148 |
| Preference range `max C - min C` (raw nats) | 4.900 | 6.000 | +1.100 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

The pre-revenue seed round is disappearing: the median AI company now has paying customers before it raises, and seed rounds become pricing events on revenue. Once revenue, cash, ownership, and usage are verifiably readable from company systems, legacy proxies such as name, school, last employer, and warm introduction lose force and the first screen becomes traction only.

### Request or prediction

Young predicts that in 2027 the seed round becomes a pricing event on revenue, with the first screen run by agents on verified numbers and the founder's name appearing only when an investor commits to a meeting; pre-revenue companies move to angels, Speedrun, and compute credits, with a team track verified from the repository rather than the resume.

### Source excerpt

> In 2027 the first screen is traction only: the founder’s agent assembles the pitch from verified numbers, the investors’ agents rank thousands of them against their theses, and the name appears when an investor commits to a meeting.

Source: [Revenue is the new pre-seed](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--16) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. AI companies increasingly have paying customers before raising, while capital before revenue shifts to angels, Speedrun, and compute credits, shrinking the pre-revenue seed round.
2. Revenue reads from the billing system, cash from the bank, ownership from the cap table, and usage from the product, so a company's core traction becomes machine-verifiable.
3. Once the number is verifiable, proxy signals such as name, school, last employer, and who sent the introduction—the cheapest guess at a company nobody could yet measure—are worth less.
4. Founder agents assemble pitches from verified numbers and investor agents rank thousands of companies against their theses, revealing the founder's name only when an investor commits to a meeting.
5. Traction-only cuts both ways: founders choose investors by what those investors have verifiably done for companies like theirs, so the record matters more than the brand while investors still back people when the numbers earn the meeting.

### Bottleneck

Making traction genuinely verifiable—reading revenue from billing, cash from the bank, ownership from the cap table, and usage from the product—and building the agent-driven ranking and meeting-commitment layer so that proxy signals are no longer needed for the first screen, including a repository-verified team track for pre-revenue companies.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** A seed investor's screening agent choosing how to evaluate a company at the first screen: screen on legacy proxies, verify traction numbers, or commit to a meeting or early check.
- **Preference (`C`, modality log-preferences):** C_signal=(-2.0, 0.5, 2.4) ranks a traction-backed meeting/check above verified traction numbers above proxy-only signals; C_identity=(-0.7, 0.9) favors a revealed founder name over anonymity. Jointly, meeting/check with revealed name is best (+3.3), verified traction with revealed name (+1.4), proxy-only anonymous worst (-2.7).
- **Dynamics (`B`, factor transitions):** B_screen[u, next, prev] rows next: u0 proxy ((0.86,0.54,0.34),(0.11,0.36,0.46),(0.03,0.10,0.20)); u1 verify ((0.20,0.06,0.08),(0.64,0.58,0.44),(0.16,0.36,0.48)); u2 commit ((0.68,0.05,0.08),(0.22,0.22,0.46),(0.10,0.73,0.46)). B_diligence[u]: u0 ((0.82,0.46),(0.18,0.54)); u1 ((0.34,0.14),(0.66,0.86)); u2 ((0.70,0.42),(0.30,0.58)). Proxy screening keeps unverified 0.86 and regresses traction/commitment; verification moves proxy→traction 0.64, sustains traction 0.58 and commitments 0.48, and deepens thin diligence 0.66; commitment converts traction→commitment 0.73 but stalls from proxies 0.68 and erodes commitment under repetition (0.46 traction, 0.46 commitment) while diligence decays deep→thin 0.42.
- **Prior (`D`, factor priors):** D_screen=(0.76, 0.16, 0.08) and D_diligence=(0.78, 0.22) start mostly on an unverified proxy match with thin diligence, reflecting today’s name-, school-, employer-, and intro-driven first screen.
- **Habit (`E`, action prior):** E=(0.64, 0.24, 0.12) tilts strongly toward proxy screening, with verification second and commitment least habitual.
- **Key tradeoff:** Proxy screening is cheap and habitual (E 0.64) but keeps opacity (0.86) and regresses verified or committed relationships; verifying traction is the entry move (proxy→traction 0.64; thin→deep diligence 0.66) and refresh move; committing to a meeting or early check converts verified traction (0.73) but stalls from proxies (0.68), erodes under repetition, and lets deep diligence decay (0.42). Proxy matches emit pseudo-traction noise (A_signal traction 0.34/0.42) while founder identity stays hidden (A_identity anonymous 0.95/0.88), so both screening basis and diligence depth must be inferred.
- **Horizon:** 14 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_screen` | Screening basis | 3 | Unverified proxy match / Verified traction / Traction-backed commitment | Whether the investor relationship rests on proxies (name, school, last employer, intro), verified traction numbers, or a commitment to a meeting or early check. |
| 1 | `s_diligence` | Diligence depth | 2 | Thin diligence / Deep system-level diligence | Whether diligence has connected billing, bank, cap-table, and product usage data or remains thin and proxy-level. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_signal` | Screening signal | 3 | Proxy-only signal / Verified traction numbers / Traction-backed meeting or check | Observed screening readout: proxy-only signals, verified traction numbers, or a traction-backed meeting/check; proxy matches can emit pseudo-traction noise. |
| 1 | `o_identity` | Founder identity visibility | 2 | Anonymous/name hidden / Founder name revealed | Whether the company appears anonymous or the founder’s name has been revealed, which the essay ties to investor commitment to a meeting. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Proxy shortcut | `failure_mode` | Screening on name, school, last employer, or warm introduction was the cheapest guess when companies could not be measured, and regresses verified or committed states. | Action u0; B_screen keeps unverified 0.86, regresses traction→proxy 0.54 and commitment→proxy 0.34; B_diligence thin→thin 0.82. |
| Pseudo-traction growth chart | `observation_signal` | Anonymous charts and unverified pitches make a proxy match look like hard traction before numbers can be verified. | A_signal emits traction numbers with 0.34 (thin) or 0.42 (deep) when s_screen=Unverified proxy; A_identity emits anonymous 0.95/0.88. |
| Connect-once traction verification | `instrument` | Revenue from billing, cash from the bank, ownership from the cap table, and usage from the product are read directly from systems and rank the company against theses. | Action u1; B_screen proxy→traction 0.64, traction retention 0.58, commitment retention 0.48; B_diligence thin→deep 0.66 and deep retention 0.86; A_signal traction 0.84 at traction+deep. |
| Name-reveal meeting gate | `threshold` | The founder’s name appears when an investor commits to a meeting, so identity visibility is tied to a traction-backed commitment. | A_identity emits founder-name-revealed 0.70 at commitment+thin and 0.92 at commitment+deep; B_screen u2 moves traction→commitment 0.73. |
| Repository team track | `institution` | Pre-revenue companies are verified from repositories and code artifacts rather than résumés, allowing earlier checks where price pays for risk. | Verification action u1 and deep-diligence factor apply to pre-revenue teams as well; B_screen u1 advances proxy→traction 0.64 and commitment 0.16. |
| Repeated meeting fatigue | `failure_mode` | Repeated commitments without fresh verification erode commitment and diligence depth. | B_screen u2 from commitment yields traction 0.46 and commitment 0.46 with proxy 0.08; B_diligence u2 deep→thin 0.42. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Screen on proxies | Rank or filter companies on name, school, last employer, and who sent the introduction; cheap but unverifiable legacy screening. |
| 1 | Verify traction numbers | Read revenue, cash, ownership, and usage from billing, bank, cap table, and product systems (or repository-verified team evidence for pre-revenue teams) and rank against the thesis. |
| 2 | Commit to a meeting or early check | Reveal the founder’s name and advance to a meeting or earlier first check where price pays for risk. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Jacqueline Young’s claim that the pre-revenue seed round is disappearing and the seed round becomes a pricing event on revenue. The essay contrasts the old first screen—name, school, last employer, and who sent the email, with two thirds of seed deals arriving by introduction—with verifiable revenue from billing, cash from the bank, ownership from the cap table, and usage from the product. It describes founder agents assembling pitches from verified numbers, investor agents ranking thousands against theses, the founder’s name appearing when an investor commits to a meeting, pre-revenue teams verified from repositories rather than résumés, and founders choosing investors by verifiable record. The factored model represents the investor’s screening agent choosing proxy screen, traction verification, or commitment over screening basis and diligence depth, with separate signal and identity modalities; it abstracts away pricing, portfolio returns, team-track details, and multi-investor competition.

### Modeling choices

- The decision maker is a seed investor’s screening agent because the essay describes a change in what the first screen measures and how investor agents rank companies.
- Two state factors separate screening basis (Unverified proxy, Verified traction, Traction-backed commitment) from diligence depth (Thin vs Deep system-level diligence), because verification is a reusable systems connection that can deepen independently of the headline stage.
- Two observation modalities separate screening signal (proxy-only, traction numbers, meeting/check) from founder identity visibility (anonymous vs name revealed), matching the essay’s claim that the name appears only when an investor commits.
- Three actions—screen on proxies, verify traction numbers, commit to a meeting or early check—mirror the legacy screen, the new verification workflow, and the commitment endpoint; C_signal/C_identity reward a traction-backed meeting with a revealed name and penalize proxy-only anonymous matches.
- D_screen=(0.76, 0.16, 0.08) and D_diligence=(0.78, 0.22) start mostly proxy and thin; E=(0.64, 0.24, 0.12) preserves the proxy habit; horizon 14 and gamma 16 are interface conventions.

### Parameter rationale

- All entries are authored illustrative priors, not fitted estimates. A_signal gives proxy states pseudo-traction noise 0.34 (thin) and 0.42 (deep) while verified+deep reads traction 0.84; A_identity keeps proxies anonymous 0.95/0.88 and raises name-revealed to 0.70/0.92 at commitment.
- B_screen encodes proxy regression (0.86 stay proxy; 0.54 traction→proxy), verification conversion (0.64 proxy→traction; 0.58 traction retention; 0.48 commitment retention), and commitment conversion (0.73 traction→commitment) with stall from proxies (0.68) and repeated-meeting erosion (0.46/0.46). B_diligence encodes deepening under verification (0.66 thin→deep, 0.86 deep retention) and decay under repeated commitment (deep→thin 0.42).
- C_signal=(-2.0, 0.5, 2.4), C_identity=(-0.7, 0.9), D_screen=(0.76, 0.16, 0.08), D_diligence=(0.78, 0.22), and E=(0.64, 0.24, 0.12) are authored priors for stakes, the proxy/thin start, and the proxy habit.
- Horizon 14 and gamma 16 are simulation conventions; essay anecdotes about anonymous growth charts and Speedrun traction blurbs are motivation, not fitted parameters.

### Empirical anchors

- First-screen decisions and conversion to meetings comparing rankings based on proxy fields (name, school, employer, introduction) versus verified billing, bank, cap-table, and usage metrics.
- Predictive validity of verified traction versus proxy signals for later company performance or follow-on financing, measured from investor CRM and portfolio records.
- Frequency and outcomes of pre-revenue teams verified through repositories or code artifacts rather than résumés, including time to first check and pricing terms.
- Founder-side investor selection data showing whether verifiable investor track records influence which term sheets founders accept.

### Rival explanations

- A human-judgment account says investors still back people and proxies remain informative signals of founder quality; the model treats proxies mainly as unverified regression and cannot distinguish genuine proxy informativeness from bias.
- A market-cycles account says pre-revenue rounds disappear because capital is scarce, not because measurement technology changed; macro conditions, pricing, and fund supply are abstracted.
- A verification-gaming account says metrics can be manipulated rather than revealing durable traction; the model assumes verification yields a clean readout and omits gaming or fraud.

### Policy reading

Contingent policies imply investor screening agents should verify traction whenever the screen rests on proxies or diligence is thin, commit to a meeting or early check once verified traction is inferred, and treat proxy screening as legacy regression. For fund operations this supports verification pipelines and agent-ranked thesis matching. Implications break down if proxy signals carry real predictive information, if verification is noisy or gameable, or if founders avoid investors whose verification feels extractive.

### Revision conditions

- If empirical screens show proxy signals add predictive power beyond verified metrics, revise proxy-regression transitions and allow informative proxy signal in A_signal.
- If verified metrics prove easy to manipulate, soften the sharp verified-traction readout and clean commitment transitions.
- If repository-verified pre-revenue teams reliably get earlier checks, add an explicit team-track factor or path instead of compressing it into verification.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `verified_traction_metrics` | `evidence` | Machine-verifiable revenue from billing, cash from the bank, ownership from the cap table, and usage from the product. |
| `proxy_and_intro_signal` | `information` | Legacy proxy signals such as name, school, last employer, and who sent the introduction. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `first_screen_decision` | `option` | The chosen screen action (proxies, verify numbers, or commit to a meeting or check) for downstream diligence and pricing models. |
| `traction_rank_outcome` | `outcome` | Whether a company reached verified traction or a traction-backed meeting or check, as an observation for portfolio and fund models. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, seed investors who screen first on verified traction would select better-performing companies than proxy-based screens, and founders would increasingly raise with paying customers and verifiable metrics attached.
- **Failure signal:** Proxy signals and warm introductions would continue to predict seed outcomes as well as or better than verified traction, or founders with paying customers would still raise primarily through introductions.
- **Observable metrics:**
  - share of seed rounds raised by companies with paying customers or verified revenue
  - share of first screens based on verified numbers versus name, school, employer, or introduction
  - conversion from verified traction to a committed meeting or term sheet
  - predictive power of verified traction versus proxy signals for subsequent company outcomes
  - time and cost for a founder agent to assemble a verified pitch

## Assumptions and limits

- This is an illustrative factored categorical POMDP (2 state factors, 2 observation modalities, 3 actions, 6 joint states and 6 joint observations), not an empirical forecasting model or investment model.
- The model collapses multiple data sources and both sides of the market into three actions and does not represent valuation, pricing, portfolio returns, or multi-investor competition.
- All matrix entries are authored illustrative priors chosen to encode the essay’s mechanisms, pseudo-traction noise, identity reveal, and diligence decay; they are not fitted to venture or fundraising data.
- Proxy screening (u0) is a disfavored legacy habit and verification is not treated as infallible; repeated commitments erode diligence and commitment without fresh verification.
- Seeds 0–4 are checked at horizon 14 and gamma 16; seed-0 traces are one illustrative draw; worked t=0/t=1 values are generated from the committed factorized matrices in evidence.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M34/extracted.json`](../../evidence/models/M34/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M34/simulation.json`](../../evidence/models/M34/simulation.json)
- Model evidence summary: [`evidence/models/M34/summary.json`](../../evidence/models/M34/summary.json)
- Active-inference analysis: [`evidence/active_inference/M34.json`](../../evidence/active_inference/M34.json)
- Worked two-step example: [`evidence/worked_examples/M34.json`](../../evidence/worked_examples/M34.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
