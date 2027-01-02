"""Markdown, LaTeX, HTML, and PDF rendering helpers for gnn-a16z-2027.

Shared with :mod:`gnn_a16z_2027.paper`, which re-exports every
function under its original name. Import the builder at call time so either
module can be loaded first.
"""

from __future__ import annotations

import html as html_lib
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import TYPE_CHECKING, Any

from .abstracts import COVER_STEM as GRAPHICAL_ABSTRACT_COVER_STEM
from .formalisms import FormalismRegistry
from .paper_tables import (
    TableRegistry,
    render_html_table_markdown,
    render_latex_table,
    render_markdown_table,
)

if TYPE_CHECKING:
    from . import paper


def _yaml_front_matter(data: paper.PaperData) -> str:
    from . import paper

    lines = ["---"]
    lines.append(f"title: {json.dumps(paper.PAPER_TITLE, ensure_ascii=False)}")
    lines.append(f"subtitle: {json.dumps(paper.PAPER_SUBTITLE, ensure_ascii=False)}")
    lines.append(f"author: {json.dumps(paper.PAPER_AUTHOR, ensure_ascii=False)}")
    lines.append(f"date: {json.dumps(data.paper_date)}")
    lines.append(f"description: {json.dumps(paper.PAPER_DESCRIPTION, ensure_ascii=False)}")
    lines.append("keywords: [" + ", ".join(json.dumps(k, ensure_ascii=False) for k in paper.PAPER_KEYWORDS) + "]")
    lines.append("lang: en")
    lines.append("---")
    return "\n".join(lines) + "\n"


def _polish_cited_markdown(md: str) -> str:
    """Flatten citeproc's CSL div container into unnumbered anchored paragraphs."""
    from . import paper

    if md.startswith("---\n"):
        end = md.find("\n---\n", 4)
        if end != -1:
            md = md[end + 5 :]
    md = re.sub(r"^#{1,3}\s+References.*$", "# References", md, flags=re.M)
    lines = md.splitlines()
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^(:{3,})\s*\{#refs\b", line)
        if not m:
            out.append(line)
            i += 1
            continue
        open_colons = len(m.group(1))
        close_line = ":" * open_colons
        j = i + 1
        entries: list[tuple[str, str]] = []
        cur_id: str | None = None
        cur_text: list[str] = []
        while j < len(lines) and lines[j].strip() != close_line:
            ln = lines[j]
            em = re.match(r"^:{3,}\s*\{#(ref-[^ }\]]+)[^}]*\.csl-entry\}", ln)
            if cur_id is None:
                if em:
                    cur_id = em.group(1)
                    cur_text = []
            else:
                if ln.strip() == ":::" or ln.strip() == "":
                    if cur_text:
                        entries.append((cur_id, paper._norm_ws(" ".join(cur_text))))
                        cur_id = None
                        cur_text = []
                else:
                    cur_text.append(ln.strip())
            j += 1
        if cur_id is not None and cur_text:
            entries.append((cur_id, paper._norm_ws(" ".join(cur_text))))
        if not entries:
            out.append(line)
            i += 1
            continue
        for ref_id, text in entries:
            out.append(f'<a id="{ref_id}"></a>')
            out.append("")
            out.append(text)
            out.append("")
        i = j + 1
    polished = "\n".join(out)
    # Pandoc's author-date citeproc can emit nested bracket spans such as
    # [[Hucka et al.]{.nocase} 2003](#ref-hucka2003). Flatten those to ordinary
    # linked citations so the Markdown/HTML/LaTeX remain clean and no literal
    # '[[' sequence survives in the readable output.
    polished = re.sub(
        r"\[\[([^\]]+?)\]\{\.nocase\}([^\]]*?)\]\((#[^)]+)\)",
        lambda m: f"[{paper._norm_ws(m.group(1) + m.group(2))}]({m.group(3)})",
        polished,
        flags=re.S,
    )
    polished = re.sub(
        r"\\\[\\\[([A-Za-z]+):([A-Za-z0-9_.\-]+)\\\]\\\]",
        r"[[\1:\2]]",
        polished,
    )
    polished = re.sub(
        r"\[\[([^\]]+?)\]\]\((#[^)]+)\)",
        lambda m: f"[{paper._norm_ws(m.group(1))}]({m.group(2)})",
        polished,
        flags=re.S,
    )
    polished = re.sub(r"\n{3,}", "\n\n", polished).strip() + "\n"
    return polished


def _assemble_semantic_markdown(
    data: paper.PaperData,
    ctx: dict[str, str],
    root: Path,
    tables: TableRegistry,
    figures: dict[str, paper.FigureSpec],
    eqsets: dict[str, Any],
) -> str:
    from . import paper

    parts: list[str] = []
    if data.allow_partial:
        parts.append(
            f"> **Partial development build.** This build includes {len(data.sections)} of "
            f"{len(data.ideas)} model sections and was produced with `--allow-partial`; it is not "
            "the final manuscript.\n"
        )
    for name in paper.NARRATIVE_FILES:
        text = (root / "manuscript" / name).read_text(encoding="utf-8")
        rendered = paper._render_placeholders(text, ctx, source=name).rstrip()
        parts.append(rendered)
        if name == "00_abstract.md":
            parts.append(paper.render_model_index_block(data))
        if name == "02_methods.md":
            parts.append(paper.render_results(data, tables, figures, eqsets).rstrip())
    combined = "\n\n".join(p.strip() for p in parts).rstrip() + "\n"
    if paper.PLACEHOLDER_RE.search(combined):
        raise paper.PaperBuildError("Unresolved placeholder remains in combined Markdown")
    return combined


def _replace_markers(
    body: str,
    fmt: str,
    data: paper.PaperData,
    tables: TableRegistry,
    figures: dict[str, paper.FigureSpec],
    registry: FormalismRegistry,
    eqsets: dict[str, Any],
) -> str:
    from . import paper

    marker_re = re.compile(r"<!--GNN([A-Z]+):([A-Za-z0-9_.\-:]+)-->")

    def repl(match: re.Match[str]) -> str:
        kind, ident = match.group(1), match.group(2)
        if kind == "TABLE":
            spec = tables.get(ident)
            if fmt == "md":
                return "\n" + render_markdown_table(spec) + "\n"
            if fmt == "html":
                return "\n" + render_html_table_markdown(spec) + "\n"
            if fmt == "latex":
                return "\n" + render_latex_table(spec) + "\n"
        if kind == "FIG":
            fig = figures.get(ident)
            if fig is None:
                return ""
            return "\n" + paper.render_figure(fig, fmt) + "\n"
        if kind == "BLOCK":
            if ident == "graphical-abstracts":
                if fmt == "latex":
                    return ""
                return "\n" + paper.render_graphical_abstracts_front(data, fmt) + "\n"
            if ident == "formalisms":
                if fmt == "latex":
                    return "\n" + paper.render_formalisms_block_latex(registry) + "\n"
                return "\n" + paper.render_formalisms_block_markdown(registry) + "\n"
            if ident.startswith("modeleq-"):
                code = ident.split("-", 1)[1]
                eqset = eqsets.get(code)
                if eqset is None:
                    return ""
                if fmt == "latex":
                    return "\n" + paper.render_model_equations_latex(eqset) + "\n"
                return "\n" + paper.render_model_equations_markdown(eqset) + "\n"
        raise paper.PaperBuildError(f"unknown generated marker {match.group(0)!r}")

    return marker_re.sub(repl, body)


def _transform_anchors_for_latex(body: str) -> str:
    def repl(match: re.Match[str]) -> str:
        anchor = match.group(1)
        return f"\n\\phantomsection\\label{{{anchor}}}\n"

    return re.sub(r'<a id="([A-Za-z0-9_.\-:]+)"></a>', repl, body)


def _transform_headings_for_latex(body: str) -> str:
    out: list[str] = []
    in_fence = False
    for line in body.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence:
            out.append(line)
            continue
        m = re.match(r"^(#{1,3})\s+(.*)$", line)
        if not m:
            out.append(line)
            continue
        hashes, text = m.group(1), m.group(2).strip()
        nm = re.match(r"^(\d+(?:\.\d+)*)\s+(.*)$", text)
        if nm:
            out.append(f"{hashes} {nm.group(2).strip()}")
        else:
            if "{.unnumbered}" not in text:
                out.append(f"{hashes} {text} {{.unnumbered}}")
            else:
                out.append(f"{hashes} {text}")
    return "\n".join(out) + "\n"


def _render_variant(
    body: str,
    fmt: str,
    data: paper.PaperData,
    tables: TableRegistry,
    figures: dict[str, paper.FigureSpec],
    registry: FormalismRegistry,
    eqsets: dict[str, Any],
) -> str:
    from . import paper

    rendered = _replace_markers(body, fmt, data, tables, figures, registry, eqsets)
    model_eq_numbers = {f"{eq.number}" for eqset in eqsets.values() for eq in eqset.equations}
    rendered = paper.resolve_placeholders(rendered, registry, fmt=fmt, model_eq_numbers=model_eq_numbers)
    # Insert model anchors/labels after Pandoc citeproc so raw anchors are not
    # mangled into raw-inline HTML by the markdown writer.
    anchored_lines: list[str] = []
    for line in rendered.splitlines():
        hm = re.match(r"^##\s+\d+\.\d+\s+Model\s+\d+\s+\((M\d{2})\)", line)
        if hm:
            code = hm.group(1)
            if fmt == "latex":
                anchored_lines.append(line)
                anchored_lines.append(f"\\phantomsection\\label{{model-{code}}}")
                anchored_lines.append("")
                continue
            anchored_lines.append(f'<a id="model-{code}"></a>')
            anchored_lines.append("")
        anchored_lines.append(line)
    rendered = "\n".join(anchored_lines) + "\n"
    if fmt == "latex":
        rendered = _transform_anchors_for_latex(rendered)
        rendered = _transform_headings_for_latex(rendered)
    if re.search(r"<!--GNN(?:TABLE|FIG|BLOCK):", rendered):
        raise paper.PaperBuildError(f"unresolved generated marker remains in {fmt} variant")
    leftover = paper.FORMALISM_PLACEHOLDER_RE.search(rendered)
    if leftover:
        raise paper.PaperBuildError(f"unresolved formalism placeholder remains in {fmt} variant: {leftover.group(0)!r}")
    return rendered


def _run(cmd: list[str], *, cwd: Path, env: dict[str, str] | None = None, timeout: int = 300) -> subprocess.CompletedProcess[str]:
    from . import paper

    try:
        return subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True, env=env, timeout=timeout)
    except FileNotFoundError as exc:
        raise paper.PaperBuildError(f"required executable not found: {cmd[0]}") from exc
    except subprocess.TimeoutExpired as exc:
        raise paper.PaperBuildError(f"command timed out: {' '.join(cmd)}") from exc


def _build_env(paper_date: str) -> dict[str, str]:
    from . import paper

    env = os.environ.copy()
    env["SOURCE_DATE_EPOCH"] = paper._source_epoch(paper_date)
    env.setdefault("JAX_PLATFORMS", "cpu")
    return env


def _bookmark_label(text: Any) -> str:
    """ASCII-safe bookmark text without TeX-active characters."""
    from . import paper

    cleaned = paper._norm_ws(text)
    out = []
    for ch in cleaned:
        if ch.isascii() and (ch.isalnum() or ch in " .,:;()-_/+"):
            out.append(ch)
        elif ch in "\u2013\u2014":
            out.append("-")
        elif ch == "\u2019":
            out.append("'")
        elif ch.isspace():
            out.append(" ")
    value = re.sub(r"\s+", " ", "".join(out)).strip()
    return value or "Model"


def _latex_graphical_abstract_pages(data: paper.PaperData) -> str:
    """Raw LaTeX pages: cover graphical abstract (p. 1) + 46 idea plates (pp. 2-47)."""
    cover_pdf = f"figures/{GRAPHICAL_ABSTRACT_COVER_STEM}.pdf"
    lines: list[str] = [
        r"\thispagestyle{empty}",
        r"\pdfbookmark[1]{Cover graphical abstract}{ga-cover}",
        f"\\noindent\\includegraphics[width=\\textwidth]{{{cover_pdf}}}",
        r"\clearpage",
    ]
    idea_by_code = {str(idea["code"]): idea for idea in data.ideas}
    for index, code in enumerate(data.complete_codes):
        code = str(code)
        idea = idea_by_code.get(code, {"code": code})
        section = data.sections.get(code) or {}
        model = section.get("gnn_model") if isinstance(section, dict) else {}
        name = str((model or {}).get("name") or idea.get("planned_model_name") or code)
        if index == 0:
            lines.append(r"\pdfbookmark[1]{Idea Graphical Abstracts}{ga-section}")
        bookmark = _bookmark_label(f"{code} - {name}")
        lines.extend(
            [
                r"\thispagestyle{plain}",
                f"\\pdfbookmark[2]{{{bookmark}}}{{ga-{code}}}",
                f"\\noindent\\includegraphics[width=\\textwidth]{{figures/abstracts/{code}.pdf}}",
                r"\clearpage",
            ]
        )
    return "\n".join(lines) + "\n"


def _postprocess_tex(tex: str, data: paper.PaperData | None = None) -> str:
    # Pandoc emits hidelinks after header-includes; strip it so the preamble's
    # dark-red hyperref package options are the only active link policy.
    from . import paper

    tex = re.sub(r"\n?\s*hidelinks,?\n?", "\n", tex)
    if data is not None:
        # Replace the standard title page with the cover graphical abstract
        # (page 1) and the 46 full-page idea plates (pages 2-47), ahead of TOC.
        ga_pages = _latex_graphical_abstract_pages(data).rstrip()
        tex, count = re.subn(
            r"(?m)^\\maketitle\s*$",
            lambda _match: ga_pages + "\n",
            tex,
            count=1,
        )
        if count != 1:
            raise paper.PaperBuildError("Could not locate \\maketitle in generated LaTeX to insert graphical abstracts")
    else:
        # Legacy fallback (used only when no PaperData is supplied).
        tex = re.sub(r"(?m)^\\maketitle\s*$", "\\\\maketitle\n\\\\clearpage", tex, count=1)
    tex = re.sub(r"(\\tableofcontents\s*\n\})", r"\1\n\\clearpage", tex, count=1)
    return tex


def _find_pdf_engine() -> str | None:
    for name in ("tectonic", "xelatex", "pdflatex"):
        exe = shutil.which(name)
        if exe:
            return exe
    return None


def _tool_version(cmd: list[str]) -> str | None:
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
    except Exception:  # noqa: BLE001
        return None
    text = (proc.stdout or proc.stderr or "").strip().splitlines()
    return text[0].strip() if text else None


def _html_header(css_text: str) -> str:
    from . import paper

    meta = [
        f'<meta name="description" content="{html_lib.escape(paper.PAPER_DESCRIPTION)}">',
        f'<meta name="author" content="{html_lib.escape(paper.PAPER_AUTHOR)}">',
        f'<meta name="keywords" content="{html_lib.escape(", ".join(paper.PAPER_KEYWORDS))}">',
        f'<meta name="dcterms.date" content="{paper.PAPER_DATE}">',
        f'<meta name="citation_title" content="{html_lib.escape(paper.PAPER_TITLE)}">',
        f'<meta name="citation_author" content="{html_lib.escape(paper.PAPER_AUTHOR)}">',
        f'<meta name="citation_publication_date" content="{paper.PAPER_DATE}">',
        f'<meta name="citation_keywords" content="{html_lib.escape(", ".join(paper.PAPER_KEYWORDS))}">',
    ]
    return "\n".join(meta) + "\n<style>\n" + css_text + "\n</style>\n"


def _compile_pdf(
    tex_path: Path,
    pdf_path: Path,
    paper_date: str,
    figures_dir: Path | None = None,
) -> str:
    from . import paper

    engine = _find_pdf_engine()
    if engine is None:
        raise paper.PaperBuildError(
            "No LaTeX PDF engine found (looked for tectonic, xelatex, pdflatex). "
            "Install one or pass --skip-pdf."
        )
    engine_name = Path(engine).name
    env = _build_env(paper_date)
    with tempfile.TemporaryDirectory(prefix="gnn-a16z-paper-") as tmp:
        tmpdir = Path(tmp)
        local_tex = tmpdir / tex_path.name
        shutil.copy2(tex_path, local_tex)
        if figures_dir is not None and figures_dir.exists():
            link = tmpdir / "figures"
            try:
                link.symlink_to(figures_dir.resolve(), target_is_directory=True)
            except OSError:
                shutil.copytree(figures_dir, link)
        if engine_name == "tectonic":
            cmd = [engine, local_tex.name]
            proc = _run(cmd, cwd=tmpdir, env=env, timeout=600)
            outputs = [proc.stdout, proc.stderr]
        elif engine_name in {"xelatex", "pdflatex"}:
            cmd = [engine, "-interaction=nonstopmode", "-halt-on-error", local_tex.name]
            proc = _run(cmd, cwd=tmpdir, env=env, timeout=600)
            outputs = [proc.stdout, proc.stderr]
            if proc.returncode == 0:
                proc2 = _run(cmd, cwd=tmpdir, env=env, timeout=600)
                outputs.extend([proc2.stdout, proc2.stderr])
                proc = proc2
        else:
            raise paper.PaperBuildError(f"Unsupported PDF engine: {engine_name}")
        combined = "\n".join(outputs)
        if proc.returncode != 0:
            tail = combined.strip()[-2500:]
            raise paper.PaperBuildError(f"{engine_name} failed to compile the LaTeX manuscript:\n{tail}")
        if "Missing character:" in combined and "There is no" in combined:
            bad_lines = [ln for ln in combined.splitlines() if "Missing character" in ln][:10]
            raise paper.PaperBuildError(
                f"{engine_name} reported missing glyphs while compiling the manuscript:\n" + "\n".join(bad_lines)
            )
        produced = tmpdir / (local_tex.stem + ".pdf")
        if not produced.exists() or produced.stat().st_size == 0:
            raise paper.PaperBuildError(f"{engine_name} did not produce a PDF file")
        pdf_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(produced, pdf_path)
    return engine_name
