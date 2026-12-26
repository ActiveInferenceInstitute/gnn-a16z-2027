# gnn-a16z-2027

[![Concept DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25643073.svg)](https://doi.org/10.5281/zenodo.25643073)
[![Version DOI v6.0.0](https://zenodo.org/badge/DOI/10.5281/zenodo.25648136.svg)](https://doi.org/10.5281/zenodo.25648136)
[![GitHub release v6.0.0](https://img.shields.io/badge/release-v6.0.0-blue.svg)](https://github.com/ActiveInferenceInstitute/gnn-a16z-2027/releases/tag/v6.0.0)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

**Forty-six a16z Big Ideas 2027, expressed as forty-six standalone and interoperable
Generalized Notation Notation models — custom factored categorical POMDPs with
situation-specific state factors, observation modalities, actions, bespoke custom
elements, structured scholarship rationale, generated model cards, worked two-step
derivations, a cover graphical abstract, one full-page graphical abstract per idea,
print-legible vector figures, robustness and sensitivity analyses, and an IMRAD
research paper.**

This project reads every named contribution in Andreessen Horowitz's *Big Ideas 2027:
Part 1* (21 ideas) and *Part 2* (25 ideas), freezes the source corpus, and turns each
idea or request into:

1. a structured, machine-readable **section** (`ideas/Mxx_<slug>/section.yaml`, schema
   version 2.0) with attribution, thesis, mechanism, a factored model card (two named
   state factors, two to four named observation modalities each with custom levels,
   two to four named actions, factor-specific preferences/dynamics/priors, a habit
   prior, and 4–8 bespoke `custom_elements`), an explicit **Active Inference reading**
   (inference problem, epistemic value, pragmatic value, policy reading), a required
   structured **scholarship** block (source grounding, modeling choices, parameter
   rationale, empirical anchors, rival explanations, policy reading, revision
   conditions), interoperability ports, evaluation signals, and candid limits;
2. a standalone **GNN model** (`ideas/Mxx_<slug>/model.gnn.md`) in canonical GNN v1
   syntax (`GNNSection = ActInfFactored`) as a factored categorical POMDP with
   factorized likelihood, transition, preference, and prior blocks, joint state and
   observation spaces bounded at twelve, and composed joint matrices verified against
   the live GNN PyMDP renderer; and
3. a **print-legible six-panel evidence figure** (`manuscript/figures/models/Mxx.png`
   at 300 dpi plus a vector `models_pdf/Mxx.pdf`) generated from its real composed
   joint matrices and seeded PyMDP rollout, together with an auto-numbered worked
   two-step example (t=0 policy and t=1 belief update) and a **full-page idea graphical
   abstract** (`manuscript/figures/abstracts/Mxx.{png,pdf}`).

The same 46 models are composed into explicit cross-model interoperability chains
(11 chains, 63 typed edges), run through the live GNN pipeline, analyzed for Active
Inference behavior and robustness, and reported in an IMRAD paper that opens with a
full-page **cover graphical abstract** (PDF page 1) and **one full-page graphical
abstract per idea** (PDF pages 2–47), followed by all 46 numbered and named models,
auto-numbered formalisms, 59 numbered tables, and 49 main figures.

> **Epistemic status.** The GNN models are compact illustrative formalizations of each
> essay's decision structure. They are not empirical forecasts, tests of the theses,
> or fitted models. The recorded design criteria were chosen after observing the v1
> baseline; v4.0.0 made each model's mechanisms situation-specific, v5.0.0 added
> structured scholarship, and v6.0.0 replaced the shared 3×3×3 single-factor template
> with custom two-state-factor factored categorical POMDPs, heterogenous observation
> modalities, action sets, and bespoke custom elements. Passing the checks
> demonstrates adaptive model mechanics and heterogeneity of this authored artifact
> family, not real-world validity. Four independent red-team audits and their
> finding-by-finding remediation are recorded in
> [`docs/red_team_remediation.md`](docs/red_team_remediation.md). See also
> [`docs/claims_and_limits.md`](docs/claims_and_limits.md).

## Start here

| What | Where |
| --- | --- |
| **IMRAD paper (PDF, 398 pages)** | [`manuscript/gnn-a16z-2027.pdf`](manuscript/gnn-a16z-2027.pdf) · [Markdown](manuscript/gnn-a16z-2027.md) · [HTML (relative figures)](manuscript/gnn-a16z-2027.html) · [LaTeX](manuscript/gnn-a16z-2027.tex) |
| **Cover + 46 full-page idea graphical abstracts** | [cover](manuscript/figures/graphical_abstract_cover.pdf) · [`manuscript/figures/abstracts/`](manuscript/figures/abstracts/) (PDF pages 1 and 2–47) · [`docs/graphical_abstracts.md`](docs/graphical_abstracts.md) |
| **All 46 ideas catalog** | [`ideas/README.md`](ideas/README.md) (every idea page has its figure, auto-numbered equations, worked two-step example, structured scholarship, custom elements, regenerated v6.0.0 evidence, robustness/state-contingency/sensitivity diagnostics, and limits) |
| **Canonical formalisms** | [`docs/formalisms.md`](docs/formalisms.md) · [`docs/formalisms` registry](src/gnn_a16z_2027/formalisms.py) · [worked examples](evidence/worked_examples_summary.json) |
| **Visualizations** | [`manuscript/figures/`](manuscript/figures/) · [dashboard](manuscript/figures/fig_active_inference_dashboard.png) · [corpus map](manuscript/figures/fig_corpus_map.png) · [interop chains](manuscript/figures/fig_interop_chains.png) · [protocol](docs/visualization.md) |
| **Active Inference metrics** | [`docs/active_inference_metrics.md`](docs/active_inference_metrics.md) · [`evidence/active_inference_summary.json`](evidence/active_inference_summary.json) · [`evidence/baseline_v1_active_inference.json`](evidence/baseline_v1_active_inference.json) |
| **Robustness & sensitivity** | [`docs/robustness_analysis.md`](docs/robustness_analysis.md) · [`docs/state_contingency_analysis.md`](docs/state_contingency_analysis.md) · [`docs/interop_sensitivity.md`](docs/interop_sensitivity.md) |
| **Red-team audit & remediation** | [`docs/red_team_remediation.md`](docs/red_team_remediation.md) · [science](docs/red_team_science.md) · [code](docs/red_team_code.md) · [paper](docs/red_team_paper.md) · [models](docs/red_team_models.md) |
| **Scholarship notes** | [`docs/scholarship_notes.md`](docs/scholarship_notes.md) · [`manuscript/references.bib`](manuscript/references.bib) (43 verified author–date entries) |
| **Authoring contract** | [`docs/model_authoring.md`](docs/model_authoring.md) · [`templates/model_factored.gnn.md`](templates/model_factored.gnn.md) |
| **Evidence report** | [`evidence/report.md`](evidence/report.md) · [`evidence/summary.json`](evidence/summary.json) · [`evidence/validation.json`](evidence/validation.json) |
| **Interoperability** | [`docs/interoperability.md`](docs/interoperability.md) · [`interop/chains.yaml`](interop/chains.yaml) · [`evidence/interop_results.json`](evidence/interop_results.json) |
| **Independent corpus audit** | [`docs/corpus_audit.md`](docs/corpus_audit.md) — PASS, 46/46 bodies match the source |
| **Documentation index** | [`docs/README.md`](docs/README.md) |

## Citation and DOIs

**Release v6.0.0 (2026-12-25).** The stable **concept DOI** (cite this) is
[**10.5281/zenodo.25643073**](https://doi.org/10.5281/zenodo.25643073); the
immutable **version DOI** for this release is
[**10.5281/zenodo.25648136**](https://doi.org/10.5281/zenodo.25648136)
([Zenodo record](https://zenodo.org/records/25648136);
[GitHub release v6.0.0](https://github.com/ActiveInferenceInstitute/gnn-a16z-2027/releases/tag/v6.0.0)).
The same identifiers are recorded in [`CITATION.cff`](CITATION.cff),
[`codemeta.json`](codemeta.json), [`.zenodo.json`](.zenodo.json), and
[`manuscript/publication.json`](manuscript/publication.json).

> Friedman, Daniel Ari. 2026. *gnn-a16z-2027: Forty-Six Big Ideas 2027 as
> Standalone and Interoperable Generalized Notation Notation Models*. Version
> 6.0.0. Active Inference Institute. https://doi.org/10.5281/zenodo.25643073

Code and GNN model specifications are licensed Apache-2.0 (see [`LICENSE`](LICENSE));
prose and documentation are CC BY 4.0; archived a16z source quotations remain
the property of their authors and publisher (see [`NOTICE`](NOTICE)).

## Results at a glance

These are the actual recorded outcomes from the runs committed in this repository
(seed 0 is the design seed; seeds 0–4 are the robustness evaluation seeds; v6.0.0
converted all 46 models to custom factored categorical POMDPs under schema 2.0 and
regenerated all evidence, analyses, figures, graphical abstracts, catalog cards, and
manuscript outputs).

| Check | Result |
| --- | --- |
| Corpus | 46 contributions (21 Part 1 + 25 Part 2), 6 section groups, 6 explicit calls to builders (M17, M29, M30, M31, M32, M41) |
| Structured sections | 46/46 complete and schema-valid (schema 2.0) with factored model cards, 4–8 bespoke custom elements, required `active_inference` readings, and required structured `scholarship` blocks; 46 generated idea READMEs |
| GNN strict validation | **46/46** pass `gnn validate --strict` (GNN 2026.12.16, commit `2a52a600b3b8`; 14–17 variables and 15–20 connections per model) plus independent in-repo factored-matrix validation |
| Triple Play execution | **46/46** extracted and composed into joint factored POMDPs, rendered to PyMDP, executed and simulated (PyMDP 1.0.5); all belief trajectories valid |
| Factored architecture | Exactly 2 state factors per model with 2–4 custom levels; 2–4 observation modalities; 2–4 actions; joint spaces: 22 models with 6 joint states, 2 with 8, 22 with 12; 38 models with 6 joint observations and 8 with 12; 30 models with 3 actions and 16 with 4; 6–7 custom elements per model |
| Recorded design criteria (seed 0) | **46/46** meet all recorded criteria (v1 baseline: 7/46): `distinct_actions ≥ 2`, `max_action_share ≤ 0.80`, `preference_gain > 0`, EFE recomputation error ≤ 1e-2 |
| Action diversity (seed 0) | Distinct-action histogram **30/16/0 → 0/19/26/1** for 1/2/3/4 actions (v1 baseline → v6.0.0); mean distinct actions **2.61**; mean normalized action entropy **0.154 → 0.705**; mean max action share **0.919 → 0.567** |
| Multi-seed robustness (seeds 0–4) | **230/230** model-seed runs meet recorded criteria; **46/46** models pass all five seeds; all-run distinct-action histogram 0/112/113/5 for 1/2/3/4 actions |
| Parameter sensitivity (seed 0) | Recorded-criteria passes out of 184 per condition: baseline 184; `c_scale_0.5` 181 (43/46 models preserve all); `c_scale_1.5` 184 (46/46); `b_mix_uniform_0.2` 183 (45/46); `a_mix_uniform_0.2` 179 (41/46); `d_mix_uniform_0.3` 182 (44/46); `gamma_8` 183 (45/46); `gamma_32` 184 (46/46) |
| Pragmatic vs epistemic (seed 0) | Mean chosen EU **1.097 → 0.712**; raw preference gain **1.128 → 1.026**; scale-free normalized PG **0.253 → 0.182** (paired CI [−0.090, −0.051], 6 up/40 down); quantile chosen EU **0.741 → 0.603** (CI [−0.156, −0.120], 1 up/45 down); mean chosen info gain **0.218 → 0.321**; belief-entropy reduction **+0.170 → +0.007** (not a gate; seed-unstable) |
| Payoff decomposition | Raw PG change −0.103 nats: within-model normalized contribution −0.321, C-range scaling +0.219 (Shapley C-scale +0.253; descriptive, exploratory decomposition) |
| Belief-simplex state contingency | 231-point grid: policy-optimal action-count histogram **0/15/24/7** for 1/2/3/4 actions (mean 2.83; mean simplex entropy 0.516); best-IG histogram **0/4/30/12**; every observed seed-0 action is grid-optimal somewhere; 10 models leave at least one grid-optimal action unexercised and 30 leave at least one action unused |
| EFE consistency & worked examples | Max seed-0 `neg-EFE` recomputation error **4.99 × 10⁻⁷**; 46/46 worked t=0 policies match PyMDP within tolerance (max `|Δneg-EFE|` **4.07 × 10⁻⁷**, max `|Δq(π)|` **1.26 × 10⁻⁶**), EU/IG term decompositions sum to the reported values, and 46/46 t=1 belief updates match PyMDP `beliefs[1]` (max `|Δq1|` **1.06 × 10⁻⁷**) |
| Interoperability | **11 chains** (6 section loops + 5 spanning loops), 63 typed edges (0 semantic-type mismatches vs target `consumes`), **46/46 models covered by construction**; default mean edge response rate **0.106564** (min 0.036458, max 0.203125); sensitivity condition means 0.1035–0.1115, chain-rank correlation 0.818–0.900, degenerate edges 0 in default/seed-block/long-horizon conditions and 1 at T=12 |
| Visualizations & graphical abstracts | **192 figure files**: **(a)** 98 main-figure files — 46 six-panel per-model figures (6.2×4.3 in, 300 dpi PNG at 1860 px wide + vector PDF) and 3 summary figures (PNG + vector PDF); **(b)** 94 graphical abstract files — cover plate + 46 idea plates (6.2×8.52 in, 300 dpi PNG at 1860×2556 px + vector PDF); printed text ≥ 7 pt; PDF embeds 49 vector main figures and 47 full-page vector plates |
| Paper | IMRAD, **398 pages**, **155,020 words** (Markdown), **cover graphical abstract (p. 1) + 46 full-page idea graphical abstracts (pp. 2–47)** with decision situation, factored vocabulary, benchmark/performance, sensitivity, and state-space matrices, 46 numbered model subsections with custom elements and structured scholarship rationale, auto-numbered equations `(Mxx.1)`–`(Mxx.5)` and worked t=0 policy / t=1 belief-update tables, canonical formalisms (Table 1, Definitions 1–9, Gate 1, Protocols 1–2, 23 equations), 59 numbered tables, 49 vector main figures, 3-level TOC, open numbered PDF bookmarks, 46-entry linked Model Index, manifest schema 2.1 with 538 input hashes (paper version 6.0, release 6.0.0) |
| Layout & links | Side margins **0.95 in** (text block 68.4–543.6 pt), 11 pt type, `linestretch` 1.08; all alphanumeric body hyperlinks dark red `#B00020`; HTML red links incl. print CSS, relative figures, under 2 MB |
| Audit and tests | Corpus audit PASS; release audit **PASS 91/91 checks**; full test suite with the GNN environment **282 passed, 1 skipped**; `ruff check src scripts tests` clean |

The v4.0.0 redesign, v5.0.0 scholarship enrichment, and v6.0.0 factored architecture
pass make the models more situation-specific and structurally heterogeneous. The
refined corpus trades single-minded payoff for adaptive policy: balanced,
state-contingent models use more actions, while mean chosen EU and raw preference gain
decline relative to a one-action-per-model baseline. Standalone rollouts use PyMDP's
horizon-1 policy selection; figures and metrics diagnose the illustrative model
system, not the world. The v6.0.0 corpus has 46 distinct seed-0 action+observation
traces (45 distinct observation traces, 46 distinct action traces, 27 action-count
profiles; minimum pairwise `max(|ΔA|,|ΔB|) = 0.165`). Every section carries a
structured `scholarship` rationale block and bespoke custom elements rendered in its
catalog card and manuscript subsection.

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
| `schema/section.schema.json` | JSON Schema 2.0 for each structured section: factored state factors/modalities/actions, custom elements, required `active_inference` and `scholarship` blocks. |
| `ideas/Mxx_<slug>/` | `model.gnn.md`, `section.yaml`, generated `README.md` (46 of each; each README embeds the model figure, auto-numbered equations, worked t=0 example, diagnostics, and limits). |
| `templates/model_factored.gnn.md` | Canonical GNN factored categorical POMDP template; `templates/model_3x3.gnn.md` is retained as the legacy 3×3×3 reference. |
| `docs/` | Authoring, active inference metrics, formalisms, robustness, state contingency, interop sensitivity, scholarship notes, four red-team reports and remediation record, visualization, graphical abstracts, architecture, verification, interoperability, claims/limits, corpus audit. |
| `src/gnn_a16z_2027/` | Validation, evidence, Active Inference diagnostics/analysis, factored formalisms, robustness, state contingency, interoperability runtime/sensitivity, catalog, visualization, graphical abstracts, paper/table builders, and release audit support. |
| `scripts/` | Thin CLIs: `extract_corpus.py`, `validate_repo.py`, `collect_evidence.py`, `score_active_inference.py`, `analyze_active_inference.py`, `build_worked_examples.py`, `analyze_state_contingency.py`, `run_robustness.py`, `run_interop.py`, `run_interop_sensitivity.py`, `build_visualizations.py`, `build_graphical_abstracts.py`, `build_repo.py`, `build_paper.py`, `audit_release.py`. |
| `interop/` | Interoperability chains and design notes. |
| `evidence/` | Official GNN validation/extraction/rendering/PyMDP evidence for composed joint matrices, Active Inference summaries (refined + frozen v1 baseline), worked examples (46), robustness/sensitivity, state-contingency and normalized payoff summaries, interop results and sensitivity. |
| `manuscript/` | IMRAD paper sources, narrative, LaTeX, PDF, lightweight HTML, per-model cards, `generated/manifest.json` (schema 2.1, paper 6.0), and `figures/` (98 main PNG/PDF + 94 graphical abstract PNG/PDF files). |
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

# 5. Recompute all committed analyses from that evidence.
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
`ModelParameters`, `Footer`, `Signature`). Each file declares
`GNNSection = ActInfFactored`, two named state factors (2–4 custom levels each), two
to four observation modalities, two to four actions, factorized `A_m`, `B_f`, `C_m`,
`D_f`, and `E` parameters, and per-factor tensor-order declarations for controlled
transitions. Joint states and joint observations are bounded at twelve; joint matrices
are composed for evidence, simulation, worked examples, state contingency, figures,
and interoperability.

- **Standalone:** each `model.gnn.md` validates independently in-repo and with
  `gnn validate --strict`, extracts factorized parameters and composes joint matrices,
  renders to PyMDP, and runs a seeded rollout.
- **Active Inference:** each model's transitions make action suitability depend on the
  inferred joint state; equations and commentary name `q(s') = B[u]q(s)`, `q(o|u)`, EU
  with modality log-preferences `C`, expected state information gain IG = I(S′; O),
  `neg-EFE = EU + IG`, and the policy posterior with `γ = 16` and habit prior `E`.
  Worked two-step calculations (t=0 policy arithmetic with EU/IG term decompositions
  and a t=1 belief update) are generated for all 46 models and cross-checked against
  PyMDP; conventions are in `docs/formalisms.md` and `docs/active_inference_metrics.md`.
- **Visualized:** each model's six-panel figure is generated from its composed joint
  matrices and PyMDP rollout evidence at print size (6.2 in wide, ≥7 pt text,
  colour-blind-safe encoding with redundant markers/hatches, panel letters A–F), and
  embedded in the paper, its idea README, and the catalog as PNG + vector PDF.
- **Analyzed:** multi-seed robustness (0–4), one-factor parameter sensitivity,
  belief-simplex state-contingency diagnostics, scale-free payoff metrics, paired
  bootstrap comparisons, and interoperability seed/horizon sensitivity are committed
  as machine-readable evidence.
- **Interoperable:** each model exposes its action vector as a typed decision signal
  and consumes upstream signals as observations. `interop/chains.yaml` wires models
  into six section loops plus five cross-domain spanning loops (11 chains, 63 edges,
  every edge's `semantic_type` declared by its target's `consumes` ports); for
  factored models with heterogeneous action and observation cardinalities the
  three-slot edge mappings are projected onto action counts and joint observations by
  a documented deterministic rule, and the interop runtime drives coupled
  belief-update and action-selection loops compared with autonomous baselines.

## License

Code and GNN model specifications: Apache-2.0 (`LICENSE`). Prose and documentation:
CC BY 4.0. Archived a16z source texts remain the property of their authors and
publisher and are included only as cited research input (`NOTICE`). This project is
not affiliated with or endorsed by Andreessen Horowitz.
