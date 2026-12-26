<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M35 — 2027 will be the year of “DMing the hiring manager"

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

**Model 35 (M35) — Hiring-Manager Honeypot.** Six-panel evidence figure for the Big Idea “2027 will be the year of “DMing the hiring manager"” (Katie Shwartz; The New Founder Class), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M35/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_funnel(3: Unseen behind JD/Honeypot attention/Upside-down conversations) × s_role_fit(2: Fixed opening/process-first/Shaped around candidate/people-first); o0–o5 = joint observations over o_candidate(3: AI slop/silence/Top-talent attention/Direct top-candidate DM) × o_role(2: Fixed job spec/Shaped-around-candidate role); u0 = Publish conventional JD; u1 = Become public honeypot; u2 = Run upside-down DM hiring. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M35.png) · [vector PDF](../../manuscript/figures/models_pdf/M35.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M35/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M35/simulation.json`. Numbers (M35.1)–(M35.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M35

These equations instantiate the shared family definitions for **M35: Hiring-Manager Honeypot** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_funnel (Attention funnel stage, 3 levels)`; `s_role_fit (Role design orientation, 2 levels)`; `o_candidate (Candidate signal, 3 levels)`; `o_role (Role format signal, 2 levels)`; `u_0 = Publish conventional JD`; `u_1 = Become public honeypot`; `u_2 = Run upside-down DM hiring`

**M35.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Publish conventional JD`, `Become public honeypot`, and `Run upside-down DM hiring`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.366984, 0.507313, 0.0584179, 0.0488156, 0.0132813, 0.00518745)
\qquad \text{(M35.1)}
$$

**M35.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.57, 0.18, 0.1368, 0.0432, 0.0532, 0.0168)
\qquad \text{(M35.2)}
$$

**M35.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.8, -1, 0, 1.8, 1.7, 3.5)
\qquad \text{(M35.3)}
$$

**M35.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M35.4)}
$$

**M35.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.6, 0.27, 0.13)
\qquad \text{(M35.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “AI slop/silence × Shaped-around-candidate role” (index 1, C = -1.000); the prior is `D = (0.5700, 0.1800, 0.1368, 0.0432, 0.0532, 0.0168)` and the posterior after that observation is `q0 = (0.3670, 0.5073, 0.0584, 0.0488, 0.0133, 0.0052)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -1.179. Values are copied from [`evidence/worked_examples/M35.json`](../../evidence/worked_examples/M35.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Publish conventional JD | (0.515, 0.275, 0.104, 0.051, 0.037, 0.018) | (0.472, 0.223, 0.127, 0.086, 0.045, 0.047) | -1.150 | +0.310 | -0.839 | 0.600 | 3.05e-12 | yes (max \|Δ\| = 1.71e-08) |
| **u1 — Become public honeypot** (selected) | (0.091, 0.114, 0.275, 0.340, 0.082, 0.098) | (0.175, 0.170, 0.184, 0.242, 0.066, 0.163) | +0.460 | +0.408 | +0.868 | 0.270 | 0.9997 | yes (max \|Δ\| = 1.34e-08) |
| u2 — Run upside-down DM hiring | (0.130, 0.436, 0.063, 0.205, 0.041, 0.124) | (0.234, 0.296, 0.091, 0.179, 0.044, 0.156) | -0.008 | +0.406 | +0.398 | 0.130 | 2.63e-04 | yes (max \|Δ\| = 1.80e-09) |

Highest policy probability at t = 0: u1 — Become public honeypot, `q(π=u1) = 0.9997`, with EU = +0.460, IG = +0.408, and neg-EFE = +0.868 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Become public honeypot (matches highest-probability action: yes). Max |Δneg-EFE| = 1.71e-08; max |Δq(π)| = 1.34e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Become public honeypot”) and observation `o0` (“AI slop/silence × Fixed job spec”), the predicted next state is `p1 = (0.0906, 0.1140, 0.2752, 0.3401, 0.0823, 0.0979)`, the unnormalized update is `(0.0654, 0.0302, 0.0611, 0.0114, 0.0061, 0.0004)`, and the posterior is `q1 = (0.3746, 0.1731, 0.3498, 0.0654, 0.0351, 0.0020)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3746, 0.1731, 0.3498, 0.0654, 0.0351, 0.0020)`, with maximum absolute error 1.41e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The hiring manager observes o_candidate (AI slop/silence, top-talent attention, direct top-candidate DM) and o_role (fixed job spec vs shaped-around-candidate role) while hidden factors are s_funnel (Unseen behind JD, Honeypot attention, Upside-down conversations) and s_role_fit (Fixed opening/process-first vs Shaped around candidate/people-first). Public posts draw slop alongside attention (0.24–0.30), unseen roles emit some attention noise (0.16 from unseen+shaped), and shaped conversations can still read attention-heavy, so funnel stage and role orientation must be inferred jointly.

### Epistemic value

Two modalities separate candidate response from role shape: A_candidate identifies top-talent attention (0.62 at honeypot+fixed) and direct DMs (0.76 at conversations+shaped), while A_role separates fixed (0.62–0.86) from shaped role formats (0.66–0.94). Honeypot and upside-down hiring spread predictions across funnel and role states; at prior D the one-step policy posterior is u1 honeypot 0.93 and u2 upside-down 0.07, with u0 JD 0.00.

### Pragmatic value

Joint preference sums C_candidate=(-2.0, 0.8, 2.5) and C_role=(-0.8, 1.0): direct DM plus shaped role is best (+3.5), top-talent attention plus shaped role +1.8, and slop with fixed spec worst (-2.8). u1 builds attention and gradually shapes roles, u2 converts attention to conversations and shapes roles strongly but lapses without fresh reach, and u0 keeps or regresses toward unseen fixed roles.

### Policy reading

Design intent: become the public honeypot (u1) while unseen or when attention needs replenishing, run upside-down DM hiring (u2) once attention is believed, and treat conventional JD publishing (u0) as legacy process habit. On seed 0 the policy realizes action trace 1212121212221122 with observation trace 1053501353025553, counts u0=0, u1=7, u2=9 (max share 0.562, preference gain +2.292, mean chosen IG 0.392). All seeds 0–4 pass; implications break down if conventional JDs remain the main quality filter or platform algorithms dominate reach.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 16 steps |
| Action counts (seed 0) | u0 Publish conventional JD = 0; u1 Become public honeypot = 7; u2 Run upside-down DM hiring = 9 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.624 |
| Max single-action share | 0.562 |
| Preference gain | +2.292 |
| Mean chosen expected utility (EU) | 1.263 |
| Mean chosen information gain (IG) | 0.392 |
| Mean chosen neg-EFE | 1.654 |
| Policy entropy (normalized mean) | 0.183 |
| Belief entropy, initial → final | 0.620 → 0.517 (reduction +0.102) |
| EFE recomputation max abs error | 2.77e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.562 ≤ 0.8); preference-gain check met (PG +2.292 > 0); EFE-consistency check met (max |Δneg-EFE| 2.77e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +2.446 | +2.292 |
| Mean chosen EU (raw nats) | 1.508 | 1.263 |
| Mean chosen IG | 0.249 | 0.392 |

Per-model analysis: [`evidence/active_inference/M35.json`](../../evidence/active_inference/M35.json). Recomputed from `evidence/models/M35/extracted.json`, `evidence/models/M35/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.565–0.631 (mean 0.605); preference gain +2.179–+3.423 (mean +2.548); max action share 0.500–0.688 (mean 0.600).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 7 / 9 | 2 | 0.624 | +2.292 | 0.562 | met |
| 1 | 0 / 5 / 11 | 2 | 0.565 | +2.179 | 0.688 | met |
| 2 | 0 / 8 / 8 | 2 | 0.631 | +2.548 | 0.500 | met |
| 3 | 0 / 6 / 10 | 2 | 0.602 | +2.298 | 0.625 | met |
| 4 | 0 / 6 / 10 | 2 | 0.602 | +3.423 | 0.625 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Publish conventional JD | u1 — Become public honeypot | u2 — Run upside-down DM hiring |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 76 (32.9%) | 155 (67.1%) |
| Best-IG grid points | 65 | 6 | 160 |
| Observed seed-0 action counts | 0 | 7 | 9 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.577); grid-optimal actions: u1 (Become public honeypot), u2 (Run upside-down DM hiring); observed seed-0 actions: u1 (Become public honeypot), u2 (Run upside-down DM hiring); unused in seed 0: u0 (Publish conventional JD); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 2 of 3 actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.499 | 0.364 | -0.135 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.777 | 0.645 | -0.132 |
| Preference range `max C - min C` (raw nats) | 4.900 | 6.300 | +1.400 |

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

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** A hiring manager choosing how to show up to attract top talent: publish a conventional job description, become a public honeypot on socials, or run upside-down hiring through direct DMs.
- **Preference (`C`, modality log-preferences):** C_candidate=(-2.0, 0.8, 2.5) ranks direct top-candidate DMs above top-talent attention above AI slop/silence; C_role=(-0.8, 1.0) favors a shaped-around-candidate role over a fixed job spec. Jointly, direct DM plus shaped role is best (+3.5), top-talent attention plus shaped role (+1.8), AI slop with fixed spec worst (-2.8).
- **Dynamics (`B`, factor transitions):** B_funnel[u, next, prev] rows next: u0 conventional JD ((0.84,0.46,0.30),(0.12,0.38,0.50),(0.04,0.16,0.20)); u1 public honeypot ((0.22,0.10,0.08),(0.62,0.60,0.48),(0.16,0.30,0.44)); u2 upside-down DM ((0.64,0.04,0.14),(0.27,0.20,0.58),(0.09,0.76,0.28)). B_role_fit[u]: u0 ((0.88,0.48),(0.12,0.52)); u1 ((0.74,0.22),(0.26,0.78)); u2 ((0.38,0.12),(0.62,0.88)). Conventional JD keeps unseen 0.84 and submerges attention; honeypot turns unseen→attention 0.62, sustains attention 0.60, and replenishes attention from conversations 0.48; upside-down DM converts attention→conversations 0.76, fails cold from unseen 0.64, and erodes conversations back to attention 0.58 when repeated without reach. Role shaping is slow under JD (fixed 0.88), builds under honeypot (0.26 fixed→shaped), and converts under upside-down hiring (0.62 fixed→shaped, 0.88 shaped retention).
- **Prior (`D`, factor priors):** D_funnel=(0.75, 0.18, 0.07) and D_role_fit=(0.76, 0.24) start mostly unseen behind a conventional JD with a fixed process-first role orientation.
- **Habit (`E`, action prior):** E=(0.60, 0.27, 0.13) reflects the conventional habit of posting JDs and sifting resumes, with public honeypot second and upside-down DM hiring least habitual.
- **Key tradeoff:** Conventional JD posting is habitual (E 0.60) but keeps the role unseen (0.84) and buried in slop; public honeypot reach converts unseen to attention (0.62), sustains and replenishes attention, and gradually shifts role format toward people-first; upside-down DM hiring converts attention to direct conversations (0.76) and shapes roles (0.62/0.88) but fails cold from unseen (0.64) and erodes back to attention without fresh public presence (0.58). Public posts draw slop alongside attention (A_candidate slop 0.24–0.30 at honeypot) and unseen roles emit vanity attention (0.12–0.16), so funnel stage and role orientation must be inferred together.
- **Horizon:** 16 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_funnel` | Attention funnel stage | 3 | Unseen behind JD / Honeypot attention / Upside-down conversations | Whether the role is unseen behind a conventional job description, drawing attention through a public hiring-manager honeypot, or in direct upside-down conversations with top candidates. |
| 1 | `s_role_fit` | Role design orientation | 2 | Fixed opening/process-first / Shaped around candidate/people-first | Whether the role remains a fixed job spec filled through process or is shaped around a great candidate in a people-first way. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_candidate` | Candidate signal | 3 | AI slop/silence / Top-talent attention / Direct top-candidate DM | Observed candidate response: generic AI slop or silence, top-talent attention on socials, or a direct DM/thread from a top candidate. |
| 1 | `o_role` | Role format signal | 2 | Fixed job spec / Shaped-around-candidate role | Whether the role reads as a fixed process-first job spec or as a role shaped around a person. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Public honeypot manager | `actor` | The hiring manager becomes the public face of the role, acting as a honeypot for top talent on socials, especially X. | Action u1; B_funnel unseen→attention 0.62, attention retention 0.60, and replenishment from conversations 0.48. |
| AI slop funnel | `failure_mode` | Writing JDs, updating careers pages, and sifting resumes yields generic AI-generated applications while top talent ignores the role. | Action u0; B_funnel keeps unseen 0.84 and submerges attention→unseen 0.46; A_candidate emits slop 0.84 from unseen+fixed. |
| Upside-down people-first hiring | `institution` | Meet great people over socials and shape the role around them, prioritizing people over process instead of filling a fixed opening. | Action u2; B_role_fit fixed→shaped 0.62 and shaped retention 0.88; B_funnel attention→conversations 0.76. |
| Direct DM, group chat, and thread | `instrument` | Candidates DM the hiring manager personally or join group chats and threads to discuss how the role could be shaped. | State s_funnel=Upside-down conversations and modality o_candidate=Direct top-candidate DM; A_candidate emits direct DM 0.58/0.76 from conversations and 0.22 from shaped honeypot. |
| Careers-page human showcase | `feedback` | Careers pages highlight the hiring manager’s face, name, and social links plus teammates, making hiring more human. | B_role_fit under u1 shifts fixed to shaped at 0.26 and helps shaped retention 0.78; A_role fixed 0.74 from honeypot+fixed versus shaped 0.86 from honeypot+shaped. |
| Reach replenishment cycle | `feedback` | Repeated DM hiring without replenishing public presence erodes conversations back to attention, so the manager must alternate reach and conversion. | B_funnel u2 from conversations returns to attention 0.58 with only 0.28 staying conversations; u1 from conversations restores attention 0.48 while keeping conversations 0.44. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Publish conventional JD | Write a job description, update the careers page, and sift resumes behind the scenes; cheap and habitual but buried in AI slop. |
| 1 | Become public honeypot | Make the hiring manager the public face of the role, post new-media-native pitches on socials, and highlight manager and teammates on careers pages. |
| 2 | Run upside-down DM hiring | Meet great people over DMs, group chats, and threads and shape the role around them rather than filling a fixed opening. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Katie Shwartz’s prediction that in 2027 hiring managers stop staying behind the scenes and become the public face of their roles, acting as honeypots for top talent and making opportunities impossible to scroll past on socials, especially X. The essay describes compelling new-media-native pitches that invite candidates to DM the hiring manager, best hires made over socials through DMs, group chats, and threads in an upside-down people-over-process approach that meets great people and shapes roles around them, and careers pages highlighting the hiring manager’s face, name, social links, and teammates. It notes companies spend hours on JDs, careers pages, and resume screening only to get AI slop while frontier labs compete for a tiny top slice of engineers and operators. The factored model represents the hiring manager choosing JD publishing, public honeypot, or upside-down DM hiring over funnel stage and role-fit orientation, with candidate-response and role-format modalities; it abstracts away candidate quality, platform algorithms, compensation, and formal HR process.

### Modeling choices

- The decision maker is a hiring manager because the essay’s shift concerns how hiring managers show up publicly and interact with candidates rather than how candidates apply through portals.
- Two state factors separate attention funnel stage (Unseen behind JD, Honeypot attention, Upside-down conversations) from role design orientation (Fixed opening/process-first vs Shaped around candidate/people-first), capturing the essay’s people-over-process claim explicitly.
- Two observation modalities separate candidate signal (AI slop/silence, top-talent attention, direct DM) from role format signal (fixed spec vs shaped role), because a shaped role and a fixed job can both attract attention or slop.
- Three actions—publish conventional JD, become public honeypot, run upside-down DM hiring—mirror the old pipeline, the public-face honeypot, and the people-first conversion step over socials; C_candidate/C_role reward direct DMs plus shaped roles.
- D_funnel=(0.75, 0.18, 0.07) and D_role_fit=(0.76, 0.24) start unseen and process-first; E=(0.60, 0.27, 0.13) tilts toward JDs; horizon 16 covers reach-convert-replenish cycles.

### Parameter rationale

- All entries are authored illustrative priors, not fitted estimates. A_candidate gives unseen+fixed slop 0.84 and honeypot attention 0.62 with slop 0.30, while conversations+shaped yields direct DMs 0.76; A_role separates fixed 0.62–0.86 from shaped 0.66–0.94 across funnel stages.
- B_funnel encodes JD regression/submersion (unseen stay 0.84; attention→unseen 0.46), honeypot reach (unseen→attention 0.62; replenish attention from conversations 0.48), and upside-down conversion (attention→conversations 0.76; cold failure from unseen 0.64; erosion to attention 0.58). B_role_fit encodes slow role shaping under JD (fixed stay 0.88), modest shaping under honeypot (fixed→shaped 0.26), and strong people-first shaping under upside-down hiring (fixed→shaped 0.62; shaped retention 0.88).
- C_candidate=(-2.0, 0.8, 2.5), C_role=(-0.8, 1.0), D_funnel=(0.75, 0.18, 0.07), D_role_fit=(0.76, 0.24), and E=(0.60, 0.27, 0.13) are authored priors for stakes, unseen/process-first start, and JD habit.
- Horizon 16 and gamma 16 are interface conventions; the essay’s top-0.01% phrase is descriptive context, not a calibrated parameter.

### Empirical anchors

- Hiring-manager social posts and qualified-candidate engagement (follows, replies, DMs) compared with conventional job-board postings, measurable from recruiting and social analytics.
- Share of interviews and hires originating from direct DMs, group chats, or threads versus careers-page applications, with quality ratings separating top-talent attention from AI slop.
- Time from first public post or engagement to a direct candidate conversation and role-shaping interview, testing the replenish-convert cycle.
- Careers-page presentation of the hiring manager and teammates versus role-level descriptions, paired with click-through and application quality.

### Rival explanations

- A conventional-recruiting account says structured job descriptions and inbound funnels remain efficient and public posting mainly adds noise; the model treats JDs as disfavored legacy and may understate compliance or sorting value.
- A platform-algorithm account says reach is driven mainly by social distribution and follower count rather than manager behavior; platform mechanics and audience size are abstracted.
- A candidate-quality account says top candidates choose roles based on compensation, mission, and team rather than DMs; the model reduces candidate response to an attention funnel without pay or scope dimensions.

### Policy reading

Contingent policies imply hiring managers should build public honeypot reach while unseen or when attention needs replenishment, then run upside-down DM hiring once top-talent attention is inferred, using JD posting only as legacy fallback. For organizations this supports visible public hiring managers and room to shape roles around candidates. Implications break down if JDs remain the main quality filter, if platform algorithms dominate reach, or if candidates weigh compensation and role substance far more than manager visibility.

### Revision conditions

- If conventional job postings still produce a large share of high-quality hires, revise u0 upward and soften its regression transitions.
- If cold DMs convert candidates effectively without prior public honeypot attention, increase s_funnel unseen→conversations under u2 and weaken the reach-first sequence.
- If public attention decays faster or saturates with repeated posting, adjust u1 replenishment and u2 lapse terms for audience fatigue.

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

- This is an illustrative factored categorical POMDP (2 state factors, 2 observation modalities, 3 actions, 6 joint states and 6 joint observations), not an empirical forecast of hiring outcomes.
- The model compresses socials, DMs, group chats, threads, and careers-page tactics into three actions and does not represent candidate quality beyond an attention funnel or platform distribution algorithms.
- All matrix entries are authored illustrative priors chosen to encode the essay’s mechanisms, slop noise, and replenish-convert cycles; they are not fitted to recruiting or labor-market data.
- Conventional JD publishing (u0) is a disfavored legacy habit; the model does not claim conventional postings never work, and upside-down hiring is not treated as universally available without public reach.
- Seeds 0–4 are checked at horizon 16 and gamma 16; seed-0 traces are one illustrative draw; worked t=0/t=1 values are generated from the committed factorized matrices in evidence.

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
