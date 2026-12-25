<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml and ideas/*/section.yaml. Do not edit by hand. -->

# Ideas — a16z Big Ideas 2027 as GNN models

> **Generated catalog (v2).** This file is generated from [`corpus/ideas.yaml`](../corpus/ideas.yaml),
> each idea's `section.yaml`, and the committed Active Inference summaries under
> `evidence/` by `scripts/build_repo.py`. Do not edit it by hand. Regenerate with
> `python scripts/build_repo.py`; check drift with `python scripts/build_repo.py --check`.

All 46 contributions in a16z's *Big Ideas 2027* (Part 1: 21, Part 2: 25) have one
directory each: a standalone 3x3x3 categorical POMDP (`model.gnn.md`), a structured
section (`section.yaml`), and a generated overview (`README.md`) with the v2 Active
Inference reading and diagnostics. Each model is an illustrative formalization of the
contribution's decision structure, not an empirical forecast or a test of the thesis
(see [`docs/claims_and_limits.md`](../docs/claims_and_limits.md)).

## Counts

### By part

| Part | Part title | Ideas |
| ---: | --- | ---: |
| 1 | Big Ideas 2027: Part 1 | 21 |
| 2 | Big Ideas 2027: Part 2 | 25 |
| **Total** |  | **46** |

### By section group

| Part | Section group | Ideas | Codes |
| ---: | --- | ---: | --- |
| 1 | Intelligence Gets Physical | 5 | M01–M05 |
| 1 | The Company That Learns | 8 | M06–M13 |
| 1 | Life, Reengineered | 8 | M14–M21 |
| 2 | Trust Under Fire | 7 | M22–M28 |
| 2 | The New Founder Class | 8 | M29–M36 |
| 2 | What We Buy, Watch, and Play | 10 | M37–M46 |
| **Total** |  | **46** | **M01–M46** |

## Active inference at a glance

| Diagnostic | v1 baseline | v2 refined |
| --- | ---: | ---: |
| Models evaluated | 46 | 46 |
| Gates passed | 7 | 46 |
| Distinct actions 1 / 2 / 3 | 30 / 16 / 0 | 0 / 26 / 20 |
| Mean distinct actions | 1.348 | 2.435 |
| Mean normalized action entropy | 0.154 | 0.743 |
| Mean max single-action share | 0.919 | 0.557 |
| Mean preference gain | 1.128 | 0.841 |
| Mean chosen expected utility (EU) | 1.097 | 0.662 |
| Mean chosen information gain (IG) | 0.218 | 0.293 |
| Mean belief entropy reduction (initial - final) | 0.170 | -0.023 |
| Max EFE recomputation error | 3.82e-07 | 4.95e-07 |

Caveat: these are diagnostics of illustrative 3x3x3 models under seed-0 PyMDP
rollouts, not empirical validation, forecasts, or tests of any Big Idea. Threshold-guided
refinement is model design: it shows the illustrative policy uses more than one action
and steers observations toward its stated preferences, and nothing about real-world
validity. Definitions: [`docs/active_inference_metrics.md`](../docs/active_inference_metrics.md).

## Summary figures

### Corpus map

[![Corpus map: all 46 models grouped by section](../manuscript/figures/fig_corpus_map.png)](../manuscript/figures/fig_corpus_map.png)

One card row per model with distinct actions, normalized action entropy, and preference
gain ([figure file](../manuscript/figures/fig_corpus_map.png);
[`docs/visualization.md`](../docs/visualization.md)).

### Active inference dashboard

[![Active inference dashboard: thresholds and pragmatic/epistemic value](../manuscript/figures/fig_active_inference_dashboard.png)](../manuscript/figures/fig_active_inference_dashboard.png)

Distinct actions, max single-action share, preference gain, and chosen EU versus IG for
all 46 models ([figure file](../manuscript/figures/fig_active_inference_dashboard.png);
[`docs/active_inference_metrics.md`](../docs/active_inference_metrics.md)).

### Interoperability chains

[![Interoperability chains and coverage matrix](../manuscript/figures/fig_interop_chains.png)](../manuscript/figures/fig_interop_chains.png)

Chain response rates and which models each cross-model chain covers
([figure file](../manuscript/figures/fig_interop_chains.png)).

## Catalog

Rows follow frozen publication order (`M01`–`M46`). Each code links to the
idea README; the last column links to the model specification and the structured
section source. `Distinct / 3` and `Gates` come from the v2 refined
active-inference summary (`—` means no summary entry in this checkout).

| # | Code | GNN model name | Big Idea title | Contributors | Team | Section | Distinct / 3 | Gates | Files |
| ---: | --- | --- | --- | --- | --- | --- | ---: | --- | --- |
| 1 | [M01](M01_cost-down-everything/README.md) | Cost-Down Learning Curve | Cost down everything | Jess Leão | American Dynamism | Intelligence Gets Physical | 3 / 3 | PASS | [model.gnn.md](M01_cost-down-everything/model.gnn.md) · [section.yaml](M01_cost-down-everything/section.yaml) |
| 2 | [M02](M02_superhuman-hardware-engineering/README.md) | Atoms-in-the-Loop Hardware Studio | Superhuman hardware engineering | Christian Keil | American Dynamism | Intelligence Gets Physical | 3 / 3 | PASS | [model.gnn.md](M02_superhuman-hardware-engineering/model.gnn.md) · [section.yaml](M02_superhuman-hardware-engineering/section.yaml) |
| 3 | [M03](M03_machine-ergonomics/README.md) | Machine-Ergonomic Factory Retrofitter | Machine ergonomics | Will Bitsky | American Dynamism | Intelligence Gets Physical | 3 / 3 | PASS | [model.gnn.md](M03_machine-ergonomics/model.gnn.md) · [section.yaml](M03_machine-ergonomics/section.yaml) |
| 4 | [M04](M04_physical-design-loop/README.md) | Physical Design Verification Loop | The next killer model use case is physical design | Shangda Xu | Growth | Intelligence Gets Physical | 3 / 3 | PASS | [model.gnn.md](M04_physical-design-loop/model.gnn.md) · [section.yaml](M04_physical-design-loop/section.yaml) |
| 5 | [M05](M05_bits-wedge-atoms-prize/README.md) | Bits-to-Atoms Crossing | Bits are the wedge, atoms are the prize | Troy Kirwin | Speedrun | Intelligence Gets Physical | 3 / 3 | PASS | [model.gnn.md](M05_bits-wedge-atoms-prize/model.gnn.md) · [section.yaml](M05_bits-wedge-atoms-prize/section.yaml) |
| 6 | [M06](M06_self-improving-harness/README.md) | Self-Improving Harness | AI applications will become self-improving harnesses | Fabrizio Serafini | Apps | The Company That Learns | 3 / 3 | PASS | [model.gnn.md](M06_self-improving-harness/model.gnn.md) · [section.yaml](M06_self-improving-harness/section.yaml) |
| 7 | [M07](M07_every-team-like-engineering/README.md) | Goal-to-Experiment Business Loop | Every team operates like engineering | Seema Amble | Apps | The Company That Learns | 3 / 3 | PASS | [model.gnn.md](M07_every-team-like-engineering/model.gnn.md) · [section.yaml](M07_every-team-like-engineering/section.yaml) |
| 8 | [M08](M08_enterprise-owns-intelligence/README.md) | Sovereign Enterprise Reward Model | In 2027, enterprises will take back ownership of their intelligence | Angela Strange, James da Costa | Apps | The Company That Learns | 2 / 3 | PASS | [model.gnn.md](M08_enterprise-owns-intelligence/model.gnn.md) · [section.yaml](M08_enterprise-owns-intelligence/section.yaml) |
| 9 | [M09](M09_human-coordination-capability/README.md) | Coordination-Aware Change Agent | Human coordination becomes a model capability | Anish Acharya | Apps | The Company That Learns | 2 / 3 | PASS | [model.gnn.md](M09_human-coordination-capability/model.gnn.md) · [section.yaml](M09_human-coordination-capability/section.yaml) |
| 10 | [M10](M10_multi-enterprise-agents/README.md) | Verifiable Cross-Enterprise Delegation | Unlocking multi-enterprise agents | Christian Crowley | Frontier | The Company That Learns | 2 / 3 | PASS | [model.gnn.md](M10_multi-enterprise-agents/model.gnn.md) · [section.yaml](M10_multi-enterprise-agents/section.yaml) |
| 11 | [M11](M11_agentic-watercooler/README.md) | Engineered Serendipity Broker | The agentic watercooler engineers serendipity | Maggie Hsu | Frontier | The Company That Learns | 2 / 3 | PASS | [model.gnn.md](M11_agentic-watercooler/model.gnn.md) · [section.yaml](M11_agentic-watercooler/section.yaml) |
| 12 | [M12](M12_agents-close-intro-gap/README.md) | Mutual-Consent Introduction Agent | Agents close the gap between people who should know each other | Erik Torenberg | New Media | The Company That Learns | 3 / 3 | PASS | [model.gnn.md](M12_agents-close-intro-gap/model.gnn.md) · [section.yaml](M12_agents-close-intro-gap/section.yaml) |
| 13 | [M13](M13_swarm-at-frontier/README.md) | Frontier-Task Swarm Allocator | A swarm will be useful only at the frontier | Andrew Tretyakov | Frontier | The Company That Learns | 3 / 3 | PASS | [model.gnn.md](M13_swarm-at-frontier/model.gnn.md) · [section.yaml](M13_swarm-at-frontier/section.yaml) |
| 14 | [M14](M14_model-the-scientist/README.md) | Scientist-Trace R&D Learner | Model the scientist, not just the science: AI learns to do R&D | Lisha Li | Infra | Life, Reengineered | 3 / 3 | PASS | [model.gnn.md](M14_model-the-scientist/model.gnn.md) · [section.yaml](M14_model-the-scientist/section.yaml) |
| 15 | [M15](M15_bio-computing-commercial/README.md) | Bio-Computing Validation Gate | We’ll see early commercial applications of bio-computing | Guy Wuollet | Frontier | Life, Reengineered | 3 / 3 | PASS | [model.gnn.md](M15_bio-computing-commercial/model.gnn.md) · [section.yaml](M15_bio-computing-commercial/section.yaml) |
| 16 | [M16](M16_phase-infinity-convergence/README.md) | Phase-Infinity Evidence Loop | Phase ∞: The science + services convergence | Julie Yoo | Bio + Health | Life, Reengineered | 2 / 3 | PASS | [model.gnn.md](M16_phase-infinity-convergence/model.gnn.md) · [section.yaml](M16_phase-infinity-convergence/section.yaml) |
| 17 | [M17](M17_physical-ai-healthcare/README.md) | Hospital Physical-AI Task Router | The physical AI revolution | Eva Steinman, Daisy Wolf | Bio + Health | Life, Reengineered | 2 / 3 | PASS | [model.gnn.md](M17_physical-ai-healthcare/model.gnn.md) · [section.yaml](M17_physical-ai-healthcare/section.yaml) |
| 18 | [M18](M18_brain-breakout-year/README.md) | Brain-Interface Translation Cycle | The brain’s breakout year | Zak Doric | Bio + Health | Life, Reengineered | 3 / 3 | PASS | [model.gnn.md](M18_brain-breakout-year/model.gnn.md) · [section.yaml](M18_brain-breakout-year/section.yaml) |
| 19 | [M19](M19_world-model-intuition/README.md) | Inverse-Question World Model | AI will start to see straight to the answer | Scott Duke Kominers | Frontier | Life, Reengineered | 3 / 3 | PASS | [model.gnn.md](M19_world-model-intuition/model.gnn.md) · [section.yaml](M19_world-model-intuition/section.yaml) |
| 20 | [M20](M20_ai-mathematical-modeling/README.md) | Model-Formulation Search Loop | AI-assisted mathematical modeling | Tim Roughgarden | Frontier | Life, Reengineered | 2 / 3 | PASS | [model.gnn.md](M20_ai-mathematical-modeling/model.gnn.md) · [section.yaml](M20_ai-mathematical-modeling/section.yaml) |
| 21 | [M21](M21_scientific-paradigm-cracks/README.md) | Anomaly-Replication Paradigm Probe | Cracks in the scientific paradigm begin to show | Tom Hollands | New Media | Life, Reengineered | 2 / 3 | PASS | [model.gnn.md](M21_scientific-paradigm-cracks/model.gnn.md) · [section.yaml](M21_scientific-paradigm-cracks/section.yaml) |
| 22 | [M22](M22_cyber-stack-rebuilt-efficacy/README.md) | Continuous-Efficacy Defense Stack | The cyber stack (finally) gets rebuilt for efficacy | Stephenie Zhang | Growth | Trust Under Fire | 2 / 3 | PASS | [model.gnn.md](M22_cyber-stack-rebuilt-efficacy/model.gnn.md) · [section.yaml](M22_cyber-stack-rebuilt-efficacy/section.yaml) |
| 23 | [M23](M23_ai-safety-becomes-security/README.md) | Containment-and-Monitor Gate | AI Safety becomes AI Security | Owen Colby | Infrastructure | Trust Under Fire | 3 / 3 | PASS | [model.gnn.md](M23_ai-safety-becomes-security/model.gnn.md) · [section.yaml](M23_ai-safety-becomes-security/section.yaml) |
| 24 | [M24](M24_security-new-moat/README.md) | Trust-Moat Investment Game | Security is the New Moat | Joel de la Garza | Information Security | Trust Under Fire | 2 / 3 | PASS | [model.gnn.md](M24_security-new-moat/model.gnn.md) · [section.yaml](M24_security-new-moat/section.yaml) |
| 25 | [M25](M25_models-rebuild-software/README.md) | Specification-First Software Rebuild | The models that broke our software will rebuild it | Dan Boneh, Ittai Abraham | Frontier | Trust Under Fire | 3 / 3 | PASS | [model.gnn.md](M25_models-rebuild-software/model.gnn.md) · [section.yaml](M25_models-rebuild-software/section.yaml) |
| 26 | [M26](M26_cryptography-built-for-change/README.md) | Crypto-Agility Upgrade Planner | Cryptography gets built for change | Ittai Abraham, Justin Thaler | Frontier | Trust Under Fire | 3 / 3 | PASS | [model.gnn.md](M26_cryptography-built-for-change/model.gnn.md) · [section.yaml](M26_cryptography-built-for-change/section.yaml) |
| 27 | [M27](M27_ai-native-programming-verification/README.md) | Spec-Led Verification Workflow | AI-native programming changes how we design and verify software (but leave more room for human programmers) | Joachim Neu | Frontier | Trust Under Fire | 2 / 3 | PASS | [model.gnn.md](M27_ai-native-programming-verification/model.gnn.md) · [section.yaml](M27_ai-native-programming-verification/section.yaml) |
| 28 | [M28](M28_make-agentic-hacking-costly/README.md) | Deception-Defense Cost Raiser | Making agentic hacking more costly | Matt Gleason | Frontier | Trust Under Fire | 2 / 3 | PASS | [model.gnn.md](M28_make-agentic-hacking-costly/model.gnn.md) · [section.yaml](M28_make-agentic-hacking-costly/section.yaml) |
| 29 | [M29](M29_billion-dollar-lemonade-stand/README.md) | AI-Native Student Venture Launch | The billion $ lemonade stand | Jonathan Lai | Speedrun | The New Founder Class | 2 / 3 | PASS | [model.gnn.md](M29_billion-dollar-lemonade-stand/model.gnn.md) · [section.yaml](M29_billion-dollar-lemonade-stand/section.yaml) |
| 30 | [M30](M30_specialists-win-ai-native/README.md) | Spiky-Specialist Team Assembly | Why specialists will win in AI-native startups | Tom Hammer | Speedrun | The New Founder Class | 2 / 3 | PASS | [model.gnn.md](M30_specialists-win-ai-native/model.gnn.md) · [section.yaml](M30_specialists-win-ai-native/section.yaml) |
| 31 | [M31](M31_build-with-them/README.md) | Design-Partner Discovery Loop | Build with them, not for them | Marcus Segal | Speedrun | The New Founder Class | 2 / 3 | PASS | [model.gnn.md](M31_build-with-them/model.gnn.md) · [section.yaml](M31_build-with-them/section.yaml) |
| 32 | [M32](M32_agents-no-skin-in-game/README.md) | Accountable-Cofounder Escalation | Your agents don’t have skin in the game | Emily Bennett | Speedrun | The New Founder Class | 2 / 3 | PASS | [model.gnn.md](M32_agents-no-skin-in-game/model.gnn.md) · [section.yaml](M32_agents-no-skin-in-game/section.yaml) |
| 33 | [M33](M33_fundraise-function-call/README.md) | Permissioned Seed-Round Matching | The fundraise becomes a function call | Andrew Lee | Speedrun | The New Founder Class | 2 / 3 | PASS | [model.gnn.md](M33_fundraise-function-call/model.gnn.md) · [section.yaml](M33_fundraise-function-call/section.yaml) |
| 34 | [M34](M34_revenue-new-pre-seed/README.md) | Traction-First Seed Screen | Revenue is the new pre-seed | Jacqueline Young | Speedrun | The New Founder Class | 2 / 3 | PASS | [model.gnn.md](M34_revenue-new-pre-seed/model.gnn.md) · [section.yaml](M34_revenue-new-pre-seed/section.yaml) |
| 35 | [M35](M35_dming-the-hiring-manager/README.md) | Hiring-Manager Honeypot | 2027 will be the year of “DMing the hiring manager" | Katie Shwartz | Ecosystem Growth | The New Founder Class | 2 / 3 | PASS | [model.gnn.md](M35_dming-the-hiring-manager/model.gnn.md) · [section.yaml](M35_dming-the-hiring-manager/section.yaml) |
| 36 | [M36](M36_hiring-signal-edit-history/README.md) | Revision-History Talent Signal | The hiring signal is in the edit history | Charlie Keinath | Frontier | The New Founder Class | 2 / 3 | PASS | [model.gnn.md](M36_hiring-signal-edit-history/model.gnn.md) · [section.yaml](M36_hiring-signal-edit-history/section.yaml) |
| 37 | [M37](M37_experiencemaxxing/README.md) | Experience-Seeking Consumer Choice | Experiencemaxxing | Alex Immerman | Growth | What We Buy, Watch, and Play | 2 / 3 | PASS | [model.gnn.md](M37_experiencemaxxing/model.gnn.md) · [section.yaml](M37_experiencemaxxing/section.yaml) |
| 38 | [M38](M38_imagination-to-products/README.md) | Imagine-to-Make Custom Product | From your imagination to real products almost instantly with AI | Josh Elman | Consumer | What We Buy, Watch, and Play | 2 / 3 | PASS | [model.gnn.md](M38_imagination-to-products/model.gnn.md) · [section.yaml](M38_imagination-to-products/section.yaml) |
| 39 | [M39](M39_proactive-commerce/README.md) | Pre-Intent Proactive Commerce | Agents and devices unlock ‘proactive commerce’: buy before you ask | Noah Levine | Frontier | What We Buy, Watch, and Play | 2 / 3 | PASS | [model.gnn.md](M39_proactive-commerce/model.gnn.md) · [section.yaml](M39_proactive-commerce/section.yaml) |
| 40 | [M40](M40_agentic-mechanism-design/README.md) | Agentic Marketplace Mechanism | Mechanism design by agents becomes real | Pranav Garimidi | Frontier | What We Buy, Watch, and Play | 2 / 3 | PASS | [model.gnn.md](M40_agentic-mechanism-design/model.gnn.md) · [section.yaml](M40_agentic-mechanism-design/section.yaml) |
| 41 | [M41](M41_tiny-social-network/README.md) | Tiny-Network Trust Filter | The rise of the tiny social network | Joshua Lu | Speedrun | What We Buy, Watch, and Play | 2 / 3 | PASS | [model.gnn.md](M41_tiny-social-network/model.gnn.md) · [section.yaml](M41_tiny-social-network/section.yaml) |
| 42 | [M42](M42_offline-world-online/README.md) | Conversational Offline Marketplace | AI will bring the rest of the offline world online | Kenan Saleh | Speedrun | What We Buy, Watch, and Play | 2 / 3 | PASS | [model.gnn.md](M42_offline-world-online/model.gnn.md) · [section.yaml](M42_offline-world-online/section.yaml) |
| 43 | [M43](M43_research-media-as-access/README.md) | Lab-to-Media Distribution Funnel | Research media as access | Steven Xiao | New Media | What We Buy, Watch, and Play | 3 / 3 | PASS | [model.gnn.md](M43_research-media-as-access/model.gnn.md) · [section.yaml](M43_research-media-as-access/section.yaml) |
| 44 | [M44](M44_new-media-gets-old/README.md) | Media-Cycle Position Tracker | New media gets old (and that’s a good thing) | Elena Burger | New Media | What We Buy, Watch, and Play | 3 / 3 | PASS | [model.gnn.md](M44_new-media-gets-old/model.gnn.md) · [section.yaml](M44_new-media-gets-old/section.yaml) |
| 45 | [M45](M45_vibe-coding-to-vibe-crafting/README.md) | Taste-Details Craft Loop | We move from vibe-coding to vibe-crafting | Robert Hackett | Frontier | What We Buy, Watch, and Play | 3 / 3 | PASS | [model.gnn.md](M45_vibe-coding-to-vibe-crafting/model.gnn.md) · [section.yaml](M45_vibe-coding-to-vibe-crafting/section.yaml) |
| 46 | [M46](M46_fourth-age-of-orality/README.md) | Voice-to-Writing Thought Loop | We’re entering the fourth age of orality | Tim Sullivan | Frontier | What We Buy, Watch, and Play | 3 / 3 | PASS | [model.gnn.md](M46_fourth-age-of-orality/model.gnn.md) · [section.yaml](M46_fourth-age-of-orality/section.yaml) |

## How to read an idea section

Each idea directory `ideas/Mxx_<slug>/` contains:

- `README.md` — generated overview of the contribution and its model (metadata,
  six-panel figure, Active Inference reading, idea and request, GNN model card,
  interoperability ports, evaluation signals, assumptions and limits, and the v2
  diagnostics). Generated from `section.yaml` plus `evidence/`; never hand-edit.
- `section.yaml` — structured source of truth for the idea and its model card,
  conforming to [`schema/section.schema.json`](../schema/section.schema.json) when
  complete, with frozen metadata from `corpus/ideas.yaml`.
- `model.gnn.md` — standalone GNN v1 categorical POMDP in canonical GNN sections.
  The numeric matrices and vectors (`A`, `B`, `C`, `D`, `E`) live only in this
  file; the README summarizes them qualitatively.
- Evidence — per-model matrices and rollouts live under `evidence/models/<code>/`,
  diagnostics under `evidence/active_inference/<code>.json`, and the baseline/refined
  corpus summaries at `evidence/baseline_v1_active_inference.json` and
  `evidence/active_inference_summary.json`. Generated READMEs copy diagnostic values
  from those files and describe them as illustrative model mechanics, not empirical
  results.

Reading order for a section: metadata (attribution and frozen identifiers) →
figure (six-panel generative model, belief updating, and diagnostics) →
"active inference reading" (inference problem, epistemic value, pragmatic value,
policy reading) → "idea and request" (thesis, request or prediction, verbatim
source excerpt, mechanism, bottleneck) → "GNN model" (decision maker, three hidden
states, three observations, three actions, preference/dynamics/prior, key tradeoff,
horizon) → "interoperability" (consumed and exposed signal ports) →
"evaluation signals" (what would support or count against the thesis if tested)
→ "assumptions and limits" → "active inference evidence (v2)" → evidence
paths.

See [`docs/architecture.md`](../docs/architecture.md) for the repository workflow,
[`docs/verification.md`](../docs/verification.md) for how artifacts are checked,
[`docs/active_inference_metrics.md`](../docs/active_inference_metrics.md) for the
diagnostics, [`docs/visualization.md`](../docs/visualization.md) for the figures,
[`docs/claims_and_limits.md`](../docs/claims_and_limits.md) for scope, and
[`docs/model_authoring.md`](../docs/model_authoring.md) for authoring guidance.
