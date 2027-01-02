# Verification

This guide describes the verification ladder for `gnn-a16z-2027`: what each rung
runs, what it actually proves, and how it fails. The rungs go from cheap local
checks to live GNN pipeline runs, evidence collection, interoperability,
manuscript build, and generated-README drift checking.

Two rules apply throughout:

1. **Never run rendered scripts inside the GNN checkout.** Treat the external
   `Generalized_Notation_Notation` checkout as read-only; execute rendered PyMDP
   scripts in a clean temporary directory (or the staging directory managed by
   `scripts/collect_evidence.py`).
2. **Green is not proof.** A passing check establishes only the narrow property
   it tests. Read the outputs and evidence, especially `evidence/validation.json`
   and `evidence/models/<code>/summary.json`, and check which steps actually ran.

## Environment variables

The GNN repository is an external dependency and is never vendored here. Its
location can be supplied three ways (see `src/gnn_a16z_2027/gnn.py`):

| Variable | Purpose | Resolution behavior |
| --- | --- | --- |
| `GNN_HOME` | Path to a checkout of `ActiveInferenceInstitute/Generalized_Notation_Notation` whose `.venv` is installed. | `gnn` executable is looked for at `$GNN_HOME/.venv/bin/gnn` (or `$GNN_HOME/bin/gnn`); Python at `$GNN_HOME/.venv/bin/python`; project root is recognized when `$GNN_HOME/src/gnn` exists. |
| `GNN_BIN` | Explicit path to the `gnn` CLI executable. | Checked first when locating `gnn`; if Python is not otherwise configured, the sibling `python` next to `GNN_BIN` is tried. |
| `GNN_PYTHON` | Python interpreter that can import the GNN/PyMDP stack, used to execute rendered scripts. | Checked before `GNN_HOME` and the sibling of `GNN_BIN`. |

If neither `GNN_HOME` nor `GNN_BIN` is set, the wrapper falls back to `gnn` on
`PATH`. Unit tests (`tests` CI job) run without any of these variables; anything
that invokes the live GNN pipeline needs one of them.

Typical local setup:

```sh
uv sync --extra dev
export GNN_HOME=/path/to/Generalized_Notation_Notation
GNNBIN="$GNN_HOME/.venv/bin/gnn"
PY="$GNN_HOME/.venv/bin/python"
```

The CI `gnn-validation` job pins the GNN checkout to the full commit SHA
`7a3ac3293aa119456ed2262b798dc90c23cdb826` (GNN version `2026.12.16`), pins
`uv` 0.13.6 (required by GNN's `uv.toml`, `>=0.13.6,<0.14`), installs the frozen
GNN environment with `uv sync --frozen --python 3.14` inside the GNN checkout,
and runs `scripts/validate_repo.py --gnn --verbose` with the GNN venv Python.
Record or check the GNN commit/version when collecting evidence; a local checkout
at a different commit can behave differently.

## Ladder at a glance

| Rung | Command (from repository root) | Proves | Main failure modes |
| --- | --- | --- | --- |
| 1. Lint and unit tests | `uv run ruff check src scripts tests`; `uv run pytest` | Repository logic (validator, catalog, evidence helpers) works without `GNN_HOME`. | Missing dev dependencies; unit test failure; tests skip live-GNN checks when GNN is unavailable. Does not validate the models with GNN or execute rollouts. |
| 2. In-repo schema and semantic validator | `uv run python scripts/validate_repo.py --no-gnn --verbose` | Schema conformance, frozen metadata equality, verbatim excerpt, no placeholders, duplicate-key YAML rejection, local GNN text structure, and strict local A–E matrix/probability validation (shapes, finiteness, non-negativity, column sums, declared B convention). | Schema/metadata drift, paraphrased excerpt, leftover placeholders, duplicate YAML keys, wrong section order/name/horizon, invalid or unparsable matrices. Does not parse the model with the live GNN CLI. |
| 3. GNN strict validation | `"$GNNBIN" validate ideas/M01_cost-down-everything/model.gnn.md --strict --json`; `"$PY" scripts/validate_repo.py --gnn --verbose` | Live GNN syntax/structural compliance under `--strict`. | `GNN_HOME` unset or venv missing (error and nonzero exit with `gnn_validation_ran: false`; use `--no-gnn` for in-repo checks only); GNN version drift; strict parse errors. Does not establish truth or semantic quality. |
| 4. Extraction | `"$GNNBIN" extract ideas/M01_cost-down-everything/model.gnn.md --json`; collector | Model extracts factorized parameters and composes consistent joint shapes/cardinalities. | Extraction errors; wrong dimensions/shapes/counts. Structural only. |
| 5. Rendering | `"$GNNBIN" render ideas/M01_cost-down-everything/model.gnn.md --framework pymdp --json`; collector | Live renderer emits a PyMDP script artifact from the model. | Renderer errors, unsupported shapes, missing output. Artifact is not executed inside the GNN checkout. |
| 6. PyMDP simulation | `"$PY" scripts/collect_evidence.py --codes M01 --out-dir /tmp/evidence-M01 --verbose` | Rendered script executes a seeded rollout in a clean temp cwd and emits simulation outputs/evidence. | Wrong interpreter/imports, cwd inside GNN checkout, timeout, invalid outputs/NaNs. Rollout is not empirical evidence. |
| 7. Active Inference quality gates | `"$PY" scripts/score_active_inference.py --codes M01,M02 --thresholds` or `--all` | Real GNN parser + PyMDP rollout shows ≥2 actions, max single-action share ≤0.80, preference gain >0, and EU+IG recomputation matching PyMDP neg-EFE within 1e-2. | Single-action collapse, threshold misses, EFE convention/shape errors, GNN interpreter missing. Thresholds are design targets, not empirical truth. |
| 8. Active Inference analysis | `uv run python scripts/analyze_active_inference.py --label v2_refined --verbose` | Aggregates compact diagnostics into `evidence/active_inference_summary.json` and `evidence/active_inference/Mxx.json` from committed evidence, preserving `baseline_v1_active_inference.json`. | Missing evidence, stale summary, schema drift. Does not rerun simulations. |
| 9. Visualization build/check | `"$PY" scripts/build_visualizations.py --out-dir manuscript/figures`; `"$PY" scripts/build_visualizations.py --check` | Generates 46 six-panel model figures + 3 summary figures deterministically from matrices and simulation evidence; all 49 PNGs and 49 vector PDFs exist and are valid. | Missing matplotlib/NumPy, missing extracted/simulation evidence, stale/missing figures. Figures show illustrative mechanics only. |
| 9b. Graphical abstracts build/check | `"$PY" scripts/build_graphical_abstracts.py --verbose`; `"$PY" scripts/build_graphical_abstracts.py --check` | Generates the cover + 46 full-page idea graphical abstracts (47 plates = 94 PNG/PDF files) from committed evidence; checks PNG dimensions (1860×2556), signatures, and PDF headers/trailers. | Missing matplotlib/NumPy or evidence; stale/missing plates. Plates are communication devices, not new evidence. |
| 10. Interoperability runner | `"$PY" scripts/run_interop.py` (see `--help`) | Declared ports connect models into chains; coupled loops run and are compared with autonomous baselines; outputs recorded. | Missing/mismatched ports, missing evidence, skipped chains. Coupling mechanics only, not economic validity. |
| 11. Paper build | `"$PY" scripts/build_paper.py` (see `--help`) | IMRAD manuscript builds from all 46 sections, evidence, Active Inference analysis, interop results, 49 main figures, and 47 graphical abstract plates (cover + 46 ideas, pages 1–47); `--check` verifies inputs/outputs and manifest schema 2.1. | Missing toolchain, missing/stale evidence or figures, unresolved references, embedded-figure failures. A built PDF is not validation. |
| 12. Catalog drift gate | `uv run python scripts/build_repo.py --check --verbose` | 47 generated idea/catalog READMEs (including Active Inference evidence and figure links) match deterministic rendering from current sources. | Missing/stale READMEs after edits, unmarked hand-edited targets. Does not check model correctness or evidence. |
| 13. Release audit (release acceptance gate) | `uv run python scripts/audit_release.py [--root PATH] [--json]` (requires Poppler `pdfinfo`, `pdftotext`, `pdfimages`, `pdftohtml`) | Independent hash/value/invariant audit: strict YAML/JSON/schema/section validation, publication/DOI sidecar consistency, model↔extracted↔provenance↔rendered-script hashes, per-model↔aggregate summary equality, Active Inference/worked-example recomputation, robustness/state-contingency/normalized/interop internal consistency, 49 PNG + 49 vector-PDF figures and paper manifest input/output SHA-256, Markdown/HTML/TeX/PDF content/formalisms/red links/margins, and required docs/links/hygiene. | Any strict parse/schema/non-finite failure, placeholder, hash/provenance/manifest mismatch, recomputed metric mismatch, missing/removed file or doc, broken relative doc link, `hidelinks`/non-red links, margin/overflow failure, or missing Poppler tool. Exits nonzero with failing check details; should report 0 failing checks before handoff. Does not rerun GNN CLI/PyMDP or prove empirical validity. |

## Rung 1 — Lint and unit tests (no GNN needed)

```sh
uv sync --extra dev
uv run ruff check src scripts tests
uv run pytest
```

What it proves: the in-repo Python code (validator logic, evidence pipeline
helpers, deterministic catalog rendering, escaping, missing-section handling,
check mode) passes its unit tests and lint. These tests are hermetic and must pass
without `GNN_HOME`; tests that require the live GNN CLI or interpreter skip when
it is unavailable.

Failure modes: dependency or interpreter problems; a real logic regression in the
covered code. Passing tests do not mean the 46 models passed live GNN validation
or executed rollouts—that requires the later rungs. A skipped live-GNN test is not
a passed live-GNN test.

## Rung 2 — In-repo schema and semantic validator (no GNN)

```sh
uv run python scripts/validate_repo.py --no-gnn --codes M01 --verbose
uv run python scripts/validate_repo.py --no-gnn --verbose
```

What it proves: for selected codes (or all 46):

- `section.yaml` parses as YAML and validates against
  `schema/section.schema.json` (required fields, types, enums, ranges, port names,
  semantic types, horizon 5–40, triple indices 0,1,2).
- Frozen metadata matches `corpus/ideas.yaml`: code, number, slug, part, section,
  title, contributors, contributor team, `call_to_builders`, source URL, anchor,
  heading, and planned model name.
- `source.excerpt` is a verbatim substring (whitespace-normalized) of one of the
  idea's corpus paragraphs.
- No `TODO`/placeholder values remain.
- Local GNN text structure: `model.gnn.md` exists, has all 13 canonical sections in
  canonical order and no unexpected sections, `GNNSection = ActInfPOMDP`,
  `GNNVersionAndFlags = GNN v1`, `ModelName` matches the section, `Time` declares
  `Dynamic` with `ModelTimeHorizon` equal to the section horizon,
  `ModelParameters` declares `b_tensor_order: action_next_state_previous_state`
  and counts 3/3/3 plus matching timesteps, `ActInfOntologyAnnotation` has all 12
  required keys, and `InitialParameterization` defines `A`, `B`, `C`, `D`, `E`.
- The numeric parameters parse independently of the GNN CLI into the canonical
  factored and composed joint shapes: all entries are finite numbers, `A` and every `B[u]` slice are
  non-negative probabilities with columns summing to 1 (B rows are next states
  and columns are previous states), `D` and `E` are probability vectors summing
  to 1, and `C` is a finite length-3 log-preference vector (arbitrary real
  values; not normalized).
- In a full run: corpus has 46 ideas numbered 1–46 in order, no duplicate
  code/number/slug/model name, and idea directory inventory matches the corpus.

Failure modes: schema violations, metadata drift from corpus, paraphrased or
invented excerpts, leftover placeholders (case-insensitive `TODO`/`TBD`/`FIXME`
or `{{...}}` markers), duplicate YAML mapping keys, wrong section order/name/
horizon, or missing/malformed/invalid parameter blocks (including negative or
non-finite entries, out-of-range entries, non-unit column sums, or the wrong B
orientation). Unknown or empty `--codes` selections and `--only-existing` runs
that validate zero ideas are failures too. This rung does **not** run the live
GNN parser and does not establish that the illustrative numbers are calibrated
or meaningful. It is fast enough for batch authors during authoring.

## Rung 3 — Live GNN strict validation

Direct check of one model:

```sh
"$GNNBIN" validate ideas/M01_cost-down-everything/model.gnn.md --strict --json
```

Repository validator with GNN validation enabled (individual model, a subset, or
all 46):

```sh
"$PY" scripts/validate_repo.py --codes M01 --gnn --verbose
"$PY" scripts/validate_repo.py --gnn --verbose
```

What it proves: the live GNN CLI accepts the model under `--strict` (syntax,
canonical sections, variables/connections, declared B convention). The same
strict local matrix/probability validation used by `--no-gnn` also runs in this
mode before the GNN CLI is invoked. The validator records the GNN result per
idea in its JSON report (`ideas[code].gnn`: `ok`, `valid`, `compliance`,
variable/connection counts, error text) and prints `OK` only when every
requested check ran and passed. The machine-readable report can be written with
`--write-report <path>` or printed with `--json` (see `--help`).

Failure modes and caveats:

- If the GNN CLI cannot be found, `scripts/validate_repo.py --gnn` records a
  global error, sets `gnn_validation_ran: false`, prints `FAIL`, and exits
  nonzero. It never reports an overall pass. Only an explicit `--no-gnn` run
  skips GNN validation and can pass without the CLI; that report records
  `gnn_validation_ran: false` and is not a passed GNN validation.
- Unknown or empty `--codes` selections are errors (nonzero exit), not `OK 0/0`.
  With `--only-existing`, a selection whose ideas are all skipped fails because
  zero ideas were validated.
- A different GNN version/commit may accept or reject different syntax. Compare
  against the pinned CI commit and the GNN commit recorded in evidence provenance.
- Local model defects (missing sections, wrong variable syntax, undeclared or
  malformed conventions, bad connections) surface as `gnn validate --strict`
  failures and are reported per code.
- Passing strict validation does not show the model's interpretation is faithful
  or its illustrative priors are meaningful.

## Rung 4 — Extraction

Direct check of one model:

```sh
"$GNNBIN" extract ideas/M01_cost-down-everything/model.gnn.md --json
```

In the evidence pipeline, extraction is run for each model and recorded in
`evidence/models/<code>/extracted.json` (verbatim GNN envelope); the collector
checks that parsed cardinalities are 3/3/3 and that matrix shapes are consistent
(composed joint A, B, C, D, E after factored suffix-pair and shape checks) before rendering/executing. A model with
inconsistent parsed shapes/counts is marked failed and not executed.

What it proves: the GNN extractor can parse the model into its canonical POMDP
representation with the declared dimensions. Failure modes: extraction errors or
diagnostic error envelopes, wrong parsed counts/shapes, missing `model.gnn.md`.
Extraction success is structural and does not prove the numbers are calibrated or
the essay interpretation is correct.

## Rung 5 — Rendering to PyMDP

Direct check of one model:

```sh
"$GNNBIN" render ideas/M01_cost-down-everything/model.gnn.md --framework pymdp --json
```

The evidence collector runs rendering into a temporary render directory (not
inside the GNN checkout), copies the generated script to
`evidence/models/<code>/rendered_pymdp.py` (read-only), and records its SHA-256 in
`rendered_pymdp.py.sha256` and provenance. See `evidence/README.md` for the exact
layout.

What it proves: the live renderer accepts the extracted model and emits a PyMDP
script artifact. Failure modes: renderer errors/timeouts, unsupported variable
shapes, missing output artifact, failed JSON envelope. Rendering does not execute
the model and does not establish empirical validity.

## Rung 6 — PyMDP simulation (outside the GNN checkout)

The supported path for collecting real simulation evidence is the evidence
collector:

```sh
# Development: one model into a temporary output directory (do not commit partial runs)
"$PY" scripts/collect_evidence.py --codes M01 --out-dir /tmp/evidence-M01 --verbose

# Full repository evidence collection (requires all 46 model.gnn.md files)
"$PY" scripts/collect_evidence.py --out-dir evidence --verbose
```

Other documented collector options include `--skip-simulation`, `--only-existing`
(dev), `--keep-going`, `--workers`, and `--timeout`; see
`"$PY" scripts/collect_evidence.py --help` and `evidence/README.md`. Partial-run
outputs belong in a temporary `--out-dir`, never committed to `evidence/`.

What the collector does for each model (details in `evidence/README.md`):

1. `gnn validate <model> --strict --json` → `gnn_validation.json`.
2. `gnn extract <model> --json` → `extracted.json`, with cardinality/shape checks.
3. `gnn render <model> --framework pymdp --json --output <temp-dir>` →
   `render.json` + copied `rendered_pymdp.py` + SHA-256.
4. Executes the rendered script with GNN's Python in a **clean temporary working
   directory** with `GNN_PROJECT_ROOT` pointing at the GNN checkout and
   `JAX_PLATFORMS=cpu` (via `gnn.run_rendered_script`), then copies the simulation
   output to `simulation.json` and records `run.log`.
5. Writes per-model `summary.json`/`provenance.json` and aggregate
   `summary.json`, `validation.json`, and `report.md`.

If you execute a rendered artifact manually, use a fresh directory outside the
GNN checkout and an interpreter that has the GNN/PyMDP dependencies (for example
`GNN_PYTHON="$GNN_HOME/.venv/bin/python"`):

```sh
WORK="$(mktemp -d)"
(cd "$WORK" && "$GNN_PYTHON" /absolute/path/to/rendered_pymdp.py)
```

What it proves: the rendered model runs to completion with the GNN/PyMDP stack in
an isolated cwd and produces simulation output that passes the collector's schema
and belief-validity checks. Failure modes: wrong Python (missing `pymdp`/`jax`),
running inside the GNN checkout (pollutes the external repo and can collide with
its files), missing or invalid simulation output, runtime errors/timeouts,
invalid belief validation flags. Collector conventions matter when reading
numbers: see `evidence/README.md` (for example, `mean_neg_efe` is the mean under
PyMDP's historical `expected_free_energy` key and is not EFE; bitwise determinism
across JAX/PyMDP versions is not claimed). Rollout outputs are artifacts of
illustrative priors, not forecasts or empirical tests.

### Never run rendered scripts inside the GNN checkout

Rendered PyMDP scripts can write output directories, caches, and logs relative to
their working directory. Running them inside `GNN_HOME` can dirty or corrupt the
external checkout, collide with its own modules/config, and make provenance
ambiguous. Always set a clean working directory outside `GNN_HOME`:

- use `scripts/collect_evidence.py`, which renders in a temp directory and runs
  the script in a fresh temp cwd with `GNN_PROJECT_ROOT` set; or
- invoke the rendered script yourself from a temporary directory (`mktemp -d`)
  with `GNN_PYTHON`/`GNN_HOME` configured.

## Rung 7 — Interoperability runner

```sh
"$PY" scripts/run_interop.py
```

The interoperability entry point (named in the top-level README quick start; see
`"$PY" scripts/run_interop.py --help` for current options and output locations)
runs the chains defined under `interop/` (for example `interop/chains.yaml`),
wiring upstream `exposes` ports to downstream `consumes` ports, driving coupled
belief-update/action-selection loops, and comparing them with autonomous
baselines. Run outputs and comparisons are recorded under `evidence/` as written
by the runner; inspect those files rather than relying on the exit code.

What it proves: declared port names/semantic types connect compatible models, the
coupled runtime executes the chains, and recorded paired differences against
autonomous baselines show that the declared coupling changes model behavior.
Failure modes: unknown/mismatched ports, missing upstream evidence or model
outputs, malformed chain definitions, skipped/failed chains, stale chain
definitions relative to sections after edits.

Limits: interoperability response rates and baseline differences demonstrate
**coupling and mechanism**, not economic validity. They do not show that the
port mapping is economically meaningful, that coupled outcomes are realistic, or
that any real market/institution behaves like the toy chain. Read
`docs/claims_and_limits.md` before citing interop numbers.

## Rung 8 — Paper build

```sh
"$PY" scripts/build_paper.py
```

The paper entry point (named in the top-level README quick start; see
`"$PY" scripts/build_paper.py --help` for options) builds the IMRAD manuscript in
`manuscript/` (sources, LaTeX, PDF/HTML such as `manuscript/gnn-a16z-2027.pdf`)
from repository sources and evidence.

What it proves: the manuscript sources and supplied evidence/assets compile into
the rendered paper artifacts, with the expected model numbering/names and
references resolving. Failure modes: missing LaTeX/PDF toolchain or Python
packages, missing/stale evidence or figures, unresolved citations/references,
tables generated from absent or failed evidence. A built PDF is not a
verification of its claims: confirm that every number in the manuscript traces to
the current `evidence/` files (especially `evidence/validation.json` and
`evidence/models/<code>/summary.json`) and that provenance (GNN commit/version,
PyMDP version) matches the run you intend to report.

## Rung 9 — Catalog and README drift gate

```sh
uv run python scripts/build_repo.py --check --verbose
```

What it proves: every generated file (`ideas/README.md` and all
`ideas/Mxx_<slug>/README.md`) exists, is marked as generated, and is byte-identical
to what `scripts/build_repo.py` would generate from the current
`corpus/ideas.yaml` plus each complete `section.yaml`. It writes nothing; it exits
nonzero if any file is missing (`MISSING`), differs (`STALE`), or if an existing
target lacks the generated-file marker (refusing to overwrite a hand-written
file). `--verbose` lists every checked file as `OK`, `STALE`, or `MISSING`.

Regenerate deterministically (default requires all 46 complete sections):

```sh
uv run python scripts/build_repo.py --verbose
```

Development mode for partial checkouts:

```sh
uv run python scripts/build_repo.py --only-existing --verbose
```

`--only-existing` prints a warning listing skipped missing/incomplete sections and
marks them pending in `ideas/README.md`; it is for previewing during authoring and
partial outputs must not be committed. The full build overwrites generated files
only; `section.yaml` and `model.gnn.md` are never modified. Notice the builder also
accepts `--root PATH` for development/testing against a scratch copy (see
`--help`).

Failure modes: editing a `section.yaml` without regenerating its README; deleting
a generated README; hand-editing a generated README (check reports stale, build
refuses targets without the marker); corpus metadata changes that affect the index
table (counts, names, titles, contributors, team, section, links); incomplete
sections in default mode (by design, before full merge). The catalog check is a
documentation-consistency check only: it does not validate `section.yaml` against
the schema, parse `model.gnn.md`, or verify evidence.

## Release audit (release acceptance gate)

```sh
uv run python scripts/audit_release.py            # full audit on this checkout
uv run python scripts/audit_release.py --json     # machine-readable checks + summary
uv run python scripts/audit_release.py --root /path/to/copy
uv run --no-sync pytest tests/test_audit_release.py -o addopts="" -q
```

`scripts/audit_release.py` is intentionally independent of the builders. It fails
closed with a nonzero exit code and a per-check `[FAIL]` line (or JSON `summary`
counts) on any mismatch. The audit is importable (`audit_release.audit(root=...)`)
and the regression suite exercises tamper/staleness mutations on a hardlink-based
temporary copy of the repository.

What the audit checks (all 91 checks must pass on the integrated release):

- **Strict inputs and model contract:** `corpus/ideas.yaml` and every
  `section.yaml` load through the duplicate-key-rejecting YAML loader; JSON
  inputs reject `NaN`/`Infinity`/overflow via the hardened loader and an
  explicit finiteness walk. All 46 sections validate against
  `schema/section.schema.json` (Draft 2020-12), match frozen corpus metadata,
  carry verbatim source excerpts and complete `active_inference` readings, have
  no placeholders, pass in-repo GNN structure/matrix validation, and their parsed
  A–E matrices cross-check against `evidence/models/<code>/extracted.json`.
- **Evidence ↔ model ↔ provenance ↔ summary integrity:** each model file's
  current SHA-256 matches `provenance.json`; each `rendered_pymdp.py` matches its
  `.sha256`, provenance render/execution hashes, and render metadata; every
  per-model `summary.json` equals its `evidence/summary.json` entry exactly and
  derives its counts/means from `simulation.json`; aggregate counts derive from
  per-model entries; `evidence/validation.json` has 46/46 passed,
  `gnn_validation_ran: true`, no errors, and agrees with a fresh in-repo
  schema/metadata/GNN/matrix validation of all 46 models; `evidence/report.md`
  metadata and counts align with `summary.json`.
- **Active Inference, baseline, worked examples:** `active_inference_summary.json`
  is `v2_refined`, its source SHA matches `evidence/summary.json`, and compact
  metrics for all 46 models are recomputed with
  `active_inference.compute_metrics` from committed extracted matrices and
  simulated rollouts (counts, means, checks, gamma, EFE errors, per-model
  `active_inference/<code>.json` agreement). The frozen
  `baseline_v1_active_inference.json` keeps its documented v1 source hash,
  label, 46 models, and counts. All 46 `worked_examples/<code>.json` files
  recompute their t=0 predictions/EU/IG/neg-EFE/policy posterior from matrices
  and simulation beliefs; summary checks and maxima agree.
- **Robustness, state-contingency, normalized metrics:** multiseed per-seed /
  per-model / overall counts, histograms, mean/std/min/max and seed-0 equality
  against the official active summary; sensitivity baseline, seven
  perturbations, checks/deltas and summary derivations; paired analysis n=46
  means, signs, bootstrap CI shape, effect sizes, gate transitions and McNemar p;
  state-contingency simplex grid totals/fractions (231 points), histograms,
  flag lists, aggregates/groups and a full grid recomputation on four sample
  models; normalized metrics v1/v2 C ranges, normalized PG/EU quantiles,
  paired statistics and decomposition identities, with source SHA checks.
- **Interoperability:** 11 chains (6 section loops / 5 spanning), 63 edges,
  46/46 coverage, chain sequences/mappings matching `interop/chains.yaml`,
  per-edge `n_observations = len(seeds) * steps`, response rates and action
  counts recomputed from committed traces, summary mean/min/max recomputed from
  edge rates, and sensitivity default equality plus all five conditions, deltas,
  Spearman rank correlations, seed-block/horizon ranges and coverage.
- **Figures, graphical abstracts, manifest, and manuscript:** all 49 main PNGs
  (1860 px wide, valid signature/size) and 49 main vector PDFs exist, plus all 47
  full-page graphical abstract PNG plates (1860×2556 px; cover + 46 ideas) and
  47 vector PDF plates; `manuscript/generated/manifest.json` (schema 2.1,
  paper version 6.0) hashes exactly all 538 expected inputs (corpus,
  sections/models, evidence, narrative/support sources, 98 main figure files,
  and 94 graphical abstract files) and all 49 deterministic outputs
  (Markdown/TeX/HTML + 46 model cards), plus the PDF SHA-256, and every recorded
  digest matches the file on disk; the manifest records toolchain versions,
  `figures.graphical_abstracts` metadata, and the exact formalism registry
  numbering. Markdown/HTML/TeX/PDF are checked for all 46 model
  headings/names/codes/figure references, the `# Graphical Abstracts` section
  and cover + all 46 idea-plate references/captions (short alt + prose caption
  in HTML; raw LaTeX pages with `ga-cover`/`ga-section`/`ga-M01`…`ga-M46`
  bookmarks in TeX), unresolved placeholders/markers, GFM pipe tables, registry
  definitions/Gates/Protocols/equations, per-model equations and worked-example
  blocks, red link settings (zero `hidelinks`), relative lightweight HTML
  (<2 MB, no base64, 96 `<img>` tags = 49 main + 47 plates), TeX geometry
  (0.95 in), PDF pages/images/text/formalisms, `pdftotext -bbox` side margins
  (expected ~68.4 pt = 0.95 in, reported measured values, zero gross overflow),
  PDF page order (cover graphical abstract on p. 1, idea graphical abstract for
  Mxx on page 1+xx for x=1..46 so the 46 plates occupy pages 2–47, and Contents
  on p. 48), `pdftohtml` contents-page link colors, and a whole-document
  `pdftohtml` scan requiring every alphanumeric body link span (internal
  citations, cross-references, TOC, Model Index, URLs) to render dark red
  `#B00020`-ish; Contents page located dynamically after the plates. Worked
  example checks recompute the t=0 policy, the EU/IG term decompositions, and
  the t=1 belief update against the committed PyMDP rollout.
- **Repository completeness:** required docs (including the four
  `docs/red_team_*.md` reports and v3/v4 docs), scripts, tests, no broken relative
  Markdown links in docs/readmes, and no host scratch paths in evidence JSON or
  the paper manifest/generated cards.

Failure modes: missing file/dir; malformed, duplicate-key, or non-finite
input; schema/metadata/excerpt/placeholder failure; invalid model matrices or
cross-parse mismatch; stale/tampered model, rendered script, evidence JSON,
figure, graphical abstract plate or manifest block, manuscript output, or manifest hash; wrong graphical-abstract page order; recomputed metric/worked-example/
robustness/interop inconsistency; missing required doc or broken relative link;
`hidelinks` or non-red links; margin/overflow failure; or a missing required
Poppler executable (the audit fails explicitly; there is no silent skip or
regex page-count fallback). PDF tool checks require Poppler `pdfinfo`,
`pdftotext`, `pdfimages`, and `pdftohtml`; tests that only exercise non-PDF
tampering call the importable audit with `run_pdf_tools=False`, while the CLI
always runs the full set.

Honest limits: the audit verifies consistency of committed artifacts and
recomputes pure-Python metrics/worked-example arithmetic, but it does **not**
re-run the live GNN strict validator (`gnn validate --strict`) or PyMDP/JAX
simulations; a consistently fabricated simulation/provenance set that matches
its own hashes would require the live rungs above to detect. Hash checks detect
stale or uncoordinated tampering relative to the committed manifest/provenance,
not a signed external reference. PDF layout checks inspect word bounding boxes,
embedded raster image objects, and link colors; they do not prove visual
perfection (for example, vector figure interiors are covered by figure hash
inputs and the visualization builder rather than pixel comparison). The audit
checks documentation presence/links and key metadata, not prose accuracy in
every doc, and it does not establish empirical validity, calibration, or peer
review.

## CI

`.github/workflows/ci.yml` runs on pushes to `main`, `pull_request`, and
`workflow_dispatch`, with superseded runs on the same ref cancelled by
`concurrency`:

- **`tests`** — `ubuntu-latest`, matrix Python `3.12` and `3.14`, `astral-sh/setup-uv`,
  `uv sync --frozen --extra dev`, `uv run --frozen ruff check src scripts tests`,
  installs checksum-verified Pandoc 3.15 and Poppler before `uv run --frozen pytest`, then `scripts/build_repo.py --check` and
  `scripts/build_paper.py --check` (generated catalog and paper manifest), then
  runs `scripts/audit_release.py`. No `GNN_HOME`
  is provided; these are the hermetic unit/integration tests plus the release
  audit over committed artifacts.
- **`gnn-validation`** — `ubuntu-latest`, `uv` and Python `3.14`; performs a
  depth-one checkout of `ActiveInferenceInstitute/Generalized_Notation_Notation`
  at the pinned full SHA
  `7a3ac3293aa119456ed2262b798dc90c23cdb826` (GNN version `2026.12.16`), runs
  `uv sync --frozen --python 3.14` inside the GNN checkout, then runs:
  ```sh
  export GNN_HOME="$GITHUB_WORKSPACE/Generalized_Notation_Notation"
  PYTHONPATH=src "$GNN_HOME/.venv/bin/python" scripts/validate_repo.py --gnn --verbose
  PYTHONPATH=src "$GNN_HOME/.venv/bin/python" scripts/score_active_inference.py --all --thresholds
  ```
  This job requires the full 46-idea tree; it fails on a partial branch with
  missing/incomplete models by design. It validates sections and GNN models and
  scores the recorded Active Inference criteria with the live parser + PyMDP; it
  does not run `scripts/collect_evidence.py` simulations or the interop runner.

For final release integration, `scripts/audit_release.py` performs the
independent release acceptance audit described above across corpus, idea modules,
provenance/rendered scripts, evidence, interoperability, figures, graphical
abstract plates, manuscript manifest/output hashes, PDF page order/layout/links,
and required docs (`--root` and `--json` available; see `--help`). It requires
the Poppler tools and is intended for the integrated repository, not partial
branches. The CI workflow runs the unit-test + audit job (with a 20-minute
timeout) and the live-GNN validation/scoring job on every push to `main`, every
pull request, and on demand via `workflow_dispatch`.

## Green is not proof

Use this checklist whenever results matter:

1. **Read `evidence/validation.json` yourself.** Check `ok`, `counts`
   (`selected`, `passed`, `failed`), `global_errors`, `warnings`,
   `gnn_validation_ran`, `skipped_codes`, and per-idea `errors` and `gnn`
   fields. A report with `gnn_validation_ran: false` is either an explicit
   `--no-gnn` in-repo-only run or a failure; a `--gnn` request never passes when
   the GNN CLI did not run.
2. **Read per-model evidence.** Open `evidence/models/<code>/summary.json` and
   `provenance.json` (and `simulation.json`/`run.log` when quoting simulation
   numbers). Confirm the model file hash/provenance, GNN commit/version, PyMDP
   version, seeded rollout convention, step booleans, and any failures. Missing
   steps are recorded as false/zero—never assume a skipped step passed.
3. **Check provenance matches what you cite.** `evidence/report.md` and
   `summary.json` record the GNN commit/version, PyMDP version, timestamp, and
   command. A local run against a different GNN checkout is not interchangeable
   with the recorded evidence.
4. **Do not read generated READMEs as results.** They summarize `section.yaml`,
   link to `model.gnn.md`, and point to evidence paths; they assert no outcomes.
5. **Rerun the ladder.** Re-run the relevant rungs above, compare outputs, and
   inspect model matrices and section prose for source fidelity. After any
   artifact change, run `scripts/audit_release.py` (and its tamper tests) and
   confirm 0 failing checks; remember it recomputes evidence metrics/hashes but
   does not rerun the live GNN/PyMDP pipeline. Syntax validity does not imply a
   faithful interpretation or meaningful priors.
6. **Keep scope straight.** Validation says the formalization is well-formed and
   runnable; simulation rollouts are consequences of illustrative priors; interop
   differences show coupling mechanics. None of these establishes the truth of
   an a16z Big Ideas 2027 prediction or economic validity (see
   `docs/claims_and_limits.md`).
