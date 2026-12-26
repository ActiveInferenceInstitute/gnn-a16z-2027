<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M43 — Research media as access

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
| Code | `M43` |
| Number | 43 |
| GNN model name | Lab-to-Media Distribution Funnel |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | What We Buy, Watch, and Play |
| Title | Research media as access |
| Contributors | Steven Xiao |
| Contributor team | New Media |
| Source heading | Research media as access |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--26) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prescription` |
| Call to builders | no |

## Figure

![Model 43 (M43) — Lab-to-Media Distribution Funnel: six-panel evidence figure](../../manuscript/figures/models/M43.png)

**Model 43 (M43) — Lab-to-Media Distribution Funnel.** Six-panel evidence figure for the Big Idea “Research media as access” (Steven Xiao; What We Buy, Watch, and Play), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M43/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (4 action slices u0–u3; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_access_stage(3: unmediated_research/access_in_progress/distribution_access_realized) × s_lab_trust(2: cold_or_unengaged/warm_trusted_partner); o0–o5 = joint observations over o_demand_signal(3: weak_demand/early_engagement/strong_demand_proof) × o_lab_signal(2: lab_guarded_or_absent/lab_open_to_distribution); u0 = Pitch labs directly; u1 = Extend originals format; u2 = Collaborate with MTS; u3 = Cultivate spinout and talent access. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M43.png) · [vector PDF](../../manuscript/figures/models_pdf/M43.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M43/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M43/simulation.json`. Numbers (M43.1)–(M43.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M43

These equations instantiate the shared family definitions for **M43: Lab-to-Media Distribution Funnel** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_access_stage (Access stage, 3 levels)`; `s_lab_trust (Lab trust, 2 levels)`; `o_demand_signal (Demand signal, 3 levels)`; `o_lab_signal (Lab signal, 2 levels)`; `u_0 = Pitch labs directly`; `u_1 = Extend originals format`; `u_2 = Collaborate with MTS`; `u_3 = Cultivate spinout and talent access`

**M43.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 4 actions are `Pitch labs directly`, `Extend originals format`, `Collaborate with MTS`, and `Cultivate spinout and talent access`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.659057, 0.178255, 0.137986, 0.0126874, 0.011788, 0.000226049)
\qquad \text{(M43.1)}
$$

**M43.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.384, 0.216, 0.1664, 0.0936, 0.0896, 0.0504)
\qquad \text{(M43.2)}
$$

**M43.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.8, -0.5, -0.4, 1.9, 1.4, 3.7)
\qquad \text{(M43.3)}
$$

**M43.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M43.4)}
$$

**M43.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{3} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.28, 0.36, 0.2, 0.16)
\qquad \text{(M43.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “weak_demand × lab_guarded_or_absent” (index 0, C = -2.800); the prior is `D = (0.3840, 0.2160, 0.1664, 0.0936, 0.0896, 0.0504)` and the posterior after that observation is `q0 = (0.6591, 0.1783, 0.1380, 0.0127, 0.0118, 0.0002)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.648. Values are copied from [`evidence/worked_examples/M43.json`](../../evidence/worked_examples/M43.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Pitch labs directly** (selected) | (0.138, 0.173, 0.239, 0.297, 0.071, 0.083) | (0.252, 0.225, 0.134, 0.223, 0.044, 0.124) | +0.072 | +0.334 | +0.406 | 0.280 | 0.9815 | yes (max \|Δ\| = 1.48e-07) |
| u1 — Extend originals format | (0.319, 0.223, 0.166, 0.111, 0.111, 0.070) | (0.361, 0.207, 0.127, 0.144, 0.053, 0.108) | -0.418 | +0.345 | -0.072 | 0.360 | 5.97e-04 | yes (max \|Δ\| = 2.39e-08) |
| u2 — Collaborate with MTS | (0.220, 0.208, 0.211, 0.194, 0.089, 0.078) | (0.306, 0.217, 0.132, 0.181, 0.048, 0.116) | -0.175 | +0.346 | +0.171 | 0.200 | 0.0164 | yes (max \|Δ\| = 6.62e-08) |
| u3 — Cultivate spinout and talent access | (0.235, 0.279, 0.163, 0.186, 0.065, 0.071) | (0.322, 0.234, 0.123, 0.173, 0.043, 0.105) | -0.292 | +0.330 | +0.037 | 0.160 | 0.0015 | yes (max \|Δ\| = 7.02e-08) |

Highest policy probability at t = 0: u0 — Pitch labs directly, `q(π=u0) = 0.9815`, with EU = +0.072, IG = +0.334, and neg-EFE = +0.406 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Pitch labs directly (matches highest-probability action: yes). Max |Δneg-EFE| = 7.02e-08; max |Δq(π)| = 1.48e-07 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Pitch labs directly”) and observation `o0` (“weak_demand × lab_guarded_or_absent”), the predicted next state is `p1 = (0.1376, 0.1728, 0.2386, 0.2972, 0.0711, 0.0826)`, the unnormalized update is `(0.0948, 0.0572, 0.0794, 0.0162, 0.0038, 0.0001)`, and the posterior is `q1 = (0.3769, 0.2276, 0.3157, 0.0643, 0.0149, 0.0006)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3769, 0.2276, 0.3157, 0.0643, 0.0149, 0.0006)`, with maximum absolute error 5.56e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The editor cannot observe s_access_stage (unmediated/in-progress/realized) or s_lab_trust (cold/warm); it must infer both from noisy demand and lab signals where slow packaging looks weak, one spike looks like proof, and guarded labs hide openness.

### Epistemic value

Information gain comes from format trials and lab interactions that reveal engagement and openness: direct pitches and originals pieces produce demand/lab readouts that separate unmediated cold labs from engaged warm ones, while MTS/scouting tests distribution and partnership durability.

### Pragmatic value

C rewards strong demand proof and lab openness. Direct pitching opens unmediated cold labs and builds trust, originals converts in-progress engagement into proof, MTS sustains realized distribution, and scouting access deepens warm lab partnership and spinout/talent/brand benefits.

### Policy reading

The policy implies a stage-matched editorial strategy: direct-pitch cold labs, package in-progress engagement through originals, sustain realized distribution with MTS, and cultivate scouting/talent access once lab trust is warm while planning for format saturation. These implications break down if labs self-distribute, if demand proof does not convert into spinout/talent/brand outcomes, if MTS conflicts with exclusivity, or if competition raises quality barriers.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Pitch labs directly = 9; u1 Extend originals format = 0; u2 Collaborate with MTS = 0; u3 Cultivate spinout and talent access = 3 |
| Distinct actions (of 4, descriptive) | 2 |
| Normalized action entropy | 0.406 |
| Max single-action share | 0.750 |
| Preference gain | +1.240 |
| Mean chosen expected utility (EU) | 1.075 |
| Mean chosen information gain (IG) | 0.391 |
| Mean chosen neg-EFE | 1.466 |
| Policy entropy (normalized mean) | 0.445 |
| Belief entropy, initial → final | 0.539 → 0.698 (reduction -0.160) |
| EFE recomputation max abs error | 3.37e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.750 ≤ 0.8); preference-gain check met (PG +1.240 > 0); EFE-consistency check met (max |Δneg-EFE| 3.37e-07 ≤ 0.01); distinct-actions descriptive = 2/4 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 4) | 2 | 2 |
| Max single-action share (behavioral criterion) | 0.500 (met) | 0.750 (met) |
| Normalized action entropy | 0.631 | 0.406 |
| Preference gain (raw nats) | +0.765 | +1.240 |
| Mean chosen EU (raw nats) | 0.899 | 1.075 |
| Mean chosen IG | 0.158 | 0.391 |

Per-model analysis: [`evidence/active_inference/M43.json`](../../evidence/active_inference/M43.json). Recomputed from `evidence/models/M43/extracted.json`, `evidence/models/M43/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 2–2 (mean 2.000); normalized action entropy 0.406–0.490 (mean 0.422); preference gain +1.190–+3.557 (mean +1.808); max action share 0.583–0.750 (mean 0.717).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 9 / 0 / 0 / 3 | 2 | 0.406 | +1.240 | 0.750 | met |
| 1 | 9 / 0 / 0 / 3 | 2 | 0.406 | +1.190 | 0.750 | met |
| 2 | 9 / 0 / 0 / 3 | 2 | 0.406 | +1.432 | 0.750 | met |
| 3 | 9 / 0 / 0 / 3 | 2 | 0.406 | +1.623 | 0.750 | met |
| 4 | 5 / 0 / 0 / 7 | 2 | 0.490 | +3.557 | 0.583 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Pitch labs directly | u1 — Extend originals format | u2 — Collaborate with MTS | u3 — Cultivate spinout and talent access |
| --- | ---: | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 213 (92.2%) | 2 (0.9%) | 0 (0.0%) | 16 (6.9%) |
| Best-IG grid points | 21 | 140 | 10 | 60 |
| Observed seed-0 action counts | 9 | 0 | 0 | 3 |

`n_optimal_actions = 3/4` (normalized simplex action entropy 0.217); grid-optimal actions: u0 (Pitch labs directly), u1 (Extend originals format), u3 (Cultivate spinout and talent access); observed seed-0 actions: u0 (Pitch labs directly), u3 (Cultivate spinout and talent access); unused in seed 0: u1 (Extend originals format), u2 (Collaborate with MTS); grid-optimal actions never observed (unexercised key actions): u1 (Extend originals format); observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

This model uses 2 of 4 actions in its seed-0 rollout; unused actions [1, 2]: [2] are never policy-optimal on the grid and [1] are grid-optimal somewhere but unexercised, while every observed action is grid-optimal somewhere.

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.201 | 0.191 | -0.011 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.789 | 0.596 | -0.193 |
| Preference range `max C - min C` (raw nats) | 3.800 | 6.500 | +2.700 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Recorded criteria were not met under 1 of 7 seed-0 one-factor perturbations:

- `a_mix_uniform_0.2`: lost `max_action_share` (action counts `10 / 0 / 0 / 2`, distinct actions 2, max share 0.833, preference gain +0.567).

The other 6 perturbation(s) preserved the recorded criteria. This is a selected one-factor fragility screen, not a global sensitivity analysis or posterior predictive check; see [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Research media is an access business: demand for science communication is already proven, the prestige bar is low, and a media platform that gives labs a distribution platform can catch spinouts early, build talent relationships, and create brand goodwill.

### Request or prediction

The essay proposes that a media operator could build research media by going directly to labs and giving them a distribution platform for their research, as an extension of originals or as a collaboration with MTS, yielding spinout discovery, talent-scouting relationships, and brand goodwill.

### Source excerpt

> There’s a massive demand for good science communication and research media. PMF is there and YC is already entering the market with its Paper Club series (160k+ views).

Source: [Research media as access](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--26) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Demand for good science communication and research media is already large, with proof points such as YC's Paper Club series (160k+ views) and visible PMF.
2. Research labs have valuable research but lack the science-communication support and distribution platform to reach broad audiences.
3. The bar for prestige research media is low, so a credible format can go directly to labs and give them a distribution platform for their research, as an extension of originals or a collaboration with MTS.
4. That access helps catch spinouts early (for example, Tutor Intelligence out of MIT CSAIL and many spinouts from the Fluid Interfaces group at MIT Media Lab).
5. It also builds relationships early to scout emerging talent from BAIR, SAIL, the Baker Lab, and elsewhere, whether to fund them or place them at a portco, especially if the next big waves are in bio and physical AI; and it builds goodwill that attaches to the a16z brand.

### Bottleneck

Turning proven demand for research media into a repeatable format that gets labs to participate and actually gives their research distribution access, while the prestige media bar remains low and the strategic benefits (spinout discovery, talent scouting, and brand goodwill) require sustained lab access.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** An illustrative research-media editor or platform lead chooses how to give research labs distribution access and cultivate relationships.
- **Preference (`C`, modality log-preferences):** C_demand_signal=(-1.9, 0.5, 2.3) ranks strong_demand_proof over early_engagement over weak_demand; C_lab_signal=(-0.9, 1.4) ranks lab_open_to_distribution over lab_guarded_or_absent.
- **Dynamics (`B`, factor transitions):** B_access_stage (size 3): direct pitch u0 moves unmediated to progress 0.56 and progress to realized 0.42; originals u1 stalls unmediated 0.62 but converts progress to realized 0.50 and saturates realized (holds 0.46); MTS u2 is slow from unmediated 0.48 but builds from progress 0.40 and sustains realized 0.58; cultivate scouting u3 is weak from unmediated 0.58 but supports progress 0.30 and sustains realized 0.62 with progress drift 0.30. B_lab_trust (size 2): direct pitch and scouting build warm trust strongest (0.48/0.46 from cold, 0.86 from warm), originals weakens cold trust (cold stays 0.68), and all actions preserve warm trust partly.
- **Prior (`D`, factor priors):** D_access_stage=(0.60, 0.26, 0.14) starts mostly unmediated because labs need a platform; D_lab_trust=(0.64, 0.36) starts mostly cold/unengaged, making joint prior concentrate on unmediated cold labs.
- **Habit (`E`, action prior):** E=(0.28, 0.36, 0.20, 0.16) reflects media habits of originals-format packaging and direct pitches, with less habit for MTS collaboration and scouting access.
- **Key tradeoff:** Direct pitching opens cold labs and builds trust, originals packaging converts engagement into proof but stalls without lab access and saturates realized formats, MTS sustains distribution best but starts slowly, and scouting access deepens trust/realized access but is weak from cold unmediated labs.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_access_stage` | Access stage | 3 | unmediated_research / access_in_progress / distribution_access_realized | Lab-to-media funnel stage: research without media distribution, engaged packaging in progress, or realized distribution access reaching an audience. |
| 1 | `s_lab_trust` | Lab trust | 2 | cold_or_unengaged / warm_trusted_partner | Whether the lab relationship is cold/unengaged or a warm trusted partnership that yields exclusive access, spinout scouting, and talent relationships. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_demand_signal` | Demand signal | 3 | weak_demand / early_engagement / strong_demand_proof | Audience demand readout for the lab's research media: weak demand, early engagement, or strong demand proof such as large viewership. |
| 1 | `o_lab_signal` | Lab signal | 2 | lab_guarded_or_absent / lab_open_to_distribution | Observed lab disposition: guarded/absent or open to a media distribution platform. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Lab distribution platform | `instrument` | Research media offers labs a distribution platform for their work, as an extension of originals or through MTS collaboration. | Mapped to s_access_stage levels and actions u0 direct pitch, u1 originals, u2 MTS in B_access_stage. |
| Spinout scouting pipeline | `feedback` | Early lab access can catch spinouts early, such as Tutor Intelligence out of MIT CSAIL or Fluid Interfaces spinouts. | Mapped to s_lab_trust warm_trusted_partner and action u3 cultivate spinout and talent access; reflected in demand/lab preferences rather than separate outcome factor. |
| Talent scouting relationships | `resource` | Relationships built early with labs like BAIR, SAIL, or the Baker Lab help fund or place emerging talent, especially in bio and physical AI. | Mapped to s_lab_trust transitions (warm trust held/raised by direct pitch and u3) and C_lab_signal open preference. |
| Brand goodwill | `institution` | Research media builds goodwill attaching to the a16z brand through helpful, low-prestige-bar distribution to labs. | Represented in C_demand_signal strong-proof preference and s_lab_trust warm partnership; not a separate state factor. |
| Low prestige bar | `threshold` | The bar for prestige research media is low, so modest editorial formats can enter and show early demand traction. | Encoded in A_demand_signal early/strong probabilities even for unmediated states (early 0.12-0.22) and modest B access conversion costs. |
| MTS collaboration channel | `constraint` | MTS collaboration provides audience/distribution leverage but is slower to start from cold unmediated labs and depends on lab openness. | Action u2 in B_access_stage (slow from unmediated, sustains realized 0.58) and B_lab_trust (warmer from cold only 0.40). |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Pitch labs directly | Go directly to research labs offering a distribution platform; relationship-first action strong from unmediated/cold labs and accelerating trust. |
| 1 | Extend originals format | Package research as an extension of the originals format; converts engagement to strong proof once access is in progress but stalls from unmediated cold labs and saturates realized access. |
| 2 | Collaborate with MTS | Use an MTS collaboration for publishing and distribution; best sustains realized distribution but slower from unmediated research. |
| 3 | Cultivate spinout and talent access | Invest in scouting, talent relationships, and brand goodwill with engaged/warm labs; weak from unmediated cold starts but deepens trust and sustains realized access. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

The essay argues there is massive demand for science communication and research media with low prestige bar, and proposes research media as access: go directly to labs and give them a distribution platform as an originals extension or MTS collaboration to catch spinouts early, scout talent from labs such as BAIR, SAIL, or the Baker Lab for funding or portco placement, and build a16z brand goodwill. The factored model separates access stage from lab trust and demand signals from lab openness, adds an explicit scouting/access-cultivation action, and folds spinout, talent, and brand benefits into preferences and trust rather than separate outcome factors.

### Modeling choices

- Decision maker is an illustrative research-media editor or platform lead at an a16z-style media arm, matching the essay's prescription about how a media operator approaches labs.
- Exactly two state factors separate funnel stage (s_access_stage: unmediated_research/access_in_progress/distribution_access_realized) from relationship trust (s_lab_trust: cold_or_unengaged/warm_trusted_partner), giving 6 joint states and distinguishing media progress from lab partnership.
- Two observation modalities separate audience demand (o_demand_signal: weak_demand/early_engagement/strong_demand_proof) from lab openness (o_lab_signal: lab_guarded_or_absent/lab_open_to_distribution), with A conditionals depending on both factors.
- Four actions cover direct pitch, originals extension, MTS collaboration, and scouting/talent access cultivation, directly reflecting the essay's named formats and strategic benefits.
- C rewards strong demand proof and lab openness; D starts unmediated and cold; E favors originals and direct pitching; a 12-step horizon captures editorial cycles but not multi-year lab relationships.

### Parameter rationale

- A_demand_signal and A_lab_signal are authored illustrative priors, never fitted: unmediated/cold emits weak demand 0.84 and guarded lab 0.82; in-progress/warm emits demand 0.54 early/0.12 strong and open lab 0.84; realized/warm emits strong proof 0.80 and open lab 0.94.
- B_access_stage and B_lab_trust are authored illustrative priors: direct pitch converts unmediated to progress 0.56 and builds warm trust 0.48; originals stalls unmediated 0.62 but converts progress to realized 0.50; MTS sustains realized 0.58 but stalls unmediated 0.48; scouting sustains realized 0.62 with progress drift 0.30 and builds warm trust 0.46/0.86.
- C_demand_signal=(-1.9,0.5,2.3) and C_lab_signal=(-0.9,1.4) encode strategic access value and demand stakes; D access/trust priors encode unmediated cold labs; E=(0.28,0.36,0.20,0.16) encodes media-format habits; all illustrative rather than estimated.
- The 12-step horizon is an authored convenience for an editorial packaging cycle and format saturation; it does not model multi-year lab relationships, MTS contracting, or portfolio returns.

### Empirical anchors

- Audience reach, views, completion, and engagement per research-media piece across lab, topic, and format, to calibrate demand readouts and C preferences.
- Lab participation and consent rates, time from pitch to published piece, and share of pieces produced through direct pitch, originals extension, or MTS collaboration.
- Inbound scouting outcomes such as spinout referrals, talent relationships, portfolio placements, and brand mentions attributable to research media.
- Retention of labs across episodes, audience familiarity, and competitive entry into research media, testing low prestige bar and saturation.

### Rival explanations

- Research labs may self-publish effectively or use existing social/video channels, reducing the value of an a16z-style media platform; the model cannot distinguish distribution access from brand halo.
- Research media may function mainly as brand marketing with weak spinout or talent returns, so strong demand does not imply strategic access; the model folds strategic benefits into demand trust preferences.
- The prestige bar may rise as entrants crowd research media, or MTS/originals contracts may constrain lab exclusivity; the model lacks competition, quality, and contractual factors.

### Policy reading

The policy implies a stage-matched editorial strategy: direct-pitch cold labs, package in-progress engagement through originals, sustain realized distribution with MTS, and cultivate scouting/talent access once lab trust is warm while planning for format saturation. These implications break down if labs self-distribute, if demand proof does not convert into spinout/talent/brand outcomes, if MTS conflicts with exclusivity, or if competition raises quality barriers.

### Revision conditions

- If labs show low willingness to participate or self-publish effectively, revise D/A or add a lab-bargaining factor.
- If demand proof fails to correlate with spinout, talent, or brand outcomes, decouple strategic-access observations from audience demand.
- If MTS or originals economics dominate format choice, add format-economics/exclusivity factors.
- If competition raises the prestige bar or research media saturates, add quality/saturation dynamics.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `research_lab_media_signal` | `information` | Upstream observation of research output readiness and willingness of a lab to participate in a media distribution platform. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |
| `audience_demand_signal` | `attention` | Observation of audience demand and engagement for science communication and research media. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `media_distribution_action` | `option` | A three-way editorial decision signal (direct lab pitch, originals-format extension, or MTS collaboration) that downstream media models can treat as an observation. Factored model observation/action port; see gnn_model.hidden_states and custom_elements for mapping. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** If tested, labs reached through direct research media show measurable gains in audience access and research distribution, and audience demand sustains the research-media format.
- **Failure signal:** If tested, research-media pieces fail to attract audiences, labs report no distribution gains, or the format cannot be sustained beyond one-off pieces.
- **Observable metrics:**
  - audience views or reach per research-media piece
  - number of labs given a direct distribution platform
  - share of research-media output produced through direct pitches, originals extension, or MTS collaboration
  - research distribution or communication gains reported by labs
  - spinouts caught early, talent-scouting relationships, and brand goodwill from lab access

## Assumptions and limits

- This is an illustrative factored categorical POMDP with exactly two state factors (joint states 6) and two observation modalities (joint observations 6), not a 3x3x3 model; it is a coarse formalization, not an empirical forecast or test of the thesis.
- Matrix entries are explicit authored illustrative priors chosen to encode the source's qualitative mechanisms and stakes, not fitted or estimated parameters from field data.
- The two-factor structure compresses several real mechanisms into levels and custom_elements; omitted feedback loops, institutions, and strategic actors are documented in custom_elements and scholarship.rival_explanations.
- All reported seed-0 rollout traces, action counts, preference gains, and multi-seed diagnostics come from seeded illustrative simulations of this model, not empirical measurements.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M43/extracted.json`](../../evidence/models/M43/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M43/simulation.json`](../../evidence/models/M43/simulation.json)
- Model evidence summary: [`evidence/models/M43/summary.json`](../../evidence/models/M43/summary.json)
- Active-inference analysis: [`evidence/active_inference/M43.json`](../../evidence/active_inference/M43.json)
- Worked two-step example: [`evidence/worked_examples/M43.json`](../../evidence/worked_examples/M43.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
