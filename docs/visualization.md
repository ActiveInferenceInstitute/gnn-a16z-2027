# Visualizations

The v3 visualization pipeline renders one print-first figure for each of the 46
GNN models and three project-level summary figures, as 300 dpi PNG and vector
PDF. Every figure is generated from repository evidence, not hand-edited: the
illustrative GNN matrices in `evidence/models/<code>/extracted.json`, the
seeded PyMDP rollout in `evidence/models/<code>/simulation.json`, the
structured labels in `ideas/Mxx_<slug>/section.yaml`, the frozen identity in
`corpus/ideas.yaml`, and (for the interoperability figure)
`evidence/interop_results.json`.

> **Epistemic caveat.** These figures display the mechanics of coarse,
> illustrative 3x3x3 categorical POMDP models and their seeded rollouts. They
> are not empirical forecasts, fitted models, tests of the a16z Big Ideas 2027
> theses, or investment advice. Matrix values are explicit illustrative priors
> chosen by the model author; diagnostics are consequences of those priors under
> the stated PyMDP settings. Captions and model cards must repeat this caveat.

## Rebuild command

Run the builder **after** model refinement and evidence collection, because it
reads the generated evidence rather than the model files directly:

```sh
export GNN_HOME=/path/to/Generalized_Notation_Notation
PY="$GNN_HOME/.venv/bin/python"

# Required upstream stages (if evidence needs regeneration)
"$PY" scripts/validate_repo.py --gnn --verbose
"$PY" scripts/collect_evidence.py --out-dir evidence --verbose
"$PY" scripts/run_interop.py

# Build all 46 model figures (PNG + PDF) and summary figures into manuscript/figures/
"$PY" scripts/build_visualizations.py --verbose

# Verify every expected PNG and PDF exists, is non-empty, and has a valid header/size
"$PY" scripts/build_visualizations.py --check
```

Development probes can target a subset, one format, and a temporary output
directory:

```sh
"$PY" scripts/build_visualizations.py --codes M01 --out-dir /tmp/vis_probe --formats png --verbose
```

### CLI options

| Option | Default | Meaning |
| --- | --- | --- |
| `--codes`, `-c` | all 46 | Comma-separated model codes (`M01,M02`), repeatable. |
| `--out-dir` | `<repo>/manuscript/figures` | Output directory. |
| `--dpi` | `300` | Raster resolution for PNG output (PDF is vector). |
| `--formats` | `png,pdf` | Comma-separated output formats, subset of `png,pdf`; `png` alone is useful for quick dev. |
| `--check` | off | Verify expected PNG and PDF files exist, are non-empty, PNG has a valid signature/IHDR/plausible width, and PDF starts with `%PDF-`; exit nonzero listing problems. |
| `--skip-summary` | off | Build only per-model figures (or check only them). |
| `--verbose`, `-v` | off | List files written, skipped, or failed. |
| `--root` | repository root | Override repository root for tests/fixtures. |

`--codes`, `--formats`, and `--skip-summary` apply to `--check` as well: the
check verifies the selected per-model figure formats plus the summary figures
in the selected formats unless skipped. With default settings and all 46 codes
the builder writes and checks **98 files** (46 PNG + 46 PDF + 3 summary PNG + 3
summary PDF). The interoperability figure is expected only when
`evidence/interop_results.json` exists and contains at least one chain.

## Requirements and lazy imports

Plotting uses **matplotlib** (with NumPy) to produce PNGs and PDFs; both are
available in the GNN environment's Python. The project CI test job does not
install matplotlib, so `src/gnn_a16z_2027/visualize.py` imports matplotlib and
NumPy **lazily inside the plotting functions**. Pure data-loading, path,
format, code-resolution, check, diagnostics, and interop-summary helpers remain
importable and testable in the minimal project environment; rendering tests in
`tests/test_visualize.py` skip cleanly when matplotlib is absent.

## Output layout

```
manuscript/figures/
  models/
    M01.png ... M46.png                 # 1860 x 1290 px at 300 dpi (6.2 x 4.3 in)
  models_pdf/
    M01.pdf ... M46.pdf                 # vector PDF, page 446.4 x 309.6 pt (6.2 x 4.3 in)
  fig_active_inference_dashboard.png    # 2x2 dashboard, 6.2 x 6.4 in
  fig_corpus_map.png                    # Part 1 / Part 2 columns, 6.2 x 7.8 in
  fig_interop_chains.png                # 11 chains + coverage matrix, 6.2 x 5.0 in
  pdf/
    fig_active_inference_dashboard.pdf  # vector PDFs, same basenames, 6.2 in wide
    fig_corpus_map.pdf
    fig_interop_chains.pdf
```

The generated images are deterministic outputs of the builder and are not
meant to be hand-edited. Rebuild the manuscript after regenerating the figures
so the embedded images match the committed evidence.

### How the paper and catalog should embed figures

- **Markdown / HTML / catalog:** reference the PNGs (`figures/models/<code>.png`,
  `figures/fig_*.png`). At 300 dpi and 6.2 in authored width they print 1:1 at
  the paper's ~6.2 in text measure, and stay modest in file size (about
  250–280 KB per model PNG, ~0.3–0.6 MB per summary PNG).
- **LaTeX / PDF:** reference the vector PDFs (`figures/models_pdf/<code>.pdf`,
  `figures/pdf/fig_*.pdf`) with `width=\linewidth` (6.2 in). The PDF page is
  already authored at final size, so text prints at its authored 7–9 pt with no
  rasterisation and tiny files (~40–50 KB per model PDF).
- Captions carry the identity, provenance, full label names, orientation notes,
  and the non-empirical caveat; figures do not repeat titles or source footers
  inside the image.

## Print and accessibility rules

- **Authored at final size.** Model figures are exactly `6.2 x 4.3 in`; summary
  figures are `6.2 in` wide (6.2 x 6.4, 6.2 x 7.8, 6.2 x 5.0 in). At 300 dpi
  every PNG is exactly 1860 px wide. Never embed them below ~6.2 in or scale them
  down; scale-to-fit at full measure keeps text near authored size.
- **Font floor: 7.0 pt.** `MIN_FONT_SIZE = 7.0` and `BASE_RC` set every text
  element to at least 7.0 pt: ticks, cell annotations, legends, and diagnostics
  are 7.0 pt; axis labels 7.2 pt; panel titles 8.0 pt bold; panel letters A–F
  9.0 pt bold. No text is smaller than 7 pt and no label is truncated with `…`.
- **No in-figure title or source footer.** Captions/model cards carry
  `Model N (Mxx) — Name`, the source Big Idea, contributors, evidence path, and
  GNN/PyMDP versions.
- **Short codes with full names in captions.** Axis tick labels and strip axes
  use `s0..s2`, `o0..o2`, and `u0..u2`; full state/observation/action names from
  `section.yaml` belong in the caption/model card in fixed index order. This
  avoids ellipsis truncation and collisions across all 46 models (including
  long-label models such as M13, M27, M45, M46).
- **Colour and redundant encoding.** Okabe-Ito-derived palette. Category
  identity is never colour-only: section groups use colour + hatch + marker
  shape; state beliefs use colour + line style + marker; bars use colour +
  hatch; matrix cells print their numeric value; strips print the index digit
  and row label. Cell text uses the higher-contrast dark `#111111` or white
  chosen from WCAG relative luminance (≥4.5:1 for the palette and Blues cells).
- **Legends outside data.** Panel D's legend sits in a dedicated column to the
  right of the plot; panel E's legend sits in a row above the axes; summary
  legends sit below the panels. No legend occludes data.
- **Viewing guidance.** At 100% zoom on screen at 1860 px wide the figures are
  comfortable; vector PDFs remain sharp at any zoom. Use the PDFs for print and
  the PNGs for screen/HTML.

## Per-model figure (`models/Mxx.png`, `models_pdf/Mxx.pdf`)

Each model figure is a 2-column × 3-row layout (row-major: A/B top, C/D middle,
E/F bottom) at 6.2 × 4.3 in. Bold panel letters A–F sit at the top-left of
each panel, followed by a short 8 pt bold panel title.

| Panel | Encodes / caption notes |
| --- | --- |
| **A — Likelihood A[o,s]** | 3×3 heatmap of `A[o, s] = P(o \| s)` with 2-decimal numeric annotations in every cell. Rows are observations `o0..o2` (ylabel `observation o`); columns are hidden states `s0..s2` (xlabel `hidden state s`). Full names go in the caption. |
| **B — Dynamics B[u,s′,s]** | Three action slices `u0/u1/u2` concatenated side by side as a 3×9 heatmap (white separators between blocks, action codes above each 3-column block), with numeric annotations. Rows are next hidden states `s0..s2` (ylabel `next state s′`); columns within each slice are previous states `s0..s2` (xlabel `previous state s`). Each column sums to 1: `B[u, s′, s] = P(s′ \| s, u)`. |
| **C — C[o] log-pref, D[s], E[u]** | Nine vertical bars in three groups: `C[o]` log-preference (`C:o0..C:o2`, orange, no hatch), initial prior `D[s]` (`D:s0..D:s2`, blue, `//` hatch), and habit prior `E[u]` (`E:u0..E:u2`, green, `\\` hatch). A zero line marks signed `C` values; values are printed on every bar; shared y-axis is `value (nats / prob.)`. |
| **D — Beliefs q(s_t) + s/o/u strips** | Closed-loop posterior beliefs `q(s0), q(s1), q(s2)` per timestep (colour + line style + marker), white diamonds mark `q(s_true)` at the true hidden state, and aligned three-row strips below show true state `s_t`, observation `o_t`, and chosen action `u_t` (coloured cells with printed index and row label). X ticks are timesteps `0..T-1` (sparse where `T` is large); legend is outside the data in a right-hand column. |
| **E — Chosen EU/IG + max policy p** | Grouped bars for chosen-action expected utility (EU, blue) and state information gain (IG, green with `//` hatch) with a zero line, plus maximum policy posterior probability on a dashed black twin-axis line (`max π`, right axis 0–1). Legend sits above the axes, outside data. |
| **F — Diagnostics** | Seven compact 7 pt monospaced lines: distinct actions of 3 and action counts; normalized action entropy `H` and max single-action share; preference gain (nats); mean chosen EU and IG; mean policy entropy `H` and mean max policy probability; belief entropy initial → final; EFE recomputation max absolute error (scientific notation) and thresholds met (`4/4 met` style). Degenerate actions/ties are shown honestly; missing simulation/metrics degrades to explicit `simulation evidence unavailable` / `metrics unavailable` text. |

The EU/IG decomposition is recomputed from the GNN matrices and PyMDP posterior
beliefs with `gnn_a16z_2027.active_inference.decompose_efe`; summary metrics use
`compute_metrics` on the recorded `extracted.json` matrices and `simulation.json`.
Zero-probability entries are handled without log errors (guarded KL terms).
Because labels on axes are short codes, **captions must supply the full names**:
list `s0..s2`, `o0..o2`, `u0..u2` verbatim from `section.yaml`, state the
figure identity, source Big Idea, contributors, evidence directory
(`evidence/models/<code>/`), GNN/PyMDP versions, the B orientation/column-sum
convention, abbreviations (`EU`, `IG`, `EFE`, `H`, `ΔC = preference gain`,
`max π`), and the non-empirical caveat. Captions should reference panels A–F
using the letters printed in the image.

## Summary figures

### `fig_active_inference_dashboard.png` / `pdf/fig_active_inference_dashboard.pdf` (2×2, 6.2 × 6.4 in)

Reads all 46 per-model entries from `evidence/models/<code>/` (v2 metrics). No
in-figure title or footer; the caption states the corpus counts and provenance.

1. **(a) Distinct actions of 3** — bars per model (sparse x tick labels
   `M01, M04, … M46`), colour + hatch by section group, dashed threshold guide
   at `MIN_DISTINCT_ACTIONS = 2`; panel title reports models meeting `≥2`.
2. **(b) Max single-action share** — bars with group colour/hatch and dashed
   threshold at `MAX_SINGLE_ACTION_SHARE = 0.80`; title reports models meeting
   `≤0.80`.
3. **(c) Preference gain** — `mean C[o_t] − prior-predictive E[C]` per model
   with group colour/hatch and dashed guide at `MIN_PREFERENCE_GAIN = 0`;
   title reports models `> 0`.
4. **(d) Mean chosen EU vs IG scatter** — all 46 model points, marker shape +
   colour by section group, zero guide lines; only selected extreme models are
   labelled (short offsets, white backing, no collision field). The shared
   legend below the panels encodes section group by colour + hatch + marker,
   outside the data.

### `fig_corpus_map.png` / `pdf/fig_corpus_map.pdf` (2 columns × 3 rows, 6.2 × 7.8 in)

Two columns correspond to **Part 1** (left, 21 models) and **Part 2** (right,
25 models), with explicit `Part 1 · 21 models` / `Part 2 · 25 models` headers
and three section-group panels per column in corpus order. Each model row is
printed as compact identity once — `Mxx · Exact ModelName` (no duplicate number
or title), followed by one compact diagnostics line
`acts/3 · H xx · ΔC +x.xx` (distinct actions of 3, normalized action entropy,
preference gain in nats). Alternating row bands and a section-colour stripe aid
tracking; section names and panel model counts head each panel. A bottom key
defines `3/3`, `H`, and `ΔC`; caption carries the non-empirical caveat and
provenance.

### `fig_interop_chains.png` / `pdf/fig_interop_chains.pdf` (6.2 × 5.0 in)

Built only when `evidence/interop_results.json` exists and contains chains.
The two-line subtitle reports the actual recorded summary (default run: 11
chains = 6 section loops + 5 spanning loops, 63 typed edges, 24 steps × 8 seeds,
default mean edge response rate 0.0992, edge-level range 0.026–0.208,
chain-mean range 0.071–0.134). **Terminology is explicit:** *edge response
rate* is edge-level; *chain mean response rate* is the mean of edge rates
within a chain; the two ranges are never conflated.

- **(a) Chain mean response rate** — horizontal bars for all 11 chains sorted
  descending, readable short labels (`S1 Intelligence`, `S2 Company`, …,
  `Span: Trustworthy atoms`, wrapped at ~20 chars where needed), colour + hatch
  by kind (section loop solid blue, spanning loop hatched orange), numeric rate
  printed in a fixed column, dashed guide at the overall mean edge response
  rate; kind/mean legend sits outside the axes below the panel.
- **(b) Coverage by chain (deg = chains/model)** — coverage matrix split into
  two side-by-side halves (Part 1: 21 rows, Part 2: 25 rows) so all 46 model
  codes are printed at 7 pt with comfortable row spacing. Columns are the 11
  chains in the same sorted order as (a), labelled with short codes
  (`S1..S6`, `SpTr`, `SpSc`, `SpAg`, `SpSw`, `SpAt`), and memberships use kind
  colour + hatch. The `deg` column prints the number of chains covering each
  model (integer 1–4, clearly defined in the panel title and caption) so
  coverage counts are readable and not implied by colour alone.

## Grounding in evidence and determinism

- **No invented numbers.** Matrices, labels, rollouts, validation flags,
  versions, and model parameters come from `extracted.json`,
  `simulation.json`, `section.yaml`, `corpus/ideas.yaml`, and
  `evidence/summary.json`; interop values come from `interop_results.json`. The
  builder computes the same EU/IG/EFE decomposition as
  `scripts/score_active_inference.py` via the shared `active_inference` module.
- **Deterministic rendering.** Fixed figure sizes, DPI, palette, font floor,
  axes ordering, sorting (models by corpus number; chains by descending mean
  response rate with id tiebreak; corpus codes in frozen order), fixed wrapper
  widths, and no timestamps or run-specific text inside figures. PNG `Software`
  metadata is fixed to `gnn-a16z-2027`; PDFs are written with a fixed creator
  and no creation date. Rebuilding from unchanged evidence reproduces the same
  figures.
- **Versions in captions, not figures.** GNN and PyMDP versions are taken from
  `evidence/summary.json` (falling back to `extracted.json`/`simulation.json`,
  or `unknown`) and belong in captions/model cards; they are provenance, not
  floating-point determinism claims across environments.
- **Refresh order.** Any change to models, sections, evidence, or
  interoperability chains requires rerunning the evidence/interop stages and
  then the visualization builder before rebuilding the manuscript; otherwise
  figures and evidence drift.
