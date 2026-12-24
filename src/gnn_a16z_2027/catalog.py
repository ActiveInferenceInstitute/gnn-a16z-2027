"""Deterministic catalog and README generation for gnn-a16z-2027.

Reads the frozen corpus (``corpus/ideas.yaml``) and each idea's structured
section (``ideas/Mxx_<slug>/section.yaml``) and renders two kinds of generated
files:

- ``ideas/Mxx_<slug>/README.md`` for every complete idea section;
- ``ideas/README.md``, the catalog/index of all 46 planned ideas.

Rendering is deterministic and byte-stable: no timestamps, no environment
paths, rows ordered by frozen idea number, and table cells with collapsed
whitespace and escaped pipes. ``check_repo`` compares expected output with the
files on disk without writing. Only files carrying ``GENERATED_MARKER`` are
ever overwritten.
"""

from __future__ import annotations

import re
from collections import Counter
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .paths import ROOT, load_yaml

GENERATED_MARKER = (
    "<!-- GENERATED FILE: produced by scripts/build_repo.py from corpus/ideas.yaml "
    "and ideas/*/section.yaml. Do not edit by hand. -->"
)
EXPECTED_IDEA_COUNT = 46

REQUIRED_SECTION_KEYS = (
    "schema_version",
    "code",
    "number",
    "slug",
    "part",
    "part_title",
    "section",
    "title",
    "contributors",
    "contributor_team",
    "source",
    "idea_kind",
    "call_to_builders",
    "thesis",
    "request_or_prediction",
    "mechanism",
    "bottleneck",
    "gnn_model",
    "interoperability",
    "evaluation",
    "assumptions_and_limits",
)

REQUIRED_SOURCE_KEYS = ("url", "anchor", "published", "heading", "excerpt")
REQUIRED_GNN_KEYS = (
    "name",
    "model_class",
    "decision_maker",
    "hidden_states",
    "observations",
    "actions",
    "preference",
    "dynamics",
    "prior",
    "key_tradeoff",
    "horizon",
)
REQUIRED_PORT_KEYS = ("port", "semantic_type", "description")
REQUIRED_TRIPLE_FIELDS = ("index", "name", "meaning")


class CatalogError(RuntimeError):
    """Raised when the corpus cannot be loaded or a section cannot be rendered."""


@dataclass(frozen=True)
class CatalogState:
    """Corpus metadata plus the complete sections available under a root."""

    ideas: list[dict[str, Any]]
    sections: dict[str, dict[str, Any]]
    skipped: dict[str, str]


@dataclass
class BuildResult:
    """Outcome of a build or check run."""

    mode: str
    ok: bool = True
    written: list[str] = field(default_factory=list)
    unchanged: list[str] = field(default_factory=list)
    stale: list[str] = field(default_factory=list)
    missing: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    considered: list[str] = field(default_factory=list)


# ---------------------------------------------------------------------------
# Loading and completeness


def _contains_placeholder(value: Any) -> bool:
    if isinstance(value, str):
        return "TODO" in value or value.strip() in {"", "TBD", "pending"}
    if isinstance(value, list):
        return not value or any(_contains_placeholder(item) for item in value)
    if isinstance(value, dict):
        return not value or any(_contains_placeholder(item) for item in value.values())
    return False


def section_incompleteness(section: Any) -> str | None:
    """Return a short reason if a section is not renderable, else ``None``.

    This is a lightweight shape/placeholder check for catalog generation; full
    JSON Schema and metadata validation live in ``gnn_a16z_2027.validate``.
    """
    if not isinstance(section, dict):
        return "not a mapping"
    missing = [key for key in REQUIRED_SECTION_KEYS if key not in section]
    if missing:
        return f"missing keys: {', '.join(missing)}"

    source = section.get("source")
    if not isinstance(source, dict) or any(key not in source for key in REQUIRED_SOURCE_KEYS):
        return "source block incomplete"

    model = section.get("gnn_model")
    if not isinstance(model, dict) or any(key not in model for key in REQUIRED_GNN_KEYS):
        return "gnn_model block incomplete"
    for key in ("hidden_states", "observations", "actions"):
        items = model.get(key)
        if not isinstance(items, list) or len(items) != 3:
            return f"gnn_model.{key} must contain exactly 3 entries"
        for item in items:
            if not isinstance(item, dict) or any(field_name not in item for field_name in REQUIRED_TRIPLE_FIELDS):
                return f"gnn_model.{key} entries need {', '.join(REQUIRED_TRIPLE_FIELDS)}"

    interop = section.get("interoperability")
    if not isinstance(interop, dict):
        return "interoperability block incomplete"
    for key in ("consumes", "exposes"):
        ports = interop.get(key)
        if not isinstance(ports, list) or not ports:
            return f"interoperability.{key} must be a non-empty list"
        for port in ports:
            if not isinstance(port, dict) or any(field_name not in port for field_name in REQUIRED_PORT_KEYS):
                return f"interoperability.{key} entries need {', '.join(REQUIRED_PORT_KEYS)}"

    evaluation = section.get("evaluation")
    if not isinstance(evaluation, dict) or any(
        key not in evaluation for key in ("success_signal", "failure_signal", "observable_metrics")
    ):
        return "evaluation block incomplete"
    metrics = evaluation.get("observable_metrics")
    if not isinstance(metrics, list) or not metrics:
        return "evaluation.observable_metrics must be a non-empty list"

    for key in ("contributors", "mechanism", "assumptions_and_limits"):
        items = section.get(key)
        if not isinstance(items, list) or not items:
            return f"{key} must be a non-empty list"

    if _contains_placeholder(section):
        return "contains TODO/placeholder values"
    return None


def load_corpus_ideas(root: Path = ROOT) -> list[dict[str, Any]]:
    """Load the frozen 46-idea corpus, sorted by frozen number."""
    path = root / "corpus" / "ideas.yaml"
    try:
        data = load_yaml(path)
    except FileNotFoundError as exc:
        raise CatalogError(f"missing corpus file: {path}") from exc
    except Exception as exc:  # noqa: BLE001 - surface any YAML error as a catalog error
        raise CatalogError(f"cannot parse corpus file {path}: {exc}") from exc
    ideas = data.get("ideas") if isinstance(data, dict) else None
    if not isinstance(ideas, list):
        raise CatalogError(f"{path} has no 'ideas' list")
    if len(ideas) != EXPECTED_IDEA_COUNT:
        raise CatalogError(f"corpus has {len(ideas)} ideas, expected {EXPECTED_IDEA_COUNT}")
    try:
        ordered = sorted(ideas, key=lambda item: int(item["number"]))
        actual = [(int(item["number"]), str(item["code"])) for item in ordered]
    except (KeyError, TypeError, ValueError) as exc:
        raise CatalogError(f"corpus idea entry is missing number/code: {exc}") from exc
    expected = [(number, f"M{number:02d}") for number in range(1, EXPECTED_IDEA_COUNT + 1)]
    if actual != expected:
        raise CatalogError("corpus numbering/codes must be M01..M46 in order 1..46")
    return ordered


def load_state(root: Path = ROOT) -> CatalogState:
    """Load corpus metadata and every complete section found under ``root``."""
    ideas = load_corpus_ideas(root)
    sections: dict[str, dict[str, Any]] = {}
    skipped: dict[str, str] = {}
    for idea in ideas:
        code = str(idea["code"])
        dir_name = f"{code}_{idea['slug']}"
        path = root / "ideas" / dir_name / "section.yaml"
        if not path.exists():
            skipped[code] = "missing section.yaml"
            continue
        try:
            section = load_yaml(path)
        except Exception as exc:  # noqa: BLE001 - any YAML error makes the section unusable
            skipped[code] = f"section.yaml parse error: {exc}"
            continue
        reason = section_incompleteness(section)
        if reason is not None:
            skipped[code] = reason
            continue
        sections[code] = section
    return CatalogState(ideas=ideas, sections=sections, skipped=skipped)


# ---------------------------------------------------------------------------
# Markdown helpers


def _text(value: Any) -> str:
    return re.sub(r"\s+", " ", str(value)).strip()


def _cell(value: Any) -> str:
    """Normalize a table cell and escape backslashes and pipe characters."""
    return _text(value).replace("\\", "\\\\").replace("|", "\\|")


def _table(headers: list[str], rows: list[list[Any]], align: list[str] | None = None) -> list[str]:
    aligns = align or ["---"] * len(headers)
    lines = ["| " + " | ".join(_cell(cell) for cell in headers) + " |"]
    lines.append("| " + " | ".join(aligns) + " |")
    for row in rows:
        lines.append("| " + " | ".join(_cell(cell) for cell in row) + " |")
    return lines


def _prose(value: Any) -> list[str]:
    text = str(value).strip()
    return text.splitlines() if text else [""]


def _blockquote(value: Any) -> list[str]:
    return [f"> {line}".rstrip() for line in _prose(value)]


def _yes_no(value: Any) -> str:
    return "yes" if bool(value) else "no"


def _code_range(codes: list[str]) -> str:
    if not codes:
        return ""
    if len(codes) == 1:
        return codes[0]
    first, last = codes[0], codes[-1]
    if int(first[1:]) + len(codes) - 1 == int(last[1:]):
        return f"{first}\u2013{last}"
    return ", ".join(codes)


def _source_links(section: Mapping[str, Any]) -> str:
    source = section["source"]
    pieces: list[str] = []
    anchor = _text(source.get("anchor", ""))
    url = _text(source.get("url", ""))
    published = _text(source.get("published", ""))
    if anchor:
        pieces.append(f"[source anchor]({anchor})")
    if url:
        pieces.append(f"[article]({url})")
    if published:
        pieces.append(f"published {published}")
    return " \u2014 ".join(pieces)


# ---------------------------------------------------------------------------
# Per-idea README


def render_idea_readme(section: dict[str, Any]) -> str:
    """Render the human-readable README for one complete idea section."""
    reason = section_incompleteness(section)
    if reason is not None:
        raise CatalogError(f"cannot render incomplete section: {reason}")

    model = section["gnn_model"]
    interop = section["interoperability"]
    evaluation = section["evaluation"]
    source = section["source"]
    contributors = ", ".join(_text(name) for name in section["contributors"])
    code = _text(section["code"])

    lines: list[str] = [
        GENERATED_MARKER,
        "",
        f"# {code} \u2014 {_text(section['title'])}",
        "",
        "> **Generated file.** This page is generated from [`section.yaml`](section.yaml) and",
        "> frozen corpus metadata in [`corpus/ideas.yaml`](../../corpus/ideas.yaml) by",
        "> `scripts/build_repo.py`. Do not edit it by hand: edit `section.yaml` (and",
        "> `model.gnn.md` for GNN matrices) and rerun the builder.",
        "",
        "[Ideas catalog](../README.md) \u00b7 [Authoring guide](../../docs/model_authoring.md) \u00b7 "
        "[Claims and limits](../../docs/claims_and_limits.md) \u00b7 "
        "[Verification](../../docs/verification.md)",
        "",
        "## Metadata",
        "",
    ]

    meta_rows = [
        ["Code", f"`{code}`"],
        ["Number", str(int(section["number"]))],
        ["GNN model name", _text(model["name"])],
        ["Part", f"{int(section['part'])} \u2014 {_text(section['part_title'])}"],
        ["Section", _text(section["section"])],
        ["Title", _text(section["title"])],
        ["Contributors", contributors],
        ["Contributor team", _text(section["contributor_team"])],
        ["Source heading", _text(source["heading"])],
        ["Source", _source_links(section)],
        ["Idea kind", f"`{_text(section['idea_kind'])}`"],
        ["Call to builders", _yes_no(section["call_to_builders"])],
    ]
    lines += _table(["Field", "Value"], meta_rows)
    lines.append("")

    lines += [
        "## Idea and request",
        "",
        "### Thesis",
        "",
        *_prose(section["thesis"]),
        "",
        "### Request or prediction",
        "",
        *_prose(section["request_or_prediction"]),
        "",
        "### Source excerpt",
        "",
        *_blockquote(source["excerpt"]),
        "",
        f"Source: [{_text(source['heading'])}]({_text(source['anchor'])}) from the "
        f"[article]({_text(source['url'])}) (published {_text(source['published'])}).",
        "",
        "### Mechanism",
        "",
    ]
    for index, step in enumerate(section["mechanism"], start=1):
        lines.append(f"{index}. {_text(step)}")
    lines += [
        "",
        "### Bottleneck",
        "",
        *_prose(section["bottleneck"]),
        "",
        "## GNN model",
        "",
        "Model file: [`model.gnn.md`](model.gnn.md). The canonical GNN v1 sections and",
        "concrete numeric parameters (`A`, `B`, `C`, `D`, `E`) live in that file; this",
        "model card is the structured summary from `section.yaml`.",
        "",
        f"- **Model class:** `{_text(model['model_class'])}`",
        f"- **Decision maker:** {_text(model['decision_maker'])}",
        f"- **Preference (`C`):** {_text(model['preference'])}",
        f"- **Dynamics (`B`):** {_text(model['dynamics'])}",
        f"- **Prior (`D`):** {_text(model['prior'])}",
        f"- **Key tradeoff:** {_text(model['key_tradeoff'])}",
        f"- **Horizon:** {int(model['horizon'])} steps",
        "",
    ]

    for heading, key in (
        ("Hidden states (`s`)", "hidden_states"),
        ("Observations (`o`)", "observations"),
        ("Actions (`u`)", "actions"),
    ):
        lines += [f"### {heading}", ""]
        rows = [
            [str(int(item["index"])), _text(item["name"]), _text(item["meaning"])]
            for item in model[key]
        ]
        lines += _table(["Index", "Name", "Meaning"], rows, align=["---:", "---", "---"])
        lines.append("")

    lines += [
        "## Interoperability",
        "",
        "Ports are the typed inputs and outputs used to compose models into cross-model",
        "chains.",
        "",
        "### Consumes",
        "",
    ]
    consumes = [
        [f"`{_text(port['port'])}`", f"`{_text(port['semantic_type'])}`", _text(port["description"])]
        for port in interop["consumes"]
    ]
    lines += _table(["Port", "Semantic type", "Description"], consumes)
    lines += ["", "### Exposes", ""]
    exposes = [
        [f"`{_text(port['port'])}`", f"`{_text(port['semantic_type'])}`", _text(port["description"])]
        for port in interop["exposes"]
    ]
    lines += _table(["Port", "Semantic type", "Description"], exposes)
    lines.append("")

    lines += [
        "## Evaluation signals",
        "",
        "These signals are conditional: what evidence would support or count against the",
        "thesis if someone tested it. They are not results observed by this project.",
        "",
        f"- **Success signal:** {_text(evaluation['success_signal'])}",
        f"- **Failure signal:** {_text(evaluation['failure_signal'])}",
        "- **Observable metrics:**",
    ]
    for metric in evaluation["observable_metrics"]:
        lines.append(f"  - {_text(metric)}")
    lines += ["", "## Assumptions and limits", ""]
    for limit in section["assumptions_and_limits"]:
        lines.append(f"- {_text(limit)}")
    lines += [
        "",
        "## Evidence",
        "",
        "Repository-relative paths:",
        "",
        "- Evidence guide: `evidence/README.md`",
        f"- Model evidence path: `evidence/models/{code}/summary.json`",
        "",
        "These are paths only. This generated README does not report, summarize, or assert",
        "any validation, simulation, or interoperability result; read the evidence files",
        "for outputs of actual runs, and see [`docs/verification.md`](../../docs/verification.md)",
        "for the verification ladder.",
    ]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# Ideas catalog


def render_ideas_index(
    ideas: list[dict[str, Any]],
    sections: Mapping[str, dict[str, Any]],
) -> str:
    """Render ``ideas/README.md`` for all 46 planned ideas.

    ``sections`` holds the complete sections available for this build; ideas
    without one are still listed from frozen corpus metadata and marked pending.
    """
    ordered = sorted(ideas, key=lambda item: int(item["number"]))
    complete_codes = set(sections)
    pending = [str(item["code"]) for item in ordered if str(item["code"]) not in complete_codes]

    lines: list[str] = [
        GENERATED_MARKER,
        "",
        "# Ideas \u2014 a16z Big Ideas 2027 as GNN models",
        "",
        "> **Generated catalog.** This file is generated from [`corpus/ideas.yaml`](../corpus/ideas.yaml)",
        "> and each idea's `section.yaml` by `scripts/build_repo.py`. Do not edit it by hand.",
        "> Regenerate with `python scripts/build_repo.py`; check drift with",
        "> `python scripts/build_repo.py --check`.",
        "",
        "All 46 contributions in a16z's *Big Ideas 2027* (Part 1: 21, Part 2: 25) have one",
        "directory each: a standalone 3x3x3 categorical POMDP (`model.gnn.md`), a structured",
        "section (`section.yaml`), and a generated overview (`README.md`). Each model is an",
        "illustrative formalization of the contribution's decision structure, not an",
        "empirical forecast or a test of the thesis (see",
        "[`docs/claims_and_limits.md`](../docs/claims_and_limits.md)).",
        "",
        "## Counts",
        "",
        "### By part",
        "",
    ]

    part_titles: dict[int, str] = {}
    part_counts: Counter[int] = Counter()
    for idea in ordered:
        part = int(idea["part"])
        part_titles.setdefault(part, _text(idea["part_title"]))
        part_counts[part] += 1
    part_rows = [
        [str(part), part_titles[part], str(part_counts[part])]
        for part in sorted(part_counts)
    ]
    part_rows.append(["**Total**", "", f"**{sum(part_counts.values())}**"])
    lines += _table(["Part", "Part title", "Ideas"], part_rows, align=["---:", "---", "---:"])
    lines += ["", "### By section group", ""]

    group_order: list[tuple[int, str]] = []
    group_codes: dict[tuple[int, str], list[str]] = {}
    for idea in ordered:
        key = (int(idea["part"]), _text(idea["section"]))
        if key not in group_codes:
            group_order.append(key)
            group_codes[key] = []
        group_codes[key].append(str(idea["code"]))
    group_rows = [
        [str(part), section_name, str(len(group_codes[(part, section_name)])), _code_range(group_codes[(part, section_name)])]
        for part, section_name in group_order
    ]
    group_rows.append(
        [
            "**Total**",
            "",
            f"**{sum(len(codes) for codes in group_codes.values())}**",
            f"**{_code_range([str(item['code']) for item in ordered])}**",
        ]
    )
    lines += _table(["Part", "Section group", "Ideas", "Codes"], group_rows, align=["---:", "---", "---:", "---"])
    lines.append("")

    lines += ["## Catalog", ""]
    lines.append("Rows follow frozen publication order (`M01`\u2013`M46`). Each code links to the")
    lines.append("idea README; the last column links to the model specification and the structured")
    lines.append("section source.")
    if pending:
        lines.append(
            f"Rows marked *pending* ({len(pending)} of {len(ordered)}) have a missing or incomplete"
        )
        lines.append("section in this checkout; run the full builder once all 46 sections are complete.")
    lines.append("")

    rows: list[list[Any]] = []
    for idea in ordered:
        code = str(idea["code"])
        number = int(idea["number"])
        dir_name = f"{code}_{idea['slug']}"
        if code in complete_codes:
            code_cell = f"[{code}]({dir_name}/README.md)"
        else:
            code_cell = f"{code} *(pending)*"
        files_cell = (
            f"[model.gnn.md]({dir_name}/model.gnn.md) \u00b7 "
            f"[section.yaml]({dir_name}/section.yaml)"
        )
        rows.append(
            [
                str(number),
                code_cell,
                _text(idea["planned_model_name"]),
                _text(idea["title"]),
                ", ".join(_text(name) for name in idea["contributors"]),
                _text(idea["contributor_team"]),
                _text(idea["section"]),
                files_cell,
            ]
        )
    lines += _table(
        ["#", "Code", "GNN model name", "Big Idea title", "Contributors", "Team", "Section", "Files"],
        rows,
        align=["---:", "---", "---", "---", "---", "---", "---", "---"],
    )
    lines += [
        "",
        "## How to read an idea section",
        "",
        "Each idea directory `ideas/Mxx_<slug>/` contains:",
        "",
        "- `README.md` \u2014 generated overview of the contribution and its model (metadata,",
        "  idea and request, GNN model card, interoperability ports, evaluation signals,",
        "  assumptions and limits). Generated from `section.yaml`; never hand-edit.",
        "- `section.yaml` \u2014 structured source of truth for the idea and its model card,",
        "  conforming to [`schema/section.schema.json`](../schema/section.schema.json) when",
        "  complete, with frozen metadata from `corpus/ideas.yaml`.",
        "- `model.gnn.md` \u2014 standalone GNN v1 categorical POMDP in canonical GNN sections.",
        "  The numeric matrices and vectors (`A`, `B`, `C`, `D`, `E`) live only in this",
        "  file; the README summarizes them qualitatively.",
        "- Evidence \u2014 once collected, per-model outputs live at",
        "  `evidence/models/<code>/summary.json` and validation results at",
        "  `evidence/validation.json`. Generated READMEs point to these paths and never",
        "  report or assert results.",
        "",
        "Reading order for a section: metadata (attribution and frozen identifiers) \u2192",
        "\"idea and request\" (thesis, request or prediction, verbatim source excerpt,",
        "mechanism, bottleneck) \u2192 \"GNN model\" (decision maker, three hidden states,",
        "three observations, three actions, preference/dynamics/prior, key tradeoff,",
        "horizon) \u2192 \"interoperability\" (consumed and exposed signal ports) \u2192",
        "\"evaluation signals\" (what would support or count against the thesis if tested)",
        "\u2192 \"assumptions and limits\" \u2192 evidence paths.",
        "",
        "See [`docs/architecture.md`](../docs/architecture.md) for the repository workflow,",
        "[`docs/verification.md`](../docs/verification.md) for how artifacts are checked,",
        "[`docs/claims_and_limits.md`](../docs/claims_and_limits.md) for scope, and",
        "[`docs/model_authoring.md`](../docs/model_authoring.md) for authoring guidance.",
    ]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# Build / check orchestration


def _has_generated_marker(text: str) -> bool:
    return GENERATED_MARKER in text[:500]


def _read_existing(path: Path) -> str | None:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return None


def expected_files(
    root: Path = ROOT,
    *,
    only_existing: bool = False,
) -> tuple[dict[Path, str], list[str], list[str]]:
    """Compute expected generated files.

    Returns ``(outputs, warnings, errors)``. In default mode any missing or
    incomplete section is an error and no outputs are produced. With
    ``only_existing=True`` such ideas are skipped with a warning, and the index
    marks them pending.
    """
    root = Path(root).resolve()
    state = load_state(root)
    warnings: list[str] = []
    errors: list[str] = []
    skipped_codes = [str(idea["code"]) for idea in state.ideas if str(idea["code"]) in state.skipped]
    if skipped_codes:
        if only_existing:
            warnings.append(
                f"--only-existing: skipping {len(skipped_codes)} idea(s) with missing or incomplete "
                f"sections: {', '.join(skipped_codes)}"
            )
        else:
            details = "; ".join(f"{code}: {state.skipped[code]}" for code in skipped_codes)
            errors.append(
                f"{len(skipped_codes)} of {len(state.ideas)} idea sections are missing or incomplete "
                f"({details}); run scripts/build_repo.py --only-existing for a partial dev build"
            )
            return {}, warnings, errors

    outputs: dict[Path, str] = {}
    outputs[root / "ideas" / "README.md"] = render_ideas_index(state.ideas, state.sections)
    for idea in state.ideas:
        code = str(idea["code"])
        if code not in state.sections:
            continue
        dir_name = f"{code}_{idea['slug']}"
        outputs[root / "ideas" / dir_name / "README.md"] = render_idea_readme(state.sections[code])
    return outputs, warnings, errors


def _run(root: Path, *, only_existing: bool, check: bool) -> BuildResult:
    root = Path(root).resolve()
    outputs, warnings, errors = expected_files(root, only_existing=only_existing)
    result = BuildResult(mode="check" if check else "build", warnings=list(warnings), errors=list(errors))
    if errors:
        result.ok = False
        return result

    existing = {path: _read_existing(path) for path in outputs}
    unsafe = [path for path, text in existing.items() if text is not None and not _has_generated_marker(text)]
    if unsafe:
        for path in unsafe:
            result.errors.append(f"refusing to overwrite non-generated file: {path.relative_to(root).as_posix()}")
        result.ok = False
        return result

    if check:
        for path, content in outputs.items():
            relative = path.relative_to(root).as_posix()
            result.considered.append(relative)
            current = existing[path]
            if current is None:
                result.missing.append(relative)
            elif current == content:
                result.unchanged.append(relative)
            else:
                result.stale.append(relative)
        result.ok = not result.stale and not result.missing
        return result

    for path, content in outputs.items():
        relative = path.relative_to(root).as_posix()
        result.considered.append(relative)
        current = existing[path]
        if current == content:
            result.unchanged.append(relative)
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        result.written.append(relative)
    result.ok = True
    return result


def build_repo(root: Path = ROOT, *, only_existing: bool = False) -> BuildResult:
    """Write all expected generated READMEs under ``root``."""
    return _run(root, only_existing=only_existing, check=False)


def check_repo(root: Path = ROOT, *, only_existing: bool = False) -> BuildResult:
    """Check generated READMEs under ``root`` without writing anything."""
    return _run(root, only_existing=only_existing, check=True)


def format_build_result(result: BuildResult, verbose: bool = False) -> str:
    """Format a human-readable summary for the CLI and logs."""
    lines: list[str] = []
    for warning in result.warnings:
        lines.append(f"WARNING: {warning}")
    for error in result.errors:
        lines.append(f"ERROR: {error}")
    for relative in result.stale:
        lines.append(f"  STALE {relative}")
    for relative in result.missing:
        lines.append(f"  MISSING {relative}")
    if verbose:
        for relative in result.unchanged:
            lines.append(f"  OK {relative}" if result.mode == "check" else f"  UNCHANGED {relative}")
        for relative in result.written:
            lines.append(f"  WROTE {relative}")
    if result.mode == "check":
        if result.ok:
            lines.append(f"OK  {len(result.unchanged)} generated file(s) up to date")
        elif result.stale or result.missing:
            lines.append(
                f"FAIL  {len(result.stale)} stale, {len(result.missing)} missing "
                "(run scripts/build_repo.py to regenerate)"
            )
        else:
            lines.append("FAIL  catalog check could not run")
    elif result.ok:
        lines.append(f"OK  wrote {len(result.written)}, unchanged {len(result.unchanged)} generated file(s)")
    else:
        lines.append("FAIL  no files written")
    return "\n".join(lines)
