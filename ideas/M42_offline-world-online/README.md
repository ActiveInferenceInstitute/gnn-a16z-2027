<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M42 — AI will bring the rest of the offline world online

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

**Model 42 (M42) — Conversational Offline Marketplace.** Six-panel evidence figure for the Big Idea “AI will bring the rest of the offline world online” (Kenan Saleh; What We Buy, Watch, and Play), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M42/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Offline unlisted supply; s1 = Conversational quote in progress; s2 = Coordinated offline purchase; o0 = Unlisted or stalled response; o1 = Quote and availability gathered; o2 = Purchase completed with offline vendor; u0 = Require formal onboarding; u1 = Contact on existing channels; u2 = Coordinate purchase. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M42.png) · [vector PDF](../../manuscript/figures/models_pdf/M42.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M42/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M42/simulation.json`. Numbers (M42.1)–(M42.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M42

These equations instantiate the shared family definitions for **M42: Conversational Offline Marketplace** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Offline unlisted supply`; `s_1 = Conversational quote in progress`; `s_2 = Coordinated offline purchase`; `o_0 = Unlisted or stalled response`; `o_1 = Quote and availability gathered`; `o_2 = Purchase completed with offline vendor`; `u_0 = Require formal onboarding`; `u_1 = Contact on existing channels`; `u_2 = Coordinate purchase`

**M42.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Require formal onboarding`, `Contact on existing channels`, and `Coordinate purchase`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.906307, 0.0918555, 0.00183711)
\qquad \text{(M42.1)}
$$

**M42.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.74, 0.2, 0.06)
\qquad \text{(M42.2)}
$$

**M42.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2, 0.55, 2.3)
\qquad \text{(M42.3)}
$$

**M42.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M42.4)}
$$

**M42.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.44, 0.34, 0.22)
\qquad \text{(M42.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Unlisted or stalled response” (index 0, C = -2.000); the prior is `D = (0.7400, 0.2000, 0.0600)` and the posterior after that observation is `q0 = (0.9063, 0.0919, 0.0018)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.960. Values are copied from [`evidence/worked_examples/M42.json`](../../evidence/worked_examples/M42.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Require formal onboarding | (0.806, 0.148, 0.046) | (0.690, 0.233, 0.077) | -1.074 | +0.151 | -0.923 | 0.440 | 8.06e-07 | yes (max \|Δ\| = 1.08e-08) |
| **u1 — Contact on existing channels** (selected) | (0.301, 0.585, 0.114) | (0.419, 0.440, 0.141) | -0.272 | +0.242 | -0.030 | 0.340 | 0.9998 | yes (max \|Δ\| = 5.43e-08) |
| u2 — Coordinate purchase | (0.666, 0.231, 0.103) | (0.604, 0.277, 0.119) | -0.782 | +0.246 | -0.535 | 0.220 | 1.98e-04 | yes (max \|Δ\| = 1.33e-07) |

Highest policy probability at t = 0: u1 — Contact on existing channels, `q(π=u1) = 0.9998`, with EU = -0.272, IG = +0.242, and neg-EFE = -0.030 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Contact on existing channels (matches highest-probability action: yes). Max |Δneg-EFE| = 1.33e-07; max |Δq(π)| = 5.43e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Contact on existing channels”) and observation `o0` (“Unlisted or stalled response”), the predicted next state is `p1 = (0.3013, 0.5850, 0.1137)`, the unnormalized update is `(0.2410, 0.1755, 0.0023)`, and the posterior is `q1 = (0.5755, 0.4191, 0.0054)`. PyMDP's committed `simulation.beliefs[1]` is `(0.5755, 0.4191, 0.0054)`, with maximum absolute error 4.92e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The procurement agent cannot directly observe whether a local vendor is still offline-unlisted s0, mid-conversation on a quote s1, or ready for a coordinated purchase s2; responses over email, SMS, and phone are noisy observations o0/o1/o2 because auto-replies or stale web prices can impersonate quotes, slow vendors can look unwilling, and tentative verbal yeses can look like completed purchases.

### Epistemic value

Information gain comes from contacting vendors over existing channels: replies, clarifications, and follow-ups separate unlisted supply from an active quote thread and reveal whether a quote is credible, while premature coordination or onboarding demands mostly produce noisy stalls that reveal little about true availability.

### Pragmatic value

C=(-2.0, 0.55, 2.3) ranks completed offline purchase o2 above gathered quote o1 above stall o0. Contacting on existing channels moves unlisted s0 into conversational quoting s1 (0.60) and closes quotes into s2 (0.44), coordinating converts a gathered quote s1 into completed s2 (0.52), and requiring onboarding keeps vendors stalled.

### Policy reading

Design intent: contact vendors on their existing channels while supply is unlisted or a quote is incomplete, coordinate the purchase once a quote is credible, and return to contacting after a stall or a new customer request; requiring formal onboarding u0 is an incumbent barrier that mostly stalls offline vendors. Observed seed-0 illustrative rollout: observations 00122011210122 and actions [1,1,2,1,1,1,2,1,1,2,1,2,1,1] with counts u0/onboarding=0, u1/contact=10, u2/coordinate=4 (max single-action share 0.714, preference gain 1.407); all seeds 0-4 pass thresholds in the v5 matrices.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 14 steps |
| Action counts (seed 0) | u0 Require formal onboarding = 0; u1 Contact on existing channels = 10; u2 Coordinate purchase = 4 |
| Distinct actions (of 3, descriptive) | 2 |
| Normalized action entropy | 0.545 |
| Max single-action share | 0.714 |
| Preference gain | +1.407 |
| Mean chosen expected utility (EU) | 0.341 |
| Mean chosen information gain (IG) | 0.334 |
| Mean chosen neg-EFE | 0.675 |
| Policy entropy (normalized mean) | 0.419 |
| Belief entropy, initial → final | 0.291 → 0.398 (reduction -0.107) |
| EFE recomputation max abs error | 2.36e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.714 ≤ 0.8); preference-gain check met (PG +1.407 > 0); EFE-consistency check met (max |Δneg-EFE| 2.36e-07 ≤ 0.01); distinct-actions descriptive = 2/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +1.215 | +1.407 |
| Mean chosen EU (raw nats) | 1.103 | 0.341 |
| Mean chosen IG | 0.230 | 0.334 |

Per-model analysis: [`evidence/active_inference/M42.json`](../../evidence/active_inference/M42.json). Recomputed from `evidence/models/M42/extracted.json`, `evidence/models/M42/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.545–0.593 (mean 0.564); preference gain +1.157–+2.385 (mean +1.539); max action share 0.643–0.714 (mean 0.686).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 0 / 10 / 4 | 2 | 0.545 | +1.407 | 0.714 | met |
| 1 | 0 / 10 / 4 | 2 | 0.545 | +1.464 | 0.714 | met |
| 2 | 0 / 10 / 4 | 2 | 0.545 | +1.282 | 0.714 | met |
| 3 | 0 / 9 / 5 | 2 | 0.593 | +1.157 | 0.643 | met |
| 4 | 0 / 9 / 5 | 2 | 0.593 | +2.385 | 0.643 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Require formal onboarding | u1 — Contact on existing channels | u2 — Coordinate purchase |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 0 (0.0%) | 206 (89.2%) | 25 (10.8%) |
| Best-IG grid points | 4 | 6 | 221 |
| Observed seed-0 action counts | 0 | 10 | 4 |

`n_optimal_actions = 2/3` (normalized simplex action entropy 0.312); grid-optimal actions: u1 (Contact on existing channels), u2 (Coordinate purchase); observed seed-0 actions: u1 (Contact on existing channels), u2 (Coordinate purchase); unused in seed 0: u0 (Require formal onboarding); grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses two of the three actions in its seed-0 rollout; the unused action is never policy-optimal on the grid (a documented dominated foil), while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.289 | 0.327 | +0.038 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.763 | 0.544 | -0.218 |
| Preference range `max C - min C` (raw nats) | 4.200 | 4.300 | +0.100 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Recorded criteria were not met under 2 of 7 seed-0 one-factor perturbations:

- `a_mix_uniform_0.2`: lost `distinct_actions`, `max_action_share` (action counts `0 / 14 / 0`, distinct actions 1, max share 1.000, preference gain +1.101).
- `gamma_8`: lost `max_action_share` (action counts `0 / 13 / 1`, distinct actions 2, max share 0.929, preference gain +1.407).

The other 5 perturbation(s) preserved the recorded criteria. This is a selected one-factor fragility screen, not a global sensitivity analysis or posterior predictive check; see [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An AI procurement agent acting for a customer, choosing whether to require formal vendor onboarding, contact vendors on their existing email/SMS/phone channels, or coordinate the purchase using the vendors' existing tools.
- **Preference (`C`):** C=(-2.0, 0.55, 2.3) ranks a purchase completed with an offline vendor (o2) above a quote and availability gathered (o1) and both above an unlisted or stalled response (o0).
- **Dynamics (`B`):** B captures conversational quote-gathering, follow-up, and resets. Requiring formal onboarding (u0) keeps unlisted vendors stalled in s0 (0.84), pushes active conversations back to s0 (0.48, s1 0.42, s2 0.10), and degrades coordinated purchases to s1/s0 (0.48/0.16, s2 0.36). Contacting vendors on existing channels (u1) turns unlisted s0 into conversational quoting s1 (0.60, s0 0.32, s2 0.08), clarifies and closes quotes from s1 (s1 0.44, s2 0.44, s0 0.12), and reopens completed s2 for a new request or follow-up (s1 0.46, s2 0.40, s0 0.14). Coordinating the purchase (u2) stalls from unlisted s0 (0.72 stay s0, s1 0.22, s2 0.06), converts gathered quote s1 into completed s2 (0.52, s1 0.34, s0 0.14), and resets/sustains completion s2 (0.36) while cycling new requests to s1 (0.46) or s0 (0.18).
- **Prior (`D`):** D=(0.74, 0.20, 0.06) places most mass on offline unlisted supply, reflecting the essay's claim that a huge part of the economy never made the transition to online onboarding and listings, while leaving meaningful mass on in-progress quotes and coordinated purchases so transaction progress must be inferred.
- **Key tradeoff:** Meeting offline vendors on the email/SMS/phone channels they already use versus requiring the formal onboarding that stalled the rest of the economy; contacting gathers, clarifies, and closes quotes more effectively while reopening follow-ups, coordinating closes quotes, but premature coordination stalls, completion cycles after fulfillment, and onboarding kills momentum.
- **Horizon:** 14 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Offline unlisted supply | A local vendor is discoverable through a website or contact information, but prices and availability live only in conversations and no quote or listing exists. |
| 1 | Conversational quote in progress | Details, prices, and availability are being clarified and compared across vendor email, SMS, or phone threads; replies can be slow, stale, or ambiguous. |
| 2 | Coordinated offline purchase | A vendor is selected and the purchase or booking is coordinated using tools the vendor already uses, subject to follow-up, rescheduling, and new-request resets. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Unlisted or stalled response | Supply cannot be discovered or compared, or vendors give little response, leaving the transaction stuck in legwork and follow-up; slow vendors can look like stalls. |
| 1 | Quote and availability gathered | A vendor responds over an existing channel with price and availability details that allow comparison, though tentative replies can impersonate a completed purchase. |
| 2 | Purchase completed with offline vendor | The agent coordinates a purchase or booking with a local vendor that never had to adopt new software, though confirmation delays or follow-ups can look like a stall or quote. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Require formal onboarding | Ask the vendor to join a platform, create a listing, and adopt new software before the transaction can proceed; an incumbent barrier that stalls unlisted vendors and disrupts active or completed conversations. |
| 1 | Contact on existing channels | Reach vendors over email, SMS, or phone to clarify details, compare quotes and availability, and follow up; turns unlisted supply into quotes, clarifies and closes quotes, and reopens completed threads for new requests. |
| 2 | Coordinate purchase | Close the transaction and coordinate the purchase with the chosen vendor using the tools they already use; converts a gathered quote into completion but stalls on unlisted supply and resets after fulfillment. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

The essay argues earlier internet marketplaces brought retail, accommodations, and rides online only by onboarding sellers, creating listings, and moving transactions onto new platforms, leaving a huge part of the economy unlisted. For local caterers, roofers, or mechanics, prices and availability live in conversations, emails, and text threads, and phone/email act as a universal API because every business already has one; in 2027 an AI agent should take a customer request, contact vendors over email, SMS, or phone, clarify details, compare quotes, and coordinate a purchase while vendors use their existing tools, opening marketplaces whose supply extends beyond formally onboarded businesses. The model formalizes a procurement agent's choice to require onboarding, contact existing channels, or coordinate purchase under hidden transaction progress; it collapses multi-vendor threads and quote comparison into one quote state and leaves out payments, disputes, regulation, and vendor willingness or hostility toward agents.

### Modeling choices

- Decision maker is the AI procurement agent acting for a customer, matching the essay's agent that takes a request, contacts vendors, clarifies details, compares quotes, and coordinates purchase.
- States s0/s1/s2 track unlisted supply, a conversational quote in progress, and a coordinated purchase, mirroring the essay's progression from website/phone contact to conversation to coordinated transaction; three states are the minimum for progress plus reset.
- Observations o0/o1/o2 are transaction readouts (unlisted/stalled, quote gathered, completed) because channel conversations are messy; A encodes auto-reply quote illusions, slow-vendor stalls, and tentative-yes completion confusion.
- Actions require formal onboarding, contact existing channels, and coordinate purchase directly contrast the essay's onboarding-required legacy marketplaces with the existing-channel universal API and a closing move; B gives each distinct stall, follow-up, or reset behavior.
- C ranks completion over quote over stall to reflect customer legwork and transaction value; D starts mostly unlisted because much of the economy never onboarded, E carries onboarding habit, and a 14-step horizon allows several conversation turns and new-request resets.

### Parameter rationale

- A entries are authored illustrative priors, never fitted or estimated: unlisted s0 reads o0 0.80, quote o1 0.16, completed o2 0.04; quote-in-progress s1 reads o0 0.30, o1 0.62, o2 0.08; coordinated s2 reads o0 0.02, o1 0.26, o2 0.72.
- B mechanisms are authored illustrative priors: onboarding u0 stalls s0 .84, pushes s1 back to s0 .48, and degrades s2 to s1 .48/s0 .16/s2 .36; contacting u1 converts s0 to quote s1 .60 (s0 .32), closes s1 to s2 .44 (s1 .44, s0 .12), and reopens s2 to s1 .46/s2 .40/s0 .14; coordinating u2 stalls s0 .72, closes s1 to s2 .52 (s1 .34, s0 .14), and cycles s2 to s1 .46/s0 .18/s2 .36.
- C=(-2.0, 0.55, 2.3) magnitudes encode the cost of stalled legwork and the value of completing a local purchase relative to merely gathering a quote; D=(0.74, 0.20, 0.06) encodes the unlisted-supply prior; E=(0.44, 0.34, 0.22) encodes the onboarding habit of earlier marketplaces; all are illustrative rather than estimated.
- The 14-step horizon is an authored convenience for multi-turn follow-up, quote comparison, and new-request resets; it does not model real vendor response latency distributions or multi-vendor scheduling.

### Empirical anchors

- Time and contact turns from customer request to first quote and to completed booking across email, SMS, and phone, and share of transactions with vendors that never formally onboarded.
- Vendor response rates, quote completeness, ghosting rates, and follow-up counts over existing channels, testing B u1 conversion and u2 completion/reset behavior.
- Customer legwork hours saved, completion/cancellation/dispute rates, and vendor spam or opt-out complaints when agents contact businesses at scale.
- Comparison of agent-mediated conversational procurement with platforms that require formal vendor onboarding or booking software, to test whether onboarding remains a barrier.

### Rival explanations

- Offline vendors may adopt vertical SaaS or booking software faster than agents can work through email/phone, making onboarding the more reliable path; the model treats onboarding only as a barrier.
- Lead-generation marketplaces or voice-AI call centers may consolidate supply before open agent interoperability; the model lacks vendor competition, agent identity, and trust states.
- Conversational procurement may fail because vendors block or ignore agents, fear liability, or send spam-like replies; the model does not separate human from agent callers or model vendor consent.

### Policy reading

The policy implies that builders should avoid requiring formal onboarding and instead design agents that contact vendors on existing channels, clarify and compare quotes, and coordinate purchases while handling stalls and follow-up resets. For customers and marketplaces this suggests conversational procurement as an overlay on the offline economy rather than a new listing platform. These implications break down if vendors systematically block agents, if effort is dominated by scheduling or disputes rather than quote gathering, if repeat/high-value vendors benefit from formal onboarding, or if fraud and liability make closed platforms preferable.

### Revision conditions

- If field pilots show formal onboarding or vertical booking tools outperform conversational channels for some vendor classes, add a vendor-type or transaction-complexity state and revise A/B.
- If ghosting, follow-up failures, or tentative-yes misunderstandings dominate quote progress, retune B u1/u2 and A confusion rates.
- If vendors frequently block, ignore, or complain about agents, add explicit agent-trust/consent states or separate human versus agent contact channels.
- If payments, disputes, scheduling conflicts, or regulation determine completion more than quote gathering, expand the observation/action space beyond the three transaction readouts.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `vendor_channel_signal` | `information` | Observation of vendor responses, prices, and availability arriving over email, SMS, or phone conversations. |
| `request_details_signal` | `state` | Observation of the customer's request details and the clarifications needed to compare quotes and coordinate a purchase. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `vendor_engagement_choice` | `option` | Three-level engagement decision (require onboarding, contact vendors, coordinate purchase) that marketplace models can treat as an observation. |
| `offline_quote_signal` | `market` | Gathered quotes and availability from offline vendors exposed to downstream commerce and pricing models. |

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

- This is a coarse 3x3x3 categorical POMDP formalizing the decision structure of the essay; it is not an empirical forecast or a test of whether AI brings the offline economy online in 2027.
- The model collapses email, SMS, and phone conversations and vendor behavior into three hidden states and three actions, abstracting away multiple parallel vendor threads and quote comparison details.
- It abstracts away payments, trust, scheduling conflicts, disputes, regulation, and vendors' willingness to respond to agents; requiring formal onboarding u0 is an illustrative incumbent barrier in this model.
- Matrix entries are explicit illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to local-commerce data.
- The v5.0.0 refinement strengthens existing-channel conversion and quote closing while making post-purchase completion cycle more strongly into follow-up/new requests, and adds a structured scholarship rationale; all entries remain illustrative.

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
