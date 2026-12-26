# Claims and limits

## Short version

This repository contains **46 illustrative 3x3x3 categorical POMDP models**, one
for each contribution in a16z's *Big Ideas 2027* Parts 1 and 2. Each model is a
coarse formalization of the **decision structure** of one essay or request: who
decides, among which three actions, with which three observed signals and three
latent states, and under which qualitative tradeoff.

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
  (`section.yaml`), one standalone GNN model (`model.gnn.md`), and one generated
  overview (`README.md`).
- **A controlled family.** Every model uses the same canonical GNN v1 sections,
  the same 12 variables (`A`, `B`, `C`, `D`, `E`, `s`, `s_prime`, `o`, `u`, `π`,
  `G`, `t`), the same 11 connections, the same ontology mappings, and a
  `categorical_pomdp_3x3x3` interface: three hidden states, three observations,
  three actions. Only the semantics and illustrative parameter values differ.
- **Declared convention.** `B` is stored and declared as
  `action_next_state_previous_state` (action slices, rows = next states,
  columns = previous states), in both the `InitialParameterization` comment and
  `ModelParameters`. The convention is accepted by GNN strict validation and
  normalized by its PyMDP renderer.
- **Semantics live in `section.yaml`.** The structured section names the decision
  maker, gives indexed names and meanings for hidden states, observations, and
  actions, describes what `C` favors, how `B` encodes transitions, what `D` says
  about the initial state, the key tradeoff, the horizon, and the model's
  assumptions and limits.

## What validation establishes — and what it does not

The verification ladder is documented in `docs/verification.md`. Its rungs
establish different, bounded properties:

| Check | Establishes | Does not establish |
| --- | --- | --- |
| In-repo schema and semantic validator | `section.yaml` conforms to the JSON Schema; metadata matches the frozen corpus; `source.excerpt` is a verbatim substring of the source paragraphs; no placeholder tokens (`TODO`/`TBD`/`FIXME` or `{{...}}`) remain; duplicate YAML mapping keys are rejected; `model.gnn.md` has the canonical sections in order, the exact model name, matching horizon, declared B convention, required ontology keys, `A`–`E` definitions, and strictly valid 3x3x3 numeric parameters (finite non-negative probabilities, unit column sums, normalized `D`/`E`, finite `C`, correct B orientation). | That the live GNN parser accepts the file; that the illustrative numbers are calibrated or meaningful; that the interpretation is faithful or complete. |
| GNN `validate --strict` | The model is accepted by the live GNN pipeline under strict syntax and structural rules. | Empirical truth, forecast accuracy, calibration, or that the model uniquely or best represents the essay. |
| GNN extract → render → PyMDP rollout | The model extracts to the declared 3x3x3 canonical POMDP, renders to a PyMDP script, and the rendered script executes a rollout and produces simulable outputs. | That the illustrative priors are realistic; that the rollout says anything about the world; that outcomes generalize beyond the chosen parameterization. |
| Interoperability runner | Declared ports connect models into executable chains; coupled loops and autonomous baselines produce recorded outputs. | Economic validity, market forecasts, equilibrium behavior, causal effects, or policy efficacy. |
| Catalog check (`scripts/build_repo.py --check`) | Generated READMEs match what the generator would produce from the current corpus and sections. | Anything about model quality, validation status, or evidence; it checks generated documentation consistency only. |

**Triple Play and "runnable" are structural claims.** Extracting, rendering, and
running a GNN model show that the formalization is syntactically valid and
mechanically executable. Any number of different priors, state definitions, or
action semantics could pass the same checks. Passing validation is necessary for
a usable artifact, not evidence that an essay's claim is true.

**Green is not proof.** In particular:

- A validator run requested with `--gnn` fails (global error, `gnn_validation_ran:
  false`, nonzero exit) if the GNN CLI cannot be found; it does not print an
  overall pass. Only an explicit `--no-gnn` run skips GNN validation and can
  pass without the CLI. Unknown or empty `--codes` selections and
  `--only-existing` runs that validate zero ideas also fail. Read
  `evidence/validation.json` and check `gnn_validation_ran`, `global_errors`,
  per-idea errors, and the `gnn` fields.
- CI's unit-test job runs without `GNN_HOME` and tests repository logic only. The
  separate `gnn-validation` CI job is the one that invokes the live GNN pipeline.
- A generated README is a derived view of `section.yaml`; it asserts no results
  and is not evidence. Read the evidence files produced by actual runs.

## Interoperability: coupling and mechanism, not economic validity

Each section declares 1–3 `consumes` input ports and 1–3 `exposes` output ports,
each with a port name, a controlled `semantic_type` (`capability`, `risk`,
`trust`, `resource`, `evidence`, `coordination`, `market`, `attention`, `state`,
`option`, `outcome`, `information`), and a prose description. Interoperability
chains in `interop/` wire an upstream model's exposed decision signal to a
downstream model's consumed observation; the runner drives coupled belief-update
and action-selection loops and compares them with autonomous baselines.

Response rates, differences from baselines, or other comparative interop numbers
are **mechanism demonstrations**: they show that the declared interface transmits
signals and that coupling changes behavior in the recorded runs. They are **not**
evidence of economic validity. Specifically, they do not show that:

- the mapped markets, institutions, or incentives behave like three-state POMDPs;
- the port semantics or coupling rules correspond to real-world causal channels;
- coupled outcomes are economically sensible, welfare-improving, or predictive;
- any result would survive realistic data, alternative parameterizations,
  different chain topology, or external validation.

The 3-state interface and hand-authored coupling rules strongly shape what can
happen in a chain. Interoperability results should be read as properties of the
explicitly constructed model system, not of the industries or economies the
essays discuss.

## V2 refinement and v3 remediation: adaptive policy design is not empirical validation

The first-release (v1) corpus was formally valid but behaviorally passive: in the
seed-0 PyMDP rollouts, 30 of 46 models selected a single action at every timestep,
16 used two actions, and none used all three; only 7 of 46 passed the criteria that
later became the v2 design targets. The v2 pass redesigned the illustrative priors
and transitions of every model so that action suitability depends on the inferred
hidden state, added an explicit `active_inference` reading to each section, and
recomputed all evidence through the full GNN pipeline.

The v3 release began with four independent red-team audits of the v2 artifacts
(`docs/red_team_{science,code,paper,models}.md`). They found mathematical indexing
errors in model equations, narrative–math mismatches, exact matrix clones among
several Founder Class models, seed-0 fragility (only 33/46 models passed all five
seeds pre-remediation), validator/evidence fail-open paths, and presentation and
scholarship gaps. All 46 models were then remediated in eight batches; validation
and metrics were hardened; and multi-seed, sensitivity, belief-simplex, scale-free
payoff, interop-sensitivity, and worked-example analyses were added. The
finding-by-finding record is [`red_team_remediation.md`](red_team_remediation.md).

After v5.0.0 scholarship enrichment and generative-model refinement, the recorded
evidence shows:

- **Design seed (seed 0):** 46/46 models meet the recorded design criteria
  (`distinct_actions ≥ 2`, `max_action_share ≤ 0.80`, `preference_gain > 0`, EFE
  recomputation error ≤ 1e-2). 27 models use all three actions and 19 use two; mean
  normalized action entropy is 0.761, mean max single-action share 0.553, mean
  preference gain 0.658, mean chosen expected utility 0.510, mean chosen state
  information gain 0.223, mean belief-entropy reduction −0.155; maximum EFE
  recomputation error is 3.51 × 10⁻⁷.
- **Generative-model diversity (descriptive):** all 46 `A` matrices are distinct;
  across 1,035 model pairs the minimum pairwise `max(|ΔA|,|ΔB|)` is 0.18 and the
  median is 0.48 (no identical matrix pairs). Seed-0 rollouts yield 46 distinct
  observation traces, 46 distinct action traces, 46 distinct action+observation
  traces, and 31 distinct action-count profiles. Every section also carries the
  schema-required structured `scholarship` rationale block.
- **Multi-seed robustness (seeds 0–4):** 230/230 model-seed runs meet the recorded
  criteria; all 46 models pass every seed. Before v3 remediation the same analysis
  passed 208/230 model-seed runs and 33/46 models across all seeds.
- **One-factor sensitivity (seed 0):** of 184 recorded-criteria checks across 46
  models per condition, 184 pass at baseline; 183 under `c_scale_0.5` (45/46 models
  preserve all criteria), 184 under `c_scale_1.5` (46/46), 183 under
  `b_mix_uniform_0.2` (45/46), 177 under `a_mix_uniform_0.2` (40/46), 182 under
  `d_mix_uniform_0.3` (44/46), 183 under `gamma_8` (45/46), and 184 under `gamma_32`
  (46/46). No condition loses an EFE-consistency check.
- **Scale-free payoff:** normalized preference gain `PG/(max C − min C)` moves from
  0.253 (v1) to 0.147 (v5.0.0), with paired 95% bootstrap CI [−0.128, −0.081] and 3
  models up / 43 down; quantile chosen EU moves from 0.741 to 0.591 (CI [−0.172,
  −0.129]; 0 up / 46 down). The raw preference-gain drop (1.128 → 0.658, −0.471 nats)
  decomposes into 99.7% within-model normalized change and 0.3% `C`-range scaling
  (Shapley `C`-scale share −0.3%).
- **Belief-simplex state contingency:** on a 21×21 simplex grid (231 beliefs,
  step 0.05), 0 tie points occur; 35 models have three EFE-optimal actions and 11
  have two; no model has a single effective optimal action; every action observed at
  seed 0 is grid-optimal (mean observed-actions grid-optimal fraction 1.000), while
  8 models leave at least one grid-optimal action unexercised at seed 0 (mean
  grid-optimal observed fraction 0.942) and 11 other two-action models leave a
  never-policy-optimal action unused.
- **Interoperability:** 11 chains, 63 edges, coverage 46/46 by construction; default
  mean edge response rate 0.091518 (min 0.005208, max 0.239583); across alternate
  seed blocks and horizons (T = 12/24/48), condition means span 0.0845–0.0961 with
  chain-rank correlations 0.85–0.95; all edges stay strictly in (0,1) in four
  conditions and the short horizon (T=12) has 1 zero-response edge.

All comparisons across versions or seeds are descriptive summaries of the committed
evidence sets (`evidence/baseline_v1_active_inference.json`,
`evidence/active_inference_summary.json`, `evidence/robustness_summary.json`,
`evidence/state_contingency_summary.json`, `evidence/normalized_metrics_summary.json`,
`evidence/interop_sensitivity.json`), not confirmatory hypothesis tests.

The following limits still follow directly:

- **Thresholds are design targets chosen after observing v1, and v3/v4/v5
  remediation passes used held-out-seed diagnostics.** The 230/230 multi-seed pass
  rate is a property of the remediated artifact family, not evidence that arbitrary
  authored models would pass or that the criteria are the right scientific criteria.
  The gate-independent simplex diagnostics are reported alongside the criteria
  because passing a self-chosen bar is vulnerable to Goodhart effects.
- **Balanced adaptivity trades single-minded payoff for flexibility.** Mean chosen
  expected utility and mean preference gain are lower than in v1, while action
  diversity is higher and chosen information gain is about flat (0.218 → 0.223,
  paired CI [−0.019, 0.029]). 19 models legitimately use two actions at seed 0: in
  11 the unused action is never policy-optimal on the grid (an explicitly documented
  dominated foil), and in 8 it is grid-optimal somewhere but unexercised; using all
  three actions is not a corpus-wide requirement. Mean belief entropy does not
  systematically fall (seed-0 mean reduction −0.155), so belief convergence is not
  treated as a success gate.
- **Evidence is real, but it is evidence about the model system only.** The
  decomposition `neg-EFE = EU + state-IG` is recomputed from the GNN matrices and
  PyMDP posterior beliefs and checked against PyMDP's reported values (maximum
  absolute error 3.51 × 10⁻⁷ at seed 0; all 46 t = 0 worked examples agree within
  1e-5, max neg-EFE error 3.04 × 10⁻⁷ and max policy-posterior error 5.89 × 10⁻⁷;
  all 46 t = 1 belief updates match PyMDP to max |Δq1| 8.89 × 10⁻⁸). That
  establishes implementation and bookkeeping consistency, not that the illustrative
  priors, state definitions, or causal channels correspond to any real market,
  technology, or policy.
- **Distinct traces, not independent dynamics.** All 46 `A` matrices and all 46
  seed-0 action+observation traces are distinct (minimum pairwise
  `max(|ΔA|,|ΔB|) = 0.18`, median 0.48, no identical pairs; 31 action-count
  profiles), but the models still share the fixed 3×3×3 interface and vocabulary;
  heterogeneity of authored matrices and structured scholarship is not empirical
  validation.

The 49 main figures under `manuscript/figures/` (300 dpi PNGs plus vector PDF
companions in `models_pdf/` and `pdf/`, 98 files) visualize the matrices, belief
updating, chosen EU/IG, action histograms, and diagnostics directly from
committed evidence. The 47 full-page graphical abstract plates (cover on PDF
page 1 plus one plate per idea on pages 2–47; 300 dpi PNG + vector PDF in
`manuscript/figures/graphical_abstract_cover.*` and `figures/abstracts/`, 94
files) summarize each idea, its formal model, worked t=0 decision, and v3
evidence summary on one print-legible page; see `docs/graphical_abstracts.md`.
Together they make the model mechanics auditable and are not empirical plots
or forecasts.

## Source fidelity, attribution, and non-endorsement

- **Sources.** The corpus archives a16z's *Big Ideas 2027: Part 1* (21 ideas) and
  *Part 2* (25 ideas), both published 2026-12-16; raw snapshots were retrieved
  2026-12-24 and frozen under `corpus/sources/`. The independent audit in
  `docs/corpus_audit.md` checks contribution structure, metadata, and archive
  integrity.
- **Frozen metadata.** Codes, numbers, slugs, titles, planned model names,
  contributors, teams, sections, and source URLs/anchors/headings come from the
  corpus and are checked against it. Excerpts in `section.yaml` are verified to
  be verbatim substrings of the extracted source paragraphs; they are quotations
  from the source, not project claims.
- **Attribution.** The ideas, titles, and quoted text remain the work of the
  named a16z contributors and publisher. Archived source text is included only as
  cited research input and is not relicensed by this project (see `NOTICE` and
  `corpus/README.md`). Project code and GNN specifications are Apache-2.0; project
  prose and documentation are CC BY 4.0.
- **No endorsement or affiliation.** This is an Active Inference Institute
  project. It is not affiliated with, sponsored by, or endorsed by Andreessen
  Horowitz or any named contributor. Contributors did not review or approve these
  models. Model names, state/observation/action choices, parameter values, and
  interpretations are the project's own; do not cite them as a16z positions or
  forecasts.
- **Interpretation risk.** Each model selects one decision maker, three states,
  three observations, and three actions from an essay that may contain several
  mechanisms, caveats, or actors. Errors of interpretation or simplification are
  the project's, not the source authors'. The source excerpt and the idea's
  `assumptions_and_limits` should be read alongside the model card.

## Tradeoffs of the fixed 3-state family

Fixing three hidden states, three observations, and three actions across all 46
models buys comparability and shared tooling at a deliberate cost in
expressiveness.

| Design choice | What it buys | What it costs |
| --- | --- | --- |
| Exactly 3 hidden states, 3 observations, 3 actions | Comparable models across 46 heterogeneous essays; one shared GNN section inventory and ontology; simple typed interoperability ports; fast validation/rendering/rollouts. | Coarse granularity. Continuous quantities, rates, delays, memory, heterogeneity, and multi-agent structure are collapsed or omitted; distinct levers are often merged into one action. Many different 3-state encodings exist for any essay, and the chosen one is a modeling judgment. |
| Fixed 12 variables, 11 connections, 12 ontology mappings | Uniform GNN structure; every model goes through the same strict validation and renderer; uniform matrix shapes. | No extra latent variables, hierarchical states, continuous observations, or arbitrary graph structure; the Markov assumption is imposed; preference is a log-prior over only three observations. |
| Declared `action_next_state_previous_state` tensor order | Consistent B orientation across models, accepted by GNN strict validation and correctly normalized by the PyMDP renderer. | Readers used to another orientation must rely on the explicit comment and `ModelParameters` declaration; the convention is non-default and easy to misread if the declaration is ignored. |
| Explicit illustrative priors for `A`, `B`, `C`, `D`, `E` | Transparent, inspectable, and reproducible without pretending to empirical precision; values can be tied to qualitative claims in the essay. | Not estimated or elicited; no calibration, uncertainty quantification, or empirical grounding. Rollout statistics are consequences of chosen priors, not evidence about the thesis. |
| Short discrete horizon (observed 10–20 steps; median 12; design allowance 5–40) | Tractable seeded rollouts and traceable belief/policy dynamics. | Arbitrary time scaling; no calibrated discounting or long-run equilibrium; results depend on horizon choice. |
| 1–3 consumes and 1–3 exposes ports per model with 12 semantic types | Simple, human-readable, typed coupling vocabulary; enables cross-model chains. | Cannot express rich protocols, message payloads, delays, feedback beyond chain wiring, or nuanced institutional interfaces; port choices are coarse and author-defined. |
| One model per essay | Complete coverage of the frozen 46 contributions with comparable depth. | Breadth over depth: an essay with multiple distinct decision problems is represented by one selected decision structure, not a suite. |

The appropriate reading is **comparative and structural**: within this controlled
toy family, models can be inspected, validated, rendered, and composed to study
formalization choices and coupling behavior. They should not be read as
quantitative forecasts or as empirical evidence about the a16z Big Ideas 2027
theses.

## Practical reading rules

1. Read a model's `section.yaml` (or generated `README.md`) for the decision
   structure, source excerpt, and explicit limits, and read `model.gnn.md` for the
   actual numeric priors.
2. Read `evidence/validation.json` for authoritative validation status, including
   whether GNN validation actually ran, and `evidence/models/<code>/summary.json`
   for real per-model run outputs.
3. Read `evidence/README.md` before quoting any simulation field: conventions
   matter (for example, `mean_neg_efe` is the mean of PyMDP's historical
   `expected_free_energy` key, which holds negative expected free energy, not
   EFE), and bitwise determinism across JAX/PyMDP versions is not claimed.
4. Treat interoperability response differences as demonstrations of declared
   coupling mechanics, not economic forecasts.
5. When a claim matters, rerun the relevant rung of the verification ladder
   (`docs/verification.md`) and compare the produced evidence rather than relying
   on a green check alone.
