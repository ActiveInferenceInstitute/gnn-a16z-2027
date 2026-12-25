# gnn-a16z-2027

**Forty-six a16z Big Ideas 2027, expressed as forty-six standalone and interoperable
Generalized Notation Notation models — refined for genuine Active Inference, each with
its own evidence-grounded visualization, and reported in an IMRAD research paper.**

This project reads every named contribution in Andreessen Horowitz's *Big Ideas 2027:
Part 1* (21 ideas) and *Part 2* (25 ideas), freezes the source corpus, and turns each
idea or request into:

1. a structured, machine-readable **section** (`ideas/Mxx_<slug>/section.yaml`) with
   attribution, thesis, mechanism, model card, an explicit **Active Inference reading**
   (inference problem, epistemic value, pragmatic value, policy reading),
   interoperability ports, evaluation signals, and limits;
2. a standalone **GNN model** (`ideas/Mxx_<slug>/model.gnn.md`) in canonical GNN v1
   syntax as a 3×3×3 categorical POMDP with state-contingent, belief-sensitive
   dynamics; and
3. a **six-panel evidence figure** (`manuscript/figures/models/Mxx.png`) generated from
   its real GNN matrices and seeded PyMDP rollout.

The same 46 models are composed into explicit cross-model interoperability chains,
run through the live GNN pipeline, analyzed for Active Inference behavior, and
reported in an IMRAD paper with all 46 numbered and named models plus 49 embedded
figures.

> **Epistemic status.** The GNN models are coarse, illustrative formalizations of each
> essay's decision structure. They are not empirical forecasts, tests of the theses,
> or fitted models. The v2 Active Inference quality thresholds are explicit design
> targets chosen after observing the v1 baseline; passing them demonstrates adaptive
> model mechanics, not real-world validity. See
> [`docs/claims_and_limits.md`](docs/claims_and_limits.md).

## Start here

| What | Where |
| --- | --- |
| **IMRAD paper (PDF, 136 pages)** | [`manuscript/gnn-a16z-2027.pdf`](manuscript/gnn-a16z-2027.pdf) · [Markdown](manuscript/gnn-a16z-2027.md) · [HTML](manuscript/gnn-a16z-2027.html) · [LaTeX](manuscript/gnn-a16z-2027.tex) |
| **All 46 ideas catalog** | [`ideas/README.md`](ideas/README.md) (every idea page has its figure, Active Inference reading, and v1→v2 diagnostics) |
| **Visualizations** | [`manuscript/figures/`](manuscript/figures/) · [dashboard](manuscript/figures/fig_active_inference_dashboard.png) · [corpus map](manuscript/figures/fig_corpus_map.png) · [interop chains](manuscript/figures/fig_interop_chains.png) · [protocol](docs/visualization.md) |
| **Active Inference metrics** | [`docs/active_inference_metrics.md`](docs/active_inference_metrics.md) · [`evidence/active_inference_summary.json`](evidence/active_inference_summary.json) · [`evidence/baseline_v1_active_inference.json`](evidence/baseline_v1_active_inference.json) |
| **V2 refinement guide** | [`docs/v2_active_inference_refinement.md`](docs/v2_active_inference_refinement.md) |
| **Evidence report** | [`evidence/report.md`](evidence/report.md) · [`evidence/summary.json`](evidence/summary.json) · [`evidence/validation.json`](evidence/validation.json) |
| **Interoperability** | [`docs/interoperability.md`](docs/interoperability.md) · [`interop/chains.yaml`](interop/chains.yaml) · [`evidence/interop_results.json`](evidence/interop_results.json) |
| **Independent corpus audit** | [`docs/corpus_audit.md`](docs/corpus_audit.md) — PASS, 46/46 bodies match the source |
| **Documentation index** | [`docs/README.md`](docs/README.md) |

## Results at a glance

These are the actual recorded outcomes from the runs committed in this repository.

| Check | Result |
| --- | --- |
| Corpus | 46 contributions (21 Part 1 + 25 Part 2), 6 section groups, 6 explicit calls to builders (M17, M29, M30, M31, M32, M41) |
| Structured sections | 46/46 complete and schema-valid, including the v2 `active_inference` reading; 46 generated idea READMEs with figures and diagnostics |
| GNN strict validation | **46/46** pass `gnn validate --strict` (GNN 2026.12.16, commit `e218900b5a99`; 12 variables, 11 connections each) |
| Triple Play execution | **46/46** extracted to 3×3×3 canonical POMDP, rendered to PyMDP, executed and simulated (PyMDP 1.0.5); all belief trajectories valid |
| V2 Active Inference gates | **46/46** pass (v1 baseline: 7/46). Gates: distinct actions ≥ 2, max single-action share ≤ 0.80, preference gain > 0, EFE recomputation error ≤ 1e-2 |
| Action diversity | Single/two/three-action models: **30/16/0 → 0/26/20** (baseline → refined); mean normalized action entropy **0.154 → 0.743**; mean max action share **0.919 → 0.557** |
| Pragmatic vs epistemic | Mean chosen EU **1.097 → 0.662**; preference gain **1.128 → 0.841**; mean chosen state info gain **0.218 → 0.293**; belief-entropy reduction **+0.170 → −0.023** (not a gate; reported honestly) |
| EFE consistency | Recomputing `neg-EFE = EU + IG` from GNN matrices and PyMDP beliefs matches PyMDP's reported values; max absolute error **4.95 × 10⁻⁷** across 46 models |
| Interoperability | **11 chains** (6 section loops + 5 cross-domain spanning loops), 63 typed edges, **46/46 models covered**; mean edge response rate **0.0992** (min edge 0.0260, max edge 0.2083; 8 seeds × 24 steps = 192 observations per edge); refreshed on the refined v2 matrices |
| Visualizations | **49 PNG figures**: 46 six-panel per-model figures (2800×1900 px at 200 dpi: A/B matrices, C/D/E, closed-loop belief updating, chosen EU/IG + policy probability, diagnostics) + 3 corpus/interoperability summary figures; all 49 embedded in the paper PDF |
| Paper | IMRAD, **136 pages**, **45,193 words**, 46 numbered and named model subsections, 49 embedded figures, 46 generated model cards |
| Audit and tests | Corpus audit PASS; release audit PASS (0 failing checks); full suite with the GNN environment **130 passed, 1 skipped**; project dev environment **125 passed, 6 skipped** (optional matplotlib/live-GNN checks skip cleanly); `ruff` clean |

The v2 refinement deliberately trades single-minded payoff for adaptive policy: balanced,
state-contingent models use more actions and more information-seeking, while mean chosen
EU and preference gain decline relative to a baseline dominated by one action per model.
The 26 two-action models retain a deliberately dominated status-quo/shortcut action;
using all three actions is a stretch goal, not a requirement. Standalone rollouts use
PyMDP's horizon-1 policy selection; figures and metrics diagnose the illustrative model
system, not the world.

## Sources

| Part | URL | Ideas | Section groups |
| --- | --- | ---: | --- |
| Part 1 | <https://www.a16z.news/p/big-ideas-2027-part-1> | 21 | Intelligence Gets Physical; The Company That Learns; Life, Reengineered |
| Part 2 | <https://a16z.com/newsletter/big-ideas-2027-part-2/> | 25 | Trust Under Fire; The New Founder Class; What We Buy, Watch, and Play |
| **Total** | | **46** | |

The raw source pages, clean archives, and extracted paragraph-level corpus are in
`corpus/`. Source text remains the work of the named a16z contributors (see `NOTICE`).

## Repository map

| Path | What is here |
| --- | --- |
| `corpus/` | Archived sources, `ideas.yaml` (46 ideas), manifest, clean markdown. |
| `schema/section.schema.json` | JSON Schema for each structured section, including the required `active_inference` object. |
| `ideas/Mxx_<slug>/` | `model.gnn.md`, `section.yaml`, generated `README.md` (46 of each; each README embeds the model figure and v1→v2 Active Inference diagnostics). |
| `templates/model_3x3.gnn.md` | Canonical GNN 3×3×3 model template. |
| `docs/` | Authoring, v2 refinement, Active Inference metrics, visualization, architecture, verification, interoperability, claims/limits, corpus audit. |
| `src/gnn_a16z_2027/` | Validation, evidence, Active Inference diagnostics/analysis, interoperability runtime, catalog, visualization, and paper builders. |
| `scripts/` | Thin CLIs: `extract_corpus.py`, `validate_repo.py`, `collect_evidence.py`, `score_active_inference.py`, `analyze_active_inference.py`, `build_visualizations.py`, `run_interop.py`, `build_repo.py`, `build_paper.py`, `audit_release.py`. |
| `interop/` | Interoperability chains and design notes. |
| `evidence/` | Official GNN validation/extraction/rendering/PyMDP evidence, Active Inference summaries (v2 refined + v1 baseline), per-model diagnostics, and interop results. |
| `manuscript/` | IMRAD paper sources, narrative, LaTeX, PDF, HTML, per-model cards, and `figures/` (49 PNGs). |
| `tests/` | 131 tests covering corpus, sections, models, validation, evidence, Active Inference diagnostics, interop, visualization, catalog, and paper. |

## Reproduce

```sh
# 1. Point at a checkout of the live GNN repository (its .venv must be installed).
export GNN_HOME=/path/to/Generalized_Notation_Notation
PY="$GNN_HOME/.venv/bin/python"

# 2. Validate every structured section and GNN model with the live GNN pipeline.
"$PY" scripts/validate_repo.py --gnn --verbose

# 3. Check Active Inference quality gates with the real GNN parser + PyMDP (in process).
"$PY" scripts/score_active_inference.py --all --thresholds

# 4. Collect official GNN evidence (validate, extract, render PyMDP, seeded rollout).
"$PY" scripts/collect_evidence.py --workers 3

# 5. Compute/refresh the Active Inference analysis from that evidence.
uv run python scripts/analyze_active_inference.py --label v2_refined --verbose

# 6. Regenerate the 49 evidence-grounded figures (requires matplotlib; use the GNN venv).
"$PY" scripts/build_visualizations.py --out-dir manuscript/figures
"$PY" scripts/build_visualizations.py --check --out-dir manuscript/figures

# 7. Re-run the interoperability chains and check/rebuild catalogs and the IMRAD paper.
"$PY" scripts/run_interop.py
"$PY" scripts/build_repo.py --check
"$PY" scripts/build_paper.py
"$PY" scripts/build_paper.py --check

# 8. Independent release audit over the final artifacts.
uv run python scripts/audit_release.py
```

For the repository's own development environment:

```sh
uv sync --extra dev
uv run pytest
uv run ruff check src scripts tests
```

Equivalently, run the Python suites with the GNN interpreter when the full stack
(including matplotlib and live PyMDP) is available:

```sh
PYTHONPATH=src GNN_HOME="$GNN_HOME" "$PY" -m pytest
```

## Model family at a glance

Every model uses the same GNN v1 section inventory (`GNNSection`, `GNNVersionAndFlags`,
`ModelName`, `ModelAnnotation`, `StateSpaceBlock`, `Connections`,
`InitialParameterization`, `Equations`, `Time`, `ActInfOntologyAnnotation`,
`ModelParameters`, `Footer`, `Signature`) and the same ontology vocabulary. Fixing
three hidden states, three observations, and three actions gives a controlled family
in which domain semantics vary while the interface is shared:

- **Standalone:** each `model.gnn.md` validates with `gnn validate --strict`, extracts
  to a canonical POMDP, renders to PyMDP, and runs a seeded rollout.
- **Active Inference:** each v2 model's transitions make action suitability depend on
  the inferred state; the `Equations` block names EU, expected state information gain
  IG, `neg-EFE = EU + IG`, and the policy posterior. The official evidence and
  `docs/active_inference_metrics.md` document the exact conventions.
- **Visualized:** each model's six-panel figure is generated from its GNN matrices and
  PyMDP rollout evidence and embedded in the paper, its idea README, and the catalog.
- **Interoperable:** each model exposes its action vector as a typed decision signal
  and consumes upstream signals as observations. `interop/chains.yaml` wires models
  into six section loops plus five cross-domain spanning loops; the interop runtime
  drives coupled belief-update and action-selection loops and compares them with
  autonomous baselines.

## License

Code and GNN model specifications: Apache-2.0 (`LICENSE`). Prose and documentation:
CC BY 4.0. Archived a16z source texts remain the property of their authors and
publisher and are included only as cited research input (`NOTICE`). This project is
not affiliated with or endorsed by Andreessen Horowitz.
