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
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.94004, 0.0499667, 0.00999334)
\qquad \text{(M12.1)}
$$

**M12.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.68, 0.2, 0.12)
\qquad \text{(M12.2)}
$$

**M12.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.3, 0.1, 2.4)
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
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.4, 0.34, 0.26)
\qquad \text{(M12.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “No overlap or decline” (index 0, C = -2.300); the prior is `D = (0.6800, 0.2000, 0.1200)` and the posterior after that observation is `q0 = (0.9400, 0.0500, 0.0100)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.969. Values are copied from [`evidence/worked_examples/M12.json`](../../evidence/worked_examples/M12.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Scan for overlaps** (selected) | (0.219, 0.665, 0.116) | (0.288, 0.498, 0.214) | -0.098 | +0.274 | +0.177 | 0.400 | 0.9998 | yes (max \|Δ\| = 6.07e-08) |
| u1 — Compare privately agent-to-agent | (0.516, 0.379, 0.105) | (0.490, 0.338, 0.172) | -0.682 | +0.341 | -0.341 | 0.340 | 2.16e-04 | yes (max \|Δ\| = 4.64e-08) |
| u2 — Make the introduction | (0.657, 0.270, 0.073) | (0.589, 0.275, 0.136) | -1.002 | +0.294 | -0.708 | 0.260 | 4.63e-07 | yes (max \|Δ\| = 4.82e-07) |

Highest policy probability at t = 0: u0 — Scan for overlaps, `q(π=u0) = 0.9998`, with EU = -0.098, IG = +0.274, and neg-EFE = +0.177 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Scan for overlaps (matches highest-probability action: yes). Max |Δneg-EFE| = 4.82e-07; max |Δq(π)| = 6.07e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Scan for overlaps”) and observation `o0` (“No overlap or decline”), the predicted next state is `p1 = (0.2194, 0.6650, 0.1156)`, the unnormalized update is `(0.1821, 0.0998, 0.0058)`, and the posterior is `q1 = (0.6331, 0.3468, 0.0201)`. PyMDP's committed `simulation.beliefs[1]` is `(0.6331, 0.3468, 0.0201)`, with maximum absolute error 3.47e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The introduction agent must infer whether an overlap is still unsurfaced (s[0]), has been identified while consent remains unconfirmed (s[1]), or has confirmed mutual consent (s[2]), observing only noisy signals: no overlap or decline (o[0]), a one-sided or uncertain signal (o[1]), or a mutual yes (o[2]). A promising overlap in context does not show whether the other person would actually welcome an introduction.

### Epistemic value

Scanning and private comparison produce observations that can separate genuine mutual interest from a one-sided signal, but in these matrices making the introduction u[2] has the widest predicted-state spread and is information-gain-maximal on most of the belief simplex (137 of 231 grid beliefs; mean IG 0.386 vs 0.352 for scanning u[0] and 0.384 for private comparison u[1]). Premature introduction is therefore withheld for pragmatic reasons—its EU is negative from s[0] (-1.07) and s[1] (-0.09)—not because it produces little information.

### Pragmatic value

C = (-2.3, 0.1, 2.4) prefers a mutual yes o[2] over a one-sided signal o[1] and no overlap or decline o[0]. Scanning u[0] has the highest expected utility from unsurfaced s[0] (-0.12 vs -0.77 for comparison and -1.07 for introduction), private comparison u[1] from identified s[1] (+0.76 vs +0.34 for scanning and -0.09 for introduction), and making the introduction u[2] from confirmed mutual consent s[2] (+0.58 vs +0.23), while early introductions regress.

### Policy reading

Design intent: at prior D the policy puts about 0.99 probability on scanning u[0], shifts to private agent-to-agent comparison u[1] once identified overlap s[1] is credible, and makes the introduction u[2] once mutual consent s[2] is credible; drift out of s[2] (0.38 to s[1], 0.16 to s[0]) returns confirmed consent to comparison or scanning. Observed seed-0 rollout: the trace opens with scanning, exercises all three actions (counts [5,4,3], maximum share 0.42) and cycles as consent and overlap are upgraded or lost. Across seeds 0-4 every rollout passes with maximum share between 0.42 and 0.58; actions follow the sharp policy argmax. Because observations are noisy and transitions drift, posterior belief entropy can rise during a rollout (seed 0 goes 0.23 to 0.43; some seeds end near 0.74), which is a side effect of horizon-1 noisy inference rather than deliberate option-keeping.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Scan for overlaps = 5; u1 Compare privately agent-to-agent = 4; u2 Make the introduction = 3 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.981 |
| Max single-action share | 0.417 |
| Preference gain | +0.836 |
| Mean chosen expected utility (EU) | 0.296 |
| Mean chosen information gain (IG) | 0.340 |
| Mean chosen neg-EFE | 0.636 |
| Policy entropy (normalized mean) | 0.241 |
| Belief entropy, initial → final | 0.231 → 0.430 (reduction -0.199) |
| EFE recomputation max abs error | 4.82e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.417 ≤ 0.8); preference-gain check met (PG +0.836 > 0); EFE-consistency check met (max |Δneg-EFE| 4.82e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.417 (met) |
| Normalized action entropy | 0.000 | 0.981 |
| Preference gain (raw nats) | +1.361 | +0.836 |
| Mean chosen EU (raw nats) | 1.155 | 0.296 |
| Mean chosen IG | 0.278 | 0.340 |

Per-model analysis: [`evidence/active_inference/M12.json`](../../evidence/active_inference/M12.json). Recomputed from `evidence/models/M12/extracted.json`, `evidence/models/M12/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.836–0.981 (mean 0.902); preference gain +0.836–+2.219 (mean +1.278); max action share 0.417–0.583 (mean 0.517).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 5 / 4 / 3 | 3 | 0.981 | +0.836 | 0.417 | met |
| 1 | 3 / 7 / 2 | 3 | 0.873 | +1.436 | 0.583 | met |
| 2 | 3 / 7 / 2 | 3 | 0.873 | +0.853 | 0.583 | met |
| 3 | 3 / 6 / 3 | 3 | 0.946 | +1.044 | 0.500 | met |
| 4 | 1 / 6 / 5 | 3 | 0.836 | +2.219 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Scan for overlaps | u1 — Compare privately agent-to-agent | u2 — Make the introduction |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 115 (49.8%) | 91 (39.4%) | 25 (10.8%) |
| Best-IG grid points | 16 | 78 | 137 |
| Observed seed-0 action counts | 5 | 4 | 3 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.869); grid-optimal actions: u0 (Scan for overlaps), u1 (Compare privately agent-to-agent), u2 (Make the introduction); observed seed-0 actions: u0 (Scan for overlaps), u1 (Compare privately agent-to-agent), u2 (Make the introduction); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.296 | 0.178 | -0.118 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.773 | 0.552 | -0.221 |
| Preference range `max C - min C` (raw nats) | 4.600 | 4.700 | +0.100 |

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
- **Decision maker:** A personal introduction agent, for one side of a potential match or the brokering layer coordinating both, deciding how to advance a potential introduction.
- **Preference (`C`):** C = (-2.3, 0.1, 2.4) favors mutual consent: o[2] (mutual yes) is most preferred, o[1] (one-sided or uncertain signal) is intermediate, and o[0] (no overlap or decline) is least preferred.
- **Dynamics (`B`):** Scanning u[0] is the strongest route from unsurfaced overlap s[0] to identified match s[1] (0.68 from s[0]) and keeps identified overlap under review (0.44), but a standing background scan can dilute confirmed consent s[2] (0.36 to s[1], 0.26 to s[0]). Private agent-to-agent comparison u[1] is weak from unsurfaced s[0] (0.54 stays s[0]) but is the strongest route from identified overlap s[1] to confirmed mutual consent s[2] (0.52), while extra comparison disturbs confirmed consent (0.42 to s[1]). Making the introduction u[2] early from s[0] or s[1] risks decline and regress (0.68 stays s[0]; 0.32 to s[0] from s[1]), but is strongest at maintaining mutual consent s[2] (0.46) while consent drift returns it to s[1] (0.38) or s[0] (0.16).
- **Prior (`D`):** D = (0.68, 0.20, 0.12) starts with most mass on the unsurfaced-overlap state s[0], reflecting the claim that most people who should know each other have not met and that discovery usually depends on luck, while retaining uncertainty over identified overlap and consent.
- **Key tradeoff:** Scanning broadly to find overlaps and then comparing privately agent-to-agent to confirm mutual consent before introducing, versus the attention cost and trust damage of premature introductions when consent is only one-sided or still unconfirmed.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Overlap unsurfaced | Two people who may benefit from knowing each other have not been matched, or their goals do not actually overlap. |
| 1 | Overlap identified, consent unconfirmed | A promising overlap in goals, work, or interests has been spotted, but whether both sides would say yes is not yet known. |
| 2 | Mutual consent confirmed | Both people's agents have confirmed that each side would welcome the introduction, so the intro can be made. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | No overlap or decline | Goals and context do not overlap meaningfully, or one side declines the connection. |
| 1 | One-sided or uncertain signal | A promising overlap appears but only one side's interest is known or consent is still unclear. |
| 2 | Mutual yes | Both agents privately confirm that their people want to know each other and would welcome the intro. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Scan for overlaps | Run the standing background job that looks across work context and networks for people and opportunities worth knowing. |
| 1 | Compare privately agent-to-agent | Have my agent talk to yours first and privately compare what each person wants and cares about. |
| 2 | Make the introduction | Bring the intro to both people once both sides would say yes, and learn from the outcome. |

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
- Trust and community values such as invite-only launches and strong community norms are folded into observation probabilities rather than modeled as separate hidden states.
- In this v3 remediation, A, B, C, D, and E are hand-set illustrative priors designed so scanning, private comparison, and introduction-making have state-contingent suitability; the recorded robustness checks cover seeds 0-4 at horizon 12 under a sharp gamma=16 horizon-1 policy, and belief entropy can rise under noisy observations and drifting consent, not measured introduction or consent rates.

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
