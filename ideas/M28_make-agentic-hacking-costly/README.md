<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M28 — Making agentic hacking more costly

> **Generated file (v2 catalog).** This page is generated from [`section.yaml`](section.yaml)
> and frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`, including the v2 Active Inference reading and committed
> diagnostics. Do not edit it by hand: edit `section.yaml` (and `model.gnn.md` for GNN
> matrices), then rerun the builder.

[Ideas catalog](../README.md) · [Active inference metrics](../../docs/active_inference_metrics.md) · [Visualization](../../docs/visualization.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md)

## Metadata

| Field | Value |
| --- | --- |
| Code | `M28` |
| Number | 28 |
| GNN model name | Deception-Defense Cost Raiser |
| Part | 2 — Big Ideas 2027: Part 2 |
| Section | Trust Under Fire |
| Title | Making agentic hacking more costly |
| Contributors | Matt Gleason |
| Contributor team | Frontier |
| Source heading | Making agentic hacking more costly |
| Source | [source anchor](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--9) — [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) — published 2026-12-16 |
| Idea kind | `prediction_and_prescription` |
| Call to builders | no |

## Figure

![Model 28 (M28) — Deception-Defense Cost Raiser](../../manuscript/figures/models/M28.png)

[Figure file](../../manuscript/figures/models/M28.png) · Six-panel evidence-grounded
visualization of the GNN generative model, closed-loop belief updating, and
active-inference diagnostics. Illustrative model mechanics, not an empirical forecast.

## Active inference reading

This reading is the model author's explanation of how the illustrative model performs
Active Inference; it is design intent, not a result.

### Inference problem

The security operations lead cannot directly see whether an agentic intrusion is still advancing at near-zero cost, has been entangled in deception, or faces a restored tenable equilibrium; cheap progress, rule-breaking flailing, and raised-cost signals are noisy readouts of that hidden engagement state.

### Epistemic value

Passive controls, decoys, and challenges elicit different attacker reactions, so information gain rewards deployments that reveal whether an agent is merely progressing or has actually become entangled; a flailing or rule-breaking response is strong evidence that a challenge can convert entanglement into restored cost.

### Pragmatic value

C prefers o[2] attack cost raised over o[1] agent entangled or breaking rules over o[0] intrusion progressing cheaply; decoys and traps entangle a cheap intrusion, agent challenges convert entanglement into a restored equilibrium, and ongoing deception sustains the equilibrium.

### Policy reading

The policy should deploy decoys and traps when belief is dominated by cheap automated intrusion, escalate to agent challenges when entanglement is believed, and sustain deception when equilibrium is believed restored; passive controls should remain a dominated option and switches should follow observed attacker behavior.

## Idea and request

### Thesis

Agentic hacking tools have pushed the cost of intrusion toward zero, so defenders must deploy deception-based active defense—decoys, traps, and challenges designed for agents—that exploits chaotic, goal-driven agent behavior to make hacking costly again and restore a tenable equilibrium.

### Request or prediction

Gleason expects that in 2027 security professionals will deploy active defense countermeasures built on deception, such as decoys, traps, and challenges designed for agents, and argues it is now on defenders to drive the cost of agentic hacking back up.

### Source excerpt

> In 2027, I expect to see security professionals deploy active defense countermeasures built on deception, such as decoys, traps and challenges designed for agents, that drive up the cost of agentic hacking and restore a tenable equilibrium.

Source: [Making agentic hacking more costly](https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--9) from the [article](https://a16z.com/newsletter/big-ideas-2027-part-2/) (published 2026-12-16).

### Mechanism

1. Agentic hacking tools automate intrusion from reconnaissance through data exfiltration at machine speed, pushing attacker cost near zero and destabilizing the old equilibrium.
2. Because hacking agents are chaotic and trained to finish at almost any cost, and attacker-favored models rarely refuse, they will take forbidden shortcuts when obstructed.
3. That willingness to do something they should not is a weakness defenders can exploit by manipulating the playing field.
4. Defenders deploy active countermeasures built on deception, such as decoys, traps, and challenges designed specifically for agents.
5. These countermeasures raise the cost of agentic hacking and restore a tenable defensive equilibrium.

### Bottleneck

Driving attacker cost back up is now on defenders and depends on improving understanding of hacking-agent mechanics and the ability to influence attackers' models; countermeasures must reliably exploit agent behavior without conceding real systems.

## GNN model

Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and
concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this
model card is the structured summary from `section.yaml`.

- **Model class:** `categorical_pomdp_3x3x3`
- **Decision maker:** Security operations lead choosing countermeasures against automated agentic intrusions.
- **Preference (`C`):** C favors restoring a tenable equilibrium: o2 (attack cost raised) is preferred to o1 (agent entangled or breaking rules), which is preferred to o0 (intrusion progressing cheaply).
- **Dynamics (`B`):** B makes passive controls leave an automated intrusion mostly in the cheap-intrusion state, makes decoys and traps entangle the agent in the deception state and sustain a restored equilibrium, and makes agent challenges push entangled agents toward the restored-equilibrium state; a restored equilibrium persists under deception but drifts when active measures are mistimed.
- **Prior (`D`):** D starts mostly in the cheap automated intrusion state, reflecting the essay's claim that agentic hacking has shaken the old equilibrium and pushed attacking cost toward zero.
- **Key tradeoff:** Investing in active deception and challenge infrastructure that manipulates the attacker's playing field versus relying on passive controls that leave fast, low-cost agentic intrusions largely unimpeded.
- **Horizon:** 10 steps

### Hidden states (`s`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Cheap automated intrusion | An agentic attack advances at machine speed while attacker cost stays near zero. |
| 1 | Attacker entangled in deception | The hacking agent is flailing against decoys, traps, or challenges, burning effort and exposing itself. |
| 2 | Tenable equilibrium restored | Active defense has driven attack cost back up enough to restore a tenable equilibrium. |

### Observations (`o`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Intrusion progressing cheaply | Automated steps from reconnaissance toward exfiltration succeed at near-zero attacker cost. |
| 1 | Agent entangled or breaking rules | The agent probes decoys, flails, or attempts a shortcut it should not take when obstructed. |
| 2 | Attack cost raised | Intrusions fail or stall because deception and challenges make the attack too costly. |

### Actions (`u`)

| Index | Name | Meaning |
| ---: | --- | --- |
| 0 | Passive controls | Rely on conventional monitoring and hardening without active deception. |
| 1 | Deploy decoys and traps | Place decoy assets, traps, and honeypots designed to catch agentic hackers. |
| 2 | Deploy agent challenges | Put obstacles and challenges in the agent's path that force costly flailing or rule-breaking. |

## Interoperability

Ports are the typed inputs and outputs used to compose models into cross-model
chains.

### Consumes

| Port | Semantic type | Description |
| --- | --- | --- |
| `intrusion_activity_signal` | `risk` | Observation of automated attack progress from reconnaissance through data exfiltration at machine speed. |
| `agent_behavior_signal` | `information` | Observation of a hacking agent probing, flailing, or attempting disallowed shortcuts when obstructed. |

### Exposes

| Port | Semantic type | Description |
| --- | --- | --- |
| `active_defense_choice` | `option` | Three-level signal (passive controls, decoys and traps, or agent challenges) that downstream deception and security-orchestration models can treat as an observation. |

## Evaluation signals

These signals are conditional: what evidence would support or count against the
thesis if someone tested it. They are not results observed by this project.

- **Success signal:** Deception-based active defenses raise the measured cost of agentic intrusions, causing attacks to stall or fail and restoring a tenable defensive equilibrium.
- **Failure signal:** Agentic intrusions continue to complete at near-zero cost despite deception deployments, or countermeasures fail to exploit agent behavior.
- **Observable metrics:**
  - attacker cost or time per completed intrusion attempt
  - rate at which hacking agents engage decoys, traps, or challenges
  - rate of disallowed shortcuts attempted by obstructed agents
  - share of intrusions stalled or detected before exfiltration

## Assumptions and limits

- This coarse 3x3x3 illustrative model was refined in v2 for genuine Active Inference behavior with state-contingent deception actions and belief-driven switching; it is not an empirical forecast or a test of the 2027 prediction.
- The model collapses active defense into three actions and three states and does not represent specific decoy, trap, or challenge implementations or the lab experiment that motivated the essay's claim.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to intrusion or deception data.

## Active inference evidence (v2)

| Diagnostic | Value |
| --- | --- |
| Distinct actions (of 3) | 2 of 3 |
| Action counts (u0 / u1 / u2) | 0 / 7 / 3 |
| Normalized action entropy | 0.556 |
| Max single-action share | 0.700 |
| Preference gain | +0.957 |
| Mean chosen expected utility (EU) | 0.815 |
| Mean chosen information gain (IG) | 0.236 |
| Policy entropy (normalized mean) | 0.482 |
| Belief entropy, initial → final | 0.219 → 0.289 (reduction -0.070) |
| EFE recomputation max abs error | 1.53e-07 |
| Thresholds | **PASS** (4 of 4 checks) |
| Gates | distinct actions >= 2: pass; max action share <= 0.8: pass; preference gain > 0: pass; EFE recomputation <= 0.01: pass |

Diagnostics are consequences of the illustrative matrices under the seeded PyMDP
rollout: model mechanics, not an empirical forecast. Definitions and sign
conventions are in [`docs/active_inference_metrics.md`](../../docs/active_inference_metrics.md);
the corpus view is [`fig_active_inference_dashboard.png`](../../manuscript/figures/fig_active_inference_dashboard.png).

Baseline contrast: v1 baseline: 1 distinct action, gates FAIL → v2: 2 distinct actions, gates PASS.

Per-model analysis: [`evidence/active_inference/M28.json`](../../evidence/active_inference/M28.json). Recomputed from `evidence/models/M28/extracted.json`, `evidence/models/M28/simulation.json`.

## Evidence

Repository-relative paths for the raw records behind the diagnostics above:

- Evidence guide: `evidence/README.md`
- Extracted GNN matrices: `evidence/models/M28/extracted.json`
- Seeded PyMDP rollout: `evidence/models/M28/simulation.json`
- Model evidence summary: `evidence/models/M28/summary.json`
- Active-inference analysis: `evidence/active_inference/M28.json`

Diagnostics are copied from the committed analysis files rather than recomputed by
the catalog builder. Read the files for full records, see
[`docs/verification.md`](../../docs/verification.md) for the verification ladder, and
[`docs/claims_and_limits.md`](../../docs/claims_and_limits.md) for scope.
