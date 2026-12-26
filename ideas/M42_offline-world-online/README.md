<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M42 — AI will bring the rest of the offline world online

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
| Code | `M42` |
| Number | 42 |
| GNN model name | Conversational Offline Marketplace |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | AI will bring the rest of the offline world online |
| Contributors | Kenan Saleh |
| Contributor team | Speedrun |
| Source heading | AI will bring the rest of the offline world online |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--25) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction` |
| Call to builders | no |

## Figure

![Model 42 (M42) — Conversational Offline Marketplace: six-panel evidence figure](../../manuscript/figures/models/M42.png)

**Model 42 (M42) — Conversational Offline Marketplace.** Six-panel evidence figure for the Big Idea “AI will bring the rest of the offline world online” (Kenan Saleh; What We Buy, Watch, and Play), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M42/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (4 action slices u0–u3; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_supply_state(3: unlisted_supply/conversational_quote/coordinated_purchase) × s_thread_health(2: stalled_ghosting/responsive_thread); o0–o5 = joint observations over o_transaction_readout(3: unlisted_or_stalled/quote_gathered/purchase_completed) × o_vendor_cue(2: auto_reply_or_silence/prompt_vendor_confirmation); u0 = Require formal onboarding; u1 = Contact existing channels; u2 = Clarify and compare quotes; u3 = Coordinate purchase. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M42.png) · [vector PDF](../../manuscript/figures/models_pdf/M42.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M42/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M42/simulation.json`. Numbers (M42.1)–(M42.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M42

These equations instantiate the shared family definitions for **M42: Conversational Offline Marketplace** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_supply_state (Supply state, 3 levels)`; `s_thread_health (Thread health, 2 levels)`; `o_transaction_readout (Transaction readout, 3 levels)`; `o_vendor_cue (Vendor cue, 2 levels)`; `u_0 = Require formal onboarding`; `u_1 = Contact existing channels`; `u_2 = Clarify and compare quotes`; `u_3 = Coordinate purchase`

**M42.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 4 actions are `Require formal onboarding`, `Contact existing channels`, `Clarify and compare quotes`, and `Coordinate purchase`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.718279, 0.201038, 0.0689508, 0.00396189, 0.00769541, 7.54646e-05)
\qquad \text{(M42.1)}
$$

**M42.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.4588, 0.2812, 0.124, 0.076, 0.0372, 0.0228)
\qquad \text{(M42.2)}
$$

**M42.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.6, -0.4, -0.4, 1.8, 1.3, 3.5)
\qquad \text{(M42.3)}
$$

**M42.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M42.4)}
$$

**M42.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{3} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.34, 0.3, 0.2, 0.16)
\qquad \text{(M42.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “unlisted_or_stalled × auto_reply_or_silence” (index 0, C = -2.600); the prior is `D = (0.4588, 0.2812, 0.1240, 0.0760, 0.0372, 0.0228)` and the posterior after that observation is `q0 = (0.7183, 0.2010, 0.0690, 0.0040, 0.0077, 0.0001)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.965. Values are copied from [`evidence/worked_examples/M42.json`](../../evidence/worked_examples/M42.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Require formal onboarding | (0.544, 0.265, 0.099, 0.046, 0.032, 0.015) | (0.534, 0.158, 0.146, 0.100, 0.030, 0.032) | -1.178 | +0.230 | -0.948 | 0.340 | 7.02e-11 | yes (max \|Δ\| = 9.19e-08) |
| **u1 — Contact existing channels** (selected) | (0.114, 0.192, 0.232, 0.387, 0.029, 0.046) | (0.228, 0.151, 0.179, 0.327, 0.033, 0.082) | +0.193 | +0.327 | +0.519 | 0.300 | 0.9657 | yes (max \|Δ\| = 1.40e-08) |
| u2 — Clarify and compare quotes | (0.179, 0.232, 0.206, 0.263, 0.053, 0.066) | (0.283, 0.155, 0.172, 0.260, 0.039, 0.091) | -0.031 | +0.368 | +0.336 | 0.200 | 0.0343 | yes (max \|Δ\| = 4.71e-08) |
| u3 — Coordinate purchase | (0.301, 0.371, 0.104, 0.126, 0.045, 0.052) | (0.392, 0.176, 0.153, 0.172, 0.036, 0.070) | -0.547 | +0.329 | -0.218 | 0.160 | 3.85e-06 | yes (max \|Δ\| = 3.58e-08) |

Highest policy probability at t = 0: u1 — Contact existing channels, `q(π=u1) = 0.9657`, with EU = +0.193, IG = +0.327, and neg-EFE = +0.519 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Contact existing channels (matches highest-probability action: yes). Max |Δneg-EFE| = 9.19e-08; max |Δq(π)| = 3.08e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Contact existing channels”) and observation `o0` (“unlisted_or_stalled × auto_reply_or_silence”), the predicted next state is `p1 = (0.1142, 0.1916, 0.2320, 0.3870, 0.0287, 0.0465)`, the unnormalized update is `(0.0864, 0.0662, 0.0624, 0.0098, 0.0029, 0.0001)`, and the posterior is `q1 = (0.3794, 0.2909, 0.2739, 0.0428, 0.0126, 0.0003)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3794, 0.2909, 0.2739, 0.0428, 0.0126, 0.0003)`, with maximum absolute error 6.81e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The agent cannot observe s_supply_state (unlisted/quote/coordinated) or s_thread_health (stalled/responsive); it must infer both from noisy transaction readouts and vendor cues where auto-replies impersonate quotes, slow vendors look stalled, and tentative yeses look complete.

### Epistemic value

Information gain comes from contacting and clarifying with vendors: replies and confirmations separate unlisted supply from active quotes and reveal whether a thread is responsive, while onboarding demands or premature coordination mostly produce ambiguous stalls.

### Pragmatic value

C ranks completed purchase over gathered quote over stall and prefers prompt confirmation. Contact existing channels moves unlisted/stalled beliefs toward quote/responsive, clarify prepares quotes, and coordinate converts ready quotes into completion while managing new-request resets.

### Policy reading

The policy implies builders should avoid onboarding barriers and design agents that contact existing channels, clarify and compare quotes, and coordinate purchases while handling ghosting and new-request resets. These implications break down if vendors systematically block agents, if scheduling or disputes dominate effort, if repeat/high-value vendors benefit from formal onboarding, or if fraud and liability favor closed platforms.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 14 steps |
| Action counts (seed 0) | u0 Require formal onboarding = 0; u1 Contact existing channels = 4; u2 Clarify and compare quotes = 6; u3 Coordinate purchase = 4 |
| Distinct actions (of 4, descriptive) | 3 |
| Normalized action entropy | 0.778 |
| Max single-action share | 0.429 |
| Preference gain | +1.800 |
| Mean chosen expected utility (EU) | 0.903 |
| Mean chosen information gain (IG) | 0.404 |
| Mean chosen neg-EFE | 1.307 |
| Policy entropy (normalized mean) | 0.412 |
| Belief entropy, initial → final | 0.449 → 0.380 (reduction +0.069) |
| EFE recomputation max abs error | 2.57e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.429 ≤ 0.8); preference-gain check met (PG +1.800 > 0); EFE-consistency check met (max |Δneg-EFE| 2.57e-07 ≤ 0.01); distinct-actions descriptive = 3/4 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 4) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.857 (not met) | 0.429 (met) |
| Normalized action entropy | 0.373 | 0.778 |
| Preference gain (raw nats) | +1.215 | +1.800 |
| Mean chosen EU (raw nats) | 1.103 | 0.903 |
| Mean chosen IG | 0.230 | 0.404 |

Per-model analysis: [`evidence/active_inference/M42.json`](../../evidence/active_inference/M42.json). Recomputed from `evidence/models/M42/extracted.json`, `evidence/models/M42/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.800); normalized action entropy 0.493–0.778 (mean 0.710); preference gain +1.715–+3.179 (mean +2.112); max action share 0.429–0.571 (mean 0.471).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 4 / 6 / 4 | 3 | 0.778 | +1.800 | 0.429 | met |
| 1 | 0 / 3 / 5 / 6 | 3 | 0.765 | +1.993 | 0.429 | met |
| 2 | 0 / 3 / 4 / 7 | 3 | 0.746 | +1.872 | 0.500 | met |
| 3 | 0 / 3 / 5 / 6 | 3 | 0.765 | +1.715 | 0.429 | met |
| 4 | 0 / 0 / 8 / 6 | 2 | 0.493 | +3.179 | 0.571 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Require formal onboarding | u1 — Contact existing channels | u2 — Clarify and compare quotes | u3 — Coordinate purchase |
| --- | ---: | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 62 (26.8%) | 136 (58.9%) | 33 (14.3%) |
| Best-IG grid points | 1 | 1 | 16 | 213 |
| Observed seed-0 action counts | 0 | 4 | 6 | 4 |

`n_optimal_actions = 3/4` (normalized simplex action entropy 0.680); grid-optimal actions: u1 (Contact existing channels), u2 (Clarify and compare quotes), u3 (Coordinate purchase); observed seed-0 actions: u1 (Contact existing channels), u2 (Clarify and compare quotes), u3 (Coordinate purchase); unused in seed 0: u0 (Require formal onboarding); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 3 of 4 actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.289 | 0.295 | +0.006 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.763 | 0.574 | -0.188 |
| Preference range `max C - min C` (raw nats) | 4.200 | 6.100 | +1.900 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

AI can bring the large part of the economy that never moved online into digital marketplaces by using the communication channels every offline business already has, such as email, SMS, and phone, instead of requiring new software adoption.

### Request or prediction

The contributor predicts that in 2027 AI agents will take customer requests, contact vendors over existing channels, clarify details, compare quotes, and coordinate purchases, opening AI-enabled marketplaces whose supply extends far beyond formally onboarded businesses.

### Source excerpt

> In 2027, AI will use these existing channels to bring the rest of the economy online. An agent will take a request, contact vendors over email, SMS, or phone, clarify the details, compare quotes, and coordinate a purchase.

Source: [AI will bring the rest of the offline world online](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--25) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Prior internet marketplaces made fragmented supply discoverable and comparable only by onboarding sellers, creating listings, and moving transactions onto a new platform, which much of the economy never did.
2. Prices, availability, and transactions for local vendors live in conversations, emails, and text threads, and every business already has a phone number or email address as a universal API.
3. An AI agent takes a customer request, contacts vendors over email, SMS, or phone, clarifies details, compares quotes, and coordinates a purchase while vendors use tools they already use.
4. Customers gain access to goods and services that previously took hours of legwork, creating AI-enabled marketplaces whose supply includes businesses that never formally onboarded.

### Bottleneck

Coordinating messy, multi-channel conversations with offline vendors over email, SMS, or phone, clarifying details and comparing quotes, without requiring those vendors to adopt new software.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** An AI procurement agent acting for a customer decides how to onboard, contact, question, and coordinate offline vendors.
- **Preference (`C`, modality log-preferences):** C_transaction_readout=(-1.7, 0.5, 2.2) ranks purchase_completed over quote_gathered over unlisted_or_stalled; C_vendor_cue=(-0.9, 1.3) prefers prompt_vendor_confirmation over auto_reply_or_silence.
- **Dynamics (`B`, factor transitions):** B_supply_state (size 3): onboarding u0 stalls unlisted 0.84, pushes quotes back to unlisted 0.48 and degrades coordinated 0.36; contact u1 turns unlisted into quote 0.62 and reopens follow-up; clarify u2 moves quote to quote 0.60 with some completion 0.32; coordinate u3 stalls unlisted 0.72, converts quote to purchase 0.54 and resets completed 0.36 with follow-up quote 0.48. B_thread_health (size 2): contact/clarify sustain responsive threads strongly (0.80 responsive), onboarding stalls them (responsive holds only 0.58), and coordinate leaves threads partially quiet (responsive 0.74).
- **Prior (`D`, factor priors):** D_supply_state=(0.74, 0.20, 0.06) reflects an economy mostly unlisted and never onboarded; D_thread_health=(0.62, 0.38) starts mostly stalled/ghosted, making joint prior concentrate on unlisted/stalled supply.
- **Habit (`E`, action prior):** E=(0.34, 0.30, 0.20, 0.16) reflects habits of requiring onboarding and contacting existing channels, with lower habit for systematic quote clarification and final coordination.
- **Key tradeoff:** Using existing channels avoids onboarding barriers and revives unlisted supply, but messy threads ghost and quotes need separate clarification before coordination; coordinating too early stalls and fulfillment cycles into new requests.
- **Horizon:** 14 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_supply_state` | Supply state | 3 | unlisted_supply / conversational_quote / coordinated_purchase | Offline transaction progress: unlisted supply whose prices/availability live in conversations, a conversational quote being clarified, or a coordinated purchase using the vendor's existing tools. |
| 1 | `s_thread_health` | Thread health | 2 | stalled_ghosting / responsive_thread | Whether the email/SMS/phone thread is stalled/ghosted or a responsive conversation with follow-up and vendor replies. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_transaction_readout` | Transaction readout | 3 | unlisted_or_stalled / quote_gathered / purchase_completed | Observed transaction outcome: unlisted or stalled response, quote and availability gathered, or purchase completed with an offline vendor. |
| 1 | `o_vendor_cue` | Vendor cue | 2 | auto_reply_or_silence / prompt_vendor_confirmation | Observed vendor signal: auto-reply/silence or prompt human-vendor confirmation indicating an engaged thread. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Universal messaging API | `instrument` | Every offline business already has email, SMS, or phone; agents can use these existing channels instead of requiring new software. | Mapped to action u1 contact existing channels and its advantage in B_supply_state/B_thread_health from unlisted/stalled states. |
| Offline unlisted supply | `resource` | Much of the economy never onboarded to marketplaces; local vendors are discoverable online but prices and availability live in conversations. | Mapped to unlisted_supply level of s_supply_state and D_supply_state=(0.74,0.20,0.06). |
| Conversational quote thread | `state_mechanism` | Prices, availability, and clarifications arrive across messy email/SMS/phone threads that can stall, ghost, or reopen for follow-up. | Mapped to conversational_quote level and s_thread_health; B transitions and A_transaction_readout/A_vendor_cue conditionals encode messy channel readouts. |
| Multi-vendor quote comparison | `feedback` | Comparing quotes and clarifying details across vendors is a distinct step from first contact and from closing a purchase. | Mapped to action u2 clarify and compare quotes in B_supply_state (prepares quote but lower close rate than u3). |
| Ghosting and follow-up loop | `failure_mode` | Slow or silent vendors look like stalls, tentative yeses look complete, and new requests reopen threads after fulfillment. | Encoded in B_thread_health stalled/responsive transitions, A_vendor_cue confusions, and B_supply_state u3 reset from coordinated to quote 0.48. |
| Vendor existing tool stack | `constraint` | Vendors participate using their existing tools, so demanding new software creates a barrier rather than a smooth transaction. | Encoded in action u0 require formal onboarding, which stalls unlisted supply 0.84 and pushes active quotes back to unlisted 0.48. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Require formal onboarding | Ask vendors to join a platform, create listings, and adopt software; stalls unlisted supply and disrupts live conversations though it may force formal records. |
| 1 | Contact existing channels | Reach vendors over email, SMS, or phone to discover availability and revive stalled threads; effective from unlisted supply and can reopen follow-ups. |
| 2 | Clarify and compare quotes | Follow up on details, compare quotes, and clarify availability; prepares quote readiness but can stall or loop without closing. |
| 3 | Coordinate purchase | Close the transaction with the chosen vendor using their existing tools; converts gathered quote readiness to completion but stalls on unlisted supply and cycles after fulfillment. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

The essay argues that earlier internet marketplaces required onboarding sellers and listings, leaving much of the offline economy unlisted, while prices and availability for local vendors live in email, SMS, and phone conversations that act as a universal API. In 2027 an AI agent should take a request, contact vendors over existing channels, clarify details, compare quotes, and coordinate a purchase while vendors use their existing tools, opening marketplaces beyond formally onboarded supply. The factored model splits supply progress from thread health and transaction outcomes from vendor cues, includes onboarding/contact/clarify/coordinate actions, and omits payments, disputes, scheduling conflicts, regulation, and vendor hostility to agents.

### Modeling choices

- Decision maker is the customer's AI procurement agent, matching the essay's agent that contacts vendors, clarifies details, compares quotes, and coordinates purchase.
- Exactly two state factors separate transaction progress (s_supply_state: unlisted_supply/conversational_quote/coordinated_purchase) from thread responsiveness (s_thread_health: stalled_ghosting/responsive_thread), giving 6 joint states and capturing messy follow-up alongside deal progress.
- Two observation modalities separate deal readout (o_transaction_readout: unlisted_or_stalled/quote_gathered/purchase_completed) from vendor cue (o_vendor_cue: auto_reply_or_silence/prompt_vendor_confirmation), letting auto-replies and slow vendors confuse progress.
- Four actions map the essay's steps and contrast: require formal onboarding, contact existing channels, clarify and compare quotes, and coordinate purchase.
- C rewards completion over quotes over stalls and prompt vendor replies; D starts mostly unlisted and stalled; E encodes onboarding/contact habits; a 14-step horizon allows multi-turn follow-up and new-request resets.

### Parameter rationale

- A_transaction_readout and A_vendor_cue are authored illustrative priors, never fitted: unlisted/stalled reads stalled 0.86 and auto-reply/silence 0.88; quote/responsive reads quote 0.76 and prompt confirmation 0.82; coordinated/responsive emits completed 0.78 and confirmation 0.92.
- B_supply_state and B_thread_health are authored illustrative priors: onboarding u0 stalls unlisted 0.84 and pushes quotes back to unlisted 0.48; contact u1 converts unlisted to quote 0.62; clarify u2 raises quote-to-quote 0.60 but completion only 0.32; coordinate u3 converts quote to purchase 0.54 and cycles completed to quote 0.48; responsive threads hold 0.80 under contact/clarify but only 0.58 under onboarding.
- C_transaction_readout=(-1.7,0.5,2.2) and C_vendor_cue=(-0.9,1.3) encode legwork cost and completion value; D=(0.74,0.20,0.06)/(0.62,0.38) encodes unlisted/stalled prior; E=(0.34,0.30,0.20,0.16) encodes onboarding/contact habits; all illustrative rather than estimated.
- The 14-step horizon is an authored convenience for quote gathering, clarification, coordination, and reset; it does not model distributed vendor response latency or multi-vendor scheduling.

### Empirical anchors

- Time and contact turns from request to first quote and completed booking across email, SMS, and phone, and share of transactions with never-onboarded vendors.
- Vendor response rates, quote completeness, ghosting rates, and follow-up counts over existing channels, testing B_supply_state and B_thread_health transitions.
- Customer legwork hours saved, completion/cancellation/dispute rates, and vendor spam or opt-out complaints under agent contact at scale.
- Comparison of conversational agent procurement with platforms requiring onboarding or booking software.

### Rival explanations

- Offline vendors may adopt vertical SaaS or booking software faster than agents can work email/phone, making onboarding the more reliable path; the model treats onboarding only as a barrier.
- Lead-generation marketplaces or voice-AI call centers may consolidate supply first; the model lacks vendor competition, agent identity, and trust factors.
- Conversational procurement may fail because vendors block or ignore agents, fear liability, or send spam-like replies; the model does not separate human versus agent callers.

### Policy reading

The policy implies builders should avoid onboarding barriers and design agents that contact existing channels, clarify and compare quotes, and coordinate purchases while handling ghosting and new-request resets. These implications break down if vendors systematically block agents, if scheduling or disputes dominate effort, if repeat/high-value vendors benefit from formal onboarding, or if fraud and liability favor closed platforms.

### Revision conditions

- If field pilots show onboarding or vertical booking tools outperform conversational channels for some vendor classes, add vendor-type or transaction-complexity factors.
- If ghosting, follow-up failures, or tentative-yes misunderstandings dominate quote progress, retune B and A confusions.
- If vendors frequently block or ignore agents, add agent-trust/consent factors or separate human versus agent contact channels.
- If payments, disputes, scheduling, or regulation determine completion more than quote gathering, expand observations and actions.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `vendor_channel_signal` | `information` | Observation of vendor responses, prices, and availability arriving over email, SMS, or phone conversations. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |
| `request_details_signal` | `state` | Observation of the customer's request details and the clarifications needed to compare quotes and coordinate a purchase. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `vendor_engagement_choice` | `option` | Three-level engagement decision (require onboarding, contact vendors, coordinate purchase) that marketplace models can treat as an observation. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |
| `offline_quote_signal` | `market` | Gathered quotes and availability from offline vendors exposed to downstream commerce and pricing models. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Customers complete purchases from local offline vendors such as caterers, roofers, and mechanics through an agent over existing channels without vendors adopting new software, saving hours of legwork and expanding marketplace supply beyond onboarded businesses.
- **Failure signal:** Vendors do not respond or transactions still require customer calls, texts, emails, and follow-up, so onboarding remains necessary and AI-enabled marketplaces cannot extend supply beyond listed businesses.
- **Observable metrics:**
  - time from customer request to coordinated purchase
  - share of completed purchases with vendors that never formally onboarded
  - vendor response rate and quote completeness over email, SMS, and phone
  - customer legwork hours saved per transaction

## Assumptions and limits

- This is an illustrative factored categorical POMDP with exactly two state factors (joint states 6) and two observation modalities (joint observations 6), not a 3x3x3 model; it is a coarse formalization, not an empirical forecast or test of the thesis.
- Matrix entries are explicit authored illustrative priors chosen to encode the source's qualitative mechanisms and stakes, not fitted or estimated parameters from field data.
- The two-factor structure compresses several real mechanisms into levels and custom_elements; omitted feedback loops, institutions, and strategic actors are documented in custom_elements and scholarship.rival_explanations.
- All reported seed-0 rollout traces, action counts, preference gains, and multi-seed diagnostics come from seeded illustrative simulations of this model, not empirical measurements.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M42/extracted.json`](../../evidence/models/M42/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M42/simulation.json`](../../evidence/models/M42/simulation.json)
- Model evidence summary: [`evidence/models/M42/summary.json`](../../evidence/models/M42/summary.json)
- Active-inference analysis: [`evidence/active_inference/M42.json`](../../evidence/active_inference/M42.json)
- Worked two-step example: [`evidence/worked_examples/M42.json`](../../evidence/worked_examples/M42.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
