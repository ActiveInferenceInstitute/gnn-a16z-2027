#!/usr/bin/env python3
"""Extract the 46 Big Ideas 2027 contributions into corpus/ideas.yaml.

Reads the archived source HTML in corpus/sources/raw/ (no network access),
extracts every named contribution from a16z Big Ideas 2027 Parts 1 and 2,
joins the published order to a frozen study plan (code, slug, planned GNN model
name), writes corpus/ideas.yaml, corpus/ideas.json and clean markdown archives,
and optionally writes skeleton section.yaml files for every idea directory.

Usage:
    python scripts/extract_corpus.py
    python scripts/extract_corpus.py --write-skeletons
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "corpus" / "sources" / "raw"
OUT_DIR = ROOT / "corpus"
DEFAULT_EXTRACTION_DATE = "2026-12-24"

SOURCE_PART1 = {
    "part": 1,
    "part_title": "Big Ideas 2027: Part 1",
    "url": "https://www.a16z.news/p/big-ideas-2027-part-1",
    "published": "2026-12-16",
    "retrieved": "2026-12-24",
}
SOURCE_PART2 = {
    "part": 2,
    "part_title": "Big Ideas 2027: Part 2",
    "url": "https://a16z.com/newsletter/big-ideas-2027-part-2/",
    "published": "2026-12-16",
    "retrieved": "2026-12-24",
}

# Frozen plan, in publication order. The model name is the GNN ModelName.
PLAN = [
    # Part 1 - Intelligence Gets Physical (1-5)
    ("M01", "cost-down-everything", "Cost-Down Learning Curve"),
    ("M02", "superhuman-hardware-engineering", "Atoms-in-the-Loop Hardware Studio"),
    ("M03", "machine-ergonomics", "Machine-Ergonomic Factory Retrofitter"),
    ("M04", "physical-design-loop", "Physical Design Verification Loop"),
    ("M05", "bits-wedge-atoms-prize", "Bits-to-Atoms Crossing"),
    # Part 1 - The Company That Learns (6-13)
    ("M06", "self-improving-harness", "Self-Improving Harness"),
    ("M07", "every-team-like-engineering", "Goal-to-Experiment Business Loop"),
    ("M08", "enterprise-owns-intelligence", "Sovereign Enterprise Reward Model"),
    ("M09", "human-coordination-capability", "Coordination-Aware Change Agent"),
    ("M10", "multi-enterprise-agents", "Verifiable Cross-Enterprise Delegation"),
    ("M11", "agentic-watercooler", "Engineered Serendipity Broker"),
    ("M12", "agents-close-intro-gap", "Mutual-Consent Introduction Agent"),
    ("M13", "swarm-at-frontier", "Frontier-Task Swarm Allocator"),
    # Part 1 - Life, Reengineered (14-21)
    ("M14", "model-the-scientist", "Scientist-Trace R&D Learner"),
    ("M15", "bio-computing-commercial", "Bio-Computing Validation Gate"),
    ("M16", "phase-infinity-convergence", "Phase-Infinity Evidence Loop"),
    ("M17", "physical-ai-healthcare", "Hospital Physical-AI Task Router"),
    ("M18", "brain-breakout-year", "Brain-Interface Translation Cycle"),
    ("M19", "world-model-intuition", "Inverse-Question World Model"),
    ("M20", "ai-mathematical-modeling", "Model-Formulation Search Loop"),
    ("M21", "scientific-paradigm-cracks", "Anomaly-Replication Paradigm Probe"),
    # Part 2 - Trust Under Fire (22-28)
    ("M22", "cyber-stack-rebuilt-efficacy", "Continuous-Efficacy Defense Stack"),
    ("M23", "ai-safety-becomes-security", "Containment-and-Monitor Gate"),
    ("M24", "security-new-moat", "Trust-Moat Investment Game"),
    ("M25", "models-rebuild-software", "Specification-First Software Rebuild"),
    ("M26", "cryptography-built-for-change", "Crypto-Agility Upgrade Planner"),
    ("M27", "ai-native-programming-verification", "Spec-Led Verification Workflow"),
    ("M28", "make-agentic-hacking-costly", "Deception-Defense Cost Raiser"),
    # Part 2 - The New Founder Class (29-36)
    ("M29", "billion-dollar-lemonade-stand", "AI-Native Student Venture Launch"),
    ("M30", "specialists-win-ai-native", "Spiky-Specialist Team Assembly"),
    ("M31", "build-with-them", "Design-Partner Discovery Loop"),
    ("M32", "agents-no-skin-in-game", "Accountable-Cofounder Escalation"),
    ("M33", "fundraise-function-call", "Permissioned Seed-Round Matching"),
    ("M34", "revenue-new-pre-seed", "Traction-First Seed Screen"),
    ("M35", "dming-the-hiring-manager", "Hiring-Manager Honeypot"),
    ("M36", "hiring-signal-edit-history", "Revision-History Talent Signal"),
    # Part 2 - What We Buy, Watch, and Play (37-46)
    ("M37", "experiencemaxxing", "Experience-Seeking Consumer Choice"),
    ("M38", "imagination-to-products", "Imagine-to-Make Custom Product"),
    ("M39", "proactive-commerce", "Pre-Intent Proactive Commerce"),
    ("M40", "agentic-mechanism-design", "Agentic Marketplace Mechanism"),
    ("M41", "tiny-social-network", "Tiny-Network Trust Filter"),
    ("M42", "offline-world-online", "Conversational Offline Marketplace"),
    ("M43", "research-media-as-access", "Lab-to-Media Distribution Funnel"),
    ("M44", "new-media-gets-old", "Media-Cycle Position Tracker"),
    ("M45", "vibe-coding-to-vibe-crafting", "Taste-Details Craft Loop"),
    ("M46", "fourth-age-of-orality", "Voice-to-Writing Thought Loop"),
]

BATCHES = {
    "A": ["M01", "M02", "M03", "M04", "M05", "M06"],
    "B": ["M07", "M08", "M09", "M10", "M11", "M12"],
    "C": ["M13", "M14", "M15", "M16", "M17", "M18"],
    "D": ["M19", "M20", "M21", "M22", "M23", "M24"],
    "E": ["M25", "M26", "M27", "M28", "M29", "M30"],
    "F": ["M31", "M32", "M33", "M34", "M35", "M36"],
    "G": ["M37", "M38", "M39", "M40", "M41", "M42"],
    "H": ["M43", "M44", "M45", "M46"],
}

# Contributor team labels for Part 2, read from each contributor bio in the article.
PART2_TEAMS = {
    22: "Growth",
    23: "Infrastructure",
    24: "Information Security",
    25: "Frontier",
    26: "Frontier",
    27: "Frontier",
    28: "Frontier",
    29: "Speedrun",
    30: "Speedrun",
    31: "Speedrun",
    32: "Speedrun",
    33: "Speedrun",
    34: "Speedrun",
    35: "Ecosystem Growth",
    36: "Frontier",
    37: "Growth",
    38: "Consumer",
    39: "Frontier",
    40: "Frontier",
    41: "Speedrun",
    42: "Speedrun",
    43: "New Media",
    44: "New Media",
    45: "Frontier",
    46: "Frontier",
}

PART1_SECTIONS = {
    "Intelligence Gets Physical",
    "The Company That Learns",
    "Life, Reengineered",
}
PART2_SECTIONS = {
    "Trust Under Fire",
    "The New Founder Class",
    "What We Buy, Watch, and Play",
}


def clean_text(fragment: str) -> str:
    """Strip tags and normalize whitespace without losing paragraph content."""
    s = re.sub(r"<(script|style|svg)[^>]*>.*?</\1>", " ", fragment, flags=re.S | re.I)
    s = re.sub(r"<br\s*/?>", "\n", s, flags=re.I)
    s = re.sub(r"</(p|li|h[1-6]|div|blockquote)>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    s = s.replace("\u00a0", " ")
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r" *\n *", "\n", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    s = re.sub(r"\s+([,.;:!?])", r"\1", s)
    return s.strip()


def paragraphs(fragment: str) -> list[str]:
    """Return article paragraphs and list items in document order.

    Bulleted and numbered lists are substantive content in several contributions
    (for example the data-moat benefits in M08, the design-partner risks in M31,
    the fundraise workflow in M33, and the research-media benefits in M43), so
    they must be preserved alongside ``<p>`` blocks.
    """
    out: list[str] = []
    block_re = re.compile(r"<(p|li)\b[^>]*>(.*?)</\1>", flags=re.S | re.I)
    for m in block_re.finditer(fragment):
        t = clean_text(m.group(2))
        if t:
            out.append(t)
    return out


def split_contributors(raw: str) -> list[str]:
    parts = re.split(r"\s*&\s*|\s*,\s*|\s+and\s+", raw.strip())
    return [p.strip() for p in parts if p.strip()]


def extract_part1() -> list[dict]:
    s = (RAW / "part1.html").read_text(encoding="utf-8")
    token_re = re.compile(
        r'<h3 class="header-anchor-post">(.*?)</h3>|<h4 class="header-anchor-post">(.*?)</h4>',
        flags=re.S,
    )
    tokens: list[tuple[str, int, int, str, str]] = []
    for m in token_re.finditer(s):
        if m.group(1) is not None:
            tokens.append(("h3", m.start(), m.end(), clean_text(m.group(1)), ""))
        else:
            raw = m.group(2)
            anchor = re.search(r'data-href="([^"]+)"', raw)
            tokens.append(
                ("h4", m.start(), m.end(), clean_text(raw), anchor.group(1) if anchor else "")
            )

    ideas: list[dict] = []
    current_section: str | None = None
    for idx, (kind, _start, end, text, anchor) in enumerate(tokens):
        if kind == "h3":
            if text in PART1_SECTIONS:
                current_section = text
            continue
        if current_section is None:
            continue
        if "Big Ideas 2026" in text or text in {"Discussion about this post", "Ready for more?"}:
            break
        next_start = tokens[idx + 1][1] if idx + 1 < len(tokens) else len(s)
        block = s[end:next_start]
        # Trim article furniture: contributor cards and Substack's digest/recommendation
        # embeds that follow the last essay in the body.
        for marker in ("About the Contributor", 'class="digestPostEmbed', "subscription-widget-wrap"):
            cut = block.find(marker)
            if cut >= 0:
                block = block[:cut]
        ps = paragraphs(block)
        if not ps:
            continue
        m = re.match(r"^(.*?),\s*([^:]+):\s*(.+)$", text)
        if not m:
            raise ValueError(f"Unexpected Part 1 heading: {text!r}")
        contributors = split_contributors(m.group(1))
        ideas.append(
            {
                **SOURCE_PART1,
                "section": current_section,
                "heading": text,
                "title": m.group(3).strip(),
                "contributors": contributors,
                "contributor_team": m.group(2).strip(),
                "anchor": anchor,
                "paragraphs": ps,
            }
        )
    return ideas


def extract_part2() -> list[dict]:
    s = (RAW / "part2.html").read_text(encoding="utf-8")
    start = s.find("This first appeared in the a16z News newsletter")
    tail_anchor = s.find("Milton dictated", start)
    end = s.find("More From this Contributor", tail_anchor)
    if start < 0 or end < 0:
        raise ValueError("Could not locate Part 2 article boundaries")
    seg = s[start:end]

    # Section banners live in <p><a><img alt="Banner image for X section">...</p>.
    banners: list[tuple[int, str]] = []
    for m in re.finditer(r'Banner image for (.*?) section', seg):
        name = html.unescape(m.group(1)).strip()
        if name in PART2_SECTIONS:
            banners.append((m.start(), name))

    idea_tokens: list[tuple[int, int, str]] = []
    for m in re.finditer(r"<h2[^>]*>(.*?)</h2>", seg, flags=re.S):
        raw = m.group(1)
        if "Banner image for" in raw:
            continue
        title = clean_text(raw)
        if title:
            idea_tokens.append((m.start(), m.end(), title))

    ideas: list[dict] = []
    for idx, (st, en, title) in enumerate(idea_tokens):
        nxt = idea_tokens[idx + 1][0] if idx + 1 < len(idea_tokens) else len(seg)
        block = seg[en:nxt]
        about = block.find("About the Contributor")
        if about >= 0:
            block = block[:about]
        sm = re.search(r"<strong>(.*?)</strong>", block, flags=re.S)
        if not sm:
            raise ValueError(f"No byline for Part 2 idea: {title!r}")
        byline = clean_text(sm.group(1))
        ps = paragraphs(block)
        if not ps:
            raise ValueError(f"No paragraphs for Part 2 idea: {title!r}")
        section = "Trust Under Fire"
        for pos, name in banners:
            if pos < st:
                section = name
        sec_id = re.search(r"newsletter-section--(\d+)", seg[max(0, st - 300) : st])
        anchor = (
            f"https://a16z.com/newsletter/big-ideas-2027-part-2/#newsletter-section--{sec_id.group(1)}"
            if sec_id
            else ""
        )
        ideas.append(
            {
                **SOURCE_PART2,
                "section": section,
                "heading": title,
                "title": title,
                "contributors": split_contributors(byline),
                "contributor_team": "",
                "anchor": anchor,
                "paragraphs": ps,
            }
        )
    return ideas


def call_to_builders(paragraphs_: list[str]) -> bool:
    joined = " ".join(paragraphs_)
    return bool(
        re.search(
            r"(?:we[’']d|we would|speedrun team would|team would) love to (talk|meet|hear)"
            r"|if you[’']re (building|working on)[^.]*(?:love to (talk|meet|hear))",
            joined,
            flags=re.I,
        )
    )


def clean_markdown(ideas: list[dict], meta: dict) -> str:
    lines = [f"# {meta['part_title']}", ""]
    lines.append(f"Source: <{meta['url']}> (published {meta['published']}).")
    lines.append("")
    lines.append(
        "Archived as research input on 2026-12-24; all article text and ideas remain "
        "the work of the named a16z contributors. Extracted for corpus provenance."
    )
    lines.append("")
    section = None
    for idea in ideas:
        if idea["section"] != section:
            section = idea["section"]
            lines += [f"## {section}", ""]
        lines += [f"### {idea['code']} — {idea['title']}", ""]
        byline = ", ".join(idea["contributors"])
        if idea["contributor_team"]:
            byline += f" ({idea['contributor_team']})"
        lines += [f"*{byline}*", ""]
        for p in idea["paragraphs"]:
            lines += [p, ""]
    return "\n".join(lines).rstrip() + "\n"


def build_skeleton(idea: dict) -> dict:
    """Return a prefilled section.yaml skeleton with explicit TODOs."""
    return {
        "schema_version": "2.0",
        "code": idea["code"],
        "number": idea["number"],
        "slug": idea["slug"],
        "part": idea["part"],
        "part_title": idea["part_title"],
        "section": idea["section"],
        "title": idea["title"],
        "contributors": idea["contributors"],
        "contributor_team": idea["contributor_team"],
        "source": {
            "url": idea["source_url"],
            "anchor": idea["source_anchor"],
            "published": idea["published"],
            "heading": idea["source_heading"],
            "excerpt": "TODO: copy one verbatim sentence from the source that best states the idea or request",
        },
        "idea_kind": "TODO: one of prediction | prescription | thesis | prediction_and_prescription",
        "call_to_builders": idea["call_to_builders"],
        "thesis": "TODO: 1-2 plain sentences stating the idea accurately",
        "request_or_prediction": "TODO: what the contributor predicts will happen or asks builders to build",
        "mechanism": [
            "TODO: 3-5 causal steps linking the idea to its claimed outcome",
        ],
        "bottleneck": "TODO: the binding constraint or hard part the idea identifies",
        "gnn_model": {
            "name": idea["planned_model_name"],
            "model_class": "factored_categorical_pomdp",
            "decision_maker": "TODO: who or what chooses among the actions",
            "hidden_states": [
                {
                    "index": 0,
                    "gnn_name": "s_factor_a",
                    "name": "TODO",
                    "size": 2,
                    "levels": ["TODO", "TODO"],
                    "meaning": "TODO",
                },
                {
                    "index": 1,
                    "gnn_name": "s_factor_b",
                    "name": "TODO",
                    "size": 2,
                    "levels": ["TODO", "TODO"],
                    "meaning": "TODO",
                },
            ],
            "observations": [
                {
                    "index": 0,
                    "gnn_name": "o_mode_a",
                    "name": "TODO",
                    "size": 2,
                    "levels": ["TODO", "TODO"],
                    "meaning": "TODO",
                },
                {
                    "index": 1,
                    "gnn_name": "o_mode_b",
                    "name": "TODO",
                    "size": 2,
                    "levels": ["TODO", "TODO"],
                    "meaning": "TODO",
                },
            ],
            "actions": [
                {"index": 0, "name": "TODO", "meaning": "TODO"},
                {"index": 1, "name": "TODO", "meaning": "TODO"},
            ],
            "preference": "TODO: modality log-preferences C over factor and modality levels",
            "dynamics": "TODO: how factor transitions B encode action-conditioned mechanisms",
            "prior": "TODO: what factor priors D say about the initial state and why",
            "habit": "TODO: what the action habit prior E encodes and why",
            "key_tradeoff": "TODO: the central exploration/exploitation or commitment tradeoff",
            "horizon": 12,
            "custom_elements": [
                {
                    "name": "TODO element name",
                    "kind": "state_mechanism",
                    "description": "TODO: bespoke situation mechanism or actor",
                    "gnn_mapping": "TODO: which factor, modality, threshold, or matrix entry it maps to",
                },
                {
                    "name": "TODO element name",
                    "kind": "observation_signal",
                    "description": "TODO: bespoke situation mechanism or actor",
                    "gnn_mapping": "TODO: which factor, modality, threshold, or matrix entry it maps to",
                },
                {
                    "name": "TODO element name",
                    "kind": "action_lever",
                    "description": "TODO: bespoke situation mechanism or actor",
                    "gnn_mapping": "TODO: which factor, modality, threshold, or matrix entry it maps to",
                },
                {
                    "name": "TODO element name",
                    "kind": "constraint",
                    "description": "TODO: bespoke situation mechanism or actor",
                    "gnn_mapping": "TODO: which factor, modality, threshold, or matrix entry it maps to",
                },
            ],
        },
        "interoperability": {
            "consumes": [
                {
                    "port": "TODO_snake_case",
                    "semantic_type": "TODO",
                    "description": "TODO: upstream signal this model can treat as an observation",
                }
            ],
            "exposes": [
                {
                    "port": "TODO_snake_case",
                    "semantic_type": "TODO",
                    "description": "TODO: decision signal this model's action can pass downstream",
                }
            ],
        },
        "evaluation": {
            "success_signal": "TODO: what observation would support the thesis if tested",
            "failure_signal": "TODO: what observation would count against it",
            "observable_metrics": ["TODO"],
        },
        "assumptions_and_limits": [
            "TODO: at least two explicit limits, including that this is an illustrative factored model, not an empirical forecast",
        ],
    }

def _validate_iso_date(value: str, label: str = "extraction date") -> str:
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ValueError(f"{label} must be YYYY-MM-DD, got {value!r}")
    try:
        parsed = date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError(f"{label} is not a valid calendar date: {value!r}") from exc
    return parsed.isoformat()


def resolve_extraction_date(
    value: str | None = None, *, manifest_path: Path | None = None
) -> str:
    """Return an explicit or frozen extraction date (never the wall clock)."""
    if value is not None:
        return _validate_iso_date(value)
    path = manifest_path if manifest_path is not None else OUT_DIR / "manifest.json"
    if path.is_file():
        try:
            existing = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            existing = None
        if isinstance(existing, dict) and isinstance(existing.get("extraction_date"), str):
            return _validate_iso_date(existing["extraction_date"], "manifest extraction_date")
    return DEFAULT_EXTRACTION_DATE


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write-skeletons", action="store_true")
    ap.add_argument(
        "--extraction-date",
        default=None,
        metavar="YYYY-MM-DD",
        help=(
            "Frozen extraction date for corpus/manifest.json "
            f"(default: existing manifest date, else {DEFAULT_EXTRACTION_DATE})"
        ),
    )
    args = ap.parse_args(argv)
    try:
        extraction_date = resolve_extraction_date(args.extraction_date)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    p1 = extract_part1()
    p2 = extract_part2()
    raw = p1 + p2
    if len(p1) != 21 or len(p2) != 25 or len(raw) != 46:
        print(f"ERROR: expected 21 + 25 = 46 ideas, got {len(p1)} + {len(p2)} = {len(raw)}")
        return 1
    if len(PLAN) != 46:
        print(f"ERROR: PLAN has {len(PLAN)} entries")
        return 1

    ideas: list[dict] = []
    for i, (entry, plan) in enumerate(zip(raw, PLAN, strict=True), start=1):
        code, slug, model_name = plan
        if int(code[1:]) != i:
            raise ValueError(f"Plan code {code} out of order at {i}")
        batch = next(k for k, v in BATCHES.items() if code in v)
        idea = {
            "code": code,
            "number": i,
            "slug": slug,
            "batch": batch,
            "planned_model_name": model_name,
            **entry,
        }
        # Normalize fields kept in corpus.
        idea["source_url"] = idea.pop("url")
        idea["source_anchor"] = idea.pop("anchor")
        idea["source_heading"] = idea.pop("heading")
        idea["call_to_builders"] = call_to_builders(idea["paragraphs"])
        if idea["part"] == 2 and not idea["contributor_team"]:
            idea["contributor_team"] = PART2_TEAMS.get(i, "")
        idea["word_count"] = sum(len(p.split()) for p in idea["paragraphs"])
        ideas.append(idea)

    # Integrity checks: sections and ordering.
    order = "".join(str(x["part"]) for x in ideas)
    if order != "1" * 21 + "2" * 25:
        raise ValueError("Unexpected part ordering")
    for idx, idea in enumerate(ideas, start=1):
        if idea["number"] != idx or idea["code"] != f"M{idx:02d}":
            raise ValueError("Numbering mismatch")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # Git normalizes CRLF to LF in the committed snapshots; hash the normalized
    # bytes so manifest digests match the checked-in raw files on every platform.
    part1_bytes = (RAW / "part1.html").read_bytes().replace(b"\r\n", b"\n")
    part2_bytes = (RAW / "part2.html").read_bytes().replace(b"\r\n", b"\n")
    manifest = {
        "schema_version": "1.0",
        "generated_by": "scripts/extract_corpus.py",
        "sources": [
            {
                **{k: SOURCE_PART1[k] for k in ("part_title", "url", "published", "retrieved")},
                "raw_file": "corpus/sources/raw/part1.html",
                "raw_sha256": hashlib.sha256(part1_bytes).hexdigest(),
                "raw_bytes": len(part1_bytes),
                "ideas": 21,
            },
            {
                **{k: SOURCE_PART2[k] for k in ("part_title", "url", "published", "retrieved")},
                "raw_file": "corpus/sources/raw/part2.html",
                "raw_sha256": hashlib.sha256(part2_bytes).hexdigest(),
                "raw_bytes": len(part2_bytes),
                "ideas": 25,
                "notes": (
                    "Committed snapshot is LF-normalized; the live fetch used CRLF line endings "
                    "(377,499 bytes). Normalize CRLF to LF before hashing."
                ),
            },
        ],
        "total_ideas": len(ideas),
        "batches": BATCHES,
        "extraction_date": extraction_date,
        "notes": [
            "Idea order is publication order: Part 1 ideas 1-21, Part 2 ideas 22-46.",
            "Part 2 contributor team labels are read from contributor bios; M24's bio names information security but no team, so a descriptive practice label is used.",
            "The frozen planned_model_name values are the GNN ModelName for each idea.",
        ],
    }

    # JSON + YAML corpus.
    (OUT_DIR / "ideas.json").write_text(
        json.dumps(
            {"manifest": manifest, "ideas": ideas},
            ensure_ascii=False,
            indent=2,
            allow_nan=False,
        )
        + "\n",
        encoding="utf-8",
    )
    import yaml  # local dependency; available in the GNN venv or project venv

    (OUT_DIR / "ideas.yaml").write_text(
        yaml.safe_dump(
            {"manifest": manifest, "ideas": ideas},
            sort_keys=False,
            allow_unicode=True,
            width=110,
        ),
        encoding="utf-8",
    )
    (OUT_DIR / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    (ROOT / "corpus" / "sources" / "part1_big_ideas_2027.md").write_text(
        clean_markdown([x for x in ideas if x["part"] == 1], SOURCE_PART1), encoding="utf-8"
    )
    (ROOT / "corpus" / "sources" / "part2_big_ideas_2027.md").write_text(
        clean_markdown([x for x in ideas if x["part"] == 2], SOURCE_PART2), encoding="utf-8"
    )

    # Print summary.
    print(f"Extracted {len(ideas)} ideas ({len(p1)} Part 1 + {len(p2)} Part 2)")
    for idea in ideas:
        print(
            f"  {idea['code']}  {idea['slug']:<38} {idea['planned_model_name']:<38} "
            f"[{idea['batch']}] {idea['title'][:50]}"
        )

    if args.write_skeletons:
        import yaml

        for idea in ideas:
            d = ROOT / "ideas" / f"{idea['code']}_{idea['slug']}"
            d.mkdir(parents=True, exist_ok=True)
            sp = d / "section.yaml"
            if sp.exists():
                print(f"skip existing {sp.relative_to(ROOT)}")
                continue
            sp.write_text(
                yaml.safe_dump(build_skeleton(idea), sort_keys=False, allow_unicode=True, width=110),
                encoding="utf-8",
            )
        print("Wrote skeleton section.yaml files (existing files were left untouched).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
