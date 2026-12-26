# Scholarship notes (v3 narrative pass)

Scope: narrative scholarship only. This pass edits `manuscript/01_introduction.md`,
`manuscript/02_methods.md`, `manuscript/04_discussion.md`,
`manuscript/05_conclusion.md`, `manuscript/06_data_and_code.md`, and
`manuscript/references.bib`, and adds this audit note. No code, generated manuscript
outputs, figures, evidence, models, sections, schema, catalog, or abstract was
changed.

## What changed and why

| File | Words before | Words after | Delta | Main changes |
| --- | ---: | ---: | ---: | --- |
| `manuscript/01_introduction.md` | 1,057 | 2,102 | +1,045 | New `### 1.1 Related work and positioning` (Active Inference/POMDPs, GNN as notation, structured documentation/reproducibility, post-hoc thresholds and epistemic caution, model pluralism, graphics) and `### 1.2 What kind of study is this, and what are its objects?` (study type, unit of analysis, fidelity, and fixed definitions of source corpus, structured section/model card, GNN model example, illustrative prior, evidence, gate/design target, worked EFE example, and interoperability chain). |
| `manuscript/02_methods.md` | 3,180 | 3,735 | +555 | Added scholarly framing for the fixed 3×3×3 family and model pluralism (2.2); model-card/reproducibility context for `section.yaml` and the mechanism-check reading of the response-rate protocol (2.4); explicit post-hoc/threshold and confirmatory-evaluation discussion (2.5); and the restricted one-step, fixed-γ, linear-preference instrument (2.6). |
| `manuscript/04_discussion.md` | 2,416 | 3,214 | +798 | Added Active Inference scope reading in 4.5; model-card/FAIR/reproducibility positioning in 4.6; Goodhart/seed-0/no-CI notes in 4.7; new `### 4.9 Scholarly positioning, limitations, and what would count as stronger evidence`. |
| `manuscript/05_conclusion.md` | 345 | 493 | +148 | Added explicit study-status paragraph tying reproducibility apparatus to scholarly limits and confirmatory requirements. |
| `manuscript/06_data_and_code.md` | 613 | 689 | +76 | Fixed awkward citation phrasing, added scholarly-limits/citation-audit paragraph pointing to this file, retained commands and paths unchanged. |

Narrative added across Introduction, Methods, Discussion, and Conclusion: **2,546
words** (2,622 including Data and Code Availability). Existing placeholders and
section numbering were preserved; no new placeholders were introduced.

## New references and DOI verification

All eleven new entries were added to `manuscript/references.bib` with the requested
keys. Each DOI was checked in this worktree with:

```sh
curl -sL -H "Accept: application/vnd.citationstyles.csl+json" "https://doi.org/<doi>"
```

All resolved and matched the supplied metadata (authors, title, container, year,
volume/issue, pages):

| Key | DOI | Checked metadata | Where used |
| --- | --- | --- | --- |
| `friston2015` | `10.1080/17588928.2015.1020053` | Cognitive Neuroscience 6(4):187–214 (2015) | Epistemic value/expected information gain; intro, methods, discussion |
| `friston2017` | `10.1162/NECO_a_00912` | Neural Computation 29(1):1–49 (2017) | Process theory; intro, discussion |
| `kaelbling1998` | `10.1016/S0004-3702(98)00023-X` | Artificial Intelligence 101(1–2):99–134 (1998) | POMDP foundations; intro |
| `mitchell2019` | `10.1145/3287560.3287596` | FAT* '19, pp. 220–229 (2019) | Model cards; intro, methods, discussion, conclusion |
| `gebru2021` | `10.1145/3458723` | Communications of the ACM 64(12):86–92 (2021) | Datasheets/dataset provenance; intro, methods, discussion, conclusion |
| `wilkinson2016` | `10.1038/sdata.2016.18` | Scientific Data 3:160018 (2016) | FAIR data principles; intro, methods, discussion |
| `sandve2013` | `10.1371/journal.pcbi.1003285` | PLoS Computational Biology 9(10):e1003285 (2013) | Reproducible computational research; intro, methods, discussion, conclusion |
| `peng2011` | `10.1126/science.1213847` | Science 334(6060):1226–1227 (2011) | Reproducibility norm; intro, methods, discussion, conclusion |
| `nosek2018` | `10.1073/pnas.1708274114` | PNAS 115(11):2600–2606 (2018) | Pre-registration and confirmatory/exploratory distinction |
| `simmons2011` | `10.1177/0956797611417632` | Psychological Science 22(11):1359–1366 (2011) | Researcher degrees of freedom / post-hoc flexibility |
| `colombo2021` | `10.1007/s11229-018-01932-w` | Synthese 198(S14):3463–3488 (2021; online 2018) | Epistemic status of the free-energy principle as a first principle |

`colombo2021` is recorded with year 2021 (issue year) and a note that it was first
published online in 2018; the DOI record lists 2018 online and volume 198, issue
S14, pages 3463–3488.

### Existing entries reviewed, not modified

Existing DOIs for `gnn2023`, `gnn_software`, `friston2010`, `dacosta2020`,
`smith2022`, and `heins2022` also resolved by DOI content negotiation and matched
their entries; no metadata errors were found. The DOI resolver did not return CSL
metadata for the `parr2022` book DOI in this check; the entry was left unchanged as
instructed. No existing entry was edited.

## Claim-to-source discipline

- `friston2010`, `friston2017`, `parr2022`, `dacosta2020`, `smith2022`,
  `friston2015` support only general characterizations of the free-energy principle,
  process theory, discrete-state categorical Active Inference, tutorial machinery,
  and epistemic value. The paper explicitly says it is not a new theory or empirical
  test of Active Inference or the FEP, and that its one-step PyMDP term is
  pragmatic value plus state information gain, not risk-plus-ambiguity EFE.
- `colombo2021` is used only for the point that the FEP's epistemic status as a
  first principle and its relation to organicism/mechanism raise limits and require
  care; the text says it does not adjudicate that debate. Its abstract supports
  this reading ("its epistemic status is unclear"; "identifies limits and prospects
  for the free-energy principle as a first principle").
- `mitchell2019` and `gebru2021` are used for Model Cards and Datasheets as
  documentation genres, not as evidence that documentation validates a model.
- `wilkinson2016`, `sandve2013`, and `peng2011` support reproducibility/FAIR
  procedural positioning, tempered by repeated statements that reproducibility is
  not validity.
- `nosek2018` and `simmons2011` are used cautiously: the text states that v2 gates
  are post hoc design targets and that confirmatory work would require
  pre-registration, without claiming the present work is a failed or successful
  pre-registered test.
- `kaelbling1998` supports POMDP background only. `gnn2023` and `gnn_software`
  support GNN description and the Triple Play; the text explicitly disclaims GNN
  being the first or only notation.

No source was added without DOI metadata verification. No citation was placed on a
claim it does not support.

## Numeric and placeholder safeguards

- No new result statistics were introduced. The only numbers added are structural
  or convention labels: section numbers (1.1, 1.2, 4.9), the fixed 3×3×3 family,
  horizon 1, `gamma = 16`, and PyMDP 1.0 (a software version already present in the
  narrative). The existing `{{n_models}}`, `{{n_figures}}`, `{{v1_quality_problem}}`,
  `{{interop_*}}`, `{{ai_discussion_prose}}`, `{{policy_diversity_discussion}}`,
  `{{group_comparison_table}}`, `{{refined_conclusion_sentence}}`, and
  `{{software_versions}}` placeholders were left intact.
- Robustness/sensitivity/paired-summary analyses from the v3 work are referred to
  only generically as exploratory post-hoc checks; no numbers or claims are hardcoded.
- "Worked EFE example" is defined as a convention-auditing arithmetic device
  (EU, IG, neg-EFE for a specified belief and action); no unsupported claim that
  such an example appears in a particular section was added.

## Verification performed

1. **Citation resolution.** Concatenated `01_introduction.md`, `02_methods.md`,
   `04_discussion.md`, `05_conclusion.md`, and `06_data_and_code.md` into a
   temporary file and ran:
   `pandoc draft.md --citeproc --bibliography=manuscript/references.bib -t plain`.
   Exit status 0; no citeproc warnings; no unresolved citation keys or `??` output;
   all 20 cited keys rendered in the temporary reference list.
2. **Citation usage audit.** Every new key appears in narrative text; every cited
   key exists in `manuscript/references.bib`. Existing bibliography ordering and
   entries were preserved.
3. **Numeric diff audit.** Reviewed added lines for decimal/statistical patterns
   (`[0-9]+\.[0-9]+`, `46/46`, `0\.[0-9]{2,}`); only section numbering, `PyMDP 1.0`,
   and structural notation occur.
4. **Scope check.** `git status --short` showed only the five scoped narrative
   files, `manuscript/references.bib`, and this new `docs/scholarship_notes.md`.
   Generated manuscript outputs, `paper.py`, evidence, models, figures, and
   abstract were untouched.

## v3.2 addendum: exploratory-study caution and two-step documentation

The v3.2 revision added three DOI-verified references to sharpen the
epistemological limitations of a small, exploratory, post-hoc model corpus and
to connect the expanded worked-example arithmetic to reproducibility and
model-card practice. DOIs were checked on 2026-12-25 by DOI content negotiation
(`Accept: application/vnd.citationstyles.csl+json`):

| Key | DOI | Checked metadata | Where used |
| --- | --- | --- | --- |
| `ioannidis2005` | `10.1371/journal.pmed.0020124` | PLoS Medicine 2(8):e124 (2005) | Multiple analytic degrees of freedom / selective reporting |
| `nuzzo2014` | `10.1038/506150a` | Nature 506(7487):150–152 (2014) | Statistical errors / uncertainty reporting |
| `button2013` | `10.1038/nrn3475` | Nature Reviews Neuroscience 14(5):365–376 (2013) | Small-sample fragility and inflated apparent effects |

New narrative in `manuscript/04_discussion.md` §4.9 reads the corpus as an
exploratory, small-corpus instrumentation study rather than a hypothesis test,
ties that caution to the post-hoc thresholds and analytic degrees of freedom,
and notes that the t=1 worked check and per-term EU/IG decompositions are
documentation and provenance devices rather than additional evidential weight.
Methods, abstract, data/code availability, and the canonical formalism registry
(Definition 9, equations 22–23) were updated consistently; all quantitative
claims remain generated from committed evidence.

## v4.0 addendum: model-specific scholarship and generative diversity

The v4.0.0 redesign treats scholarship as inseparable from the generative
model. Across all 46 idea directories, state, observation, and action meanings,
the `gnn_model` preference/dynamics/prior/tradeoff fields, `active_inference`
readings, `ModelAnnotation`, and equation commentary were rewritten to match
each situation's actual observation confusions and action-conditioned
transition mechanisms, and stale hand-copied worked values were removed from
model files in favor of generated evidence. Introduction, Methods, Discussion,
and Data/Code Availability now describe the model-specific redesign, its
diversity audit (all 46 `A` matrices distinct; 46 distinct seed-0 observation
traces, 46 distinct action traces, 46 distinct action+observation traces, and 30
distinct action-count profiles), and its limits.
The discussion explicitly retains the epistemic caveat that heterogeneity and
executable consistency are not empirical validity. No new external references
were added in this pass; the v3.2 DOI-verified bibliography remains in force,
and every quantitative diversity statement is computed from committed
`evidence/` by the paper builder.


## v5.0 addendum: structured scholarship rationale for all 46 models

Version 5.0.0 makes scholarship a schema-required part of every structured section.
Each `section.yaml` now carries a `scholarship` block recording (1) source grounding
and deliberate abstractions, (2) modeling choices justifying the decision maker,
3×3×3 partition, preference, dynamics, prior, habit, and horizon, (3) parameter
rationale mapping illustrative `A`/`B`/`C`/`D`/`E` choices to qualitative domain
claims while marking them as authored priors, (4) empirical anchors that could
calibrate or falsify the model without fabricated citations or statistics,
(5) rival explanations, (6) policy reading with limits, and (7) revision conditions.
The catalog and manuscript model subsections render these blocks beside the evidence.
No new external bibliography entries were added in this pass; the DOI-verified
43-entry bibliography remains in force, and every quantitative statement in the
scholarship-aware manuscript is generated from committed `evidence/`.
