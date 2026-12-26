<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M12 — Agents close the gap between people who should know each other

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

**Model 12 (M12) — Mutual-Consent Introduction Agent.** Six-panel evidence figure for the Big Idea “Agents close the gap between people who should know each other” (Erik Torenberg; The Company That Learns), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M12/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_consent(3: unsurfaced/identified/mutual_yes) × s_trust(2: fragile_attention/earned_trust); o0–o5 = joint observations over o_signal(3: no_or_decline/one_sided/mutual_yes_signal) × o_attention(2: cold_or_unread/warm_reply); u0 = Scan overlaps; u1 = Private agent comparison; u2 = Make introduction. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M12.png) · [vector PDF](../../manuscript/figures/models_pdf/M12.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M12/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M12/simulation.json`. Numbers (M12.1)–(M12.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M12

These equations instantiate the shared family definitions for **M12: Mutual-Consent Introduction Agent** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_consent (Consent stage, 3 levels)`; `s_trust (Attention and trust bank, 2 levels)`; `o_signal (Interest signal, 3 levels)`; `o_attention (Attention response, 2 levels)`; `u_0 = Scan overlaps`; `u_1 = Private agent comparison`; `u_2 = Make introduction`

**M12.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Scan overlaps`, `Private agent comparison`, and `Make introduction`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.713735, 0.198206, 0.0683634, 0.00839179, 0.0108801, 0.000423116)
\qquad \text{(M12.1)}
$$

**M12.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.4608, 0.1792, 0.1728, 0.0672, 0.0864, 0.0336)
\qquad \text{(M12.2)}
$$

**M12.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.9, -2, -0.45, 0.45, 2, 2.9)
\qquad \text{(M12.3)}
$$

**M12.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M12.4)}
$$

**M12.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.42, 0.24, 0.34)
\qquad \text{(M12.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “no_or_decline × cold_or_unread” (index 0, C = -2.900); the prior is `D = (0.4608, 0.1792, 0.1728, 0.0672, 0.0864, 0.0336)` and the posterior after that observation is `q0 = (0.7137, 0.1982, 0.0684, 0.0084, 0.0109, 0.0004)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -1.061. Values are copied from [`evidence/worked_examples/M12.json`](../../evidence/worked_examples/M12.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Scan overlaps** (selected) | (0.212, 0.120, 0.371, 0.208, 0.057, 0.031) | (0.244, 0.116, 0.264, 0.229, 0.060, 0.086) | -0.586 | +0.244 | -0.343 | 0.420 | 0.6529 | yes (max \|Δ\| = 3.82e-07) |
| u1 — Private agent comparison | (0.229, 0.289, 0.150, 0.187, 0.066, 0.079) | (0.292, 0.128, 0.216, 0.185, 0.062, 0.116) | -0.655 | +0.308 | -0.347 | 0.240 | 0.3471 | yes (max \|Δ\| = 3.33e-07) |
| u2 — Make introduction | (0.434, 0.332, 0.102, 0.076, 0.033, 0.023) | (0.417, 0.143, 0.218, 0.123, 0.048, 0.051) | -1.294 | +0.192 | -1.102 | 0.340 | 2.78e-06 | yes (max \|Δ\| = 5.89e-08) |

Highest policy probability at t = 0: u0 — Scan overlaps, `q(π=u0) = 0.6529`, with EU = -0.586, IG = +0.244, and neg-EFE = -0.343 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Scan overlaps (matches highest-probability action: yes). Max |Δneg-EFE| = 9.25e-08; max |Δq(π)| = 3.82e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Scan overlaps”) and observation `o0` (“no_or_decline × cold_or_unread”), the predicted next state is `p1 = (0.2120, 0.1196, 0.3715, 0.2085, 0.0572, 0.0313)`, the unnormalized update is `(0.1251, 0.0504, 0.0560, 0.0099, 0.0027, 0.0002)`, and the posterior is `q1 = (0.5120, 0.2064, 0.2292, 0.0406, 0.0112, 0.0006)`. PyMDP's committed `simulation.beliefs[1]` is `(0.5120, 0.2064, 0.2292, 0.0406, 0.0112, 0.0006)`, with maximum absolute error 4.71e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The introduction agent must infer the joint state of s_consent (unsurfaced, identified, mutual_yes) and s_trust (fragile_attention, earned_trust) from o_signal (no_or_decline, one_sided, mutual_yes_signal) and o_attention (cold_or_unread, warm_reply). One-sided signals dominate identified overlap and a mutual yes is rare before confirmation, while cold/unread responses can persist even under mutual consent when attention is fragile.

### Epistemic value

Scanning probes overlap discovery, private agent comparison tests consent and builds trust, and an introduction produces the clearest yes/decline feedback once consent is credible. Exact modality-level information gain is recomputed from the factored matrices in evidence rather than assumed, and premature introduction is withheld mainly for pragmatic trust reasons.

### Pragmatic value

C_signal = (-2.4, 0.05, 2.5) and C_attention = (-0.5, 0.4) reward mutual yes and warm replies while penalizing decline and cold outreach. Scanning is pragmatic from unsurfaced consent, private comparison from identified consent, and introduction from confirmed mutual_yes with earned trust; E = (0.42, 0.24, 0.34) tilts toward scanning and direct intros.

### Policy reading

The intended policy scans broadly for overlaps, compares privately agent-to-agent once an overlap is identified, and makes the introduction only when mutual consent and earned trust are credible, returning to comparison or scanning if signals drift. Premature introductions or endless scanning without consent confirmation are diagnostic failures; exact seed traces and worked values are generated in evidence/worked_examples/M12.json and the manuscript table.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Scan overlaps = 1; u1 Private agent comparison = 7; u2 Make introduction = 4 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.808 |
| Max single-action share | 0.583 |
| Preference gain | +0.932 |
| Mean chosen expected utility (EU) | 0.483 |
| Mean chosen information gain (IG) | 0.331 |
| Mean chosen neg-EFE | 0.814 |
| Policy entropy (normalized mean) | 0.178 |
| Belief entropy, initial → final | 0.467 → 0.837 (reduction -0.369) |
| EFE recomputation max abs error | 2.93e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.583 ≤ 0.8); preference-gain check met (PG +0.932 > 0); EFE-consistency check met (max |Δneg-EFE| 2.93e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +1.361 | +0.932 |
| Mean chosen EU (raw nats) | 1.155 | 0.483 |
| Mean chosen IG | 0.278 | 0.331 |

Per-model analysis: [`evidence/active_inference/M12.json`](../../evidence/active_inference/M12.json). Recomputed from `evidence/models/M12/extracted.json`, `evidence/models/M12/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–3 (mean 2.600); normalized action entropy 0.579–0.836 (mean 0.700); preference gain +0.932–+3.069 (mean +1.864); max action share 0.500–0.750 (mean 0.617).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 1 / 7 / 4 | 3 | 0.808 | +0.932 | 0.583 | met |
| 1 | 0 / 8 / 4 | 2 | 0.579 | +2.082 | 0.667 | met |
| 2 | 1 / 6 / 5 | 3 | 0.836 | +1.769 | 0.500 | met |
| 3 | 1 / 9 / 2 | 3 | 0.657 | +1.469 | 0.750 | met |
| 4 | 0 / 5 / 7 | 2 | 0.618 | +3.069 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Scan overlaps | u1 — Private agent comparison | u2 — Make introduction |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 4 (1.7%) | 214 (92.6%) | 13 (5.6%) |
| Best-IG grid points | 2 | 101 | 128 |
| Observed seed-0 action counts | 1 | 7 | 4 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.276); grid-optimal actions: u0 (Scan overlaps), u1 (Private agent comparison), u2 (Make introduction); observed seed-0 actions: u0 (Scan overlaps), u1 (Private agent comparison), u2 (Make introduction); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.296 | 0.161 | -0.135 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.773 | 0.583 | -0.190 |
| Preference range `max C - min C` (raw nats) | 4.600 | 5.800 | +1.200 |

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

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** A personal introduction agent, for one side of a potential match or the brokering layer coordinating both, deciding how to discover overlaps, compare preferences privately, and make consent-gated introductions.
- **Preference (`C`, modality log-preferences):** C_signal = (-2.4, 0.05, 2.5) prefers mutual_yes_signal over one_sided over no_or_decline, and C_attention = (-0.5, 0.4) prefers warm_reply over cold_or_unread; composed C sums both modality vectors.
- **Dynamics (`B`, factor transitions):** B_consent (3 action slices of 3x3) and B_trust (3 slices of 2x2) encode a consent-gated pipeline. Scanning u[0] moves unsurfaced->identified 0.58 but dilutes mutual_yes (0.42) and slowly earns trust (0.26); private comparison u[1] is noisy from unsurfaced (unsurfaced 0.56) yet strongest identified->mutual_yes (0.62), over-checks mutual_yes (0.58), and builds trust (fragile->earned 0.48, earned->earned 0.84); introduction u[2] damages consent from unsurfaced (0.80 stays) and identified (0.46 decline), risks trust from fragile (earned only 0.34), but lands from mutual_yes (0.78) and reinforces earned trust (0.78).
- **Prior (`D`, factor priors):** D_consent = (0.64, 0.24, 0.12) starts mostly unsurfaced and D_trust = (0.72, 0.28) starts mostly attention-fragile, matching scarce attention and mostly unmet networks.
- **Habit (`E`, action prior):** E = (0.42, 0.24, 0.34) over Scan overlaps, Private agent comparison, and Make introduction favors familiar scanning and direct intros over the novel private comparison step.
- **Key tradeoff:** Scanning finds overlaps and private comparison confirms consent while earning trust, but attention is scarce: introducing before mutual consent or before trust is earned turns outreach into noise and damages trust, while over-scanning or over-comparing dilutes confirmed consent.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_consent` | Consent stage | 3 | unsurfaced / identified / mutual_yes | Whether a potential connection is unsurfaced, identified with consent unconfirmed, or confirmed as mutual yes by both agents. |
| 1 | `s_trust` | Attention and trust bank | 2 | fragile_attention / earned_trust | Whether the relationship with the user and community has fragile scarce attention or earned trust built by good introductions. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_signal` | Interest signal | 3 | no_or_decline / one_sided / mutual_yes_signal | Observed signal of overlap/consent: no overlap or decline, one-sided uncertain interest, or both sides signaling yes. |
| 1 | `o_attention` | Attention response | 2 | cold_or_unread / warm_reply | Observed attention response: cold/unread outreach or a warm reply from the other side. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Mutual-yes gate | `threshold` | An introduction is made only when both agents privately confirm each person would welcome it. | State s_consent=mutual_yes and modality o_signal=mutual_yes_signal; high reward in C_signal (2.5). |
| Standing introduction brief | `instrument` | A persistent agent brief describing what the person works on, cares about, and who they want to reach. | Drives scanning u[0] and loose prior D_consent; encoded through s_consent discovery transitions. |
| Scarce attention budget | `resource` | Limited human attention makes cold or premature outreach costly and favors quiet agent-to-agent filtering. | State factor s_trust=fragile_attention/earned_trust, o_attention cold/warm readout, and C_attention penalties. |
| Agent-to-agent handshake | `action_lever` | Private comparison between the two personal agents before either person is contacted. | Action u[1] Private agent comparison; transitions in B_consent and B_trust. |
| Cold-outreach noise | `failure_mode` | Premature or one-sided introductions arrive like noisy message requests and reduce willingness to engage. | Action u[2] from unsurfaced/identified decreases consent (0.80 stays unsurfaced, 0.46 decline) and risks trust. |
| Invite-only trust ledger | `institution` | Small community norms and incremental yes/no learning that earn trust one good introduction at a time. | s_trust earned_trust dynamics in B_trust and habit E; trust amortizes attention costs in o_attention. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Scan overlaps | Run the standing background scan of work context and networks for people and opportunities worth knowing. |
| 1 | Private agent comparison | Have both agents privately compare what each person wants before either person is contacted. |
| 2 | Make introduction | Bring the intro to both people once both sides would say yes and learn from the outcome. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Erik Torenberg's prediction and prescription that personal agents can close the gap between people who should know each other but do not: meeting today depends on luck such as a dinner, feed, or job listing, while attention is scarce and follows, DMs, and cold outbound are crude and noisy. The better 2027 version runs agent to agent privately comparing what each person wants and extending an introduction only when both sides would say yes, with quiet background products learning from every yes and no and earning trust one good introduction at a time in small invite-only communities. The factored model separates consent from attention/trust and uses noisy interest and attention readouts while abstracting reputation memory, profile privacy, and community governance.

### Modeling choices

- Decision maker is a personal introduction agent or brokering layer deciding whether to scan, compare privately, or introduce, because the essay's unit of action is an agent acting under scarce attention.
- State factors separate s_consent (unsurfaced, identified, mutual_yes) from s_trust (fragile_attention, earned_trust), because a promising overlap can exist while attention remains fragile and trust must be earned incrementally.
- Observation modalities separate o_signal (no_or_decline, one_sided, mutual_yes_signal) from o_attention (cold_or_unread, warm_reply), because consent evidence and attention responses are different noisy signals.
- Three actions (Scan overlaps, Private agent comparison, Make introduction) directly reflect background discovery, private mutual-consent verification, and the consent-gated intro.
- C_signal and C_attention encode decline/trust costs and mutual-yes value; D_consent/D_trust start unsurfaced and fragile; E favors scanning and direct intros; horizon 12 lets discovery, consent, and trust drift interact.
- The two-factor decomposition makes explicit why cold outreach damages trust and why private comparison both resolves consent and earns trust; it remains an illustrative gate model, not a social-network theory.

### Parameter rationale

- A_signal and A_attention are authored illustrative priors, never fitted rates: one-sided signals dominate identified overlap (0.66), mutual_yes_signal is rare before confirmation (0.08/0.20), and cold/unread persists even at mutual_yes with fragile attention (0.40).
- B_consent and B_trust encode side effects: scanning discovers overlaps (0.58) but dilutes confirmed consent (0.42); private comparison resolves identified->mutual_yes (0.62) and builds trust (0.48); premature introduction stays unsurfaced (0.80) or declines from identified (0.46) and risks trust, while confirmed introduction lands (0.78).
- C_signal = (-2.4, 0.05, 2.5) and C_attention = (-0.5, 0.4) are authored stakes reflecting attention scarcity and mutual-consent value, not measured utilities or acceptance rates.
- D_consent = (0.64, 0.24, 0.12), D_trust = (0.72, 0.28), and E = (0.42, 0.24, 0.34) are authored starting and habit priors, not fitted population rates; all numbers are qualitative illustrations.

### Empirical anchors

- Share of proposed introductions accepted by both sides, decline/no-response rates, and trust or spam reports compared with cold outreach.
- Success per person per period, time from standing request to mutually welcomed connection, and conversion of mutual yes to sustained relationship.
- Rate of one-sided interest that fails private comparison, and privacy/consent complaints or opt-outs.
- Whether agent-mediated matches expand beyond existing contacts or remain homophilous, and retention of small invite-only communities.

### Rival explanations

- Better ranking or search over existing social graphs and warm referrals could deliver most value without agent-to-agent private comparison.
- People may trust human-curated introductions more than agent-mediated ones or find agent outreach intrusive regardless of mutual yes.
- Network density and community structure may dominate introduction success; the model omits candidate supply, homophily, and community norms.
- Commercial or status incentives could make agents exaggerate fit or spam requests, requiring reputation and identity mechanisms not modeled.

### Policy reading

For builders of personal-agent matchmaking, the factored model implies investing in quiet background scanning and private agent-to-agent comparison before any human is contacted, and treating premature introductions as costly trust violations rather than cheap experiments. It implies measuring mutual-yes conversion, attention responses, and decline/trust damage separately and designing for incremental trust earning in small communities. These implications break down when one side lacks an informed agent, privacy rules prevent sharing preferences, or matching quality is mostly about network supply and homophily; the model is a consent-gate probe, not a social-network theory.

### Revision conditions

- Empirical acceptance and trust data from agent-mediated introduction trials should replace illustrative A_signal/A_attention confusions and B_trust transitions.
- If simple interest signals predict mutual yes without private comparison, simplify the consent factor and merge u[1] into scanning.
- Evidence of spam, manipulation, or privacy violations should add adversarial and governance factors plus reputation/trust memory beyond earned_trust.
- If introduction value depends on long-horizon relationship outcomes, extend the state space and horizon beyond mutual_yes.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `personal_context_profile` | `information` | Observation of o_signal and o_attention: personal context, interest signals, one-sided or mutual interest evidence, and attention responses from the other side's agent or person. |
| `consent_signal` | `trust` | Observation of private agent-to-agent consent signals indicating whether each side would welcome an introduction. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `introduction_decision` | `option` | Chosen introduction action across Scan overlaps, Private agent comparison, and Make introduction shared with the other person's agent and scheduling tools. |
| `consent_outcome` | `outcome` | Observed interest and attention outcomes recording whether both sides said yes and how the introduction was received. |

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

- This is an illustrative factored categorical POMDP with two state factors (3x2 joint states) and two observation modalities (3x2 joint observations); it is not an empirical forecast, not a 3x3x3 model, and not a test of the thesis.
- Factorized dynamics assume consent stage and trust bank evolve conditionally independently given action; real social reputation, privacy constraints, and community norms couple them.
- Both people are assumed to have agents that know enough context and can speak privately; adoption, data-sharing limits, and profile accuracy are not modeled.
- All A/B/C/D/E values are authored illustrative priors, not measured acceptance or consent rates; recorded evidence covers generated rollouts and worked examples.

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
