<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M09 — Human coordination becomes a model capability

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

**Model 9 (M09) — Coordination-Aware Change Agent.** Six-panel evidence figure for the Big Idea “Human coordination becomes a model capability” (Anish Acharya; The Company That Learns), generated from the committed illustrative matrices and seed-0 PyMDP rollout in `evidence/models/M09/` (GNN 2026.12.16; PyMDP 1.0.5). Panels: **A** — likelihood `A[o,s]`; **B** — dynamics `B[u,s′,s]` (action slices u0–u2; rows next state s′, columns previous state s; each column sums to 1); **C** — log-preference `C[o]`, initial prior `D[s]`, and habit prior `E[u]`; **D** — closed-loop posterior beliefs `q(s_t)` with aligned true-state, observation, and chosen-action strips; **E** — chosen expected utility EU and expected state information gain IG with maximum policy posterior probability max π; **F** — diagnostics (action counts, distinct actions, normalized action entropy H, max single-action share, preference gain ΔC, mean chosen EU/IG, mean policy entropy and max policy probability, belief entropy initial → final, EFE recomputation max abs error, and recorded design-criteria status). Abbreviations: EU, expected utility; IG, expected state information gain; EFE, expected free energy in the PyMDP 1.0 neg-EFE convention (`neg-EFE = EU + IG`); H, normalized Shannon entropy; ΔC, preference gain in nats; max π, maximum policy posterior probability. Short codes in the figure map to the model-card labels: s0 = Coordination blocked; s1 = Human coordination in progress; s2 = Coordination unlocked and diffusing; o0 = Stalled and misaligned; o1 = Responsive engagement; o2 = Aligned adoption; u0 = Phone the human with authority; u1 = Request access and set up meetings; u2 = Parallelize outreach as a swarm. The model is a coarse illustrative 3×3×3 categorical POMDP with hand-authored priors, not an empirical forecast, fitted model, or test of the a16z thesis.

[PNG](../../manuscript/figures/models/M09.png) · [vector PDF](../../manuscript/figures/models_pdf/M09.pdf) · [Visualization format](../../docs/visualization.md)

## Auto-numbered formal model

These equations instantiate the shared family definitions for this model from `evidence/models/M09/extracted.json` (`A`, `B`, `C`, `D`, `E`) and the recorded precision `gamma` and first posterior belief `q0 = simulation.beliefs[0]` in `evidence/models/M09/simulation.json`. Numbers (M09.1)–(M09.5) are generated automatically by `gnn_a16z_2027.formalisms.model_equations_for`; shared definitions, the symbol table, and global equations live in [`docs/formalisms.md`](../../docs/formalisms.md) and the paper.

### Instantiated one-step EFE equations for M09

These equations instantiate the shared family definitions for **M09: Coordination-Aware Change Agent** at the recorded or supplied belief $q_0$; they are not a fitted model-specific law. The policy precision is $\gamma = 16$.

*Index legend:* `s_0 = Coordination blocked`; `s_1 = Human coordination in progress`; `s_2 = Coordination unlocked and diffusing`; `o_0 = Stalled and misaligned`; `o_1 = Responsive engagement`; `o_2 = Aligned adoption`; `u_0 = Phone the human with authority`; `u_1 = Request access and set up meetings`; `u_2 = Parallelize outreach as a swarm`

**M09.1 Prediction and observation prediction.**

At the evaluation belief $q_0$, action $u$ first predicts the next hidden state and then the observation. The three actions are `Phone the human with authority`, `Request access and set up meetings`, and `Parallelize outreach as a swarm`.

$$
q_{u}(s') = \sum_{s=0}^{2} B[u,s',s]\,q_0(s), \qquad q_{u}(o) = \sum_{s'=0}^{2} A[o,s']\,q_{u}(s'), \qquad q_0 = (0.795417, 0.171849, 0.0327332)
\qquad \text{(M09.1)}
$$

**M09.2 Bayesian belief update.**

The first observation updates the prior $D$; later observations update the prediction propagated through the previously chosen action.

$$
q_0(s) = \frac{A[o_0,s]\,D(s)}{\sum_{s'=0}^{2} A[o_0,s']\,D(s')}, \qquad q_t(s) = \frac{A[o_t,s]\sum_{s_{t-1}=0}^{2} B[u_{t-1},s,s_{t-1}]\,q_{t-1}(s_{t-1})}{\sum_{s'=0}^{2} A[o_t,s']\sum_{s_{t-1}=0}^{2} B[u_{t-1},s',s_{t-1}]\,q_{t-1}(s_{t-1})}, \qquad D = (0.54, 0.3, 0.16)
\qquad \text{(M09.2)}
$$

**M09.3 Expected utility.**

The log-preference vector $C$ ranks the three observations; only differences of $C$ matter.

$$
EU(u) = \sum_{o=0}^{2} q_u(o)\,C[o], \qquad C = (-2.2, 0.15, 2.35)
\qquad \text{(M09.3)}
$$

**M09.4 Expected state information gain.**

This is the mutual information between the predicted next state and the predicted observation under action $u$; zero-probability terms contribute 0.

$$
IG(u) = \sum_{s'=0}^{2}\sum_{o=0}^{2} q_u(s')\,A[o,s']\,\ln\!\left(\frac{A[o,s']}{q_u(o)}\right)
\qquad \text{(M09.4)}
$$

**M09.5 Negative expected free energy and policy posterior.**

The policy posterior uses the PyMDP 1.0 sign convention and the model's habit prior $E$; it is the softmax of $\gamma\,\mathrm{negEFE} + \ln E$.

$$
\mathrm{negEFE}(u) = EU(u) + IG(u), \qquad q(\pi=u) = \frac{E[u]\exp\!\big(\gamma\,\mathrm{negEFE}(u)\big)}{\sum_{v=0}^{2} E[v]\exp\!\big(\gamma\,\mathrm{negEFE}(v)\big)}, \qquad \gamma = 16, \ E = (0.36, 0.42, 0.22)
\qquad \text{(M09.5)}
$$

## Worked two-step example (t = 0 policy, t = 1 belief update)

At `t = 0` the observation is `o0` — “Stalled and misaligned” (index 0, C = -2.200); the prior is `D = (0.5400, 0.3000, 0.1600)` and the posterior after that observation is `q0 = (0.7954, 0.1718, 0.0327)` (`simulation.beliefs[0]`). Prior-predictive expected preference = -0.594. Values are copied from [`evidence/worked_examples/M09.json`](../../evidence/worked_examples/M09.json).

| Action (u index — label) | q(s'\|u) | q(o\|u) | EU | IG | neg-EFE | E[u] | q(π=u) | PyMDP agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **u0 — Phone the human with authority** (selected) | (0.154, 0.482, 0.363) | (0.283, 0.382, 0.335) | +0.223 | +0.176 | +0.399 | 0.360 | 0.9999 | yes (max \|Δ\| = 6.58e-08) |
| u1 — Request access and set up meetings | (0.467, 0.341, 0.192) | (0.451, 0.339, 0.210) | -0.448 | +0.210 | -0.238 | 0.420 | 4.34e-05 | yes (max \|Δ\| = 2.66e-07) |
| u2 — Parallelize outreach as a swarm | (0.542, 0.252, 0.205) | (0.482, 0.315, 0.204) | -0.534 | +0.221 | -0.313 | 0.220 | 6.88e-06 | yes (max \|Δ\| = 1.27e-07) |

Highest policy probability at t = 0: u0 — Phone the human with authority, `q(π=u0) = 0.9999`, with EU = +0.223, IG = +0.176, and neg-EFE = +0.399 (neg-EFE = EU + IG).
Sampled action at t = 0: u0 — Phone the human with authority (matches highest-probability action: yes). Max |Δneg-EFE| = 2.66e-07; max |Δq(π)| = 6.58e-08 (tolerance = 1.00e-05; all checks passed: yes). These are numeric consequences of the illustrative matrices at timestep 0, not a new simulation or an empirical forecast; formulas are in [`docs/formalisms.md`](../../docs/formalisms.md).

At `t = 1`, under the recorded action `u0` (“Phone the human with authority”) and observation `o0` (“Stalled and misaligned”), the predicted next state is `p1 = (0.1544, 0.4823, 0.3632)`, the unnormalized update is `(0.1112, 0.1351, 0.0363)`, and the posterior is `q1 = (0.3935, 0.4779, 0.1285)`. PyMDP's committed `simulation.beliefs[1]` is `(0.3935, 0.4779, 0.1285)`, with maximum absolute error 5.11e-08 (within tolerance: yes). The JSON also stores the per-observation EU terms and the 3×3 IG contribution terms; both decompositions sum to the reported EU and IG.

## Active inference reading

This reading is the model author's design intent for how the illustrative model is meant
to perform Active Inference; it is authored prose, not an observed result or an empirical
claim. Observed diagnostics follow in the evidence section.

### Inference problem

The change agent must infer whether the organization is coordination blocked (s[0]), in human coordination in progress (s[1]), or coordination unlocked and diffusing (s[2]), observing only noisy signals of stalled misalignment (o[0]), responsive engagement (o[1]), or aligned adoption (o[2]). Because responsive meetings appear across all three states (0.24/0.52/0.26) and negotiation friction can look stalled, a reply or meeting never proves that authority and incentives have shifted, so the state must be inferred from sequences of signals.

### Epistemic value

Observations and actions separate refusal from genuine engagement and adoption only over time. Phoning u[0] can turn a blocked state into a mixture of engagement and adoption, coalition meetings u[1] can close ambiguity from s[1], and parallel swarm outreach u[2] has the widest predicted-state spread; exact information-gain ranking is recomputed from these matrices in the evidence artifacts rather than assumed here.

### Pragmatic value

C = (-2.2, 0.15, 2.35) prefers aligned adoption o[2] over responsive engagement o[1] and stalled misalignment o[0]. Escalating to the right human u[0] is the pragmatic exit from blocked s[0], requesting access and meetings u[1] is the pragmatic alignment move from s[1], and parallel swarm outreach u[2] is the pragmatic diffusion move from s[2]; the habit prior E = (0.36, 0.42, 0.22) tilts toward familiar meetings and access requests.

### Policy reading

The intended policy is belief-contingent: escalate to the human with authority when coordination looks blocked, build alignment through access requests and meetings when engagement is credible but adoption uncertain, and parallelize swarm outreach once diffusion is credible; interrupting diffusion with calls or unaligned swarm outreach from blocked work are the diagnostic failure modes. Exact seed-0 to seed-4 traces and t=0/t=1 worked values are generated in evidence/worked_examples/M09.json and the manuscript table.

## Active inference evidence (v3)

### Seed-0 official rollout (v3)

| Diagnostic | Value |
| --- | --- |
| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |
| Action counts (seed 0) | u0 Phone the human with authority = 5; u1 Request access and set up meetings = 3; u2 Parallelize outreach as a swarm = 4 |
| Distinct actions (of 3, descriptive) | 3 |
| Normalized action entropy | 0.981 |
| Max single-action share | 0.417 |
| Preference gain | +0.681 |
| Mean chosen expected utility (EU) | 0.293 |
| Mean chosen information gain (IG) | 0.191 |
| Mean chosen neg-EFE | 0.485 |
| Policy entropy (normalized mean) | 0.574 |
| Belief entropy, initial → final | 0.543 → 0.597 (reduction -0.054) |
| EFE recomputation max abs error | 2.66e-07 |

Recorded design criteria (seed 0): behavioral criterion met (max single-action share 0.417 ≤ 0.8); preference-gain check met (PG +0.681 > 0); EFE-consistency check met (max |Δneg-EFE| 2.66e-07 ≤ 0.01); distinct-actions descriptive = 3/3 (recorded minimum threshold 2). These are post-hoc design targets, not independent quality gates: distinct actions is implied by the max-share bound at corpus horizons (T >= 5), and the EFE check verifies numerical bookkeeping.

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
| Preference gain (raw nats) | +0.952 | +0.681 |
| Mean chosen EU (raw nats) | 1.103 | 0.293 |
| Mean chosen IG | 0.211 | 0.191 |

Per-model analysis: [`evidence/active_inference/M09.json`](../../evidence/active_inference/M09.json). Recomputed from `evidence/models/M09/extracted.json`, `evidence/models/M09/simulation.json`.

### Multi-seed robustness (seeds 0–4)

Meets recorded criteria on 5/5 seeds (seeds 0–4; passes_all_seeds = yes). Failing criteria across seeds: none.

Across seeds 0–4: distinct actions 3–3 (mean 3.000); normalized action entropy 0.946–0.981 (mean 0.974); preference gain +0.511–+1.636 (mean +0.846); max action share 0.417–0.500 (mean 0.433).

| Seed | Action counts (u0 / u1 / u2) | Distinct | Normalized action entropy | Preference gain | Max action share | Recorded criteria |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 0 | 5 / 3 / 4 | 3 | 0.981 | +0.681 | 0.417 | met |
| 1 | 5 / 4 / 3 | 3 | 0.981 | +0.706 | 0.417 | met |
| 2 | 5 / 4 / 3 | 3 | 0.981 | +0.511 | 0.417 | met |
| 3 | 5 / 4 / 3 | 3 | 0.981 | +0.694 | 0.417 | met |
| 4 | 3 / 3 / 6 | 3 | 0.946 | +1.636 | 0.500 | met |

Seed variation comes from PyMDP/JAX observation and state sampling over the same hand-authored priors; seeds 0–4 are a small fixed evaluation set, not a population sample. Seed 0 is the design snapshot and should be read alongside this sweep.

### State contingency (belief-simplex grid)

Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:

| Grid diagnostic | u0 — Phone the human with authority | u1 — Request access and set up meetings | u2 — Parallelize outreach as a swarm |
| --- | ---: | ---: | ---: |
| Policy-argmax grid points (of 231) | 176 (76.2%) | 47 (20.3%) | 8 (3.5%) |
| Best-IG grid points | 0 | 30 | 201 |
| Observed seed-0 action counts | 5 | 3 | 4 |

`n_optimal_actions = 3/3` (normalized simplex action entropy 0.589); grid-optimal actions: u0 (Phone the human with authority), u1 (Request access and set up meetings), u2 (Parallelize outreach as a swarm); observed seed-0 actions: u0 (Phone the human with authority), u1 (Request access and set up meetings), u2 (Parallelize outreach as a swarm); unused in seed 0: none; grid-optimal actions never observed (unexercised key actions): none; observed actions never optimal on grid: none.

Grid-optimal means policy-probability argmax at `gamma` with the model's habit prior `E`; best-IG means expected state information gain argmax. Ties use the deterministic lowest-index rule. This is a post-hoc diagnostic over model primitives, not a reachability claim or a quality gate; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Scale-free payoff

| Scale-free metric | v1 baseline | v3 refined | Change (v3 − v1) |
| --- | ---: | ---: | ---: |
| Normalized preference gain `PG / range(C)` | 0.212 | 0.150 | -0.062 |
| Chosen EU quantile `(EU - min C) / range(C)` | 0.756 | 0.548 | -0.208 |
| Preference range `max C - min C` (raw nats) | 4.500 | 4.550 | +0.050 |

Raw preference gain and chosen EU are in arbitrary per-model nats, and `C` ranges changed between versions (compare this model's raw and normalized values in [`evidence/normalized_metrics_summary.json`](../../evidence/normalized_metrics_summary.json)). Normalized values divide by each model's own `range(C)` so units are comparable across the corpus; see [`docs/state_contingency_analysis.md`](../../docs/state_contingency_analysis.md).

### Parameter sensitivity (seed 0)

Recorded criteria were not met under 1 of 7 seed-0 one-factor perturbations:

- `a_mix_uniform_0.2`: lost `max_action_share` (action counts `10 / 2 / 0`, distinct actions 2, max share 0.833, preference gain +0.543).

The other 6 perturbation(s) preserved the recorded criteria. This is a selected one-factor fragility screen, not a global sensitivity analysis or posterior predictive check; see [`docs/robustness_analysis.md`](../../docs/robustness_analysis.md).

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

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** An enterprise change agent (a model pursuing a long-horizon reorganization or diffusion objective) choosing how to enlist humans with authority, build coalitions, or parallelize outreach across an enterprise.
- **Preference (`C`):** C = (-2.2, 0.15, 2.35) favors aligned adoption: o[2] is most preferred, o[1] (responsive engagement) is intermediate, and o[0] (stalled and misaligned) is least preferred.
- **Dynamics (`B`):** B encodes three distinct coordination mechanisms. Phoning the human with authority u[0] unlocks blocked s[0] (next s1=0.50, s2=0.34, s0=0.16), accelerates s[1] toward adoption (s2=0.46), but interrupts diffusing s[2] (s0=0.20, s1=0.38, s2=0.42). Requesting access and meetings u[1] stalls from blocked s[0] (s0=0.56, s1=0.34, s2=0.10), is the strongest s[1]->s[2] route (s2=0.58), and has meeting overhead at s[2] (s0=0.24, s1=0.36, s2=0.40). Parallel swarm outreach u[2] backfires from blocked s[0] (s0=0.64, s1=0.22, s2=0.14), amplifies s[1] (s2=0.46), and best sustains diffusion at s[2] (s2=0.46) while attention fade and credit disputes drift it back (s1=0.36, s0=0.18).
- **Prior (`D`):** D = (0.54, 0.30, 0.16) starts with most mass on coordination-blocked work, matching the premise that enterprise work is coordination bound, while keeping uncertainty over engagement and diffusion.
- **Key tradeoff:** The agent must spend model capability on the specific humans who hold authority and on coalition-building before parallel swarm diffusion can pay off, while escalation can interrupt an already diffusing change and swarm outreach from a blocked state triggers backlash.
- **Horizon:** 12 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Coordination blocked | Stakeholders are misaligned or an incentive, credit, or authority conflict blocks progress that the agent cannot resolve with its own tools. |
| 1 | Human coordination in progress | A person with authority or a set of stakeholders is engaged: calls, access requests, meetings, or persuasion are under way without confirmed alignment. |
| 2 | Coordination unlocked and diffusing | A decision has been made, incentives or processes are aligned, and the change is spreading across teams, though attention fade and credit disputes can still reopen conflict. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Stalled and misaligned | Conflicting metrics, credit disputes, or refused access/action requests indicate that progress is stalled or misaligned. |
| 1 | Responsive engagement | A human with authority replies, agrees to meet, or negotiates: deliberately weak evidence that can occur while blocked, while negotiating, or during diffusion. |
| 2 | Aligned adoption | The change is agreed and visibly enacted, with aligned adoption spreading across teams. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Phone the human with authority | Phone or escalate to the specific person who can change the policy, comp plan, or authority the agent lacks; can unlock blocked work but may interrupt diffusion. |
| 1 | Request access and set up meetings | Request access to documents and systems, set up meetings, and persuade stakeholders; slow from blocked work but the strongest alignment route once coordination is under way. |
| 2 | Parallelize outreach as a swarm | Run parallel outreach across many stakeholders and teams at once; amplifies diffusion once coordination is unlocked but triggers organizational antibodies from a blocked start. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `organizational_alignment_signal` | `coordination` | Observation of stakeholder alignment, credit disputes, and incentive conflicts inside the target organization. |
| `human_responsiveness_signal` | `trust` | Observation of whether a person with authority has responded, agreed to meet, or granted access. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `coordination_strategy_decision` | `option` | Three-level signal (phone the human with authority, request access and set up meetings, parallelize outreach as a swarm) for downstream execution or human-facing workflow models. |
| `diffusion_status_outcome` | `outcome` | Reported coordination and adoption progress that upstream portfolio or change-management models can treat as an observation. |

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

- This is a coarse 3x3x3 illustrative categorical POMDP that formalizes the decision structure of the essay; it is not an empirical forecast or a test of the thesis.
- Persuasiveness, conscientiousness, openness, and risk appetite are represented only implicitly through transition probabilities; the model mind is not modeled directly.
- Human responses are compressed into three stochastic state transitions, ignoring organizational politics, legal constraints, and multi-company diffusion; responsive engagement is deliberately weak evidence rather than a reliable progress signal.
- In this v4 redesign, A, B, C, D, and E are hand-set illustrative priors: responsive engagement is weakly diagnostic across states, escalation can interrupt diffusion, meetings stall from blocked work, and swarm outreach backfires on unaligned stakeholders; recorded evidence covers the generated rollout and worked examples, not real change programs.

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
