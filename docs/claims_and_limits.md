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

## V2 Active Inference refinement: adaptive policy design is not empirical validation

The first-release (v1) corpus was formally valid but behaviorally passive: in the
seed-0 PyMDP rollouts, 30 of 46 models selected a single action at every timestep,
16 used two actions, and none used all three; only 7 of 46 passed the v2 Active
Inference gates (which did not yet exist as design targets). The v2 pass redesigned
the illustrative priors and transitions of every model so that action suitability
depends on the inferred hidden state, added an explicit `active_inference` reading to
each section, and recomputed all evidence through the full GNN pipeline. It also
resolved the v1 feature in which many models' transitions made one action dominate
in every state.

After refinement, all 46 models pass the gates (distinct actions ≥ 2, maximum
single-action share ≤ 0.80, preference gain > 0, EFE recomputation error ≤ 1e-2):
26 models use two actions and 20 use all three. Mean normalized action entropy rises
from 0.154 to 0.743, mean chosen expected utility falls from 1.097 to 0.662, mean
chosen state information gain rises from 0.218 to 0.293, mean preference gain falls
from 1.128 to 0.841, and mean belief-entropy reduction moves from +0.170 to −0.023.
These comparisons are descriptive summaries of the two committed evidence sets
(`evidence/baseline_v1_active_inference.json`, `evidence/active_inference_summary.json`),
not a hypothesis test.

Three limits follow directly:

- **Thresholds are design targets chosen after observing v1.** Passing them shows
  that the refined models exhibit adaptive, preference-improving, information-sensitive
  action selection under the stated priors. It does not show that the thresholds are
  the right scientific criteria or that the models are empirically calibrated.
  Passing a self-chosen bar is vulnerable to Goodhart effects; the tables and
  per-model diagnostics expose the underlying numbers rather than only a pass badge.
- **Balanced adaptivity trades single-minded payoff for flexibility.** Mean chosen
  expected utility and mean preference gain are lower in v2 than in v1, while
  information gain and action diversity are higher. Some models (e.g., the Founder
  Class group) legitimately use two actions because a status-quo/shortcut action is
  deliberately dominated; using all three actions is a stretch goal, not a
  requirement. Mean belief entropy does not fall over the rollout; cycles, noisy
  observations, and re-triggering transitions can keep beliefs uncertain, so belief
  convergence is not treated as a success gate.
- **Evidence is real, but it is evidence about the model system only.** The
  decomposition `neg-EFE = EU + state-IG` is recomputed from the GNN matrices and
  PyMDP posterior beliefs and checked against PyMDP's reported values (maximum
  absolute error across 46 models: 4.95 × 10⁻⁷). That establishes implementation and
  bookkeeping consistency, not that the illustrative priors, state definitions, or
  causal channels correspond to any real market, technology, or policy.

The 49 figures under `manuscript/figures/` visualize the matrices, belief updating,
chosen EU/IG, action histograms, and diagnostics directly from committed evidence.
They make the model mechanics auditable and are not empirical plots or forecasts.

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
| Short discrete horizon (5–40 steps) | Tractable seeded rollouts and traceable belief/policy dynamics. | Arbitrary time scaling; no calibrated discounting or long-run equilibrium; results depend on horizon choice. |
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
