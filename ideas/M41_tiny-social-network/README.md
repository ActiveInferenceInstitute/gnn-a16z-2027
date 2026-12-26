<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M41 — The rise of the tiny social network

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
| Code | `M41` |
| Number | 41 |
| GNN model name | Tiny-Network Trust Filter |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | The rise of the tiny social network |
| Contributors | Joshua Lu |
| Contributor team | Speedrun |
| Source heading | The rise of the tiny social network |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--24) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | yes |

## Figure

![Model 41 (M41) — Tiny-Network Trust Filter: six-panel evidence figure](../../manuscript/figures/models/M41.png)

**Model 41 (M41) — Tiny-Network Trust Filter.** Six-panel evidence figure for the Big Idea “The rise of the tiny social network” (Joshua Lu; What We Buy, Watch, and Play), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M41/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (4 action slices u0–u3; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_tie_context(3: stranger_broadcast/ambiguous_acquaintance/trusted_circle) × s_sender_intent(2: algorithmic_or_unknown/personally_accountable); o0–o5 = joint observations over o_signal_value(3: attention_noise/useful_information/decisive_trusted_signal) × o_provenance_clue(2: opaque_polished/identifiable_human_choice); u0 = Expand reach and broadcast; u1 = Scroll the global feed; u2 = Send tiny-circle recommendation; u3 = Build shared-history plan. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M41.png) · [vector PDF](../../manuscript/figures/models_pdf/M41.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M41/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M41/simulation.json`. Numbers (M41.1)–(M41.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M41

These equations instantiate the shared family definitions for **M41: Tiny-Network Trust Filter** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_tie_context (Tie context, 3 levels)`; `s_sender_intent (Sender intent, 2 levels)`; `o_signal_value (Signal value readout, 3 levels)`; `o_provenance_clue (Provenance clue, 2 levels)`; `u_0 = Expand reach and broadcast`; `u_1 = Scroll the global feed`; `u_2 = Send tiny-circle recommendation`; `u_3 = Build shared-history plan`

**M41.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 4 actions are `Expand reach and broadcast`, `Scroll the global feed`, `Send tiny-circle recommendation`, and `Build shared-history plan`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.0345595, 0.0055255, 0.803435, 0.155352, 0.00111283, 1.54559e-05)
\qquad \text{(M41.1)}
$$

**M41.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.0832, 0.0468, 0.5504, 0.3096, 0.0064, 0.0036)
\qquad \text{(M41.2)}
$$

**M41.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-1.8, -1.4, 0.4, 0.8, 2.4, 2.8)
\qquad \text{(M41.3)}
$$

**M41.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M41.4)}
$$

**M41.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{3} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.36, 0.34, 0.2, 0.1)
\qquad \text{(M41.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “attention_noise × opaque_polished” (index 0, C = -1.800); the prior is `D = (0.0832, 0.0468, 0.5504, 0.3096, 0.0064, 0.0036)` and the posterior after that observation is `q0 = (0.0346, 0.0055, 0.8034, 0.1554, 0.0011, 0.0000)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.584. Values are copied from [`evidence/worked_examples/M41.json`](../../evidence/worked_examples/M41.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Expand reach and broadcast | (0.274, 0.099, 0.402, 0.145, 0.059, 0.021) | (0.296, 0.123, 0.333, 0.147, 0.054, 0.046) | -0.196 | +0.290 | +0.093 | 0.360 | 0.0093 | yes (max \|Δ\| = 1.72e-07) |
| u1 — Scroll the global feed | (0.666, 0.161, 0.121, 0.029, 0.018, 0.004) | (0.183, 0.054, 0.516, 0.160, 0.062, 0.026) | +0.151 | +0.168 | +0.319 | 0.340 | 0.3258 | yes (max \|Δ\| = 2.18e-07) |
| **u2 — Send tiny-circle recommendation** (selected) | (0.461, 0.149, 0.222, 0.071, 0.073, 0.024) | (0.217, 0.080, 0.423, 0.163, 0.066, 0.051) | +0.099 | +0.279 | +0.378 | 0.200 | 0.4907 | yes (max \|Δ\| = 1.80e-07) |
| u3 — Build shared-history plan | (0.414, 0.214, 0.206, 0.107, 0.039, 0.020) | (0.208, 0.092, 0.409, 0.188, 0.057, 0.046) | +0.078 | +0.278 | +0.357 | 0.100 | 0.1742 | yes (max \|Δ\| = 6.33e-08) |

Highest policy probability at t = 0: u2 — Send tiny-circle recommendation, `q(π=u2) = 0.4907`, with EU = +0.099, IG = +0.279, and neg-EFE = +0.378 (neg-EFE = EU + IG).
Sampled action at t = 0: u2 — Send tiny-circle recommendation (matches highest-probability action: yes). Max |Δneg-EFE| = 1.72e-07; max |Δq(π)| = 2.18e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u2` (“Send tiny-circle recommendation”) and observation `o0` (“attention_noise × opaque_polished”), the predicted next state is `p1 = (0.4614, 0.1485, 0.2215, 0.0715, 0.0734, 0.0237)`, the unnormalized update is `(0.0714, 0.0065, 0.1205, 0.0134, 0.0048, 0.0000)`, and the posterior is `q1 = (0.3297, 0.0302, 0.5563, 0.0617, 0.0220, 0.0002)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3297, 0.0302, 0.5563, 0.0617, 0.0220, 0.0002)`, with maximum absolute error 9.41e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The person or tiny-network product cannot observe s_tie_context (stranger/acquaintance/trusted) or s_sender_intent (algorithmic/accountable); it must infer both from noisy signal value and provenance clues where polished content fakes usefulness and routine messages blur sender accountability.

### Epistemic value

Information gain comes from moves that separate relationship context and sender accountability: scrolling or broadcasting reveals useful stranger information versus noise, while tiny-circle or shared-history moves reveal whether shared history and accountable sender intent actually exist through decisive signals or failure.

### Pragmatic value

C rewards decisive trusted signals and mildly prefers accountable provenance. Scrolling/broadcasting move noisy acquaintance beliefs toward useful stranger information, while tiny-circle sharing and shared-history plans sustain trusted, accountable context once established.

### Policy reading

The policy implies builders should support sender accountability, tiny-circle sharing, and shared-history plans rather than reach optimization, while using global feed information to escape noisy acquaintance contexts. These implications break down if feed entertainment dominates, if cold tiny-circle actions cannot bootstrap trust, if AI filters replace sender identity, or if homophily rather than trust drives small-network utility.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Expand reach and broadcast = 2; u1 Scroll the global feed = 0; u2 Send tiny-circle recommendation = 7; u3 Build shared-history plan = 3 |
| Distinct actions (of 4, descriptive) | 3 |
| Normalized action entropy | 0.692 |
| Max single-action share | 0.583 |
| Preference gain | +0.284 |
| Mean chosen expected utility (EU) | 0.179 |
| Mean chosen information gain (IG) | 0.263 |
| Mean chosen neg-EFE | 0.442 |
| Policy entropy (normalized mean) | 0.808 |
| Belief entropy, initial → final | 0.345 → 0.455 (reduction -0.110) |
| EFE recomputation max abs error | 2.45e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.284 > 0); EFE-consistency check met (max |Δneg-EFE| 2.45e-07 ≤ 0.01); distinct-actions descriptive = 3/4 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 4) | 1 | 3 |
| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.583 (met) |
| Normalized action entropy | 0.000 | 0.692 |
| Preference gain (raw nats) | +0.708 | +0.284 |
| Mean chosen EU (raw nats) | 0.853 | 0.179 |
| Mean chosen IG | 0.257 | 0.263 |

Per-model analysis: [`evidence/active_inference/M41.json`](../../evidence/active_inference/M41.json). Recomputed from `evidence/models/M41/extracted.json`, `evidence/models/M41/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.520–0.777 (mean 0.664); preference gain +0.284–+1.334 (mean +0.801); max action share 0.417–0.750 (mean 0.583).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 2 / 0 / 7 / 3 | 3 | 0.692 | +0.284 | 0.583 | met |
| 1 | 3 / 0 / 5 / 4 | 3 | 0.777 | +1.301 | 0.417 | met |
| 2 | 4 / 0 / 7 / 1 | 3 | 0.640 | +0.567 | 0.583 | met |
| 3 | 2 / 0 / 7 / 3 | 3 | 0.692 | +1.334 | 0.583 | met |
| 4 | 1 / 0 / 9 / 2 | 3 | 0.520 | +0.517 | 0.750 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Expand reach and broadcast | u1 — Scroll the global feed | u2 — Send tiny-circle recommendation | u3 — Build shared-history plan |
| --- | ---: | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 3 (1.3%) | 1 (0.4%) | 124 (53.7%) | 103 (44.6%) |
| Best-IG grid points | 27 | 4 | 35 | 165 |
| Observed seed-0 action counts | 2 | 0 | 7 | 3 |

`n_optimal_actions = 4/4` (normalized simplex action entropy 0.558); grid-optimal actions: u0 (Expand reach and broadcast), u1 (Scroll the global feed), u2 (Send tiny-circle recommendation), u3 (Build shared-history plan); observed seed-0 actions: u0 (Expand reach and broadcast), u2 (Send tiny-circle recommendation), u3 (Build shared-history plan); unused in seed 0: u1 (Scroll the global feed); grid-optimal actions never observed (unexercised key actions): u1 (Scroll the global feed); observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 3 of 4 actions in its seed-0 rollout; the unused action is policy-optimal on part of the belief simplex but unexercised at seed 0, while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.144 | 0.062 | -0.083 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.705 | 0.430 | -0.274 |
| Preference range `max C - min C` (raw nats) | 4.900 | 4.600 | -0.300 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Recorded criteria were not met under 1 of 7 seed-0 one-factor perturbations:

- `d_mix_uniform_0.3`: lost `preference_gain` (action counts `2 / 0 / 7 / 3`, distinct actions 3, max share 0.583, preference gain -0.012).

The other 6 perturbation(s) preserved the recorded criteria. This is a selected one-factor fragility screen, not a global sensitivity analysis or posterior predictive check; see [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

In 2027 a new wave of social products will be built around the handful of people who matter most, because relationship context and trust make content more valuable as AI-polished content becomes abundant.

### Request or prediction

The contributor predicts a new wave of social products for tiny networks of close friends and invites builders building for the five or fifteen people someone most wants to hear from to get in touch.

### Source excerpt

> As polished content becomes easier to produce, I expect people to place a greater premium on who chose to send them something, and why.

Source: [The rise of the tiny social network](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--24) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Social products have rewarded expanding reach, but sharing is moving toward a barbell between global entertainment feeds and a few close friends who know taste, history, and humor.
2. The same content means something different depending on the sender: a recommendation from a friend who knows your taste can settle plans in a way a stranger's post cannot.
3. As AI makes polished content abundant, people place a greater premium on who chose to send something and why, making trust, shared experience, and personal attention more valuable.
4. Products built around small trusted networks turn messages, inside jokes, and recommendations into decisions and meetups while keeping each person's network deliberately small.

### Bottleneck

Designing social products that capture the relationship context and trust of a deliberately small network and turn it into useful decisions, plans, and shared history, without reverting to reach-maximizing feeds.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** A person or tiny-network social product decides how to broadcast, scroll the global feed, share in a tiny circle, or build shared-history plans.
- **Preference (`C`, modality log-preferences):** C_signal_value=(-1.7, 0.5, 2.5) ranks decisive_trusted_signal over useful_information over attention_noise; C_provenance_clue=(-0.1, 0.3) mildly prefers identifiable_human_choice over opaque_polished.
- **Dynamics (`B`, factor transitions):** B_tie_context (size 3): broadcast u0 holds stranger 0.68 from stranger and keeps acquaintance 0.56 while rupturing trusted to stranger 0.50/acquaintance 0.42; scroll u1 escapes acquaintance strongly to stranger 0.84 (acquaintance 0.14, trusted 0.02) while keeping stranger 0.54; tiny-circle u2 is ignored from strangers (stays 0.86), falls flat from acquaintances (stranger 0.60/acquaintance 0.30/trusted 0.10), and sustains trusted only 0.38; shared-history u3 is weak outside trust but sustains trusted 0.42 with drift acquaintance 0.44. B_sender_intent (size 2): broadcast/scroll mostly keep unknown/algorithmic senders, while tiny-circle and shared-history raise accountable intent from acquaintances/trusted (0.68/0.66 from accountable) but cold from unknown (0.16/0.28).
- **Prior (`D`, factor priors):** D_tie_context=(0.13, 0.86, 0.01) concentrates on the ambiguous acquaintance middle left by years of reach rewards; D_sender_intent=(0.64, 0.36) starts mostly algorithmic/unknown, making joint prior concentrate on noisy acquaintance/opaque content.
- **Habit (`E`, action prior):** E=(0.36, 0.34, 0.20, 0.10) reflects broadcast and global-feed habits, with much lower habit for tiny-circle sharing or building shared-history plans.
- **Key tradeoff:** Global broadcast/scroll supplies useful information and escapes noisy acquaintance context but erodes trusted intimacy and accountability; tiny-circle and shared-history actions sustain trusted context only when relationship history exists and are rejected or ignored from strangers.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_tie_context` | Tie context | 3 | stranger_broadcast / ambiguous_acquaintance / trusted_circle | Relationship context behind content: stranger/broadcast global context, sprawling ambiguous acquaintance middle, or a few close friends who know taste, history, and humor. |
| 1 | `s_sender_intent` | Sender intent | 2 | algorithmic_or_unknown / personally_accountable | Whether content comes from an unknown/algorithmic or impersonal source versus a personally chosen, accountable human sender whose identity supplies context. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_signal_value` | Signal value readout | 3 | attention_noise / useful_information / decisive_trusted_signal | How valuable content is: attention-grabbing noise, useful information such as a stranger recommendation, or a decisive trusted signal that settles plans. |
| 1 | `o_provenance_clue` | Provenance clue | 2 | opaque_polished / identifiable_human_choice | Whether the content looks like opaque polished/algorithmic output or bears clues of identifiable human choice and personal accountability. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Barbell social graph | `state_mechanism` | Social interaction polarizes between global feeds/strangers and a few close friends while the sprawling acquaintance middle becomes less natural for sharing. | Mapped to s_tie_context levels stranger_broadcast, ambiguous_acquaintance, trusted_circle and B_tie_context transitions. |
| AI content abundance | `constraint` | As polished AI content becomes cheap, content alone is discounted and attention noise dominates wide audiences while sender context gains premium. | Encoded in A_signal_value (acquaintance noise 0.68/0.55) and C_signal_value penalizing attention_noise; provenance modality captures sender accountability. |
| Tiny trusted circle | `actor` | A deliberately small network of five to fifteen close friends whose taste, history, and humor make recommendations actionable. | Mapped to trusted_circle level of s_tie_context and well_run/reciprocal high preference in C; acted on by tiny-circle u2 and shared-history u3. |
| Sender identity context | `observation_signal` | Who chose to send something and why supplies context content alone cannot; a friend's recommendation can settle dinner plans unlike a stranger's. | Mapped to s_sender_intent and o_provenance_clue with A_provenance_clue likelihoods; feeds C_provenance_clue preference. |
| Shared-history artifact | `instrument` | Shared spaces, accumulated history, and tools turning inside jokes into plans strengthen trusted-circle bonds when the relationship already exists. | Action u3 in B_tie_context/B_sender_intent consolidates trusted/accountable states with drift; C rewards accountable decisive signals. |
| Attention cooling | `feedback` | Trusted threads cool if neglected; broadcasting or scrolling erodes trusted context and shifts accountability back to opaque algorithmic content. | Encoded in B_tie_context trusted columns under u0/u1 and B_sender_intent accountable columns; trusted sustain under u2/u3 is partial. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Expand reach and broadcast | Share widely for reach; holds stranger/broadcast context and dilutes personal accountability while breaching trusted intimacy. |
| 1 | Scroll the global feed | Consume global feed content; can escape noisy acquaintance context toward useful stranger information but neglects trusted ties. |
| 2 | Send tiny-circle recommendation | Share a recommendation inside the tiny circle; cold and unaccountable from strangers, slowly deepens trust from acquaintances, and sustains trusted context with attention drift. |
| 3 | Build shared-history plan | Create a shared artifact or inside-joke plan among close friends; weak outside trust but sustains accountable trusted-circle context with drift back toward acquaintances. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

The essay predicts social products built around the handful of close people who matter most, a barbell between global entertainment feeds and a few close friends while the sprawling acquaintance middle becomes less natural for sharing. Because the same content means different things depending on who sent it and AI makes polished content abundant, trust, shared experience, and personal attention gain premium, enabling recommendations, shared spaces, and inside-joke plans for five-to-fifteen-person networks. The factored model separates tie context and sender intent and signal value from provenance clues; it collapses tie formation, creator economics, moderation, and multi-user adoption.

### Modeling choices

- Decision maker is a person or tiny-network product acting for them, matching the essay's call to build for the five or fifteen people someone most wants to hear from.
- Exactly two state factors separate tie context (s_tie_context: stranger_broadcast/ambiguous_acquaintance/trusted_circle) from sender accountability (s_sender_intent: algorithmic_or_unknown/personally_accountable), giving 6 joint states capturing the barbell plus sender-context premium.
- Two observation modalities separate content value (o_signal_value: attention_noise/useful_information/decisive_trusted_signal) from provenance clues (o_provenance_clue: opaque_polished/identifiable_human_choice), with A conditionals depending on both factors so trustworthy sender context makes decisive signal more likely.
- Four actions cover broadcast, global-feed scrolling, tiny-circle recommendation, and shared-history plan-building, matching the essay's contrast between reach, global feed, and close-friend products plus its shared-space/inside-joke examples.
- C heavily favors decisive trusted signals and mildly favors accountable provenance; D concentrates on the acquaintance middle with unknown senders; E encodes reach/feed habits; a 12-step horizon allows trust cooling but not long-run network formation.

### Parameter rationale

- A_signal_value and A_provenance_clue are authored illustrative priors, never fitted: stranger/unknown yields useful o1 0.74 and provenance opaque 0.86; acquaintance/unknown is noise-heavy (noise 0.68, opaque 0.80); trusted/accountable emits decisive 0.85 and identifiable clue 0.92.
- B_tie_context and B_sender_intent are authored illustrative priors: scroll escapes acquaintance to stranger 0.84; tiny-circle is ignored from strangers (stays stranger 0.86) and falls flat from acquaintance (stranger 0.60); shared-history sustains trusted only 0.42 with acquaintance drift 0.44; accountability rises only when tiny-circle/shared-history act from accountable or acquaintance contexts.
- C_signal_value=(-1.7,0.5,2.5) and C_provenance_clue=(-0.1,0.3) encode the trust premium and noise cost; D_tie_context=(0.13,0.86,0.01) encodes reach-era acquaintance concentration; D_sender_intent=(0.64,0.36) and E=(0.36,0.34,0.20,0.10) encode algorithmic/feed habits; all illustrative rather than estimated.
- The 12-step horizon is an authored convenience for trust cooling and context switching; it does not model multi-user network growth, creator monetization, or platform algorithms.

### Empirical anchors

- Share of shares, replies, and engagement directed to small close-tie circles versus broad feeds, and retention of products that cap network size.
- Response and acceptance rates by sender relationship and provenance, plus conversion of trusted recommendations, invitations, or inside jokes into plans or meetups.
- Surveys and behavioral logs on whether polished AI content raises the premium on sender identity, shared history, and personal attention.
- Attention drift and cooling times for trusted threads, and how broadcasting/scrolling thin middle-tie interaction relative to tiny-circle sharing.

### Rival explanations

- Users may chiefly want parasocial entertainment or creator content from strangers, making global feeds dominant and tiny networks niche; the model maps entertainment into stranger/broadcast context and cannot distinguish it from noise.
- Algorithmic curation or AI agents may synthesize trust and social proof, reducing the premium on actual close ties; the model assumes sender intent is a real latent factor.
- Homophily, echo chambers, or group identity may explain small-network value rather than relationship context; the model lacks tie formation and network-structure factors.

### Policy reading

The policy implies builders should support sender accountability, tiny-circle sharing, and shared-history plans rather than reach optimization, while using global feed information to escape noisy acquaintance contexts. These implications break down if feed entertainment dominates, if cold tiny-circle actions cannot bootstrap trust, if AI filters replace sender identity, or if homophily rather than trust drives small-network utility.

### Revision conditions

- If field data show tiny-circle products fail to convert sharing into decisions or meetups and users return to feeds, revise B/C and reconsider trusted-state sustainability.
- If audiences value creator/stranger entertainment far above close-tie utility, add an entertainment/parasocial factor or change observation/preference semantics.
- If AI content labeling or curation reduces the trust premium, reduce A separation between acquaintance noise and trusted signal and revise D/E.
- If network-size thresholds or tie formation differ materially from five-to-fifteen framing, add dynamic network-size or relationship-formation factors.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `relationship_context_signal` | `trust` | Observation of whether a sender is a stranger, acquaintance, or close trusted friend with shared taste, history, and humor. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |
| `content_abundance_signal` | `attention` | Observation of the volume of polished AI-generated content competing for attention in feeds. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `sharing_audience_choice` | `attention` | Three-level sharing or filtering choice (broadcast, global feed, tiny circle) that social product models can treat as an observation. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |
| `trusted_circle_signal` | `trust` | Trusted-network membership and relationship context exposed to downstream recommendation and planning models. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Social products built around small close networks attract sustained use, people place greater weight on who sent content, sharing shifts toward tiny circles, and shared recommendations or inside jokes turn into plans and decisions.
- **Failure signal:** Reach-driven global feeds remain dominant, tiny-network products fail to reach millions of users while keeping networks small, and sharing stays concentrated in broad audiences.
- **Observable metrics:**
  - share of shares sent to a small close-friend circle
  - retention and engagement of tiny-network social products
  - share of shared content that leads to a decision or meetup
  - response and acceptance rates for trusted-sender versus stranger content

## Assumptions and limits

- This is an illustrative factored categorical POMDP with exactly two state factors (joint states 6) and two observation modalities (joint observations 6), not a 3x3x3 model; it is a coarse formalization, not an empirical forecast or test of the thesis.
- Matrix entries are explicit authored illustrative priors chosen to encode the source's qualitative mechanisms and stakes, not fitted or estimated parameters from field data.
- The two-factor structure compresses several real mechanisms into levels and custom_elements; omitted feedback loops, institutions, and strategic actors are documented in custom_elements and scholarship.rival_explanations.
- All reported seed-0 rollout traces, action counts, preference gains, and multi-seed diagnostics come from seeded illustrative simulations of this model, not empirical measurements.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M41/extracted.json`](../../evidence/models/M41/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M41/simulation.json`](../../evidence/models/M41/simulation.json)
- Model evidence summary: [`evidence/models/M41/summary.json`](../../evidence/models/M41/summary.json)
- Active-inference analysis: [`evidence/active_inference/M41.json`](../../evidence/active_inference/M41.json)
- Worked two-step example: [`evidence/worked_examples/M41.json`](../../evidence/worked_examples/M41.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
