<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M12 — Agents close the gap between people who should know each other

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
| Code | `M12` |
| Number | 12 |
| GNN model name | Mutual-Consent Introduction Agent |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | The Company That Learns |
| Title | Agents close the gap between people who should know each other |
| Contributors | Erik Torenberg |
| Contributor team | New Media |
| Source heading | Erik Torenberg, New Media: Agents close the gap between people who should know each other |
| Source | [source anchor](https://www.a16z.news/i/229501557/erik-torenberg-new-media-agents-close-the-gap-between-people-who-should-know-each-other) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 12 (M12) — Mutual-Consent Introduction Agent: six-panel evidence figure](../../manuscript/figures/models/M12.png)

**Model 12 (M12) — Mutual-Consent Introduction Agent.** Six-panel evidence figure for the Big Idea “Agents close the gap between people who should know each other” (Erik Torenberg; The Company That Learns), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M12/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Overlap unsurfaced; s1 = Overlap identified, consent unconfirmed; s2 = Mutual consent confirmed; o0 = No overlap or decline; o1 = One-sided or uncertain signal; o2 = Mutual yes; u0 = Scan for overlaps; u1 = Compare privately agent-to-agent; u2 = Make the introduction. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M12.png) · [vector PDF](../../manuscript/figures/models_pdf/M12.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M12/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M12/simulation.json`. Numbers (M12.1)–(M12.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M12

These equations instantiate the shared family definitions for **M12: Mutual-Consent Introduction Agent** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Overlap unsurfaced`; `s_1 = Overlap identified, consent unconfirmed`; `s_2 = Mutual consent confirmed`; `o_0 = No overlap or decline`; `o_1 = One-sided or uncertain signal`; `o_2 = Mutual yes`; `u_0 = Scan for overlaps`; `u_1 = Compare privately agent-to-agent`; `u_2 = Make the introduction`

**M12.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Scan for overlaps`, `Compare privately agent-to-agent`, and `Make the introduction`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.8712, 0.1144, 0.0144)
\qquad \text{(M12.1)}
$$

**M12.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.66, 0.22, 0.12)
\qquad \text{(M12.2)}
$$

**M12.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.4, 0.05, 2.5)
\qquad \text{(M12.3)}
$$

**M12.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M12.4)}
$$

**M12.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.4, 0.25, 0.35)
\qquad \text{(M12.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “No overlap or decline” (index 0, C = -2.400); the prior is `D = (0.6600, 0.2200, 0.1200)` and the posterior after that observation is `q0 = (0.8712, 0.1144, 0.0144)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.840. Values are copied from [`evidence/worked_examples/M12.json`](../../evidence/worked_examples/M12.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Scan for overlaps | (0.333, 0.577, 0.090) | (0.375, 0.507, 0.117) | -0.581 | +0.178 | -0.403 | 0.400 | 0.1997 | yes (max \|Δ\| = 5.49e-07) |
| **u1 — Compare privately agent-to-agent** (selected) | (0.469, 0.353, 0.177) | (0.412, 0.414, 0.173) | -0.535 | +0.248 | -0.287 | 0.250 | 0.8002 | yes (max \|Δ\| = 5.15e-07) |
| u2 — Make the introduction | (0.729, 0.189, 0.082) | (0.535, 0.352, 0.113) | -0.986 | +0.155 | -0.831 | 0.350 | 1.87e-04 | yes (max \|Δ\| = 1.17e-07) |

Highest policy probability at t = 0: u1 — Compare privately agent-to-agent, `q(π=u1) = 0.8002`, with EU = -0.535, IG = +0.248, and neg-EFE = -0.287 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Compare privately agent-to-agent (matches highest-probability action: yes). Max |Δneg-EFE| = 2.15e-07; max |Δq(π)| = 5.49e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Compare privately agent-to-agent”) and observation `o0` (“No overlap or decline”), the predicted next state is `p1 = (0.4693, 0.3534, 0.1772)`, the unnormalized update is `(0.3098, 0.0919, 0.0106)`, and the posterior is `q1 = (0.7513, 0.2229, 0.0258)`. PyMDP's committed `simulation.beliefs[1]` is `(0.7513, 0.2229, 0.0258)`, with maximum absolute error 8.43e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The introduction agent must infer whether an overlap is unsurfaced (s[0]), identified while consent remains unconfirmed (s[1]), or has confirmed mutual consent (s[2]), observing only noisy signals: no overlap or decline (o[0]), a one-sided or uncertain signal (o[1]), or a mutual yes (o[2]). One-sided signals are noisy everywhere and a mutual yes is rare before confirmation, so a promising overlap does not show whether the other person would welcome an introduction.

### Epistemic value

Scanning and private comparison produce observations that separate genuine mutual interest from a one-sided signal over time, while an introduction attempt produces the clearest mutual-yes or decline feedback once consent is already credible; exact information-gain values are recomputed from these matrices in evidence rather than assumed, and premature introduction is withheld mainly for pragmatic trust reasons. Because premature introductions now carry a heavier trust cost (u[2] s[0]->s[0] 0.78, s[1]->s[0] 0.42), the epistemic probe is worth taking only after private comparison has narrowed consent uncertainty.

### Pragmatic value

C = (-2.4, 0.05, 2.5) prefers a mutual yes o[2] over a one-sided signal o[1] and no overlap or decline o[0]. Scanning u[0] is the pragmatic discovery move from unsurfaced s[0], private agent-to-agent comparison u[1] is the pragmatic consent move from identified s[1], and making the introduction u[2] is the pragmatic realization move from confirmed s[2]; the habit prior E = (0.40, 0.25, 0.35) tilts toward familiar scanning and direct outreach over private agent-to-agent comparison.

### Policy reading

The intended policy is belief-contingent: scan broadly for overlaps, compare privately agent-to-agent once an overlap is identified, and make the introduction once mutual consent is credible, returning to comparison or scanning if consent drifts; premature introductions or endless scanning without consent confirmation are the diagnostic failure modes. For product design this implies a quiet, consent-first agent-to-agent layer with trust earned incrementally, rather than another high-volume outreach channel. Exact seed-0 to seed-4 traces and t=0/t=1 worked values are generated in evidence/worked_examples/M12.json and the manuscript table.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Scan for overlaps = 0; u1 Compare privately agent-to-agent = 9; u2 Make the introduction = 3 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.512 |
| Max single-action share | 0.750 |
| Preference gain | +0.482 |
| Mean chosen expected utility (EU) | 0.126 |
| Mean chosen information gain (IG) | 0.291 |
| Mean chosen neg-EFE | 0.418 |
| Policy entropy (normalized mean) | 0.063 |
| Belief entropy, initial → final | 0.391 → 0.887 (reduction -0.497) |
| EFE recomputation max abs error | 2.15e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.750 ≤ 0.8); preference-gain check met (PG +0.482 > 0); EFE-consistency check met (max |Δneg-EFE| 2.15e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 2 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.750 (met) |
| Normalized action entropy | 0.000 | 0.512 |
| Preference gain (raw nats) | +1.361 | +0.482 |
| Mean chosen EU (raw nats) | 1.155 | 0.126 |
| Mean chosen IG | 0.278 | 0.291 |

Per-model analysis: [`evidence/active_inference/M12.json`](../../evidence/active_inference/M12.json). Recomputed from `evidence/models/M12/extracted.json`, `evidence/models/M12/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.512–0.579 (mean 0.552); preference gain +0.482–+2.523 (mean +1.176); max action share 0.667–0.750 (mean 0.700).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 9 / 3 | 2 | 0.512 | +0.482 | 0.750 | met |
| 1 | 0 / 8 / 4 | 2 | 0.579 | +1.298 | 0.667 | met |
| 2 | 0 / 8 / 4 | 2 | 0.579 | +1.094 | 0.667 | met |
| 3 | 0 / 9 / 3 | 2 | 0.512 | +0.482 | 0.750 | met |
| 4 | 0 / 4 / 8 | 2 | 0.579 | +2.523 | 0.667 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Scan for overlaps | u1 — Compare privately agent-to-agent | u2 — Make the introduction |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 20 (8.7%) | 165 (71.4%) | 46 (19.9%) |
| Best-IG grid points | 0 | 145 | 86 |
| Observed seed-0 action counts | 0 | 9 | 3 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.704); grid-optimal actions: u0 (Scan for overlaps), u1 (Compare privately agent-to-agent), u2 (Make the introduction); observed seed-0 actions: u1 (Compare privately agent-to-agent), u2 (Make the introduction); unused in seed 0: u0 (Scan for overlaps); grid-optimal actions never observed (unexercised key actions): u0 (Scan for overlaps); observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is policy-optimal on part of the belief simplex but unexercised at seed 0, while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.296 | 0.098 | -0.198 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.773 | 0.516 | -0.257 |
| Preference range `max C - min C` (raw nats) | 4.600 | 4.900 | +0.300 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Personal agents given a standing job of finding people and opportunities worth knowing will close the gap between people who should know each other by privately comparing what each side wants agent to agent and bringing an introduction only when both sides would say yes.

### Request or prediction

Erik Torenberg predicts that in 2027 personal agents will run introductions agent to agent, privately comparing both sides' goals and extending an intro only on a mutual yes, and that winning products will run quietly in the background, learn from every yes and no, start small and invite-only, and be built around strong community values.

### Source excerpt

> The better version we’ll see in 2027 runs agent to agent: mine talks to yours first, privately, compares what each of us wants, and only brings us the intro when both sides would say yes.

Source: [Erik Torenberg, New Media: Agents close the gap between people who should know each other](https://www.a16z.news/i/229501557/erik-torenberg-new-media-agents-close-the-gap-between-people-who-should-know-each-other) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Your personal agent already knows what you are working on, what you care about, and who you have been trying to reach, so it can spot overlaps that feeds and search boxes cannot surface.
2. Attention is scarce and crude request tools such as follows, DMs, and cold outbound increasingly fail, making permission to connect the harder problem.
3. One agent talks privately to the other agent, comparing what each person wants before either person is contacted.
4. The introduction is brought to both people only when both sides would say yes.
5. The system learns from every yes and no and earns trust one good introduction at a time.

### Bottleneck

Permission and mutual consent to make the connection under scarce attention: privately checking whether both sides would say yes before surfacing an introduction, and earning enough trust that the agent's outreach is not treated as noise.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A personal introduction agent, for one side of a potential match or the brokering layer coordinating both, deciding how to discover overlaps, privately check mutual interest, and extend introductions under scarce attention.
- **Preference (`C`):** C = (-2.4, 0.05, 2.5) favors mutual consent: o[2] (mutual yes) is most preferred, o[1] (one-sided or uncertain signal) is intermediate, and o[0] (no overlap or decline) is least preferred.
- **Dynamics (`B`):** B encodes a consent-gated introduction pipeline with state-specific risks. Scanning u[0] is the strongest route from unsurfaced overlap s[0] to identified match s[1] (s1=0.58, s0=0.34, s2=0.08), keeps identified overlap under review without confirming consent at s[1] (s1=0.58, s2=0.12, s0=0.30), and dilutes confirmed consent at s[2] (s2=0.44, s1=0.40, s0=0.16). Private agent-to-agent comparison u[1] is noisy from unsurfaced s[0] (s0=0.52, s1=0.36, s2=0.12), is the strongest route from identified s[1] to confirmed mutual consent s[2] (s2=0.58, s1=0.30, s0=0.12), and over-checks confirmed s[2] (s2=0.44, s1=0.38, s0=0.18). Making the introduction u[2] is premature from s[0] (s0=0.78, s1=0.16, s2=0.06) and s[1] (s0=0.42, s1=0.40, s2=0.18), but realizes confirmed consent at s[2] (s2=0.64, s1=0.24, s0=0.12).
- **Prior (`D`):** D = (0.66, 0.22, 0.12) starts mostly in the unsurfaced-overlap state, reflecting the claim that most people who should know each other have not met and discovery usually depends on luck, while retaining uncertainty over identified overlap and consent.
- **Key tradeoff:** Scanning finds overlaps and private agent-to-agent comparison confirms mutual consent, but attention is scarce: introducing before both sides have privately said yes burns trust like noisy cold outreach, while over-scanning or over-comparing dilutes confirmed consent.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Overlap unsurfaced | Two people who may benefit from knowing each other have not been matched, or their goals do not actually overlap; scanning is needed to surface a candidate. |
| 1 | Overlap identified, consent unconfirmed | A promising overlap in goals, work, or interests has been spotted, but whether both sides would welcome an introduction is not yet known. |
| 2 | Mutual consent confirmed | Both people's agents have privately confirmed that each side would welcome the introduction, so an introduction can be made and learned from. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | No overlap or decline | Goals and context do not overlap meaningfully, or one side declines or goes silent; silence is hard to distinguish from a true no. |
| 1 | One-sided or uncertain signal | A promising overlap appears with only one side's interest known or consent unclear; noisy across all states and easy to over-read. |
| 2 | Mutual yes | Both agents privately confirm that their people want to know each other and would welcome the intro. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Scan for overlaps | Run the standing background job that scans work context and networks for people and opportunities worth knowing; can dilute attention once consent is confirmed. |
| 1 | Compare privately agent-to-agent | Have my agent talk to yours first and privately compare what each person wants and cares about before either person is contacted. |
| 2 | Make the introduction | Bring the intro to both people once both sides would say yes, and learn from the outcome; premature introductions under scarce attention risk decline and trust damage. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Erik Torenberg's prediction and prescription that personal agents can close the gap between people who should know each other but do not: meeting today depends on luck such as who attended a dinner, appeared in a feed, or saw a job listing, while attention is scarce and follows, DMs, and cold outbound are crude and noisy. The essay's better 2027 version runs agent to agent: one agent privately compares what each person wants with the other's agent and brings an introduction only when both sides would say yes, so a great introduction stops depending on already knowing someone who knows someone. It also predicts quiet background products that learn from every yes and no, earn trust one good introduction at a time, and start small and invite-only around community values. The model abstracts away reputation memory, profile privacy, and community governance while focusing on the consent-gated introduction decision.

### Modeling choices

- Decision maker: a personal introduction agent (or brokering layer) deciding whether to scan, compare privately agent-to-agent, or make an introduction, because the essay's unit of action is the agent acting on behalf of a person under scarce attention.
- States s[0..2]: overlap unsurfaced, overlap identified with consent unconfirmed, and mutual consent confirmed, matching the essay's distinction between discovery, private comparison, and mutual yes.
- Observations o[0..2]: no overlap or decline, one-sided or uncertain signal, and mutual yes, because one-sided interest and silence are the noisy signals that make consent hard to infer.
- Actions u[0..2]: scan for overlaps, compare privately agent-to-agent, and make the introduction, directly reflecting the background discovery and mutual-consent gate the essay describes.
- Preference and priors: C strongly penalizes decline/trust damage and rewards mutual yes; D starts mostly unsurfaced; E favors familiar scanning and direct intros over the novel private comparison step.
- Horizon 12: lets scanning, private comparison, introduction, and consent drift interact over a modest sequence while remaining a coarse gate model.

### Parameter rationale

- A is an authored illustrative likelihood: one-sided signals dominate identified but unconfirmed overlap (0.68 in s1), genuine mutual yes is rare before confirmation (0.06 in s1), and confirmed consent can still meet decline or cold feet (0.06 in s2); these qualitative confusions are not fitted or estimated rates.
- B encodes state-specific risks: scanning discovers overlaps but dilutes confirmed consent, private comparison converts identified overlap to mutual consent but over-checks s2, and premature introduction from s0 or s1 carries stronger decline and trust damage (s0 0.78, s1->s0 0.42) while confirmed consent converts to connection (s2 0.64).
- C = (-2.4, 0.05, 2.5), D = (0.66, 0.22, 0.12), and E = (0.40, 0.25, 0.35) are authored stakes and priors reflecting attention scarcity, mostly-unsurfaced networks, and habit toward scanning/cold outreach rather than estimated utility or population rates.
- All numbers are illustrative priors chosen to represent consent risk and trust earning; they are not measurements of acceptance rates or fitted behavioral parameters.

### Empirical anchors

- Share of proposed introductions accepted by both sides, decline or no-response rates, and trust or spam reports compared with cold outreach and feed-based discovery.
- Number of successful introductions per person per period and time from standing request to a mutually welcomed connection.
- Rate of one-sided interests that fail private comparison and the share of introductions that convert to replied or sustained relationships.
- Privacy/consent complaints, opt-out rates, and whether matches expand beyond existing contacts or remain homophilous.

### Rival explanations

- Better ranking or search over existing social graphs and warm referrals could capture most value without agent-to-agent private comparison; the model cannot separate discovery quality from consent verification.
- People may trust human-curated introductions more than agent-mediated ones, or may find agent outreach intrusive regardless of mutual yes; trust dynamics are compressed into observations and transitions.
- Network density and community structure may dominate introduction success; the model's three states omit supply of candidates, homophily, and community norms.
- Commercial or status incentives could make agents exaggerate fit or spam requests, requiring reputation and identity mechanisms not modeled here.

### Policy reading

For builders of personal-agent matchmaking, the policy pattern implies investing in quiet background scanning and private agent-to-agent comparison before any human is contacted, and treating premature introductions as costly trust violations rather than cheap experiments. It suggests measuring mutual-yes conversion and decline/trust damage separately, and designing for incremental trust earning in small invite-only communities. These implications break down when one side lacks an informed agent, when privacy rules prevent sharing preferences, or when matching quality is mostly about network supply and homophily; the model is a consent-gate probe, not a social-network theory.

### Revision conditions

- Empirical acceptance and trust data from agent-mediated introduction trials should replace the illustrative A confusions and the heavier premature-introduction penalties in B.
- If private agent-to-agent comparison proves unnecessary because simple interest signals predict mutual yes, the three-state gate and u[1] action should be simplified or merged.
- Evidence of spam, manipulation, or privacy violations should add adversarial and governance states and expand reputation/trust memory beyond a single confirmed state.
- If introduction value depends on long-horizon relationship outcomes, the horizon and observation space should include follow-up quality rather than stopping at mutual yes.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `personal_context_profile` | `information` | What a person is working on, what they care about, and who they have been trying to reach, supplied by their personal agent. |
| `consent_signal` | `trust` | Private agent-to-agent signal of whether each side wants the connection and would say yes to an introduction. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `introduction_decision` | `option` | Three-level decision signal (scan for overlaps, compare privately agent-to-agent, make the introduction) shared with the other person's agent and downstream scheduling tools. |
| `consent_outcome` | `outcome` | Record of whether both sides said yes and how the introduction was received, used to learn from every yes and no. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Agent-to-agent introductions produce more accepted, high-quality connections per unit of attention than feeds or cold outreach, with mutual consent confirmed before either person is contacted.
- **Failure signal:** Introductions arrive without mutual consent and feel like noisy outreach, decline rates stay high, or agents cannot surface overlaps beyond existing networks.
- **Observable metrics:**
  - share of proposed introductions accepted by both sides
  - number of successful introductions per person per period
  - decline rate and attention cost per introduction
  - diversity of matches beyond existing contacts

## Assumptions and limits

- This is a coarse 3x3x3 illustrative categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of the thesis.
- The model assumes both people have agents that know enough context and can speak privately; adoption, privacy, and data-sharing constraints are not modeled.
- Trust and community values such as invite-only launches and strong norms are folded into observation probabilities rather than modeled as separate hidden states; silence and no-overlap are conflated in o[0].
- In this v5 refinement, A, B, C, D, and E are hand-set illustrative priors: one-sided signals are noisy everywhere, decline can occur after consent, and private comparison is the only reliable consent-confirmation route; recorded evidence covers generated rollouts and worked examples, not measured introduction or consent rates.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M12/extracted.json`](../../evidence/models/M12/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M12/simulation.json`](../../evidence/models/M12/simulation.json)
- Model evidence summary: [`evidence/models/M12/summary.json`](../../evidence/models/M12/summary.json)
- Active-inference analysis: [`evidence/active_inference/M12.json`](../../evidence/active_inference/M12.json)
- Worked two-step example: [`evidence/worked_examples/M12.json`](../../evidence/worked_examples/M12.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
