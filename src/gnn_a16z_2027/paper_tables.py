"""Per-format table rendering for the gnn-a16z-2027 manuscript.

A single :class:`TableSpec` is rendered three ways:

* Markdown/GFM literal pipe table with a bold caption paragraph and note;
* LaTeX ``table`` + ``tabularx`` (or ``longtable``) with booktabs rules,
  caption, label, and note;
* HTML/Markdown hybrid used by the HTML leg: a pipe table is fed through
  Pandoc (so inline math becomes MathML), wrapped in HTML comment markers
  that :func:`postprocess_html_tables` converts into real ``<caption>``,
  ``scope="col"`` headers, and a styled table note.

Numbers are assigned by the caller (a :class:`TableRegistry`), never typed
by hand in prose.
"""

from __future__ import annotations

import html as html_lib
import re
from dataclasses import dataclass, field
from typing import Any

from .formalisms import md_inline_to_latex


@dataclass
class TableSpec:
    label: str
    caption: str
    columns: list[str]
    rows: list[list[str]]
    align: list[str] = field(default_factory=list)
    note: str = ""
    number: int | None = None
    numbered: bool = True
    long: bool = False
    font: str = "small"
    latex_colspec: str | None = None
    latex_rows: list[list[str]] | None = None

    @property
    def tag(self) -> str:
        if self.numbered and self.number is not None:
            return f"Table {self.number}"
        return "Table"

    def caption_with_number(self) -> str:
        if self.numbered and self.number is not None:
            return f"Table {self.number}. {self.caption}"
        return self.caption

    def check(self) -> None:
        if len(self.columns) == 0:
            raise ValueError(f"table {self.label}: no columns")
        if self.align and len(self.align) != len(self.columns):
            raise ValueError(f"table {self.label}: align length mismatch")
        for i, row in enumerate(self.rows):
            if len(row) != len(self.columns):
                raise ValueError(
                    f"table {self.label}: row {i} has {len(row)} cells, expected {len(self.columns)}"
                )


class TableRegistry:
    """Ordered registry assigning table numbers in document order."""

    def __init__(self, *, start: int = 1) -> None:
        self._specs: dict[str, TableSpec] = {}
        self._order: list[str] = []
        self._next = start

    def add(self, spec: TableSpec) -> TableSpec:
        spec.check()
        if spec.label in self._specs:
            raise ValueError(f"duplicate table label {spec.label}")
        if spec.numbered:
            if spec.number is None:
                spec.number = self._next
                self._next += 1
            else:
                self._next = max(self._next, spec.number + 1)
        self._specs[spec.label] = spec
        self._order.append(spec.label)
        return spec

    def get(self, label: str) -> TableSpec:
        try:
            return self._specs[label]
        except KeyError as exc:
            raise KeyError(f"unknown table label {label!r}") from exc

    def number(self, label: str) -> int:
        spec = self.get(label)
        if spec.number is None:
            raise KeyError(f"table {label!r} is unnumbered")
        return spec.number

    def ref(self, label: str) -> str:
        spec = self.get(label)
        return f"Table {spec.number}" if spec.number is not None else "the table"

    def labels(self) -> list[str]:
        return list(self._order)

    def specs(self) -> list[TableSpec]:
        return [self._specs[label] for label in self._order]

    def __len__(self) -> int:
        return len(self._order)


_MD_PIPE_RE = re.compile(r"(?<!\\)\|")


def _md_cell(text: Any) -> str:
    s = re.sub(r"\s+", " ", str(text)).strip()
    if not s:
        return " "
    # Keep inline math/backticks; escape literal pipes and newlines.
    s = s.replace("\n", " ")
    s = _MD_PIPE_RE.sub(r"\|", s)
    return s


def _markdown_pipe_table(spec: TableSpec) -> str:
    align = spec.align or ["l"] * len(spec.columns)
    lines = [
        "| " + " | ".join(_md_cell(c) for c in spec.columns) + " |",
        "| " + " | ".join("---:" if a in {"r", "R"} else ":---:" if a == "c" else "---" for a in align) + " |",
    ]
    for row in spec.rows:
        lines.append("| " + " | ".join(_md_cell(c) for c in row) + " |")
    return "\n".join(lines)


def render_markdown_table(spec: TableSpec, *, include_caption: bool = True) -> str:
    """GFM pipe table with bold caption paragraph and note below."""
    parts: list[str] = []
    if include_caption:
        parts.append(f"**{spec.caption_with_number()}**")
        parts.append("")
    parts.append(_markdown_pipe_table(spec))
    if spec.note:
        parts.append("")
        parts.append(f"*Note.* {spec.note.strip()}")
    return "\n".join(parts).rstrip() + "\n"


def render_html_table_markdown(spec: TableSpec) -> str:
    """Markdown pipe table + HTML comment markers for HTML post-processing."""
    cap = spec.caption_with_number()
    cap_clean = re.sub(r"\s+", " ", cap).replace("--", "–")
    # Escape the delimiter/comment terminator; captions are plain text.
    cap_clean = cap_clean.replace("-->", "—>")
    parts = [
        f"<!--GNNCAP:{spec.label}|{cap_clean}-->",
        "",
        _markdown_pipe_table(spec),
        "",
    ]
    if spec.note:
        note_clean = re.sub(r"\s+", " ", spec.note).replace("-->", "—>")
        parts.extend([f"<!--GNNNOTE:{spec.label}|{note_clean}-->", ""])
    return "\n".join(parts).rstrip() + "\n"


def _latex_colspec(spec: TableSpec) -> str:
    if spec.latex_colspec:
        return spec.latex_colspec
    align = spec.align or ["L"] + ["l"] * (len(spec.columns) - 1)
    tokens: list[str] = []
    has_x = False
    for a in align:
        if a == "L":
            tokens.append(r">{\raggedright\arraybackslash}X")
            has_x = True
        elif a == "R":
            tokens.append(r">{\raggedleft\arraybackslash}X")
            has_x = True
        elif a == "C":
            tokens.append(r">{\centering\arraybackslash}X")
            has_x = True
        elif a in {"l", "c", "r"}:
            tokens.append(a)
        else:
            raise ValueError(f"table {spec.label}: unknown alignment {a!r}")
    if not has_x and tokens:
        # tabularx requires a stretchable column; make the widest text column X.
        first = tokens.pop(0)
        tokens.insert(0, r">{\raggedright\arraybackslash}X")
        _ = first
    return " ".join(tokens)


def _latex_cell(value: Any) -> str:
    text = re.sub(r"\s+", " ", str(value)).strip()
    if not text:
        return ""
    rendered = md_inline_to_latex(text)
    rendered = rendered.replace("′", "$'$").replace("−", "$-$")
    # Literal bars are used in row labels such as |Δ neg-EFE|; typeset them
    # safely in text mode (symbol math already uses \mid).
    rendered = rendered.replace("|", r"\textbar{}")
    return rendered


def render_latex_table(spec: TableSpec) -> str:
    """LaTeX table/tabularx or longtable with booktabs rules."""
    colspec = _latex_colspec(spec)
    latex_rows = spec.latex_rows
    header = " & ".join("\\textbf{" + _latex_cell(c) + "}" for c in spec.columns) + r" \\"

    def row_tex(index: int, row: list[str]) -> str:
        cells = latex_rows[index] if latex_rows is not None else [_latex_cell(c) for c in row]
        return " & ".join(cells) + r" \\"

    lines: list[str] = []
    if spec.long:
        lines.append(r"\begingroup\setlength{\tabcolsep}{4pt}" + "\\" + spec.font)
        lines.append(r"\begin{longtable}{@{}" + colspec + r"@{}}")
        if spec.numbered:
            lines.append(f"\\caption{{{_latex_cell(spec.caption)}}}\\label{{{spec.label}}}\\\\")
        lines.append(r"\toprule")
        lines.append(header)
        lines.append(r"\midrule")
        lines.append(r"\endfirsthead")
        lines.append(r"\toprule")
        lines.append(header)
        lines.append(r"\midrule")
        lines.append(r"\endhead")
        lines.append(r"\bottomrule")
        lines.append(r"\endfoot")
        for i, row in enumerate(spec.rows):
            lines.append(row_tex(i, row))
        lines.append(r"\end{longtable}")
        if not spec.numbered:
            lines.append(r"\addtocounter{table}{-1}")
        if spec.note:
            lines.append(
                r"\par\vspace{2pt}{\footnotesize\textit{Note.} " + _latex_cell(spec.note) + "}"
            )
        lines.append(r"\endgroup")
        return "```{=latex}\n" + "\n".join(lines) + "\n```\n"

    lines.append(r"\begin{table}[!htbp]")
    lines.append(r"\centering")
    lines.append("\\" + spec.font)
    lines.append(f"\\caption{{{_latex_cell(spec.caption)}}}\\label{{{spec.label}}}")
    lines.append(r"\begin{tabularx}{\linewidth}{@{}" + colspec + r"@{}}")
    lines.append(r"\toprule")
    lines.append(header)
    lines.append(r"\midrule")
    for i, row in enumerate(spec.rows):
        lines.append(row_tex(i, row))
    lines.append(r"\bottomrule")
    lines.append(r"\end{tabularx}")
    if spec.note:
        lines.append(
            r"\par\vspace{3pt}\begin{minipage}{\linewidth}\footnotesize\textit{Note.} "
            + _latex_cell(spec.note)
            + r"\end{minipage}"
        )
    lines.append(r"\end{table}")
    return "\n".join(lines) + "\n"


_GNNCAP_RE = re.compile(r"<!--GNNCAP:([A-Za-z0-9_.\-:]+)\|(.*?)-->", re.S)
_GNNNOTE_RE = re.compile(r"<!--GNNNOTE:([A-Za-z0-9_.\-:]+)\|(.*?)-->", re.S)


def postprocess_html_tables(html_text: str) -> str:
    """Inject captions, header scope, and notes into Pandoc HTML tables."""
    captions: dict[str, str] = {}
    notes: dict[str, str] = {}
    for m in _GNNCAP_RE.finditer(html_text):
        captions[m.group(1)] = m.group(2).strip()
    for m in _GNNNOTE_RE.finditer(html_text):
        notes[m.group(1)] = m.group(2).strip()

    out = html_text
    # Remove note comments first and mark the following paragraph.
    def note_repl(match: re.Match[str]) -> str:
        label = match.group(1)
        note = notes.get(label, "")
        note_html = html_lib.escape(note, quote=False)
        return f'<p class="table-note" data-table="{html_lib.escape(label)}"><em>Note.</em> {note_html}</p>'

    out = _GNNNOTE_RE.sub(note_repl, out)

    # Move caption comments into the immediately following table.
    def cap_repl(match: re.Match[str]) -> str:
        label = match.group(1)
        cap = captions.get(label, "")
        cap_html = html_lib.escape(cap, quote=False)
        return (
            f'\n<table id="tab-{html_lib.escape(label)}"><caption>{cap_html}</caption>'
            f"<!--GNN_CAPTION_PENDING:{html_lib.escape(label)}-->"
        )

    # The comment precedes the <table>; remove the comment and tag the table via a
    # two-step substitution so we keep a single, well-formed <table> element.
    def pre_table_sub(match: re.Match[str]) -> str:
        comment, table_start = match.group(0).split("<table", 1)
        cm = _GNNCAP_RE.search(comment)
        if not cm:
            return match.group(0)
        label = cm.group(1)
        cap = captions.get(label, "")
        cap_html = html_lib.escape(cap, quote=False)
        return f'<table id="tab-{html_lib.escape(label)}" data-table="{html_lib.escape(label)}"><caption>{cap_html}</caption>\n<table'

    # Replace marker+table pair directly (Pandoc may emit <table style=...>).
    out = re.sub(
        r"<!--GNNCAP:([A-Za-z0-9_.\-:]+)\|(.*?)-->\s*<table([^>]*)>",
        lambda m: (
            f"<table{m.group(3)} id=\"tab-{html_lib.escape(m.group(1))}\" "
            f"data-table=\"{html_lib.escape(m.group(1))}\">"
            f"<caption>{html_lib.escape(m.group(2).strip(), quote=False)}</caption>"
        ),
        out,
        flags=re.S,
    )
    # Drop any stray caption comments left behind.
    out = _GNNCAP_RE.sub("", out)

    # Add scope="col" to header cells inside <thead> ... </thead>.
    def add_scope(match: re.Match[str]) -> str:
        block = match.group(0)

        def th_repl(th: re.Match[str]) -> str:
            attrs = th.group(1) or ""
            if "scope=" in attrs:
                return th.group(0)
            return f"<th{attrs} scope=\"col\">"

        return re.sub(r"<th(\s[^>]*)?>", th_repl, block)

    out = re.sub(r"<thead[^>]*>.*?</thead>", add_scope, out, flags=re.S)
    return out
