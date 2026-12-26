<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M34 — Revenue is the new pre-seed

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

**Model 34 (M34) — Traction-First Seed Screen.** Six-panel evidence figure for the Big Idea “Revenue is the new pre-seed” (Jacqueline Young; The New Founder Class), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M34/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Unverified proxy match; s1 = Verified traction; s2 = Traction-backed commitment; o0 = Proxy signals only; o1 = Verified traction numbers; o2 = Traction-backed meeting or check; u0 = Screen on proxies; u1 = Verify traction numbers; u2 = Commit to a meeting or early check. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M34.png) · [vector PDF](../../manuscript/figures/models_pdf/M34.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M34/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M34/simulation.json`. Numbers (M34.1)–(M34.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M34

These equations instantiate the shared family definitions for **M34: Traction-First Seed Screen** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Unverified proxy match`; `s_1 = Verified traction`; `s_2 = Traction-backed commitment`; `o_0 = Proxy signals only`; `o_1 = Verified traction numbers`; `o_2 = Traction-backed meeting or check`; `u_0 = Screen on proxies`; `u_1 = Verify traction numbers`; `u_2 = Commit to a meeting or early check`

**M34.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Screen on proxies`, `Verify traction numbers`, and `Commit to a meeting or early check`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.9498, 0.0236237, 0.0265767)
\qquad \text{(M34.1)}
$$

**M34.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.79, 0.14, 0.07)
\qquad \text{(M34.2)}
$$

**M34.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.2, 0.2, 2.8)
\qquad \text{(M34.3)}
$$

**M34.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M34.4)}
$$

**M34.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.67, 0.23, 0.1)
\qquad \text{(M34.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Proxy signals only” (index 0, C = -2.200); the prior is `D = (0.7900, 0.1400, 0.0700)` and the posterior after that observation is `q0 = (0.9498, 0.0236, 0.0266)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.630. Values are copied from [`evidence/worked_examples/M34.json`](../../evidence/worked_examples/M34.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Screen on proxies | (0.840, 0.114, 0.046) | (0.496, 0.399, 0.105) | -0.717 | +0.099 | -0.617 | 0.670 | 7.24e-08 | yes (max \|Δ\| = 6.83e-08) |
| **u1 — Verify traction numbers** (selected) | (0.156, 0.662, 0.183) | (0.174, 0.645, 0.181) | +0.251 | +0.226 | +0.477 | 0.230 | 1.0000 | yes (max \|Δ\| = 4.44e-08) |
| u2 — Commit to a meeting or early check | (0.649, 0.226, 0.126) | (0.410, 0.441, 0.149) | -0.397 | +0.194 | -0.204 | 0.100 | 8.11e-06 | yes (max \|Δ\| = 7.94e-09) |

Highest policy probability at t = 0: u1 — Verify traction numbers, `q(π=u1) = 1.0000`, with EU = +0.251, IG = +0.226, and neg-EFE = +0.477 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Verify traction numbers (matches highest-probability action: yes). Max |Δneg-EFE| = 6.83e-08; max |Δq(π)| = 4.41e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Verify traction numbers”) and observation `o0` (“Proxy signals only”), the predicted next state is `p1 = (0.1555, 0.6618, 0.1827)`, the unnormalized update is `(0.0886, 0.0529, 0.0329)`, and the posterior is `q1 = (0.5081, 0.3034, 0.1885)`. PyMDP's committed `simulation.beliefs[1]` is `(0.5081, 0.3034, 0.1885)`, with maximum absolute error 2.23e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

A seed investor's screening agent cannot directly observe whether a company is an unverified proxy match (s0), has verified traction measurable from billing, bank, cap table, and product usage (s1), or has earned a traction-backed meeting or check (s2). Proxy matches frequently emit pseudo-traction readouts (o1 0.35 from s0) that can be mistaken for real numbers, verified traction reads sharply (o1 0.84 from s1) with some hidden-system proxy noise (o0 0.08), and commitments report ongoing metrics with proxy chatter (o1 0.19, o0 0.18 from s2), so the screening basis must be inferred.

### Epistemic value

Verifying traction (u1) and committing (u2) both spread predicted state mass across states that the likelihood distinguishes. Over the 231-point grid at gamma 16, policy argmax splits u0 0, u1 146, u2 85; mean IG is 0.202 for u0, 0.256 for u1, 0.257 for u2; IG-maximal counts are u0 0, u1 87, u2 144. At the prior D the policy posterior is (0.000, 1.000, 0.000).

### Pragmatic value

C=(-2.2, 0.2, 2.8) prefers a traction-backed meeting or check (o2) over verified traction numbers (o1) and penalizes proxy signals only (o0). Verification moves proxy matches into verified traction (0.67 from s0, 0.16 stays proxy) and sustains verified traction (0.58 s1), committing converts verified traction into a meeting or check (0.73 to s2), and re-verification sustains commitments; proxy screening keeps or regresses the screen toward opaque proxies, and premature or repeated commitment stalls or erodes.

### Policy reading

Design intent: verify traction (u1) while the screen is proxy-based or a commitment needs diligence refresh, commit to a meeting or early check (u2) once verified traction is inferred, and treat proxy screening (u0) as a legacy habit (never policy-argmax on the 231-point grid; policy argmax: u1 146, u2 85, u0 0). On seed 0 the realized action sequence is [1,1,2,1,2,1,1,1,2,2,1,2,1,2], counts u0=0, u1=8, u2=6 (max share 0.571, preference gain +0.730, mean chosen IG 0.250, observation trace 00122000210122); switches follow noisy proxy, traction, and commitment readouts.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 14 steps |
| Action counts (seed 0) | u0 Screen on proxies = 0; u1 Verify traction numbers = 8; u2 Commit to a meeting or early check = 6 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.622 |
| Max single-action share | 0.571 |
| Preference gain | +0.730 |
| Mean chosen expected utility (EU) | 0.648 |
| Mean chosen information gain (IG) | 0.250 |
| Mean chosen neg-EFE | 0.898 |
| Policy entropy (normalized mean) | 0.344 |
| Belief entropy, initial → final | 0.213 → 0.392 (reduction -0.180) |
| EFE recomputation max abs error | 1.30e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.571 ≤ 0.8); preference-gain check met (PG +0.730 > 0); EFE-consistency check met (max |Δneg-EFE| 1.30e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 2 |
| Max single-action share (behavioral criterion) | 0.857 (not met) | 0.571 (met) |
| Normalized action entropy | 0.373 | 0.622 |
| Preference gain (raw nats) | +2.008 | +0.730 |
| Mean chosen EU (raw nats) | 1.182 | 0.648 |
| Mean chosen IG | 0.267 | 0.250 |

Per-model analysis: [`evidence/active_inference/M34.json`](../../evidence/active_inference/M34.json). Recomputed from `evidence/models/M34/extracted.json`, `evidence/models/M34/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.593–0.631 (mean 0.618); preference gain +0.730–+1.615 (mean +1.324); max action share 0.500–0.643 (mean 0.571).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 8 / 6 | 2 | 0.622 | +0.730 | 0.571 | met |
| 1 | 0 / 5 / 9 | 2 | 0.593 | +1.601 | 0.643 | met |
| 2 | 0 / 6 / 8 | 2 | 0.622 | +1.615 | 0.571 | met |
| 3 | 0 / 6 / 8 | 2 | 0.622 | +1.058 | 0.571 | met |
| 4 | 0 / 7 / 7 | 2 | 0.631 | +1.615 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Screen on proxies | u1 — Verify traction numbers | u2 — Commit to a meeting or early check |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 146 (63.2%) | 85 (36.8%) |
| Best-IG grid points | 0 | 87 | 144 |
| Observed seed-0 action counts | 0 | 8 | 6 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.599); grid-optimal actions: u1 (Verify traction numbers), u2 (Commit to a meeting or early check); observed seed-0 actions: u1 (Verify traction numbers), u2 (Commit to a meeting or early check); unused in seed 0: u0 (Screen on proxies); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.410 | 0.146 | -0.264 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.751 | 0.570 | -0.182 |
| Preference range `max C - min C` (raw nats) | 4.900 | 5.000 | +0.100 |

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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A seed investor's screening agent choosing how to evaluate a company at the first screen: screen on legacy proxies, verify traction numbers, or commit to a meeting or early check.
- **Preference (`C`):** C=(-2.2, 0.2, 2.8) ranks a traction-backed meeting or check (o2) far above verified traction numbers (o1) and penalizes proxy signals only (o0): o0 < o1 < o2. Verified numbers are valued modestly on their own because the essay's endpoint is earning the meeting or check, not merely measuring the company.
- **Dynamics (`B`):** B separates verification, commitment, and legacy proxy regression. Proxy screening (u0) keeps unverified proxy matches in s0 (0.86) and regresses verified traction (0.54 to s0, 0.34 s1) or commitments (0.38 to s0, 0.42 to s1, 0.20 s2). Verifying traction (u1) converts proxy matches to verified traction (0.67 to s1, 0.17 to s2, 0.16 s0), sustains verified traction (0.58 s1, 0.36 s2), and re-verifies commitments with diligence churn (0.48 s2, 0.44 s1, 0.08 s0 from s2). Committing to a meeting or early check (u2) stalls from s0 (0.68 stays proxy), converts verified traction into commitment (0.73 to s2, 0.22 s1), and repeated commitments without fresh verification erode commitment back toward verified traction (0.44 to s1, 0.50 s2, 0.06 s0 from s2).
- **Prior (`D`):** D=(0.79, 0.14, 0.07) starts mostly on the unverified proxy state with meaningful uncertainty, reflecting the essay's account of today's seed screen as name-, school-, employer-, and introduction-driven.
- **Key tradeoff:** Legacy proxy screening is cheap and habitually familiar (E[u0]=0.67) but unverifiable: it regresses verified and committed relationships and is never policy-argmax on the 231-point grid. Verifying traction is the entry move from proxy matches (policy-argmax on 146 of 231 grid beliefs) and the refresh move after commitment, while committing to a meeting or early check is the conversion move from verified traction (85 of 231) that stalls from proxies and erodes back toward verified traction under repetition. The investor's agent must infer whether the relationship rests on proxies, verified numbers, or a commitment before choosing.
- **Horizon:** 14 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unverified proxy match | The company is evaluated through name, school, last employer, or warm introduction with no machine-verifiable traction yet; unverified charts or pitches can make it look as if traction exists. |
| 1 | Verified traction | Revenue from billing, cash from the bank, ownership from the cap table, and usage from the product are measured and ranked against the investor's thesis. |
| 2 | Traction-backed commitment | An investor commits to a meeting or earlier first check on the strength of verified numbers (or a repository-verified pre-revenue team track), and the founder's name is revealed. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Proxy signals only | A name, school, last employer, warm introduction, or unverified pitch with no machine-verifiable traction; lingering proxy chatter can also surface around a commitment (A[o0\|s2]=0.18). |
| 1 | Verified traction numbers | Revenue, cash, ownership, and usage read directly from company systems—the hard number an introduction cannot fake—though proxy matches can emit pseudo-traction noise (A[o1\|s0]=0.35). |
| 2 | Traction-backed meeting or check | An investor commits to a meeting or first check, the founder's name appears, and verified numbers earned the meeting. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Screen on proxies | Rank or filter companies on name, school, last employer, and who sent the introduction; the legacy habit that keeps screening opaque and regresses verified or committed relationships, never policy-argmax on the 231-point grid in this illustrative model. |
| 1 | Verify traction numbers | Read revenue, cash, ownership, and usage from company systems, have the founder's agent assemble the pitch from verified numbers, and rank against the thesis; moves proxy matches into verified traction and re-verifies commitments. |
| 2 | Commit to a meeting or early check | Reveal the founder's name and advance the company to a meeting or earlier first check; converts verified traction into commitment, but is premature from proxies and erodes back toward verified traction under repeated meeting commitments. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Jacqueline Young's claim that the pre-revenue seed round is disappearing and the seed round becomes a pricing event on revenue. The essay says the old first screen uses name, school, last employer, and who sent the email—proxies that were the cheapest guess when a company could not be measured—with two thirds of seed deals arriving by introduction. It argues that once revenue from billing, cash from the bank, ownership from the cap table, and usage from the product are verifiable, proxies are worth less and the first screen becomes traction only: founder agents assemble pitches from verified numbers, investor agents rank thousands against theses, and the founder's name appears when an investor commits to a meeting. It also notes pre-revenue companies move to angels, Speedrun, or compute credits and get a team track verified from the repository rather than the résumé, with earlier first checks where price pays for risk, and that founders will choose investors by verifiable record. The model compresses the investor's screening agent choosing proxy screen, verify traction, or commit to a meeting or early check over unverified-proxy, verified-traction, and traction-backed-commitment states; it abstracts away pricing, portfolio returns, team-track verification details, and multi-investor competition.

### Modeling choices

- The decision maker is a seed investor's screening agent because the essay describes a shift in what the first screen evaluates and how investor agents rank companies.
- The three hidden states track the basis of the screening relationship (unverified proxy match, verified traction, traction-backed commitment) because the essay contrasts proxy-based evaluation with measurable numbers and earned meetings.
- The three observations separate proxy-only signals, verified traction numbers, and a traction-backed meeting or check, including pseudo-traction noise from unverified charts and lingering proxy chatter around commitments.
- The three actions are screen on proxies, verify traction numbers, and commit to a meeting or early check, directly mirroring the essay's legacy screen, the new verification workflow, and the endpoint where the name appears and a meeting or early check is earned.
- C values a traction-backed meeting or check far above verified numbers and penalizes proxy-only signals; D starts mostly unverified to reflect today's proxy-driven screen; E tilts toward proxy/introduction screening as the legacy habit; horizon 14 allows multiple verify-commit cycles.

### Parameter rationale

- The A entries are authored illustrative priors: proxy matches emit pseudo-traction readouts with probability 0.35 while verified traction reads sharply as numbers at 0.84, and commitments still show proxy chatter at 0.18. These encode the source's measurement argument and are not fitted accuracy estimates.
- The B entries are authored illustrative priors: proxy screening keeps or regresses opacity (0.86 s0; 0.54 s1 to s0), verification converts proxy matches into verified traction (0.67 s1 from s0, 0.16 still proxy) and re-verifies commitments, commitment converts verified traction into a meeting or check (0.73 s2 from s1) but stalls from proxies (0.68 s0) and erodes under repetition (0.44 s1, 0.50 s2 from s2). They are hand-authored to encode mechanisms, side effects, and reversals, not measured rates.
- C=(-2.2, 0.2, 2.8), D=(0.79, 0.14, 0.07), and E=(0.67, 0.23, 0.10) are authored priors representing the stakes of earning a meeting on hard numbers, the mostly unverified starting screen, and the legacy introduction habit; they are not estimated from venture data.
- The horizon of 14 and gamma of 16 are interface conventions for the categorical POMDP; the essay's anecdotal observations about anonymous growth charts and Speedrun traction blurbs are motivation, not fitted parameters.

### Empirical anchors

- First-screen decisions and conversion to meetings for seed companies, comparing rankings based on proxy fields (name, school, employer, introduction) versus verified billing, bank, cap-table, and usage metrics.
- Predictive validity of verified traction versus proxy signals for later company performance or follow-on financing, measurable from investor CRM and portfolio records.
- Frequency and outcomes of pre-revenue teams verified through repositories or code artifacts rather than résumés, including time to first check and pricing terms.
- Founder-side investor selection data showing whether verifiable investor track records influence which term sheets founders accept, which could test the traction-only-cuts-both-ways mechanism.

### Rival explanations

- A human-judgment account says investors still back people and that proxies (school, employer, intros) remain informative signals of founder quality; the model treats proxies mainly as unverified regression, so it cannot distinguish genuine proxy informativeness from bias.
- A market-cycles account says pre-revenue rounds disappear because capital is scarce or rates are high, not because measurement technology changed; the model abstracts away macro conditions, pricing, and fund supply.
- A verification-gaming account says metrics can be manipulated or optimized rather than revealing durable traction; the model assumes verification yields a clean readout and does not include gaming or fraud.

### Policy reading

The contingent policy implies that an investor screening agent should verify traction whenever the relationship rests on proxies or a commitment needs diligence refresh, commit to a meeting or early check once verified traction is believed, and treat proxy screening as a legacy habit that regresses verification. For fund operations, it supports building verification pipelines and agent-ranked thesis matching rather than relying on résumés and introductions. These implications break down if proxy signals carry real predictive information, if verification is noisy or gameable, or if founder-side selection lets companies avoid investors whose verification feels extractive; the authored transition rates would then understate proxy value or overstate clean verification.

### Revision conditions

- If empirical screens show proxy signals add predictive power beyond verified metrics, the proxy-regression transitions and the A pseudo-traction confusion should be revised to include informative proxy signal.
- If verified metrics turn out to be easy to manipulate, the sharp 0.84 verified-tradition readout and clean commitment transition should be softened to include ambiguous or disputed readouts.
- If pre-revenue repository verification reliably yields earlier checks, a separate team-track state or path from s0 to s2 should be added instead of compressing it into the traction-verification action.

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

- This is a coarse 3x3x3 categorical POMDP formalizing the decision structure of the essay; it is not an empirical forecasting model or an investment model.
- The model collapses the essay's multiple data sources and both sides of the market (founder agents and investor agents) into three screening actions and three latent states.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative mechanism; they are not estimates fitted to venture return or fundraising data. Pseudo-traction noise from proxy matches (A[o1|s0]=0.35), sharp verified-traction readout (A[o1|s1]=0.84), and lingering proxy chatter around commitments (A[o0|s2]=0.18) are simplifying illustrative choices, not empirical accuracy claims.
- Proxy screening (u0) is a deliberately disfavored legacy habit in this illustrative model and is never policy-argmax on the 231-point grid; commitment from s2 can sustain or erode back to verified traction (0.50 vs 0.44) to reflect repeated meetings without fresh diligence.
- Seeds 0-4 are checked at horizon 14 and gamma 16; the seed-0 rollout is one seeded draw, not a unique optimum. The essay's anecdotal observations—unnamed growth charts drawing DMs and traction blurbs moving intro rates at Speedrun—are cited as motivation, not fitted parameters; t=0/t=1 worked values are generated under evidence/worked_examples/M34.json.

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
