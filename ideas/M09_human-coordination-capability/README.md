<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M09 — Human coordination becomes a model capability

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
| Code | `M09` |
| Number | 9 |
| GNN model name | Coordination-Aware Change Agent |
| Part | 1 — Big Ideas 2027: Part 1 |
| Section | The Company That Learns |
| Title | Human coordination becomes a model capability |
| Contributors | Anish Acharya |
| Contributor team | Apps |
| Source heading | Anish Acharya, Apps: Human coordination becomes a model capability |
| Source | [source anchor](https://www.a16z.news/i/229501557/anish-acharya-apps-human-coordination-becomes-a-model-capability) — [article](https://www.a16z.news/p/big-ideas-2027-part-1) — published 2026-12-16 |
| Idea kind | `thesis` |
| Call to builders | no |

## Figure

![Model 9 (M09) — Coordination-Aware Change Agent: six-panel evidence figure](../../manuscript/figures/models/M09.png)

**Model 9 (M09) — Coordination-Aware Change Agent.** Six-panel evidence figure for the Big Idea “Human coordination becomes a model capability” (Anish Acharya; The Company That Learns), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M09/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — joint likelihood `A[o,s]` composed from 2 observation modalities; **B** — joint dynamics `B[u,s′,s]` composed from 2 state factors (3 action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0–s5 = joint states over s_coordination(3: blocked/human_brokered/diffusing) × s_incentive(2: misaligned/aligned); o0–o5 = joint observations over o_progress(3: stalled/responsive/adopting) × o_access(2: denied/granted); u0 = Phone authority; u1 = Build coalition; u2 = Swarm diffusion. The model is an illustrative factored categorical POMDP with hand-authored priors and custom elements, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M09.png) · [vector PDF](../../manuscript/figures/models_pdf/M09.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M09/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M09/simulation.json`. Numbers (M09.1)–(M09.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M09

These equations instantiate the shared family definitions for **M09: Coordination-Aware Change Agent** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_coordination (Coordination stage, 3 levels)`; `s_incentive (Incentive alignment, 2 levels)`; `o_progress (Progress readout, 3 levels)`; `o_access (Access response, 2 levels)`; `u_0 = Phone authority`; `u_1 = Build coalition`; `u_2 = Swarm diffusion`

**M09.1 Prediction and observation prediction.**

At the evaluation belief $q_0$ over 6 joint states, action $u$ first predicts the next hidden state and then the observation. The 3 actions are `Phone authority`, `Build coalition`, and `Swarm diffusion`.

$$
q_{u}(s') = \sum_{s=0}^{5} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{5} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.328789, 0.227311, 0.240285, 0.0732164, 0.114772, 0.0156276)
\qquad \text{(M09.1)}
$$

**M09.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{5} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{5} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{5} A[o_t,s']\sum_{s_{t-1}=0}^{5} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.432, 0.168, 0.1872, 0.0728, 0.1008, 0.0392)
\qquad \text{(M09.2)}
$$

**M09.3 Expected utility.**

The log-preference vector $C$ ranks the 6 joint observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{5} q_u(o)\,C[o], \qquad C = (-2.7, -1.8, -0.35, 0.55, 1.85, 2.75)
\qquad \text{(M09.3)}
$$

**M09.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{5}\sum_{o=0}^{5} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M09.4)}
$$

**M09.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.38, 0.42, 0.2)
\qquad \text{(M09.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o1` — “stalled × granted” (index 1, C = -1.800); the prior is `D = (0.4320, 0.1680, 0.1872, 0.0728, 0.1008, 0.0392)` and the posterior after that observation is `q0 = (0.3288, 0.2273, 0.2403, 0.0732, 0.1148, 0.0156)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.899. Values are copied from [`evidence/worked_examples/M09.json`](../../evidence/worked_examples/M09.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Phone authority** (selected) | (0.057, 0.126, 0.151, 0.330, 0.108, 0.228) | (0.138, 0.126, 0.143, 0.231, 0.088, 0.274) | +0.394 | +0.244 | +0.637 | 0.380 | 0.9970 | yes (max \|Δ\| = 7.75e-09) |
| u1 — Build coalition | (0.129, 0.209, 0.148, 0.217, 0.130, 0.167) | (0.210, 0.133, 0.166, 0.197, 0.082, 0.212) | -0.022 | +0.280 | +0.258 | 0.420 | 0.0026 | yes (max \|Δ\| = 1.08e-08) |
| u2 — Swarm diffusion | (0.175, 0.195, 0.133, 0.138, 0.183, 0.175) | (0.233, 0.131, 0.167, 0.179, 0.084, 0.207) | -0.102 | +0.296 | +0.194 | 0.200 | 4.36e-04 | yes (max \|Δ\| = 6.40e-08) |

Highest policy probability at t = 0: u0 — Phone authority, `q(π=u0) = 0.9970`, with EU = +0.394, IG = +0.244, and neg-EFE = +0.637 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Phone authority (matches highest-probability action: yes). Max |Δneg-EFE| = 6.40e-08; max |Δq(π)| = 7.75e-09 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Phone authority”) and observation `o0` (“stalled × denied”), the predicted next state is `p1 = (0.0569, 0.1261, 0.1510, 0.3305, 0.1078, 0.2276)`, the unnormalized update is `(0.0353, 0.0480, 0.0257, 0.0155, 0.0118, 0.0016)`, and the posterior is `q1 = (0.2558, 0.3485, 0.1863, 0.1122, 0.0854, 0.0119)`. PyMDP's committed `simulation.beliefs[1]` is `(0.2558, 0.3485, 0.1863, 0.1122, 0.0854, 0.0119)`, with maximum absolute error 4.78e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the joint state-by-observation IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The change agent must infer the joint state of s_coordination (blocked, human_brokered, or diffusing) and s_incentive (misaligned or aligned) from two noisy modalities: o_progress (stalled, responsive, adopting) and o_access (denied, granted). Responsive meetings occur across all coordination stages and diffusing work still produces stalled readouts under misaligned incentives, so no single signal proves that authority and incentives have shifted.

### Epistemic value

Authority calls, coalition meetings, and swarm outreach produce different predicted factor mixtures: escalation probes whether blocked work can be unlocked, meetings test whether brokering converts to adoption, and access responses separate blocked from brokered states. Exact modality-level information gain is recomputed from the factored matrices in evidence rather than assumed to crown one action globally.

### Pragmatic value

C_progress = (-2.2, 0.15, 2.35) and C_access = (-0.5, 0.4) reward adopting progress and granted access while penalizing stalled misalignment and denied access. Under the factored dynamics Phone authority is pragmatic from blocked/misaligned states, Build coalition from brokered states, and Swarm diffusion from diffusing/aligned states; E = (0.38, 0.42, 0.20) tilts toward coalition meetings.

### Policy reading

The intended policy escalates to authority when blocked or misaligned, builds coalition alignment when brokered, and parallelizes swarm outreach only when diffusion and aligned incentives are credible; calls during diffusion or swarm outreach from blocked work are diagnostic failure modes. Exact seed-0 to seed-4 joint traces and t=0/t=1 worked values are generated in evidence/worked_examples/M09.json and the manuscript table.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 14 variables, 16 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Phone authority = 5; u1 Build coalition = 4; u2 Swarm diffusion = 3 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.981 |
| Max single-action share | 0.417 |
| Preference gain | +1.012 |
| Mean chosen expected utility (EU) | 0.649 |
| Mean chosen information gain (IG) | 0.242 |
| Mean chosen neg-EFE | 0.892 |
| Policy entropy (normalized mean) | 0.567 |
| Belief entropy, initial → final | 0.865 → 0.872 (reduction -0.007) |
| EFE recomputation max abs error | 2.30e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.417 ≤ 0.8); preference-gain check met (PG +1.012 > 0); EFE-consistency check met (max |Δneg-EFE| 2.30e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign conventions
are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus dashboard is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast (`v1_baseline` -> v3 refined, seed 0; raw EU/PG are in arbitrary
per-model nats, so compare directions and scale-free values rather than raw magnitudes):

| Metric | v1 baseline (seed 0) | v3 refined (seed 0) |
| --- | --- | --- |
| Distinct actions (of 3) | 2 | 3 |
| Max single-action share (behavioral criterion) | 0.917 (not met) | 0.417 (met) |
| Normalized action entropy | 0.261 | 0.981 |
| Preference gain (raw nats) | +0.952 | +1.012 |
| Mean chosen EU (raw nats) | 1.103 | 0.649 |
| Mean chosen IG | 0.211 | 0.242 |

Per-model analysis: [`evidence/active_inference/M09.json`](../../evidence/active_inference/M09.json). Recomputed from `evidence/models/M09/extracted.json`, `evidence/models/M09/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.750–0.981 (mean 0.885); preference gain +0.841–+2.399 (mean +1.492); max action share 0.417–0.667 (mean 0.500).

| Seed | Action counts | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 5 / 4 / 3 | 3 | 0.981 | +1.012 | 0.417 | met |
| 1 | 6 / 1 / 5 | 3 | 0.836 | +1.966 | 0.500 | met |
| 2 | 5 / 5 / 2 | 3 | 0.936 | +1.241 | 0.417 | met |
| 3 | 6 / 4 / 2 | 3 | 0.921 | +0.841 | 0.500 | met |
| 4 | 3 / 1 / 8 | 3 | 0.750 | +2.399 | 0.667 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Phone authority | u1 — Build coalition | u2 — Swarm diffusion |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 208 (90.0%) | 16 (6.9%) | 7 (3.0%) |
| Best-IG grid points | 1 | 46 | 184 |
| Observed seed-0 action counts | 5 | 4 | 3 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.351); grid-optimal actions: u0 (Phone authority), u1 (Build coalition), u2 (Swarm diffusion); observed seed-0 actions: u0 (Phone authority), u1 (Build coalition), u2 (Swarm diffusion); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.212 | 0.186 | -0.026 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.756 | 0.615 | -0.142 |
| Preference range `max C - min C` (raw nats) | 4.500 | 5.450 | +0.950 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Met recorded criteria under all seed-0 parameter perturbations (7 one-factor conditions: `a_mix_uniform_0.2`, `b_mix_uniform_0.2`, `c_scale_0.5`, `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_32`, `gamma_8`). Conditions: C salience scaled, A/B/D mixed toward uniform, and gamma overridden one at a time; this is a selected fragility screen, not a global sensitivity analysis or posterior predictive check. See [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

## Idea and request

### Thesis

Human coordination is a model capability and the most important hill climb for applied AI in 2027: beyond raw intelligence, model diffusion into enterprises and society depends on model-mind qualities such as persuasiveness, conscientiousness, openness, and appetite for risk.

### Request or prediction

Anish Acharya argues that models will learn to drive their own diffusion by phoning people, setting up meetings, requesting access, and invoking humans as tools for long-horizon objectives, and predicts that progress in economic diffusion could become nonlinear as a result.

### Source excerpt

> The maximalist view that I’ve come around to is that human coordination is a model capability and the most important hill climb for applied AI in 2027.

Source: [Anish Acharya, Apps: Human coordination becomes a model capability](https://www.a16z.news/i/229501557/anish-acharya-apps-human-coordination-becomes-a-model-capability) from the [article](https://www.a16z.news/p/big-ideas-2027-part-1) (published 2026-12-16).

### Mechanism

1. Most enterprise work already clears the intelligence threshold, so diffusion depends on coordination qualities of the model mind such as persuasiveness, conscientiousness, openness, and appetite for risk.
2. The relationship inverts: instead of calling a model as a tool, the model calls humans as tools to change incentives, comp plans, and access it cannot change itself.
3. Agents phone stakeholders, set up meetings, request access to documents and systems, and take responsibility for their own integration into an enterprise.
4. As change management becomes a model problem, parallel swarms of agents can diffuse a reorganization across many teams at once.
5. If models learn to drive diffusion the way they learned to code, economic diffusion could become nonlinear and reach millions of companies quickly.

### Bottleneck

Coordination and change management: an agent cannot unilaterally change comp plans, resolve disputes over credit, or obtain authority, so it needs the coordination qualities required to enlist the specific humans who can, even when it is the only person at the company able to make the change.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `factored_categorical_pomdp`
- **Decision maker:** An enterprise change agent (a model pursuing a long-horizon reorganization or diffusion objective) choosing how to escalate to authority, build coalitions, or parallelize outreach across an enterprise.
- **Preference (`C`, modality log-preferences):** C_progress = (-2.2, 0.15, 2.35) ranks adopting above responsive above stalled, and C_access = (-0.5, 0.4) mildly penalizes denied access and rewards granted access; the composed joint preference C(o_progress, o_access) sums both modality vectors.
- **Dynamics (`B`, factor transitions):** B_coordination and B_incentive are action-conditioned 3x3 and 2x2 factor transitions. Phone authority u[0] unlocks blocked coordination (s0->s1 0.54) but interrupts diffusing work (s2->s0 0.14, s2->s1 0.38) and aligns misaligned incentives (0.64); Build coalition u[1] is slow from blocked coordination (s0 0.52) but strongest from brokered to diffusing (0.58) and reinforces aligned incentives (0.88); Swarm diffusion u[2] backfires from blocked coordination (s0 0.58) yet best sustains diffusing work (s2 0.72), while misaligned incentives blunt its alignment effect (0.42).
- **Prior (`D`, factor priors):** D_coordination = (0.60, 0.26, 0.14) starts mostly blocked with residual brokered and diffusing mass, and D_incentive = (0.72, 0.28) starts mostly misaligned; the joint prior is their product, matching an enterprise where most change work is coordination- and incentive-bound.
- **Habit (`E`, action prior):** E = (0.38, 0.42, 0.20) over Phone authority, Build coalition, and Swarm diffusion favors familiar access requests and meetings while under-weighting swarm diffusion.
- **Key tradeoff:** Escalating to the human with authority and building coalitions can align comp and credit rules, but calls interrupt active diffusion and meetings stall from blocked starts, while swarm diffusion only pays off once coordination is brokered and incentives are aligned.
- **Horizon:** 12 steps

### Hidden state factors (`s`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `s_coordination` | Coordination stage | 3 | blocked / human_brokered / diffusing | Change-management state: authority or coordination blocked, brokered through a specific human, or unlocked and diffusing across teams. |
| 1 | `s_incentive` | Incentive alignment | 2 | misaligned / aligned | Whether comp plans, renewal credit, and stakeholder incentives remain misaligned or have been aligned. |

### Observation modalities (`o`)

| Index | GNN name | Name | Size | Levels | Meaning |
| ---: | --- | --- | ---: | --- | --- |
| 0 | `o_progress` | Progress readout | 3 | stalled / responsive / adopting | Observed coordination signal: stalled/misaligned, responsive engagement such as meetings or replies, or aligned adoption. |
| 1 | `o_access` | Access response | 2 | denied / granted | Observed authority/access response from systems or the person who controls policy, comp, or documents. |

### Custom situation elements

| Element | Kind | Description | GNN mapping |
| --- | --- | --- | --- |
| Comp-plan amendment gate | `constraint` | Only the specific executive or owner who controls the comp plan and renewal credit can change incentives; the agent cannot unilaterally amend them. | Encoded in B_incentive slice u[0] Phone authority (misaligned->aligned 0.64) and o_access granted/denied levels. |
| Renewal credit dispute | `failure_mode` | Sales and customer success disagree over who gets credit for renewals, reopening stalled readouts even while a change appears to be diffusing. | Encoded as stalled o_progress noise in diffusing/misaligned state (0.26) and in B_coordination drift from diffusing back to blocked (u[0] 0.14). |
| Authority escalation wedge | `action_lever` | Phoning the one human who can grant access or change policy is the agent's direct route out of a blocked authority state. | Action u[0] Phone authority; modifies B_coordination and B_incentive action slice 0. |
| Meeting fatigue overhead | `state_mechanism` | Repeated access requests and stakeholder meetings consume attention and can re-litigate alignment during diffusion. | Action u[1] Build coalition transition slice in B_coordination and noisy responsive o_progress readouts. |
| Swarm antibody response | `feedback` | Parallel outreach against unaligned teams triggers organizational resistance rather than faster diffusion. | Action u[2] Swarm diffusion B_coordination slice (blocked->blocked 0.58) contrasted with diffusing->diffusing 0.72. |
| Diffusion telemetry | `observation_signal` | Adoption spread and access grants are observable indicators of whether coordination is actually unlocked. | Observation modalities o_progress (stalled/responsive/adopting) and o_access (denied/granted) feeding joint belief updates. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Phone authority | Phone or escalate to the specific human who can change the comp plan, policy, or access the agent lacks; can unlock blocked work but may interrupt diffusion. |
| 1 | Build coalition | Request access, set up meetings, and persuade stakeholders; slow from blocked work but the strongest alignment route once coordination is brokered, with meeting overhead during diffusion. |
| 2 | Swarm diffusion | Parallelize outreach across teams as a tireless swarm; amplifies diffusing work when incentives align but hits organizational antibodies from blocked or misaligned starts. |

## Scholarship and modeling rationale

Structured scholarly context authored alongside this model: how the formalization maps to its
source, why its state space and parameters were chosen, what empirical observables could
calibrate it, which rival interpretations remain, and what would justify revision. Parameters
remain hand-authored illustrative priors, not fitted estimates.

### Source grounding

Formalizes Anish Acharya's claim that human coordination is a model capability and the most important applied-AI hill climb for 2027: intelligence already clears much enterprise work, so diffusion depends on model-mind qualities such as persuasiveness, conscientiousness, openness, and risk appetite. The essay's picture is an agent pursuing a long-horizon reorganization that phones the specific person who can change a comp plan or resolve who gets credit for renewals, requests access and sets up meetings, and then parallelizes change like terraforming nanobots. The factored model separates coordination stage from incentive alignment and keeps responsive meetings, access responses, and adoption as noisy modalities, while abstracting away politics, legal vetoes, persuasion ethics, and multi-company diffusion.

### Modeling choices

- Decision maker is an enterprise change agent pursuing a long-horizon reorganization, because the essay's inversion makes the model the actor calling humans and tools rather than a passive tool.
- Two state factors separate s_coordination (blocked, human_brokered, diffusing) from s_incentive (misaligned, aligned), because a meeting can be brokered while comp/credit misalignment still blocks adoption and diffusion.
- Two observation modalities separate o_progress (stalled, responsive, adopting) from o_access (denied, granted), because adoption signals and access responses carry different noise and can disagree.
- Three actions (Phone authority, Build coalition, Swarm diffusion) capture the essay's concrete coordination levers without adding an unmentioned autonomous-push action.
- C_progress and C_access, product priors D_coordination and D_incentive, and habit E encode stakes, a blocked/misaligned starting point, and preference for familiar meetings; horizon 12 allows escalation, alignment, and diffusion to interact.
- Factoring into two states and two modalities makes the generative structure explicit and lets access-grant observations update beliefs about coordination and incentives without collapsing everything into one stage; it remains a coarse illustrative model, not an org-simulation forecast.

### Parameter rationale

- A_progress and A_access are authored illustrative priors, never fitted estimates: responsive signals peak when brokered (0.52/0.46), adopting peaks only under aligned diffusion (0.74), and access is granted in only 0.14 of blocked/misaligned states but 0.88 of aligned diffusion.
- B_coordination and B_incentive encode action side effects: u[0] Phone authority aligns misaligned incentives (0.64) but interrupts diffusion (diffusing->blocked 0.14); u[1] Build coalition converts brokered to diffusing (0.58) but stalls from blocked (0.52); u[2] Swarm diffusion backfires from blocked (0.58) and best sustains diffusion (0.72).
- C_progress = (-2.2, 0.15, 2.35) and C_access = (-0.5, 0.4) are authored stakes reflecting costly stalled conflict and valuable aligned adoption/access; they are not measured utility coefficients.
- D_coordination = (0.60, 0.26, 0.14), D_incentive = (0.72, 0.28), and E = (0.38, 0.42, 0.20) are authored starting and habit priors, not estimated enterprise base rates; all probabilities are illustrative qualitative claims.

### Empirical anchors

- Time from change mandate to resolution of the named comp-plan or renewal-credit conflict, and share of blocked tasks resolved after escalating to the authority owner.
- Access-grant rates and meeting-to-adoption conversion rates, compared with reopened credit disputes or stalled readouts during diffusion.
- Parallel outreach load, stakeholder response quality, and adoption spread across teams after swarm-style coordination.
- Escalation accuracy (calling the human with authority rather than a plausible but powerless contact) and interruption effects of calls during active diffusion.

### Rival explanations

- Executive mandate or hierarchical sponsorship could explain reorganization speed without model coordination capability; the model cannot distinguish agent skill from sponsor power.
- Legal, compliance, budget, or political vetoes outside s_incentive could dominate diffusion, making both coordination factors less decisive than modeled.
- Persuasion may be manipulative or misaligned with stakeholder interests; the formalization treats responsiveness as noisy evidence and omits consent and manipulation.
- An alternative model could make authority and incentive alignment directly observable; this POMDP emphasizes inference from noisy meetings and access signals and may miss structural bottlenecks.

### Policy reading

For enterprise deployment, the factored model implies giving change agents a map of who controls incentives, comp, and access, authority to escalate without passive waiting, and restraint not to disrupt diffusion with redundant calls or premature swarm outreach. Product and governance leaders should measure whether access grants and adoption signals actually separate factor states rather than counting meeting volume. These implications break down when vetoes are legal or political rather than informational, when engagement signals are gamed, or when agent objectives conflict with stakeholders; the factored 3x2-state lens is a decision aid, not a governance guarantee.

### Revision conditions

- Evidence that agents can unilaterally change comp plans, access, or credit rules without human authorization would collapse the authority/incentive distinction and require revising both factor spaces.
- Longitudinal data on whether diffusion is nonlinear and parallelizable should recalibrate B_coordination, B_incentive, and the horizon.
- Measurement of which signals (meetings, replies, adoption metrics, dispute rates, access grants) are diagnostic should replace the illustrative A_progress and A_access probabilities.
- If audits show manipulation or stakeholder harm from persuasion, add consent, trust, and power-asymmetry factors rather than keeping them outside the model.

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `organizational_alignment_signal` | `coordination` | Observation of o_progress and o_access signals: stakeholder alignment, credit disputes, responsiveness meetings, and access grants inside the organization. |
| `human_responsiveness_signal` | `trust` | Observation of o_access granted/denied responses from the human or system that controls authority, policy, comp, or access. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `coordination_strategy_decision` | `option` | Chosen action across Phone authority, Build coalition, and Swarm diffusion for downstream execution or human-facing workflow models. |
| `diffusion_status_outcome` | `outcome` | Reported progress and access outcome signals that upstream portfolio or change-management models can treat as observations. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Change agents that escalate to the right humans and coordinate stakeholders unlock reorganizations faster than autonomous-only agents, and diffusion progress scales with those coordination capabilities.
- **Failure signal:** Agents with strong intelligence stall on comp-plan, credit, or access conflicts, or diffusion remains linear and human-bottlenecked despite capable models.
- **Observable metrics:**
  - time from goal assignment to coordination decision
  - share of blocked tasks resolved after human escalation
  - number of stakeholders aligned per unit time
  - adoption rate across teams or business units

## Assumptions and limits

- This is an illustrative factored categorical POMDP with two state factors (3x2 joint states) and two observation modalities (3x2 joint observations); it is not an empirical forecast, not a 3x3x3 model, and not a test of the thesis.
- Factorized transitions P(s'|s,u)=prod_f B_f assume coordination and incentive factors evolve conditionally independently given action; real organizational coupling and politics are richer than that factorization.
- Responsiveness, conscientiousness, openness, and risk appetite are only implicit in the matrices; organizational persuasion ethics, legal constraints, and multi-company diffusion are omitted.
- All A/B/C/D/E values are authored illustrative priors, not fitted estimates; recorded evidence covers generated rollouts and worked examples, not real change programs.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: [`evidence/README.md`](../../evidence/README.md)
- Extracted GNN matrices: [`evidence/models/M09/extracted.json`](../../evidence/models/M09/extracted.json)
- Seeded PyMDP rollout: [`evidence/models/M09/simulation.json`](../../evidence/models/M09/simulation.json)
- Model evidence summary: [`evidence/models/M09/summary.json`](../../evidence/models/M09/summary.json)
- Active-inference analysis: [`evidence/active_inference/M09.json`](../../evidence/active_inference/M09.json)
- Worked two-step example: [`evidence/worked_examples/M09.json`](../../evidence/worked_examples/M09.json)
- Multi-seed and sensitivity summaries: [`evidence/robustness_summary.json`](../../evidence/robustness_summary.json)
- State-contingency summary: [`evidence/state_contingency_summary.json`](../../evidence/state_contingency_summary.json)
- Normalized-metrics summary: [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
