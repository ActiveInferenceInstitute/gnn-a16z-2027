<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M31 — Build with them, not for them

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
| Code | `M31` |
| Number | 31 |
| GNN model name | Design-Partner Discovery Loop |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | The New Founder Class |
| Title | Build with them, not for them |
| Contributors | Marcus Segal |
| Contributor team | Speedrun |
| Source heading | Build with them, not for them |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--13) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prescription` |
| Call to builders | yes |

## Figure

![Model 31 (M31) — Design-Partner Discovery Loop: six-panel evidence figure](../../manuscript/figures/models/M31.png)

**Model 31 (M31) — Design-Partner Discovery Loop.** Six-panel evidence figure for the Big Idea “Build with them, not for them” (Marcus Segal; The New Founder Class), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M31/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s11 = joint states over s_evidence(3: speculative_build/partner_shaped_learning/validated_pull) × s_alignment_capture(4: friendly_captured/friendly_kept/committed_captured/committed_kept); o0–o5 = joint observations over o_market_signal(3: thin_or_no_signal/partner_engagement/paid_pull_expansion) × o_roadmap_signal(2: roadmap_captured/vision_kept); u0 = Build from whiteboard/product vision; u1 = Co-build with design partner; u2 = Test paid pull. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M31.png) · [vector PDF](../../manuscript/figures/models_pdf/M31.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M31/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M31/simulation.json`. Numbers (M31.1)–(M31.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M31

These equations instantiate the shared family definitions for **M31: Design-Partner Discovery Loop** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_evidence (Evidence position, 3 levels)`; `s_alignment_capture (Partner commitment and roadmap control, 4 levels)`; `o_market_signal (Market signal, 3 levels)`; `o_roadmap_signal (Roadmap signal, 2 levels)`; `u_0 = Build from whiteboard/product vision`; `u_1 = Co-build with design partner`; `u_2 = Test paid pull`

**M31.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 12 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Build from whiteboard/product vision`, `Co-build with design partner`, and `Test paid pull`.

$$
q_{u}(s') = \sum_{s=0}^{11} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{11} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.3198, 0.08035, 0.1707, \ldots, 0.01949, 0.00156) \;[12 entries]
\qquad \text{(M31.1)}
$$

**M31.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{11} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{11} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{11} A[o_t,s']\sum_{s_{t-1}=0}^{11} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.1798, 0.2418, 0.0806, \ldots, 0.0182, 0.0266) \;[12 entries]
\qquad \text{(M31.2)}
$$

**M31.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-3.4, -2, -0.2, 1.2, 1.6, 3)
\qquad \text{(M31.3)}
$$

**M31.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{11}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M31.4)}
$$

**M31.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.46, 0.34, 0.2)
\qquad \text{(M31.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o2` — “partner_engagement × roadmap_captured” (index 2, C = -0.200); the prior is `D = (0.1798, 0.2418, 0.0806, 0.1178, 0.0696, 0.0936, 0.0312, 0.0456, 0.0406, 0.0546, 0.0182, 0.0266)` and the posterior after that observation is `q0 = (0.3198, 0.0803, 0.1707, 0.0553, 0.1447, 0.0455, 0.0738, 0.0222, 0.0614, 0.0053, 0.0195, 0.0016)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.104. Values are copied from [`evidence/worked_examples/M31.json`](../../evidence/worked_examples/M31.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| u0 — Build from whiteboard/product vision | (0.103, 0.383, 0.047, 0.162, 0.028, 0.102, 0.012, 0.042, 0.020, 0.067, 0.008, 0.025) | (0.112, 0.268, 0.127, 0.301, 0.044, 0.147) | -0.072 | +0.274 | +0.202 | 0.460 | 2.34e-06 | yes (max \|Δ\| = 4.21e-08) |
| **u1 — Co-build with design partner** (selected) | (0.011, 0.010, 0.030, 0.029, 0.095, 0.089, 0.268, 0.262, 0.028, 0.026, 0.078, 0.076) | (0.062, 0.074, 0.227, 0.327, 0.106, 0.205) | +0.773 | +0.255 | +1.029 | 0.340 | 0.9577 | yes (max \|Δ\| = 1.56e-07) |
| u2 — Test paid pull | (0.064, 0.108, 0.096, 0.171, 0.041, 0.069, 0.060, 0.104, 0.042, 0.073, 0.062, 0.110) | (0.092, 0.147, 0.164, 0.287, 0.082, 0.228) | +0.522 | +0.345 | +0.867 | 0.200 | 0.0423 | yes (max \|Δ\| = 6.57e-08) |

Highest policy probability at t = 0: u1 — Co-build with design partner, `q(π=u1) = 0.9577`, with EU = +0.773, IG = +0.255, and neg-EFE = +1.029 (neg-EFE = EU + IG).
Sampled action at t = 0: u1 — Co-build with design partner (matches highest-probability action: yes). Max |Δneg-EFE| = 1.02e-07; max |Δq(π)| = 1.56e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u1` (“Co-build with design partner”) and observation `o0` (“thin_or_no_signal × roadmap_captured”), the predicted next state is `p1 = (0.0105, 0.0098, 0.0298, 0.0292, 0.0946, 0.0886, 0.2676, 0.2619, 0.0280, 0.0262, 0.0780, 0.0758)`, the unnormalized update is `(0.0041, 0.0010, 0.0065, 0.0018, 0.0162, 0.0022, 0.0177, 0.0029, 0.0036, 0.0001, 0.0054, 0.0001)`, and the posterior is `q1 = (0.0665, 0.0166, 0.1057, 0.0290, 0.2633, 0.0362, 0.2866, 0.0476, 0.0580, 0.0010, 0.0881, 0.0015)`. PyMDP's committed `simulation.beliefs[1]` is `(0.0665, 0.0166, 0.1057, 0.0290, 0.2633, 0.0362, 0.2866, 0.0476, 0.0580, 0.0010, 0.0881, 0.0015)`, with maximum absolute error 3.85e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The founder must infer evidence position s_evidence (speculative build, partner-shaped learning, validated pull) and alignment/capture s_alignment_capture (friendly vs committed partner crossed with partner-captured vs founder-kept roadmap) from o_market_signal and o_roadmap_signal. Friendly uncommitted partners mimic engagement, free pilots mimic paid pull, one-off custom work traps partner-shaped learning, and captured roadmaps can still read as vision-kept.

### Epistemic value

Information gain comes from actions that expose both market evidence and alignment: co-building reveals whether friendly prospects commit and whether the loudest partner captures the roadmap, paid-pull testing reveals whether engagement converts to paid expansion against metrics, and vision-led building reveals whether validated pull survives without partner capture or collapses into guesswork.

### Pragmatic value

C_market_signal = (-2.6, 0.6, 2.4) values paid pull most, partner engagement positively, and penalizes thin/no sign-up; C_roadmap_signal = (-0.8, 0.6) penalizes roadmap capture and rewards founder-kept vision. Co-building moves speculative to partner-shaped (0.78), converts friendly to committed (0.66), but one-off custom work traps partner-shaped learning (0.60) and erodes validated pull (0.60); paid-pull testing converts partner learning (0.70) but stalls from guesses (0.66) and procurement (0.24 stays); vision-led building preserves validated pull (0.76) and founder control.

### Policy reading

Design intent: co-build with a design partner to enter partner-shaped learning, use paid-pull tests against agreed metrics to convert partner learning into validated pull, and keep founder product vision against roadmap capture; whiteboard building before partner evidence is the old failed playbook. In the seed-0 factored rollout the 12-step action counts are u0/u1/u2 = [5, 3, 4] with max single-action share 0.417, preference gain +0.904, action sequence [1,2,0,0,0,1,2,2,0,0,1,2], and joint-observation sequence [2,0,5,4,5,1,3,3,5,5,1,3]. All seeds 0-4 pass the recorded thresholds (max share 0.42-0.58, preference gain +0.521 to +2.354); implications break down if the modeled domain mechanisms or observations are falsified.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Build from whiteboard/product vision = 5; u1 Co-build with design partner = 3; u2 Test paid pull = 4 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.981 |
| Max single-action share | 0.417 |
| Preference gain | +0.904 |
| Mean chosen expected utility (EU) | 1.302 |
| Mean chosen information gain (IG) | 0.273 |
| Mean chosen neg-EFE | 1.575 |
| Policy entropy (normalized mean) | 0.133 |
| Belief entropy, initial → final | 0.810 → 0.625 (reduction +0.185) |
| EFE recomputation max abs error | 1.62e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.417 ≤ 0.8); preference-gain check met (PG +0.904 > 0); EFE-consistency check met (max |Δneg-EFE| 1.62e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.833 (not met) | 0.417 (met) |
| Normalized action entropy | 0.410 | 0.981 |
| Preference gain (raw nats) | +0.847 | +0.904 |
| Mean chosen EU (raw nats) | 0.797 | 1.302 |
| Mean chosen IG | 0.276 | 0.273 |

Per-model analysis: [`evidence/active_inference/M31.json`](../../evidence/active_inference/M31.json). Recomputed from `evidence/models/M31/extracted.json`, `evidence/models/M31/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.873–0.981 (mean 0.940); preference gain +0.521–+2.354 (mean +1.254); max action share 0.417–0.583 (mean 0.483).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 5 / 3 / 4 | 3 | 0.981 | +0.904 | 0.417 | met |
| 1 | 3 / 2 / 7 | 3 | 0.873 | +1.471 | 0.583 | met |
| 2 | 4 / 3 / 5 | 3 | 0.981 | +1.021 | 0.417 | met |
| 3 | 3 / 3 / 6 | 3 | 0.946 | +0.521 | 0.500 | met |
| 4 | 6 / 2 / 4 | 3 | 0.921 | +2.354 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Build from whiteboard/product vision | u1 — Co-build with design partner | u2 — Test paid pull |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 17 (7.4%) | 143 (61.9%) | 71 (30.7%) |
| Best-IG grid points | 94 | 10 | 127 |
| Observed seed-0 action counts | 5 | 3 | 4 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.775); grid-optimal actions: u0 (Build from whiteboard/product vision), u1 (Co-build with design partner), u2 (Test paid pull); observed seed-0 actions: u0 (Build from whiteboard/product vision), u1 (Co-build with design partner), u2 (Test paid pull); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.188 | 0.141 | -0.047 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.710 | 0.735 | +0.024 |
| Preference range `max C - min C` (raw nats) | 4.500 | 6.400 | +1.900 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

AI makes it cheap enough to ship a working prototype in a weekend that founders should sign design partners or pilots first and write code second, letting a real customer shape the product from the first commit. Building alongside committed partners compresses the feedback loop, supplies real workflow evidence, and produces the earliest signs of product-market pull.

### Request or prediction

Segal describes and recommends flipping the old build-first, sell-second playbook: founders sign design partners or paid pilots first, co-build a working prototype with a real customer, treat partner conversations as the cheapest market test, and aim for three to five committed partners with agreed success metrics that unlock paid contracts.

### Source excerpt

> More and more of the founders we see in Speedrun sign design partners or pilots first and write code second. The customer shapes the product from the first commit.

Source: [Build with them, not for them](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--13) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. AI lowers the cost of shipping a working prototype to a weekend, so a founder can co-build with a real prospective customer instead of guessing at an MVP first.
2. Signing design partners or paid pilots first gives the founder real documents, edge cases, workflows, and data that shape the product from the first commit, while the founder stays keeper of the product vision and treats feedback as evidence rather than instructions.
3. Hours-long feedback loops, where a partner flags a bug in the morning and an agent-assisted team ships a fix by dinner, turn partner evidence into improvements faster than a whiteboard can.
4. Design partners and paid pilots double as sales references, making a pre-seed or seed round easier to raise than a thin demo and a deck alone.
5. Pitching a prototype or free pilot to many prospects tests demand cheaply; partners who bring peers, expand usage, or fight to keep the product are the earliest signs of product-market fit.

### Bottleneck

Knowing what to build has become the hard part: the founder must pick three to five committed partners, agree up front on success metrics that unlock a paid contract, stay keeper of the product vision while treating feedback as evidence rather than instructions, and avoid the four design-partner risks—the loudest partner quietly taking over the roadmap, one-off custom work leaving a tool nobody else wants, friendly partners who never sign a contract, and a Fortune 500 partner whose procurement cycle and security review can eat a quarter or two.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** Pre-seed or seed-stage founder choosing how to run the next cycle of the design-partner discovery loop.
- **Preference (`C`, modality log-preferences):** C_market_signal = (-2.6, 0.6, 2.4) over outcomes (thin_or_no_signal, partner_engagement, paid_pull_expansion); C_roadmap_signal = (-0.8, 0.6) over outcomes (roadmap_captured, vision_kept); the composed joint preference sums all modality vectors.
- **Dynamics (`B`, factor transitions):** B_evidence is action-controlled over ['speculative_build', 'partner_shaped_learning', 'validated_pull']: u0 (from speculative_build: speculative_build 0.84, partner_shaped_learning 0.12, validated_pull 0.04, from partner_shaped_learning: speculative_build 0.58, partner_shaped_learning 0.32, validated_pull 0.10, from validated_pull: speculative_build 0.04, partner_shaped_learning 0.20, validated_pull 0.76); u1 (from speculative_build: speculative_build 0.10, partner_shaped_learning 0.78, validated_pull 0.12, from partner_shaped_learning: speculative_build 0.04, partner_shaped_learning 0.60, validated_pull 0.36, from validated_pull: speculative_build 0.06, partner_shaped_learning 0.60, validated_pull 0.34); u2 (from speculative_build: speculative_build 0.66, partner_shaped_learning 0.24, validated_pull 0.10, from partner_shaped_learning: speculative_build 0.06, partner_shaped_learning 0.24, validated_pull 0.70, from validated_pull: speculative_build 0.10, partner_shaped_learning 0.62, validated_pull 0.28). B_alignment_capture is action-controlled over ['friendly_captured', 'friendly_kept', 'committed_captured', 'committed_kept']: u0 (from friendly_captured: friendly_captured 0.21, friendly_kept 0.61, committed_captured 0.05, committed_kept 0.13, from friendly_kept: friendly_captured 0.05, friendly_kept 0.77, committed_captured 0.01, committed_kept 0.17, from committed_captured: friendly_captured 0.12, friendly_kept 0.36, committed_captured 0.14, committed_kept 0.38, from committed_kept: friendly_captured 0.03, friendly_kept 0.45, committed_captured 0.03, committed_kept 0.49); u1 (from friendly_captured: friendly_captured 0.20, friendly_kept 0.14, committed_captured 0.38, committed_kept 0.28, from friendly_kept: friendly_captured 0.08, friendly_kept 0.26, committed_captured 0.16, committed_kept 0.50, from committed_captured: friendly_captured 0.06, friendly_kept 0.04, committed_captured 0.52, committed_kept 0.38, from committed_kept: friendly_captured 0.02, friendly_kept 0.08, committed_captured 0.22, committed_kept 0.68); u2 (from friendly_captured: friendly_captured 0.22, friendly_kept 0.30, committed_captured 0.20, committed_kept 0.28, from friendly_kept: friendly_captured 0.08, friendly_kept 0.44, committed_captured 0.08, committed_kept 0.40, from committed_captured: friendly_captured 0.07, friendly_kept 0.09, committed_captured 0.35, committed_kept 0.49, from committed_kept: friendly_captured 0.03, friendly_kept 0.13, committed_captured 0.13, committed_kept 0.71).
- **Prior (`D`, factor priors):** D_evidence = (0.62, 0.24, 0.14) over ['speculative_build', 'partner_shaped_learning', 'validated_pull']; D_alignment_capture = (0.29, 0.39, 0.13, 0.19) over ['friendly_captured', 'friendly_kept', 'committed_captured', 'committed_kept']; factor priors compose into the joint prior over all joint states.
- **Habit (`E`, action prior):** E = (0.46, 0.34, 0.2) over actions (Build from whiteboard/product vision, Co-build with design partner, Test paid pull).
- **Key tradeoff:** Co-building creates partner-shaped learning (0.78) but one-off custom work can trap the loop (0.60 stay) and loud-partner roadmap capture risks vision; testing paid pull converts partner learning (0.70) but stalls from speculative guesses and procurement; vision-led whiteboard building is the old failed playbook before a partner exists yet preserves validated pull against roadmap capture (0.76 stay).
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_evidence` | Evidence position | 3 | speculative_build / partner_shaped_learning / validated_pull | How much real customer evidence supports the product. |
| 1 | `s_alignment_capture` | Partner commitment and roadmap control | 4 | friendly_captured / friendly_kept / committed_captured / committed_kept | Cross-product of partner commitment (friendly uncommitted vs committed partner) and roadmap control (partner-captured vs founder-kept vision). |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_market_signal` | Market signal | 3 | thin_or_no_signal / partner_engagement / paid_pull_expansion | Observed prospect sign-up, partner engagement, or paid expansion. |
| 1 | `o_roadmap_signal` | Roadmap signal | 2 | roadmap_captured / vision_kept | Observed whether the roadmap is partner-captured or founder-led. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Committed design partner | `actor` | Three to five partners committed to the startup's success who share real documents, edge cases, and workflows in exchange for fast fixes. | s_alignment_capture committed levels and B_alignment_capture transitions; u1 co_build_with_design_partner converts friendly to committed 0.66. |
| Loudest-partner roadmap capture | `failure_mode` | The loudest design partner quietly takes over the founder's roadmap and turns product work into one-off custom requests. | s_alignment_capture captured levels, o_roadmap_signal roadmap_captured, C_roadmap_signal penalty -0.8, and u1 erosion of validated pull (0.60 to partner-shaped). |
| One-off custom-work trap | `failure_mode` | Too much bespoke custom work for one partner leaves a tool nobody else wants and prevents validated pull. | B_evidence u1 from partner_shaped_learning: 0.60 stays partner-shaped, 0.36 validated pull; o_market_signal engagement persists. |
| Friendly non-signing partner | `failure_mode` | Friendly partners give generous feedback and engagement signals but never sign a paid contract. | s_alignment_capture friendly levels, o_market_signal partner_engagement from speculative-friendly states (0.42-0.50), and B_alignment_capture friendly persistence. |
| Fortune 500 procurement delay | `constraint` | Large-enterprise partners bring credibility but a long procurement cycle and security review can eat quarters or delay conversion. | B_evidence u2 from partner_shaped_learning keeps 0.24 in partner-shaped learning instead of converting; u2 from speculative stalls 0.66; horizon 12. |
| Paid-pilot success metrics | `threshold` | Agreed-up-front success metrics unlock a paid contract and separate real pull from friendly feedback. | Action u2 test_paid_pull, o_market_signal paid_pull_expansion, and C_market_signal weight 2.4. |
| Founder product-vision keeper | `action_lever` | The founder stays keeper of the product vision, treats feedback as evidence rather than instructions, and says no to unreasonable demands. | Action u0 build_from_whiteboard/product vision sustaining validated pull 0.76 and vision_kept in o_roadmap_signal. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Build from whiteboard/product vision | Action Build from whiteboard/product vision acts through action slice u0: s_evidence: speculative_build->speculative_build 0.84; partner_shaped_learning->speculative_build 0.58; validated_pull->validated_pull 0.76 \| s_alignment_capture: friendly_captured->friendly_kept 0.61; friendly_kept->friendly_kept 0.77; committed_captured->committed_kept 0.38; committed_kept->committed_kept 0.49. |
| 1 | Co-build with design partner | Action Co-build with design partner acts through action slice u1: s_evidence: speculative_build->partner_shaped_learning 0.78; partner_shaped_learning->partner_shaped_learning 0.60; validated_pull->partner_shaped_learning 0.60 \| s_alignment_capture: friendly_captured->committed_captured 0.38; friendly_kept->committed_kept 0.50; committed_captured->committed_captured 0.52; committed_kept->committed_kept 0.68. |
| 2 | Test paid pull | Action Test paid pull acts through action slice u2: s_evidence: speculative_build->speculative_build 0.66; partner_shaped_learning->validated_pull 0.70; validated_pull->partner_shaped_learning 0.62 \| s_alignment_capture: friendly_captured->friendly_kept 0.30; friendly_kept->friendly_kept 0.44; committed_captured->committed_kept 0.49; committed_kept->committed_kept 0.71. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

This model formalizes the essay's design-partner-first playbook: instead of building an MVP from guesses and selling later, AI-enabled founders ship a working prototype alongside a real prospective customer, sign design partners or paid pilots first, compress feedback loops to hours, use real documents and edge cases to improve the product, treat partner conversations as a cheap market test across many prospects, and aim for three to five committed partners with agreed success metrics. The essay also names four risks: the loudest partner taking over the roadmap, one-off custom work leaving a tool nobody else wants, friendly non-signing partners, and slow Fortune 500 procurement/security review, while stressing keeping product vision. The model abstracts sales, pricing, fundraising, and legal processes into two state factors: a 3-level evidence position and a 4-level cross-product of partner commitment and roadmap control.

### Modeling choices

- The pre-seed or seed founder is the decision maker because the essay addresses founders choosing how to run customer discovery before and after writing code.
- Two state factors structure the model: s_evidence (speculative_build, partner_shaped_learning, validated_pull) tracks evidence position and s_alignment_capture (friendly_captured, friendly_kept, committed_captured, committed_kept) folds partner commitment and roadmap control.
- Two observation modalities separate market signals (thin_or_no_signal, partner_engagement, paid_pull_expansion) from roadmap signals (roadmap_captured, vision_kept), exposing friendly-feedback noise and the risk of mistaking capture for alignment.
- Three actions capture the essay's loop choices: build_from_whiteboard/product vision, co_build_with_design_partner, and test_paid_pull.
- A 12-joint-state, 6-joint-observation factored POMDP captures one-off custom traps, roadmap capture, procurement delay, and the founder's vision-keeper role while staying fast for multi-seed simulation.

### Parameter rationale

- A_market_signal is authored so friendly uncommitted prospects emit engagement-like signals from speculative states (0.34-0.42) and free pilots mimic paid pull (0.08-0.22), partner-shaped committed states read engagement 0.64-0.66, and validated pull with vision kept reads paid 0.66-0.80; A_roadmap_signal lets captured states falsely read vision_kept 0.22-0.42; these are authored illustrative priors, never fitted numbers.
- B_evidence and B_alignment_capture encode the essay's risks and reversals: co-building moves speculative to partner learning (.78), converts friendly to committed (.66) but traps in partner-shaped learning via one-off work (.60 stay) and erodes validated pull (.60 to partner-shaped); paid-pull testing converts partner learning (.70) but stalls from guesses (.66) and procurement (.24 stays); vision-led building fails from guesses (.84 stay) yet sustains validated pull (.76 stay) and preserves founder control.
- C_market_signal = (-2.6, 0.6, 2.4) and C_roadmap_signal = (-0.8, 0.6) prioritize paid pull and vision control while penalizing thin sign-up and roadmap capture; all are illustrative authored stakes.
- D_evidence = (0.62, 0.24, 0.14), D_alignment_capture = (0.2856, 0.3944, 0.1344, 0.1856), and E = (0.46, 0.34, 0.20) start near speculative-friendly with a build-first habit; all are authored illustrative priors.

### Empirical anchors

- Conversion rates from design-partner conversations or free pilots to paid contracts and rollout requests, and time from first partner conversation to working prototype.
- Number of committed design partners signed before writing core code, and days from partner bug report to shipped fix.
- Incidence of one-off custom requests, roadmap capture by a single partner, or partner-driven usage expansion and peer referrals.
- Sales-cycle length and security-review/procurement delay for large enterprise partners versus smaller design partners.

### Rival explanations

- A build-first-and-sell story holds that a compelling demo can create demand without early design partners; the model allows whiteboard build to accidentally convert but cannot represent outbound sales or demos as separate channels.
- A single-loud-partner story holds that any committed partner is sufficient for learning; the model lets one-off custom work trap the loop in partner-shaped learning but cannot represent partner identity or portfolio concentration beyond the hidden state mix.
- A fundraising-and-references story holds that paid pilots matter mainly as fundraising signals; the model treats paid pull as product-market evidence and cannot separate financing effects from product learning.

### Policy reading

Design intent: co-build with a design partner to enter partner-shaped learning, use paid-pull tests against agreed metrics to convert partner learning into validated pull, and keep founder product vision against roadmap capture; whiteboard building before partner evidence is the old failed playbook. In the seed-0 factored rollout the 12-step action counts are u0/u1/u2 = [5, 3, 4] with max single-action share 0.417, preference gain +0.904, action sequence [1,2,0,0,0,1,2,2,0,0,1,2], and joint-observation sequence [2,0,5,4,5,1,3,3,5,5,1,3]. All seeds 0-4 pass the recorded thresholds (max share 0.42-0.58, preference gain +0.521 to +2.354); implications break down if the modeled domain mechanisms or observations are falsified.

### Revision conditions

- Evidence that friendly non-signing partners rarely mimic engagement signals or that free pilots reliably convert would lower the o1/o2-from-s0 confusion entries.
- Data showing co-building with partners rarely produces one-off custom traps or roadmap capture would raise the s1-to-s2 and s2-to-s2 entries for u1.
- Evidence that enterprise procurement delays are short or that large partners accelerate expansion would lower the s1-to-s1 procurement-delay entry for u2.
- Measurement of conversion funnels, pilot-to-paid rates, and time-to-fix across design-partner programs would be needed to calibrate C stakes, prior, and transition probabilities beyond illustrative priors.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `partner_workflow_evidence` | `evidence` | Upstream signals of partner usage, real documents, edge cases, bug reports, and workflow pain that update beliefs about product evidence. |
| `prospect_demand_signal` | `market` | Observable response from prospects such as pilot sign-ups, declines, paid commitments, or rollout requests that this model treats as observations of demand. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `partner_loop_action` | `option` | The chosen loop action (whiteboard build, co-build with a partner, or test paid pull) as a three-level decision signal for downstream product and go-to-market models. |
| `pull_evidence_signal` | `evidence` | Belief-updated indicator of validated pull (paid contract, expansion, peer referrals) that downstream fundraising or hiring models can consume. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, founders running a design-partner-first loop would show faster time to a working prototype, higher conversion from partner or pilot to paid contract, and earlier product-market-fit signals than founders who build first and sell second.
- **Failure signal:** Founders following the loop would spend months on one-off custom work without paid conversion, remain dependent on a single loud partner, or show no better outcomes than build-first teams.
- **Observable metrics:**
  - time from first partner conversation to working prototype
  - number of committed design partners signed before writing core code
  - conversion rate from design partner or free pilot to paid contract
  - days from partner bug report to shipped fix
  - rate of partner-driven usage expansion or peer referrals

## Assumptions and limits

- This is a 12-joint-state, 6-joint-observation illustrative factored categorical POMDP (state factors s_evidence and s_alignment_capture, observation modalities o_market_signal and o_roadmap_signal), not an empirical forecast or test of the 2027 thesis; all matrix entries are authored illustrative priors, not fitted estimates.
- The model compresses a rich real situation into two state factors and two observation modalities; the folded mechanisms (Committed design partner; Loudest-partner roadmap capture; One-off custom-work trap) are represented only through factor levels, transition entries, and custom-element notes.
- Seeds 0-4 all pass the recorded thresholds (max single-action share 0.42-0.58, preference gain +0.521 to +2.354); clearing these diagnostics does not establish real-world validity or a unique policy optimum.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M31/extracted.json`](../../evidence/models/M31/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M31/simulation.json`](../../evidence/models/M31/simulation.json)
- Model evidence summary: [`evidence/models/M31/summary.json`](../../evidence/models/M31/summary.json)
- Active-inference analysis: [`evidence/active_inference/M31.json`](../../evidence/active_inference/M31.json)
- Worked two-step example: [`evidence/worked_examples/M31.json`](../../evidence/worked_examples/M31.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
