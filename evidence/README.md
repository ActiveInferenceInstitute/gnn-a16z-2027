# Evidence

This directory holds machine-readable, source-bound evidence produced by running
every GNN model through the **live** GNN pipeline. No numbers in the manuscript or
this directory are hand-entered: validation, extraction, rendering, and PyMDP
rollouts come only from `scripts/collect_evidence.py` (implemented in
`src/gnn_a16z_2027/evidence.py`). The evidence describes coarse illustrative
factored categorical POMDP models (composed joint matrices from two state factors, 2–4
observation modalities, and 2–4 actions), not empirical forecasts or tests of the a16z
Big Ideas 2027 theses.

> Generated outputs are written by the evidence pipeline itself. Do **not** commit
> output directories from partial development runs (for example a single-code run
> into `evidence/`); use a temporary `--out-dir` for those.

## Requirements

The GNN pipeline is an external dependency and is never vendored or modified here.
Point the pipeline at a checkout of
`ActiveInferenceInstitute/Generalized_Notation_Notation` whose `.venv` is installed:

```sh
export GNN_HOME=/path/to/Generalized_Notation_Notation
# or set GNN_BIN=/path/to/gnn (its sibling .venv/bin/python is used for rollouts)
PY="$GNN_HOME/.venv/bin/python"
GNNBIN="$GNN_HOME/.venv/bin/gnn"
```

Discovery uses `src/gnn_a16z_2027/gnn.py`: `GNN_BIN` first, then
`GNN_HOME/.venv/bin/gnn` (or `GNN_HOME/bin/gnn`), then `gnn` on `PATH`. No host
path is hard-coded in the repository. Rollouts use GNN's Python with
`GNN_PROJECT_ROOT` set and `JAX_PLATFORMS=cpu` (via `gnn.run_rendered_script`).

## Commands

```sh
# Collect all 46 models (default requires every model.gnn.md; exits nonzero if any is missing)
"$PY" scripts/collect_evidence.py --out-dir evidence --verbose

# Collect a subset (development / verification)
"$PY" scripts/collect_evidence.py --codes M01 --out-dir /tmp/evidence-M01 --verbose

# Development: skip codes whose model.gnn.md does not exist yet
"$PY" scripts/collect_evidence.py --only-existing --out-dir /tmp/evidence-dev

# Run validate/extract/render only (no rendered PyMDP rollout)
"$PY" scripts/collect_evidence.py --codes M01 --skip-simulation --out-dir /tmp/evidence-nosim

# Optional bounded parallelism (1..4; values above 4 are capped at 4)
"$PY" scripts/collect_evidence.py --workers 2 --out-dir evidence

# Optional: keep processing remaining codes after a failure (exit is still nonzero if any failed)
"$PY" scripts/collect_evidence.py --codes M01,M02 --keep-going --out-dir /tmp/evidence-check
```

Options: `--codes M01,M02` (repeatable, default all 46), `--out-dir` (default
`evidence/`), `--workers N` (default 1, capped at 4), `--timeout` seconds per
subprocess step (default 300), `--only-existing` (dev), `--skip-simulation`,
`--keep-going`, `--verbose`.

If a selected model file is missing and `--only-existing` is not set, the command
fails before running anything and prints the full list of missing codes and paths.
If a step fails for a model, the failure is recorded in that model's
`provenance.json`/`summary.json`, in the aggregate `report.md` and `model_name` entry,
and the command exits nonzero. By default collection stops at the first failing
model; `--keep-going` processes the remaining selected codes. In both cases the
exit status is nonzero whenever any model or repository validation failed.

## What runs for each model

For `code` in scope the pipeline performs, using the live GNN CLI:

1. `gnn validate <model> --strict --json` → `models/<code>/gnn_validation.json`
   (verbatim GNN JSON envelope). Records `valid`, `compliance`,
   `variables_count`, `connections_count`.
2. `gnn extract <model> --json` → `models/<code>/extracted.json` (verbatim
   envelope). Records parsed `num_states`, `num_observations`, `num_actions` and
   composed joint matrix shapes (e.g. `A_matrix` 12×12, `B_matrix` 4×12×12, `C_vector`/`D_vector`/`E_vector`
   length 3). A model whose parsed counts are not 3/3/3 or whose shapes are
   inconsistent is marked failed and is not rendered/executed.
3. `gnn render <model> --framework pymdp --json --output <temp-render-dir>` →
   `models/<code>/render.json` (verbatim envelope). The rendered `.py` artifact is
   copied to `models/<code>/rendered_pymdp.py` (read-only, mode 0444) and its
   SHA-256 is recorded in `models/<code>/rendered_pymdp.py.sha256` (standard
   `sha256sum` format) and in `provenance.json` / `run.log`. Rendering happens in a
   temporary directory; nothing is written inside the GNN checkout.
4. The rendered script is executed with GNN's Python in a **clean temporary working
   directory** (`GNN_PROJECT_ROOT=<GNN checkout>`, `JAX_PLATFORMS=cpu`), never inside
   the GNN checkout. The generated
   `output/pymdp_simulations/<ModelName>/simulation_results.json` is copied to
   `models/<code>/simulation.json`; a short execution log (returncode, wall time,
   artifact hash, stdout, stderr) is written to `models/<code>/run.log`.

`--skip-simulation` stops after step 3; `rendered` is true, while `executed`,
`simulation_success`, and `all_beliefs_valid` remain false and numeric simulation
fields stay 0 / `[0, 0, 0]`.

## Output layout

```
<out-dir>/
  summary.json                  # aggregate, exact schema 1.0 (below)
  validation.json               # validate_all(codes=<same scope>, run_gnn=True)
  report.md                     # human-readable table + counts + provenance + failures
  models/<code>/
    gnn_validation.json         # verbatim `gnn validate --strict --json` envelope
    extracted.json              # verbatim `gnn extract --json` envelope
    render.json                 # verbatim `gnn render --framework pymdp --json` envelope
    rendered_pymdp.py           # read-only rendered PyMDP evidence copy
    rendered_pymdp.py.sha256    # `<sha256>  rendered_pymdp.py`
    simulation.json             # copied simulation_results.json (pymdp_simulation_v1)
    run.log                     # short rollout execution log
    summary.json                # exact schema 1.0 entry for this model (same keys as below)
    provenance.json             # recorded compliance, matrix shapes, hashes, step outcomes, errors
```

If a GNN command fails or times out without emitting a JSON envelope, the
corresponding `.json` file contains a diagnostic error envelope
(`{"status": "error", "error": ..., "command": ..., "data": null}`), so the
failure is recorded rather than hidden.

## `summary.json` schema (version 1.0)

Paper and analysis lanes depend on this **exact** shape. Top-level keys:

| Field | Type | Meaning |
| --- | --- | --- |
| `schema_version` | str | Always `"1.0"`. |
| `generated_at` | str | ISO-8601 UTC timestamp, e.g. `2026-12-24T22:54:17Z`. |
| `gnn_commit` | str | `git -C <GNN checkout> rev-parse HEAD` when available, else `""`. |
| `gnn_version` | str | From the `gnn validate` envelope `meta.version`, else `gnn --version`, else `""`. |
| `pymdp_version` | str | From `simulation.json`'s `pymdp_version`, else probed from GNN's Python, else `""`. |
| `counts` | object | `models`, `gnn_valid`, `rendered`, `executed`, `simulated` (ints). |
| `models` | object | Map `code` → model entry, in corpus order. |

`counts.models` is the number of model entries; `gnn_valid`, `rendered`,
`executed`, and `simulated` count entries with the corresponding boolean true
(`simulated` counts `simulation_success`).

Each `models[code]` entry (and the per-model `models/<code>/summary.json`) has
exactly these 18 keys:

| Field | Type | Meaning |
| --- | --- | --- |
| `code` | str | `M01` … `M46`. |
| `model_name` | str | Extracted model name (`## ModelName`), else planned corpus name. |
| `gnn_valid` | bool | `gnn validate --strict --json` succeeded with `status=="success"` and `data.valid==true`. |
| `variables` | int | `data.variables_count` from validate, else 0. |
| `connections` | int | `data.connections_count` from validate, else 0. |
| `parsed_num_states` | int | `num_states` from extract, else 0. |
| `parsed_num_observations` | int | `num_observations` from extract, else 0. |
| `parsed_num_actions` | int | `num_actions` from extract, else 0. |
| `rendered` | bool | GNN render succeeded and a `.py` artifact was copied. |
| `executed` | bool | Rendered script ran to completion with returncode 0. |
| `simulation_success` | bool | Execution succeeded, `simulation.json` has `success is true` and `schema_version == "pymdp_simulation_v1"`. |
| `num_timesteps` | int | `num_timesteps` from `simulation.json`, else 0. |
| `observation_counts` | [int,int,int] | 3-bin histogram of `simulation.json["observations"]` (values 0,1,2). |
| `action_counts` | [int,int,int] | 3-bin histogram of `simulation.json["actions"]` (values 0,1,2). |
| `mean_variational_free_energy` | float | Arithmetic mean of numeric entries in `simulation.json["variational_free_energy"]`. |
| `mean_neg_efe` | float | Arithmetic mean of numeric entries in `simulation.json["expected_free_energy"]` (see convention below). |
| `all_beliefs_valid` | bool | `simulation["validation"]["all_beliefs_valid"]` **and** overall `simulation["validation"]["all_valid"]` are both true. |
| `runtime_seconds` | float | Wall-clock seconds for the rendered rollout only (not validate/extract/render). |

On failure or `--skip-simulation`, booleans are false, ints are 0, histograms are
`[0, 0, 0]`, and floats are `0.0`. A simulation whose schema/success or validation
flags fail is reported as an error (and makes the run exit nonzero) even though its
raw `simulation.json` is preserved.

### Conventions and caveats

- **`mean_neg_efe` is not EFE.** PyMDP 1.0 emits negative expected free energy
  (`neg_efe`, where `neg_efe = -EFE = expected utility + hidden-state information
  gain` under the producer's enabled terms) under the historical simulation key
  `expected_free_energy`. `mean_neg_efe` is the arithmetic mean over all numeric
  entries of that per-timestep × per-policy array (equivalently the mean of the
  per-timestep means, since each timestep has one entry per policy). It must not be
  described or compared as EFE (risk + ambiguity). The raw `simulation.json` also
  carries `expected_free_energy_convention` and
  `expected_free_energy_convention_summary`; read those before reinterpreting it.
- **Mean VFE**: `mean_variational_free_energy` averages the numeric entries of
  `variational_free_energy`. If a timestep reports `null` (listed in
  `vfe_unavailable_timesteps` in `simulation.json`), that entry is omitted from the
  mean; the raw `simulation.json` keeps the full trace.
- **Rollout determinism**: rollouts use the GNN pipeline's PyMDP defaults and its
  seeded behavior (`runtime_metadata.random_seed` in `simulation.json`). Do not
  claim bitwise determinism across JAX, PyMDP, CPU/GPU, or wrapper versions; record
  the provenance fields (`gnn_commit`, `gnn_version`, `pymdp_version`) with any
  reported number. `runtime_seconds` naturally varies between runs.
- **Scope of truth**: `report.md` and `summary.json` state only what ran. Missing
  steps are recorded as false/zero and listed under Failures; nothing is imputed.

## Provenance

`summary.json` and `report.md` record the GNN commit, GNN version, PyMDP version,
UTC generation timestamp, total wall time, and command. `report.md` also includes
the Python version. Per-model `provenance.json` records the model file path and
SHA-256, validation compliance fields, extracted cardinalities and matrix shapes,
rendered artifact SHA-256, execution return code and runtime, simulation validation
flags, and any errors. Newly written provenance and envelopes normalize host
paths: model paths are repository-relative (or a basename), GNN commands use a
logical `gnn` identifier, rendered-artifact lookup is restricted to the temporary
render directory, and simulation JSON is parsed with strict rejection of
non-standard `NaN`/`Infinity` constants. Keep these artifacts with the evidence
when quoting numbers.
