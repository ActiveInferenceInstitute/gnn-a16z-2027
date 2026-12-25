# Red-team audit: scholarship, editorial quality, and PDF/HTML UX

**Repository:** `gnn-a16z-2027`
**Branch:** `v3/rt-paper` (isolated worktree)
**Audited commit:** `731ffb4` — *v2: refresh interoperability on refined models, docs, and final README*
**Working tree at audit time:** clean
**Auditor role:** independent scholarship, editorial, and visual/PDF-UX red team (read-only on all artifacts)
**Report date:** 2026-12-24

---

## 0. Scope, artifacts, tools

### 0.1 Artifacts inspected

| Artifact | Size / extent | Notes |
| --- | --- | --- |
| `manuscript/gnn-a16z-2027.pdf` | 136 pp, 612×792 pt (US Letter), 23,011,723 B | `Tagged: no`; `Metadata Stream: no` |
| `manuscript/gnn-a16z-2027.html` | 30,639,390 B, 49 base64 images | 8 TOC links, 65 `h3`, 116,504 px tall |
| `manuscript/gnn-a16z-2027.md` | 327,629 B, 45,193 words | 0 pipe-table rows, 2 fenced blocks |
| `manuscript/gnn-a16z-2027.tex` | 384,379 B, 6,666 lines | `hidelinks` at line 149; no `geometry` |
| `manuscript/{00,01,02,04,05,06}_*.md`, `README.md` | 6 narrative sources | IMRAD |
| `manuscript/references.bib` | 9 entries | all DOI-verified (§4.1) |
| `manuscript/latex_preamble.tex` | 30 lines | includes `linkblue` but never uses it |
| `manuscript/paper.css` | 237 lines | links `#1f4e79`; print media forces ink |
| `src/gnn_a16z_2027/paper.py` | 3,017 lines | text/table/figure/TOC generation |
| `src/gnn_a16z_2027/visualize.py` | figure build | `MODEL_FIGSIZE=(14.0,9.5)`, `DEFAULT_DPI=200` |
| `manuscript/figures/` | 49 PNGs | 2800×1900 / 3200×2700 RGBA |
| `docs/{claims_and_limits,active_inference_metrics,visualization,corpus_audit}.md` | 985 lines | terminology and protocol contracts |

Figures inspected visually: `fig_corpus_map.png`, `fig_active_inference_dashboard.png`, `models/M01.png`, `M08.png` (HTML), `M13.png`, `M27.png`, `M46.png`. PDF pages rasterized: 1, 3, 13, 14, 17, 19–24, 45, 126–127, 136.

### 0.2 Tools and commands used

```sh
pdfinfo / pdffonts / pdfimages -list            # geometry, fonts, raster inventory
pdftotext [-layout|-bbox] / pdftoppm -r 80..100 # text, box coordinates, raster proof
qpdf --json=1                                   # outline/bookmark tree
pandoc -f gfm -t html                           # Markdown→GitHub degradation test
pandoc -t markdown+pipe_tables --columns=200    # table-writer behaviour test
curl api.crossref.org/works/<doi>               # bibliographic verification
curl jmlr.org/papers/v22/20-303.html            # non-DOI verification
browser (headless WebKit)                       # HTML render, computed styles, screenshots
```

All quantitative claims below are reproducible from these commands; the appendix lists the measurement extracts.

### 0.3 Overall verdict

**The paper's epistemic discipline is its strongest asset; its presentation layer and its literature base are its weakest.** The manuscript repeatedly and correctly distinguishes formalisation from empirical warrant (§2.5, §4.4, §4.7, §5), reports a before/after design intervention rather than a hypothesis test, and generates figures from committed run artifacts. That is better practice than most formalisation papers. But the artifact that a reader actually receives is not yet a scholarly paper: it is a 136-page generated report with 1.84-inch side margins, 10-point type, invisible hyperlinks, an eight-entry table of contents, figures whose labels print at 2.3–3.2 pt, tables that overflow the text block and break across pages, a Markdown edition whose tables are destroyed by GitHub, and a nine-item bibliography with no related-work section. The gap between the quality of the *method* and the quality of the *communication* is the audit's main finding.

**Recommendation: major revision before circulation as a preprint.** The v3 target is a ~100-page paper with 11 pt type and 1.15-inch margins, red hyperlinks, a three-level TOC, numbered definitions/equations, a one-step worked example per model, a real related-work section, and vector figures designed at final size. Nothing in this list requires new science.

### 0.4 Top 10 prioritized improvements

| # | Improvement | Why it is first-order | Where |
| --- | --- | --- | --- |
| 1 | Set explicit geometry: `left/right=1.15in`, `top=1.0in`, `bottom=1.1in`, 11 pt, `linestretch=1.08` | Current measure is 4.82 in at 10 pt with 1.84 in side margins — the explicit user requirement is unmet and the type is small for 136 pages | `latex_preamble.tex`; `paper.py:2855–2866` |
| 2 | Make every hyperlink dark red (`#B00020`), PDF and HTML, including print CSS | PDF uses `hidelinks` (invisible); HTML uses blue and sets links to ink in `@media print` | `gnn-a16z-2027.tex:149`; `paper.css:78,216` |
| 3 | Redesign the 46 model figures at final size (6.2×4.0 in, ≥7 pt, vector PDF/SVG) | Today every label prints at 2.3–3.6 pt; the diagnostics block is sub-pixel at web size too | `visualize.py:33–59, 966–1160` |
| 4 | Rebuild navigation: `--top-level-division=section`, `toc-depth=3`, bookmarks open, plus a printed Model Index table | 136 pages are served by 8 TOC entries and 8 PDF bookmarks with zero children | `paper.py:2864–2866, 2889–2891` |
| 5 | Add a Related Work section and triple the bibliography (verified entries in §4.5) | Nine references, one four-citation cluster, and no positioning against POMDP planning, model documentation, or reproducibility literatures | `01_introduction.md`, new `02_related_work.md` |
| 6 | Number formalisms and add a worked one-step EFE example to every model | Equations are monospace code blocks with no numbers; no model shows its arithmetic, so readers cannot check a policy choice | `02_methods.md:56–76`; per-model blocks |
| 7 | Replace the table pipeline with per-format tables (pipe / `tabularx` / HTML) | `.md` tables render as `<pre>` on GitHub; PDF tables overflow (p. 10 reaches x=615 of 612 pt) and split (Table 1's Total row alone on p. 14) | `paper.py:1201–1225`; md:651, 721, 4943 |
| 8 | Calibrate language: drop "evidence-grounded", "quality gates", "PASS/FAIL"; label design intent | 53 "PASS"/39 "FAIL" strings and 5 "evidence-grounded" claims imply evaluation the evidence cannot support | per-model blocks; abstract; §3 |
| 9 | Remove the 27 figure-only pages (20% of the PDF) | 27 pages carry a figure and caption in the top third and nothing else | float policy; figure height |
| 10 | Complete the scholarly apparatus: authors/ORCID/contact, COI, funding, contributions, non-endorsement, version DOI, accessibility statement, XMP/Scholar metadata | The PDF is untagged, has no XMP, and the "author" is an institution with no contact | front matter; `paper.py` metadata |

---

## 1. Findings

Severity: **S1** = blocks credible circulation or violates an explicit requirement; **S2** = major; **S3** = moderate; **S4** = polish. Sorted by severity, then area.

| ID | Sev | Area | Location | Finding | Evidence | Concrete fix |
| --- | --- | --- | --- | --- | --- | --- |
| F01 | S1 | Layout | PDF all pages | Side margins are 1.84 in each, text width 4.82 in, body 10 pt, leading ≈12.0 pt | `pdftotext -bbox`: x∈[132.6, 479.4] pt on p. 15; 346.8 pt measure; LMRoman10 | Geometry block in §5.2; 11 pt; 1.15 in sides |
| F02 | S1 | Links | `tex:149`, `paper.css:78,216` | PDF links have no colour (`hidelinks`); HTML links are blue; print CSS turns links to body ink | `.tex` line 149 `hidelinks,`; computed `rgb(31,78,121)`; `@media print { a { color: var(--ink) } }` | §5.3 `\AtBeginDocument{\hypersetup{colorlinks…}}` + CSS `--link:#B00020` |
| F03 | S1 | Figures | 46 model figures | Printed type is 2.3–3.6 pt; panels unreadable at 100% | 14 in figsize → 4.82 in print (×0.344); 6.6 pt diagnostics → 2.3 pt | §6.5 redesign at 6.2 in, ≥7 pt, vector |
| F04 | S1 | Scholarship | whole paper | No related-work section; 9 references; one bracket holds 4 foundational works | headings list; `02_methods.md:15`; §4.1 | §3.2 five-cluster related work; §4.5 BibTeX |
| F05 | S1 | Cross-format | `md:651, 4943` | `.md` tables are pandoc simple/grid tables; GitHub renders them as code/paragraphs | `pandoc -f gfm` → `<pre><code>` for Table 1, `<hr>` soup for Table 5 | Emit pipe tables as raw text per table spec |
| F06 | S1 | Tables | PDF pp. 10, 13–16, 127 | Tables overflow the text block and are clipped; Table 1 splits with the Total row alone; Table 3 splits mid-row | p10 word `scripts/analyze_active_inference.py)` xMax=615.0; p13 header xMax=539.9; renders of pp. 13–14, 15–16, 127 | `tabularx` + `\small` + explicit widths; `\FloatBarrier` |
| F07 | S2 | Navigation | PDF p. 1; HTML `nav#TOC` | TOC and bookmarks contain 8 entries for 136 pages; no model, methods, or discussion subsections | `qpdf --json`: 8 outlines, 0 kids; HTML 8 links vs 65 `h3` | `--top-level-division=section`, `toc-depth=3`; Model Index table |
| F08 | S2 | Layout | 27 PDF pages | 27 pages (20%) carry no body text at all: a figure plus caption, whose text layer begins at y≈467 pt | Per-page text scan: exactly 27 pages start with "Figure"; caption block y=467–660, folio at 694 | Size figures to ~3.2 in tall; `[!htb]` + `\FloatBarrier` |
| F09 | S2 | Formalisms | `02_methods.md:56–76` | Equations are 4-space-indented code blocks; no numbering; no definitions/protocols | generated md shows monospace blocks; PDF renders `Σ_s` in typewriter | §5.4 equation registry + `amsthm` |
| F10 | S2 | Method | `02_methods.md:43–50` | Gates measure action *breadth*, not belief *contingency*; one seed; thresholds post hoc | gate list; `gamma=16`; "distinct actions ≥2" | Add belief–action mutual information + observation-shuffle placebo, 10 seeds |
| F11 | S2 | Claims | abstract; §3; 46 subsections | "evidence-grounded", "quality gates", "PASS/FAIL", and a policy-mass claim absent from evidence | 5× "evidence-grounded"; 53 "PASS", 39 "FAIL"; `section.yaml:113` "quarter to a third" | §3.3 wording table; label design intent |
| F12 | S2 | Citations | `md:5421+`; `references.bib` | In-text author–date but numbered reference list; 9 entries only | refs list `1.`–`9.`; text "(Smékal and Friedman 2023)" | Pick one style; §4.3 |
| F13 | S2 | Figures | all model figures | Captions cite panels (A)–(F) that are not labelled in the images; labels truncated/overlap; legends occlude data; in-figure title duplicates caption | M13 "o0: Clean…"; M46 x-labels collide; M27 legend over data | §6.4 panel-letter + label rules |
| F14 | S2 | Figures | md figure captions 4–49 | Model figures are never called out in prose | only "Figure 1/2/3" occur in text | "Figure 12 shows…" per subsection |
| F15 | S2 | Metadata | HTML head; PDF info | Keywords 7 in text vs 5 in metadata; no XMP; no Highwire `citation_*`; PDF untagged | `pdfinfo`: Metadata Stream no, Tagged no; HTML head | §5.6 metadata block |
| F16 | S2 | Accessibility | HTML `<img alt>` | `alt` equals the full 90–110-word caption; screen readers hear it twice | 49 alts = caption text | Short alt + full `figcaption` |
| F17 | S2 | Performance | PDF 23.0 MB; HTML 30.6 MB | 587–670 ppi PNGs; base64 adds 33%; no width/height, no lazy loading | `pdfimages -list`; HTML `img` attrs | 300 ppi or vector; relative `srcset` build |
| F18 | S2 | Apparatus | front matter; end matter | No named authors/ORCID/contact, COI, funding, contributions, non-endorsement, paper DOI, accessibility note | front matter is title/org/date only | §9 checklist |
| F33 | S2 | Consistency | abstract vs Figure 3 | The same statistic, "response rate", is given two incompatible ranges: 0.026–0.208 (edge level, abstract) and 0.071–0.134 (chain means, figure subtitle) | `interop_results.json` summary: `min/max_edge_response_rate`; `visualize.py:1650–1656` computes min/max of chain means | Name the two quantities differently and report both with n; put edge-level range in the figure note |
| F19 | S3 | Notation | `02_methods.md:33` vs `:76` | Interop policy has no temperature; standalone uses `gamma=16` | `π(u) ∝ exp(U+I+log E)` vs `exp(gamma·neg-EFE)` | State `gamma=1` for coupling or unify |
| F20 | S3 | Notation | §2.2, §2.6 | `G[π]` declared as expected free energy but results report neg-EFE; `C` is "log-preference" yet discussed as preference | variable list vs `mean_neg_efe`; §2.6 | Symbol/sign table (Table 0) |
| F21 | S3 | Model text | 46 subsections | Action counts reported twice per model (`Active inference evidence` and `Standalone evidence`) | M01 blocks | Merge into one evidence block |
| F22 | S3 | Prose | §3.2 | Machine-generated artefacts: "0 global error(s) reported", raw UTC timestamp, "The evidence records 12 variables per model; 11 connections per model" | p. 15 text | Rewrite as a pipeline table + 2 paragraphs |
| F23 | S3 | Abstract | `00_abstract.md:3–9` | "raised … from 7 to 46" reads as achievement; "response rate" undefined; no positioning sentence | abstract Results | §3.6 rewrite |
| F24 | S3 | Provenance | p. 15 | Evidence `generated_at 2026-12-25T01:02:36Z` post-dates the manuscript date `2026-12-24` (UTC vs local) | p. 15 | State timezone; or derive date from evidence |
| F25 | S3 | Typesetting | pp. 8, 29, 36, 41, 64 | Long identifiers overflow the right margin (`design_verification_stage` xMax 511.5; `experiment_allocation_decision` 529.4) | `pdftotext -bbox` | `\seqsplit`/breakable `\texttt` |
| F26 | S3 | Tables | pp. 13–16, 127 | No list of tables/figures; table captions are indistinguishable from body text | renders | `\captionsetup[table]{font=small,labelfont=bf}`; optional lists |
| F27 | S3 | Balance | §3.4–3.49 | 29,336 words of model subsections (median 631) dominate a 45,193-word paper | word counts | Move full cards to appendix/site; 250 words in-paper |
| F28 | S3 | Numbering | throughout | Sections, tables, figures are literal strings ("3.4", "Figure 12"), not counters/labels | `secnumdepth=0`; manual captions | Single numbering registry (§5.4) |
| F29 | S4 | Extraction | PDF | Hyphenation and ligatures break copy/paste and search ("General-ized", "oﬀicial") | pdftotext output | `\hyphenation{}` for key terms; HTML as canonical |
| F30 | S4 | Furniture | all pages | No running head; centred page number only; TOC on the title page | renders | `fancyhdr`; separate title page |
| F31 | S4 | Provenance | `references.bib:7,17` | Part 1 URL on `a16z.news`, Part 2 on `a16z.com/newsletter` | bib entries | Add retrieval note + archived URL; explain domain |
| F32 | S4 | Figures | figure footers | Source paths and versions rendered at ~2 pt inside figures | M01 footer | Move to caption |

---

## 2. What already works and should be preserved

These are not politeness; they are the parts a v3 must not regress.

1. **The epistemic ladder is stated in the paper, not only in the repo.** §2.5 says the thresholds are post hoc; §4.4 says a valid rollout is not a finding; §4.7 lists eight bounded limitations; §5 closes on "formal consistency, mechanistic demonstration, and empirical support".
2. **A frozen baseline with a real before/after.** The v1→v2 comparison (Table 3) is honest about the trade: EU 1.097→0.662, preference gain 1.128→0.841, belief-entropy reduction +0.170→−0.023. Reporting the losses is the paper's most credible move.
3. **Artifact-grounded figures.** Every figure is regenerated from `evidence/` with recorded provenance and a fixed seed; captions repeat the non-empirical caveat.
4. **Structured sections as a schema-validated contract.** Metadata, source excerpts, ports, and the `active_inference` reading are machine-checked; the frozen plan prevents renaming.
5. **A single deterministic build** with a `--check` gate that fails on missing inputs, unresolved placeholders, or missing figure references.
6. **The "what it does not show" prose.** §4.1–4.5 could be reused nearly verbatim in v3.
7. **Colour palette intent.** `docs/visualization.md:94` states an Okabe–Ito-derived palette; the palette is defensible, the sizing is not.

---

## 3. Scholarship and argumentation

### 3.1 The argument as it stands

The IMRAD skeleton is sound: five research questions (RQ1–RQ5), seven contributions, a methods section that defines the pipeline, results that separate inventory/validation/refinement/interoperability, and a discussion organised as "what X buys and does not buy". The gap statement is concrete ("public debate about such forecasts is conducted in prose") and the contribution is falsifiable in principle (can one notation carry all 46?).

Three argumentative weaknesses matter more than wording:

**(a) RQ1 is answered for a template, not for a notation.** All 46 models are the *same* 3×3×3 POMDP with twelve variables and eleven connections. That demonstrates that one template instantiates 46 domains; it does not demonstrate that GNN is more portable than, say, POMDPX, SBML, or a probabilistic-programming DSL, each of which could carry the same twelve-variable block. The paper half-admits this ("deliberately narrow family", §2.2), but the contribution list still says "notation portability". v3 should either (i) rename the claim to *template portability under a fixed section inventory*, or (ii) add a comparison: encode 3–5 models in a second format (POMDPX or a 40-line NumPy/Gen specification) and report what GNN's sections and ontology add. Option (ii) is the single highest-value scientific addition available.

**(b) The quality gates do not measure what the prose says they measure.** The claim is that v2 makes "action appropriateness depend on the hidden state or belief". The diagnostics reported are *marginal*: distinct actions, maximum action share, action entropy, preference gain, and entropies of the policy and belief. A softmax policy with `gamma=16` over three actions will produce ≥2 actions over 12 steps whenever two neg-EFE values are within ~0.2 nats, regardless of whether the choice is belief-contingent. The paper needs a *conditional* statistic. Concrete proposals, all computable from existing evidence:

- **Belief–action mutual information** `I(U; q_t)` over the rollout, normalised by `log 3`.
- **Conditional entropy** `H(U | q_t)` vs `H(U)` — the gap is the contingency signal.
- **Observation-shuffle placebo:** rerun with the observation stream permuted (beliefs decoupled from observations) and require the real run's contingency statistic to exceed the placebo distribution.
- **Seed sweep:** 10 seeds with 95% intervals on every headline number (currently seed 0 only, §4.7 acknowledges it).

Add these as *stretch* diagnostics in v3; they cost one analysis function and no new models.

**(c) The related-work gap is structural, not cosmetic.** There is no place in the paper where a reader learns how this work differs from (i) POMDP planning and solving, (ii) active-inference tutorials and libraries, (iii) model documentation standards, (iv) reproducibility/reporting standards, (v) computational-model theory-building. Without that, the paper's novelty claim ("first corpus of its kind") is implicit and undefended.

### 3.2 Proposed related-work architecture (five clusters, ~1,500 words)

Place as **§2 Related work and positioning**, before Methods. Each cluster ends with one sentence of *difference*, not summary.

| Cluster | What to cover | Why it is needed | Verified anchors (§4.5) |
| --- | --- | --- | --- |
| 2.1 POMDP formalism and planning | POMDP definition, belief-state planning, exact/approximate solvers; the fact that a 3×3×3 POMDP is a toy by construction | The paper uses POMDP vocabulary without ever citing the POMDP literature | `kaelbling1998` |
| 2.2 Active inference for discrete state spaces | Generative model, VFE, EFE, epistemic value, process theory, tutorials, libraries, critiques | Four works are currently bolted onto one sentence; epistemic value is used but never cited; FEP critiques are absent | `friston2015epistemic`, `friston2016learning`, `friston2017process`, `parr2019generalised`, `sajid2021demystified`, `millidge2020deep`, `bruineberg2022markov`, `andrews2021math` |
| 2.3 Model specification languages | Exchange formats and executable specification: SBML, probabilistic programming (Gen, Stan); contrast with a prose-plus-tables notation | This is where the novelty claim actually lives; without it "one notation" is unfalsifiable | `hucka2003sbml`, `cusumano2019gen`, `carpenter2017stan` |
| 2.4 Model documentation and reporting | Model cards, datasheets, FAIR, reproducibility checklists | The paper calls its sections "model cards" without citing the model-card literature | `mitchell2019modelcards`, `gebru2021datasheets`, `wilkinson2016fair`, `pineau2021reproducibility`, `peng2011reproducible`, `munafo2017manifesto` |
| 2.5 Theory building, thresholds, and researcher degrees of freedom | Theory before test; computational modelling as theory construction; preregistration; multiverse/specification curves; Goodhart dynamics | The paper's own post-hoc thresholds and "gates" are exactly this literature's subject | `guest2021computational`, `vanrooij2021theory`, `oberauer2019theorycrisis`, `nosek2018prereg`, `simmons2011falsepositive`, `steegen2016multiverse`, `simonsohn2020speccurve`, `strathern1997improving` |

A sixth, optional cluster (2.6) on **visual communication** supports §2.7 and the figure redesign: `cleveland1984graphical`, `franconeri2021visual`, `wong2011colorblind`.

### 3.3 Claim calibration: risky sentences and proposed wording

| Current wording (location) | Problem | Proposed wording |
| --- | --- | --- |
| "Evidence-grounded visualization" (`01_introduction.md:25`; abstract) | "Evidence" implies evidence about the world; the artifact is a run log | "Run-grounded visualization: figures are rendered from recorded matrices and seeded rollouts" |
| "quality gates" / "gates PASS (4/4 criteria)" (46 subsections) | "Quality" and PASS/FAIL imply evaluation against a standard | "design checks" / "design checks met: 4/4 (breadth, concentration, preference gain, EFE consistency)" |
| "raised the models passing all four quality gates from 7 to 46" (`abstract`) | Reads as an achievement; the targets were chosen after seeing v1 | "the refinement was designed against four post-hoc checks and all 46 models now meet them by construction; this is a design target, not an outcome measure" |
| "mean chosen state information gain from 0.218 to 0.293" (`abstract`) | Improvement framing; the paper elsewhere says IG magnitude is scale-dependent | "mean chosen information gain rose from 0.218 to 0.293 nats; the increase is not by itself a quality gain" |
| "the policy should switch as the belief changes" (M01; 46×) | Design intent phrased as expected behaviour | "Design intent (not an observed result): the policy is authored to switch as the belief changes" |
| "commit-volume keeps roughly a quarter to a third of the policy mass" (`ideas/M01_*/section.yaml:113`) | A quantitative claim not reported by the evidence | Delete, or add per-action policy mass to `evidence/active_inference/Mxx.json` and cite it |
| "Public debate about such forecasts is conducted in prose." (`00_abstract.md:3`) | Unsupported universal | "Public debate about such forecasts is typically conducted in prose" or cite one example |
| "response rate" (abstract, §3.3, §4.3) | Collides with survey response rate; undefined in abstract | "behavioural response rate (fraction of steps where the coupled node's chosen action differs from its autonomous baseline)" |
| "46 passed strict GNN validation" (abstract) | Self-referential without saying what validation covers | "all 46 files passed the live GNN strict validator (syntax, required sections, declared conventions)" |

### 3.4 Terminology drift

| Term | Current uses | Problem | Recommendation |
| --- | --- | --- | --- |
| validation | GNN strict check; schema check; empirical validation | Same word for syntax and for warrant | "syntactic/strict validation" vs "empirical validation"; define both in a glossary |
| verification | repo docs; occasional prose | Overlaps validation | Reserve for "does the implementation match the specification" |
| protocol | standalone, refinement, diagnostics, visualization, interoperability (23×) | Five different objects share one word | Number them: Protocol 1–3; call the rest "procedure" or "diagnostics" |
| gate | 4 thresholds + "gate sets" in tables | Implies admission/quality | "design check" (and keep "gate" only if defined formally) |
| example | absent | No worked example exists | Introduce "Worked example (one step)" per model |
| calibration | §4.8, limitations | Correctly reserved for future empirical work | Keep; define as "estimating A–E from data" |
| benchmark | unused | — | Use for the cross-format comparison proposed in §3.1(a) |
| illustrative prior | 8× narrative | Correct and consistent | Keep — this is the paper's best term |

### 3.5 Abstract audit

Line-by-line issues in `00_abstract.md`:

- **Context (line 3).** Strong; add one positioning clause so a reader knows what literature the paper speaks to ("…in prose; formalisation has been proposed for forecasting but not for the decision structure of individual arguments").
- **Methods (line 5).** Complete but dense; "cross-checked against official `gnn render`" mixes code and prose in the abstract. Move tool names out; say "validated with the reference implementation and executed from its generated code".
- **Results (line 7, interpolated).** Contains eight numbers in one paragraph; the reader cannot tell which are the headline. Recommend three sentences: (i) pipeline outcome 46/46; (ii) refinement outcome with the trade; (iii) interoperability coverage. Drop mean IG from the abstract (scale-dependent).
- **Limitations (line 9).** Excellent. Keep nearly verbatim.
- **Keywords (line 11).** Seven keywords; metadata carries five (`paper.py:60–66`). Add "model cards" and "interoperability" to the metadata, or trim the abstract to five.
- **Missing from abstract:** the design is single-coder and non-peer-reviewed; the 3×3×3 template limits generality. One clause each.

### 3.6 Introduction: contribution vs novelty

The seven contributions (lines 19–27) are a *deliverables* list, not a *novelty* list. Items 1, 2, 6, and 7 are engineering; 3–5 are scientific. Recommend restructuring to four claims with explicit "new relative to X":

1. **Corpus** (new: a frozen, provenance-checked census of 46 arguments, to our knowledge the first).
2. **Formalisation** (new: one section inventory instantiated 46 times; comparable only to model-exchange formats, which we discuss in §2.3).
3. **Design intervention** (new: a documented post-hoc redesign of illustrative priors within a frozen interface, with losses reported).
4. **Audit trail** (new: every reported number regenerable from committed artifacts by one command).

Then a one-sentence novelty boundary: "We do not claim that GNN is necessary for this task, nor that the resulting models are empirically adequate."

---

## 4. Citation hygiene

### 4.1 Verification of the nine existing references

All nine were checked against Crossref or DataCite/publisher metadata. **All are real and correctly attributed.** Minor corrections noted.

| Key | Verified metadata | Status / note |
| --- | --- | --- |
| `a16z2027part1` | Andreessen Horowitz, *Big Ideas 2027: Part 1*, 2026-12-16, `a16z.news/p/big-ideas-2027-part-1` | Exists in frozen corpus; URL host differs from Part 2 |
| `a16z2027part2` | Andreessen Horowitz, *Big Ideas 2027: Part 2*, 2026-12-16, `a16z.com/newsletter/big-ideas-2027-part-2/` | Same; explain the two hosts in a note |
| `gnn2023` | Smékal & Friedman, "Generalized Notation Notation for Active Inference Models", *Active Inference Journal*, 2023-04-05, v1, DOI 10.5281/zenodo.7803328 | Use `@article` with `journal`; the record type is JournalArticle |
| `gnn_software` | Friedman, *Generalized_Notation_Notation (GNN)*, software, Zenodo, DOI 10.5281/zenodo.25306355 | Use `@software`; add `version={2026.12.16}`; DOI resolves to Zenodo, not GitHub |
| `friston2010` | *Nat Rev Neurosci* 11(2):127–138, DOI 10.1038/nrn2787 | Correct; see attribution issue §4.2 |
| `dacosta2020` | *J Math Psychol* 99:102447, DOI 10.1016/j.jmp.2020.102447 | Correct |
| `smith2022` | *J Math Psychol* 107:102632, DOI 10.1016/j.jmp.2021.102632 | Correct |
| `parr2022` | MIT Press book, DOI 10.7551/mitpress/12441.001.0001 | Correct (Crossref: book, 2022) |
| `heins2022` | *JOSS* 7(73):4098, DOI 10.21105/joss.04098 | Correct |

**Consequence:** the bibliography is not *wrong*; it is *thin*. That is a fixable editorial problem, not a misconduct problem.

### 4.2 Attribution problems in the text

1. **`02_methods.md:15`** attaches `[@friston2010; @dacosta2020; @smith2022; @parr2022]` to "The generative model, belief update, policy posterior, and action-selection equations follow the standard discrete categorical Active Inference formulation". Friston (2010) is a general FEP review and does not contain the discrete-state equations; it should support the framing sentence earlier in the paragraph, not the equations. Split the citation: framing → Friston 2010; equations → Da Costa 2020 + Smith 2022 + Parr et al. 2022; epistemic value → Friston et al. 2015.
2. **Epistemic value is used without a citation.** "Expected state information gain" appears throughout §2.6 and every model; the canonical source is Friston et al. (2015). Add it where IG is defined, and (optionally) Friston et al. (2017) for process theory.
3. **`[@gnn2023]` for "Triple Play".** Supported: the term is defined in the GNN project's `docs/gnn/gnn_paper.md` and `docs/gnn/about_gnn.md` (verified in the local `GNN_HOME` checkout). Consider citing both the paper and the docs, and naming the three legs explicitly ("text, graph, code").
4. **PyMDP sign convention.** The claim that PyMDP's `expected_free_energy` field stores neg-EFE (§2.6) is a version-specific implementation claim and currently has no citation or code anchor. Add the pinned `pymdp==1.0.5` source reference and the EFE-recomputation check as its evidence (you already compute max |error| = 0.00).
5. **Model cards without the model-card literature.** The paper calls `section.yaml` "a machine-readable model card" in the abstract and §2.4 but never cites Mitchell et al. (2019) or Gebru et al. (2021). This is the most visible missing citation for an ML-literate reader.
6. **Preregistration and thresholds without the methods literature.** §2.5 says "not a pre-registered hypothesis test" and §4.7 says thresholds were chosen post hoc. Both are claims *about* the methodological literature and should cite it (`nosek2018prereg`, `simmons2011falsepositive`, `steegen2016multiverse`, `simonsohn2020speccurve`; `strathern1997improving` for the Goodhart dynamic).

### 4.3 Style inconsistency

In-text citations are author–date ("(Andreessen Horowitz 2026a, 2026b)", "(Smékal and Friedman 2023)"), while the reference list is **numbered** (`md:5423` onwards, `1.`–`9.`). The PDF shows "1. Andreessen Horowitz…" with author–date in text. Choose one:

- **Preferred for a methods preprint:** author–date, alphabetical, *unnumbered*, hanging indent (`\setlength{\parindent}{-1em}` in a `description`-style list, or a CSL author–date style such as APA/Chicago author–date).
- **Alternative:** numeric citations throughout, using a numeric CSL (IEEE/Vancouver) so in-text `[3]` matches `3.` in the list.

Also fix the a/b fragility: the `2026a/2026b` suffixes are assigned by first-citation order; if citation order changes, the letters swap. Give the two posts stable `citation-label`s or cite them with distinct dates/notes.

### 4.4 Missing canonical citations (priority order)

1. `mitchell2019modelcards`, `gebru2021datasheets` — the paper's "model card" claim.
2. `friston2015epistemic` — epistemic value; used everywhere, cited nowhere.
3. `kaelbling1998` — POMDP formalism.
4. `friston2017process`, `friston2016learning`, `parr2019generalised`, `sajid2021demystified` — discrete active inference beyond the four current works.
5. `nosek2018prereg`, `simmons2011falsepositive`, `steegen2016multiverse`, `simonsohn2020speccurve` — post-hoc thresholds and researcher degrees of freedom.
6. `wilkinson2016fair`, `pineau2021reproducibility`, `munafo2017manifesto`, `peng2011reproducible` — FAIR and reproducibility.
7. `hucka2003sbml`, `cusumano2019gen`, `carpenter2017stan` — notation/DSL positioning.
8. `guest2021computational`, `vanrooij2021theory`, `oberauer2019theorycrisis` — what formal models are for.
9. `bruineberg2022markov`, `andrews2021math` — calibrated scepticism about FEP.
10. `cleveland1984graphical`, `franconeri2021visual`, `wong2011colorblind` — figure design and colour accessibility.
11. `strathern1997improving` — Goodhart dynamics for "gates".

### 4.5 Verified BibTeX for suggested additions

Every DOI below was resolved through `api.crossref.org` during this audit; volume/issue/pages/year are taken from that metadata unless noted. Where Crossref has no page range (article-number journals), none is invented.

```bibtex
@article{kaelbling1998,
  author  = {Kaelbling, Leslie Pack and Littman, Michael L. and Cassandra, Anthony R.},
  title   = {Planning and acting in partially observable stochastic domains},
  journal = {Artificial Intelligence},
  volume  = {101},
  pages   = {99--134},
  year    = {1998},
  doi     = {10.1016/S0004-3702(98)00023-X}
}

@article{friston2015epistemic,
  author  = {Friston, Karl and Rigoli, Francesco and Ognibene, Dimitri and Mathys, Christoph and Fitzgerald, Thomas and Pezzulo, Giovanni},
  title   = {Active inference and epistemic value},
  journal = {Cognitive Neuroscience},
  volume  = {6},
  pages   = {187--214},
  year    = {2015},
  doi     = {10.1080/17588928.2015.1020053}
}

@article{friston2017process,
  author  = {Friston, Karl and FitzGerald, Thomas and Rigoli, Francesco and Schwartenbeck, Philipp and Pezzulo, Giovanni},
  title   = {Active Inference: A Process Theory},
  journal = {Neural Computation},
  volume  = {29},
  number  = {1},
  pages   = {1--49},
  year    = {2017},
  doi     = {10.1162/NECO_a_00912}
}

@article{friston2016learning,
  author  = {Friston, Karl and FitzGerald, Thomas and Rigoli, Francesco and Schwartenbeck, Philipp and O'Doherty, John and Pezzulo, Giovanni},
  title   = {Active inference and learning},
  journal = {Neuroscience \& Biobehavioral Reviews},
  volume  = {68},
  pages   = {862--879},
  year    = {2016},
  doi     = {10.1016/j.neubiorev.2016.06.022}
}

@article{parr2019generalised,
  author  = {Parr, Thomas and Friston, Karl J.},
  title   = {Generalised free energy and active inference},
  journal = {Biological Cybernetics},
  volume  = {113},
  number  = {5--6},
  pages   = {495--513},
  year    = {2019},
  doi     = {10.1007/s00422-019-00805-w}
}

@article{sajid2021demystified,
  author  = {Sajid, Noor and Ball, Philip J. and Parr, Thomas and Friston, Karl J.},
  title   = {Active Inference: Demystified and Compared},
  journal = {Neural Computation},
  volume  = {33},
  number  = {3},
  pages   = {674--712},
  year    = {2021},
  doi     = {10.1162/neco_a_01357}
}

@article{millidge2020deep,
  author  = {Millidge, Beren},
  title   = {Deep active inference as variational policy gradients},
  journal = {Journal of Mathematical Psychology},
  volume  = {96},
  pages   = {102348},
  year    = {2020},
  doi     = {10.1016/j.jmp.2020.102348}
}

@inproceedings{mitchell2019modelcards,
  author    = {Mitchell, Margaret and Wu, Simone and Zaldivar, Andrew and Barnes, Parker and Vasserman, Lucy and Hutchinson, Ben and Spitzer, Elena and Raji, Inioluwa Deborah and Gebru, Timnit},
  title     = {Model Cards for Model Reporting},
  booktitle = {Proceedings of the Conference on Fairness, Accountability, and Transparency},
  pages     = {220--229},
  year      = {2019},
  doi       = {10.1145/3287560.3287596}
}

@article{gebru2021datasheets,
  author  = {Gebru, Timnit and Morgenstern, Jamie and Vecchione, Briana and Vaughan, Jennifer Wortman and Wallach, Hanna and Crawford, Kate},
  title   = {Datasheets for Datasets},
  journal = {Communications of the ACM},
  volume  = {64},
  number  = {12},
  pages   = {86--92},
  year    = {2021},
  doi     = {10.1145/3458723}
}

@article{wilkinson2016fair,
  author  = {Wilkinson, Mark D. and Dumontier, Michel and Aalbersberg, IJsbrand Jan and others},
  title   = {The FAIR Guiding Principles for scientific data management and stewardship},
  journal = {Scientific Data},
  volume  = {3},
  pages   = {160018},
  year    = {2016},
  doi     = {10.1038/sdata.2016.18}
}

@article{nosek2018prereg,
  author  = {Nosek, Brian A. and Ebersole, Charles R. and DeHaven, Alexander C. and Mellor, David T.},
  title   = {The preregistration revolution},
  journal = {Proceedings of the National Academy of Sciences},
  volume  = {115},
  number  = {11},
  pages   = {2600--2606},
  year    = {2018},
  doi     = {10.1073/pnas.1708274114}
}

@article{simmons2011falsepositive,
  author  = {Simmons, Joseph P. and Nelson, Leif D. and Simonsohn, Uri},
  title   = {False-Positive Psychology: Undisclosed Flexibility in Data Collection and Analysis Allows Presenting Anything as Significant},
  journal = {Psychological Science},
  volume  = {22},
  number  = {11},
  pages   = {1359--1366},
  year    = {2011},
  doi     = {10.1177/0956797611417632}
}

@article{steegen2016multiverse,
  author  = {Steegen, Sara and Tuerlinckx, Francis and Gelman, Andrew and Vanpaemel, Wolf},
  title   = {Increasing Transparency Through a Multiverse Analysis},
  journal = {Perspectives on Psychological Science},
  volume  = {11},
  number  = {5},
  pages   = {702--712},
  year    = {2016},
  doi     = {10.1177/1745691616658637}
}

@article{simonsohn2020speccurve,
  author  = {Simonsohn, Uri and Simmons, Joseph P. and Nelson, Leif D.},
  title   = {Specification curve analysis},
  journal = {Nature Human Behaviour},
  volume  = {4},
  number  = {11},
  pages   = {1208--1214},
  year    = {2020},
  doi     = {10.1038/s41562-020-0912-z}
}

@article{munafo2017manifesto,
  author  = {Munaf{\`o}, Marcus R. and Nosek, Brian A. and Bishop, Dorothy V. M. and Button, Katherine S. and Chambers, Christopher D. and Percie du Sert, Nathalie and Simonsohn, Uri and Wagenmakers, Eric-Jan and Ware, Jennifer J. and Ioannidis, John P. A.},
  title   = {A manifesto for reproducible science},
  journal = {Nature Human Behaviour},
  volume  = {1},
  pages   = {0021},
  year    = {2017},
  doi     = {10.1038/s41562-016-0021}
}

@article{peng2011reproducible,
  author  = {Peng, Roger D.},
  title   = {Reproducible Research in Computational Science},
  journal = {Science},
  volume  = {334},
  pages   = {1226--1227},
  year    = {2011},
  doi     = {10.1126/science.1213847}
}

@article{guest2021computational,
  author  = {Guest, Olivia and Martin, Andrea E.},
  title   = {How Computational Modeling Can Force Theory Building in Psychological Science},
  journal = {Perspectives on Psychological Science},
  volume  = {16},
  number  = {4},
  pages   = {789--802},
  year    = {2021},
  doi     = {10.1177/1745691620970585}
}

@article{vanrooij2021theory,
  author  = {van Rooij, Iris and Baggio, Giosu{\`e}},
  title   = {Theory Before the Test: How to Build High-Verisimilitude Explanatory Theories in Psychological Science},
  journal = {Perspectives on Psychological Science},
  volume  = {16},
  number  = {4},
  pages   = {682--697},
  year    = {2021},
  doi     = {10.1177/1745691620970604}
}

@article{oberauer2019theorycrisis,
  author  = {Oberauer, Klaus and Lewandowsky, Stephan},
  title   = {Addressing the theory crisis in psychology},
  journal = {Psychonomic Bulletin \& Review},
  volume  = {26},
  number  = {5},
  pages   = {1596--1618},
  year    = {2019},
  doi     = {10.3758/s13423-019-01645-2}
}

@article{bruineberg2022markov,
  author  = {Bruineberg, Jelle and Do{\l}{\k{e}}ga, Krzysztof and Dewhurst, Joe and Baltieri, Manuel},
  title   = {The Emperor's New Markov Blankets},
  journal = {Behavioral and Brain Sciences},
  volume  = {45},
  year    = {2022},
  doi     = {10.1017/S0140525X21002351},
  note    = {Online 2021; no page range in Crossref}
}

@article{andrews2021math,
  author  = {Andrews, Mel},
  title   = {The math is not the territory: navigating the free energy principle},
  journal = {Biology \& Philosophy},
  volume  = {36},
  number  = {3},
  year    = {2021},
  doi     = {10.1007/s10539-021-09807-0},
  note    = {Article number on publisher page; no page range in Crossref}
}

@article{strathern1997improving,
  author  = {Strathern, Marilyn},
  title   = {`Improving ratings': audit in the British University system},
  journal = {European Review},
  volume  = {5},
  number  = {3},
  pages   = {305--321},
  year    = {1997},
  doi     = {10.1002/(SICI)1234-981X(199707)5:3<305::AID-EURO184>3.0.CO;2-4}
}

@article{hucka2003sbml,
  author  = {Hucka, Michael and Finney, Andrew and Sauro, Herbert M. and others},
  title   = {The systems biology markup language (SBML): a medium for representation and exchange of biochemical network models},
  journal = {Bioinformatics},
  volume  = {19},
  number  = {4},
  pages   = {524--531},
  year    = {2003},
  doi     = {10.1093/bioinformatics/btg015}
}

@inproceedings{cusumano2019gen,
  author    = {Cusumano-Towner, Marco F. and Saad, Feras A. and Lew, Alexander K. and Mansinghka, Vikash K.},
  title     = {Gen: a general-purpose probabilistic programming system with programmable inference},
  booktitle = {Proceedings of the 40th ACM SIGPLAN Conference on Programming Language Design and Implementation},
  pages     = {221--236},
  year      = {2019},
  doi       = {10.1145/3314221.3314642}
}

@article{carpenter2017stan,
  author  = {Carpenter, Bob and Gelman, Andrew and Hoffman, Matthew D. and Lee, Daniel and Goodrich, Ben and Betancourt, Michael and Brubaker, Marcus and Guo, Jiqiang and Li, Peter and Riddell, Allen},
  title   = {Stan: A Probabilistic Programming Language},
  journal = {Journal of Statistical Software},
  volume  = {76},
  number  = {1},
  year    = {2017},
  doi     = {10.18637/jss.v076.i01}
}

@article{cleveland1984graphical,
  author  = {Cleveland, William S. and McGill, Robert},
  title   = {Graphical Perception: Theory, Experimentation, and Application to the Development of Graphical Methods},
  journal = {Journal of the American Statistical Association},
  volume  = {79},
  number  = {387},
  pages   = {531--554},
  year    = {1984},
  doi     = {10.1080/01621459.1984.10478080}
}

@article{franconeri2021visual,
  author  = {Franconeri, Steven L. and Padilla, Lace M. and Shah, Priti and Zacks, Jeffrey M. and Hullman, Jessica},
  title   = {The Science of Visual Data Communication: What Works},
  journal = {Psychological Science in the Public Interest},
  volume  = {22},
  number  = {3},
  pages   = {110--161},
  year    = {2021},
  doi     = {10.1177/15291006211051956}
}

@article{wong2011colorblind,
  author  = {Wong, Bang},
  title   = {Points of view: Color blindness},
  journal = {Nature Methods},
  volume  = {8},
  number  = {6},
  pages   = {441},
  year    = {2011},
  doi     = {10.1038/nmeth.1618}
}

@article{hofman2021integrating,
  author  = {Hofman, Jake M. and Watts, Duncan J. and Athey, Susan and Garip, Filiz and Griffiths, Thomas L. and Kleinberg, Jon and Margetts, Helen and Mullainathan, Sendhil and Salganik, Matthew J. and Vazire, Simine and Vespignani, Alessandro and Yarkoni, Tal},
  title   = {Integrating explanation and prediction in computational social science},
  journal = {Nature},
  volume  = {595},
  number  = {7866},
  pages   = {181--188},
  year    = {2021},
  doi     = {10.1038/s41586-021-03659-0}
}

@article{pineau2021reproducibility,
  author  = {Pineau, Joelle and Vincent-Lamarre, Philippe and Sinha, Koustuv and Larivi{\`e}re, Vincent and d'Alch{\'e}-Buc, Florence and Lacoste, Alexandre and R{\'e}, Christopher and Beaudoin, Pierre and others},
  title   = {Improving Reproducibility in Machine Learning Research (A Report from the NeurIPS 2019 Reproducibility Program)},
  journal = {Journal of Machine Learning Research},
  volume  = {22},
  number  = {164},
  pages   = {1--20},
  year    = {2021},
  url     = {https://jmlr.org/papers/v22/20-303.html}
}
```

**Corrections to existing entries:**

```bibtex
@article{gnn2023,
  author  = {Sm{\'e}kal, Jakub and Friedman, Daniel Ari},
  title   = {Generalized Notation Notation for Active Inference Models},
  journal = {Active Inference Journal},
  year    = {2023},
  doi     = {10.5281/zenodo.7803328},
  url     = {https://zenodo.org/records/7803328},
  note    = {Version 1, published 2023-04-05}
}

@software{gnn_software,
  author  = {Friedman, Daniel Ari},
  title   = {Generalized Notation Notation (GNN)},
  version = {2026.12.16},
  year    = {2026},
  publisher = {Zenodo},
  doi     = {10.5281/zenodo.25306355},
  url     = {https://github.com/ActiveInferenceInstitute/Generalized_Notation_Notation}
}
```

---

## 5. Layout, typography, margins, hyperlinks

### 5.1 Measured geometry (current)

| Property | Measured value | Source |
| --- | --- | --- |
| Page | 612 × 792 pt (US Letter) | `pdfinfo` |
| Left text edge | 132.6 pt = **1.842 in** | `pdftotext -bbox`, p. 15 |
| Right text edge | 479.4 pt → right margin 132.6 pt = **1.842 in** | same |
| Text width | 346.8 pt = **4.817 in** | same |
| Top of first text line | 126.7 pt from top (1.76 in) | same |
| Last text line | ≈705 pt (bottom margin ≈1.2 in) | low-fill pages |
| Body font | Latin Modern Roman 10 pt, leading ≈12.0 pt (single spacing) | `pdffonts`; line-start deltas |
| Characters/line | ≈70 (median 74 on p. 15, table rows included) | `pdftotext -layout` |
| Page count | 136 | `pdfinfo` |

There is **no `geometry` package** in the generated `.tex`; the values above are LaTeX `article` defaults. A 4.82-inch measure at 10 pt is a reasonable book measure, but with 1.84-inch side margins the page is mostly paper, and 10 pt is small for a technical preprint.

### 5.2 Recommended geometry (exact)

Two changes, one of which must happen in the build call because the class option is set by pandoc's template.

**(a) `manuscript/latex_preamble.tex` — append:**

```latex
% --- page geometry: narrower side margins, wider measure -------------------
\usepackage[left=1.15in,right=1.15in,top=1.0in,bottom=1.1in,
            headheight=13.6pt,headsep=14pt,footskip=24pt]{geometry}
% 6.2in text width at 11pt ~ 78-82 characters per line
\usepackage{fancyhdr}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\itshape\nouppercase{\leftmark}}
\fancyhead[R]{\small\thepage}
\renewcommand{\headrulewidth}{0.3pt}
\fancypagestyle{plain}{\fancyhf{}\fancyfoot[C]{\small\thepage}\renewcommand{\headrulewidth}{0pt}}
```

**(b) `src/gnn_a16z_2027/paper.py`, LaTeX call (lines 2855–2866) — add:**

```python
"-V", "fontsize=11pt",
"-V", "linestretch=1.08",
```

**Result:** 6.2 in measure, ≈80 characters/line, 11 pt type, 1.15 in side margins (a 38% margin reduction), running heads, and roughly 15–20% fewer pages for the same text.

**Optional more aggressive setting** (if the brief is "as compact as readable"): `left=1.0in,right=1.0in` with `fontsize=10pt` and `linestretch=1.12` gives a 6.5 in measure and ≈92 characters — past the comfortable 45–90 range, so **not recommended** for a 136-page narrative document. Keep the sides symmetric; asymmetry looks like a binding allowance and will read as an error.

**Figure width consequence:** with 6.2 in of measure, figures designed at 6.2 in print 1:1. Do **not** simply scale the existing 14-inch figures up: their type grows only to 2.9–4.7 pt (§6.5).

### 5.3 Red hyperlinks (exact)

Current state: `gnn-a16z-2027.tex:142–150` contains pandoc's `\hypersetup{… hidelinks, …}`. `latex_preamble.tex:25–26` defines `linkblue` but never uses it. `paper.css:78–82` colours links `#1f4e79`, and `paper.css:216–219` sets links to body ink inside `@media print`.

**Constraint:** pandoc 3.15 emits `hidelinks` *after* `$header-includes$`, so a plain `\hypersetup` in the preamble is overwritten. Use `\AtBeginDocument` (runs last) — or, cleaner, post-process the `.tex` to delete `hidelinks`. Both work; the snippet below is the minimal change.

**PDF — append to `latex_preamble.tex`:**

```latex
% --- hyperlinks: dark red, WCAG AA on white (contrast 7.33:1) --------------
\definecolor{linkred}{HTML}{B00020}
\AtBeginDocument{%
  \hypersetup{
    colorlinks=true,
    linkcolor=linkred,      % internal cross-references, TOC, equations
    citecolor=linkred,      % citations
    urlcolor=linkred,       % DOIs and URLs
    filecolor=linkred,
    pdfborder={0 0 0},
    bookmarksnumbered=true,
    bookmarksopen=true,
    bookmarksopenlevel=1,
    pdftitle={Forty-Six Ideas as Formal Decision Models},
    pdfauthor={...},
    pdfsubject={Reproducible formal corpus of a16z Big Ideas 2027},
    pdfkeywords={Generalized Notation Notation, active inference,
      categorical POMDP, reproducible research, model cards,
      a16z Big Ideas 2027, interoperability}
  }%
}
```

**Colour choice.** Pure red `#FF0000` has 4.0:1 contrast on white — it passes only for large text and fails AA for body-size link text. Use one of:

| Colour | Contrast on white | Verdict |
| --- | --- | --- |
| `#FF0000` | 4.00:1 | too light for 11 pt links |
| `#CC0000` | 5.89:1 | acceptable |
| `#B00020` | **7.33:1** | recommended (Material dark red; still unmistakably red) |
| `#8B0000` | 10.01:1 | safest, reads maroon |

If distinguishing link classes matters, keep `#B00020` for all four and rely on context, or use `#A4133C` (7.67:1) for URLs only. Do **not** colour body text red anywhere.

**HTML — `paper.css`:**

```css
:root {
  --link: #B00020;          /* replaces the blue accent for links only */
  --link-visited: #7A0016;
}
a { color: var(--link); text-decoration-thickness: 1px; text-underline-offset: 2px; }
a:visited { color: var(--link-visited); }
a:focus-visible { outline: 2px solid var(--link); outline-offset: 2px; }
nav#TOC a { color: var(--link); }
@media print {
  a { color: var(--link); text-decoration: underline; }   /* was: color: var(--ink) */
}
```

Keep the blue `--accent` for `h2` rules and blockquote borders so that red is unambiguous as "link".

### 5.4 Navigation: TOC, bookmarks, model index

Measured: the printed TOC has **8 entries**; the PDF outline has **8 top-level entries and zero children** (`qpdf --json`); the HTML TOC has **8 links** against 65 `h3` headings. For a 136-page document with 46 model subsections this is the single worst usability defect after figure legibility.

Cause: the Markdown top level is `##`, so pandoc emits `\subsection` for `##` and `\subsubsection` for `###`; `toc-depth=2` then includes only the 8 `\subsection`s. Method subsections (2.1–2.8), discussion subsections (4.1–4.8), and all 46 model subsections are invisible.

**Fix (three parts):**

1. **Restore the hierarchy.** Pass `--top-level-division=section` on the LaTeX step (and leave HTML as is), so `## → \section`, `### → \subsection`. Then set `--toc-depth=3` for HTML and `\setcounter{tocdepth}{3}` for LaTeX. This yields ~8 sections + 20 subsections + 46 model entries; the printed TOC grows to ~1.5 pages, which is appropriate at this length.
2. **Add a Model Index table** (one page, alphabetical/numeric M01–M46) with code, name, group, one-line decision, and page number. This is the navigation device readers will actually use; it also replaces the 46-entry TOC if you prefer to keep the TOC short.
3. **Bookmarks:** `bookmarksopen=true`, `bookmarksopenlevel=1`, `bookmarksnumbered=true` (see §5.3). Verify with `qpdf --json | jq '.outlines | length'` that top-level is 8 and that children are non-zero.

### 5.5 Overfull boxes, clipping, and table overflow

`pdftotext -bbox` across all pages finds **21 pages** with text extending past the nominal right text edge (x > 485 pt, where the edge is 479.4 pt). The worst cases:

| Page | Overflowing token | xMax (pt) | Consequence |
| --- | --- | --- | --- |
| 10 | `scripts/analyze_active_inference.py)` | 615.0 | **clipped at the page edge** (page is 612 pt wide) |
| 12 | `evidence/active_inference_summary.json,` | 607.2 | clipped |
| 8 | `schema/section.schema.json.` | 557.3 | into margin |
| 13 | Table 1 header (`Sections in this build`) | 539.9 | table wider than text block |
| 29 | `design_verification_stage` | 511.5 | port name overflows |
| 36 | `experiment_allocation_decision` | 529.4 | port name overflows |
| 41 | `coordination_strategy_decision` | 548.5 | port name overflows |
| 64 | `inverse_question_candidate` | 550.2 | port name overflows |

**Fixes:**

```latex
\usepackage{seqsplit}                 % breakable long identifiers
\newcommand{\codeid}[1]{\texttt{\seqsplit{#1}}}
% in prose: \codeid{scripts/analyze\_active\_inference.py}
\usepackage{tabularx}
\newcolumntype{L}{>{\raggedright\arraybackslash}X}
\captionsetup[table]{font=small,labelfont=bf,skip=6pt}
```

and forbid table floats from crossing a page:

```latex
\usepackage{placeins}
% before each table: \FloatBarrier
```

**Table 1 currently splits** with its `Total` row alone at the top of p. 14 (header repeated), and **Table 3 splits mid-table** across pp. 15–16 with three-line row labels. Both are eliminated by (i) `\small` + `tabularx` column widths, (ii) shorter headers, and (iii) `\FloatBarrier`.

### 5.6 Whitespace and page count

- **27 of 136 pages (20%)** contain only a figure and its caption. On p. 23, for example, the text layer begins at y≈467 pt (63% down the page) and consists solely of the caption; the figure sits above it and the page carries no prose. Each such page displaces roughly one page of body text — about 16,000 words of capacity across the document.
- Cause: each figure is 4.8 in wide × ~3.3 in tall plus caption (~1.3 in), which does not fit in whatever space remains after the preceding text, so the float defers to a fresh page — and because `\setkeys{Gin}{width=\linewidth}` fixes the width, it cannot shrink to fit.
- **Fix:** design the figure at 6.2 × 3.4 in (with margins as recommended, print height 3.4 in), use `\begin{figure}[!htb]` plus `\FloatBarrier` after each model subsection, and allow the figure to sit *after* the model prose on the same page. Target ≈100 pages.

### 5.7 Page furniture

- No running head; only a centred folio. Add short title (left) and section (right) with `fancyhdr` (§5.2).
- The title, author, date, and *table of contents* share page 1. Separate: a title page with authors/affiliations/ORCID/contact, licence, version, DOI placeholder, and "Preprint — not peer reviewed"; then the TOC.
- Date format `2026-12-24` is ISO and fine for a preprint; add "December 2026" in the human-readable line.

### 5.8 PDF metadata and accessibility

- `pdfinfo`: `Tagged: no`, `Metadata Stream: no` → no structure tree, no alt text exposed, and **no XMP**. Google Scholar and reference managers will not see citation metadata; the `hyperxmp` fallback in the template did not produce an XMP packet.
- **Fix:** add `hyperxmp` *and* `hyperref` options (`pdfauthor`, `pdfsubject`, `pdfkeywords`, `pdfcopyright`, `pdflicenseurl`), or post-process with `exiftool`/`pdfx`. Then verify with `pdfinfo -meta` that an XML packet exists.
- **Tagged PDF:** build with LuaLaTeX and

  ```latex
  \DocumentMetadata{lang=en, pdfstandard=ua-1, tagging=on}
  ```

  (LaTeX 2023+). If the toolchain cannot produce a tagged PDF, say so explicitly in the Data and Code section and designate the HTML as the accessible edition. Note that `\includegraphics[alt={...}]` only reaches the PDF structure tree when tagging is on.

---

## 6. Figures and tables

### 6.1 The legibility arithmetic

Model figures are built at `MODEL_FIGSIZE = (14.0, 9.5)` in with `DEFAULT_DPI = 200` (2800×1900 px) and placed at 4.817 in. The scale factor is therefore **0.344**:

| Element | Authored size | Printed size (current) | Printed at 1.15 in margins (6.2 in) |
| --- | --- | --- | --- |
| Figure title | 15 pt | 5.2 pt | 6.6 pt |
| Axis/panel title | 10.4 pt | 3.6 pt | 4.6 pt |
| Matrix cell annotation | 9.2 pt | 3.2 pt | 4.1 pt |
| Axis label | 9.0 pt | 3.1 pt | 4.0 pt |
| Tick label | 8.5 pt | 2.9 pt | 3.8 pt |
| Truncated label / diagnostics | 6.6 pt | **2.3 pt** | 2.9 pt |

Below 6 pt, printed text is not readable at normal viewing distance; below 4 pt it is not readable at all. **Every label in every model figure is currently below 5.3 pt.** The dashboard and corpus map are worse: 16 in figures at 4.82 in print scale by 0.30, so 6.4 pt x-tick labels print at 1.9 pt.

### 6.2 Per-figure defects observed

**M01 (p. 23; `figures/models/M01.png`).** In-figure title "Model 1 (M01) — Cost-Down Learning Curve" duplicates the caption. Panel A's axis labels are legible only at 2× zoom. Panel B's three action slices are stacked with an annotation block floating in the lower-centre gap. Panel D's legend sits over the belief curves. Panel F (diagnostics) is a 9-line monospaced block at 2.3 pt — effectively unreadable.

**M13.** Panel C: state/observation/action labels truncated to 18 characters — "o0: Clean…", "s1: Near-frontier…", "u1: Small…" — losing the distinction the labels were written to make. Panel B: panels are unevenly sized, with the third slice offset and a text block crowding it. Panel D: legend covers the data. Panel E: legend overlaps the bars.

**M27.** Panel A x-labels collide ("s0: Unverified AI-generate…" against "s1: Machine-checked implementation"). Panel B titles truncate ("Generate Implementation…", "Author and gatekeep reusabl…"). The same legend occlusion recurs.

**M46.** Panel A x-labels overlap badly ("Machine-mediated**s2:** Analytically…" run together). Panel B places u2 far right, leaving a large blank. Panel D legend sits mid-plot over the strongest curve.

**M08 (HTML render).** At 800 px the six panels are visible as shapes but no label is readable; the diagnostics block is a grey smudge. This is the *web* experience, not the worst case.

**Corpus map.** Conceptually strong, but: model identity is printed twice (`M01 · #1`), the Part 1/Part 2 boundary is only implied by group subtitles, the layout leaves a large empty cell bottom-centre, and at print width the model names are 2.2 pt (7.2 pt at 16 in, scaled by 0.30) with metric strings at 1.8 pt. The map is a good *web* artifact and a poor *print* figure.

**Dashboard.** The four panels answer four distinct questions and belong in the main text, but panel (d) is a label-collision field (M13/M14/M24/M25 labels overlap), and the group legend is colour-only. At print size, all captions vanish.

**Interoperability chains.** Panel (a) is readable in principle but uses raw chain identifiers as y-labels (`section-2-the-company-that-learns`), duplicating the section-group names used elsewhere and adding no information. Panel (b) is a 46-column coverage matrix with colour-only membership (blue = section loop, orange = spanning loop) and no edge counts; at print size the 46 columns are unreadable. The subtitle also reports `mean response rate 0.099 (min 0.071, max 0.134)` — chain-mean extrema — while the abstract reports `0.099 (range 0.026–0.208)` — edge-level extrema. Same words, different statistics: a reader comparing the two will conclude one is wrong. Recommend a chain table (id, kind, models, edges, mean, min, max) plus a small response-rate distribution figure, and fixed terminology: *edge response rate* vs *chain mean response rate*.

### 6.3 Structural problem: panel letters

Captions enumerate "(A) likelihood A(o|s); (B) action-conditioned dynamics; (C) log-preference C, initial prior D, habit prior E; (D) closed-loop posterior beliefs; (E) chosen-action EU/IG; (F) diagnostics". The images contain **no A–F letters**. Worse, panel C's first axis is titled "C[o] log-preference", so "C" refers simultaneously to the panel letter and the tensor — a genuine ambiguity. Add bold panel letters in the top-left corner of each axes (`ax.text(-0.08, 1.08, "A", transform=ax.transAxes, fontweight="bold")`), and rename the axis titles to avoid letter collisions ("Log-preference C[o]", "Prior D[s]", "Habit E[u]").

### 6.4 Label, legend, and encoding rules for v3

1. **No truncation with ellipsis.** Wrap to two lines at 16 characters, or use short codes (`s0`, `s1`, `s2`) in the figure and put full names in the caption in a fixed order. Abbreviating "Near-frontier capability" to "s1" is better than "s1: Near-frontier…".
2. **Legend outside the axes** (`bbox_to_anchor=(1.02, 1)`, `loc="upper left"`) or below the panel; never over data.
3. **Panel letters A–F**, bold, consistent position.
4. **Redundant encoding for category:** colour + marker shape (belief curves), colour + hatch/pattern (bars), and always print the numeric value in the cell (already done for A).
5. **One colour scale per semantic role:** sequential blue for probabilities, diverging for signed values (C), and a single qualitative palette for categories. The current figures mix three palettes in panel C without a key.
6. **No in-figure title.** The caption carries the title; an internal title wastes 6% of the height and duplicates text at the top of every page.
7. **Footer source line:** move "Source: evidence/models/M01/…; GNN 2026.12.16; PyMDP 1.0.5" to the caption (typeset at caption size), not into 2 pt figure text.
8. **Print-first sizing:** `figsize=(6.2, 4.0)`, `dpi=300`, fonts 7.0–8.0 pt, tick labels 7.0. What you author is what prints.
9. **Vector output:** `savefig(..., format="pdf")` for LaTeX and SVG for HTML. Text stays crisp at any zoom and the PDF shrinks from ~23 MB to a few MB.

### 6.5 Proposed per-model figure layout (same information, readable)

Two columns at 6.2 × 4.0 in:

```
┌───────────────────────────┬───────────────────────────┐
│ A  Likelihood A[o,s]      │ D  Belief update q(s_t)   │
│    (3×3 heatmap, values)  │    + 3 strips (s,o,u)     │
├───────────────────────────┼───────────────────────────┤
│ B  Dynamics B[u,s',s]     │ E  Chosen EU / IG         │
│    3 small heatmaps       │    + max policy prob.     │
├───────────────────────────┼───────────────────────────┤
│ C  C[o], D[s], E[u]       │ F  Checks (text, 7 pt)    │
│    3 short horizontal bars│    or move to a table     │
└───────────────────────────┴───────────────────────────┘
```

Panel F should probably not be a figure panel at all: four checks and their values are a **table row**, not a plot. Moving F to a per-model "checks" table removes the least legible element and frees ~25% of the figure area.

### 6.6 Tables

Three separate problems:

1. **Markdown degradation (S1).** Verified: `pandoc -f gfm -t html` turns Table 1 into `<pre><code>` and Table 5 into alternating `<hr>` and paragraphs. GitHub and most Markdown viewers cannot render pandoc simple/grid tables. Cause: the markdown writer falls back to simple/grid whenever a cell would be multi-line; `--columns=200` and `+pipe_tables` do **not** force pipes (tested).
2. **PDF overflow and splitting (S1).** Table 1 exceeds the text block by 60 pt; Table 3 splits mid-row; Table 5's columns are so narrow that "Intelligence Gets Physical (1)" wraps to three lines and "0/5 → 5/5" splits across two.
3. **Unreadable headers (S2).** Headers such as "AI gates v1→v2 / Distinct 1/2/3 (v2) / Mean action H v1→v2 / Mean IG v1→v2" are abbreviations without a note.

**Fix: a table specification object rendered three ways.** In `paper.py`, replace `_inventory_table`/`_group_comparison_table` string builders with a `TableSpec` (columns with short labels and units, rows, note) and emit:

- **Markdown:** a literal pipe table, written *after* citeproc so pandoc cannot re-wrap it. Keep every cell single-line and ≤ 40 characters; put abbreviations in a note line below the table.
- **LaTeX:** `\begin{table}[!htb]\centering\small\begin{tabularx}{\linewidth}{...}` with `L` columns, `booktabs`, and `\caption{...}\label{tab:...}`. Use `\FloatBarrier` before/after.
- **HTML:** `<table class="data">` with `<caption>`, `<thead>`, `scope="col"`, and a `<tfoot>` note.

Acceptance test for v3: `pandoc -f gfm` on the `.md` must produce one `<table>` per table, and a `pdftotext -bbox` scan must find **zero** words with `xMax > 485` on any page.

### 6.7 Colour accessibility

The palette is Okabe–Ito-derived (`docs/visualization.md:94`), which is a good choice. Remaining issues:

- **Colour-only category encoding** in the dashboard legend, corpus-map group bars, interop coverage matrix, and the belief-strips. Add markers/hatching/labels.
- **Low-contrast fills:** the light-blue cells with white annotations (e.g., 0.08 in a pale cell) fall below 3:1. The code already has `_text_color()`; extend it to choose black for luminance > 0.5 and verify ≥4.5:1 for cell text.
- **Grey-on-grey diagnostics text** at 2.3 pt is both too small and too low-contrast.
- **Verify with a protanopia/deuteranopia simulation** during the build (a 20-line matrix transform on the saved PNG) and fail the figure check if any two category colours are closer than ΔE ≈ 10 under simulation. `wong2011colorblind` and `franconeri2021visual` give the design rules to cite.

### 6.8 HTML weight and responsiveness

- 30.6 MB single file: 49 base64 PNGs (~23 MB raw) + 33% base64 overhead. On a mobile connection this is a 10–20 s load; the browser decodes images on scroll (verified: a figure scrolled into view had not painted in the first screenshot and appeared only after a further delay).
- No `width`/`height` attributes, no `loading="lazy"`, no `decoding="async"` → layout shift and main-thread stalls.
- **Fix:** ship two HTML editions: (i) `paper-web.html` with relative `src` and `<picture>` sources at 1600 px (WebP, quality 80) plus `srcset` for 2×; (ii) `paper-offline.html` with embedded resources for archival. Add `width`, `height`, `loading="lazy"`, and `decoding="async"`. Expected size: 3–5 MB for the web edition.
- Keep the self-contained edition as the archival artifact named in Data and Code.

---

## 7. Cross-format consistency

### 7.1 Format-by-format comparison

| Element | Markdown | LaTeX/PDF | HTML | Verdict |
| --- | --- | --- | --- | --- |
| Tables | simple/grid; broken in GFM | longtable; overflow/split | correct `<table>` | **inconsistent** |
| Equations | 4-space code blocks | Verbatim monospace | `<pre>` monospace | **no math anywhere** |
| Citations | author–date in text; numbered list | same | same | inconsistent style |
| Figure captions | full caption | caption with `labelformat=empty` + manual "Figure N." | `figcaption` + `alt` | consistent text, no counters |
| TOC | none | 8 entries | 8 links | **no model navigation** |
| Keywords | 7 | 5 (metadata) | 5 (meta) | inconsistent |
| Title/author/date | YAML | `\maketitle` | header block | consistent |
| Links | plain URLs | invisible (`hidelinks`) | blue | inconsistent and non-compliant |
| Interop statistics | 0.026–0.208 (edge) | 0.071–0.134 (chain means, figure subtitle) | same | **contradictory wording** |
| Figures | relative paths | `\pandocbounded` + `width=\linewidth` | base64 | consistent content, three weights |

### 7.2 Equations across formats

Current equations live in code fences:

```
q(s') = Σ_s B[u, s', s] q(s)
q(o)  = Σ_s' A[o, s'] q(s')
```

and render as typewriter text in both PDF and HTML, with `Σ` and `π` mapped through `newunicodechar` in text mode. There is no MathML, no KaTeX, no `amsmath` usage, and no equation number. This is the largest single gap between "formal methods paper" and "generated report".

**Recommended pipeline** (single source of truth, no drift):

1. `manuscript/equations.yaml` — `id`, `latex`, `description`, optional `symbols` list.
2. In narrative sources, write `{{eq:belief_update}}` and `{{eqref:belief_update}}`.
3. The builder renders:
   - **LaTeX:** `\begin{equation}\label{eq:belief_update} … \end{equation}` and `\eqref{eq:belief_update}`.
   - **Markdown:** `$$ … \qquad (4) $$` (GitHub and KaTeX render this; the number is inside the math so it survives conversion).
   - **HTML:** `--mathml` (offline, no JS) or KaTeX with server-side rendering. MathML is preferable for a self-contained file.
4. `--check` asserts that the number substituted into the Markdown equals the counter in the `.tex` (parse `\newlabel` from the `.aux`, or simply count `\begin{equation}` occurrences before the label).

### 7.3 Reference style

Pick author–date and drop the numerals, or pick numeric and use a numeric CSL. The hybrid currently misleads: a reader sees "(Da Costa et al. 2020)" in text and "3. Da Costa…" in the list, and cannot use the number for anything.

### 7.4 Title, abstract, keywords

- HTML `<title>` and PDF Title agree. Good.
- Keywords: 7 in the abstract, 5 in `PAPER_KEYWORDS` (`paper.py:60–66`) and in both output metadata. Add "model cards" and "interoperability".
- Add a one-sentence "Scope" line under the title ("A reproducible formal corpus; not a forecast") — it prevents the most likely misreading before the abstract is read.
- Add `citation_*` Highwire meta tags to the HTML (§5.6) and XMP to the PDF.

### 7.5 Text extraction and search

`pdftotext` shows hyphenated breaks (`General-\nized`, `ev-idence`) and ligatures (`oﬀicial`). This breaks exact-phrase search for terms like "Generalized Notation Notation". Mitigations: add `\hyphenation{Gen-er-al-ized No-ta-tion Ac-tive In-fer-ence}`, avoid hyphenating proper nouns with `\mbox{}`, and designate the HTML as the canonical searchable text. Also provide a `.txt` extraction alongside the PDF if the artifact is meant for indexing.

---

## 8. Model subsections (M01–M46)

### 8.1 Measured structure

Each subsection is 564–744 words (median 631; total 29,336) with a fixed six-block pattern:

1. **Idea and source.** — 80–110 words: essay claim, contributor, part/group, idea kind.
2. **GNN model.** — 150–200 words: decision maker, s0–s2, o0–o2, u0–u2, C, D, B, tradeoff.
3. **Active inference reading.** — 180–220 words: inference problem, epistemic value, pragmatic value, policy reading.
4. **Active inference evidence (v2).** — 120–160 words: action counts, entropies, preference gain, EU/IG, EFE error, checks PASS/FAIL, then the v1 baseline.
5. **Ports and evaluation.** — 70–100 words: consumes/exposes, success/failure, limits.
6. **Standalone evidence.** — 30–50 words: valid/rendered/executed/simulated, horizon, action counts.

Then the figure.

### 8.2 Repetition and redundancy

- **Action counts appear twice** (blocks 4 and 6: "u0 = 4; u1 = 2; u2 = 6" and "action counts u0/u1/u2 = 4, 2, 6"). That is ~20 duplicated words × 46 = ~900 words of pure repetition.
- **A 40-word boilerplate tail** recurs in every figure caption ("Illustrative 3×3×3 model of the essay's decision structure, not an empirical forecast.") and in the prose ("illustrative 3×3×3, not an empirical forecast or test of theses"). Keep one standing caveat in Methods and one short caption tag; the repetition currently crowds out content.
- **"PASS/FAIL" language** appears 53 and 39 times. It reads as a report card and contradicts the paper's own statement that the thresholds are post hoc.
- **Identical rhetorical moves**: "so the belief over s0/s1/s2 must be inferred from repeated observations before … is committed" is a template with slots; 46 instances make the reading experience monotonous. Variation should come from the *domain*, not the syntax: one model might hinge on a regulatory delay, another on a measurement gap.

### 8.3 Design intent versus observed policy

The "Policy reading" block is authored prose in `section.yaml` (e.g., M01's "commit-volume keeps roughly a quarter to a third of the policy mass", `ideas/M01_cost-down-everything/section.yaml:113`). Nothing in `evidence/active_inference/M01.json` reports per-action policy mass, so this is **design intent presented as expectation**. In v3:

- Prefix the block **"Design intent (authored, not observed)."**
- Move all observed numbers into a single **"Evidence"** block.
- Delete quantitative claims the evidence cannot support, or add the missing quantity to the evidence schema (`policy_mass_by_action`).

### 8.4 Proposed standardized block (non-repetitive)

Target: **~320 words + figure + one small table**, with the full 600-word card moved to `manuscript/generated/models/Mxx.md` (already produced) and to an appendix.

| Block | Content | Words |
| --- | --- | --- |
| **Source and decision** | Contributor, essay claim, who decides, what is at stake | 60 |
| **Formal model** | Table of s/o/u names + one sentence on C and D + one on B's state-contingency | 70 + Table |
| **Worked example (one step)** | The three-row EFE table (below) + one sentence naming the argmax action at t=0 | 40 + Table |
| **Design intent** | Epistemic and pragmatic rationale, explicitly labelled as authored | 70 |
| **Observed run** | Seed 0, horizon T, γ=16; action histogram; EU/IG; checks met | 60 |
| **Contrast with v1** | One sentence: what collapsed, what changed, what was lost | 30 |
| **Evaluation and limits** | Success/failure signal; one limit specific to this model; link to §4.7 | 40 |

The **worked example** is the missing scholarly object. Computed here for M01 from `evidence/models/M01/extracted.json` using the §2.6 formulas at the initial belief `q = D`:

| Action | q(s′) | q(o) | EU(u) | IG(u) | neg-EFE(u) | π(u) |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| u0 Pilot small batch | (0.303, 0.568, 0.129) | (0.313, 0.491, 0.196) | −0.193 | 0.353 | **0.160** | **0.997** |
| u1 Commit volume | (0.692, 0.171, 0.137) | (0.574, 0.225, 0.202) | −0.527 | 0.298 | −0.229 | 0.002 |
| u2 Verticalize and automate | (0.721, 0.164, 0.115) | (0.593, 0.220, 0.187) | −0.565 | 0.277 | −0.288 | 0.001 |

Two things this table makes visible, and that the current prose hides: (i) at `t=0` **all three expected utilities are negative** — the preferred outcome is not reachable in one step, so the first action is chosen almost purely for information; (ii) with γ=16 the policy is essentially deterministic (0.997), which is exactly the fact a reader needs in order to interpret the later stochastic-looking action histogram. Every model should have this table; it is generated from committed evidence, costs one page in total across the corpus if typeset compactly, and converts "trust the pipeline" into "check the arithmetic".

### 8.5 Balance

29,336 words of model subsections in a 45,193-word paper is 65%. For a preprint, that ratio inverts the usual emphasis: the *argument* is 35% of the text. Recommended split for v3: 320 words in-paper per model (~15,000), full cards in an appendix or companion site, and the freed pages given to Related Work (±1,500), a symbol/notation section (±600), an expanded Discussion (±800), and accessibility/limitations (±400).

---

## 9. Scholarly apparatus

| Item | Status | Recommendation |
| --- | --- | --- |
| Authors | "Active Inference Institute" (organisation only) | Name the authors, add ORCIDs, affiliations, and a corresponding-author email; keep the Institute as affiliation |
| Contributions | absent | CRediT statement (conceptualisation, methodology, software, validation, writing) |
| Competing interests | absent | Explicit statement, including the fact that the GNN notation and software are authored by an author of this paper — this is a **material** competing interest for a paper that evaluates GNN |
| Funding | absent | State "none" or the actual support |
| Ethics | absent | Not applicable; say so in one line |
| Non-endorsement | implicit (`NOTICE`) | Add a sentence in front matter: "The a16z essays are cited as research material; this work is not affiliated with, sponsored by, or endorsed by Andreessen Horowitz." |
| Data/code availability | strong | Keep; add a version tag, commit SHA, and Zenodo DOI for the release, not just the repo path |
| Paper versioning | absent | `v3.0` tag + DOI; "This version: 2026-12-24; latest: <DOI>" |
| Licence | stated in §Data | Surface on the title page (CC BY 4.0 for prose, Apache-2.0 for code) |
| Accessibility | absent | One paragraph: HTML is the accessible edition; PDF is untagged; figures have short alt text and a long description |
| Peer-review status | absent | "Preprint — not peer reviewed" |
| Acknowledgements | absent | Thank the a16z contributors and publisher for the source essays; cite `NOTICE` |
| Citation guidance | absent | "How to cite this paper" block with BibTeX |

The **competing-interest** item is the most important: the paper evaluates a notation co-authored by its author. The current text never discloses this. A reviewer will notice; better to state it and explain why the evaluation remains informative (frozen interface, external renderer, reproducible evidence).

---

## 10. Proposed v3 architecture

### 10.1 Narrative structure and budget

| Section | Content | Words | Pages (est.) |
| --- | --- | ---: | ---: |
| Title page | Authors, affiliations, ORCID, contact, licence, version, non-endorsement, "preprint" | — | 1 |
| Abstract | Context, gap, approach, three headline results, limits, keywords | 320 | 1 |
| 1 Introduction | Problem, RQs, four contributions, novelty boundary | 1,200 | 3 |
| 2 Related work and positioning | Five clusters (§3.2), each ending in a difference sentence | 1,500 | 4 |
| 3 Methods | | 4,200 | 10 |
| 3.1 Corpus and provenance | Census, freezing, digests | 600 | |
| 3.2 Notation and POMDP formalism | **Definition 1** (POMDP tuple), **Definition 2** (GNN section inventory), **Definition 3** (illustrative prior); symbol table | 900 | |
| 3.3 Standalone protocol | **Protocol 1** (validate→extract→render→execute→record) | 600 | |
| 3.4 Refinement and design checks | **Check set 1** (four post-hoc criteria, with provenance), temperature, seeds | 700 | |
| 3.5 Diagnostics | **Equations 1–8**, sign conventions, entropy normalisation | 800 | |
| 3.6 Visualization and accessibility protocol | Sizing, palette, alt text, redundancy rules | 350 | |
| 3.7 Interoperability protocol | **Protocol 2**, edge mapping, coupling engine, baseline | 500 | |
| 3.8 Reproducibility | Build graph, versions, `--check`, determinism | 350 | |
| 4 Results | | 2,600 | 8 |
| 4.1 Inventory | Table 1 (pipe/`tabularx`/HTML) | | |
| 4.2 Pipeline outcomes | Table 2, provenance footnote | | |
| 4.3 Refinement | Table 3 + Figure 2 (dashboard, redesigned) | | |
| 4.4 Group comparison | Table 5 (relabelled, with units) | | |
| 4.5 Interoperability | Table 4 + Figure 3 | | |
| 4.6 Model atlas | 46 × 320 words, one figure + one worked-example table each | 14,700 | 58 |
| 5 Discussion | What notation buys; what the refinement shows; what it does not; threats to validity | 3,000 | 7 |
| 6 Limitations | The eight current items, tightened, plus single-coder and seed limits | 800 | 2 |
| 7 Conclusion | Three paragraphs, no new claims | 300 | 1 |
| Data and Code | Availability, versions, reproduction, licence, accessibility | 700 | 2 |
| References | ~35 entries | — | 4 |
| Appendix A | Symbol and sign-convention table | — | 1 |
| Appendix B | Model index M01–M46 (code, name, group, decision, page) | — | 1 |
| Appendix C | Full per-model cards (or a pointer to the companion site) | — | 12 |
| **Total** | | **~34,000** | **~100** |

### 10.2 Auto-numbered formalism scheme

**Definitions.** Use `amsthm` in LaTeX and a builder registry for MD/HTML:

```latex
\usepackage{amsthm}
\theoremstyle{definition}
\newtheorem{definition}{Definition}[section]
\newtheorem{protocol}{Protocol}[section]
\newtheorem{check}{Check set}[section]
\newtheorem{assumption}{Assumption}[section]
```

Narrative sources carry `{{def:gnn_inventory}}`, `{{protocol:standalone}}`, `{{check:refinement}}`. The builder:
- emits `\begin{definition}[GNN section inventory]\label{def:gnn_inventory}…\end{definition}` in `.tex`;
- emits `<div class="definition" id="def-gnn-inventory"><span class="def-label">Definition 2.</span> …` in `.html` and MD;
- substitutes the **same counter value** into all three, and `--check` asserts equality against the LaTeX `.aux`.

**Equations.** Registry + `\begin{equation}`/`\label`/`\eqref` in LaTeX, `$$ … \qquad(n) $$` in MD, MathML in HTML (§7.2). Number continuously within Methods, or per section (`3.1`, `3.2`, …) — per-section is easier to cite and survives reordering.

**Figures and tables.** Replace literal "Figure N." strings with real counters: `\caption{…}\label{fig:m13}` and `Figure~\ref{fig:m13}` in LaTeX; `{{figref:m13}}` → "Figure 12" in MD/HTML with an anchor link. Keep a single `numbering.json` emitted by the build for all three outputs, and assert consistency in `--check`.

**Cross-format contract (the part that makes it work).** One numbering registry → three renderers → one verification step. Never let a human type a number.

### 10.3 Worked-example block (specification)

Add to `evidence/active_inference/Mxx.json`:

```json
"worked_example": {
  "step": 0,
  "belief": [0.79, 0.16, 0.05],
  "actions": [
    {"u": 0, "label": "Pilot small batch", "q_s_next": [...], "q_o": [...],
     "EU": -0.193, "IG": 0.353, "neg_EFE": 0.160, "policy": 0.997},
    ...
  ],
  "chosen_action": 0,
  "note": "all EU negative at t=0; choice is epistemic"
}
```

The builder renders it as a three-row table in all formats and asserts `argmax(policy) == chosen_action` (unless `E` changes the ordering, which should then be stated). This converts the pipeline's central claim ("the policy is state-contingent") into something a reader can verify on one page.

### 10.4 Figure and table plan

| # | Item | Format | Notes |
| --- | --- | --- | --- |
| Fig. 1 | Pipeline overview (frozen corpus → sections → GNN → validate/extract/render → evidence → figures → paper) | vector schematic | New; replaces prose-only §3.8. Drawable in matplotlib or TikZ |
| Fig. 2 | Dashboard (4 panels, redesigned, 6.2 in) | vector | Panel (d) labels: use short codes + a table for outliers |
| Fig. 3 | Interop response-rate distribution + chain summary | vector | Move the 46-column coverage matrix to a table |
| Table 1 | Corpus inventory | 3 formats | Single-line cells, note for abbreviations |
| Table 2 | Pipeline outcomes | 3 formats | Add `gnn_commit`, `pymdp` version as a footnote |
| Table 3 | v1 vs v2 diagnostics | 3 formats | Units in headers; no row taller than 1 line |
| Table 4 | Interoperability summary | 3 formats | |
| Table 5 | Group comparison | 3 formats | Short headers + note; units (nats) |
| Fig. 4–49 | Per-model six-panel (or five-panel + table) | vector, 6.2 in | Panel F → table column |
| Table A1 | Symbols and sign conventions | 3 formats | `G` vs neg-EFE, `C` log-preference, `γ`, `E` |
| Table A2 | Model index | 3 formats | Navigation substitute for a 46-entry TOC |
| Table A3 | Per-model worked examples | 3 formats | Or one per model, inline |

### 10.5 Settings summary (copy-paste)

```latex
% latex_preamble.tex
\usepackage[left=1.15in,right=1.15in,top=1.0in,bottom=1.1in,
            headheight=13.6pt,headsep=14pt,footskip=24pt]{geometry}
\definecolor{linkred}{HTML}{B00020}
\AtBeginDocument{\hypersetup{colorlinks=true,linkcolor=linkred,
  citecolor=linkred,urlcolor=linkred,filecolor=linkred,
  pdfborder={0 0 0},bookmarksnumbered=true,bookmarksopen=true,
  bookmarksopenlevel=1}}
\usepackage{seqsplit,tabularx,placeins,amsthm,fancyhdr}
\captionsetup[figure]{font=small,labelfont=bf,labelformat=default}
\captionsetup[table]{font=small,labelfont=bf}
\setlength{\emergencystretch}{3em}
```

```python
# paper.py LaTeX call
["-V","fontsize=11pt","-V","linestretch=1.08",
 "--top-level-division=section","--toc-depth=3"]
# paper.py HTML call
["--toc-depth=3","--mathml"]
# paper.py markdown/citeproc call
["--wrap=none"]   # keep prose lines long; tables are emitted as raw pipe tables
```

```css
/* paper.css */
:root { --link:#B00020; --link-visited:#7A0016; }
a { color:var(--link); }
@media print { a { color:var(--link); text-decoration:underline; } }
figure img { width:100%; height:auto; }
```

### 10.6 What must be preserved

1. The five RQs and the "what this does not show" structure.
2. The v1 baseline and the honest reporting of losses.
3. The frozen corpus, provenance digests, and verbatim excerpt checks.
4. The six-block model card content — reorganised, not deleted.
5. The deterministic build and `--check` gate.
6. The illustrative-prior language and the non-forecast caveat.
7. The typed-port interoperability idea, with response rates reported as sensitivity, not effect.

---

## 11. Verification appendix

### 11.1 Commands that produced the key numbers

```sh
pdfinfo manuscript/gnn-a16z-2027.pdf
pdftotext -bbox manuscript/gnn-a16z-2027.pdf -            # margins, overflow
pdftoppm -f 13 -l 14 -r 100 -png ...                      # table split proof
pdfimages -list manuscript/gnn-a16z-2027.pdf | head       # 587-670 ppi
pdffonts manuscript/gnn-a16z-2027.pdf                     # LMRoman10, embedded
qpdf --json=1 manuscript/gnn-a16z-2027.pdf | jq '.outlines | length'   # 8, no kids
pandoc -f gfm -t html <<< "$(sed -n '651,660p' manuscript/gnn-a16z-2027.md)"  # <pre><code>
pandoc -t markdown+pipe_tables --columns=200 < table.md   # still simple table
```

### 11.2 Page-level inventory

- Pages 1–2: title, TOC, abstract. Pages 3–5: introduction. 5–13: methods. 13–20: results tables and summary figures.
- Pages 21–125: 46 model subsections; 27 of these pages are figure-only.
- Pages 126–133: discussion. 133–134: conclusion. 134–136: data/code. Page 136: references (9 entries).
- Overfull text on 21 pages; clipped at the page edge on pp. 10 and 12.

### 11.3 DOI verification log (this audit)

Resolved via `api.crossref.org/works/<doi>` and `jmlr.org`:

`10.1038/nrn2787` ✓ · `10.1016/j.jmp.2020.102447` ✓ · `10.1016/j.jmp.2021.102632` ✓ · `10.7551/mitpress/12441.001.0001` ✓ · `10.21105/joss.04098` ✓ · `10.5281/zenodo.7803328` ✓ (DataCite; *Active Inference Journal*, v1) · `10.5281/zenodo.25306355` ✓ (DataCite; software) · `10.1016/S0004-3702(98)00023-X` ✓ · `10.1080/17588928.2015.1020053` ✓ · `10.1162/NECO_a_00912` ✓ · `10.1016/j.neubiorev.2016.06.022` ✓ · `10.1007/s00422-019-00805-w` ✓ · `10.1162/neco_a_01357` ✓ · `10.1016/j.jmp.2020.102348` ✓ · `10.1145/3287560.3287596` ✓ · `10.1145/3458723` ✓ · `10.1038/sdata.2016.18` ✓ · `10.1073/pnas.1708274114` ✓ · `10.1177/0956797611417632` ✓ · `10.1177/1745691616658637` ✓ · `10.1038/s41562-020-0912-z` ✓ · `10.1038/s41562-016-0021` ✓ · `10.1126/science.1213847` ✓ · `10.1177/1745691620970585` ✓ · `10.1177/1745691620970604` ✓ · `10.3758/s13423-019-01645-2` ✓ · `10.1017/S0140525X21002351` ✓ · `10.1007/s10539-021-09807-0` ✓ · `10.1002/(SICI)1234-981X(199707)5:3<305::AID-EURO184>3.0.CO;2-4` ✓ · `10.1093/bioinformatics/btg015` ✓ · `10.1145/3314221.3314642` ✓ · `10.18637/jss.v076.i01` ✓ · `10.1080/01621459.1984.10478080` ✓ · `10.1177/15291006211051956` ✓ · `10.1038/nmeth.1618` ✓ · `10.1038/s41586-021-03659-0` ✓ · JMLR `22(164):1–20` ✓.

Rejected during verification (do **not** cite): `10.1038/s41586-021-03807-6` and `10.1038/s41586-021-03804-9` — both resolve to unrelated Nature papers, not Hofman et al.; the correct DOI is `10.1038/s41586-021-03659-0`. `10.1038/s41562-020-0912-0` returns 404; the correct Simonsohn DOI is `10.1038/s41562-020-0912-z`.

### 11.4 Limits of this audit

- No build was run (the audit is read-only and the pipeline needs `GNN_HOME`); the PDF/HTML/MD inspected are the committed artifacts at `731ffb4`.
- Figure legibility was assessed by rasterisation at 80–100 dpi and by computing effective type size from authored `figsize`/`fontsize`; a physical proof at 100% would confirm but cannot change the arithmetic.
- Crossref metadata was checked against publisher records; page ranges absent from Crossref are omitted rather than guessed.
- Claims about reader experience (e.g., "unreadable") are judgements anchored to the measured effective type sizes and to the rasterised pages.
