# Claims and limits

## Short version

This repository contains **46 illustrative factored categorical POMDP models**, one
for each contribution in a16z's *Big Ideas 2027* Parts 1 and 2. Since version
6.0.0 each model is a custom **two-state-factor** factored categorical POMDP with
two to four observation modalities, two to four actions, bespoke situation
elements, and joint state and observation spaces bounded at twelve. Each model is
a compact formalization of the **decision structure** of one essay or request: who
decides, among which actions, with which observed signals and latent factors, and
under which qualitative tradeoff.

The models are **not empirical tests, forecasts, fitted models, or investment
advice**. They do not estimate whether an a16z prediction will come true. Matrix
values are explicit **illustrative priors** chosen by an author to encode the
essay's qualitative claims; they are not measured, elicited, or fitted numbers.

Validation, rendering, execution, and interoperability results establish that the
artifacts are **well-formed, consistent, and runnable**, and that the declared
coupling mechanism transmits signals between models. They do **not** establish the
truth, likelihood, or economic validity of any a16z prediction. Authoritative
validation status lives in `evidence/validation.json`; per-model run outputs live
in `evidence/models/<code>/summary.json`. No validation count is asserted in this
document.

## What the models are

- **One model per frozen contribution.** `corpus/ideas.yaml` fixes 46 codes
  (`M01`–`M46`), their publication order, slugs, model names, attribution, and
  source metadata. Each idea directory holds one structured section
  (`section.yaml`, schema version 2.0), one standalone factored GNN model
  (`model.gnn.md`, `GNNSection = ActInfFactored`), and one generated overview
  (`README.md`).
- **A controlled-but-heterogeneous family.** Every model uses the same canonical
  GNN v1 section inventory and the same factored parameter contract: exactly two
  named state factors `s_f` (2–4 custom levels each), two to four named
  observation modalities `o_m` (2–4 custom levels each), one control factor `u`
  with 2–4 actions, factorized likelihoods `A_m` (shape `[obs, f0, f1]`),
  action-conditioned factor transitions `B_f` (or one 2D block for uncontrolled
  factors), modality log-preferences `C_m`, factor priors `D_f`, and habit prior
  `E`. Joint state and observation spaces are bounded at twelve. Each section also
  records 4–8 bespoke `custom_elements` mapping domain actors, mechanisms,
  signals, levers, constraints, thresholds, feedbacks, failure modes,
  institutions, instruments, resources, or incentives onto the factorized model.
- **Declared convention.** Controlled transitions are stored and declared as
  `action_next_state_previous_state` (action slices, rows = next factor levels,
  columns = previous factor levels), in both the `InitialParameterization` comment
  and per-factor `b_tensor_order_<suffix>` entries in `ModelParameters`. The
  convention is accepted by GNN strict validation and normalized by its PyMDP
  renderer; the repository composes the factorized parameters into joint arrays
  for simulation diagnostics and interoperability.
- **Semantics live in `section.yaml`.** The structured section names the decision
  maker, gives indexed names, GNN names, sizes, custom levels, and meanings for
  state factors and observation modalities, names actions, describes what the
  modality preferences favor, how factor transitions encode mechanisms, what
  factor priors say, the habit prior, the key tradeoff, the horizon, custom
  situation elements, scholarship rationale, interoperability ports, evaluation
  signals, and assumptions and limits.

## What validation establishes — and what it does not

The verification ladder is documented in `docs/verification.md`. Its rungs
establish different, bounded properties:

| Check | Establishes | Does not establish |
| --- | --- | --- |
| In-repo schema and semantic validator | `section.yaml` conforms to schema 2.0; metadata matches the frozen corpus; `source.excerpt` is a verbatim substring of the source paragraphs; no placeholder tokens (`TODO`/`TBD`/`FIXME` or `{{...}}`) remain; duplicate YAML mapping keys are rejected; `model.gnn.md` has the canonical sections in order, the exact model name, matching horizon, declared per-factor tensor order, required ontology keys, suffix-paired factorized `A_m`/`B_f`/`C_m`/`D_f`/`E` definitions, and strictly valid composed joint numeric parameters (finite non-negative probabilities, unit sums, normalized priors/habit, finite preferences, correct orientation). | That the live GNN parser accepts the file; that the illustrative numbers are calibrated or meaningful; that the interpretation is faithful or complete. |
| GNN `validate --strict` | The model is accepted by the live GNN pipeline under strict syntax and structural rules. | Empirical truth, forecast accuracy, calibration, or that the model uniquely or best represents the essay. |
| GNN extract → render → PyMDP rollout | The model extracts its factorized parameters, composes joint matrices, renders to a PyMDP script, and the rendered script executes a rollout and produces simulable outputs. | That the illustrative priors are realistic; that the rollout says anything about the world; that outcomes generalize beyond the chosen parameterization. |
| Interoperability runner | Declared ports connect models into executable chains; coupled loops and autonomous baselines produce recorded outputs (with legacy three-slot mappings projected deterministically onto factored action counts and joint observations). | Economic validity, market forecasts, equilibrium behavior, causal effects, or policy efficacy. |
| Catalog check (`scripts/build_repo.py --check`) | Generated READMEs match what the generator would produce from the current corpus and sections. | Anything about model quality, validation status, or evidence; it checks generated documentation consistency only. |

**Triple Play and "runnable" are structural claims.** Extracting, rendering, and
executing a GNN model shows that its factorized parameters satisfy the notation
contract, compose consistently, and run under the recorded toolchain. It does not
make the model a faithful or calibrated model of the domain.

## Recorded evidence and its descriptive reading (v6.0.0)

The v3 remediation, v4.0.0 model-specific redesign, v5.0.0 scholarship enrichment,
and v6.0.0 factored architecture pass all used the same committed evidence
pipeline. After the v6.0.0 conversion, the recorded evidence shows:

- **Design seed (seed 0):** 46/46 models meet the recorded design criteria
  (`distinct_actions ≥ 2`, `max_action_share ≤ 0.80`, `preference_gain > 0`, EFE
  recomputation error ≤ 1e-2). Distinct-action histogram: 0 models use 1 action,
  19 use 2, 26 use 3, and 1 uses 4; mean distinct actions is 2.609; mean
  normalized action entropy is 0.705; mean max single-action share is 0.567;
  mean preference gain is +1.026; mean chosen expected utility is +0.712; mean
  chosen state information gain is +0.321; mean belief-entropy reduction is
  +0.007; maximum EFE recomputation error is 4.99 × 10⁻⁷.
- **Factored architecture (descriptive):** 22 models have 6 joint states, 2 have 8,
  and 22 have 12; 38 models have 2 observation modalities and 8 have 3; 38 have 6
  joint observations and 8 have 12; 30 models have 3 actions and 16 have 4; 35
  models have 6 custom elements and 11 have 7. All 46 seed-0 action+observation
  traces are distinct (45 distinct observation traces, 46 distinct action traces,
  27 action-count profiles); the minimum pairwise `max(|ΔA|,|ΔB|)` is 0.165 and
  the median is 1.0 across models with heterogeneous dimensions. Every section
  carries the schema-required structured `scholarship` rationale block and custom
  elements.
- **Multi-seed robustness (seeds 0–4):** 230/230 model-seed runs meet the recorded
  criteria; all 46 models pass every seed; the all-run distinct-action histogram
  is 0/112/113/5 for 1/2/3/4 actions.
- **One-factor sensitivity (seed 0):** of 184 recorded-criteria checks across 46
  models per condition, 184 pass at baseline; 181 under `c_scale_0.5` (43/46
  models preserve all criteria), 184 under `c_scale_1.5` (46/46), 183 under
  `b_mix_uniform_0.2` (45/46), 179 under `a_mix_uniform_0.2` (41/46), 182 under
  `d_mix_uniform_0.3` (44/46), 183 under `gamma_8` (45/46), and 184 under
  `gamma_32` (46/46). No condition loses an EFE-consistency check.
- **Scale-free payoff:** normalized preference gain `PG/(max C − min C)` moves
  from 0.253 (v1) to 0.182 (v6.0.0), with paired 95% bootstrap CI [−0.090,
  −0.051] and 6 models up / 40 down; quantile chosen EU moves from 0.741 to
  0.603 (CI [−0.156, −0.120]; 1 up / 45 down). Mean chosen EU is 1.097 → 0.712;
  raw preference gain is 1.128 → 1.026; mean chosen information gain rose from
  0.218 to 0.321. The exploratory decomposition of the raw preference-gain
  change (−0.103 nats) separates within-model normalized change (−0.321) from
  `C`-range scaling (+0.219; Shapley `C`-scale +0.253).
- **Belief-simplex state contingency:** on the 231-point belief diagnostic, no
  model has a single effective optimal action; policy-optimal action-count
  histogram is 0/15/24/7 for 1/2/3/4 actions (mean 2.83; mean simplex entropy
  0.516); best-IG histogram is 0/4/30/12. Every observed seed-0 action is
  grid-optimal somewhere (mean grid-optimal observed fraction 0.938); 10 models
  leave at least one grid-optimal action unexercised at seed 0 and 30 leave at
  least one available action unused.
- **Interoperability:** 11 chains, 63 edges, coverage 46/46 by construction;
  default mean edge response rate 0.1066 (min 0.0365, max 0.2031); across
  alternate seed blocks and horizons (T = 12/24/48), condition means span
  0.1035–0.1115 with chain-rank correlations 0.818–0.900; degenerate edges are 0
  in default, seed-block, and long-horizon conditions, and 1 at T=12.

All comparisons across versions or seeds are descriptive summaries of the committed
evidence sets (`evidence/baseline_v1_active_inference.json`,
`evidence/active_inference_summary.json`, `evidence/robustness_summary.json`,
`evidence/state_contingency_summary.json`, `evidence/normalized_metrics_summary.json`,
`evidence/interop_sensitivity.json`), not confirmatory hypothesis tests.

The following limits still follow directly:

- **Thresholds are design targets chosen after observing v1, and the v3/v4/v5/v6
  passes used held-out-seed diagnostics.** The 230/230 multi-seed pass rate is a
  property of the remediated artifact family, not evidence that arbitrary authored
  models would pass or that the criteria are the right scientific criteria.
  The gate-independent simplex diagnostics are reported alongside the criteria
  because passing a self-chosen bar is vulnerable to Goodhart effects.
- **Balanced adaptivity trades single-minded payoff for flexibility.** Mean chosen
  expected utility and raw preference gain are lower than in v1, while action
  diversity and chosen information gain are higher. At seed 0, 19 models use two
  actions, 26 use three, and 1 uses four; 30 models leave at least one available
  action unused, of which 10 leave a grid-optimal action unexercised. Mean belief
  entropy does not systematically fall (seed-0 mean reduction +0.007), so belief
  convergence is not treated as a success gate.
- **Evidence is real, but it is evidence about the model system only.** The
  decomposition `neg-EFE = EU + state-IG` is recomputed from the composed matrices
  and PyMDP posterior beliefs and checked against PyMDP's reported values (maximum
  absolute error 4.99 × 10⁻⁷ at seed 0; all 46 t = 0 worked examples agree within
  1e-5, max neg-EFE error 4.07 × 10⁻⁷, max policy-posterior error 1.26 × 10⁻⁶,
  max t=1 belief error 1.06 × 10⁻⁷). That establishes implementation and
  bookkeeping consistency, not that the illustrative priors, factor levels, or
  causal channels correspond to any real market, technology, or policy.
- **Distinct traces, not independent dynamics.** All 46 seed-0 action+observation
  traces are distinct (45 distinct observation traces, 46 distinct action traces,
  27 action-count profiles) and minimum pairwise `max(|ΔA|,|ΔB|)` is 0.165, but
  the models still share a bounded two-state-factor contract and vocabulary;
  heterogeneity of authored matrices, custom elements, and structured scholarship
  is not empirical validation.

The 49 main figures under `manuscript/figures/` (300 dpi PNGs plus vector PDF
companions in `models_pdf/` and `pdf/`, 98 files) visualize the composed joint
matrices, belief updating, chosen EU/IG, action histograms, and diagnostics
directly from committed evidence. The 47 full-page graphical abstract plates
(cover on PDF page 1 plus one plate per idea on pages 2–47; 300 dpi PNG + vector
PDF in `manuscript/figures/graphical_abstract_cover.*` and
`figures/abstracts/`, 94 files) summarize each idea, its factored model, worked
t=0 decision, and benchmark diagnostics. They are communication devices, not
empirical plots or fitted distributions.
