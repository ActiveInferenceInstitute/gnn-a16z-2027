<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# M28 — Making agentic hacking more costly

> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and
> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by
> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and
> `model.gnn.md` for GNN matrices) and rerun the builder.

[Ideas catalog](../README.md) · [Authoring guide](../../docs/model_authoring.md) · [Claims and limits](../../docs/claims_and_limits.md) · [Verification](../../docs/verification.md)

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
- **Dynamics (`B`):** B makes passive controls leave an automated intrusion mostly in the cheap-intrusion state, makes decoys and traps entangle the agent in the deception state, and makes agent challenges push entangled agents toward the restored-equilibrium state; a restored equilibrium persists under active defense.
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

- This is a coarse 3x3x3 illustrative model of the decision structure in the essay, not an empirical forecast or a test of the 2027 prediction.
- The model collapses active defense into three actions and three states and does not represent specific decoy, trap, or challenge implementations or the lab experiment that motivated the essay's claim.
- Matrix entries are illustrative priors chosen to encode the essay's qualitative claims, not estimates fitted to intrusion or deception data.

## Evidence

Repository-relative paths:

- Evidence guide: `evidence/README.md`
- Model evidence path: `evidence/models/M28/summary.json`

These are paths only. This generated README does not report, summarize, or assert
any validation, simulation, or interoperability result; read the evidence files
for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)
for the verification ladder.
