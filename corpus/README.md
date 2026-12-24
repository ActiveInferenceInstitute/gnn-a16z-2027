# Corpus — a16z Big Ideas 2027

This directory freezes the source corpus for `gnn-a16z-2027`.

## Sources

| Part | URL | Published | Contributions |
| --- | --- | --- | ---: |
| Big Ideas 2027: Part 1 | <https://www.a16z.news/p/big-ideas-2027-part-1> | 2026-12-16 | 21 |
| Big Ideas 2027: Part 2 | <https://a16z.com/newsletter/big-ideas-2027-part-2/> | 2026-12-16 | 25 |
| **Total** | | | **46** |

Raw HTML snapshots retrieved 2026-12-24 are stored in `sources/raw/`. The
copyrighted article text remains the work of the named a16z contributors and
publisher; it is archived here only as cited research input for extracting and
checking each idea against its source (see `../NOTICE`).

## Files

| File | Description |
| --- | --- |
| `ideas.yaml` | Authoritative machine-readable corpus: 46 entries in publication order with attribution, source anchors, full paragraphs, and frozen study plan fields (`code`, `slug`, `planned_model_name`, `batch`). |
| `ideas.json` | JSON mirror of `ideas.yaml`. |
| `manifest.json` | Source URLs, retrieval date, raw-file sizes and SHA-256 digests, batch assignments. |
| `sources/raw/part1.html`, `part2.html` | Raw archived HTML snapshots. |
| `sources/part1_big_ideas_2027.md`, `part2_big_ideas_2027.md` | Clean markdown archives of the extracted article text. |

## Numbering and naming

- **Publication order is the numbering order.** Part 1 ideas are `M01`–`M21`; Part 2
  ideas are `M22`–`M46`. `number` is the integer 1–46.
- **Codes are `M01`–`M46`.** The directory name is `Mxx_<slug>`.
- **Planned model name** is the exact GNN `ModelName` for that idea. It is frozen so
  the 46 models remain unique and citable by name in the paper.

## Section groups

| Part | Group | Codes |
| --- | --- | --- |
| 1 | Intelligence Gets Physical | M01–M05 |
| 1 | The Company That Learns | M06–M13 |
| 1 | Life, Reengineered | M14–M21 |
| 2 | Trust Under Fire | M22–M28 |
| 2 | The New Founder Class | M29–M36 |
| 2 | What We Buy, Watch, and Play | M37–M46 |

Part 2 contributor team labels come from contributor bios in the article. Part 1 team
labels appear directly in each idea's heading.

## Reproduce the extraction

```sh
"$GNN_HOME/.venv/bin/python" scripts/extract_corpus.py
"$GNN_HOME/.venv/bin/python" scripts/extract_corpus.py --write-skeletons  # preserves existing files
```

The extractor performs no network access; it reads the archived raw HTML and checks
the expected count (21 + 25 = 46), section ordering, and numbering.
