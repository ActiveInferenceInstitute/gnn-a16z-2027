# Repository architecture

`gnn-a16z-2027` turns the 46 contributions in a16z's *Big Ideas 2027* Parts 1 and
2 into a modular corpus of standalone, interoperable Generalized Notation
Notation (GNN) models and an IMRAD research paper. The architecture keeps one
directory per idea, one frozen source of metadata, and one direction of
derivation: source corpus → idea modules → validation and evidence →
interoperability → manuscript, with generated READMEs as derived views.

## Data flow

```text
corpus/ideas.yaml + archived source snapshots in corpus/sources/
  frozen identity per idea: code, number, slug, batch, planned_model_name,
  part, section, title, contributors, contributor_team, source metadata
        │
        ▼
ideas/Mxx_<slug>/  (46 independent idea modules)
  section.yaml    structured section + model card (schema/section.schema.json)
  model.gnn.md    standalone GNN v1 factored categorical POMDP
  README.md       generated overview (scripts/build_repo.py; never hand-edited)
        │
        ├──► validation
        │      in-repo schema/metadata/excerpt/GNN-text checks
        │        (src/gnn_a16z_2027/validate.py, scripts/validate_repo.py)
        │      + live GNN `validate --strict`
        │      └─► evidence/validation.json  (authoritative validation report)
        │
        ├──► evidence
        │      live GNN pipeline per model in a real environment:
        │      validate → extract → render (PyMDP) → seeded rollout
        │      (scripts/collect_evidence.py, src/gnn_a16z_2027/evidence.py)
        │      └─► evidence/models/<code>/ + evidence/summary.json + evidence/report.md
        │
        ├──► interoperability
        │      typed ports declared per section; chains wire exposed outputs to
        │      consumed inputs and run coupled vs. autonomous loops
        │      (interop/, scripts/run_interop.py — see --help)
        │      └─► evidence/... (run outputs and comparisons as written by the runner)
        │
        ├──► catalog / README generation
        │      ideas/Mxx_<slug>/README.md and ideas/README.md rendered
        │      deterministically from section.yaml + corpus metadata
        │      (src/gnn_a16z_2027/catalog.py, scripts/build_repo.py)
        │      └─► drift gate: scripts/build_repo.py --check
        │
        ▼
manuscript/  IMRAD paper sources and rendered PDF/HTML
             (scripts/build_paper.py — see --help)
```

Generated READMEs contain no hand-written results. In v3, per-idea READMEs render
auto-numbered equations, worked two-step tables, multi-seed/state-contingency/sensitivity
diagnostics, and scale-free payoff values directly from committed evidence JSON via
`src/gnn_a16z_2027/catalog.py`; the underlying numbers live only in evidence files
produced by real runs. `scripts/build_repo.py --check` detects drift between the
generated pages and that evidence.

## File map

| Path | Role | Notes |
| --- | --- | --- |
| `corpus/` | Frozen source corpus and provenance | Raw archived HTML, clean markdown archives, `ideas.yaml` (authoritative corpus), `ideas.json` mirror, `manifest.json` hashes/metadata. |
| `schema/section.schema.json` | JSON Schema 2.0 (draft 2020-12) for `section.yaml` | Factored state factors/modalities/actions, 4–8 custom elements, required `active_inference` and `scholarship`; shapes, enums, ranges, and metadata constants are enforced. |
| `templates/model_factored.gnn.md` | Canonical GNN factored model template | Canonical 13 GNN sections, two state factors, observation modalities, factorized `A_m`/`B_f`/`C_m`/`D_f`/`E`, per-factor `action_next_state_previous_state` declarations, and ontology mappings. `templates/model_3x3.gnn.md` is retained as the legacy 3×3×3 reference. |
| `ideas/Mxx_<slug>/` | One module per frozen contribution | Contains authored `section.yaml` and `model.gnn.md`, plus generated `README.md`. |
| `ideas/README.md` | Generated catalog of all 46 ideas | Counts by part and section group; table of codes, model names, titles, contributors, teams, section, and file links; notes on reading a section. |
| `src/gnn_a16z_2027/paths.py` | Shared path constants and YAML/JSON helpers | Repository root, directory constants, YAML loading/writing, corpus and section loaders. |
| `src/gnn_a16z_2027/validate.py` | In-repo validator | Schema 2.0 validation, corpus metadata consistency, verbatim excerpt check, placeholder detection, factored GNN text/structure checks, suffix pairing and composed-matrix validation, optional live GNN `validate --strict`; builds the JSON report. |
| `src/gnn_a16z_2027/gnn.py` | Thin wrapper around the external GNN CLI | Locates the GNN executable (`GNN_BIN`, `GNN_HOME`, or `PATH`) and Python (`GNN_PYTHON`, `GNN_HOME`, or sibling), calls `validate` / `extract` / `render`, and runs rendered scripts in a caller-supplied clean working directory. |
| `src/gnn_a16z_2027/evidence.py` | Evidence collection pipeline | Runs validate/extract/render/simulation per model, checks extracted cardinalities and shapes, records provenance and hashes, writes per-model and aggregate evidence. |
| `src/gnn_a16z_2027/catalog.py` | Deterministic catalog/README generator | Loads corpus + sections, detects incomplete/missing sections, renders per-idea READMEs and the ideas index, writes only marked generated files, supports check mode. |
| `src/gnn_a16z_2027/cli.py` | `gnn-a16z` console entry point | Includes the `validate` subcommand; additional subcommands are added by their integration lanes. |
| `scripts/extract_corpus.py` | Corpus extractor | Rebuilds `corpus/ideas.yaml`, JSON mirror, manifest, and clean markdown from archived raw HTML; `--write-skeletons` writes missing skeleton sections without overwriting existing files. |
| `scripts/validate_repo.py` | Validator CLI | Select or validate all codes; `--gnn`/`--no-gnn`, `--codes`, `--json`, `--verbose`, `--only-existing`, `--write-report`. See `--help`. |
| `scripts/collect_evidence.py` | Evidence collection CLI | Drives real GNN validate/extract/render/PyMDP rollouts and writes `evidence/`; options include `--codes`, `--out-dir`, `--workers`, `--timeout`, `--only-existing`, `--skip-simulation`, `--keep-going`, `--verbose`. See `--help` and `evidence/README.md`. |
| `scripts/build_repo.py` | Catalog/README builder CLI | Regenerates `ideas/README.md` and all per-idea `README.md` files; `--check` compares without writing; `--only-existing` is a warned dev mode for incomplete checkouts; `--verbose` lists files. See `--help`. |
| `scripts/run_interop.py` | Interoperability runner entry point | Named in the top-level README quick start; runs the cross-model chains under `interop/` and records run outputs. Owned by the interoperability lane; see `--help` for options. |
| `scripts/build_paper.py` | Manuscript builder entry point | Named in the top-level README quick start; builds the IMRAD paper in `manuscript/` from repository sources and evidence. Owned by the paper lane; see `--help` for options. |
| `scripts/audit_release.py` | Independent release acceptance audit | Checks integrated corpus, models, generated READMEs, evidence, interoperability coverage, and paper artifacts; `--json` for machine-readable output. See `--help`. |
| `tests/` | Automated tests | Unit and integration tests for corpus, sections, models, validation, evidence, and catalog generation. Tests run without `GNN_HOME`; tests that need the live GNN stack skip when it is unavailable. |
| `evidence/` | Real-run evidence | `evidence/README.md` (guide and `summary.json` schema), `validation.json` (authoritative validation report), `summary.json`, `report.md`, and `models/<code>/` artifacts. Never hand-edited. |
| `interop/` | Interoperability definitions and outputs | `interop/chains.yaml` and chain/bundle files wiring model ports; outputs are recorded by the runner. |
| `manuscript/` | IMRAD paper sources and rendered artifacts | Paper sources, LaTeX, PDF and offline HTML as produced by the paper builder. |
| `docs/` | Guides | Authoring, architecture, claims and limits, verification, and the independent corpus audit. |
| `.github/workflows/ci.yml` | CI | `tests` job on Python 3.12 and 3.14 without GNN; `gnn-validation` job against a pinned GNN checkout. |

### V2 additions (Active Inference refinement, diagnostics, visualizations)

| Path | Role |
| --- | --- |
| `docs/v2_active_inference_refinement.md` | Contract for the v2 refinement pass: matrix design, required `active_inference` section fields, thresholds, real GNN/PyMDP scoring loop. |
| `src/gnn_a16z_2027/active_inference.py` | Exact horizon-1 EU/IG/neg-EFE decomposition, policy posterior, Active Inference diagnostics, and fast in-process GNN PyMDP scorer. |
| `scripts/score_active_inference.py` | Authoring/quality-gate CLI: real GNN parser + PyMDP with `--thresholds` for one, several, or all 46 models. |
| `src/gnn_a16z_2027/active_analysis.py`, `scripts/analyze_active_inference.py` | Aggregate/per-model Active Inference analysis from committed evidence; writes `evidence/active_inference_summary.json`, `evidence/active_inference/Mxx.json`, and preserves `evidence/baseline_v1_active_inference.json`. |
| `src/gnn_a16z_2027/visualize.py`, `scripts/build_visualizations.py` | Deterministic figure pipeline: 46 six-panel model figures (`manuscript/figures/models/Mxx.png`) and 3 summary figures (corpus map, Active Inference dashboard, interoperability chains). |
| `docs/active_inference_metrics.md`, `docs/visualization.md` | Formulas, conventions, schemas, figure panel semantics, rebuild commands, and epistemic caveats. |
| `manuscript/figures/` | Committed PNG figures generated from `evidence/models/Mxx/{extracted,simulation}.json` and the committed corpus/sections. |
| `evidence/active_inference/` | Per-model compact Active Inference diagnostics (metrics, threshold checks, baseline/refined labels). |

The v2 data flow extends v1 at the evidence stage: refined `model.gnn.md` and
`section.yaml` -> `scripts/score_active_inference.py --thresholds` during authoring
-> official `scripts/collect_evidence.py` (full GNN render + generated-script PyMDP)
-> `scripts/analyze_active_inference.py --label v2_refined` ->
`scripts/build_visualizations.py` -> catalog and manuscript rebuilds.

### V3 additions (remediation, formalisms, analyses, red-team audit)

| Path | Role |
| --- | --- |
| `docs/red_team_{science,code,paper,models}.md` | Independent v2 red-team reports (claims/statistics, code/reproducibility, scholarship/layout/figures, models/semantics). |
| `docs/red_team_remediation.md` | Finding-to-fix mapping, verification, and residual limitations. |
| `src/gnn_a16z_2027/formalisms.py`, `scripts/build_worked_examples.py` | Single source of truth for auto-numbered definitions/gates/protocols/equations; generated worked two-step (t=0 policy, t=1 belief update) EFE calculations for all 46 models (`evidence/worked_examples/`). |
| `src/gnn_a16z_2027/robustness.py`, `scripts/run_robustness.py` | Multi-seed (0–4) robustness, one-factor sensitivity perturbations, and paired v1/v3 bootstrap analysis (`evidence/robustness_summary.json`). |
| `src/gnn_a16z_2027/state_contingency.py`, `scripts/analyze_state_contingency.py` | Belief-simplex optimal-action/IG diagnostics plus scale-free normalized payoff metrics (`evidence/state_contingency_summary.json`, `evidence/normalized_metrics_summary.json`). |
| `src/gnn_a16z_2027/interop_sensitivity.py`, `scripts/run_interop_sensitivity.py` | Seed-block and horizon sensitivity of the interoperability chains (`evidence/interop_sensitivity.json`). |
| `src/gnn_a16z_2027/paper_tables.py` | Per-format `TableSpec` rendering (GFM pipe tables, LaTeX longtable/tabularx, accessible HTML). |
| `src/gnn_a16z_2027/visualize.py` (v3), `manuscript/figures/models_pdf/`, `manuscript/figures/pdf/` | Print-legible 6.2 in main figures: 300 dpi PNG and vector PDF companions for all 46 model and 3 summary figures (98 files). |
| `src/gnn_a16z_2027/abstracts.py`, `scripts/build_graphical_abstracts.py`, `manuscript/figures/graphical_abstract_cover.{png,pdf}`, `manuscript/figures/abstracts/` | Cover graphical abstract (PDF page 1) and 46 full-page idea graphical abstracts (PDF pages 2–47), each 6.2 × 8.52 in as PNG + vector PDF (94 files); all content derived from committed evidence. |
| `manuscript/generated/manifest.json` (schema 2.0) | SHA-256 manifest of paper inputs/outputs; `scripts/build_paper.py --check` detects stale or tampered sources and outputs. |
| `scripts/audit_release.py`, `tests/test_audit_release.py` | Hash/value/invariant release audit with tamper-detection tests. |
| `src/gnn_a16z_2027/{validate,active_inference,paths,evidence}.py` (hardened) | Fail-closed matrix/metric validation, strict YAML/JSON parsing, deterministic extraction date, and host-path sanitization. |

The v3 data flow adds: remediated `model.gnn.md` + `section.yaml` -> strict
in-repo and GNN validation -> official evidence -> active inference summary ->
worked examples, robustness/sensitivity, state-contingency/normalized metrics,
and interop sensitivity -> regenerated main figures (PNG + vector PDF) and
full-page graphical abstracts (cover + one plate per idea, PNG + vector PDF) ->
catalog and manuscript rebuilds -> hash-manifested release audit.

## Sources of truth and invariants

- **Frozen corpus spine.** `corpus/ideas.yaml` fixes the 46 codes (`M01`–`M46`),
  publication order, slugs, planned model names, section groups, contributors,
  teams, and source URLs/anchors/headings. Never edit it to make an individual
  model fit; metadata in `section.yaml` must match it.
- **Sections are structured sources of truth.** `section.yaml` carries the idea
  summary, model card, interoperability ports, evaluation signals, and limits. It
  must conform to `schema/section.schema.json`; `source.excerpt` must be a
  verbatim substring of one of that idea's corpus paragraphs.
- **Models hold the numbers.** `model.gnn.md` is the standalone GNN v1 file with
  canonical sections, the fixed 12 variables and 11 connections, illustrative
  matrices/vectors `A`, `B`, `C`, `D`, `E`, and the declared
  `action_next_state_previous_state` B convention. Generated READMEs summarize
  the model card qualitatively and link to `model.gnn.md`; they never duplicate
  or assert results.
- **Generated files are derived.** `ideas/README.md` and each
  `ideas/Mxx_<slug>/README.md` are rendered deterministically by
  `scripts/build_repo.py`; each begins with a generated-file marker. The builder
  refuses to overwrite a target README that lacks the marker, and `--check` fails
  on any missing or stale generated file. Never hand-edit generated READMEs;
  edit `section.yaml` (or corpus metadata through its owning lane) and rebuild.
- **Evidence comes only from real runs.** Validation, extraction, rendering,
  simulation, and interoperability numbers are produced by running the live GNN
  pipeline and recorded under `evidence/`. `evidence/validation.json` is the
  authoritative validation report; `evidence/models/<code>/summary.json` is the
  per-model entry. Do not hand-write evidence or quote numbers that are not in
  evidence files.
- **The 46 count is structural.** Validator, catalog, tests, and CI expect 46
  ideas. Adding a 47th contribution is a corpus/plan change touching extraction,
  schema/validator expectations, catalog, CI, and paper—not a one-idea edit.

## Single-writer, modular workflow

Work is split so parallel writers do not edit the same files:

- **Idea directories are exclusive.** A batch author owns only their assigned
  `ideas/Mxx_<slug>/` directories (batch assignments are recorded in
  `corpus/ideas.yaml` / `corpus/manifest.json`). Two authors never write the same
  idea directory concurrently, so 46 idea modules can be authored and reviewed in
  parallel without merge conflicts between idea directories.
- **Integration lanes own shared surfaces.** Corpus/extraction, validation and
  evidence, interoperability, paper, and catalog/docs/CI are separate lanes with
  explicitly scoped files. Shared files (`corpus/`, `schema/`,
  `src/gnn_a16z_2027/`, `scripts/`, shared docs, generated catalog/READMEs) are
  changed only by the lane that owns them, in an isolated worktree branch.
- **Generated files are regenerated at integration time.** Authors preview with
  `scripts/build_repo.py --only-existing` (which warns about skipped ideas and
  marks them pending in the catalog) but do not commit partial-run generated
  READMEs. After branches merge, the catalog lane/orchestrator runs the full
  builder against all 46 complete sections and commits the generated READMEs;
  `scripts/build_repo.py --check` is the drift gate.
- **Evidence is regenerated, not merged by hand.** Partial-run evidence goes to a
  temporary `--out-dir`; only complete, real runs write to `evidence/` (see
  `evidence/README.md`).
- **Conflicts are small and local.** Because each idea is one directory and its
  README is generated, merges rarely conflict; conflicts that do occur are in
  shared generator/docs/config files and are resolved by the owning lane. After
  resolving, re-run validation, tests, and the catalog check.

## How to add or revise one idea without touching others

"Adding" an idea in this repository means completing the frozen directory for an
existing code (`M01`–`M46`) or extending one idea's files; all 46 codes already
exist in the corpus. It does not mean appending a 47th contribution (see the
structural 46-count invariant above).

1. **Locate the frozen entry.** Read the idea's entry in `corpus/ideas.yaml`
   (code, number, slug, planned model name, source paragraphs). Its directory is
   `ideas/Mxx_<slug>/`. Touch no other `ideas/Mxx_*` directory and no
   `corpus/`, `schema/`, shared `src/`, or `scripts/` file.
2. **Complete or revise `section.yaml`.** Keep every frozen metadata field
   unchanged (code, number, slug, part, section, title, contributors, team, source
   URL/anchor/heading, `gnn_model.name`, `model_class`, `call_to_builders`). Fill
   or update the content fields per `schema/section.schema.json` and
   `docs/model_authoring.md`: verbatim `source.excerpt`, thesis, request or
   prediction, mechanism, bottleneck, three indexed hidden states, observations,
   and actions, preference, dynamics, prior, key tradeoff, horizon, consumes and
   exposes ports, conditional evaluation signals, and candid limits (including
   that the model is a coarse illustrative POMDP, not an empirical forecast).
3. **Complete or revise `model.gnn.md`.** Start from `templates/model_3x3.gnn.md`
   and keep the canonical GNN v1 sections in order, the 12 variables, the 11
   connections, and the 12 ontology mappings. Use the exact planned model name,
   match `ModelTimeHorizon`/`num_timesteps` to the section horizon, and declare
   `b_tensor_order: action_next_state_previous_state` in both the
   `InitialParameterization` comment and `ModelParameters`. Matrix entries are
   explicit illustrative priors designed for this idea, not fitted values.
4. **Validate just this idea.**
   ```sh
   export GNN_HOME=/path/to/Generalized_Notation_Notation
   PY="$GNN_HOME/.venv/bin/python"
   "$PY" scripts/validate_repo.py --codes Mxx --gnn --verbose
   ```
   It must report the code as `PASS` (or `OK` for the run). Direct strict
   validation of the model file is shown in `docs/verification.md`.
5. **Preview the generated README if useful.** Use a scratch copy or run
   `uv run python scripts/build_repo.py --only-existing --verbose` to preview;
   do not commit partial-run generated READMEs. In the final full tree, the full
   builder regenerates all READMEs and `--check` must pass.
6. **Collect evidence for the changed model only when it is final.** Real GNN
   evidence is produced by `scripts/collect_evidence.py` (to a temporary
   `--out-dir` while developing; the full evidence run writes `evidence/`). Never
   hand-edit evidence or copy numbers into prose. See `evidence/README.md` and
   `docs/verification.md`.
7. **Commit only your scope and report validation output.** After merge, the
   integration workflow regenerates catalog READMEs and evidence as needed, runs
   the full verification ladder, and checks `evidence/validation.json` as the
   authoritative report.
