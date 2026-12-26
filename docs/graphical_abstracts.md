# Cover and per-idea graphical abstracts

`gnn-a16z-2027` opens with **47 full-page graphical abstract plates**: one cover
plate (PDF page 1) followed by one plate per idea, in idea order, on **PDF pages
2–47**. Every plate is generated deterministically from committed evidence by
`scripts/build_graphical_abstracts.py` (implementation in
`src/gnn_a16z_2027/abstracts.py`); nothing on a plate is hand-typed, invented, or
copied from an older evidence release.

The plates are **unnumbered front-matter exhibits**, separate from the numbered
main Figure 1–49 sequence described in
[`docs/visualization.md`](visualization.md). They complement the technical
six-panel model figures and the summary figures: a reader can flip through pages
2–47 to see the whole 46-idea corpus at a glance before reading the formal
methods and per-model analyses.

## 1. Deliverables and file layout

| File(s) | Role |
| --- | --- |
| `manuscript/figures/graphical_abstract_cover.png` / `.pdf` | Cover plate: PDF page 1. Title/subtitle/author/date, pipeline, worked example M01 decision situation with annotated joint `A[o,s]`/`B[u0,s′,s]` state-space matrices and equations, six verified benchmark headline results, 46-model atlas (seed-0 action shares, action diversity, section colour), provenance/caveat. |
| `manuscript/figures/abstracts/M01.png` … `M46.png` / `.pdf` | 46 idea plates: PDF pages 2–47 in idea order. Each is one full page. |
| `manuscript/gnn-a16z-2027.pdf` | Embeds the 47 vector PDFs full-width in the text block; page 1 cover, pages 2–47 idea plates, page 48 onward table of contents and body. |
| `manuscript/gnn-a16z-2027.html` / `.md` | A front `# Graphical Abstracts` section with the cover and all 46 idea PNGs, short alt text, prose captions, and a PDF-style page break per plate in print CSS. |

Each plate is authored at **6.2 × 8.52 in** and written as both a **300 dpi PNG
(1860 × 2556 px)** for Markdown/HTML and a **vector PDF** for LaTeX/PDF. Since
v3.2 the PDF side margins are 0.95 in (6.6 in text measure, 9.15 in text
height), so LaTeX's `\includegraphics[width=\textwidth]` embeds each plate on
its own page at 6.6 × 9.07 in (about 1.065×; the ≥7 pt plate type prints at
≥7.45 pt and the plate height fits the text block). The cover page uses
`\thispagestyle{empty}`; idea pages use `\thispagestyle{plain}` (page number at
the foot) with PDF bookmarks (`ga-cover`, `ga-section`, `ga-M01` … `ga-M46`).

## 2. Cover graphical abstract (page 1)

The cover is composed from the committed corpus and evidence files:

- **Header:** title, subtitle, author/affiliation/date, and an explicit
  "illustrative factored categorical POMDPs — a formal-methods corpus, not a
  forecast or empirical validation" disclaimer.
- **Pipeline strip:** five stages with verified counts — source corpus (46 ideas:
  21 Part 1 + 25 Part 2; 6 section groups) → 46 structured model cards → 46 GNN
  factored categorical POMDPs → live GNN→PyMDP evidence (46 worked t=0 examples) → analysis
  (EU+IG policy, robustness screen, 231-point simplex, 11 interoperability
  chains).
- **Worked-example anatomy and state-space matrices:** the M01 decision maker
  ("who decides"), two annotated 3×3 heatmaps — likelihood `A[o,s]` (rows `o0–o2`,
  columns `s0–s2`) and dynamics `B[u0,s′,s]` (rows next state `s′`, columns
  previous state `s`) with numeric cell values — plus the exact equations used
  by the paper: `q(s′|u)=B[u]q(s)`, `q(o|u)=Aq(s′)`,
  `EU(u)=Σ_o q(o|u)C[o]`, `IG(u)=I(S′;O)`, and
  `q(π=u) ∝ E[u] exp(γ[EU(u)+IG(u)])` with `γ=16`.
- **Key verified results · benchmarks:** six KPI tiles computed from
  `evidence/validation.json`, `evidence/robustness_summary.json`,
  `evidence/active_inference_summary.json`,
  `evidence/baseline_v1_active_inference.json`,
  `evidence/state_contingency_summary.json`,
  `evidence/interop_results.json`, and `evidence/worked_examples_summary.json`
  (46/46 validated, 230/230 model-seed runs, 27 / 19 models using 3 / 2
  actions at seed 0, mean action entropy against the v1 baseline, 11
  chains/63 edges, 46/46 worked examples matching PyMDP).
- **46-model atlas:** 46 tiles in idea order. Each tile gives the model code,
  `distinct actions / 3`, and a three-segment seed-0 action-share bar
  (`u0`/`u1`/`u2`, length proportional to rollout counts). Tile border and
  legend colour encode the six section groups, with a six-item legend.
- **Footer:** evidence provenance (GNN version/commit, PyMDP version), counts of
  main figures, graphical abstracts and references (read from
  `manuscript/references.bib`), release version and Zenodo concept/version DOIs
  (read from `manuscript/publication.json`), licence line, and the
  illustrative-model caveat.

## 3. Idea graphical abstract (pages 2–47; one per idea)

Every idea plate is built from the current `section.yaml`, `model.gnn.md`
evidence (`extracted.json`, `simulation.json`), worked example
(`evidence/worked_examples/Mxx.json`), robustness/sensitivity summary,
state-contingency summary, normalized metrics, and version provenance. The
layout is identical across the 46 plates so readers can compare ideas visually:

| Region | Content |
| --- | --- |
| Top rule + label | Section-group colour rule, `IDEA GRAPHICAL ABSTRACT · Mxx`, part and section group. |
| Title + source | `Model K (Mxx) — Model name`; source essay title, contributors and team (wrapped, never truncated or ellipsised). |
| Idea in brief + decision situation | A two-column front panel: the authored `thesis` (or `request_or_prediction` fallback) on the left; **Decision situation** on the right with **Who decides** (the authored decision maker) and the whole leading sentence(s) of the shorter of **Bottleneck** / **Key tradeoff**, wrapped by measured text width so no sentence is cut off or ellipsised. The thesis font auto-fits from 8.0 to 7.0 pt and the box height adapts. |
| Panels A–E | Reused print-first panels from `visualize.py`: **(A)** likelihood `A[o,s]`; **(B)** dynamics `B[u,s′,s]` (action slices, rows next state, columns previous state); **(C)** log-preference `C`, prior `D`, habit `E`; **(D)** closed-loop beliefs `q(s_t)` with true-state markers and aligned `s_t`/`o_t`/`u_t` strips; **(E)** per-timestep chosen EU/IG and maximum policy probability. |
| Panel F | **Decision at a glance**: horizontal `t=0` policy-probability bars (`q(π)`) with the selected action outlined, plus four evidence-derived lines: selected action/`q(π)`/max share; `t=0` EU, IG, neg-EFE; seed-0 action counts and 231-point grid-optimal counts; seeds met (`0–4`), sensitivity conditions met, and preference gain. |
| Benchmark band | Full-width three-box band directly below the six panels: **(1) Performance benchmark** — seed-0 criteria/4, actions/N, action entropy `H`, max share, preference gain `PG`, chosen `EU`, `IG`; seeds 0–4 pass count, per-seed distinct actions, minimum seed `PG`; 231-point belief-simplex optimal counts and entropy; v1→v5 deltas for `H`, share, `IG`, scale-free `PGn` and `EUq`; corpus ranks `/46` (1 = best) for `H`, share, `IG`, `PG`, `EU`; worked `t=0` max policy probability, EFE recomputation error and `|Δq|` error. **(2) Sensitivity screen (8)** — eight pass/fail cells (`base`, `C×0.5`, `C×1.5`, `B mix`, `A mix`, `D mix`, `γ=8`, `γ=32`) showing gates passed `/4` and pass/fail mark, plus pass count and minimum-condition `PG`. **(3) State space & context** — factored POMDP (`2f/2m` etc.), joint state/observation/action shape, horizon `T`, `γ`, `C` range, prior `D` and habit `E` summary/vector, observation–state mutual information `I(O;S)`, mean self-transition, best-IG action counts, tie points, interoperability chain/port counts, and a stacked 231-point grid-optimal action-share bar. |
| Vocabulary | Full hidden-state, observation and action labels in three colour-swatched columns, wrapped by measured width (bold first line) so names never collide across columns or truncate. |
| Reading + provenance | A compact fixed "Reading" key (panel and abbreviation legend) and the illustrative-model caveat plus evidence/model path, GNN version/commit, PyMDP version, and model-section cross-reference. |

### Why this content and these design rules

The visual red-team review identified three requirements for a graphical
abstract to be useful rather than decorative: (1) a reader should be able to
recover the **idea** and the **decision structure** without reading the prose;
(2) the **numbers shown must be the recorded evidence**, never artist's
impressions; and (3) the plate must be legible when printed on a single page.
The design therefore pairs the authored thesis and decision situation with the
full vocabulary, the real `A–E` matrices, the rollout and t=0 worked policy,
and two information-dense evidence bands (benchmark/performance, sensitivity
screen, and state-space/context), and enforces a ≥7.0 pt font floor (title 13
pt, panel titles 8 pt, body/ticks/band text 7.0–7.6 pt) at final print size.
Text wrapping for the front panel, vocabulary, and footer is width-measured
(DejaVu Sans advance width) rather than character-count based, so dense text
never spills outside its column. The caption in Markdown/HTML and the PDF
bookmark carry attribution and provenance, while the plate itself stays
self-contained.

The palette is the same colour-blind-safe palette used in the main figures
(`STATE_COLORS`, `OBS_COLORS`, `ACTION_COLORS`, `SECTION_PALETTE`), with
redundant coding (distinct state line styles/markers, hatches, numerically
labelled heatmaps and action-share bars) so no information depends on colour
alone. The full labels are always present in the vocabulary band, so short codes
in panels remain interpretable.

## 4. Generation and verification

```sh
export GNN_HOME=/path/to/Generalized_Notation_Notation
PY="$GNN_HOME/.venv/bin/python"
export PYTHONPATH=src

# Build all 94 files (47 PNG + 47 PDF) under manuscript/figures/
"$PY" scripts/build_graphical_abstracts.py --verbose

# Verify existence, PNG dimensions (1860x2556), signatures, PDF headers/trailers
"$PY" scripts/build_graphical_abstracts.py --check

# Development subset:
"$PY" scripts/build_graphical_abstracts.py --codes M01 --out-dir /tmp/ga --verbose
"$PY" scripts/build_graphical_abstracts.py --check --codes M01 --out-dir /tmp/ga
```

CLI options: `--codes`, `--out-dir` (default `manuscript/figures`), `--dpi`
(default 300), `--formats` (`png,pdf` default; `png` for quick previews),
`--skip-cover`, `--check`, `--root`, `--verbose`. Matplotlib and NumPy are
required only for rendering; pure path/parse/check helpers import without them.

`manuscript/generated/manifest.json` (schema 2.1) records SHA-256 hashes for all
47 PNG and 47 PDF plates as inputs, embeds the `figures.graphical_abstracts`
metadata block (`cover_png`, `cover_pdf`, `ideas`, `ideas_pdf`, counts), and
`scripts/build_paper.py --check` fails if any plate is missing, changed, or
inconsistent with the generated outputs. `scripts/audit_release.py` independently
verifies the 47 PNG dimensions/signatures, 47 vector PDFs, manuscript
hash coverage, cover + 46 idea references in Markdown/HTML/TeX, the PDF page
order (cover = page 1, idea plates = pages 2–47, Contents = page 48), and PDF
bookmark anchors. `tests/test_abstracts.py` checks pure helpers, evidence
loading, rendered dimensions, the ≥7 pt font floor and text-extents containment
for representative long-label/long-thesis/long-situation/long-vocabulary/horizon-20
pages (M01, M08, M21, M31, M32, M43, M44, cover), the presence of the decision
situation, benchmark band, sensitivity screen, and state-space block, build/check
CLI behaviour, and the committed 94-file set. `tests/test_paper.py` verifies the
Markdown/HTML/TeX embedding and manifest round-trip.

Visual QA is performed on rendered plates (cover, M01, M08, M21, M31, M32, M34,
M37, M43, M44, M46, and the pages as embedded in the PDF) for label wrapping,
collision-free layout, legibility at 100%, and page placement, supplemented by a
programmatic full-corpus check of text extents against every column, band, and
page boundary; layout constants are versioned in `abstracts.py`.

## 5. Accessibility and limitations

- HTML/Markdown captions are short-alt + prose-caption pairs; the HTML edition
  keeps relative PNG paths, explicit `width`/`height` attributes, lazy loading,
  and responsive CSS (`.graphical-abstract img`), so the accessibility properties
  of the HTML edition are preserved without inflating its size with base64 data.
- The PDF plates are vector files embedded at text width; text is extractable
  and searchable (page 2 text starts with `IDEA GRAPHICAL ABSTRACT · M01` …),
  and each plate has a bookmark. The PDF remains untagged; the HTML edition is
  the structured accessible edition.
- Plates are **illustrative-model communication devices**: they summarize
  hand-authored factored categorical POMDPs, seeded rollouts, and descriptive robustness/
  sensitivity summaries. They are not empirical forecasts, and the benchmark
  band (seed, simplex, baseline, rank, sensitivity, worked-example, and
  state-space figures) is generated only from the same committed JSON files
  used by the paper and catalog.
- Two residual corpus facts are still visible in the plates and are not hidden:
  19/46 models use two actions at seed 0 (their atlas tiles show two bar
  segments) — in 11 the unused action is never policy-optimal on the grid, and
  in 8 it is grid-optimal somewhere but unexercised — and all 46 seed-0
  action+observation traces are distinct (no trace collisions).
