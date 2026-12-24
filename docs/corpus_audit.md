# Independent Corpus Audit — a16z Big Ideas 2027 (Parts 1 and 2)

**Audit date:** 2026-12-24
**Auditor role:** independent adversarial verification sub-agent (corpus only)
**Repository:** `gnn-a16z-2027` (worktree branch `t3/audit-corpus-completeness-and`, base commit `fcead38`)
**Scope:** `corpus/` (raw HTML snapshots, `ideas.yaml`, `ideas.json`, `manifest.json`, clean markdown archives) and the frozen study plan. No files in `corpus/`, `scripts/`, `ideas/`, `src/`, or `schema/` were modified. The only file created by this audit is this document.

**FINAL VERDICT: FAIL**

The 46-contribution structure is correct (21 Part 1 + 25 Part 2, exact order, titles, contributors, sections, anchors, unique plan fields), and 42 of 46 idea bodies match the source article text exactly. However, the corpus contains **four content errors** (one contaminated contribution and three contributions missing embedded bullet lists) and **one manifest integrity mismatch** for the Part 2 raw snapshot. Exact corrections are given below. The corpus should not be treated as a faithful frozen corpus until those corrections are applied and regenerated.

---

## 1. Scope, method, and commands

### 1.1 What was checked

1. **Live pages vs. archived raw HTML vs. corpus.** Re-fetched both live URLs with a browser User-Agent, compared byte hashes and content against `corpus/sources/raw/*.html`, and compared the parsed structure against `corpus/ideas.yaml`.
2. **Independent heading enumeration.** Wrote a throwaway BeautifulSoup parser (in `/private/var/folders/vc/rgmbpjpj0dbg61vr54xjskc80000gn/T/opencode/corpus_audit/`, not in the repo) that does **not** import or reuse `scripts/extract_corpus.py`. It enumerates every heading in both raw HTML files, extracts idea title/contributors/section/anchor/paragraphs from scratch, and independently places Part 2 section banners.
3. **Content completeness.** Compared the normalized token sequence of every idea's *full article-body region* (all `p`, `li`, `ol`/`ul`, `blockquote`, figure/caption content, excluding byline, contributor bio, related-post embeds, subscribe widgets, and comments) against the concatenated `paragraphs` in `corpus/ideas.yaml` using `difflib.SequenceMatcher` over whitespace tokens.
4. **Metadata checks.** Unicode titles (codepoint-level), contributor names and teams (including contributor bios in Part 2), anchors (existence/count in raw HTML), `call_to_builders`, source URLs/dates, `word_count` arithmetic, section grouping, batch partitions, and plan-field uniqueness.
5. **Plan sanity.** Checked uniqueness and title alignment of codes, slugs, `planned_model_name`, and batches.
6. **Clean markdown archives.** Parsed `corpus/sources/part1_big_ideas_2027.md` and `part2_big_ideas_2027.md` and compared every section heading, idea title, byline, and body against `corpus/ideas.yaml`.
7. **SHA-256 / sizes.** Computed actual SHA-256 and byte sizes of raw files and compared with `corpus/manifest.json`, `corpus/ideas.yaml`, and `corpus/ideas.json`.

### 1.2 What was not checked

- GNN model files, `section.yaml` content beyond frozen metadata, schema validation, PyMDP execution, or manuscript claims were outside this corpus-only audit.
- `ideas/M01_*` model was present; other idea directories were skeletons by design and not treated as corpus defects.

### 1.3 Commands and probes run

```sh
git rev-parse --show-toplevel          # confirmed isolated worktree root
git branch --show-current              # t3/audit-corpus-completeness-and
git log --oneline -1                   # fcead38 Bootstrap corpus, schema, validator, and 46 section skeletons

# Live fetch (HTTP 200 for both)
curl -sSL -A "Mozilla/5.0 ... Chrome/131.0 Safari/537.36" \
  -o "$TD/live_part1.html" "https://www.a16z.news/p/big-ideas-2027-part-1"
curl -sSL -A "Mozilla/5.0 ... Chrome/131.0 Safari/537.36" \
  -o "$TD/live_part2.html" "https://a16z.com/newsletter/big-ideas-2027-part-2/"

shasum -a 256 corpus/sources/raw/part1.html corpus/sources/raw/part2.html \
  "$TD/live_part1.html" "$TD/live_part2.html"
cmp corpus/sources/raw/part1.html "$TD/live_part1.html"
git show HEAD:corpus/sources/raw/part2.html | shasum -a 256
git show HEAD:corpus/sources/raw/part2.html | wc -c

# Throwaway audit scripts (outside repo), run with the GNN venv Python:
"$GNN_HOME/.venv/bin/python" "$TD/independent_parse.py" "$PWD/corpus/sources/raw"
"$GNN_HOME/.venv/bin/python" "$TD/coverage_check.py" "$PWD"
# plus YAML/JSON/markdown consistency checks and grep for leak terms
```

`$GNN_HOME=/Volumes/GitVault/Username/ActiveInferenceInstitute/Public/Generalized_Notation_Notation`; the GNN venv Python (3.14.10 with `yaml`, `bs4`, `numpy`, etc.) was used only as an interpreter. No rendered models and no GNN CLI were run.

---

## 2. Live pages and raw snapshots

| Part | URL | Live HTTP | Live bytes / SHA-256 | Archived raw bytes / SHA-256 | Relation |
| --- | --- | ---: | --- | --- | --- |
| 1 | `https://www.a16z.news/p/big-ideas-2027-part-1` | 200 | 326,725 / `f4804f2872b34d4f6b5e49fe68776afd8606a6e5450db0f6f9857bd465ad4612` | 326,725 / `f4804f2872b34d4f6b5e49fe68776afd8606a6e5450db0f6f9857bd465ad4612` | Byte-identical (`cmp` exit 0) |
| 2 | `https://a16z.com/newsletter/big-ideas-2027-part-2/` | 200 | 377,499 / `38a2c65df7238c220798f88c5136c8cc59d43efa21a936379f90ae83cb5b4672` | **377,417 / `aa94bac9aefe3ab9a5ac07adea95a0628c5463f9ca7bd4f8a1cf348c37b01ebd`** | Differs only in line endings: live has 82 CRLF pairs; replacing CRLF→LF yields SHA `aa94bac9…` and byte-identical archived file |

- Both live pages have `datePublished` `2026-12-16` (Part 1 `2026-12-16T15:01:27+00:00`; Part 2 `2026-12-16T16:55:55+00:00`), matching `published: 2026-12-16` in the corpus/manifest. Part 1 also declares `dateModified` 2026-12-19 in meta tags, but its content is byte-identical to the archived snapshot.
- **Manifest mismatch:** `manifest.json` records Part 2 `raw_sha256: 38a2c65…` and `raw_bytes: 377499`, which are the *live CRLF* bytes, not the checked-in LF-normalized raw file (SHA `aa94bac9…`, 377,417 bytes). The committed Git blob is also the LF version (`git show HEAD:corpus/sources/raw/part2.html` → `aa94bac9…`, 377,417 bytes). See ERROR E5.
- Live pages contain no additional or changed contribution headings relative to the archived snapshots (Part 1 identical bytes; Part 2 identical after newline normalization).

---

## 3. Independent count table and heading enumeration

### 3.1 Counts

| Part | Independent heading enumeration (non-contribution headings excluded) | Non-contribution headings seen | Independent ideas | Corpus ideas | Section groups verified (independently placed) |
| --- | --- | --- | ---: | ---: | --- |
| Part 1 | 21 `h4.header-anchor-post` idea headings | 2 `h1` (logo/title), 1 subtitle `h3`, 3 section-banner `h3`, 1 "Ready for more?" `h3`, 3 footer `h4` ("Big Ideas 2026: Part 1", "Big Ideas 2026: Part 2", "Discussion about this post") | 21 | 21 | Intelligence Gets Physical 5 (M01–M05); The Company That Learns 8 (M06–M13); Life, Reengineered 8 (M14–M21) |
| Part 2 | 25 idea `h2` headings | `h2` total 28 = 25 ideas + 1 empty banner `h2` (Trust Under Fire image) + 2 "Expert News by a16z"; 2 more banner images live in `<p>` (The New Founder Class, What We Buy, Watch, and Play) | 25 | 25 | Trust Under Fire 7 (M22–M28); The New Founder Class 8 (M29–M36); What We Buy, Watch, and Play 10 (M37–M46) |
| **Total** | **46 contribution headings** | | **46** | **46** | **21 + 25 = 46; no dropped/duplicated ideas** |

- Part 2 banner placement independently confirmed from raw HTML: Trust Under Fire banner precedes `newsletter-section--3`; The New Founder Class banner sits between section 9 (M28) and section 11 (M29); What We Buy, Watch, and Play banner sits between section 18 (M36) and section 20 (M37).
- Part 2 idea anchors use `#newsletter-section--N` for N ∈ {3–9, 11–18, 20–29} (25 unique ids; each id occurs exactly once in raw HTML). Ids 10 and 19 do not exist in the HTML because those two banners are not wrapped in `newsletter-section` divs; this is not an extraction error.
- Part 1 anchors: all 21 `source_anchor` values match exactly one `data-href` attribute in raw `part1.html`; all use the `/i/229501557/…` pattern.
- Uniqueness/no-duplication: 46 unique `code`, 46 unique `slug`, 46 unique `planned_model_name`, 46 unique anchors, 46 unique titles (also unique after casefold); zero duplicate long paragraphs across ideas.
- Independent parser output: **21 Part 1 + 25 Part 2 = 46** records; section counts Part 1 = 5/8/8, Part 2 = 7/8/10.

### 3.2 Content identity summary

Token-sequence comparison of full article body vs. `corpus/ideas.yaml` paragraphs:

- **42 of 46** ideas match exactly (100% token match; equal word counts) after excluding non-article section-banner headings, figures with no text, and Part 2 contributor bios/related-content blocks. (M05 and M13 differ only if the following `h3` section banner is naively included in the HTML slice: 4 and 2 heading words respectively; their actual article bodies match 384/384 and 251/251 words.)
- **4 of 46** have content defects: **M21** (contaminated with 4 non-article paragraphs, +312 words), **M31** (missing 4 ordered-list items, −57 words), **M33** (missing 4 unordered-list items, −87 words), **M43** (missing 3 unordered-list items, −69 words). See Findings E1–E4.
- No `"About the Contributor"` text leaked into any idea's `paragraphs`; however, M21 leaked footer, legal disclaimer, share UI, related-post embeds, and reader comments.

---

## 4. Per-idea verification table

Columns: **Title ✓** = exact string (including Unicode punctuation) equals independently parsed raw-HTML heading; **Contributors ✓** = exact names and order equal independent parse/byline/bio; **Section ✓** = independently assigned group matches corpus; **Paragraphs** = corpus count / source-body content blocks (p + direct list items); **Words** = corpus `word_count` / source body word count.

| Code | Title (verified against raw HTML) | Title ✓ | Contributors ✓ | Section ✓ | Paragraphs (corpus / source) | Words (corpus / source) | Status |
| --- | --- | :---: | :---: | :---: | --- | --- | --- |
| M01 | Cost down everything | ✓ | ✓ | ✓ | 3 / 3 | 235 / 235 | OK |
| M02 | Superhuman hardware engineering | ✓ | ✓ | ✓ | 3 / 3 | 192 / 192 | OK |
| M03 | Machine ergonomics | ✓ | ✓ | ✓ | 6 / 6 | 251 / 251 | OK |
| M04 | The next killer model use case is physical design | ✓ | ✓ | ✓ | 4 / 4 | 254 / 254 | OK |
| M05 | Bits are the wedge, atoms are the prize | ✓ | ✓ | ✓ | 6 / 6 | 384 / 384 | OK |
| M06 | AI applications will become self-improving harnesses | ✓ | ✓ | ✓ | 3 / 3 | 202 / 202 | OK |
| M07 | Every team operates like engineering | ✓ | ✓ | ✓ | 5 / 5 | 372 / 372 | OK |
| M08 | In 2027, enterprises will take back ownership of their intelligence | ✓ | ✓ | ✓ | 5 / 5 (3 are `li > p`) | 286 / 286 | OK |
| M09 | Human coordination becomes a model capability | ✓ | ✓ | ✓ | 4 / 4 | 345 / 345 | OK |
| M10 | Unlocking multi-enterprise agents | ✓ | ✓ | ✓ | 4 / 4 | 284 / 284 | OK |
| M11 | The agentic watercooler engineers serendipity | ✓ | ✓ | ✓ | 3 / 3 | 179 / 179 | OK |
| M12 | Agents close the gap between people who should know each other | ✓ | ✓ | ✓ | 5 / 5 | 252 / 252 | OK |
| M13 | A swarm will be useful only at the frontier | ✓ | ✓ | ✓ | 4 / 4 | 251 / 251 | OK |
| M14 | Model the scientist, not just the science: AI learns to do R&D | ✓ | ✓ | ✓ | 5 / 5 | 250 / 250 | OK |
| M15 | We’ll see early commercial applications of bio-computing | ✓ | ✓ | ✓ | 4 / 4 | 236 / 236 | OK |
| M16 | Phase ∞: The science + services convergence | ✓ | ✓ | ✓ | 9 / 9 | 354 / 354 | OK |
| M17 | The physical AI revolution | ✓ | ✓ | ✓ | 4 / 4 | 230 / 230 | OK |
| M18 | The brain’s breakout year | ✓ | ✓ | ✓ | 5 / 5 | 450 / 450 | OK |
| M19 | AI will start to see straight to the answer | ✓ | ✓ | ✓ | 4 / 4 | 277 / 277 | OK |
| M20 | AI-assisted mathematical modeling | ✓ | ✓ | ✓ | 2 / 2 | 129 / 129 | OK |
| M21 | Cracks in the scientific paradigm begin to show | ✓ | ✓ | ✓ | **13 / 9** | **613 / 301** | **ERROR (E1)** |
| M22 | The cyber stack (finally) gets rebuilt for efficacy | ✓ | ✓ | ✓ | 6 / 6 | 305 / 305 | OK |
| M23 | AI Safety becomes AI Security | ✓ | ✓ | ✓ | 4 / 4 | 197 / 197 | OK |
| M24 | Security is the New Moat | ✓ | ✓ | ✓ | 2 / 2 | 187 / 187 | OK |
| M25 | The models that broke our software will rebuild it | ✓ | ✓ | ✓ | 4 / 4 | 187 / 187 | OK |
| M26 | Cryptography gets built for change | ✓ | ✓ | ✓ | 4 / 4 | 242 / 242 | OK |
| M27 | AI-native programming changes how we design and verify software (but leave more room for human programmers) | ✓ | ✓ | ✓ | 4 / 4 | 308 / 308 | OK |
| M28 | Making agentic hacking more costly | ✓ | ✓ | ✓ | 3 / 3 | 186 / 186 | OK |
| M29 | The billion $ lemonade stand | ✓ | ✓ | ✓ | 5 / 5 | 242 / 242 | OK |
| M30 | Why specialists will win in AI-native startups | ✓ | ✓ | ✓ | 5 / 5 | 345 / 345 | OK |
| M31 | Build with them, not for them | ✓ | ✓ | ✓ | **8 / 12 (8 p + 4 li)** | **435 / 492** | **ERROR (E2)** |
| M32 | Your agents don’t have skin in the game | ✓ | ✓ | ✓ | 5 / 5 | 243 / 243 | OK |
| M33 | The fundraise becomes a function call | ✓ | ✓ | ✓ | **6 / 10 (6 p + 4 li)** | **227 / 314** | **ERROR (E3)** |
| M34 | Revenue is the new pre-seed | ✓ | ✓ | ✓ | 6 / 6 | 316 / 316 | OK |
| M35 | 2027 will be the year of “DMing the hiring manager" | ✓ | ✓ | ✓ | 5 / 5 | 268 / 268 | OK |
| M36 | The hiring signal is in the edit history | ✓ | ✓ | ✓ | 4 / 4 | 216 / 216 | OK |
| M37 | Experiencemaxxing | ✓ | ✓ | ✓ | 6 / 6 | 211 / 211 | OK |
| M38 | From your imagination to real products almost instantly with AI | ✓ | ✓ | ✓ | 2 / 2 | 142 / 142 | OK |
| M39 | Agents and devices unlock ‘proactive commerce’: buy before you ask | ✓ | ✓ | ✓ | 4 / 4 | 258 / 258 | OK |
| M40 | Mechanism design by agents becomes real | ✓ | ✓ | ✓ | 3 / 3 | 228 / 228 | OK |
| M41 | The rise of the tiny social network | ✓ | ✓ | ✓ | 6 / 6 | 320 / 320 | OK |
| M42 | AI will bring the rest of the offline world online | ✓ | ✓ | ✓ | 3 / 3 | 238 / 238 | OK |
| M43 | Research media as access | ✓ | ✓ | ✓ | **3 / 6 (3 p + 3 li)** | **93 / 162** | **ERROR (E4)** |
| M44 | New media gets old (and that’s a good thing) | ✓ | ✓ | ✓ | 5 / 5 | 322 / 322 | OK |
| M45 | We move from vibe-coding to vibe-crafting | ✓ | ✓ | ✓ | 4 / 4 | 299 / 299 | OK |
| M46 | We’re entering the fourth age of orality | ✓ | ✓ | ✓ | 5 / 5 | 350 / 350 | OK |

**Tally:** 42 OK, 4 ERROR (M21, M31, M33, M43). All 46 titles, all 46 contributor lists/teams, all 46 section placements, all 46 anchors check ✓ against independent raw-HTML parsing.

### 4.1 Attribution details explicitly confirmed

- Part 1 paired contributors: **M08 Angela Strange & James da Costa** → `['Angela Strange', 'James da Costa']`; **M17 Eva Steinman & Daisy Wolf** → `['Eva Steinman', 'Daisy Wolf']` (both split correctly from `&`, teams `Apps` and `Bio + Health`).
- Part 2 paired contributors: **M25 Dan Boneh, Ittai Abraham** → `['Dan Boneh', 'Ittai Abraham']`; **M26 Ittai Abraham, Justin Thaler** → `['Ittai Abraham', 'Justin Thaler']` (both match byline and bio card names; team `Frontier`).
- All other Part 1 contributors/teams match heading `<contributor>, <team>: <title>` splits. All other Part 2 contributors match `<strong>` byline and bio-card names.
- **Part 2 team labels vs contributor bios:** 24 of 25 team labels have direct keyword support in the article's contributor bio text (M28's bio card lacks `data-author-url` but its bio text — "is a security engineer for a16z Frontier" — is present in raw HTML). Exception: **M24** (`Joel de la Garza`, labelled `Frontier`) — his bio says "is a partner focused on information security related investments and other chaos adjacent businesses." and names no team. See WARNING W2.

### 4.2 Titles and Unicode punctuation

All titles match the raw HTML heading text exactly, including non-ASCII punctuation. Non-ASCII title characters found: `’` U+2019 (M15, M18, M32, M44, M46, and M39), `∞` U+221E (M16), `“` U+201C (M35), `‘` U+2018 (M39), and `ã` in contributor `Jess Leão` (M01). The M35 title is `2027 will be the year of “DMing the hiring manager"` — curly opening quote, **straight closing quote**, exactly as in the source `<h2>2027 will be the year of &ldquo;DMing the hiring manager"</h2>`; this is not an extraction error and should not be “fixed” (see NOTE N1).

---

## 5. Manifest, hashes, plan fields, and markdown archives

### 5.1 Manifest SHA-256 and byte counts

| Source | Manifest `raw_sha256` | Actual archived raw SHA-256 | Manifest `raw_bytes` | Actual raw bytes | Result |
| --- | --- | --- | ---: | ---: | --- |
| `corpus/sources/raw/part1.html` | `f4804f2872…465ad4612` | `f4804f2872…465ad4612` | 326,725 | 326,725 | MATCH |
| `corpus/sources/raw/part2.html` | `38a2c65df7…cb5b4672` | **`aa94bac9ae…c37b01ebd`** | 377,499 | **377,417** | **MISMATCH (E5)** |

The manifest Part 2 digest/size equals the live HTTP body with CRLF line endings; the checked-in file is LF-normalized (82 CRLF→LF bytes removed, text identical). The same stale manifest object is embedded in `corpus/ideas.yaml` and `corpus/ideas.json` (`manifest.json == yaml manifest` and `ideas.json == ideas.yaml` were verified true, so all three carry the same mismatch).

### 5.2 Frozen plan fields (uniqueness and sanity)

- `code`: M01–M46 sequential; 46 unique; `number` 1–46 sequential; `part` ordering 21×Part 1 + 25×Part 2.
- `slug`: 46 unique, all lowercase hyphenated (`^[a-z0-9]+(?:-[a-z0-9]+)*$`), max length 34 (`ai-native-programming-verification`).
- `planned_model_name`: 46 unique, max length 38 (`Verifiable Cross-Enterprise Delegation`); no collisions.
- Titles all unique (casefold too); no duplicate long paragraphs across ideas.
- Batches A–H partition all 46 codes exactly once (A–G six each, H four); every idea's `batch` field matches manifest. No missing/overlapping codes.
- Title sanity: every planned model name is recognizably tied to its idea title/mechanism (spot-checked all 46). Names for M09 (“Coordination-Aware Change Agent”) and M18 (“Brain-Interface Translation Cycle”) are somewhat narrower than their broad titles but still within the essays' scope; no correction required, noted only for transparency.
- Metadata consistency: every idea has `source_url` matching its part, `published: 2026-12-16`, `retrieved: 2026-12-24`, and arithmetic `word_count == sum(len(p.split()) for p in paragraphs)`. (For M21/M31/M33/M43 the arithmetic matches the defective paragraph lists.)

### 5.3 Clean markdown archives

Parsed both markdown archives and compared every one of the 46 idea blocks against `corpus/ideas.yaml`:

- Part 1 archive: 21 idea sections in order M01–M21; 3 `##` section groups; titles, italic bylines (including team suffix), and body text match `corpus/ideas.yaml` after whitespace normalization.
- Part 2 archive: 25 idea sections in order M22–M46; 3 `##` section groups; titles, bylines, and body text match `corpus/ideas.yaml` after whitespace normalization.
- **Consequence:** the clean markdown archives are exact derivatives of the corpus and therefore inherit E1–E4: Part 1 markdown includes M21's leaked footer/disclaimer/comments (around lines 294–335 of `part1_big_ideas_2027.md`); Part 2 markdown omits the M31, M33, and M43 bullet lists while retaining the lead-in sentences ending in colons. They must be regenerated after fixing `corpus/ideas.yaml` / the extractor.
- Formatting note: M41's stored paragraph 0 contains two visual paragraphs separated by `\n\n` (from `<br/><br/>` in a single `<p>`), so the markdown archive renders M41 as 7 visual paragraphs while `ideas.yaml` stores 6 paragraphs. M08 paragraphs retain single newlines from `<br/>`. Not content loss.

---

## 6. Findings

### 6.1 ERROR — must be corrected

#### E1 — M21 contains leaked footer, legal, share UI, and comment text (4 extra paragraphs, +312 words)

**Evidence:** `corpus/ideas.yaml` M21 has 13 paragraphs and `word_count: 613`; the actual article body in raw `part1.html` has 9 `<p>` elements (ending with “…could open the way to technologies even more transformative than the semiconductor.”) and 301 words. The 4 extra paragraphs are:

- `paragraphs[9]` — begins `"Big Ideas 2026: Part 1\na16z New Media\n·\nDecember 9, 2025\n\nRead full story\n\nBig Ideas 2026: Part 2… Subscribe… This newsletter is provided for informational purposes only… unsubscribe immediately."` (193 words; related-post embeds + subscribe widget + legal disclaimer)
- `paragraphs[10]` — `"314\n\n15\n39\n\nShare\n\nDiscussion about this post\nComments Restacks\n\nStefan Furcoi\n\nDec 16\n\nHad to read this twice, so much to take from this article"` (26 words; share counts + comments header + first comment)
- `paragraphs[11]` — `"Thank you for posting Maggie"` (5 words; reply comment)
- `paragraphs[12]` — `"Like (1)\nReply\n\nSheri Hinish\n\n1d\n\nSupply chains may test Christian Crowley's verifiable delegation early…"` (88 words; second comment)

**Root cause:** In `scripts/extract_corpus.py::extract_part1()`, the last idea's block runs to the end of the file: the footer `<h4>` elements ("Big Ideas 2026…", "Discussion about this post") do not have `class="header-anchor-post"` so they are not tokens/break markers, and Part 1 has no `"About the Contributor"` marker, so `paragraphs(block)` captures every later `<p>` (related embeds, subscribe widget, disclaimer, share, comments). This also polluted `corpus/ideas.json`, `corpus/ideas.yaml`, and Part 1 clean markdown.

**Exact correction:**
1. In `corpus/ideas.yaml` (and mirror `corpus/ideas.json`), replace M21 `paragraphs` with the first 9 paragraphs only (drop indices 9–12 above) and set `word_count: 301`.
2. Fix the extractor so the final Part 1 idea's block ends at the article boundary — e.g., truncate at `<div class="digestPostEmbed` / `subscribe-widget` / `post-ufi` (before related embeds and footer) rather than EOF; then regenerate all corpus artifacts and both markdown archives.
3. Regenerate `corpus/sources/part1_big_ideas_2027.md` to remove the leaked footer/comments.

#### E2 — M31 missing 4 ordered-list risk items (−57 words)

**Evidence:** After M31 `paragraphs[4]` (`"The design-partner-first approach has real risks. Watch for these four:"`), raw `part2.html` contains an `<ol>` with four `<li>` items that are absent from `corpus/ideas.yaml` because the extractor only collects `<p>` tags (unlike Part 1's M08, these `<li>` elements do not wrap `<p>`). Corpus has 8 paragraphs / 435 words; source body has 8 `<p>` + 4 `<li>` = 12 blocks / 492 words.

**Exact correction:** Insert these four items (in order) immediately after M31 paragraph index 4 (as paragraphs, or preserve list semantics), then set `word_count: 492` (and paragraph count 12):
1. `The loudest design partner quietly takes over your roadmap.`
2. `Too much one-off custom work leaves you with a tool nobody else wants.`
3. `Friendly partners who give generous feedback but never sign a contract.`
4. `A Fortune 500 partner that brings credibility, along with a long procurement cycle and a security review that can eat a quarter or two.`

#### E3 — M33 missing 4 workflow bullet items (−87 words)

**Evidence:** After M33 `paragraphs[3]` (`"Here’s the future workflow:"`), raw `part2.html` has a `<ul>` of four `<li>` items not captured. Corpus: 6 paragraphs / 227 words; source body: 6 `<p>` + 4 `<li>` = 10 blocks / 314 words.

**Exact correction:** Insert these four items (in order) immediately after M33 paragraph index 3, then set `word_count: 314` (and paragraph count 10):
1. `Discover: the investor describes the company she wants in a sentence and agents find it in repos, hiring pages and customer reviews before any database does.`
2. `Verify: the founder connects billing, bank and cap table once, and nobody asks whether the number is true.`
3. `Stage: a first believer, a seed lead and a multistage fund see the same company the same day and each take the piece they are built for.`
4. `Close: a standard term sheet, a SAFE that chases its own signature, a person who signs.`

#### E4 — M43 missing 3 benefit bullet items (−69 words)

**Evidence:** After M43 `paragraphs[1]` (`"Creating media that helps research labs with science communication and the distribution of their research could have a lot of benefits:"`), raw `part2.html` has a `<ul>` of three `<li>` items not captured. Corpus: 3 paragraphs / 93 words; source body: 3 `<p>` + 3 `<li>` = 6 blocks / 162 words.

**Exact correction:** Insert these three items (in order) immediately after M43 paragraph index 1, then set `word_count: 162` (and paragraph count 6):
1. `Catching spinouts early (e.g., Tutor Intelligence out of MIT CSAIL, many spinouts from the Fluid Interfaces group at MIT Media Lab)`
2. `Building relationships early to scout emerging talent from BAIR, SAIL, the Baker Lab, etc., whether to fund them or place them at a portco. It could be especially relevant if the next big waves are in bio and physical AI.`
3. `Build goodwill that attaches to the a16z brand.`

**Shared extractor fix for E2–E4:** Update the paragraph extractor to include direct list items (`<li>` text) in document order for article blocks, while avoiding double-counting `<li><p>` structures (as in M08, where the nested `<p>` text is already captured). Regenerate `ideas.yaml`, `ideas.json`, and both clean markdown archives.

#### E5 — Manifest raw SHA-256 and byte size for Part 2 do not match the archived raw file

**Evidence:** `corpus/manifest.json` (and the same manifest copied into `corpus/ideas.yaml` and `corpus/ideas.json`) says for `corpus/sources/raw/part2.html`: `raw_sha256 = 38a2c65df7238c220798f88c5136c8cc59d43efa21a936379f90ae83cb5b4672`, `raw_bytes = 377499`. Actual checked-in file (and Git HEAD blob): SHA-256 `aa94bac9aefe3ab9a5ac07adea95a0628c5463f9ca7bd4f8a1cf348c37b01ebd`, 377,417 bytes. The manifest values exactly match the live fetched Part 2 page (377,499 bytes with 82 CRLF pairs); LF-normalizing that live page gives the committed raw file byte-for-byte (`aa94bac9…`). Part 1 manifest values match both live and archived file.

**Exact correction (pick one, then regenerate manifest consistently in all three files):**
- Preferred: update `sources[1].raw_sha256` to `aa94bac9aefe3ab9a5ac07adea95a0628c5463f9ca7bd4f8a1cf348c37b01ebd` and `raw_bytes` to `377417`, and note that the archived snapshot is LF-normalized (live HTTP body was 377,499 bytes / SHA `38a2c65d…`). Because `scripts/extract_corpus.py` hashes the raw file, rerunning it after fixing the extractor will naturally produce these values.
- Alternative: restore `corpus/sources/raw/part2.html` to its original CRLF bytes (377,499 bytes, SHA `38a2c65d…`) so the archived snapshot matches the manifest and live HTTP bytes.

### 6.2 WARNING — should be corrected / clarified

#### W1 — `call_to_builders` false negatives for M30 and M31

**Evidence:** The expected true flags (`M17`, `M29`, `M32`, `M41`) are all `true` and are genuine explicit calls to builders; no false positives were found. However, two additional contributions contain explicit builder calls that are flagged `false`:

- **M30** (`Why specialists will win in AI-native startups`), last paragraph: `"If you’re building a team of spiky — dare I say, unemployable — specialists that were grown in a lab for the problem space you’re tackling, the speedrun team would love to meet you!"`
- **M31** (`Build with them, not for them`), last paragraph: `"If you’re building with your customers instead of for them, the speedrun team would love to meet you!"`

`scripts/extract_corpus.py::call_to_builders()` matches only `we[’']d love to (talk|meet|hear)` or `if you[’']re (building|working on)[^.]*we[’']d love`; it misses `"the speedrun team would love to meet you!"` (no `we'd`, and `would` instead of `we'd`).

**Exact correction:** Set `call_to_builders: true` for M30 and M31 in `corpus/ideas.yaml` / `corpus/ideas.json` (and update the prefilled metadata in their `section.yaml` skeletons if frozen metadata is expected to mirror the corpus), and broaden the regex, e.g. to match `(?:we[’']d|(?:the\s+)?[A-Za-z ]*team would)\s+love\s+to\s+(?:talk|meet|hear)` plus the existing “if you’re building/working on …” pattern. Total explicit calls in the corpus: **6** (M17, M29, M30, M31, M32, M41). M35’s `"have candidates DM them personally"` is a hiring prediction, not a call to builders; no other explicit call was found.

#### W2 — M24 contributor team label is not stated in the article bio

**Evidence:** `corpus/ideas.yaml` M24 (`Security is the New Moat`, `Joel de la Garza`) has `contributor_team: Frontier`, but the article’s contributor bio reads: `"is a partner focused on information security related investments and other chaos adjacent businesses."` No team name appears. `corpus/manifest.json` notes `"Part 2 contributor team labels are read from contributor bios in the article."` All other 24 Part 2 team labels are keyword-supported by their bio text (including M28, whose bio card lacks `data-author-url` but says “for a16z Frontier”).

**Correction/clarification:** Confirm `Frontier` against an external a16z author page or soften/document the provenance note; at minimum, the manifest claim that all Part 2 team labels come from article bios is inaccurate for M24.

### 6.3 NOTE — nuances without unit-count changes

- **N1 — Source-faithful mixed quote in M35.** The title ends `…“DMing the hiring manager"` with a curly opening quote and straight closing quote, exactly matching the raw `<h2>`. Raw HTML’s `data-toc-header` attribute is itself truncated at that straight quote (`2027 will be the year of &ldquo;DMing the hiring manager`); the corpus title is taken from the `<h2>` and is correct. Do not normalize it as a typo.
- **N2 — Embedded sub-ideas / multiple threads within one heading (no unit-count change recommended).** Treating one heading as one unit is structurally sound (46 headings), but authors of several entries should know these essays contain multiple distinct sub-threads rather than one single mechanism: **M18** (optogenetics/chemogenetics, brain-shuttle genetic medicines, implanted BCIs, noninvasive BCIs and silent speech), **M25** (fix/rewrite, formal specs + proofs, isolation for critical infrastructure), **M26** (three cryptography design principles: margins, agility, defense in depth, plus hardware agility), **M27** (formal verification, reusable spec libraries/open-source reuse, human programmer role), **M29** (several example product categories for student founders), **M34** (traction-only screening vs. pre-revenue team track, plus investor selection), **M37** (games, serial stories, characters, co-presence), **M39** (device data capture → proactive commerce → merchant adaptation), **M23** (agent containment/testing, model security, monitoring), **M08** (three enterprise opportunities — already captured as items/paragraphs), **M16** (three “●” bullets embedded as paragraphs). These are one contribution each and should remain one code/unit, but models should not silently pick a single sub-thread as if it were the whole essay. Explicit calls to builders: M17, M29, M30, M31, M32, M41 (see W1); M30/M31 are the only calls currently unflagged.
- **N3 — Paragraph segmentation/encoding quirks.** M08 has bullet items encoded as `<li><p>…</p></li>`; the extractor captured their inner `<p>` as paragraphs 1–3 (content complete, 5 paragraphs total) — a different DOM pattern from the Part 2 `<li>`-only lists that were dropped. M08 paragraphs 0 and 4 contain `\n` soft breaks from `<br/>`. M16 paragraphs 3–5 begin with literal `● ` (bullet glyphs inside `<p>`), captured correctly. M41 paragraph 0 contains two visual paragraphs separated by `\n\n` inside one `<p>` via `<br/><br/>`; its content is complete (6 stored paragraphs), but markdown rendering shows an extra blank-line split. These are not content errors.
- **N4 — Figures/images.** Raw HTML has one `<figure>` in each of M05, M13, and M21 containing images only, with **no `<figcaption>` text** and empty/absent caption nodes; no article text is missing from the paragraph corpus because of them. Image alt text is not transcribed (not part of the prose corpus).
- **N5 — Clean markdown archives are derived, not independent.** They match `corpus/ideas.yaml` for all 46 titles, bylines, and bodies, so they cannot be used as an independent check of source completeness and currently reproduce E1–E4.
- **N6 — Section/heading structure.** Part 1 has exactly 3 section-banner `<h3>`s (Intelligence Gets Physical; The Company That Learns; Life, Reengineered) and 21 idea `<h4 class="header-anchor-post">`s; footer `<h4>`s ("Big Ideas 2026: Part 1", "Big Ideas 2026: Part 2", "Discussion about this post") are not contributions and were excluded. Part 2 has no in-idea subheadings; the only non-idea `<h2>`s are the empty Trust Under Fire banner `<h2>` and two `"Expert News by a16z"` sidebar items. Part 2’s two other banner images are inside `<p>` tags; all three banners were independently detected and map to the required section ranges.
- **N7 — Plan field sanity.** Codes, slugs, planned model names, and batches are all unique/complete and aligned with titles; M09 and M18 names are narrower than their titles but plausible frozen labels (no change requested).
- **N8 — Live snapshot provenance.** Part 1 archived HTML is byte-identical to today’s live page. Part 2 archived HTML equals today’s live page after CRLF→LF normalization; only line endings differ (see E5 for the manifest consequence). Both live pages retain published date 2026-12-16.

---

## 7. Final verdict

**FAIL.**

- **Structure/count/order/attribution:** PASS — 46 unique contribution headings independently enumerated as 21 Part 1 + 25 Part 2; exact publication order; exact section groups (5/8/8 and 7/8/10); all titles (including Unicode punctuation), contributors (including all four paired bylines), anchors, codes, slugs, planned model names, and batches verified correct.
- **Corpus fidelity:** FAIL — 42/46 idea bodies match the raw article body exactly, but **M21** is contaminated with 4 non-article paragraphs (+312 words, footer/legal/share/comments), and **M31**, **M33**, **M43** are missing embedded list content (−57, −87, −69 words respectively). Clean markdown archives inherit these four defects.
- **Metadata/provenance:** FAIL — manifest Part 2 raw SHA-256/byte count matches the live CRLF body, not the committed LF-normalized raw snapshot (E5). `call_to_builders` misses explicit builder calls in M30 and M31 (W1); M24’s team label is not supported by its article bio (W2).

**Required before corpus can be considered frozen/correct:** apply E1–E4 to `corpus/ideas.yaml` / `corpus/ideas.json` (and the extraction logic so regeneration is reproducible), fix M21 boundary handling and list-item extraction, apply E5 to the manifest in all three manifest copies (or restore raw CRLF bytes), regenerate both clean markdown archives, set `call_to_builders` for M30/M31, and clarify M24’s team provenance. No corpus files were edited by this audit; only this report was added.
