# Independent Red-Team Audit: Code, Verification, Reproducibility, and Security

**Repository:** `gnn-a16z-2027`
**Branch / audited commit:** `v3/rt-code` at `731ffb4e4000d16b2237267f80454d4a5e2c1c9e` (`731ffb4`)
**Audit date:** 2026-12-24 (America/Los_Angeles; UTC output timestamps 2026-12-25)
**Scope:** read-only inspection of the worktree; all destructive/mutation probes were run on
a scratch copy under `/private/var/folders/vc/rgmbpjpj0dbg61vr54xjskc80000gn/T/opencode/rt_scratch/`.
The only repository file written by this audit is `docs/red_team_code.md`.

## Environment

| Component | Version / identity |
| --- | --- |
| Worktree Python | No project `.venv` present in this worktree; used the GNN checkout interpreter with `PYTHONPATH=src` (as allowed by the brief). |
| Python | 3.14.10 |
| GNN checkout | `/Volumes/GitVault/Username/ActiveInferenceInstitute/Public/Generalized_Notation_Notation` at `e218900b5a9950947a1a50b26655b19c6347f6e9` (`v2026.12.16-64-ge218900b5`, version `2026.12.16`) |
| PyMDP | `inferactively-pymdp` 1.0.5 |
| Project deps in interpreter | PyYAML 6.0.4, jsonschema 4.26.0, pytest 9.2.0, ruff 0.17.6 |
| Plotting | matplotlib 3.11.2, numpy 2.5.5 |
| Paper toolchain | pandoc 3.15, Tectonic 0.17.0 (`xdvipdfmx` 0.1) |
| Host | macOS/Darwin 27.2.0, arm64 |

## Baseline (green) results

All commands were run from the audited worktree `731ffb4` with `PYTHONPATH=src` and the GNN
interpreter. Runtimes include interpreter startup and are single-run observations on this host.

| Command | Result | Exit | Time | Notes |
| --- | --- | ---: | ---: | --- |
| `python -m pytest -q -rs` (with `GNN_HOME` exported) | 131 collected; **130 passed, 1 skipped** | 0 | ~81 s (52 s when no GNN CLI was on env; see note) | Only skip: `tests/test_validate.py:52: M46 is already complete`. Without `GNN_HOME` on the process env, 3 tests skip (the two live-GNN integration checks plus the M46 skip), consistent with the README's "skip cleanly" statement. |
| `ruff check src scripts tests` | All checks passed | 0 | 0.25 s | |
| `scripts/validate_repo.py --gnn --verbose` | Validated 46/46 ideas (GNN CLI: ran) | 0 | 16.2 s | GNN `validate --strict` ran for all 46. |
| `scripts/score_active_inference.py --all --thresholds` | 46/46 PASS | 0 | 34.4 s | All four gates pass; max `efeErr=2.2e-07` observed in printed rows. |
| `scripts/build_repo.py --check` | OK 47 generated file(s) up to date | 0 | 0.26 s | |
| `scripts/build_visualizations.py --check` | CHECK OK: 49 figures present and non-empty | 0 | 0.16 s | |
| `scripts/build_paper.py --check` | OK paper inputs and outputs check passed (46 complete sections) | 0 | 0.87 s | |
| `scripts/audit_release.py` | RELEASE AUDIT: PASS (0 failing checks) | 0 | 0.49 s | |
| Full `build_visualizations.py --out-dir <temp>` | Wrote 49 figures | 0 | 26.0 s | All 49 PNGs byte-identical to `manuscript/figures/`. |
| Full `build_paper.py --out-dir <temp>` | Built full paper, PDF engine tectonic | 0 | 28.6 s / 27.4 s (two runs) | md/tex/html/PDF byte-identical to committed files and to each other, including PDF bytes. |
| `scripts/analyze_active_inference.py --summary-out <temp> --per-model-dir <temp>` | Wrote summary + 46 files | 0 | ~1 s | Deterministic after removing `generated_at`; fresh output equals committed summary/per-model JSON exactly (excluding `generated_at`). |
| `scripts/run_interop.py --out <temp>` (two runs) | Ran 11 chains | 0 | 0.58 s | Both outputs and committed `evidence/interop_results.json` byte-identical. |
| `scripts/collect_evidence.py --codes M01 --out-dir <temp>` | Collected one model | 0 | varies | Reproduced valid evidence; used repeatedly for mutation probes. |

Note: README `uv run python ...` commands were not exercised with a freshly created project
`.venv` because creating one in the worktree was outside the write scope; equivalent commands
were run with the GNN interpreter (which has all project, plotting, PyMDP, and paper tooling).
The documented `--help` flags for every script in `README.md`/`docs/` exist and match the
implementations; no broken relative Markdown links were found.

---

## Confirmed defects (sorted by severity)

Severity key: **High** = a declared verification/release gate can return a false green or
accept materially invalid evidence/models; **Medium** = real correctness, integrity, or
reproducibility gap with narrower blast radius or an explicit/documented caveat; **Low** =
hygiene, documentation drift, or hardening issue.

| ID | Severity | Area | File:line | Finding | Reproduction / evidence | Recommended fix |
| --- | --- | --- | --- | --- | --- | --- |
| **H-1** | **High** | Audit / evidence / paper integrity | `scripts/audit_release.py:163-237,289-316`; `src/gnn_a16z_2027/paper.py:2975-3017`; `src/gnn_a16z_2027/evidence.py:683,843-845`; `src/gnn_a16z_2027/active_analysis.py:294-310` | `audit_release.py` and `build_paper.py --check` never verify that committed evidence, per-model artifacts, rendered scripts, figures, provenance, or manuscript outputs still match current models/inputs. `model_file_sha256`, `rendered_pymdp.py.sha256`, `summary.json`↔per-model `summary.json`, and the Active Inference summary's `source.evidence_summary_sha256` are recorded but never checked. Stale or tampered artifacts pass every documented release check. | In a scratch copy: (a) change `C={(-1.28, 0.02, 1.01)}` to `C={(-1.20, 0.02, 1.01)}` in M01 `model.gnn.md` → `audit_release.py` exit 0 PASS, `build_paper.py --check` exit 0, `build_visualizations.py --check` exit 0, `validate_repo.py --no-gnn` exit 0. (b) Set `evidence/summary.json` M01 `mean_neg_efe=123.456`, `action_counts=[0,0,12]` → all of the same commands exit 0 PASS. (c) Set M01 `preference_gain=999.0` in `evidence/active_inference_summary.json` → audit exit 0 PASS, paper check exit 0; changing the per-model `active_inference/M01.json` only fails `build_repo.py --check` (catalog drift), not audit/paper. (d) Append `# tampered comment` to `evidence/models/M01/rendered_pymdp.py` without changing its `.sha256` → audit PASS. (e) Copy `M02.png` over `M01.png` → audit PASS, visualization check PASS. (f) Edit `manuscript/gnn-a16z-2027.md` (`46/46`→`0/46`, `1.097`→`9.999`) → audit PASS, paper check PASS. (g) Change `summary.json` `gnn_commit` to `000…` and `generated_at` to 1999 → audit PASS. (h) Append a newline to `evidence/summary.json` so actual SHA-256 `680e5f…` differs from recorded `evidence_summary_sha256=13871b…` in `active_inference_summary.json` → audit PASS, paper check PASS. (i) Change a sentence in M01 `section.yaml` → `build_repo.py --check` fails (good), but paper check and audit still PASS. | Make the release audit/check fail closed on staleness: verify each `provenance.json:model_file_sha256` against the current model file; verify `rendered_pymdp.py` against `.sha256` and provenance; verify aggregate `summary.json` entries equal per-model `summary.json`; recompute/recompare `active_inference_summary.source.evidence_summary_sha256` to `sha256(evidence/summary.json)`; verify `active_inference/Mxx.json` metrics equal recomputation from `extracted.json` + `simulation.json` (or at least validate them); verify figure bytes against a committed manifest or rebuild into a temp dir and compare; verify paper outputs by rebuilding to a temp dir and comparing md/tex/html/PDF hashes (with `SOURCE_DATE_EPOCH`), and verify paper numbers against evidence. Add regression tests for each tamper probe. |
| **H-2** | **High** | Active Inference metric integrity | `src/gnn_a16z_2027/active_inference.py:73-79,82-120,207-225,254,281-288` | The EFE recomputation gate is bypassable with truncated or non-finite data. The loop only computes errors for timesteps present in `expected_free_energy`; `max(efe_errors)` silently ignores a `NaN` that appears after a finite value; beliefs and policy posteriors are not checked for length, finiteness, non-negativity, or normalization; `_vector` and matrix checks use comparisons that are false for `NaN`. A simulation with one correct EFE row, or with `NaN` later, passes all four quality gates with `efe_recomputation_max_abs_error = 0.0`. | Direct probe using committed M01 `extracted.json` + `simulation.json` via `compute_metrics(...)`: baseline `thresholds_passed=True`, `efeErr=1.32e-07`. Set `expected_free_energy` to only the correct first-timestep row `[rows[0]]` → `thresholds_passed=True`, all checks True, `efe_recomputation_max_abs_error=0.0`. Set `beliefs[1]=[nan,nan,nan]` and `expected_free_energy[1]=[nan,nan,nan]` → same all-True/0.0 result. Set only `expected_free_energy[1]=[nan]*3` → same. Set `policy_posterior[0]=[nan]*3` → thresholds still True (metrics silently kept going). Direct calls: `validate_matrices` accepts `NaN` in A/B/C/D/E and accepts negative A/B entries whose columns sum to 1 (e.g. A column `(-0.5, 1.0, 0.5)`). | Require `len(expected_free_energy) == T` and `len(policy_posterior) == T`, each row length 3, all values finite; reject non-finite/negative/non-normalized beliefs (length 3, sum≈1) and non-finite policy rows; if any required field is missing/non-finite, make the corresponding check fail explicitly rather than skipping it; compute maxima with an explicit non-finite guard and fail closed (`any(not math.isfinite(x))`). Validate all matrices with finite/non-negative checks and a shared strict helper. Add regression tests for truncated arrays, NaN/Inf at first/middle/last timestep, and unnormalized/negative beliefs. |
| **H-3** | **High** | Model validator soundness / CI gate | `src/gnn_a16z_2027/validate.py:151-200,303-325`; `src/gnn_a16z_2027/active_inference.py:82-120`; `.github/workflows/ci.yml:40-74` | `validate_repo.py` does not parse or check the numeric matrices at all. Negative entries in `A`/`B` whose columns sum to 1, all-zero columns in `B`, and transposed `B` slices pass both `--no-gnn` and `--gnn`; the live GNN `validate --strict` also accepts them (`valid:true`, compliance), while only `render`/PyMDP rejects them. Because the CI `gnn-validation` job runs only `validate_repo.py --gnn` (not render/score), an invalid model can pass the declared CI validation gate. Separately, section numeric claims are not cross-checked against the model: changing model `C` from `(-1.28, 0.02, 1.01)` to `(-1.28, 0.02, 0.90)` while section still says `C = (-1.28, 0.02, 1.01)` still passes `validate_repo --gnn` and `score_active_inference --thresholds`. | Scratch mutations of M01: (1) `A` first column `(-0.5, 1.0, 0.5)` → `validate_repo.py --no-gnn` exit 0, `--gnn` exit 0, live `gnn validate --strict --json` exit 0 `valid:true`; `collect_evidence` then fails at `gnn render` (render error), and `score_active_inference` reports `M01 ERROR A must contain finite nonnegative probabilities` exit 1. (2) `B[u0]` first column all zeros → same: local/`--gnn`/GNN validate PASS; collect fails at render. (3) transpose of `B[u0]` (columns no longer sum to 1) → same validate PASS; collect fails at render. (4) `A` with `NaN` → local `--no-gnn` PASS; GNN validate rejects (exit 1); `gnn extract` reports a structured parse error. (5) `C` → `(-1.28, 0.02, 0.90)` → `validate_repo --gnn` exit 0, `score_active_inference --codes M01 --thresholds` exit 0 (`actions=[4,2,6]`, `pref_gain=+0.348`), while `section.yaml:75` still states `C = (-1.28, 0.02, 1.01)`. Direct `validate_matrices` probe confirms `NaN` A/B/C/D/E and negative A/B accepted (exit no exception). | Add an independent, strict matrix validator to the repository validator (reuse/align with `interop.validate_matrices`, which already checks finiteness, `[0,1]`, and column sums): parse `A`–`E` from `model.gnn.md`, check exact shapes, finiteness, non-negativity, column stochasticity, and declared `b_tensor_order`; fail if unparsable. Make `active_inference.validate_matrices` share the same strict checks (it currently diverges from `interop.validate_matrices`). Cross-check section numeric statements where present (e.g. `C = (...)` in `gnn_model.preference`, and any explicit probabilities in `dynamics`/`prior`) or remove duplicated concrete numbers from prose. Extend CI to run `score_active_inference --all --thresholds` (or `collect_evidence --skip-simulation`/render) in addition to validate. |
| **M-1** | **Medium** | Validator CLI false-green modes | `src/gnn_a16z_2027/validate.py:226-234,263-266,275-281,357`; `scripts/validate_repo.py:48-59`; `src/gnn_a16z_2027/cli.py:20-36` | When the GNN CLI is unavailable, `validate_repo.py --gnn` records a warning, sets `gnn_validation_ran:false`, and still prints `OK` and exits 0. Unknown `--codes` are silently dropped (`--codes M99` → `OK Validated 0/0 ideas`, exit 0; `--codes M99,M01` validates only M01 and exits 0). With `--only-existing`, missing selected codes are skipped before counting (`OK Validated 0/1 ideas`, exit 0). `gnn-a16z validate` has the same missing-GNN behavior. | `env -u GNN_HOME -u GNN_BIN -u GNN_PYTHON PATH=/usr/bin:/bin PYTHONPATH=$PWD/src "$PY" scripts/validate_repo.py --gnn --verbose` → exit 0, `OK Validated 46/46 ideas (GNN CLI: not run)` + warning. `... --no-gnn --codes M99` → exit 0, `OK Validated 0/0 ideas`. `... --gnn --codes M99,M01` (no GNN) → exit 0, `OK Validated 1/1 ideas`. With M46 directory temporarily renamed, `--no-gnn --only-existing --codes M46` → exit 0, `OK Validated 0/1 ideas`. | Add `--require-gnn` (or make `--gnn` fail when GNN is missing; reserve a warning for an explicit `--allow-missing-gnn` development mode). Reject unknown codes against the corpus before filtering. Make `--only-existing` report skipped codes as selected-but-skipped and fail when nothing was validated (or require an explicit `--allow-empty`). Make `report["ok"]` false when `selected != passed + failed + skipped` or when `run_gnn and not gnn_validation_ran` under strict mode. Update `docs/claims_and_limits.md`/`docs/verification.md` to match the new behavior. |
| **M-2** | **Medium** | YAML / placeholder validation soundness | `src/gnn_a16z_2027/paths.py:22-27`; `src/gnn_a16z_2027/validate.py:59-63,157`; `scripts/audit_release.py:73,107` | PyYAML `safe_load` silently accepts duplicate mapping keys (last value wins), and placeholder detection is case-sensitive/exact-match only. Duplicate keys can hide invalid/TODO text in `section.yaml`; lowercase or other placeholder tokens in long-enough strings pass. The raw-text check for model files only looks for uppercase `TODO`. | Scratch M01 `section.yaml`: insert an earlier duplicate `thesis: 'TODO hidden duplicate key value'` immediately before the real `thesis:` line → `validate_repo.py --no-gnn --codes M01` exit 0 PASS (`TODO` text present on disk but absent from parsed dict). Append ` tbd todo FIXME PLACEHOLDER` to the thesis → exit 0 PASS. Set `active_inference.inference_problem` to `"tbd " * 30` → exit 0 PASS (short `TBD` alone fails only on schema `minLength`, not placeholder detection). `find_todos` checks `"TODO" in obj` and `obj.strip() in {"", "pending", "TBD"}` only. | Load YAML with a custom `SafeLoader` that rejects duplicate keys (and record the line/column); apply placeholder scanning to raw text (case-insensitive regex covering TODO/TBD/FIXME/PLACEHOLDER/XXX, plus bracketed template markers) in both `section.yaml` and `model.gnn.md`; add explicit `maxLength` bounds to schema strings; test duplicate-key, lowercase-placeholder, and template-marker bypasses. |
| **M-3** | **Medium** | Non-standard JSON / non-finite numbers | `src/gnn_a16z_2027/evidence.py:196-228,253-272`; `scripts/audit_release.py:197,223`; `src/gnn_a16z_2027/paper.py:495-500,560-575`; `src/gnn_a16z_2027/active_analysis.py:280,308` | Python's `json.loads` accepts non-standard `NaN`/`Infinity`, and the codebase accepts them as valid numeric values (`isinstance(x, (int, float))`), never checking `math.isfinite`. `summarize_simulation` flattens NaN-producing arrays into `mean_*`; `json.dumps` then writes non-portable `NaN` tokens. | Replace the first `mean_neg_efe` value in `evidence/summary.json` with the literal token `NaN` (valid to Python `json.loads`) → `audit_release.py` exit 0 `RELEASE AUDIT: PASS`, `build_paper.py --check` exit 0, `validate_repo.py --no-gnn` exit 0. Direct check of all committed evidence JSON with `parse_constant` confirms current files contain 0 non-standard constants (so this only manifests on tampered/malformed runs). | Reject `NaN`/`Infinity` on JSON load (`parse_constant` raising) in all evidence/audit/paper readers; add `math.isfinite` checks in `_flatten_numbers`, `_mean_or_zero`, `_check_number_or_int`, audit numeric checks, and metric validators; serialize with `allow_nan=False` so writing invalid JSON fails loudly. |
| **M-4** | **Medium** | Reproducibility / CI / host toolchain | `.github/workflows/ci.yml:17-74`; `scripts/audit_release.py:61-69,310-313`; `src/gnn_a16z_2027/paper.py:2652-2675,2911-2952`; `pyproject.toml` / `uv.lock` | CI does not exercise the v2/v3 release gates: the `tests` job runs only pytest/ruff with minimal deps and `uv sync --extra dev` (not `--frozen`/`--locked`, so `uv.lock` is not enforced); the `gnn-validation` job runs only `validate_repo.py --gnn`, not `collect_evidence`, `score_active_inference --thresholds`, catalog/visualization/paper checks, or `audit_release.py`. Figure/paper reproduction depends on unpinned host tools (pandoc 3.15, Tectonic 0.17.0, matplotlib 3.11.2, numpy 2.5.5) not recorded in `generated/manifest.json` (only `pdf_engine: tectonic`). `audit_release.py`'s `pdf_page_count` fallback regex returns **0** pages on the committed compressed PDF (verified), and the `pdfimages` check is silently skipped when poppler is absent. | `grep`/inspection of CI YAML shows only `pytest`, `ruff`, and `validate_repo --gnn`; no audit/build/score/collect step. On committed PDF: `python3 -c 'import re; b=open("manuscript/gnn-a16z-2027.pdf","rb").read(); print(len(re.findall(rb"/Type\\s*/Page\\b", b)))'` → `0` (pdfinfo is installed here, so the audit happened to use pdfinfo). With `pdfimages` hidden, the image-object check simply does not run. | Add CI jobs/steps for `build_repo.py --check`, `build_visualizations.py --check`, `build_paper.py --check`, `analyze_active_inference.py` reproducibility, `score_active_inference.py --all --thresholds`, `collect_evidence.py` on a representative subset (or full with cache), and `audit_release.py`; use `uv sync --frozen` (or `--locked`) for the project env; declare/install pandoc/Tectonic/poppler in the audit job or use a pure-Python PDF parser; remove the broken regex fallback or fail loudly when `pdfinfo`/`pdfimages` are missing; record tool versions (pandoc, tectonic, matplotlib, numpy, poppler) and Python in the build manifest. |
| **M-5** | **Medium** | Reproducibility / wall-clock leakage | `scripts/extract_corpus.py:505`; `src/gnn_a16z_2027/paper.py:279-287` | `extract_corpus.py` writes `"extraction_date": date.today().isoformat()` into `corpus/manifest.json` (and mirrored `ideas.json`/`ideas.yaml`), and the paper derives its date from that manifest. Re-running the extractor on a different calendar day changes generated corpus files and the manuscript date/hash; the frozen `retrieved` date is hardcoded separately. | Code inspection: `scripts/extract_corpus.py:505` uses `date.today()`; `paper.py:279-287` reads `manifest["extraction_date"]` for `paper_date` and `SOURCE_DATE_EPOCH`. Today the date happens to equal the committed `2026-12-24`, so a same-day rerun would match, but a later-day rerun cannot. | Pass `--extraction-date YYYY-MM-DD` (defaulting to an explicit frozen constant or existing manifest value), never implicit wall clock; add a test that mocks the clock; document the toolchain/date pin in the reproduce section. |
| **M-6** | **Low** | Host path leakage / hygiene | 92 evidence files (`evidence/models/M01..M46/{gnn_validation,render}.json:19/4`), `evidence/validation.json` (`gnn_cli`), `evidence/report.md`; `AGENTS.md`, `docs/model_authoring.md:108,112,128`, `docs/corpus_audit.md:59`, `docs/interoperability.md:46`, `docs/v2_active_inference_refinement.md:131`, `interop/README.md` | The committed evidence embeds local absolute paths such as `/Users/4d/.t3/scratch/2026-12-24-…/ideas/M01_…/model.gnn.md` and `/Volumes/GitVault/Username/.../.venv/bin/gnn`; docs hardcode the same host paths. No secrets are present, but this leaks the local username/scratch layout and contradicts `evidence/README.md:29` ("No host path is hard-coded in the repository"). It also makes provenance host-specific. | `git grep -l "/Users/4d/.t3/scratch" | wc -l` → 92; `git grep -l "/Volumes/GitVault" | wc -l` → 8; `jq -r .gnn_cli evidence/validation.json` prints the absolute GNN path; `jq -r '.data.file' evidence/models/M01/gnn_validation.json` prints the scratch path. | Normalize evidence envelopes before writing (store repository-relative model path and a logical GNN binary name/version/commit instead of absolute executable/file paths; redact scratch prefixes), scrub hardcoded host paths from docs (use `$GNN_HOME`/`/path/to/...`), and add an audit/grep check rejecting `/Users/`, `/Volumes/`, `/private/var/folders/` in tracked files. |
| **M-7** | **Low** | Audit invariant quality | `scripts/audit_release.py:236,297-316` | Figure checks are existence, PNG signature, and >20 KB only; PDF image check counts all `pdfimages -list` rows (image + smask) with `>=49`, so the committed PDF's 98 rows for 49 images pass but there is no mapping to the 49 expected files or content check; HTML figure check counts substring `figures/models/` **or** base64 occurrences `>=46` (no check for 49 embedded images); PDF text is never checked against `manuscript/*.md` headings; audit accepts stale PDF when md is edited (see H-1f). | `pdfimages -list manuscript/gnn-a16z-2027.pdf | wc -l` → 100 lines (2 header + 98 image/smask rows for 49 images); `manuscript/gnn-a16z-2027.html` currently has 49 `data:image/png;base64` occurrences and 0 `figures/models/` references; swapping M01.png with M02.png passes audit/visualization check; editing md values passes audit/paper check. | Verify PNG bytes against a deterministic figure manifest (or rebuild figures to temp and compare); parse PDF text (e.g. pdftotext or a PDF library) and assert model headings/figures; count distinct image XObjects (excluding smask) or assert each embedded image matches expected dimensions/hash; require exactly 49 embedded data URIs in HTML and check the HTML/md were derived from the same run manifest. |
| **L-1** | **Low** | Docs vs reality | `docs/verification.md:66,223`; `evidence/README.md:29`; `docs/architecture.md` (`cli.py` row); `src/gnn_a16z_2027/cli.py:1-6` | Verification ladder says the release audit's failure modes include "Any missing/stale artifact or cross-check failure" — it does not detect stale artifacts (H-1). `evidence/README.md` says no host path is hard-coded (M-6). `docs/verification.md`'s CI description shows `GNN_HOME=… uv run python scripts/validate_repo.py --gnn --verbose`, while CI actually runs `"$GNN_HOME/.venv/bin/python" scripts/validate_repo.py --gnn --verbose` (and the `gnn-validation` job does not sync the project env). `docs/architecture.md` says additional `gnn-a16z` subcommands are added by integration lanes, but the final `cli.py` implements only `validate` (other scripts are separate CLIs). | Direct comparison of docs/CI/scripts; `validate_repo.py --help` shows supported flags; `gnn-a16z --help`/`cli.py` show only `validate`. | Update stale statements after fixing H-1/M-6; either implement the advertised `gnn-a16z` subcommands (delegating to scripts) or remove the incremental "added by lanes" wording; align verification docs with the actual CI command. |
| **L-2** | **Low** | Audit schema thresholds weaker than validator | `scripts/audit_release.py:116-121`; `schema/section.schema.json:86-92` | Audit's independent active-inference presence check only requires strings of length ≥20, whereas the JSON Schema requires 60/50/50/50; audit does not re-run schema validation, so a hand-edited section with 21-char fields and a stale `validation.json` would pass audit/paper input checks (paper does run its own schema validator, so this is mostly an independence gap). | Code comparison: audit checks `len(ai.get(k, "").strip()) >= 20`; schema defines `minLength` 60 (inference_problem) / 50 (others). Paper checks schema via Draft202012Validator, so the full paper gate is stricter. | Have audit invoke the schema validator (or import shared validation) rather than duplicating weaker length checks; assert exact counts of validation errors match zero. |
| **L-3** | **Low** | Tooling trust-boundary hardening | `src/gnn_a16z_2027/evidence.py:515-577`; `scripts/validate_repo.py:56-59` | `_locate_simulation_file(run_dir, entry["model_name"])` joins `model_name` (from extract/render metadata) directly into a path; `_locate_rendered_artifact` trusts paths returned in the GNN JSON envelope; `_clean_model_dir`/`_copy_readonly` follow pre-existing symlinks in a user-supplied `--out-dir`; `--write-report` accepts arbitrary relative paths. Current models use corpus-validated names, and the GNN checkout is an explicit trust boundary, so this is hardening rather than an observed exploit. | Code inspection of `evidence.py:565-575` (`base / model_name / "simulation_results.json"`) and `539-563`; `validate_repo.py:56-59` writes `ROOT / args.write_report` with `..` allowed. | Sanitize/validate `model_name` before path joins (reject `/`, `\`, `..`, NUL; or use only planned model name after validation); constrain rendered-artifact lookup to the temp render directory; reject symlinked outputs in evidence/out-dir or use `O_NOFOLLOW`/explicit checks; constrain `--write-report` to repo-relative paths if that is the intended contract. |

---

## Probe matrix (exact commands / code paths and observed results)

All mutation probes were performed in the scratch copy only; original bytes were restored after
each probe. `PY` is `$GNN_HOME/.venv/bin/python`; `GNN_HOME` is exported unless noted.

### Validator / schema probes

| Probe | Command / code | Observed result |
| --- | --- | --- |
| `--gnn` without GNN CLI | `env -u GNN_HOME -u GNN_BIN -u GNN_PYTHON PATH=/usr/bin:/bin PYTHONPATH=$PWD/src "$PY" scripts/validate_repo.py --gnn --verbose` | exit **0**; `OK Validated 46/46 ideas (GNN CLI: not run)` + warning; `report.ok=true`, `gnn_validation_ran=false`. |
| Unknown code only | `... validate_repo.py --no-gnn --codes M99` | exit **0**; `OK Validated 0/0 ideas`. |
| Mixed unknown + known | `... validate_repo.py --gnn --codes M99,M01` (no GNN) | exit **0**; `OK Validated 1/1 ideas` (M99 silently ignored). |
| `--only-existing` with missing dir | rename M46 dir temporarily; `... validate_repo.py --no-gnn --only-existing --codes M46` | exit **0**; `OK Validated 0/1 ideas`. |
| Duplicate YAML key hides TODO | insert earlier duplicate `thesis: 'TODO hidden duplicate key value'` before real thesis; `... validate_repo.py --no-gnn --codes M01` | exit **0**; `OK Validated 1/1 ideas` (raw text has TODO; parsed dict passes). |
| Lowercase placeholders | append ` tbd todo FIXME PLACEHOLDER` to thesis; `... validate_repo.py --no-gnn --codes M01` | exit **0**; `OK Validated 1/1 ideas`. Also `inference_problem: "tbd "*30` (after YAML dump) → exit **0** PASS; short `"TBD"` fails only on schema minLength. |
| NaN in A | replace `(0.78, 0.11, 0.11),` with `(NaN, 0.11, 0.11),`; run `--no-gnn`, `--gnn`, `gnn validate --strict --json`, `gnn extract --json` | local `--no-gnn` exit **0** PASS; `--gnn` exit **1** (GNN validate failed); GNN validate exit 1; GNN extract emitted structured parse error (`GNN-E006`, `non-numeric token(s) ['NaN', ...]`). |
| Negative A (col sums 1) | A = `((-0.5,0.11,0.11),(1.0,0.78,0.11),(0.5,0.11,0.78))`; local `--no-gnn`, `--gnn`, GNN validate, collect, score | local `--no-gnn` exit **0**; `--gnn` exit **0**; GNN validate exit **0** `valid:true`; `collect_evidence` exit **1** at render; `score_active_inference` exit **1** (`ERROR A must contain finite nonnegative probabilities`). |
| Zero-column B | set first column of `B[u0]` to `0.0`; local/`--gnn`/GNN validate/collect | local exit **0** PASS; `--gnn` exit **0** PASS; GNN validate exit **0**; collect exit **1** at render (`render_error`). |
| Transposed B slice | transpose `B[u0]`; local/`--gnn`/GNN validate/collect | local exit **0** PASS; `--gnn` exit **0** PASS; GNN validate exit **0**; collect exit **1** at render. |
| Section/model numeric drift | change model `C` to `(-1.28,0.02,0.90)` while section still says `C = (-1.28,0.02,1.01)`; `validate_repo --gnn --codes M01`; `score_active_inference --codes M01 --thresholds` | validate exit **0** PASS; score exit **0** PASS (`actions=[4,2,6]`, `distinct=3`, `max_share=0.50`, `pref_gain=+0.348`, `efeErr=1.3e-07`). |
| Extra key in `active_inference` | add `evil_extra: true`; `validate_repo --no-gnn --codes M01` | exit **1**; schema error `Additional properties are not allowed ('evil_extra' ...)`. |
| Model name mismatch | change section `gnn_model.name`; `validate_repo --no-gnn --codes M01` | exit **1**; `ModelName ... != section gnn_model.name ...`. |
| Wrong B convention | change `b_tensor_order` in `ModelParameters`; `validate_repo --no-gnn --codes M01` | exit **1**; `ModelParameters.b_tensor_order must be action_next_state_previous_state`. |
| Template strict validity | `gnn validate templates/model_3x3.gnn.md --strict --json` | exit **0**; `valid:true`, 12 variables, 11 connections. (Template `Signature: pending` is explicitly prescribed by `docs/model_authoring.md`.) |
| Invalid visualization code | `build_visualizations.py --check --codes M99`; `--codes M99 --out-dir <tmp>`; `--check --out-dir /nonexistent_dir_xyz` | exit **2** (`ERROR: unknown model code(s): M99`); exit **2**; exit **1** listing missing figures. |

### Active Inference / metric probes

| Probe | Code path | Observed result |
| --- | --- | --- |
| `validate_matrices` NaN / negative | direct import: `validate_matrices(A,B,C,D,E)` | NaN in A, B, C, D, E → **no exception** (PASS); `inf` in A → raises (`A column 0 sums to inf`); negative A/B columns summing to 1 → **no exception** (PASS); negative/NaN not rejected. |
| EFE partial array | committed M01 `extracted.json`/`simulation.json`; construct correct EFE rows from `decompose_efe`; set `sim["expected_free_energy"]=[rows[0]]`; call `compute_metrics` | `thresholds_passed=True`; all checks True; `efe_recomputation_max_abs_error=0.0` (baseline error `1.32e-07`). |
| EFE NaN after finite value | `sim["expected_free_energy"]=rows`; set row 1 to `[nan]*3` | `thresholds_passed=True`; `efe_recomputation_max_abs_error=0.0`; same when `beliefs[1]=[nan]*3` as well. |
| NaN policy | set `policy_posterior[0]=[nan]*3` | `thresholds_passed=True`; `policy_entropy_normalized_mean=0.5037`; no finite check. |
| Boundary share=0.80 | T=5, actions `[0,0,0,0,1]`, C=0 | `max_action_share` check **True** (`<= 0.80`), `preference_gain` **False** (`>` strict) — matches documented thresholds. |
| EFE row length 2 | `expected_free_energy=[[0.1,0.2]]*3` | raises `IndexError` (not gracefully rejected). |
| Empty rollout | `compute_metrics(..., {"actions":[],"observations":[],"beliefs":[]})` | raises `ValueError("simulation must provide non-empty actions, observations and beliefs")` (held up). |

### Audit / evidence tamper probes

Each row was applied to a fresh/restored scratch copy, then `scripts/audit_release.py` and
`scripts/build_paper.py --check` were run (and `build_repo.py --check` /
`build_visualizations.py --check` where noted).

| Tamper | audit | paper check | repo check | vis check | validate (`--no-gnn`) |
| --- | --- | --- | --- | --- | --- |
| Model `C` 1.01→1.20 | PASS (0) | PASS (0) | PASS (0) | PASS (0) | PASS 46/46 |
| Section prose word change | PASS (0) | PASS (0) | **FAIL 1 stale** (0) | PASS (0) | PASS 46/46 |
| `summary.json` M01 `mean_neg_efe=123.456`, `action_counts=[0,0,12]` | PASS (0) | PASS (0) | PASS (0) | PASS (0) | PASS 46/46 |
| `active_inference_summary.json` M01 `preference_gain=999` | PASS (0) | PASS (0) | PASS (0) | PASS (0) | PASS 46/46 |
| `active_inference/M01.json` `preference_gain=999` | PASS (0) | PASS (0) | **FAIL 1 stale** (0) | PASS (0) | PASS 46/46 |
| `rendered_pymdp.py` extra comment (sha file unchanged) | PASS (0) | PASS (0) | PASS (0) | PASS (0) | PASS 46/46 |
| Copy `M02.png` over `M01.png` | PASS (0) | PASS (0) | PASS (0) | PASS (0) | PASS 46/46 |
| Edit paper md (`46/46`→`0/46`, `1.097`→`9.999`) | PASS (0) | PASS (0) | PASS (0) | PASS (0) | PASS 46/46 |
| `summary.json` `gnn_commit=000…`, `generated_at=1999-…` | PASS (0) | PASS (0) | PASS (0) | PASS (0) | PASS 46/46 |
| Append newline to `summary.json` (breaks active-summary source hash) | PASS (0) | PASS (0) | PASS (0) | PASS (0) | PASS 46/46 |
| Replace `summary.json` first `mean_neg_efe` with `NaN` token | PASS (0) | PASS (0) | (not run) | (not run) | PASS 46/46 |

`evidence/summary.json` source hash check: actual `680e5f2e…` vs recorded
`evidence/active_inference_summary.json:source.evidence_summary_sha256=13871bb2d…`; neither
`audit_release.py` nor `build_paper.py --check` noticed.

### Cross-parser / provenance / determinism checks (all held)

- Cross-parser check over all 46 models: GNN `parse_gnn_markdown` matrices/vectors vs
  `interop.parse_model_file` vs committed `evidence/models/*/extracted.json` (A, B, C, D, E):
  **0 mismatches**, max absolute difference **0.0**; all 46 matrices finite and correctly
  column-normalized; no duplicate model names or exposed ports.
- Current model file SHA-256 equals `provenance.json:model_file_sha256` for all 46; current
  `rendered_pymdp.py` SHA-256 equals `.sha256` files for all 46.
- Active inference fresh recomputation: `analyze_active_inference.py` to temp matches committed
  `active_inference_summary.json` and per-model files exactly after removing `generated_at`;
  committed baseline `source.evidence_summary_sha256` matches the documented v1 hash
  `f438afb4…` and README/baseline counts (7/46 gates, 30/16/0 actions) match.
- Rebuild determinism: all 49 figures byte-identical to committed; paper md/tex/html/PDF
  byte-identical across two builds and to committed outputs; PDF `CreationDate` fixed by
  `SOURCE_DATE_EPOCH` (2026-12-24 UTC → Wed Dec 23 16:00:00 2026 PST); PNG metadata contains
  only fixed `Software=gnn-a16z-2027`; interop two runs byte-identical and equal committed.
- Paper/README metrics: PDF 136 pages, md 45,193 words, 49 embedded HTML base64 images,
  46 model headings, 49 image/smask pairs (98 `pdfimages` rows for 49 images), 11 chains /
  63 edges / 46 covered / mean response 0.0992 — all match README/docs claims.

---

## Hardening suggestions and prioritized v3 remediation checklist

### P0 — make false-green impossible

1. **Fix H-1/H-2 in code first.** Add a shared strict matrix/simulation validator and make
   `compute_metrics` fail closed on missing/non-finite arrays; reject non-finite/unnormalized
   beliefs and policy rows; make `validate_matrices` reject `NaN`/`Inf` and negative/out-of-range
   A/B/C/D/E; reject `NaN`/`Infinity` in every JSON reader and use `allow_nan=False` when writing.
2. **Strengthen `audit_release.py` into a hash/value audit.** Verify `model_file_sha256`,
   rendered-script SHA, per-model↔aggregate summary equality, active-summary source hash,
   evidence↔model matrix equality, figure hashes (or temp rebuild compare), and paper
   rebuild equality (or at least manifest `input_sha256` plus PDF text/heading checks). Add
   regression tests for every tamper row in the probe table.
3. **Fix validator CLI semantics (M-1) and add `--require-gnn`.** `--gnn` should exit nonzero if
   GNN is missing; reject unknown codes; `--only-existing` must fail if selected codes were
   skipped with zero validation; make `report["ok"]` require requested checks actually ran.
4. **Add independent model-probability validation (H-3).** Parse A–E in-repo (or reuse
   `interop.validate_matrices`), check exact shapes/finiteness/non-negativity/column sums and
   `b_tensor_order`; cross-check section numeric claims (`C = (...)`, explicit probabilities)
   where present, or remove duplicated concrete numbers from prose.

### P1 — close reproducibility and CI gaps

5. **Expand CI (M-4):** run `build_repo --check`, `build_visualizations --check`,
   `build_paper --check`, `analyze_active_inference` determinism check, `score_active_inference
   --all --thresholds`, and `audit_release.py`; use `uv sync --frozen`/`--locked`; pin/install
   pandoc/Tectonic/poppler or make checks fail clearly when absent; record toolchain versions
   in `generated/manifest.json`.
6. **Remove wall-clock leakage (M-5):** make `extract_corpus.py` accept an explicit
   `--extraction-date` (defaulting to the frozen manifest value) and test it with a mocked date.
7. **Sanitize provenance paths (M-6):** write relative model paths and logical GNN identifiers
   in evidence JSON; scrub host paths from docs; add a grep/audit check for absolute home and
   scratch paths.
8. **Harden YAML/placeholder validation (M-2):** duplicate-key-rejecting loader; case-insensitive
   raw-text placeholder scan over `section.yaml` and `model.gnn.md`; `maxLength` in schema.

### P2 — test and documentation hygiene

9. Add automated tests that assert:
   - each model's matrices are finite, non-negative, column-stochastic, and match independent
     parser output (`interop` vs GNN parser);
   - `validate_repo.py --gnn` fails when GNN is absent (strict mode), unknown codes fail, and
     `--only-existing` fails when nothing validates;
   - duplicate YAML keys and lowercase placeholders fail validation;
   - `compute_metrics` fails on truncated/missing/NaN EFE or beliefs/policy, and rejects
     unnormalized/negative beliefs;
   - audit detects stale model/evidence/script/figure/paper/provenance hashes and a swapped
     figure;
   - `build_repo --check` failure on section drift remains covered, and paper/audit also detect
     stale paper outputs;
   - PDF fallback behavior is explicitly tested or removed (no silent 0-page fallback).
10. Update `docs/verification.md:66`, `evidence/README.md:29`, `docs/architecture.md` (`cli.py`
    row), and the CI command description to match actual behavior; either implement or remove
    the "additional subcommands are added by lanes" claim in `cli.py`/architecture.
11. Harden trust boundaries in `evidence.py` (`model_name` sanitization before path joins;
    restrict artifact lookup to the temp render dir; symlink-safe output writes).

---

## What held up (non-issues and strengths)

- **All baseline gates passed** on `731ffb4`: pytest 130 passed/1 skipped, ruff clean, GNN
  strict validation 46/46, Active Inference scoring 46/46, catalog/visualization/paper checks,
  and release audit. No broken relative Markdown links and no documented CLI flag was missing.
- **Parser and evidence consistency are exact for the committed tree.** GNN parser, interop
  parser, and committed `extracted.json` agree to **0.0** across all 46×5 tensors; all matrices
  are finite and normalized; current model and rendered-script SHA-256 values match committed
  provenance; no duplicate model names/ports; 46 sections and 46 models are complete.
- **Determinism claims are real for the committed tree.** All 49 figures reproduce
  byte-for-byte; the full paper (md, tex, html, and PDF) reproduces byte-for-byte across builds
  and matches committed files, with fixed PDF dates via `SOURCE_DATE_EPOCH`; interop is
  deterministic and matches committed output; Active Inference analysis is deterministic
  apart from its timestamp field and matches committed data.
- **Interop parser is stricter than the metric validator.** `interop.validate_matrices`
  checks finiteness, `[0,1]` bounds, column sums, and B orientation; chain validation enforces
  known codes, unique ids/edges/seeds, forward edges, single incoming edges, valid mappings,
  and deterministic seeded RNG streams.
- **No obvious code-execution/secret issues.** No `eval`, `exec`, `pickle`, `yaml.load`,
  `shell=True`, `os.system`, or network fetch in the extractor/scripts; subprocess calls use
  argument lists; YAML goes through `safe_load`; rendered PyMDP scripts execute in clean temp
  dirs, not inside the GNN checkout; temp directories are cleaned up; no secrets or private
  keys were found; no full-suite/pathological performance issue was encountered.
- **Documentation is candid in several places.** `docs/claims_and_limits.md` explicitly warns
  that `--gnn` prints a pass when GNN is missing and that green is not proof; `evidence/README.md`
  correctly documents the `mean_neg_efe`/`neg-efe` convention; baseline/refined counts and
  formulas match the committed JSON; `docs/active_inference_metrics.md` matches the implemented
  formulas; `build_repo.py --check` correctly detects stale generated READMEs after section
  edits; `audit_release.py` does detect missing files, missing headings, wrong model counts,
  wrong dimensions, horizon mismatches, action-histogram sum errors, and bad interop mappings.

### Minor non-issues that held under probe

- Template `templates/model_3x3.gnn.md` passes GNN strict validation and interop parsing
  (`Signature: pending` is explicitly mandated by the authoring docs, not an oversight).
- Schema rejects extra properties in `active_inference`; model-name mismatch, wrong B
  convention declaration, short `TBD` active-inference fields, and non-verbatim excerpts are
  rejected.
- `build_visualizations.py` rejects unknown codes with exit 2 and fails missing-figure checks
  with exit 1; `--check` matches the documented "exists and non-empty" contract.
- Empty/invalid simulation inputs are rejected (`compute_metrics` raises for empty
  actions/observations/beliefs) and EFE row-length errors raise rather than silently pass
  (though they should be handled deterministically as noted in H-2).
- `examples/`/no unexpected tracked caches or secrets; repository link graph is clean.
