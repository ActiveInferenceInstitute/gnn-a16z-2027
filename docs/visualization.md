# Visualizations

The v2 visualization pipeline renders one publication-quality figure for each of
the 46 GNN models and three project-level summary figures. Every figure is generated
from repository evidence, not hand-edited: the illustrative GNN matrices in
`evidence/models/<code>/extracted.json`, the seeded PyMDP rollout in
`evidence/models/<code>/simulation.json`, the structured labels in
`ideas/Mxx_<slug>/section.yaml`, the frozen identity in `corpus/ideas.yaml`, and
(for the interoperability figure) `evidence/interop_results.json`.

> **Epistemic caveat.** These figures display the mechanics of coarse, illustrative
> 3x3x3 categorical POMDP models and their seeded rollouts. They are not empirical
> forecasts, fitted models, tests of the a16z Big Ideas 2027 theses, or investment
> advice. Matrix values are explicit illustrative priors chosen by the model author;
> diagnostics are consequences of those priors under the stated PyMDP settings.

## Rebuild command

Run the builder **after** model refinement and evidence collection, because it reads
the generated evidence rather than the model files directly:

```sh
export GNN_HOME=/path/to/Generalized_Notation_Notation
PY="$GNN_HOME/.venv/bin/python"

# Required upstream stages (if evidence needs regeneration)
"$PY" scripts/validate_repo.py --gnn --verbose
"$PY" scripts/collect_evidence.py --out-dir evidence --verbose
"$PY" scripts/run_interop.py

# Build all 46 model figures + summary figures into manuscript/figures/
"$PY" scripts/build_visualizations.py --verbose

# Verify every expected figure exists and is non-empty (nonzero exit otherwise)
"$PY" scripts/build_visualizations.py --check
```

Development probes can target a subset and a temporary output directory:

```sh
"$PY" scripts/build_visualizations.py --codes M01 --out-dir /tmp/vis_probe --verbose
```

### CLI options

| Option | Default | Meaning |
| --- | --- | --- |
| `--codes`, `-c` | all 46 | Comma-separated model codes (`M01,M02`), repeatable. |
| `--out-dir` | `<repo>/manuscript/figures` | Output directory. |
| `--dpi` | `200` | Raster resolution for all figures. |
| `--check` | off | Verify expected figures exist and are non-empty; exit nonzero listing problems. |
| `--skip-summary` | off | Build only per-model figures (or check only them). |
| `--verbose`, `-v` | off | List files written, skipped, or failed. |
| `--root` | repository root | Override repository root for tests/fixtures. |

`--codes` and `--skip-summary` apply to `--check` as well: the check verifies the
selected per-model figures plus the summary figures unless skipped. The
interoperability figure is only expected when `evidence/interop_results.json` exists.

## Requirements and lazy imports

Plotting uses **matplotlib** (with NumPy) to produce PNGs; both are available in the
GNN environment's Python. The project CI test job does not install matplotlib, so
`src/gnn_a16z_2027/visualize.py` imports matplotlib and NumPy **lazily inside the
plotting functions**. Pure data-loading, path, code-resolution, check, and metrics
helpers remain importable and testable in the minimal project environment; the
rendering tests in `tests/test_visualize.py` skip cleanly when matplotlib is absent.

## Output layout

```
manuscript/figures/
  models/
    M01.png ... M46.png          # one 6-panel figure per model
  fig_active_inference_dashboard.png   # 2x2 corpus dashboard
  fig_corpus_map.png                    # 6 section-group panels, one row per model
  fig_interop_chains.png                # 11 chains + coverage matrix (if interop_results.json exists)
```

The generated images are deterministic outputs of the builder and are not meant to
be hand-edited. The manuscript embeds these files (and points to them from model
cards/sections); rebuild the manuscript after regenerating the figures so the
embedded images match the committed evidence. The orchestrator runs the builder
against the merged, refined models and fresh evidence; baseline-worktree probes go
to temporary directories and are not committed.

## Per-model figure (`models/Mxx.png`)

Each figure is a 2x3 panel layout (14 x 9.5 in at 200 dpi) built with an explicit
`GridSpec` so the deterministic placement cannot collapse when nested panels carry
long state/observation labels. It has a title of the form
`Model <number> (<code>) — <exact ModelName>`, a subtitle giving the part, section
group, source Big Idea title, and contributors, and a footer citing the evidence
directory and GNN/PyMDP versions. All 46 figures share one colorblind-friendly
qualitative palette (Okabe-Ito-derived).

| Panel | Encodes |
| --- | --- |
| **Generative model: A likelihood** | The 3x3 likelihood matrix `A[o, s] = P(o \| s)` as a heatmap with annotated values; rows are observation labels and columns hidden-state labels from `section.yaml` (`o0: ...`, `s0: ...`). |
| **Action-conditioned dynamics** | Three 3x3 heatmaps `B[u, s′, s] = P(s′ \| s, u)` for actions `u0/u1/u2` (rows = next hidden states, columns = previous hidden states, values annotated), titled with the action labels. The slices sit in a compact 2x2 mini-grid (u0/u1 on top, u2 beside an orientation note) so each matrix stays large enough to read; the note states the orientation and column-normalization. |
| **Preferences, prior, habit** | Horizontal bars for `C` (log-preference / pragmatic value, labeled with observation names), `D` (initial prior over hidden states), and `E` (habit prior over actions). Values are annotated; negative `C` values are drawn on the shared zero line. |
| **Closed-loop belief updating** | Posterior beliefs `q(s0..s2)` over timesteps as bold lines (one color per hidden state), with white diamonds marking `q(s_true)` at the true hidden state when `true_states` is available. An aligned three-row strip below shows the true state `s_t`, observation `o_t`, and chosen action `u_t` as colored index cells (row labels and index semantics appear on the labeled axes). The title reports mean `q(s_true)` so belief tracking is readable at a glance. |
| **Active inference: chosen-action value** | Per-timestep chosen-action expected utility (EU, blue) and state information gain (IG, amber) as grouped bars, plus max policy posterior probability (dashed, right axis). The color key is stated in the docs and the real diagnostics are printed below. |
| **Diagnostics** | Compact monospaced panel reporting distinct actions (of 3), action counts, normalized action entropy, max single-action share, preference gain, mean chosen EU and IG, mean policy entropy / max policy probability, belief entropy start→end, EFE recomputation max absolute error, gamma and horizon, threshold PASS/FAIL (from `active_inference.py` thresholds), and PyMDP validation status. |

The EU/IG decomposition is recomputed from the GNN matrices and PyMDP posterior
beliefs with `gnn_a16z_2027.active_inference.decompose_efe`; summary metrics use
`compute_metrics` on the recorded `extracted.json` matrices and `simulation.json`.
Zero-probability entries are handled without log errors (guarded KL terms), and
degenerate action behavior is displayed honestly (for example, a single-action
rollout shows one action count, zero entropy, and threshold FAIL). Missing
`simulation.json` or optional simulation fields degrade to a figure with the matrix
panels and an explicit "simulation evidence unavailable" / "metrics unavailable"
note rather than failing the build.

## Summary figures

### `fig_active_inference_dashboard.png` (2x2)

Reads all 46 per-model entries from `evidence/models/<code>/`:

1. **Distinct actions used** per model (0–3 bars colored by section group) with a
   dashed threshold guide at `MIN_DISTINCT_ACTIONS = 2`.
2. **Max single-action share** per model with a dashed threshold guide at
   `MAX_SINGLE_ACTION_SHARE = 0.80`.
3. **Preference gain** per model (`mean C[o_t] − prior-predictive E[C]`) with a guide
   at `MIN_PREFERENCE_GAIN = 0`.
4. **Pragmatic vs epistemic value scatter**: mean chosen EU (x) vs mean chosen state
   information gain (y), points colored by section group, marker size scaled by
   distinct actions, annotated by model code, with zero guide lines.

Titles include how many models meet each threshold; a shared legend identifies the
six section groups (each section group has a fixed color across all summary figures).

### `fig_corpus_map.png`

Six section-group panels (Part 1 and Part 2 order) containing one card row per
model. Each row shows the model number, code, exact ModelName, and compact
diagnostics: distinct actions (of 3), normalized action entropy `H`, and preference
gain `ΔC`. Alternating row bands and a section-color stripe keep the 46 entries
readable; the header summarizes the corpus counts (21 Part 1 + 25 Part 2 = 46
models).

### `fig_interop_chains.png`

Built only when `evidence/interop_results.json` exists and contains chains; if it is
missing the figure is skipped gracefully (and omitted from `--check` expectations).
The left panel is a sorted horizontal bar chart of mean edge response rate per chain,
colored by `section_loop` vs `spanning_loop`, annotated with chain sequence length and
the overall mean line. The right panel is a chain-coverage matrix over all 46 model
codes in corpus order (with the Part 1 / Part 2 boundary marked), showing which models
each chain covers. The subtitle summarizes loop counts, typed edges, steps, seeds,
and min/mean/max response rates from the recorded run.

## Grounding in evidence and determinism

- **No invented numbers.** Matrices and labels come from `extracted.json` and
  `section.yaml`; rollouts, validation flags, versions, and model parameters come
  from `simulation.json` and `evidence/summary.json`; interop values come from
  `interop_results.json`. The builder computes the same EU/IG/EFE decomposition as
  `scripts/score_active_inference.py` via the shared `active_inference` module.
- **Deterministic rendering.** Fixed figure sizes, DPI, palette, axes ordering,
  sorting (models by corpus number; chains by descending mean response rate with id
  tiebreak; corpus codes in frozen order), and no timestamps or run-specific text.
  PNG `Software` metadata is fixed to `gnn-a16z-2027`. Rebuilding from unchanged
  evidence reproduces the same figures.
- **Versions in figures.** Footers/notes record the GNN and PyMDP versions taken from
  `evidence/summary.json` (falling back to `extracted.json`/`simulation.json`, or
  `unknown`); the versions are provenance, not floating-point determinism claims
  across environments.
- **Refresh order.** Any change to models, sections, evidence, or interoperability
  chains requires rerunning the evidence/interop stages and then the visualization
  builder before rebuilding the manuscript; otherwise figures and evidence drift.
