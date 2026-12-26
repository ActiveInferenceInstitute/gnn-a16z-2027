# Red-team remediation record (v3)

This document maps every finding from the four independent v2 red-team reports to
its v3 remediation and verification. The audit was performed on the v2 artifacts
at commit `731ffb4`; the reports are committed unchanged as the historical record:

| Report | Scope | Commit | Headline verdict |
| --- | --- | --- | --- |
| [`red_team_science.md`](red_team_science.md) | Claims, statistics, metrics, inference | `59ba867` | PASS WITH MAJOR REVISIONS |
| [`red_team_code.md`](red_team_code.md) | Validators, evidence integrity, reproducibility, audit | `9516963` | 3 High, 5 Medium, 5 Low defects |
| [`red_team_paper.md`](red_team_paper.md) | Scholarship, layout, hyperlinks, figures, cross-format | `deac78f` | 33 findings; major revision |
| [`red_team_models.md`](red_team_models.md) | 46 GNN models, equations, semantics, interop | `bbedac0` | 8 High, 4 Medium, 5+5 semantic/pedagogical |

**Status in v3.** All High findings have a landed remediation; Medium/Low findings
are resolved or explicitly listed as residual limitations below. Nothing in this
document converts the illustrative corpus into an empirical or confirmatory
study: the models remain hand-authored 3×3×3 priors, and the analyses remain
descriptive robustness checks, not population inference.

---

## 1. Models, equations, and semantic alignment (`red_team_models.md`)

Eight remediation batches (A–H, 46 models total) were merged on top of the
independent state-contingency and robustness analyses. Every model was rewritten
in its own `model.gnn.md` and `section.yaml` only; frozen corpus metadata,
verbatim source excerpts, model names, ports, and canonical GNN structure were
preserved.

| Finding | Resolution in v3 | Verification |
| --- | --- | --- |
| **H1** M05 policy/epistemic narrative inverted vs matrices | M05 rewritten so teleoperation `u1` is the selected crossing action from bits-only `s0` and is EU- and IG-best there; bits-OS work is the fallback when bits-only fails. | Seed-0 traces/reading recomputed from matrices; validator + scorer PASS. |
| **H2** M37 claims solo engagement is highest-IG | Matrices redesigned; inviting friends is IG-max on 212/231 simplex beliefs and prose now reports the computed IG/EFE structure. | Simplex grid recomputation in `evidence/state_contingency_summary.json`. |
| **H3** M07–M12 wrong belief-update indexing `A[:, o_t]` | Corrected to `A[o_t, :] · (B[u] q(s))` in all six equation blocks. | Automated grep for `A[:, o_t]` / `A[:, s_t]` returns no hits; 46/46 pass `build_worked_examples.py --check`. |
| **H4** M25–M30 wrong indexing `A[:, s_t] * o_t` | Corrected to `q(s_t) ∝ A[o_t,s_t] Σ B[u_{t-1},s_t,s_{t-1}] q(s_{t-1})` in all six. | Same automated check; all worked examples agree with PyMDP. |
| **H5** M31–M36 shared identical `A` and `B` | Six idea-specific `A`/`B` tensors; observation models and transition geometries differ; shared policy template removed. | Pairwise audit: min separation among all 46 pairs is `0.11`; no exact `A` or `B` clones. |
| **H6** Near-clone families (M01–M05, M37–M42, M45–M46, etc.) | All 46 `A`/`B` tensors freshly differentiated in the batches; no duplicate `A` or `B` among 46 models. | `audit_models.py`: 0 pairs below 0.08 separation; exact clones none. |
| **H7** Systemic narrative–math mismatch (27 models) | Every `active_inference` block was rewritten against recomputed one-hot and 21×21 simplex EU/IG/EFE/policy values; IG claims name the actual IG-maximal regions or explicitly disclaim global IG-maximality. | Per-model prose numbers match `evidence/worked_examples` and `evidence/state_contingency_summary.json`; all named claims checked by batch authors and the state analysis. |
| **H8** Mechanical alternation / trace duplication | Transitions retuned for belief-driven switching; the four flagged trace clones (M08/M11, M27/M28, M39/M41, M45/M46) are broken. | 45 distinct seed-0 traces across 46 models; one coincidental pair remains (M23/M45, identical trace and observations despite distinct matrices — see residuals). |
| **M1** M10 self-report authority semantics | Replaced with challenge/request-fresh-signed-proof `u1`; narrative aligned. | Validator PASS; seed 0–4 pass. |
| **M2** M13 small-team IG attribution false | Removed; narrative now states large-swarm `u2` is IG-max at 192/231 grid points and `u1` only near corners. | Simplex grid values in model equations and state-contingency evidence. |
| **M3** M15 stale interop rationale name | `interop/chains.yaml` M15 rationale updated to current action names. | Interop lane audit: all 63 rationales re-read against current labels. |
| **M4** M41→M42 mapping/rationale mismatch | Mapping/rationale reconciled in the interop lane; semantic-type alignment fixed across 63 edges. | 0 semantic-type mismatches vs target `consumes`; interop tests pass. |
| **S1** Two-action reduction / third-action dominance | 26 models now exercise all three actions at seed 0 and have all three EFE-optimal on non-empty simplex regions; 20 models retain one explicitly documented dominated foil (M11, M16, M17, M21, M22, M24, M28–M30, M31–M36, M37, M38, M40–M42). | `state_contingency_summary.aggregates`: optimal-action count histogram 2:20, 3:26; no model has zero grid-optimal actions; no unexercised grid-optimal action. |
| **S2** Rising belief entropy / unremarked non-monotone belief updates | Models with seed-0 belief-entropy rises now state the observed initial→final values and explain them as a consequence of noisy observations and horizon-1 EU+IG policy; multi-seed ranges are reported. | `evidence/robustness_summary.json` multiseed metrics; prose numbers checked. |
| **S3** Near-tied policies (M45, M26, M22, M23, M30) | Prior/policy ties broken where they distorted action readings (e.g., M45 prior `p(u1)=0.991`; M26 `p(u1)=0.908`); residual mixed-belief margins disclosed. | Seed-0–4 pass with max share ≤ 0.80; near-boundary cases listed in model limits. |
| **S4** Weak gate margins (M44, M01/M02, M21–M24, M26) | M44 preference gain raised (`0.358–2.158` across seeds 0–4); M01/M02 gains raised; weak margins strengthened where compatible with semantics. | Multiseed: 230/230 model-seed runs pass recorded criteria. |
| **S5** Actor/action semantics drift | M08/M09/M10/M11, M27, M40, M44, M46 reframed to source-faithful levers; foils explicitly labelled as illustrative baselines, not strawmen. | Batch reports; section narratives revised. |
| **P1–P5** Template prose, missing worked math, missing reachability/dominance notes | Every model has explicit numeric `C` substitution in EU, `q(s')=B[u]q(s)`, `q(o|u)`, `IG=I(S';O)`, `neg-EFE=EU+IG`, `q(π)` with `γ=16` and `E`, a t=0 worked table, and idea-specific prose. Worked examples are auto-generated centrally from committed evidence. | `evidence/worked_examples/M01..M46.json`; `worked_examples_summary.json`: 46/46 checks pass, max abs neg-EFE error `4.82e-7`, max abs policy-probability error `7.21e-7`. |

**Interoperability refresh (local to the interop lane).** `interop/chains.yaml` was
reconciled against remediated action/observation labels: M15 and M41→M42
rationales corrected; **34** semantic-type mismatches fixed so that every one of
the 63 edges uses a `semantic_type` declared by its target's `consumes` ports;
all 63 edge rationales reviewed. Refreshed default evidence: 11 chains, 63
edges, coverage 46/46 by construction, mean edge response rate **0.098958**
(min `0.026042`, max `0.317708`), all rates strictly in (0,1). Sensitivity
(5 conditions, 3 seed blocks, T=12/24/48): mean rates `0.0990–0.1037`; chain-rank
correlation vs default `0.85–1.00`; 0 degenerate edges; see
[`docs/interoperability.md`](interoperability.md) and
[`docs/interop_sensitivity.md`](interop_sensitivity.md).

**Residual (honest) model limitations (v3.2 record; superseded on trace collision and
interop rates by the v4.0.0 addendum below).**
- One coincidental seed-0 trace collision remains: **M23 and M45** both follow
  `[1,1,2,0,0,1,1,2,0,0,1,2]` with identical observations, despite distinct `A/B`
  matrices. Do not claim "all 46 traces are unique": the corpus has **45 distinct
  seed-0 action traces** (45 unique; one pair configured with the same
  stage-cycle policy path).
- 20 models intentionally use two actions at seed 0 with a documented dominated
  foil; "all actions exercised" is not a corpus-wide property (it is 26/46).
- The gates remain post-hoc design targets chosen after v1; held-out seed
  remediation reduces but does not eliminate Goodhart concerns. All multi-seed,
  sensitivity, and paired analyses are exploratory/descriptive.

---

## 2. Scientific claims, statistics, and analysis (`red_team_science.md`)

| Finding | Resolution in v3 | Where |
| --- | --- | --- |
| **R1** Seed-0 selection / 46-46 claimed without held-out seeds | Added 5-seed robustness for all 46 models (230 model-seed runs) and 7 one-factor sensitivity conditions; paper now separates design-seed results from multi-seed results. After remediation all 230/230 model-seed runs pass recorded criteria, up from 208/230 pre-remediation. | `evidence/robustness_summary.json`, `docs/robustness_analysis.md` |
| **R2** Raw EU/PG units mix C-scale changes | Added scale-free `preference_gain_normalized = PG / (max C − min C)` and quantile chosen EU, paired v1→v3 differences with bootstrap CIs. v3: PG_norm 0.2527→0.1875 (diff −0.0653, 95% CI [−0.0864,−0.0450], 13 up/33 down); quantile EU 0.7412→0.5925 (diff −0.1488, CI [−0.1727,−0.1241], 3 up/43 down); raw PG 1.1282→0.7675; decomposition of raw PG drop: 84.3% within-model normalized, 15.7% C-range scale. | `evidence/normalized_metrics_summary.json`, `docs/state_contingency_analysis.md` |
| **R3** "Four gates" presented as independent quality dimensions | Paper v3 recasts them as recorded design criteria: `distinct_actions ≥ 2` is implied by `max_action_share ≤ 0.80`; `preference_gain > 0` and EFE consistency are sanity checks; per-model language avoids "4/4 independent gates". Gate-independent simplex analysis added. | Paper Methods/Results; per-model cards |
| **R4** No paired inference/uncertainty | Added paired bootstrap (10,000 resamples, seed 20261224), sign counts, standardized paired effects for raw and normalized metrics, exact McNemar for gate transitions (exploratory). | `robustness_summary.paired_analysis`, `normalized_metrics_summary.paired` |
| **R5** "Genuine/substantive Active Inference" overclaimed | Narrative now defines the minimal horizon-1 PyMDP policy and separates design intent, recorded behavior, and what the study does not show; calibrated wording applied in paper/catalog lanes. | `manuscript/01–06*.md`; v3 paper |
| **R6** M20 central action never selected | M20 redesigned; seed-0 action counts `[5,4,1]` and all three actions used on seeds 0–4; simplex optimal action fractions no longer exclude `u1`. | `evidence/models/M20`, `state_contingency_summary` |
| **R7** Interop coverage by construction; coarse response rate | Documented as structural coverage, not an empirical finding; added seed-block/horizon sensitivity and rank-stability analysis; refreshed after remediation with no degenerate edges. | `docs/interoperability.md`, `docs/interop_sensitivity.md` |
| **R8** EFE errors printed as 0.00 | Reported in scientific notation everywhere (per-model evidence, tables, cards); v3 max seed-0 EFE error `4.82e-7`. | `evidence/active_inference_summary.json`, paper/catalog |
| **R9** Near-duplicate models reduce effective diversity | De-cloned all 46 A/B matrices; min pairwise `max(|ΔA|,|ΔB|) = 0.11`; no exact A/B clones; 45 distinct seed-0 traces (one coincidental pair M23/M45). | Global audit |
| **R10** Actions always argmax though text implies sampling | Paper v3 states actions are sampled from `q(π)`; at `γ=16` the posterior is sharply peaked and the recorded sampled action equals the argmax in all 46 t=0 worked examples and all recorded rollouts; seed variation enters through state/observation draws. | `docs/formalisms.md`, `evidence/worked_examples_summary.json` |
| **R11** Belief-entropy reduction seed-0 only and across different priors | Multi-seed belief-entropy metrics are reported; seed-0 mean reduction is −0.054 (range across seeds in robustness JSON); prose no longer treats seed-0 reduction as a general finding. | `robustness_summary`, paper |
| **R12** Documentation drift ("horizon 5–40"; README word count) | Corrected: observed horizons are 10–20 (median 12); README and docs updated to v3 counts/word counts. | Root README/docs, v3 paper |

**Gate-independent state contingency (new analysis).** For all 46 models, a
21×21 simplex grid (231 belief points, step 0.05, γ=16) gives: 0 tie points;
optimal-action count histogram 2 actions: 20 models, 3 actions: 26 models; mean
simplex action entropy 0.751; best-IG action count 1:1 / 2:12 / 3:33; zero models
with an unexercised grid-optimal action; zero actions observed that are never
grid-optimal. This decouples action diversity from the four recorded criteria.

**Sensitivity summary (v3).** Baseline 184/184 recorded-criteria passes at seed
0 across models; `c_scale_0.5` 182 (−2; 45 models preserve all criteria),
`b_mix_uniform_0.2` 183 (−1; 45 preserve), `a_mix_uniform_0.2` 183 (−1; 45
preserve), `c_scale_1.5`, `d_mix_uniform_0.3`, `gamma_8`, `gamma_32` all 184
(46 preserve). Failure condition details are in
`evidence/robustness_summary.json` and `docs/robustness_analysis.md`.

**Paired v1→v3 context (exploratory).** Baseline v1 → v3 seed 0: action entropy
0.154→0.798 (45 up/1 tie); max action share 0.919→0.514 (44 down); chosen IG
0.218→0.290 (37 up/9 down); chosen EU and raw preference gain fall as action
diversity rises, and normalized payoff falls less in relative terms (see
R2). Gate transitions fail→pass 39, pass→fail 0 (McNemar p=3.64e-12;
descriptive only).

---

## 3. Software, evidence integrity, reproducibility (`red_team_code.md`)

| Finding | Status | Resolution / verification |
| --- | --- | --- |
| **H-2** EFE metric gate bypassable with truncated/NaN data | **Fixed** (`v3/harden`, merged `56224f5`) | `validate_matrices` rejects non-finite/non-numeric/wrong-shape/non-column-stochastic matrices; `decompose_efe` validates belief/E; `compute_metrics` fails closed on missing/truncated/NaN EFE or policy rows, bad beliefs/actions/policy probabilities. Regression tests in `tests/test_hardening.py`. |
| **H-3** Validator trusted GNN for numeric checks | **Fixed** (`v3/harden`) | `validate.py` now independently parses and validates `A/B/C/D/E` (finite, probabilities, column sums, B convention, shapes) with or without GNN; mutation tests (negative entry, all-zero column, transposed B, NaN/Inf) fail. |
| **M-1** Validator CLI false-green modes | **Fixed** (`v3/harden`) | `--gnn` with missing CLI is a failure (`gnn_validation_ran: false`, nonzero exit); only `--no-gnn` skips GNN; unknown/empty code selections and zero-existing runs fail; tests. |
| **M-2** YAML duplicate keys / placeholder detection | **Fixed** (`v3/harden`) | `paths.load_yaml` uses a duplicate-key-rejecting SafeLoader; placeholder scan covers `TODO`/`TBD`/`FIXME`/`{{...}}` case-insensitively; tests. |
| **M-3** Non-standard JSON (`NaN`/`Infinity`) | **Fixed** (`v3/harden` + paper lane) | `load_json_strict` rejects non-finite constants; hardened modules use it; paper.py v3 loads all evidence strictly and fails closed. |
| **M-5** Wall-clock date leakage in extractor | **Fixed** (`v3/harden`) | `scripts/extract_corpus.py` takes `--extraction-date` defaulting to the frozen corpus date (`2026-12-24`); deterministic; test. |
| **M-6** Host path leakage in evidence | **Fixed in regenerated evidence** | All 468 regenerated evidence files are host-path-free JSON; the only remaining occurrence is the interpreter path in the `collect_evidence.py` command line recorded in `evidence/report.md` (documented hygiene residual, not a secret). |
| **H-1** Audit/paper check did not detect stale or tampered evidence/figures | **Fixed in release-audit lane** | `scripts/audit_release.py` rewritten with manifest/SHA-256 and value/invariant checks; tamper tests in `tests/test_audit_release.py`. See §5. |
| **M-4 / M-7 / L-1 / L-2 / L-3** CI/toolchain pinning, audit invariants, docs drift, schema tightening, trust-boundary hardening | **Fixed or bounded** (`v3/harden` + release-audit lane) | Path traversal guards and rendered-artifact lookup bounds in `evidence.py`; `--write-report` traversal constraint remains a documented residual; verification/audit docs and CI described in `docs/verification.md`; release audit enforces schema and invariant checks. |

---

## 4. Paper, scholarship, layout, and cross-format (`red_team_paper.md`)

The v3 paper lane (commit `27c5d0a`, merged at `83aade8`) rewrote the builder
(`paper.py` plus new `paper_tables.py`), the narrative sources, references,
preamble/CSS, tests, and regenerated all outputs. The v2 red-team report's 33
findings are resolved as follows.

| Finding group | Resolution in v3 | Verification |
| --- | --- | --- |
| **F01** margins/type | Explicit `geometry` left/right 1.15 in, top 1.0 in, bottom 1.1 in, headheight 13.6 pt, headsep 14 pt, footskip 24 pt; 11 pt type; `linestretch` 1.08; running header with page number. | `pdftotext -bbox`: 117,755 words across 260 pages, xMin **82.799 pt**, xMax **529.450 pt**, **0 words outside** the text block (82.8–529.2 pt). |
| **F02** red hyperlinks | `linkred` `#B00020` with `colorlinks=true` for link/cite/url/file colours in `\AtBeginDocument`; zero `hidelinks` in the generated `.tex`; HTML CSS `--link: #B00020` (visited `#7A0016`), print CSS keeps red links. | Source check; raw PDF colour probe `0.69 0 0.125 rg` = `#B00020`; `pdftohtml` link spans read red vs black body; visual check of TOC/Model Index/references. |
| **F03, F13, F14, F16, F17, F32** figures & accessibility | Figures redesigned at 6.2 in width with ≥ 7 pt text, colour-blind-safe palette plus redundant hatch/markers, panel letters A–F, no truncation/ellipsis, no in-figure title/footer; 300 dpi PNG + vector PDF for all 46 model and 3 summary figures; prose callouts added in every model subsection; captions carry `Model K (Mxx) — Name`, source/contributors, full s/o/u names, panel key, provenance, and caveat; short alt text in HTML; HTML uses relative `figures/` paths. | 98 figure files checked; 49 vector PDFs embedded (no masks; small heatmap rasters inside the vector PDFs); HTML **1.50 MB** (was 30.6 MB), 49 relative `src`s resolving, 0 base64; captions/alt scanned. |
| **F05, F06, F25, F26** tables & overflow | New `TableSpec` per-format renderer: GFM pipe tables, LaTeX `longtable`/`tabularx`/`booktabs` with small font and ragged-right columns, accessible HTML tables with scoped headers and notes. 60 tables (59 numbered + unnumbered Model Index). | `pandoc -f gfm` yields 60 `<table>` elements; LaTeX numbering matches Markdown/HTML (1–59); Tectonic log **0 overfull boxes**, 0 missing glyphs; bbox overflow check 0 words. |
| **F07, F08, F30** navigation & pagination | Separate title page; 3-level TOC; numbered/open PDF bookmarks; linked 46-entry Model Index with page references; float placement reworked. | Model-index page refs 46/46; figure-only pages **27/136 → 1/306** (the full-page corpus map in the main body); v3.1 adds `ga-cover`, `ga-section`, and `ga-M01`…`ga-M46` bookmarks for the 47 graphical abstract pages. |
| **F09, F19, F20, F28** formalisms & notation | Canonical registry integrated in Methods: symbol table, Definitions 1–8, Gate 1, Protocols 1–2, 21 auto-numbered equations; per-model instantiated equations `(Mxx.1)`–`(Mxx.5)` and worked t=0 table for all 46 models; duplicated manual Methods equations removed; `G[π]`/`neg-EFE`, `C` log-preference, `A[o,s]` orientation, `γ=16` and interop temperature `γ=1` documented. | Registry/placeholder resolution tests; all 46 equations and worked tables generated from current matrices/JSON (not hand-typed); 0 unresolved `[[...]]`; cross-format numbers consistent. |
| **F10, F11, F21–F24, F27, F33** claims, v3 analyses, cross-format | Paper integrates design-seed vs multi-seed results, scale-free payoff, sensitivity, belief-simplex state contingency, worked examples, interop refresh/sensitivity; recasts the "four gates" as recorded design criteria (one behavioral max-share criterion, implied distinct-action statistic, two sanity checks); scientific-notation EFE errors; calibrated wording; honest M23/M45 trace residual; author/ORCID/affiliation, competing interests/non-endorsement, accessibility, data/code availability, version; consistent keywords/metadata; action-count duplication removed. | Paper Methods/Results/Discussion and §2.9 red-team remediation subsection; 40-entry verified bibliography; tests for strict JSON, manifest hashes, determinism; two consecutive rebuilds produced **0 differences** in `.md/.tex/.html/.pdf/manifest.json`/cards. |
| **F04, F12, F18, F31** scholarship & apparatus | Related-work positioning added across Active Inference/POMDPs, GNN/notation, model cards/datasheets/FAIR/reproducibility, and post-hoc thresholds/epistemic caution; 11 new DOI-verified references (40 entries total); author–date linked citations and unnumbered reference list; funding/COI/non-endorsement and license statements; consistent a16z source URLs. | `docs/scholarship_notes.md`; citation audit "missing refs [] / unused refs []". |

**Paper residuals (documented in `manuscript/README.md`).**
- PDF is long (306 pages: cover graphical abstract p. 1, 46 full-page idea
  graphical abstracts pp. 2–47, then the 260-page main manuscript) because every
  model carries full equations, worked table, evidence, and figure; the Markdown
  is ~105.3k words including tables.
- The PDF is untagged and has no XMP metadata stream; the lightweight HTML edition
  is the accessible/structured reading format.
- Text outputs and manifest hashes are deterministic across rebuilds; PDF bytes
  depend on the Tectonic engine/package bundle (recorded engine: tectonic 0.17.0,
  pandoc 3.15, Python 3.14.10).
- One full-page figure remains (corpus map, p. 31).


## 5. Release audit hardening and acceptance (`red_team_code` H-1, M-4, M-7, L-1, L-2)

The release-audit lane (commit `b61fea0`, merged at `daa4a11`) rewrote
`scripts/audit_release.py` and added `tests/test_audit_release.py`:

- **Strict loading and schema:** all audit inputs are loaded with strict YAML
  (duplicate-key rejection) and strict JSON (no `NaN`/`Infinity`); every
  `section.yaml` is schema-validated with metadata, excerpt, placeholder, and
  model cross-checks.
- **Evidence ↔ model ↔ summary integrity:** checks model SHA-256 against
  per-model provenance, rendered-script hashes, per-model summary vs aggregate
  summary, validation report (`gnn_validation_ran: true`, 46/46), Active
  Inference per-model vs summary consistency (recomputing metrics from
  extracted/simulation files), baseline summary, 46 worked examples recomputed
  from matrices and PyMDP evidence, robustness multi-seed/sensitivity/paired
  invariants, state-contingency simplex totals/histograms, normalized paired
  values, and interop results/sensitivity internal consistency.
- **Figures ↔ manifest ↔ paper integrity:** verifies all 192 figure files
  (49 main PNG + 49 main PDF + 47 graphical abstract PNG at 1860×2556 px + 47
  graphical abstract vector PDFs; signatures/dimensions/headers/hashes), all 537
  input SHA-256 entries and 49 output hashes in
  `manuscript/generated/manifest.json`, current PDF hash, all 46 model
  headings/worked blocks/equations, formalisms registry counts, markup hygiene
  (no unresolved placeholders), HTML lightweight relative images, and the
  graphical abstract page order (cover p. 1, 46 idea plates pp. 2–47, Contents
  pp. 48; bookmarks `ga-cover`/`ga-section`/`ga-M01`…`ga-M46`).
- **Layout and link requirements:** `pdftotext -bbox` margin/overflow check
  (measured text block 82.80–529.45 pt; 0 overflow words), `.tex` red-link
  settings and zero `hidelinks`, TOC link colour probe (68 red link spans),
  HTML CSS red links incl. print, PDF page count and image objects; missing
  Poppler tools fail explicitly rather than skipping.
- **Tamper/stale tests (`tests/test_audit_release.py`, 21 tests):** confirmed
  failures on temp copies for: appended model comment (provenance/model hash and
  manifest hash fail), appended rendered-script comment (hash fails), injected
  `NaN` in `evidence/summary.json` (strict JSON + downstream consistency fail),
  swapped/copied `M02.png` over `M01.png` (manifest input hash fails), tampered
  graphical abstract plate PNG (manifest input hash fails), tampered graphical
  abstract manifest metadata, and removed graphical abstract Markdown reference.
- **Actual run on the final tree:** `scripts/audit_release.py` →
  **PASS, 88/88 checks, 0 failing**; audit tests 21 passed; audit source/test
  lint clean.
- **Final integration follow-ups from the audit's out-of-scope list:** stale
  numbers in `docs/state_contingency_analysis.md` and `docs/formalisms.md`
  regenerated from current v3 evidence; `evidence/report.md` command string and
  documentation examples no longer contain host-specific paths (plus a
  generator-side sanitization patch in `evidence.py`); `.github/workflows/ci.yml`
  now installs with `--frozen`, runs frozen ruff/pytest, checks generated
  catalog and paper manifest, installs Poppler and runs the release audit, and
  the GNN job also scores the recorded criteria with the live parser + PyMDP.

### v3.1 addition: cover and per-idea full-page graphical abstracts

Following the v3 release, the manuscript was extended (paper version 3.1,
manifest schema 2.1) with 47 full-page graphical abstract plates generated by
`scripts/build_graphical_abstracts.py` from committed evidence:

- **Cover graphical abstract (PDF page 1):** title/subtitle/author/date,
  five-stage corpus pipeline, worked M01 decision situation with annotated
  `A[o,s]` and `B[u0,s′,s]` state-space heatmaps and the exact EU/IG/neg-EFE
  policy equations, six verified benchmark KPI tiles, and a 46-tile atlas
  showing seed-0 action shares and distinct-action counts coloured by section
  group.
- **46 idea graphical abstracts (PDF pages 2–47, one full page per idea):**
  each plate combines a two-column front panel (authored thesis "idea in brief"
  plus "decision situation": who decides and the whole leading sentence(s) of
  bottleneck/key tradeoff) with source attribution, panels A–E from the
  technical figure pipeline (likelihood, dynamics, log-preference/prior/habit,
  closed-loop beliefs with s/o/u strips, chosen EU/IG and policy confidence), a
  new evidence-derived panel F ("decision at a glance": t=0 policy-probability
  bars, selected action, EU/IG/neg-EFE, seed-0 counts, 231-point grid-optimal
  counts, seeds passed, sensitivity conditions passed, preference gain), a
  full-width **benchmark band** (performance benchmark seed/multi-seed/simplex/
  v1→v3/rank rows, 8-condition sensitivity pass/fail screen, and state-space
  context with `D`/`E` vectors, `I(O;S)`, self-transition, best-IG counts,
  interop ports, and a grid-optimal stacked bar), the wrapped full vocabulary,
  a compact reading key, and provenance/caveat.
- **Dense-refresh review (v3.1 plates):** after a full-corpus width/overflow
  diagnostic, text wrapping for the front panel, vocabulary, and footer was
  changed to measured DejaVu Sans advance width; the vocabulary wraps to 28/1.80
  in with bold first lines, line heights were tuned, and panel F's subgrid was
  rebalanced so the longest headers (M31/M34), longest theses (M32), longest
  vocabulary (M44), and shortest panels (M43) remain collision-free at ≥7 pt.
- **Review and implementation decisions:** the plates were designed for the
  6.2 in text measure (6.2 × 8.52 in), enforce a ≥7 pt font floor with
  colour-blind-safe redundant encodings, avoid ellipsis/truncation, keep all
  numbers tied to JSON evidence, and were visually inspected on cover, M01,
  M08, M21 (T=20), M32 (longest thesis), M37, M46, and rendered PDF pages. The
  PDF replaces the separate title page with the cover plate and inserts the 46
  idea plates immediately before the TOC, so Contents starts on page 48 and no
  blank pages are introduced (verified by audit: cover text on p. 1, idea plate
  for Mxx on page 1+xx, Contents on p. 48, 0 overflow words).
- **Formats and checks:** vector PDFs embedded full-width in LaTeX (with
  bookmarks) plus 300 dpi PNGs in the Markdown/HTML Graphical Abstracts section
  (short alt + prose captions, print page-break CSS); manifest SHA-256/hash
  coverage extended to all 94 plate files (537 inputs total); audit extended to
  88 checks; `tests/test_abstracts.py` (8 tests) covers dimensions, font floor,
  text-extent containment and CLI check mode; `tests/test_paper.py` verifies
  Markdown/HTML/TeX embedding and manifest round-trip; three new audit tamper
  tests cover plate/manifest/reference tampering. Residuals are unchanged:
  plates are illustrative-model communication devices, not empirical evidence.

### v3.2 addition: tighter margins, all-page link audit, two-step worked examples, Definition 9, and scholarship

The v3.2 pass (release 3.2.0; paper version 3.2) tightened layout, deepened
worked-example arithmetic and audit coverage, and expanded the formal and
scholarly apparatus without changing any model matrices or rollout evidence:

- **Smaller side margins.** `latex_preamble.tex` geometry is now
  `left=right=0.95in`, `top=0.9in`, `bottom=0.95in` (6.6 × 9.15 in text block,
  previously 1.15 in sides / 6.2 in measure). Graphical abstract plates remain
  authored at 6.2 × 8.52 in and embed at `\textwidth` (6.6 × 9.07 in, fitting
  the text height and printing ≥7 pt plate text at ≥7.45 pt). Audit
  `pdftotext -bbox` reports text block x = [67.83, 543.86] pt (0.942–0.946 in
  margins), 0 gross and 0 mild overflow words.
- **Red hyperlinks verified across the whole document.** Model Index section
  links now wrap the whole `§ x.y (p. N)` cell in `\hyperref[...]` with an
  unlinked `\pageref*` page number, so the closing punctuation is red as well.
  Audit adds a whole-document `pdftohtml -xml` scan: all 598 alphanumeric body
  link spans on 126 pages (538 internal, 60 external, 194 unique targets) use
  the dark-red link colour; the Contents-page check remains and reports 69 red
  link spans.
- **Expanded worked examples and analysis.** Worked-example JSON is now schema
  1.1 and records, per action, the per-observation EU terms `q(o|u)C[o]`, the
  3×3 per-`(s',o)` IG contributions, and per-observation IG sums, each checked
  to sum to the reported EU/IG within `1e-9`. It adds a t=1 update block
  (`p1 = B[u0]q0`, unnormalized likelihood vector, normalized `q1`, PyMDP
  `beliefs[1]`, max error) recomputed from recorded `actions[0]` and
  `observations[1]`; max |Δ q1| = **9.41e-08** across all 46 models. The paper's
  per-model worked tables include EU/IG decomposition rows and t=1 notes; the
  Results section summarizes the verification. New tests cover synthetic t=1
  mismatch failure, term sums, and committed recomputation.
- **Auto-numbered formalisms.** The canonical registry adds **Definition 9**
  (`def:two-step-verification`) with equations **(22)–(23)** for the t=1
  prediction and posterior, bringing the registry to Table 1, Definitions 1–9,
  Gate 1, Protocols 1–2, and 23 equations; per-model equations remain
  auto-numbered `(Mxx.1)`–`(Mxx.5)`. Audit now derives the expected formalism
  heading count from the registry rather than hardcoding 11.
- **Scholarship.** Three DOI-verified references (`ioannidis2005`,
  `button2013`, `nuzzo2014`) sharpen §4.9's reading of the corpus as an
  exploratory, small-corpus instrumentation study; a new paragraph connects
  per-term arithmetic and t=1 checks to reproducible-research and model-card
  practice, and `docs/scholarship_notes.md` records Crossref metadata checks.
- **Publication metadata and DOI integration.** The release sidecars
  `manuscript/publication.json`, `.zenodo.json`, `CITATION.cff`, `codemeta.json`, and
  `README.md` carry the reserved production Zenodo concept DOI
  `10.5281/zenodo.25643073` and version DOI `10.5281/zenodo.25643074`; the paper
  front matter and graphical abstract cover print them, and audit verifies
  agreement across all sidecars and the manifest (538 hashed inputs).
- **Audit and tests.** Audit now runs **91 checks** (adds whole-document red
  links, the t=1/EU-IG decomposition check, and publication/DOI metadata
  consistency; worked-example schema and summary validation updated to 1.1).
  All 91 pass with 0 failures; the full
  test suite, ruff, `build_paper --check`, `build_repo --check`, and
  `build_graphical_abstracts --check` pass on the release tree.

### v4.0.0 addition: model-specific generative redesign and scholarship enrichment

Review of the v3.2 plates and rollouts found that many of the 46 3×3×3 POMDPs still shared template-like observation patterns (similar near-diagonal `A`, stage-progression `B`, and repeated observation traces such as `102220012101`) even though their labels and prose differed. Version 4.0.0 addresses this at the model level:

- **Orchestrated redesign:** six scoped T3 batch agents re-authored the 46 idea directories (M01–M08, M09–M16, M17–M24, M25–M31, M32–M38, M39–M46), editing only `ideas/Mxx_*/model.gnn.md` and `section.yaml`; the integration lane regenerated evidence, analyses, figures, graphical abstracts, catalog, and manuscript. Frozen metadata, verbatim source excerpts, labels/indices, and interoperability ports were preserved.
- **Situation-specific generative models:** every model now has a domain-specific observation confusion matrix `A[o,s]` (asymmetric ambiguity and misleading readouts), distinct action-conditioned transition mechanisms `B[u,s',s]` (costly proof, commitment/lock-in, consolidation, spillover, reversal, backfire, and state-contingent side effects rather than a common stage-progression template), stakes-appropriate `C`, situation-specific priors `D`, and non-uniform actor habits `E`. State/observation/action meanings, model-card prose, `ModelAnnotation`, equation commentary, and `active_inference` readings were rewritten to match the numbers; stale hand-copied worked tables were removed from model files in favor of generated evidence.
- **Measured diversity and robustness:** all 46 `A` matrices are distinct; across 1,035 model pairs the minimum pairwise `max(|ΔA|,|ΔB|)` is **0.17** and the median is **0.48** (0 identical pairs). Seed-0 rollouts yield **46/46 distinct observation traces, 46/46 distinct action traces, and 46/46 distinct action+observation traces**, with **30 distinct action-count profiles** and 8 distinct four-step observation prefixes. All 46 models pass strict GNN validation and seed-0 recorded criteria, and all five seeds (seeds 0–4: **230/230 model-seed runs**, 46/46 models). The one-factor sensitivity screen passes 184/184 checks at baseline; `a_mix_uniform_0.2` is the most disruptive condition at 176/184 (39/46 models preserve all criteria), no condition loses an EFE-consistency check. Regenerated analyses are recorded in `evidence/` and summarized in the manuscript's §3.2 diversity paragraph.
- **Versioning and release metadata:** the repository, manuscript, paper version, CITATION.cff, codemeta.json, `.zenodo.json`, `manuscript/publication.json`, README, and cover/front matter are versioned **4.0.0** (paper **4.0**), with the stable concept DOI `10.5281/zenodo.25643073` and version DOI `10.5281/zenodo.25645059` for this release. All evidence, analyses, 49 main figures, 47 graphical abstract plates, catalog cards, 4.0 manuscript outputs, and manifest are regenerated from the revised models.

### v5.0.0 addition: structured scholarship and deeper situation-specific enrichment

Version 5.0.0 strengthens the scholarly and domain-generative layer across all 46 ideas:

- **Required scholarship schema.** Every `section.yaml` now carries a schema-required `scholarship` block with `source_grounding`, `modeling_choices` (4–6 items), `parameter_rationale` (3–5 items), `empirical_anchors` (3–5 items), `rival_explanations` (2–4 items), `policy_reading`, and `revision_conditions` (2–4 items). Six scoped batch agents authored these blocks from the frozen source paragraphs and domain reasoning without inventing citations or quantitative evidence.
- **Generative-model and model-card refinement.** Agents revised observation confusions, action-conditioned side effects/reversals, preferences, priors, and habits where fidelity could be sharpened; aligned state/observation/action meanings, model cards, `ModelAnnotation`, equations, and `active_inference` readings; and preserved frozen metadata, verbatim excerpts, labels/indices, interoperability port names/types, and the 3×3×3 GNN interface.
- **Measured results after regeneration.** All 46 models pass strict GNN validation and seed-0 recorded criteria (27 use all three actions, 19 use two; mean normalized entropy 0.761; mean preference gain 0.658); all 46 pass all five seeds (230/230 model-seed runs); baseline sensitivity passes 184/184 gates (worst `a_mix_uniform_0.2` 177/184, 40/46 preserve all; `c_scale_1.5` and `gamma_32` preserve all 184; no EFE-consistency losses). All 46 `A` matrices and all 46 seed-0 action+observation traces are distinct (min pairwise `max(|ΔA|,|ΔB|) = 0.18`, median 0.48; 31 action-count profiles). Interoperability default mean response rate is 0.091518 (min 0.005208, max 0.239583); condition means span 0.0845–0.0961 with chain-rank correlations 0.85–0.95 and at most 1 degenerate edge (short horizon).
- **Rendering and release.** Generated idea READMEs, model cards, and manuscript model subsections now render the scholarship rationale alongside evidence; the paper is 381 pages / 151,769 words, paper version 5.0, release 5.0.0, with version DOI `10.5281/zenodo.25646329`. All evidence, analyses, 192 figure files, catalog cards, manifest, and manuscript outputs were regenerated from the revised models; release audit passes 91/91 and the full test suite passes 282 tests (1 skipped).

---

## 6. Residual limitations after v4.0.0

- **Constructed models, not forecasts.** All 46 models remain illustrative
  horizon-1 3×3×3 POMDPs with hand-authored priors; nothing here validates an
  a16z prediction, market, or policy.
- **Post-hoc thresholds and remediation.** The recorded criteria were defined
  after v1 and the v3/v4 model remediations were informed by multi-seed
  diagnostics. The 230/230 multi-seed pass rate should therefore be read as a
  robustness property of the remediated artifact family, not as confirmatory
  evidence that arbitrary authored models would pass.
- **Trace uniqueness resolved in v4.0.0/v5.0.0.** All 46 `A` matrices and all 46 A/B
  matrix pairs are distinct (min pairwise `max(|ΔA|,|ΔB|) = 0.18`, median 0.48),
  and all 46 seed-0 action+observation traces are distinct (46/46); the v3.2
  coincidence between M23 and M45 no longer holds in the regenerated evidence.
- **Two-action structure.** 19/46 models exercise two actions at seed 0: in 11
  the unused action is never policy-optimal on the grid (an explicitly documented
  dominated foil), and in 8 it is policy-optimal on part of the belief simplex
  but unexercised at seed 0. "All actions exercised" holds for 27/46 models, and
  all three actions are policy-optimal somewhere on the grid for 35/46 models.
- **Exploratory inference.** Bootstrap intervals, paired effects, and McNemar
  tests describe these 46 models; they are not population inference and were
  not preregistered.
- **Interop mechanism only.** Coverage is enforced by construction; response
  rates are sensitivity measures over explicit chains, not causal or economic
  effects.
- **Tooling residual** (`L-3`): `validate_repo.py --write-report` does not yet
  restrict output paths to the repository tree. Host-specific paths were removed
  from evidence/report output and documentation examples (`evidence.py` now
  sanitizes the recorded command string); the remaining host-path mentions are
  intentional local-environment instructions in `AGENTS.md` and the historical
  red-team report/test fixtures.
- **AI/analysis residual:** the sensitivity screen uses one-factor perturbations
  at seed 0; it is not a full uncertainty propagation, and paired bootstrap
  intervals are descriptive over a fixed authored corpus.

## 7. Reproducing the v3 verification

```sh
export GNN_HOME=/path/to/Generalized_Notation_Notation
PY="$GNN_HOME/.venv/bin/python"
export PYTHONPATH=src

"$PY" scripts/validate_repo.py --gnn --verbose
"$PY" scripts/collect_evidence.py --workers 3 --verbose
"$PY" scripts/analyze_active_inference.py --label v2_refined --verbose
"$PY" scripts/build_worked_examples.py --verbose
"$PY" scripts/analyze_state_contingency.py --verbose
"$PY" scripts/run_robustness.py --verbose
"$PY" scripts/run_interop.py
"$PY" scripts/run_interop_sensitivity.py --verbose
"$PY" scripts/build_visualizations.py --out-dir manuscript/figures
"$PY" scripts/build_repo.py --verbose
"$PY" scripts/build_paper.py
"$PY" scripts/audit_release.py
```

The four red-team reports are retained verbatim in this directory as the audit
trail for the v2 → v3 changes above.

## 8. v6.0.0 addendum: factored-model architecture pass

Version 6.0.0 converts every model from the earlier shared 3×3×3 single-factor template
into a custom **factored categorical POMDP** with exactly two named state factors
(2–4 levels each), two to four named observation modalities (2–4 levels each), two to
four actions, and 4–8 bespoke `custom_elements` per situation. Section schema 2.0
requires the factored model card fields and `model_class: factored_categorical_pomdp`;
each GNN file uses `GNNSection = ActInfFactored` with suffix-paired `A_m`/`B_f`/`C_m`/`D_f`
blocks, per-factor tensor-order declarations, and composed joint matrices for the live
evidence pipeline.

- **Validation and evidence.** All 46 models pass strict GNN validation, in-repo
  factored-matrix validation, extraction/composition, rendering, execution, and seeded
  simulation (46/46). Joint state/observation spaces are bounded at twelve: 22 models
  have 6 joint states, 2 have 8, 22 have 12; 38 have 2 observation modalities and 8 have
  3; 30 have 3 actions and 16 have 4.
- **Analyses.** Generalization to arbitrary joint lengths covers Active Inference
  metrics, worked two-step examples (46/46; max |Δ neg-EFE| 4.07e-7, max |Δq(π)|
  1.26e-6, max |Δt1| 1.06e-7), state-contingency diagnostics (231 points per model;
  policy-optimal histogram 0/15/24/7 for 1/2/3/4 actions), normalized payoff (PG_norm
  0.253 → 0.182, 6 up / 40 down; chosen-EU quantile 0.741 → 0.603, 1 up / 45 down),
  multi-seed robustness (230/230 model-seeds; 46/46 all seeds), one-factor sensitivity
  (baseline 184/184 gates; worst condition a_mix_uniform_0.2 at 179/184), and
  interoperability with deterministic projection of legacy three-slot mappings onto
  factored action and joint-observation ranges (11 chains, 63 edges, coverage 46/46;
  default mean edge response 0.1066; 1 degenerate edge only at short horizon T=12).
- **Artifacts and release.** All evidence, analyses, worked examples, 49 main figures
  (98 files), 47 graphical abstract plates (94 files), catalog READMEs, and the IMRAD
  manuscript were regenerated from the factored models. The release is version 6.0.0,
  paper 6.0, 398 pages, with version DOI `10.5281/zenodo.25648136` and concept DOI
  `10.5281/zenodo.25643073`. Release audit passes 91/91 checks.
- **Residual limits.** The models remain illustrative hand-authored priors with bounded
  12-state/12-observation joint spaces; they are not empirical forecasts or tests of the
  source theses. Two state factors are required because the external GNN PyMDP renderer
  composes `A` only in 2D or 3D; this constraint is enforced and disclosed. Post-hoc
  thresholds, held-out-seed diagnostics, one-factor sensitivity, and exploratory
  bootstrap intervals remain as recorded above.
