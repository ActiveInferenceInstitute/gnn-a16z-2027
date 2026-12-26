<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M35 — 2027 will be the year of “DMing the hiring manager"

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
| Code | `M35` |
| Number | 35 |
| GNN model name | Hiring-Manager Honeypot |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | The New Founder Class |
| Title | 2027 will be the year of “DMing the hiring manager" |
| Contributors | Katie Shwartz |
| Contributor team | Ecosystem Growth |
| Source heading | 2027 will be the year of “DMing the hiring manager" |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--17) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 35 (M35) — Hiring-Manager Honeypot: six-panel evidence figure](../../manuscript/figures/models/M35.png)

**Model 35 (M35) — Hiring-Manager Honeypot.** Six-panel evidence figure for the Big Idea “2027 will be the year of “DMing the hiring manager"” (Katie Shwartz; The New Founder Class), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M35/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Unseen by top talent; s1 = Honeypot attention; s2 = Upside-down hiring in progress; o0 = AI slop and silence; o1 = Top-talent attention; o2 = Direct DM from a top candidate; u0 = Publish a conventional JD; u1 = Become the public honeypot; u2 = Run upside-down hiring. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M35.png) · [vector PDF](../../manuscript/figures/models_pdf/M35.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M35/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M35/simulation.json`. Numbers (M35.1)–(M35.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M35

These equations instantiate the shared family definitions for **M35: Hiring-Manager Honeypot** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Unseen by top talent`; `s_1 = Honeypot attention`; `s_2 = Upside-down hiring in progress`; `o_0 = AI slop and silence`; `o_1 = Top-talent attention`; `o_2 = Direct DM from a top candidate`; `u_0 = Publish a conventional JD`; `u_1 = Become the public honeypot`; `u_2 = Run upside-down hiring`

**M35.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Publish a conventional JD`, `Become the public honeypot`, and `Run upside-down hiring`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.925057, 0.0680778, 0.00686499)
\qquad \text{(M35.1)}
$$

**M35.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.77, 0.17, 0.06)
\qquad \text{(M35.2)}
$$

**M35.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2, 0.9, 2.7)
\qquad \text{(M35.3)}
$$

**M35.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M35.4)}
$$

**M35.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.64, 0.26, 0.1)
\qquad \text{(M35.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “AI slop and silence” (index 0, C = -2.000); the prior is `D = (0.7700, 0.1700, 0.0600)` and the posterior after that observation is `q0 = (0.9251, 0.0681, 0.0069)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.966. Values are copied from [`evidence/worked_examples/M35.json`](../../evidence/worked_examples/M35.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Publish a conventional JD | (0.791, 0.151, 0.059) | (0.711, 0.200, 0.089) | -1.002 | +0.181 | -0.821 | 0.640 | 3.36e-08 | yes (max \|Δ\| = 7.39e-08) |
| **u1 — Become the public honeypot** (selected) | (0.249, 0.599, 0.152) | (0.389, 0.456, 0.155) | +0.049 | +0.261 | +0.311 | 0.260 | 1.0000 | yes (max \|Δ\| = 4.77e-08) |
| u2 — Run upside-down hiring | (0.596, 0.267, 0.137) | (0.586, 0.275, 0.139) | -0.550 | +0.288 | -0.262 | 0.100 | 4.04e-05 | yes (max \|Δ\| = 6.90e-10) |

Highest policy probability at t = 0: u1 — Become the public honeypot, `q(π=u1) = 1.0000`, with EU = +0.049, IG = +0.261, and neg-EFE = +0.311 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Become the public honeypot (matches highest-probability action: yes). Max |Δneg-EFE| = 7.39e-08; max |Δq(π)| = 2.75e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Become the public honeypot”) and observation `o0` (“AI slop and silence”), the predicted next state is `p1 = (0.2494, 0.5989, 0.1517)`, the unnormalized update is `(0.2095, 0.1677, 0.0121)`, and the posterior is `q1 = (0.5381, 0.4308, 0.0312)`. PyMDP's committed `simulation.beliefs[1]` is `(0.5381, 0.4308, 0.0312)`, with maximum absolute error 5.48e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The hiring manager cannot directly observe whether the role is unseen behind a conventional JD (s0), has become a public honeypot drawing attention (s1), or is moving into upside-down hiring through direct DMs (s2). Inbound slop and silence can come from an unseen role or from a public post that drew slop alongside vanity clicks (o1 0.11 from s0, o0 0.28 from s1), and continued attention persists inside live conversations (o1 0.26 from s2), so funnel state must be inferred before choosing how to show up.

### Epistemic value

Becoming the public honeypot (u1) and running upside-down hiring (u2) spread predicted attention across states the likelihood distinguishes. Over the 231-point grid at gamma 16, policy argmax splits u0 0, u1 138, u2 93; mean IG is 0.286 for u0, 0.281 for u1, 0.314 for u2; IG-maximal counts are u0 73, u1 2, u2 156. At the prior D the policy posterior is (0.000, 0.999, 0.001).

### Pragmatic value

C=(-2.0, 0.9, 2.7) prefers a direct DM from a top candidate (o2) over top-talent attention (o1) and penalizes AI slop and silence (o0). Public honeypot reach (u1) moves an unseen role into attention (0.60 s1 from s0) and replenishes presence after conversations; upside-down DM hiring (u2) converts attention into direct conversations (0.76 to s2 from s1, 0.20 s1, 0.04 s0); conventional JD publishing (u0) keeps or regresses the funnel toward unseen slop.

### Policy reading

Design intent: become the public honeypot (u1) while the role is unseen and whenever attention needs replenishing, then run upside-down DM hiring (u2) once honeypot attention is inferred, leaving conventional JD publishing (u0) as the legacy process habit (never policy-argmax on the 231-point grid; policy argmax: u1 138, u2 93, u0 0). On seed 0 the realized action sequence is [1,2,2,1,1,2,1,2,1,2,2,2,1,1,1,1], counts u0=0, u1=9, u2=7 (max share 0.562, preference gain +1.747, mean chosen IG 0.291, observation trace 0012200121012222), with switches driven by noisy attention/slop/DM readouts.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 16 steps |
| Action counts (seed 0) | u0 Publish a conventional JD = 0; u1 Become the public honeypot = 9; u2 Run upside-down hiring = 7 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.624 |
| Max single-action share | 0.562 |
| Preference gain | +1.747 |
| Mean chosen expected utility (EU) | 0.674 |
| Mean chosen information gain (IG) | 0.291 |
| Mean chosen neg-EFE | 0.966 |
| Policy entropy (normalized mean) | 0.107 |
| Belief entropy, initial → final | 0.263 → 0.366 (reduction -0.103) |
| EFE recomputation max abs error | 2.20e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.562 ≤ 0.8); preference-gain check met (PG +1.747 > 0); EFE-consistency check met (max |Δneg-EFE| 2.20e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +2.446 | +1.747 |
| Mean chosen EU (raw nats) | 1.508 | 0.674 |
| Mean chosen IG | 0.249 | 0.291 |

Per-model analysis: [`evidence/active_inference/M35.json`](../../evidence/active_inference/M35.json). Recomputed from `evidence/models/M35/extracted.json`, `evidence/models/M35/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.602–0.631 (mean 0.622); preference gain +1.747–+2.584 (mean +1.933); max action share 0.500–0.625 (mean 0.550).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 9 / 7 | 2 | 0.624 | +1.747 | 0.562 | met |
| 1 | 0 / 7 / 9 | 2 | 0.624 | +1.816 | 0.562 | met |
| 2 | 0 / 8 / 8 | 2 | 0.631 | +1.747 | 0.500 | met |
| 3 | 0 / 6 / 10 | 2 | 0.602 | +1.772 | 0.625 | met |
| 4 | 0 / 8 / 8 | 2 | 0.631 | +2.584 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Publish a conventional JD | u1 — Become the public honeypot | u2 — Run upside-down hiring |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 138 (59.7%) | 93 (40.3%) |
| Best-IG grid points | 73 | 2 | 156 |
| Observed seed-0 action counts | 0 | 9 | 7 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.614); grid-optimal actions: u1 (Become the public honeypot), u2 (Run upside-down hiring); observed seed-0 actions: u1 (Become the public honeypot), u2 (Run upside-down hiring); unused in seed 0: u0 (Publish a conventional JD); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.499 | 0.372 | -0.127 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.777 | 0.569 | -0.208 |
| Preference range `max C - min C` (raw nats) | 4.900 | 4.700 | -0.200 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

In 2027 hiring managers will stop staying behind the scenes and become the public face of their roles, acting as honeypots for top talent on social media and turning careers pages into human profiles. The best hires will come through DMs, group chats, and threads in an upside-down process that meets great people first and shapes roles around them.

### Request or prediction

Shwartz predicts that hiring managers will become public faces and honeypots for top talent on socials—especially X—pitching roles in new-media-native ways and inviting candidates to DM them, while hiring shifts to an upside-down, people-over-process approach centered on social conversations and careers pages that highlight the hiring manager and teammates.

### Source excerpt

> Their job will be to become a honeypot for top talent and make every opportunity at the company impossible to scroll past on socials (especially on X).

Source: [2027 will be the year of “DMing the hiring manager"](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--17) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Competition among frontier labs and startups for the same top 0.01% of engineers and operators makes conventional job descriptions and careers pages ineffective and floods pipelines with AI slop.
2. Hiring managers become the public face of their roles, pitching opportunities in a compelling, new-media-native way on socials so the company is impossible to scroll past.
3. Candidates who get excited respond by DMing the hiring manager personally, moving the first conversation into DMs, group chats, and threads.
4. An upside-down process meets great people first and shapes the role around them instead of opening a fixed role and searching for candidates to fill it.
5. Careers pages redesigned around the hiring manager's face, name, socials, and future teammates make the process more human and let candidates dig deeper.

### Bottleneck

Getting the attention of the top 0.01% of engineers and operators when AI-generated applications and conventional job descriptions are easy to ignore, and having the public presence and trust to convert that attention into direct, human conversations over DMs.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** A hiring manager choosing how to show up to attract top talent: publish a conventional job description, become a public honeypot on socials, or run upside-down hiring through direct DMs.
- **Preference (`C`):** C=(-2.0, 0.9, 2.7) ranks a direct DM from a top candidate (o2) above top-talent attention (o1) and penalizes AI slop and silence (o0): o0 < o1 < o2. Attention is positively valued (status and reach) but worth less than a direct conversation that can shape a role around the candidate.
- **Dynamics (`B`):** B encodes a reach-convert-replenish cycle rather than a one-way ladder. Publishing a conventional JD (u0) keeps s0 unseen (0.82) and regresses attention (0.44 to s0, 0.40 s1, 0.16 s2) or conversations (0.30 s0, 0.49 s1, 0.21 s2). Becoming the public honeypot (u1) turns an unseen role into attention (0.60 to s1 from s0, 0.14 s2), sustains attention (0.60 s1 from s1, 0.28 s2), and replenishes public presence from conversations (0.46 s2, 0.44 s1, 0.10 s0 from s2). Upside-down DM hiring (u2) stalls from s0 (0.64 stays unseen), converts honeypot attention into direct DMs (0.76 to s2 from s1, 0.20 s1, 0.04 s0), and erodes conversations back to attention when repeated without fresh public presence (0.58 to s1, 0.28 s2, 0.14 s0 from s2).
- **Prior (`D`):** D=(0.77, 0.17, 0.06) starts mostly on the unseen state with meaningful uncertainty, reflecting the essay's starting point of companies writing JDs and updating careers pages while struggling to get top talent's attention.
- **Key tradeoff:** A conventional job description is cheap and habitual (E[u0]=0.64) but buried in AI slop and regresses attention into process; becoming a public honeypot is the reach move that makes the role hard to scroll past; upside-down DM hiring is the conversion move that shapes roles around candidates but erodes conversations when repeated without replenishing public presence. Public posts attract slop alongside attention (A[o0|s1]=0.28), so the hiring manager must infer whether the funnel holds unseen, attention, or live conversations before choosing.
- **Horizon:** 16 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unseen by top talent | The role sits behind a conventional job description and careers page, unseen by top candidates and buried in AI slop applications. |
| 1 | Honeypot attention | The hiring manager is a visible public face whose new-media-native pitch makes the opportunity hard to scroll past and draws top-talent attention on socials. |
| 2 | Upside-down hiring in progress | Top candidates DM the hiring manager directly over socials, group chats, and threads, and the role is shaped around the person rather than the person fitted to a fixed opening. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | AI slop and silence | Generic AI-generated applications, resumes, and replies arrive while top talent pays no attention; public posts can attract slop alongside real reach (A[o0\|s1]=0.28). |
| 1 | Top-talent attention | Top engineers and operators notice, follow, and engage with the hiring manager's posts and opportunities on socials; unseen postings can show vanity attention (A[o1\|s0]=0.11). |
| 2 | Direct DM from a top candidate | A top candidate DMs the hiring manager or joins a thread or group chat to talk about the role and how it could be shaped. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Publish a conventional JD | Stay behind the scenes: write a job description, update the careers page, and sift through resumes; the conventional pipeline habit that keeps the role unseen or regresses attention and conversations toward process and slop. |
| 1 | Become the public honeypot | Become the public face of the role, post new-media-native pitches on socials (especially X), and feature the hiring manager and teammates on careers pages so the role is hard to scroll past. |
| 2 | Run upside-down hiring | Meet great people over DMs, group chats, and threads and shape the role around them instead of filling a fixed opening; converts honeypot attention into direct conversations, but repeated outreach without fresh public presence erodes conversations. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Katie Shwartz's prediction that in 2027 hiring managers will stop staying behind the scenes and become the public face of their roles, acting as a honeypot for top talent and making opportunities impossible to scroll past on socials, especially X. The essay describes pitching opportunities in a compelling new-media-native way and inviting candidates to DM the hiring manager personally; it says the best hires will be made over socials through DMs, group chats, and threads in an upside-down hiring approach that prioritizes people over process—meeting great people and shaping the role around them instead of opening a role and then searching—and that careers pages will highlight the hiring manager's face, name, and social links plus teammates. It also notes companies spend hours on JDs, careers pages, and resume screening only to get AI slop, while frontier labs and startups compete for a tiny top slice of engineers and operators. The model compresses the hiring manager's choice among publishing a conventional JD, becoming a public honeypot, and running upside-down DM hiring over unseen, honeypot-attention, and upside-down-conversation states; it abstracts away candidate quality distributions, platform algorithms, compensation, and formal HR process.

### Modeling choices

- The decision maker is a hiring manager because the essay's shift is about how hiring managers show up publicly and interact with candidates rather than how candidates apply through portals.
- The three hidden states track the attention funnel (unseen, honeypot attention, upside-down hiring in progress) because the essay's mechanism runs from being buried in slop to drawing top-talent attention to direct conversations that shape roles.
- The three observations separate AI slop and silence, top-talent attention, and a direct DM from a top candidate; public posts can draw slop alongside attention, and unseen roles can show vanity attention, so funnel state is uncertain.
- The three actions are publish a conventional JD, become the public honeypot, and run upside-down DM hiring, matching the old behind-the-scenes pipeline, the new public-face honeypot, and the people-first conversion step over socials.
- C ranks a direct DM from a top candidate above top-talent attention above slop and silence, giving positive value to attention because it is a status and reach signal; D starts mostly unseen; E tilts toward the conventional JD and careers-page habit; horizon 16 covers repeated reach-convert-replenish cycles.

### Parameter rationale

- The A matrix entries are authored illustrative priors: unseen roles emit slop and silence at 0.84 with little vanity attention (0.11), honeypot attention reads as top-talent attention at 0.65 but also draws slop at 0.28 and some DMs at 0.07, and upside-down conversations read as a direct DM at 0.66 with continued attention at 0.26. These values encode the essay's qualitative noise claims and are not estimated from recruiting data.
- The B entries are authored illustrative priors: a conventional JD keeps the role unseen (0.82 s0) and submerges attention or conversations, public honeypot reach turns s0 into attention (0.60 to s1) and replenishes attention from conversations (0.46 s2, 0.44 s1 from s2), upside-down DM hiring converts attention into direct conversations strongly (0.76 to s2 from s1, 0.20 s1, 0.04 s0), fails cold from s0 (0.64 s0), and erodes back to attention when repeated without fresh reach (0.58 s1 from s2). They are illustrative priors, not fitted transition rates.
- C=(-2.0, 0.9, 2.7), D=(0.77, 0.17, 0.06), and E=(0.64, 0.26, 0.10) are authored priors capturing the negative slop penalty, positive attention value, strong preference for direct candidate DMs, the mostly unseen starting point, and the conventional JD habit.
- The horizon of 16 and gamma of 16 are modeling conventions for the POMDP; the essay's phrase about the top 0.01% of engineers and operators is descriptive context, not a calibrated parameter.

### Empirical anchors

- Hiring-manager social posts and their engagement from qualified candidates (follows, replies, DMs) compared with conventional job-board postings, measurable from recruiting and social analytics.
- Share of interviews and hires originating from direct DMs, group chats, or threads versus career-page applications, and quality ratings of inbound candidates to distinguish top-talent attention from AI slop.
- Time from first public post or engagement to a direct candidate conversation and role-shaping interview, which could test the replenish-convert cycle.
- Careers-page presentation of the hiring manager and teammates versus role-level descriptions, paired with candidate click-through and application quality.

### Rival explanations

- A conventional-recruiting account says structured job descriptions and inbound funnels remain efficient and that public posting mainly adds noise; the model treats the JD as disfavored legacy behavior and may understate its value for compliance, sorting, or scale.
- A platform-algorithm account says reach is driven mainly by social distribution and follower count rather than manager behavior; the model abstracts away platform mechanics and audience size, so it cannot separate honeypot content from distribution effects.
- A candidate-quality account says top candidates choose roles based on compensation, mission, and team rather than DMs; the model reduces candidate response to an attention funnel without pay, scope, or mission dimensions.

### Policy reading

The model's contingent policy implies that hiring managers should build public honeypot reach while the role is unseen or attention needs replenishment, then move to upside-down DM hiring once top-talent attention is inferred, using conventional JD posting only as a legacy fallback. For organizations, it supports letting hiring managers be visible public faces and giving them room to shape roles around candidates. These implications rely on the authored conversion and erosion rates; they break down if conventional JDs remain the main quality filter, if public reach depends mostly on platform algorithms, or if candidates weigh compensation and role substance far more than manager visibility.

### Revision conditions

- If data show conventional job postings still produce a large share of high-quality hires, the role of u0 and its regression transitions should be revised upward.
- If cold DMs convert candidates effectively without prior public honeypot attention, the s0-to-s2 transition for upside-down hiring should be increased and the reach-first sequence weakened.
- If public attention decays much faster or saturates with repeated posting, the replenishment and lapse terms for u1 and u2 should be adjusted to include fatigue or audience overlap.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `candidate_attention_signal` | `attention` | Observable engagement from top candidates on socials—views, follows, thread replies, and DMs—treated as evidence of honeypot reach. |
| `inbound_application_quality` | `information` | Quality signal of inbound applications and resumes, separating AI slop from credible top-talent interest. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `hiring_show_action` | `option` | The chosen hiring approach (conventional JD, public honeypot, or upside-down DM hiring) as a three-level action signal for downstream talent and employer-brand models. |
| `dm_conversation_signal` | `coordination` | Presence and depth of direct conversations with top candidates over DMs, group chats, and threads. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, roles where hiring managers act as public honeypots and engage candidates directly over socials would show more top-talent DMs, higher offer acceptance, and better role-fit hires than conventional JD-and-resume pipelines.
- **Failure signal:** Top candidates would continue to respond mainly to conventional job postings or recruiters, or public hiring-manager content and DMs would produce fewer and lower-quality hires than traditional pipelines.
- **Observable metrics:**
  - number of direct DMs from qualified top-talent candidates per role
  - share of interviews and hires originating from socials versus job-board applications
  - engagement and reach of hiring-manager posts on X and other socials
  - share of roles shaped around a candidate rather than a pre-fixed opening
  - quality and relevance of inbound applications, slop versus top-talent

## Assumptions and limits

- This is a coarse 3x3x3 categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast of hiring outcomes.
- The model compresses social media, DMs, group chats, threads, and careers-page tactics into three actions and three latent states and does not represent candidate quality beyond a three-state attention funnel.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative mechanism; they are not estimates fitted to recruiting or labor-market data. Vanity-attention noise from unseen roles (A[o1|s0]=0.11) and slop alongside honeypot reach (A[o0|s1]=0.28) are simplifying illustrative confusions.
- Publishing a conventional JD (u0) is a disfavored legacy habit in this illustrative model and is never policy-argmax on the 231-point grid; this is not a claim that conventional postings never work. The essay's phrase 'top 0.01% of engineers and operators' is treated as descriptive context rather than a measured threshold.
- Seeds 0-4 are checked at horizon 16 and gamma 16; the seed-0 rollout is one illustrative draw, not a unique optimum; t=0/t=1 worked values are generated under evidence/worked_examples/M35.json.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M35/extracted.json`](../../evidence/models/M35/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M35/simulation.json`](../../evidence/models/M35/simulation.json)
- Model evidence summary: [`evidence/models/M35/summary.json`](../../evidence/models/M35/summary.json)
- Active-inference analysis: [`evidence/active_inference/M35.json`](../../evidence/active_inference/M35.json)
- Worked two-step example: [`evidence/worked_examples/M35.json`](../../evidence/worked_examples/M35.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
