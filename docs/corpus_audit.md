# Independent Corpus Audit — a16z Big Ideas 2027 (Parts 1 and 2)

**Audit date:** 2026-12-24
**Auditor role:** independent adversarial verification sub-agent (corpus only)
**Repository:** `gnn-a16z-2027`
**Initial audit base:** `fcead38` (verdict: FAIL — 5 errors, 2 warnings)
**Current audited main tip:** `7f0dd0605476cc8b26652ed24a6a4ff4405b28dd` ("Merge GNN evidence pipeline"), which contains all corpus fix commits on top of the initial base: `31bcfea` ("Fix corpus extraction for list items and trim post-article furniture"), `5b0a901` ("Normalize raw snapshot digests in corpus manifest"), `d30d4b2` ("Correct call-to-builder flags for M30/M31 and M24 team label"), plus `9421b3a` (`.gitattributes` line-ending normalization) and `7f0dd06`. Re-audited after merging `main` into branch `t3/audit-corpus-completeness-and` (latest merge commit `9ab42c0ac7a384ab8b453df5557ff67b074f7ad4`; merges were clean).
**Scope:** `corpus/` (raw HTML snapshots, `ideas.yaml`, `ideas.json`, `manifest.json`, clean markdown archives) and the frozen study plan. No files in `corpus/`, `scripts/`, `ideas/`, `src/`, or `schema/` were modified by this audit. The only file created/updated by this audit is this document.

**FINAL VERDICT: PASS**

All five ERROR findings (E1–E5) and both WARNING findings (W1–W2) from the initial audit are resolved and independently re-verified on the current tip. All **46 of 46** contribution bodies match the article text exactly (paragraph counts and word counts), raw snapshot SHA-256/byte-size checks match the manifest, `call_to_builders` is true for the complete set of six explicit calls (M17, M29, M30, M31, M32, M41), and M24's descriptive `contributor_team` label (`Information Security`) is documented in the manifest note. There are no remaining errors or warnings; the remaining NOTEs are non-blocking source/format nuances.

---

## 1. Scope, method, and commands

### 1.1 What was checked

1. **Live pages vs. archived raw HTML vs. corpus.** Re-fetched both live URLs with a browser User-Agent, compared byte hashes and content against `corpus/sources/raw/*.html`, and compared parsed structure against `corpus/ideas.yaml`.
2. **Independent heading enumeration.** Wrote a throwaway BeautifulSoup parser (in `/private/var/folders/vc/rgmbpjpj0dbg61vr54xjskc80000gn/T/opencode/corpus_audit/`, not in the repo) that does **not** import or reuse `scripts/extract_corpus.py`. It enumerates every heading in both raw HTML files, extracts idea title/contributors/section/anchor/paragraphs from scratch, and independently places Part 2 section banners.
3. **Content completeness.** Compared the normalized token sequence of every idea's *full article-body region* (all `p`, `li`, `ol`/`ul`, `blockquote`, figure/caption content, excluding byline, contributor bio, related-post embeds, subscribe widgets, and comments) against the concatenated `paragraphs` in `corpus/ideas.yaml` using `difflib.SequenceMatcher` over whitespace tokens.
4. **Metadata checks.** Unicode titles (codepoint-level), contributor names and teams (including contributor bios in Part 2), anchors (existence/count in raw HTML), `call_to_builders`, source URLs/dates, `word_count` arithmetic, section grouping, batch partitions, and plan-field uniqueness.
5. **Plan sanity.** Checked uniqueness and title alignment of codes, slugs, `planned_model_name`, and batches.
6. **Clean markdown archives.** Parsed `corpus/sources/part1_big_ideas_2027.md` and `part2_big_ideas_2027.md` and compared every section heading, idea title, byline, and body against `corpus/ideas.yaml`.
7. **SHA-256 / sizes.** Computed actual SHA-256 and byte sizes of raw files and compared with `corpus/manifest.json`, `corpus/ideas.yaml`, and `corpus/ideas.json`.
8. **Re-audit after fixes.** Merged `main` cleanly into the audit branch twice (through `9421b3a` and then through `7f0dd06`/`d30d4b2`), re-ran the independent parser and full-body token coverage checker, re-verified raw hashes/sizes and manifest consistency (`manifest.json == ideas.yaml manifest`, `ideas.json == ideas.yaml`), re-checked M21/M31/M33/M43, markdown archives (including the updated M24 byline), leakage keywords, `call_to_builders` (now true for M17/M29/M30/M31/M32/M41), and contributor teams; ran `tests/test_corpus.py` (9 passed).

### 1.2 What was not checked

- GNN model quality, `section.yaml` content beyond frozen metadata, schema validation, PyMDP execution, or manuscript claims were outside this corpus-only audit.
- `tests/test_corpus.py` was run as an auxiliary read-only check (9 passed); the primary evidence is the independent parser/coverage scripts described above.

### 1.3 Commands and probes run

```sh
git rev-parse --show-toplevel          # confirmed isolated worktree root
git branch --show-current              # t3/audit-corpus-completeness-and
git rev-parse main HEAD                # main 7f0dd06; branch merge 9ab42c0
git merge main                         # clean merge, no conflicts (run for 9421b3a then 7f0dd06)

# Live fetch (HTTP 200 for both)
curl -sSL -A "Mozilla/5.0 ... Chrome/131.0 Safari/537.36" \
  -o "$TD/live_part1.html" "https://www.a16z.news/p/big-ideas-2027-part-1"
curl -sSL -A "Mozilla/5.0 ... Chrome/131.0 Safari/537.36" \
  -o "$TD/live_part2.html" "https://a16z.com/newsletter/big-ideas-2027-part-2/"

shasum -a 256 corpus/sources/raw/part1.html corpus/sources/raw/part2.html \
  "$TD/live_part1.html" "$TD/live_part2.html"
cmp corpus/sources/raw/part1.html "$TD/live_part1.html"

# Throwaway audit scripts (outside repo), run with the GNN venv Python:
"$GNN_HOME/.venv/bin/python" "$TD/independent_parse.py" "$PWD/corpus/sources/raw"
"$GNN_HOME/.venv/bin/python" "$TD/coverage_check.py" "$PWD"
PYTHONPATH=src "$GNN_HOME/.venv/bin/python" -m pytest tests/test_corpus.py -q
# plus YAML/JSON/markdown consistency checks and grep for leak terms
```

`$GNN_HOME=/Volumes/GitVault/Username/ActiveInferenceInstitute/Public/Generalized_Notation_Notation`; the GNN venv Python (3.14.10 with `yaml`, `bs4`, `numpy`, etc.) was used only as an interpreter. No rendered models and no GNN CLI were run.

---

## 2. Live pages and raw snapshots

| Part | URL | Live HTTP | Live bytes / SHA-256 | Archived raw bytes / SHA-256 | Relation |
| --- | --- | ---: | --- | --- | --- |
| 1 | `https://www.a16z.news/p/big-ideas-2027-part-1` | 200 | 326,725 / `f4804f2872b34d4f6b5e49fe68776afd8606a6e5450db0f6f9857bd465ad4612` | 326,725 / `f4804f2872b34d4f6b5e49fe68776afd8606a6e5450db0f6f9857bd465ad4612` | Byte-identical (`cmp` exit 0) |
| 2 | `https://a16z.com/newsletter/big-ideas-2027-part-2/` | 200 | 377,499 / `38a2c65df7238c220798f88c5136c8cc59d43efa21a936379f90ae83cb5b4672` | 377,417 / `aa94bac9aefe3ab9a5ac07adea95a0628c5463f9ca7bd4f8a1cf348c37b01ebd` | Differs only in line endings: live has 82 CRLF pairs; replacing CRLF→LF yields SHA `aa94bac9…` and byte-identical archived file |

- Both live pages have `datePublished` `2026-12-16` (Part 1 `2026-12-16T15:01:27+00:00`; Part 2 `2026-12-16T16:55:55+00:00`), matching `published: 2026-12-16` in the corpus/manifest. Part 1 also declares `dateModified` 2026-12-19 in meta tags, but its content is byte-identical to the archived snapshot.
- **Manifest now matches the archived files:** `manifest.json`, the manifest embedded in `ideas.yaml`, and `ideas.json` all record Part 2 `raw_sha256: aa94bac9…` and `raw_bytes: 377417`, matching the committed LF-normalized snapshot, with an explanatory `notes` field that the live fetch used CRLF line endings (377,499 bytes) and should be normalized CRLF→LF before hashing. `scripts/extract_corpus.py` normalizes CRLF to LF before hashing. Part 1 records `f4804f28…` / 326,725 bytes, matching both live and archived bytes. (Initial-audit E5 is resolved; see §6.1.)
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
- Independent parser output on the current raw files: **21 Part 1 + 25 Part 2 = 46** records; metadata mismatches vs corpus = **0**; section counts Part 1 = 5/8/8, Part 2 = 7/8/10.

### 3.2 Content identity summary

Token-sequence comparison of full article body vs. `corpus/ideas.yaml` paragraphs on the current tip:

- **46 of 46** ideas match exactly: 100% token match, zero missing tokens, zero extra tokens, and equal body word counts. (The coverage tool flags M05 and M13 only because its naive HTML slice includes the next `h3` section-banner heading — 4 and 2 heading words respectively; excluding the section banner, their article bodies match 384/384 and 251/251 words. All 46 pass with the section banner excluded.)
- **M21, M31, M33, M43** now match their source bodies exactly (details in §6.1): 9 paragraphs/301 words, 12 paragraphs/492 words, 10 paragraphs/314 words, and 6 paragraphs/162 words respectively.
- Leakage scan across all idea paragraphs for `About the Contributor`, `Discussion about this post`, `Read full story`, `Subscribe`, `Comments Restacks`, `More From this Contributor`, and `Big Ideas 2026`: **zero hits** in all 46 ideas.
- No `"About the Contributor"` bio text leaked into any idea's `paragraphs`.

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
| M21 | Cracks in the scientific paradigm begin to show | ✓ | ✓ | ✓ | 9 / 9 | 301 / 301 | OK (E1 resolved) |
| M22 | The cyber stack (finally) gets rebuilt for efficacy | ✓ | ✓ | ✓ | 6 / 6 | 305 / 305 | OK |
| M23 | AI Safety becomes AI Security | ✓ | ✓ | ✓ | 4 / 4 | 197 / 197 | OK |
| M24 | Security is the New Moat | ✓ | ✓ | ✓ | 2 / 2 | 187 / 187 | OK |
| M25 | The models that broke our software will rebuild it | ✓ | ✓ | ✓ | 4 / 4 | 187 / 187 | OK |
| M26 | Cryptography gets built for change | ✓ | ✓ | ✓ | 4 / 4 | 242 / 242 | OK |
| M27 | AI-native programming changes how we design and verify software (but leave more room for human programmers) | ✓ | ✓ | ✓ | 4 / 4 | 308 / 308 | OK |
| M28 | Making agentic hacking more costly | ✓ | ✓ | ✓ | 3 / 3 | 186 / 186 | OK |
| M29 | The billion $ lemonade stand | ✓ | ✓ | ✓ | 5 / 5 | 242 / 242 | OK |
| M30 | Why specialists will win in AI-native startups | ✓ | ✓ | ✓ | 5 / 5 | 345 / 345 | OK |
| M31 | Build with them, not for them | ✓ | ✓ | ✓ | 12 / 12 (8 p + 4 li) | 492 / 492 | OK (E2 resolved) |
| M32 | Your agents don’t have skin in the game | ✓ | ✓ | ✓ | 5 / 5 | 243 / 243 | OK |
| M33 | The fundraise becomes a function call | ✓ | ✓ | ✓ | 10 / 10 (6 p + 4 li) | 314 / 314 | OK (E3 resolved) |
| M34 | Revenue is the new pre-seed | ✓ | ✓ | ✓ | 6 / 6 | 316 / 316 | OK |
| M35 | 2027 will be the year of “DMing the hiring manager" | ✓ | ✓ | ✓ | 5 / 5 | 268 / 268 | OK |
| M36 | The hiring signal is in the edit history | ✓ | ✓ | ✓ | 4 / 4 | 216 / 216 | OK |
| M37 | Experiencemaxxing | ✓ | ✓ | ✓ | 6 / 6 | 211 / 211 | OK |
| M38 | From your imagination to real products almost instantly with AI | ✓ | ✓ | ✓ | 2 / 2 | 142 / 142 | OK |
| M39 | Agents and devices unlock ‘proactive commerce’: buy before you ask | ✓ | ✓ | ✓ | 4 / 4 | 258 / 258 | OK |
| M40 | Mechanism design by agents becomes real | ✓ | ✓ | ✓ | 3 / 3 | 228 / 228 | OK |
| M41 | The rise of the tiny social network | ✓ | ✓ | ✓ | 6 / 6 | 320 / 320 | OK |
| M42 | AI will bring the rest of the offline world online | ✓ | ✓ | ✓ | 3 / 3 | 238 / 238 | OK |
| M43 | Research media as access | ✓ | ✓ | ✓ | 6 / 6 (3 p + 3 li) | 162 / 162 | OK (E4 resolved) |
| M44 | New media gets old (and that’s a good thing) | ✓ | ✓ | ✓ | 5 / 5 | 322 / 322 | OK |
| M45 | We move from vibe-coding to vibe-crafting | ✓ | ✓ | ✓ | 4 / 4 | 299 / 299 | OK |
| M46 | We’re entering the fourth age of orality | ✓ | ✓ | ✓ | 5 / 5 | 350 / 350 | OK |

**Tally:** **46 OK, 0 ERROR.** All 46 titles, all 46 contributor lists/teams, all 46 section placements, and all 46 anchors check ✓ against independent raw-HTML parsing.

### 4.1 Attribution details explicitly confirmed

- Part 1 paired contributors: **M08 Angela Strange & James da Costa** → `['Angela Strange', 'James da Costa']`; **M17 Eva Steinman & Daisy Wolf** → `['Eva Steinman', 'Daisy Wolf']` (both split correctly from `&`, teams `Apps` and `Bio + Health`).
- Part 2 paired contributors: **M25 Dan Boneh, Ittai Abraham** → `['Dan Boneh', 'Ittai Abraham']`; **M26 Ittai Abraham, Justin Thaler** → `['Ittai Abraham', 'Justin Thaler']` (both match byline and bio card names; team `Frontier`).
- All other Part 1 contributors/teams match heading `<contributor>, <team>: <title>` splits. All other Part 2 contributors match `<strong>` byline and bio-card names.
- **Part 2 team labels vs contributor bios:** All Part 2 labels are now consistent with the article bios and the documented label rule. 24 of 25 team labels have direct keyword support in the contributor bio text (M28's bio card lacks `data-author-url` but its bio text — "is a security engineer for a16z Frontier" — is present in raw HTML). For **M24** (`Joel de la Garza`), the bio says "is a partner focused on information security related investments and other chaos adjacent businesses." and names no team; the corpus now uses the descriptive label **`Information Security`** and the manifest note explicitly states that M24's bio names information security but no team, so a descriptive practice label is used (W2 resolved; the Part 2 markdown byline was regenerated to match).

### 4.2 Titles and Unicode punctuation

All titles match the raw HTML heading text exactly, including non-ASCII punctuation. Non-ASCII title characters found: `’` U+2019 (M15, M18, M32, M44, M46, and M39), `∞` U+221E (M16), `“` U+201C (M35), `‘` U+2018 (M39), and `ã` in contributor `Jess Leão` (M01). The M35 title is `2027 will be the year of “DMing the hiring manager"` — curly opening quote, **straight closing quote**, exactly as in the source `<h2>2027 will be the year of &ldquo;DMing the hiring manager"</h2>`; this is not an extraction error and should not be “fixed” (see NOTE N1).

---

## 5. Manifest, hashes, plan fields, and markdown archives

### 5.1 Manifest SHA-256 and byte counts (current tip)

| Source | Manifest `raw_sha256` | Actual archived raw SHA-256 | Manifest `raw_bytes` | Actual raw bytes | Result |
| --- | --- | --- | ---: | ---: | --- |
| `corpus/sources/raw/part1.html` | `f4804f2872b34d4f6b5e49fe68776afd8606a6e5450db0f6f9857bd465ad4612` | `f4804f2872b34d4f6b5e49fe68776afd8606a6e5450db0f6f9857bd465ad4612` | 326,725 | 326,725 | **MATCH** |
| `corpus/sources/raw/part2.html` | `aa94bac9aefe3ab9a5ac07adea95a0628c5463f9ca7bd4f8a1cf348c37b01ebd` | `aa94bac9aefe3ab9a5ac07adea95a0628c5463f9ca7bd4f8a1cf348c37b01ebd` | 377,417 | 377,417 | **MATCH** |

- `manifest.json == manifest embedded in ideas.yaml` → **True**; `ideas.json == ideas.yaml` → **True**.
- Manifest Part 2 now carries `notes`: `"Committed snapshot is LF-normalized; the live fetch used CRLF line endings (377,499 bytes). Normalize CRLF to LF before hashing."` This matches the actual relation between live HTTP bytes (377,499, SHA `38a2c65d…`) and the committed LF snapshot (377,417, SHA `aa94bac9…`). `scripts/extract_corpus.py` normalizes CRLF→LF before hashing. Initial-audit E5 is resolved.

### 5.2 Frozen plan fields (uniqueness and sanity)

- `code`: M01–M46 sequential; 46 unique; `number` 1–46 sequential; `part` ordering 21×Part 1 + 25×Part 2.
- `slug`: 46 unique, all lowercase hyphenated (`^[a-z0-9]+(?:-[a-z0-9]+)*$`), max length 34 (`ai-native-programming-verification`).
- `planned_model_name`: 46 unique, max length 38 (`Verifiable Cross-Enterprise Delegation`); no collisions.
- Titles all unique (casefold too); no duplicate long paragraphs across ideas.
- Batches A–H partition all 46 codes exactly once (A–G six each, H four); every idea's `batch` field matches manifest. No missing/overlapping codes.
- Title sanity: every planned model name is recognizably tied to its idea title/mechanism (spot-checked all 46). Names for M09 (“Coordination-Aware Change Agent”) and M18 (“Brain-Interface Translation Cycle”) are somewhat narrower than their broad titles but still within the essays' scope; no correction required, noted only for transparency.
- Metadata consistency: every idea has `source_url` matching its part, `published: 2026-12-16`, `retrieved: 2026-12-24`, and arithmetic `word_count == sum(len(p.split()) for p in paragraphs)` (verified true for all 46). `call_to_builders` is `true` exactly for M17, M29, M30, M31, M32, M41 (all six explicit builder calls; no false positives). M24's `contributor_team` is `Information Security`, matching the revised manifest note.

### 5.3 Clean markdown archives

Parsed both markdown archives and compared every one of the 46 idea blocks against the updated `corpus/ideas.yaml`:

- Part 1 archive: 21 idea sections in order M01–M21; 3 `##` section groups; titles, italic bylines (including team suffix), and body text match `corpus/ideas.yaml` after whitespace normalization; **zero mismatches**.
- Part 2 archive: 25 idea sections in order M22–M46; 3 `##` section groups; titles, bylines, and body text match `corpus/ideas.yaml` after whitespace normalization; **zero mismatches**.
- **Leak/fix checks in markdown:** Part 1 markdown contains **0** occurrences of `Big Ideas 2026`, `Discussion about this post`, `Comments Restacks`, `Read full story`, or `About the Contributor` (M21 contamination gone). Part 2 markdown now contains the restored M31/M33/M43 list content (e.g., `Discover: the investor`, `Catching spinouts early` present; counts 1 each).
- Formatting note: M41's stored paragraph 0 contains two visual paragraphs separated by `\n\n` (from `<br/><br/>` in a single `<p>`), so the markdown archive renders M41 as 7 visual paragraphs while `ideas.yaml` stores 6 paragraphs. M08 paragraphs retain single newlines from `<br/>`. Not content loss; the markdown body comparison normalizes whitespace and matches.

---

## 6. Findings

### 6.1 Resolved ERRORs from the initial audit (re-verified fixed on current tip)

All five ERROR findings below were present at `fcead38` and are now fixed on `main` (fix commits `31bcfea` and `5b0a901`; re-verified on current tip `7f0dd06`).

#### E1 — M21 leaked footer/legal/share/comments — **RESOLVED**
- **Initial issue:** M21 had 13 paragraphs / 613 words, including 4 non-article paragraphs (192/193-word related-post+legal block, share/comment metadata, a reply comment, and a second long comment; +312 words).
- **Current state:** M21 has **9 paragraphs / 301 words**, matching the 9 article `<p>` elements and 301 source words exactly (coverage ratio 1.0, missing 0, extra 0). Last paragraph ends “...could open the way to technologies even more transformative than the semiconductor.” Leakage scan finds zero footer/comment/legal markers in any idea paragraph or markdown archive. The extractor now trims article furniture at `About the Contributor`, `class="digestPostEmbed`, and `subscription-widget-wrap`.

#### E2 — M31 missing 4 ordered-list risk items — **RESOLVED**
- **Initial issue:** M31 had 8 paragraphs / 435 words; the `<ol>` with four design-partner risk items after “Watch for these four:” was dropped.
- **Current state:** M31 has **12 paragraphs / 492 words**, matching 8 `<p>` + 4 `<li>` = 12 source blocks and 492 words (coverage ratio 1.0, missing 0, extra 0). The restored items are paragraphs 5–8: “The loudest design partner quietly takes over your roadmap.” / “Too much one-off custom work leaves you with a tool nobody else wants.” / “Friendly partners who give generous feedback but never sign a contract.” / “A Fortune 500 partner that brings credibility, along with a long procurement cycle and a security review that can eat a quarter or two.”

#### E3 — M33 missing 4 workflow bullets — **RESOLVED**
- **Initial issue:** M33 had 6 paragraphs / 227 words; the `<ul>` with Discover/Verify/Stage/Close after “Here’s the future workflow:” was dropped.
- **Current state:** M33 has **10 paragraphs / 314 words**, matching 6 `<p>` + 4 `<li>` = 10 source blocks and 314 words (coverage ratio 1.0, missing 0, extra 0). The restored items are paragraphs 4–7 in order: Discover, Verify, Stage, Close.

#### E4 — M43 missing 3 benefit bullets — **RESOLVED**
- **Initial issue:** M43 had 3 paragraphs / 93 words; the `<ul>` with three benefits after “...could have a lot of benefits:” was dropped.
- **Current state:** M43 has **6 paragraphs / 162 words**, matching 3 `<p>` + 3 `<li>` = 6 source blocks and 162 words (coverage ratio 1.0, missing 0, extra 0). The restored items are paragraphs 2–4 in order: “Catching spinouts early…”, “Building relationships early…”, “Build goodwill that attaches to the a16z brand.”

**Shared extractor fix verified:** `scripts/extract_corpus.py::paragraphs()` now collects `<p>` and `<li>` blocks in document order; Part 1 M08 (`<li><p>…</p></li>` nested paragraphs) still yields 5 paragraphs / 286 words with no duplication; Part 2 lists are included.

#### E5 — Manifest Part 2 raw hash/size mismatch — **RESOLVED**
- **Initial issue:** manifest listed `38a2c65d…` / 377,499 bytes (live CRLF), while the committed raw file was `aa94bac9…` / 377,417 bytes (LF).
- **Current state:** manifest in `manifest.json`, `ideas.yaml`, and `ideas.json` all list `aa94bac9aefe3ab9a5ac07adea95a0628c5463f9ca7bd4f8a1cf348c37b01ebd` / 377,417 bytes, matching the actual raw file; both sources pass hash/size equality. Part 2 snapshot has the explanatory LF-normalization note, and the extractor normalizes CRLF→LF before hashing.

### 6.2 Resolved WARNINGs from the initial audit (re-verified fixed on current tip)

Both non-blocking warnings below were present at `fcead38` and are now fixed on `main` (commit `d30d4b2`, "Correct call-to-builder flags for M30/M31 and M24 team label"; verified on current tip `7f0dd06`).

#### W1 — `call_to_builders` false negatives for M30 and M31 — **RESOLVED**

- **Initial issue:** `call_to_builders` was true only for M17, M29, M32, M41 and missed M30 and M31 (`"the speedrun team would love to meet you!"`).
- **Current state:** `call_to_builders` is now `true` for exactly **M17, M29, M30, M31, M32, M41** — all six explicit builder calls — and `false` for the other 40 ideas (no false positives; M35's `"have candidates DM them personally"` remains correctly false as a hiring prediction, not a call to builders). `scripts/extract_corpus.py::call_to_builders()` was broadened to match team-would phrasing (`(?:we[’']d|we would|speedrun team would|team would) love to (talk|meet|hear)` etc.); the M30/M31 prefilled `section.yaml` metadata was updated to match.

#### W2 — M24 contributor team label was not stated in the article bio — **RESOLVED**

- **Initial issue:** M24 (`Security is the New Moat`, `Joel de la Garza`) was labelled `Frontier`, while the article bio says `"is a partner focused on information security related investments and other chaos adjacent businesses."` and names no team; the manifest note claimed all Part 2 team labels came from article bios.
- **Current state:** M24's `contributor_team` is now **`Information Security`**, a descriptive practice label aligned with the bio's information-security focus. The manifest note (in `manifest.json`, `ideas.yaml`, and `ideas.json`) was updated to: `"Part 2 contributor team labels are read from contributor bios; M24's bio names information security but no team, so a descriptive practice label is used."` The Part 2 clean markdown archive byline was regenerated accordingly and matches the corpus. All other team labels remain keyword-supported by their bios.

### 6.3 NOTE — nuances without unit-count changes

- **N1 — Source-faithful mixed quote in M35.** The title ends `…“DMing the hiring manager"` with a curly opening quote and straight closing quote, exactly matching the raw `<h2>`. Raw HTML’s `data-toc-header` attribute is itself truncated at that straight quote (`2027 will be the year of &ldquo;DMing the hiring manager`); the corpus title is taken from the `<h2>` and is correct. Do not normalize it as a typo.
- **N2 — Embedded sub-ideas / multiple threads within one heading (no unit-count change recommended).** Treating one heading as one unit is structurally sound (46 headings), but authors of several entries should know these essays contain multiple distinct sub-threads rather than one single mechanism: **M18** (optogenetics/chemogenetics, brain-shuttle genetic medicines, implanted BCIs, noninvasive BCIs and silent speech), **M25** (fix/rewrite, formal specs + proofs, isolation for critical infrastructure), **M26** (three cryptography design principles: margins, agility, defense in depth, plus hardware agility), **M27** (formal verification, reusable spec libraries/open-source reuse, human programmer role), **M29** (several example product categories for student founders), **M34** (traction-only screening vs. pre-revenue team track, plus investor selection), **M37** (games, serial stories, characters, co-presence), **M39** (device data capture → proactive commerce → merchant adaptation), **M23** (agent containment/testing, model security, monitoring), **M08** (three enterprise opportunities), **M16** (three “●” bullets embedded as paragraphs). These are one contribution each and should remain one code/unit, but models should not silently pick a single sub-thread as if it were the whole essay. Explicit calls to builders: M17, M29, M30, M31, M32, M41 — all six are now flagged `call_to_builders: true` (see W1).
- **N3 — Paragraph segmentation/encoding quirks.** M08 has bullet items encoded as `<li><p>…</p></li>`; the extractor captures their inner text as paragraphs 1–3 (content complete, 5 paragraphs total). M08 paragraphs 0 and 4 contain `\n` soft breaks from `<br/>`. M16 paragraphs 3–5 begin with literal `● ` (bullet glyphs inside `<p>`), captured correctly. M41 paragraph 0 contains two visual paragraphs separated by `\n\n` inside one `<p>` via `<br/><br/>`; its content is complete (6 stored paragraphs), but markdown rendering shows an extra blank-line split. These are not content errors.
- **N4 — Figures/images.** Raw HTML has one `<figure>` in each of M05, M13, and M21 containing images only, with **no `<figcaption>` text** and empty/absent caption nodes; no article text is missing from the paragraph corpus because of them. Image alt text is not transcribed (not part of the prose corpus).
- **N5 — Clean markdown archives are derived.** They match the corrected `corpus/ideas.yaml` for all 46 titles, bylines, and bodies (zero mismatches), include the E2–E4 list content, exclude the E1 contamination, and reflect M24's updated `Information Security` byline; they remain derivatives of `ideas.yaml`, not independent source archives.
- **N6 — Section/heading structure.** Part 1 has exactly 3 section-banner `<h3>`s (Intelligence Gets Physical; The Company That Learns; Life, Reengineered) and 21 idea `<h4 class="header-anchor-post">`s; footer `<h4>`s ("Big Ideas 2026: Part 1", "Big Ideas 2026: Part 2", "Discussion about this post") are not contributions and were excluded. Part 2 has no in-idea subheadings; the only non-idea `<h2>`s are the empty Trust Under Fire banner `<h2>` and two `"Expert News by a16z"` sidebar items. Part 2’s two other banner images are inside `<p>` tags; all three banners were independently detected and map to the required section ranges.
- **N7 — Plan field sanity.** Codes, slugs, planned model names, and batches are all unique/complete and aligned with titles; M09 and M18 names are narrower than their titles but plausible frozen labels (no change requested).
- **N8 — Live snapshot provenance.** Part 1 archived HTML is byte-identical to today’s live page. Part 2 archived HTML equals today’s live page after CRLF→LF normalization; only line endings differ, and the manifest now documents this explicitly. Both live pages retain published date 2026-12-16.

---

## 7. Final verdict

**PASS.**

- **Structure/count/order/attribution:** PASS — 46 unique contribution headings independently enumerated as 21 Part 1 + 25 Part 2; exact publication order; exact section groups (5/8/8 and 7/8/10); all titles (including Unicode punctuation), contributors (including all four paired bylines and M24's documented descriptive team label), anchors, codes, slugs, planned model names, and batches verified correct.
- **Corpus fidelity:** PASS — **46/46** idea bodies match the raw article body exactly (100% token match; equal paragraph counts and word counts). Initial errors E1 (M21 contamination), E2 (M31 missing 4 risks), E3 (M33 missing 4 workflow items), and E4 (M43 missing 3 benefits) are resolved and verified. Clean markdown archives match the corrected corpus with zero mismatches and no leaked footer/comment text.
- **Metadata/provenance:** PASS — E5 resolved; both raw SHA-256 digests and byte sizes match the manifest, and the manifest copies in `ideas.yaml`/`ideas.json` are identical to `manifest.json`. W1 resolved (`call_to_builders` true for M17, M29, M30, M31, M32, M41; no false positives). W2 resolved (M24 `Information Security` with a matching manifest note).
- **Remaining non-blocking NOTEs:** source/format nuances N1–N8 above (e.g., M35's source-faithful mixed quote, M41's visual paragraph break, image-only figures, embedded sub-threads within single contributions). None affect counts, attribution, integrity, or body fidelity; no follow-up correction is required.

No files outside `docs/corpus_audit.md` were edited by this audit.
