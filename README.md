# gnn-a16z-2027

[![Concept DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25643073.svg)](https://doi.org/10.5281/zenodo.25643073)
[![Version DOI v5.0.0](https://zenodo.org/badge/DOI/10.5281/zenodo.25646329.svg)](https://doi.org/10.5281/zenodo.25646329)
[![GitHub release v5.0.0](https://img.shields.io/badge/release-v5.0.0-blue.svg)](https://github.com/ActiveInferenceInstitute/gnn-a16z-2027/releases/tag/v5.0.0)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

**Forty-six a16z Big Ideas 2027, expressed as forty-six standalone and interoperable
Generalized Notation Notation models — remediated through independent red-team audit
into minimal horizon-1 Active Inference models with situation-specific generative
parameters, a required structured scholarship rationale for every model, refreshed
model cards, worked two-step derivations,
a cover graphical abstract, one full-page graphical abstract per idea, print-legible
vector figures, robustness and sensitivity analyses, and an IMRAD research paper.**

This project reads every named contribution in Andreessen Horowitz's *Big Ideas 2027:
Part 1* (21 ideas) and *Part 2* (25 ideas), freezes the source corpus, and turns each
idea or request into:

1. a structured, machine-readable **section** (`ideas/Mxx_<slug>/section.yaml`) with
   attribution, thesis, mechanism, model card, an explicit **Active Inference reading**
   (inference problem, epistemic value, pragmatic value, policy reading), a required
   structured **scholarship** block (source grounding, modeling choices, parameter
   rationale, empirical anchors, rival explanations, policy reading, revision
   conditions), interoperability ports, evaluation signals, and candid limits;
2. a standalone **GNN model** (`ideas/Mxx_<slug>/model.gnn.md`) in canonical GNN v1
   syntax as a 3×3×3 categorical POMDP with state-contingent, belief-sensitive
   dynamics and corrected, explicit equations; and
3. a **print-legible six-panel evidence figure** (`manuscript/figures/models/Mxx.png`
   at 300 dpi plus a vector `models_pdf/Mxx.pdf`) generated from its real GNN matrices
   and seeded PyMDP rollout, together with an auto-numbered worked two-step example (t=0 policy and t=1 belief update)
   and a **full-page idea graphical abstract** (`manuscript/figures/abstracts/Mxx.{png,pdf}`).

The same 46 models are composed into explicit cross-model interoperability chains
(11 chains, 63 typed edges), run through the live GNN pipeline, analyzed for Active
Inference behavior and robustness, and reported in an IMRAD paper that opens with a
full-page **cover graphical abstract** (PDF page 1) and **one full-page graphical
abstract per idea** (PDF pages 2–47), followed by all 46 numbered and named models,
auto-numbered formalisms, 59 tables, and 49 main figures.

> **Epistemic status.** The GNN models are coarse, illustrative formalizations of each
> essay's decision structure. They are not empirical forecasts, tests of the theses,
> or fitted models. The recorded design criteria were chosen after observing the v1
> baseline, v3 remediation used multi-seed diagnostics, v4.0.0 re-authored each
> model's observation confusions and action mechanisms for its situation, and v5.0.0
> added structured scholarship and refined domain mechanics across all 46 sections:
> passing the checks demonstrates adaptive model mechanics and heterogeneity of this
> authored artifact family, not real-world validity. Four independent red-team audits and their
> finding-by-finding remediation are recorded in
> [`docs/red_team_remediation.md`](docs/red_team_remediation.md). See also
> [`docs/claims_and_limits.md`](docs/claims_and_limits.md).

## Start here

| What | Where |
| --- | --- |
| **IMRAD paper (PDF, 381 pages)** | [`manuscript/gnn-a16z-2027.pdf`](manuscript/gnn-a16z-2027.pdf) · [Markdown](manuscript/gnn-a16z-2027.md) · [HTML (1.8 MB, relative figures)](manuscript/gnn-a16z-2027.html) · [LaTeX](manuscript/gnn-a16z-2027.tex) |
| **Cover + 46 full-page idea graphical abstracts** | [cover](manuscript/figures/graphical_abstract_cover.pdf) · [`manuscript/figures/abstracts/`](manuscript/figures/abstracts/) (PDF pages 1 and 2–47) · [`docs/graphical_abstracts.md`](docs/graphical_abstracts.md) |
| **All 46 ideas catalog** | [`ideas/README.md`](ideas/README.md) (every idea page has its figure, auto-numbered equations, worked two-step example (t=0 policy and t=1 update), structured scholarship, regenerated v5.0.0 evidence under the v3 catalog schema, multi-seed/state-contingency/sensitivity diagnostics, and limits) |
| **Canonical formalisms** | [`docs/formalisms.md`](docs/formalisms.md) · [`docs/formalisms` registry](src/gnn_a16z_2027/formalisms.py) · [worked examples](evidence/worked_examples_summary.json) |
| **Visualizations** | [`manuscript/figures/`](manuscript/figures/) · [dashboard](manuscript/figures/fig_active_inference_dashboard.png) · [corpus map](manuscript/figures/fig_corpus_map.png) · [interop chains](manuscript/figures/fig_interop_chains.png) · [protocol](docs/visualization.md) |
| **Active Inference metrics** | [`docs/active_inference_metrics.md`](docs/active_inference_metrics.md) · [`evidence/active_inference_summary.json`](evidence/active_inference_summary.json) · [`evidence/baseline_v1_active_inference.json`](evidence/baseline_v1_active_inference.json) |
| **Robustness & sensitivity** | [`docs/robustness_analysis.md`](docs/robustness_analysis.md) · [`docs/state_contingency_analysis.md`](docs/state_contingency_analysis.md) · [`docs/interop_sensitivity.md`](docs/interop_sensitivity.md) |
| **Red-team audit & remediation** | [`docs/red_team_remediation.md`](docs/red_team_remediation.md) · [science](docs/red_team_science.md) · [code](docs/red_team_code.md) · [paper](docs/red_team_paper.md) · [models](docs/red_team_models.md) |
| **Scholarship notes** | [`docs/scholarship_notes.md`](docs/scholarship_notes.md) · [`manuscript/references.bib`](manuscript/references.bib) (43 verified author–date entries) |
| **V2 refinement guide** | [`docs/v2_active_inference_refinement.md`](docs/v2_active_inference_refinement.md) |
| **Evidence report** | [`evidence/report.md`](evidence/report.md) · [`evidence/summary.json`](evidence/summary.json) · [`evidence/validation.json`](evidence/validation.json) |
| **Interoperability** | [`docs/interoperability.md`](docs/interoperability.md) · [`interop/chains.yaml`](interop/chains.yaml) · [`evidence/interop_results.json`](evidence/interop_results.json) |
| **Independent corpus audit** | [`docs/corpus_audit.md`](docs/corpus_audit.md) — PASS, 46/46 bodies match the source |
| **Documentation index** | [`docs/README.md`](docs/README.md) |

## Citation and DOIs

**Release v5.0.0 (2026-12-25).** The stable **concept DOI** (cite this) is
[**10.5281/zenodo.25643073**](https://doi.org/10.5281/zenodo.25643073); the
immutable **version DOI** for this release is
[**10.5281/zenodo.25646329**](https://doi.org/10.5281/zenodo.25646329)
([Zenodo record](https://zenodo.org/records/25646329);
[GitHub release v5.0.0](https://github.com/ActiveInferenceInstitute/gnn-a16z-2027/releases/tag/v5.0.0)).
The same identifiers are recorded in [`CITATION.cff`](CITATION.cff),
[`codemeta.json`](codemeta.json), [`.zenodo.json`](.zenodo.json), and
[`manuscript/publication.json`](manuscript/publication.json).

> Friedman, Daniel Ari. 2026. *gnn-a16z-2027: Forty-Six Big Ideas 2027 as
> Standalone and Interoperable Generalized Notation Notation Models*. Version
> 5.0.0. Active Inference Institute. https://doi.org/10.5281/zenodo.25643073

Code and GNN model specifications are licensed Apache-2.0 (see [`LICENSE`](LICENSE));
prose and documentation are CC BY 4.0; archived a16z source quotations remain
the property of their authors and publisher (see [`NOTICE`](NOTICE)).

## Results at a glance

These are the actual recorded outcomes from the runs committed in this repository
(seed 0 is the design seed; seeds 0–4 are the robustness evaluation seeds; v5.0.0
enriched all 46 models' structured scholarship and domain mechanics and regenerated
all evidence and analyses).

| Check | Result |
| --- | --- |
| Corpus | 46 contributions (21 Part 1 + 25 Part 2), 6 section groups, 6 explicit calls to builders (M17, M29, M30, M31, M32, M41) |
| Structured sections | 46/46 complete and schema-valid with v5 `active_inference` readings and required structured `scholarship` blocks; 46 generated idea READMEs with figures, equations, scholarship, worked examples, and diagnostics |
| GNN strict validation | **46/46** pass `gnn validate --strict` (GNN 2026.12.16, commit `2a52a600b3b8`; 12 variables, 11 connections each) plus independent in-repo matrix validation (fail-closed on non-finite, non-stochastic, wrong-orientation matrices) |
| Triple Play execution | **46/46** extracted to 3×3×3 canonical POMDP, rendered to PyMDP, executed and simulated (PyMDP 1.0.5); all belief trajectories valid |
| Recorded design criteria (seed 0) | **46/46** meet all recorded criteria (v1 baseline: 7/46): `distinct_actions ≥ 2` (implied by the behavioral criterion), `max_action_share ≤ 0.80`, `preference_gain > 0`, EFE recomputation error ≤ 1e-2 |
| Action diversity (seed 0) | Single/two/three-action models: **30/16/0 → 0/19/27** (v1 baseline → v5.0.0); mean normalized action entropy **0.154 → 0.761**; mean max action share **0.919 → 0.553**; 19 two-action models (11 leave a never-policy-optimal foil unused; 8 leave a grid-optimal action unexercised at seed 0) |
| Multi-seed robustness (seeds 0–4) | **230/230** model-seed runs meet recorded criteria; **46/46** models pass all five seeds (pre-remediation v2: 208/230, 33/46) |
| Parameter sensitivity (seed 0) | Recorded-criteria passes out of 184 per condition: baseline 184; `c_scale_0.5` 183 (45/46 models preserve all); `c_scale_1.5` 184 (46/46); `b_mix_uniform_0.2` 183 (45/46); `a_mix_uniform_0.2` 177 (40/46); `d_mix_uniform_0.3` 182 (44/46); `gamma_8` 183 (45/46); `gamma_32` 184 (46/46) |
| Pragmatic vs epistemic (seed 0) | Mean chosen EU **1.097 → 0.510**; raw preference gain **1.128 → 0.658**; scale-free normalized PG **0.253 → 0.147** (paired CI [−0.128, −0.081], 3 up/43 down); quantile chosen EU **0.741 → 0.591** (CI [−0.172, −0.129], 0 up/46 down); mean chosen info gain **0.218 → 0.223** (CI [−0.019, 0.029], includes zero); belief-entropy reduction **+0.170 → −0.155** (not a gate; seed-unstable) |
| Payoff drop decomposition | Raw PG drop −0.471 nats: 99.7% within-model normalized change, 0.3% `C`-range scaling (Shapley C-scale share −0.3%; exploratory descriptive decomposition) |
| Belief-simplex state contingency | 231-point grid (step 0.05, 0 ties): **35** models have 3 EFE-optimal actions, **11** have 2, none has 1; every observed action is grid-optimal (mean fraction 1.000); 8 models leave at least one grid-optimal action unexercised at seed 0 (mean grid-optimal observed fraction 0.942) |
| EFE consistency & worked examples | Max seed-0 `neg-EFE` recomputation error **3.51 × 10⁻⁷**; 46/46 worked t=0 policies match PyMDP within tolerance (max `|Δneg-EFE|` **3.04 × 10⁻⁷**, max `|Δq(π)|` **5.89 × 10⁻⁷**), EU/IG term decompositions sum to the reported values, and 46/46 t=1 belief updates match PyMDP `beliefs[1]` (max `|Δq1|` **8.89 × 10⁻⁸**) |
| Interoperability | **11 chains** (6 section loops + 5 spanning loops), 63 typed edges (0 semantic-type mismatches vs target `consumes`), **46/46 models covered by construction**; default mean edge response rate **0.091518** (min 0.005208, max 0.239583); sensitivity condition means 0.0845–0.0961, chain-rank correlation 0.85–0.95, 0 degenerate edges in four conditions (1 at T=12) |
| Visualizations & graphical abstracts | **192 figure files**: **(a)** 98 main-figure files — 46 six-panel per-model figures (6.2×4.3 in, 300 dpi PNG at 1860 px wide + vector PDF) and 3 summary figures (PNG + vector PDF); **(b)** 94 graphical abstract files — cover plate + 46 idea plates (6.2×8.52 in, 300 dpi PNG at 1860×2556 px + vector PDF). Printed text ≥ 7 pt; PDF embeds 49 vector main figures and 47 full-page vector plates |
| Paper | IMRAD, **381 pages**, **151,769 words** (Markdown), **cover graphical abstract (p. 1) + 46 full-page idea graphical abstracts (pp. 2–47)** with decision situation, benchmark/performance, sensitivity, and state-space matrices, 46 numbered model subsections with structured scholarship rationale, auto-numbered equations `(Mxx.1)`–`(Mxx.5)` and worked t=0 policy / t=1 belief-update tables, canonical formalisms (Table 1, Definitions 1–9, Gate 1, Protocols 1–2, 23 equations), 59 numbered tables, 49 vector main figures, 3-level TOC starting p. 48, open numbered PDF bookmarks incl. `ga-cover`/`ga-section`/`ga-M01`–`ga-M46`, 46-entry linked Model Index, manifest schema 2.1 with 538 input hashes (paper version 5.0, release 5.0.0) |
| Layout & links | Side margins **0.95 in** (left/right; text block 68.4–543.6 pt; measured 67.8–543.6 pt, 0 words outside it), top 0.9 in / bottom 0.95 in, 11 pt type, `linestretch` 1.08; every alphanumeric body hyperlink across all 381 pages (`598 body link spans on 129 pages: 538 internal, 60 external, 197 unique targets; Contents page 69 red spans`) dark red `#B00020`; HTML red links incl. print CSS, relative figures, 1.8 MB |
| Audit and tests | Corpus audit PASS; release audit **PASS 91/91 checks** (incl. whole-document red-link scan, worked t=1/EU-IG decomposition recomputation, graphical-abstract plate/page-order/hash checks, and 21 tamper/staleness tests); full suite with the GNN environment **282 passed, 1 skipped** (live-GNN/matplotlib tests exercise the real stack; project dev environment skips those live checks cleanly); `ruff check src scripts tests` clean |

The v3 remediation, v4.0.0 model-specific redesign, and v5.0.0 scholarship enrichment
deliberately trade single-minded payoff for adaptive policy: balanced, state-contingent
models use more actions, while mean chosen EU and raw preference gain decline relative
to a baseline dominated by one action per model; 99.7% of the raw PG decline survives
scale-free normalization. Standalone rollouts use PyMDP's horizon-1 policy selection;
figures and metrics diagnose the illustrative model system, not the world. The v5.0.0
corpus has 46 distinct `A` matrices and 46 distinct seed-0 action+observation traces
(46 distinct action traces, 46 distinct observation traces, 31 action-count profiles;
minimum pairwise `max(|ΔA|,|ΔB|) = 0.18`, median 0.48, no identical matrix pairs).
Nineteen models use two actions at seed 0: in 11 the unused action is a
never-policy-optimal foil, and in 8 it is grid-optimal somewhere but unexercised.
Every section carries a structured `scholarship` rationale block rendered in its catalog
card and manuscript subsection.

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
| `ideas/Mxx_<slug>/` | `model.gnn.md`, `section.yaml`, generated `README.md` (46 of each; each README embeds the model figure, auto-numbered equations, worked t=0 example, v3 diagnostics, and limits). |
| `templates/model_3x3.gnn.md` | Canonical GNN 3×3×3 model template. |
| `docs/` | Authoring, v2 refinement, active inference metrics, formalisms, robustness, state contingency, interop sensitivity, scholarship notes, four red-team reports and remediation record, visualization, graphical abstracts, architecture, verification, interoperability, claims/limits, corpus audit. |
| `src/gnn_a16z_2027/` | Validation, evidence, Active Inference diagnostics/analysis, formalisms, robustness, state contingency, interoperability runtime/sensitivity, catalog, visualization, graphical abstracts, paper/table builders, and release audit support. |
| `scripts/` | Thin CLIs: `extract_corpus.py`, `validate_repo.py`, `collect_evidence.py`, `score_active_inference.py`, `analyze_active_inference.py`, `build_worked_examples.py`, `analyze_state_contingency.py`, `run_robustness.py`, `run_interop.py`, `run_interop_sensitivity.py`, `build_visualizations.py`, `build_graphical_abstracts.py`, `build_repo.py`, `build_paper.py`, `audit_release.py`. |
| `interop/` | Interoperability chains and design notes. |
| `evidence/` | Official GNN validation/extraction/rendering/PyMDP evidence, Active Inference summaries (v3-remediated refined + v1 baseline), worked examples (46), robustness/sensitivity, state-contingency and normalized payoff summaries, interop results and sensitivity. |
| `manuscript/` | IMRAD paper sources, narrative, LaTeX, PDF (317 pp; cover GA p. 1, 46 idea GAs pp. 2–47), lightweight HTML (1.6 MB), per-model cards, `generated/manifest.json` (schema 2.1, paper 3.2), and `figures/` (98 main PNG/PDF + 94 graphical abstract PNG/PDF files). |
| `tests/` | Automated suites covering corpus, sections, models, hardened validation, evidence, active inference, formalisms/worked examples, robustness, state contingency, interop/sensitivity, visualization/catalog, graphical abstracts, paper/manifest, and release audit. |

## Reproduce

```sh
# 1. Point at a checkout of the live GNN repository (its .venv must be installed).
export GNN_HOME=/path/to/Generalized_Notation_Notation
PY="$GNN_HOME/.venv/bin/python"
export PYTHONPATH=src

# 2. Validate every structured section and GNN model with the live GNN pipeline.
"$PY" scripts/validate_repo.py --gnn --verbose

# 3. Score the recorded design criteria with the real GNN parser + PyMDP (in process).
"$PY" scripts/score_active_inference.py --all --thresholds

# 4. Collect official GNN evidence (validate, extract, render PyMDP, seeded rollout).
"$PY" scripts/collect_evidence.py --workers 3 --verbose

# 5. Recompute all committed v3 analyses from that evidence.
"$PY" scripts/analyze_active_inference.py --label v2_refined --verbose
"$PY" scripts/build_worked_examples.py --verbose
"$PY" scripts/analyze_state_contingency.py --verbose
"$PY" scripts/run_robustness.py --verbose
"$PY" scripts/run_interop.py
"$PY" scripts/run_interop_sensitivity.py --verbose

# 6. Regenerate the 98 main figures and 94 graphical abstract files (cover + 46 idea
#    plates, PNG + vector PDF; requires matplotlib; use the GNN venv).
"$PY" scripts/build_visualizations.py --out-dir manuscript/figures
"$PY" scripts/build_visualizations.py --check --out-dir manuscript/figures
"$PY" scripts/build_graphical_abstracts.py --out-dir manuscript/figures --verbose
"$PY" scripts/build_graphical_abstracts.py --out-dir manuscript/figures --check

# 7. Rebuild and check the generated catalog and the IMRAD paper (with hash manifest).
"$PY" scripts/build_repo.py --check
"$PY" scripts/build_paper.py
"$PY" scripts/build_paper.py --check

# 8. Independent release audit over the final artifacts.
"$PY" scripts/audit_release.py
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

- **Standalone:** each `model.gnn.md` validates independently in-repo and with
  `gnn validate --strict`, extracts to a canonical POMDP, renders to PyMDP, and runs a
  seeded rollout.
- **Active Inference:** each model's transitions make action suitability depend on the
  inferred state; the `Equations` block names `q(s') = B[u]q(s)`, `q(o|u)`, EU with
  explicit `C` substitution, expected state information gain IG = I(S′; O),
  `neg-EFE = EU + IG`, and the policy posterior with `γ = 16` and `E`. Worked two-step
  calculations (t=0 policy arithmetic with EU/IG term decompositions and a t=1 belief update) are generated for all 46 models and cross-checked against PyMDP;
  conventions are in `docs/formalisms.md` and `docs/active_inference_metrics.md`.
- **Visualized:** each model's six-panel figure is generated from its GNN matrices and
  PyMDP rollout evidence at print size (6.2 in wide, ≥7 pt text, colour-blind-safe
  encoding with redundant markers/hatches, panel letters A–F, no in-figure title or
  footer), and embedded in the paper, its idea README, and the catalog as PNG + vector
  PDF.
- **Analyzed:** multi-seed robustness (0–4), one-factor parameter sensitivity,
  belief-simplex state-contingency diagnostics, scale-free payoff metrics, paired
  bootstrap comparisons, and interoperability seed/horizon sensitivity are committed
  as machine-readable evidence.
- **Interoperable:** each model exposes its action vector as a typed decision signal
  and consumes upstream signals as observations. `interop/chains.yaml` wires models
  into six section loops plus five cross-domain spanning loops (11 chains, 63 edges,
  every edge's `semantic_type` declared by its target's `consumes` ports); the interop
  runtime drives coupled belief-update and action-selection loops and compares them
  with autonomous baselines.

## License

Code and GNN model specifications: Apache-2.0 (`LICENSE`). Prose and documentation:
CC BY 4.0. Archived a16z source texts remain the property of their authors and
publisher and are included only as cited research input (`NOTICE`). This project is
not affiliated with or endorsed by Andreessen Horowitz.
