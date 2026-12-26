#!/usr/bin/env python3
"""Independent release acceptance audit for gnn-a16z-2027 (v3).

This audit is intentionally independent of the pipeline that produced the
artifacts: it validates sections and models in-repo, recomputes evidence
metrics and worked-example arithmetic from committed matrices/simulations,
checks cross-artifact hashes and invariants, verifies the manuscript manifest,
and inspects the rendered PDF layout and link colors.

Run with the project venv or the GNN venv:

    python scripts/audit_release.py
    python scripts/audit_release.py --json
    python scripts/audit_release.py --root /path/to/repo/copy

The PDF checks require Poppler command-line tools (``pdfinfo``, ``pdftotext``,
``pdfimages``, ``pdftohtml``).  They fail clearly when a required tool is
missing rather than silently skipping checks.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import math
import re
import shutil
import struct
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from jsonschema import Draft202012Validator  # noqa: E402

from gnn_a16z_2027 import validate as repo_validate  # noqa: E402
from gnn_a16z_2027.active_inference import (  # noqa: E402
    compute_metrics,
    decompose_efe,
    validate_matrices,
)
from gnn_a16z_2027.formalisms import build_formalism_registry  # noqa: E402
from gnn_a16z_2027.interop import parse_model_file  # noqa: E402
from gnn_a16z_2027.paths import load_yaml, loads_json_strict  # noqa: E402

EXPECTED_MODELS = 46
MODEL_CODES = tuple(f"M{i:02d}" for i in range(1, 47))
SUMMARY_FIGURES = (
    "fig_corpus_map.png",
    "fig_active_inference_dashboard.png",
    "fig_interop_chains.png",
)
NARRATIVE_FILES = (
    "00_abstract.md",
    "01_introduction.md",
    "02_methods.md",
    "04_discussion.md",
    "05_conclusion.md",
    "06_data_and_code.md",
)
SUPPORT_FILES = ("references.bib", "latex_preamble.tex", "paper.css", "publication.json")
PNG_WIDTH = 1860
GRAPHICAL_ABSTRACT_COUNT = 47
GRAPHICAL_ABSTRACT_PNG_HEIGHT = round(8.52 * 300)  # 2556 px at 300 dpi
GRAPHICAL_ABSTRACT_COVER_PNG = "manuscript/figures/graphical_abstract_cover.png"
GRAPHICAL_ABSTRACT_COVER_PDF = "manuscript/figures/graphical_abstract_cover.pdf"
PDF_TOOLS = ("pdfinfo", "pdftotext", "pdfimages", "pdftohtml")
EXPECTED_MARGIN_IN = 0.95
EXPECTED_MARGIN_PT = EXPECTED_MARGIN_IN * 72.0  # 68.4 pt
BASELINE_V1_SOURCE_SHA256 = (
    "f438afb4f1a0f89240179c2a6a3545abf93bf0ec75adb44da69a289a039e948b"
)
REQUIRED_AI_CHECKS = ("distinct_actions", "max_action_share", "preference_gain", "efe_recomputed")
REQUIRED_SENSITIVITY_CONDITIONS = (
    "default",
    "shifted_seeds",
    "short_horizon",
    "long_horizon",
    "third_seed_block",
)
PLACEHOLDER_RE = re.compile(
    r"\b(?:TODO|TBD|FIXME|PLACEHOLDER|XXX)\b|\{\{|\[\[",
    re.IGNORECASE,
)
HOST_SCRATCH_RE = re.compile(
    r"(?:/Users/|(?<![A-Za-z0-9_])/home/|/private/var/folders/|/var/folders/|/tmp/)[^\s\"'`<>)]*"
)
HEX64_RE = re.compile(r"^[0-9a-f]{64}$")
ALLOWED_PERMUTATIONS = ([0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0])
GFM_SEPARATOR_RE = re.compile(r"^\|(?:\s*:?-{3,}:?\s*\|)+$")
_JSON_CONTENT_CACHE: dict[str, tuple[Any, str | None]] = {}
_YAML_CONTENT_CACHE: dict[str, tuple[Any, str | None]] = {}


# ---------------------------------------------------------------------------
# Small helpers


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _finite_number(value: Any) -> bool:
    return _is_number(value) and math.isfinite(float(value))


def _first_nonfinite(value: Any, path: str = "$") -> str | None:
    if isinstance(value, float):
        if not math.isfinite(value):
            return path
    elif isinstance(value, dict):
        for key, item in value.items():
            hit = _first_nonfinite(item, f"{path}.{key}")
            if hit:
                return hit
    elif isinstance(value, (list, tuple)):
        for idx, item in enumerate(value):
            hit = _first_nonfinite(item, f"{path}[{idx}]")
            if hit:
                return hit
    return None


def _close(a: Any, b: Any, tol: float = 1e-9) -> bool:
    if not (_finite_number(a) and _finite_number(b)):
        return False
    return abs(float(a) - float(b)) <= tol


def _unwrap_vector(value: Any) -> Any:
    if (
        isinstance(value, (list, tuple))
        and len(value) == 1
        and isinstance(value[0], (list, tuple))
    ):
        return value[0]
    return value


def _to_floats(value: Any) -> Any:
    if isinstance(value, (list, tuple)):
        return [_to_floats(x) for x in value]
    if _is_number(value):
        return float(value)
    return value


def _matrices_equal(left: dict[str, Any] | None, right: dict[str, Any] | None, tol: float = 1e-12) -> bool:
    if not (isinstance(left, dict) and isinstance(right, dict)):
        return False
    for key in ("A", "B", "C", "D", "E"):
        a = _to_floats(left.get(key))
        b = _to_floats(right.get(key))
        if a is None or b is None:
            return False
        if not _same_nested_numbers(a, b, tol):
            return False
    return True


def _same_nested_numbers(a: Any, b: Any, tol: float) -> bool:
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_same_nested_numbers(x, y, tol) for x, y in zip(a, b, strict=True))
    if _is_number(a) and _is_number(b):
        return abs(float(a) - float(b)) <= tol
    return a == b


def _norm_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def _fmt_errors(errors: Any, limit: int = 6) -> str:
    if isinstance(errors, dict):
        items = [f"{k}: {v}" for k, v in errors.items()]
    elif isinstance(errors, (list, tuple)):
        items = [str(x) for x in errors]
    else:
        items = [str(errors)]
    if not items:
        return ""
    shown = "; ".join(items[:limit])
    if len(items) > limit:
        shown += f" (+{len(items) - limit} more)"
    return shown


def _float_list_stats(values: list[float]) -> dict[str, float]:
    n = len(values)
    if n == 0:
        return {"mean": 0.0, "std": 0.0, "min": 0.0, "max": 0.0}
    mean = sum(values) / n
    var = sum((x - mean) ** 2 for x in values) / n
    return {"mean": mean, "std": math.sqrt(var), "min": min(values), "max": max(values)}


def _normalized_entropy(values: list[float]) -> float:
    total = sum(max(0.0, float(x)) for x in values)
    if total <= 0:
        return 0.0
    out = 0.0
    for x in values:
        p = max(0.0, float(x)) / total
        if p > 1e-15:
            out -= p * math.log(p)
    return out / math.log(len(values)) if len(values) > 1 else 0.0


def _spearman(xs: list[float], ys: list[float]) -> float | None:
    if len(xs) != len(ys) or len(xs) < 2:
        return None

    def ranks(values: list[float]) -> list[float]:
        order = sorted(range(len(values)), key=lambda i: values[i])
        out = [0.0] * len(values)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1.0
            for k in range(i, j + 1):
                out[order[k]] = avg
            i = j + 1
        return out

    rx, ry = ranks(xs), ranks(ys)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry, strict=True))
    dx = sum((a - mx) ** 2 for a in rx)
    dy = sum((b - my) ** 2 for b in ry)
    if dx <= 0 or dy <= 0:
        return None
    return num / math.sqrt(dx * dy)


def _check_tex_links(tex: str) -> list[str]:
    errs: list[str] = []
    if "hidelinks" in tex:
        errs.append("active or residual 'hidelinks' token in generated LaTeX")
    if not re.search(r"\\definecolor\{linkred\}\{HTML\}\{B00020\}", tex):
        errs.append("missing \\definecolor{linkred}{HTML}{B00020}")
    compact = re.sub(r"\s+", " ", tex)
    for token in (
        "colorlinks=true",
        "linkcolor=linkred",
        "citecolor=linkred",
        "urlcolor=linkred",
        "filecolor=linkred",
    ):
        if token not in compact:
            errs.append(f"missing hyperref setting {token}")
    if not re.search(r"left\s*=\s*0\.95in", compact):
        errs.append("missing geometry left=0.95in")
    if not re.search(r"right\s*=\s*0\.95in", compact):
        errs.append("missing geometry right=0.95in")
    return errs


def _check_html_css_links(css_or_html: str) -> list[str]:
    errs: list[str] = []
    low = css_or_html.lower()
    if "--link: #b00020" not in low:
        errs.append("missing CSS --link: #B00020")
    if not re.search(r"a\s*\{[^}]*color\s*:\s*var\(--link\)", css_or_html, flags=re.S):
        errs.append("anchor rule does not use var(--link)")
    m = re.search(r"@media\s+print\s*\{(.*)\}\s*$", css_or_html, flags=re.S)
    print_block = m.group(1) if m else ""
    if not print_block:
        idx = css_or_html.find("@media print")
        print_block = css_or_html[idx:] if idx >= 0 else ""
    if not re.search(r"color\s*:\s*var\(--link\)", print_block):
        errs.append("print media does not keep links red (var(--link))")
    if re.search(r"a(?:\s*,\s*a:visited)?\s*\{[^}]*color\s*:\s*var\(--ink\)", print_block, flags=re.S):
        errs.append("print media forces anchors to body ink")
    return errs


def _check_gfm_tables(md: str) -> tuple[int, list[str]]:
    lines = md.splitlines()
    blocks = 0
    errs: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("|") and i + 1 < len(lines) and GFM_SEPARATOR_RE.match(lines[i + 1]):
            header_pipes = line.count("|")
            seps = [c.strip() for c in lines[i + 1].strip().strip("|").split("|")]
            if header_pipes < 2 or not seps:
                errs.append(f"line {i + 1}: malformed pipe table header")
                i += 1
                continue
            if len(seps) != header_pipes - 1:
                errs.append(f"line {i + 1}: separator column count mismatch")
            j = i + 2
            while j < len(lines) and lines[j].startswith("|"):
                if lines[j].replace("\\|", "").count("|") != header_pipes:
                    errs.append(f"line {j + 1}: row pipe count differs from header")
                j += 1
            blocks += 1
            i = j
        else:
            i += 1
    return blocks, errs


def _parse_pdf_bbox(html_text: str) -> dict[str, Any]:
    pages = []
    for match in re.finditer(
        r'<page width="([0-9.]+)" height="([0-9.]+)">(.*?)</page>',
        html_text,
        flags=re.S,
    ):
        width, height = float(match.group(1)), float(match.group(2))
        body = match.group(3)
        words = [
            (float(m.group(1)), float(m.group(3)))
            for m in re.finditer(
                r'<word xMin="([0-9.\-]+)" yMin="([0-9.\-]+)" xMax="([0-9.\-]+)" yMax="([0-9.\-]+)">',
                body,
            )
        ]
        pages.append({"width": width, "height": height, "words": words})
    return pages


def _check_pdf_layout(pages: list[dict[str, Any]]) -> tuple[list[str], str]:
    """Validate side margins and gross overflow from parsed pdftotext -bbox pages."""
    errs: list[str] = []
    if not pages:
        return ["pdftotext -bbox produced no pages"], "no pages parsed"
    widths = sorted({p["width"] for p in pages})
    heights = sorted({p["height"] for p in pages})
    if any(abs(w - 612.0) > 1.0 for w in widths):
        errs.append(f"unexpected page width(s): {widths}")
    if any(abs(h - 792.0) > 1.0 for h in heights):
        errs.append(f"unexpected page height(s): {heights}")
    page_width = widths[0]
    expected_margin = EXPECTED_MARGIN_PT
    all_xmin: list[float] = []
    all_xmax: list[float] = []
    gross_overflow: list[tuple[float, float]] = []
    mild_overflow = 0
    gross_limit = page_width - expected_margin + 11.0  # > 11 pt beyond the right text edge
    mild_limit = page_width - expected_margin + 1.5
    for page in pages:
        for xmin, xmax in page["words"]:
            all_xmin.append(xmin)
            all_xmax.append(xmax)
            if xmax > gross_limit:
                gross_overflow.append((xmin, xmax))
            if xmax > mild_limit:
                mild_overflow += 1
    if not all_xmin:
        return ["PDF has no extractable word boxes"], "no words"
    min_x = min(all_xmin)
    max_x = max(all_xmax)
    left_margin = min_x
    right_margin = page_width - max_x
    if abs(left_margin - expected_margin) > 2.5:
        errs.append(
            f"left text margin {left_margin:.2f} pt differs from expected {expected_margin:.2f} pt"
        )
    if abs(right_margin - expected_margin) > 3.0:
        errs.append(
            f"right text margin {right_margin:.2f} pt differs from expected {expected_margin:.2f} pt"
        )
    if gross_overflow:
        errs.append(f"{len(gross_overflow)} word(s) overflow grossly beyond the right text block")
    if mild_overflow:
        errs.append(f"{mild_overflow} word(s) overflow the right text block by >1.5 pt")
    detail = (
        f"pages={len(pages)}; text block x=[{min_x:.2f}, {max_x:.2f}] pt; "
        f"left margin={left_margin:.2f} pt ({left_margin / 72:.3f} in), "
        f"right margin={right_margin:.2f} pt ({right_margin / 72:.3f} in); "
        f"gross overflow words={len(gross_overflow)}, mild overflow={mild_overflow}"
    )
    return errs, detail


def _is_redish(hex_color: str) -> bool:
    if not isinstance(hex_color, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", hex_color):
        return False
    r = int(hex_color[1:3], 16)
    g = int(hex_color[3:5], 16)
    b = int(hex_color[5:7], 16)
    return r >= 140 and g <= 70 and b <= 90 and r >= 2 * g and r >= 1.8 * b


def _check_pdf_links(xml_text: str) -> tuple[list[str], str]:
    errs: list[str] = []
    font_colors = dict(
        re.findall(
            r'<fontspec id="([^"]+)"[^>]*color="(#[0-9a-fA-F]{6})"',
            xml_text,
        )
    )
    found_page = False
    link_colors: list[str] = []
    for page_match in re.finditer(r'<page number="([^"]+)"[^>]*>(.*?)</page>', xml_text, flags=re.S):
        body = page_match.group(2)
        plain = _norm_ws(re.sub(r"<[^>]+>", " ", body))
        if "Contents" not in plain and "Table of Contents" not in plain:
            continue
        found_page = True
        for text_match in re.finditer(r"<text[^>]*font=\"([^\"]+)\"[^>]*>(.*?)</text>", body, flags=re.S):
            fid, inner = text_match.group(1), text_match.group(2)
            if "<a href=" not in inner:
                continue
            color = font_colors.get(fid, "")
            link_colors.append(color)
        break
    if not found_page:
        errs.append("could not locate a contents page with links via pdftohtml")
    elif len(link_colors) < 10:
        errs.append(f"contents page yielded only {len(link_colors)} link spans")
    else:
        non_red = sorted({c for c in link_colors if not _is_redish(c)})
        if non_red:
            errs.append(f"contents-page link colors are not dark red: {non_red}")
    detail = f"link spans={len(link_colors)}, colors={sorted(set(link_colors))}"
    return errs, detail


def _check_all_pdf_links(xml_text: str) -> tuple[list[str], str]:
    """Check every body hyperlink span across the whole PDF renders dark red.

    Punctuation-only spans that pdftohtml can attach to a neighbouring link box
    and running-header/footer artifacts are excluded; every alphanumeric link
    span in the page body must use the dark-red link colour.
    """
    errs: list[str] = []
    font_colors = dict(
        re.findall(
            r'<fontspec id="([^"]+)"[^>]*color="(#[0-9a-fA-F]{6})"',
            xml_text,
        )
    )
    pages = re.findall(r'<page number="([^"]+)"[^>]*>(.*?)</page>', xml_text, flags=re.S)
    if not pages:
        return ["pdftohtml whole-document XML contained no pages"], "no pages"
    spans = 0
    external = 0
    internal = 0
    link_pages: set[str] = set()
    colors: set[str] = set()
    bad: list[str] = []
    seen_hrefs: set[str] = set()
    for page_number, body in pages:
        for match in re.finditer(r'<text([^>]*)>(.*?)</text>', body, flags=re.S):
            attrs, inner = match.group(1), match.group(2)
            if "<a href=" not in inner:
                continue
            font_match = re.search(r'font="([^"]+)"', attrs)
            font_id = font_match.group(1) if font_match else ""
            color = font_colors.get(font_id, "")
            top_match = re.search(r'top="([0-9.]+)"', attrs)
            top = float(top_match.group(1)) if top_match else 0.0
            for href, text_html in re.findall(r'<a href="([^"]*)"[^>]*>(.*?)</a>', inner, flags=re.S):
                clean = html.unescape(re.sub(r"<[^>]+>", "", text_html)).strip()
                if not re.search(r"[A-Za-z0-9]", clean):
                    continue
                if top < 100.0:  # running header / page-number band
                    continue
                spans += 1
                link_pages.add(page_number)
                colors.add(color)
                seen_hrefs.add(href)
                if href.startswith("http"):
                    external += 1
                else:
                    internal += 1
                if not _is_redish(color):
                    if len(bad) < 10:
                        bad.append(f"p.{page_number} {clean[:40]!r} color={color or 'n/a'}")
    if bad:
        errs.append(f"non-dark-red body link spans: {bad}")
    if spans < 400:
        errs.append(f"whole-document scan found only {spans} alphanumeric body link spans")
    if len(link_pages) < 80:
        errs.append(f"body links appear on only {len(link_pages)} pages")
    if external < 40 or internal < 100:
        errs.append(f"link mix unexpected (internal={internal}, external={external})")
    non_red = sorted(c for c in colors if not _is_redish(c))
    if non_red:
        errs.append(f"non-red link colours in whole-document scan: {non_red}")
    detail = (
        f"body link spans={spans}, pages={len(link_pages)}, colors={sorted(colors)}, "
        f"internal={internal}, external={external}, unique targets={len(seen_hrefs)}"
    )
    return errs, detail


def _check_png(path: Path) -> tuple[tuple[int, int] | None, str]:
    if not path.exists():
        return None, "missing"
    data = path.read_bytes()[:24]
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return None, "invalid PNG signature"
    if len(data) < 24:
        return None, "truncated PNG header"
    try:
        width, height = struct.unpack(">II", data[16:24])
    except struct.error:
        return None, "cannot read PNG dimensions"
    if path.stat().st_size <= 20_000:
        return (width, height), f"PNG too small ({path.stat().st_size} bytes)"
    return (width, height), ""


def _check_vector_pdf(path: Path) -> str:
    if not path.exists():
        return "missing"
    if path.stat().st_size <= 1000:
        return f"PDF too small ({path.stat().st_size} bytes)"
    data = path.read_bytes()
    if not data.startswith(b"%PDF-"):
        return "invalid PDF signature"
    if b"%%EOF" not in data[-2048:]:
        return "missing %%EOF trailer"
    return ""


# ---------------------------------------------------------------------------
# Audit accumulation and strict loaders


class Audit:
    def __init__(self, root: Path = ROOT) -> None:
        self.root = Path(root).resolve()
        self.results: list[tuple[str, bool, str]] = []
        self.json_errors: dict[str, str] = {}
        self.yaml_errors: dict[str, str] = {}
        self._json_cache: dict[str, Any] = {}
        self._yaml_cache: dict[str, Any] = {}

    def check(self, name: str, ok: bool, detail: str = "") -> bool:
        self.results.append((name, bool(ok), detail))
        return bool(ok)

    def section(self, title: str) -> None:
        self.results.append((f"== {title} ==", True, ""))

    @property
    def ok(self) -> bool:
        return all(ok for name, ok, _ in self.results if not name.startswith("== "))

    @property
    def summary_counts(self) -> dict[str, int]:
        checks = [(n, ok) for n, ok, _ in self.results if not n.startswith("== ")]
        passed = sum(1 for _, ok in checks if ok)
        return {"total": len(checks), "passed": passed, "failed": len(checks) - passed}

    def report(self) -> str:
        lines = []
        for name, ok, detail in self.results:
            if name.startswith("== "):
                lines.append(name)
            else:
                lines.append(
                    f"  [{'PASS' if ok else 'FAIL'}] {name}"
                    + (f" — {detail}" if detail else "")
                )
        counts = self.summary_counts
        lines.append("")
        lines.append(
            f"RELEASE AUDIT: {'PASS' if self.ok else 'FAIL'} "
            f"({counts['failed']} failing checks; {counts['passed']}/{counts['total']} passed)"
        )
        return "\n".join(lines)

    def json(self, rel: str) -> Any:
        if rel in self._json_cache:
            return self._json_cache[rel]
        path = self.root / rel
        data: Any = None
        if not path.exists():
            self.json_errors[rel] = "file missing"
        else:
            raw = path.read_bytes()
            digest = hashlib.sha256(raw).hexdigest()
            if digest in _JSON_CONTENT_CACHE:
                data, err = _JSON_CONTENT_CACHE[digest]
            else:
                try:
                    data = loads_json_strict(raw.decode("utf-8"))
                except Exception as exc:  # noqa: BLE001
                    err = f"invalid strict JSON: {exc}"
                    data = None
                else:
                    bad = _first_nonfinite(data)
                    err = f"non-finite number at {bad}" if bad else None
                    if bad:
                        data = None
                _JSON_CONTENT_CACHE[digest] = (data, err)
            if err:
                self.json_errors[rel] = err
                data = None
        self._json_cache[rel] = data
        return data

    def yaml(self, rel: str) -> Any:
        if rel in self._yaml_cache:
            return self._yaml_cache[rel]
        path = self.root / rel
        data: Any = None
        if not path.exists():
            self.yaml_errors[rel] = "file missing"
        else:
            raw = path.read_bytes()
            digest = hashlib.sha256(raw).hexdigest()
            if digest in _YAML_CONTENT_CACHE:
                data, err = _YAML_CONTENT_CACHE[digest]
            else:
                try:
                    data = load_yaml(path)
                except Exception as exc:  # noqa: BLE001
                    err = f"invalid strict YAML: {exc}"
                    data = None
                else:
                    bad = _first_nonfinite(data)
                    err = f"non-finite number at {bad}" if bad else None
                    if bad:
                        data = None
                _YAML_CONTENT_CACHE[digest] = (data, err)
            if err:
                self.yaml_errors[rel] = err
                data = None
        self._yaml_cache[rel] = data
        return data

    def read_text(self, rel: str) -> str | None:
        path = self.root / rel
        if not path.exists():
            return None
        try:
            return path.read_text(encoding="utf-8")
        except OSError:
            return None


# ---------------------------------------------------------------------------
# Audit sections


def _audit_corpus(a: Audit) -> tuple[list[dict[str, Any]], dict[str, Any] | None]:
    a.section("Corpus")
    corpus = a.yaml("corpus/ideas.yaml")
    ideas: list[dict[str, Any]] = []
    if isinstance(corpus, dict) and isinstance(corpus.get("ideas"), list):
        ideas = [x for x in corpus["ideas"] if isinstance(x, dict)]
        a.check("corpus/ideas.yaml parses strictly", True)
    else:
        a.check("corpus/ideas.yaml parses strictly", False, a.yaml_errors.get("corpus/ideas.yaml", "missing ideas list"))
    a.check("corpus has 46 ideas", len(ideas) == EXPECTED_MODELS, f"found {len(ideas)}")
    a.check("publication order M01-M46", [x.get("code") for x in ideas] == list(MODEL_CODES))
    a.check("numbering 1..46", [x.get("number") for x in ideas] == list(range(1, 47)))
    a.check(
        "part counts 21 + 25",
        sum(1 for x in ideas if x.get("part") == 1) == 21
        and sum(1 for x in ideas if x.get("part") == 2) == 25,
    )
    for field in ("code", "slug", "planned_model_name"):
        vals = [x.get(field) for x in ideas]
        a.check(f"unique {field}", len(vals) == len(set(vals)) and all(vals))
    manifest_rel = "corpus/manifest.json"
    manifest = a.json(manifest_rel)
    a.check("corpus/manifest.json parses strictly", isinstance(manifest, dict), a.json_errors.get(manifest_rel, ""))
    if isinstance(manifest, dict):
        a.check("manifest total_ideas == 46", manifest.get("total_ideas") == EXPECTED_MODELS)
        sources = manifest.get("sources") if isinstance(manifest.get("sources"), list) else []
        a.check("corpus manifest lists two sources", len(sources) == 2, f"found {len(sources)}")
        for src in sources:
            if not isinstance(src, dict):
                a.check("raw source metadata is an object", False)
                continue
            raw_file = src.get("raw_file")
            ok = False
            if isinstance(raw_file, str):
                p = a.root / raw_file
                ok = p.exists() and _sha256(p) == src.get("raw_sha256")
            a.check(f"raw sha256 matches {raw_file}", ok)
    else:
        a.check("manifest total_ideas == 46", False, "manifest unavailable")
        a.check("raw source hashes match", False, "manifest unavailable")
    return ideas, manifest if isinstance(manifest, dict) else None


def _audit_ideas(
    a: Audit, ideas: list[dict[str, Any]]
) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]], dict[str, str], dict[str, list[str]]]:
    a.section("Structured sections, GNN models, generated READMEs")
    schema_rel = "schema/section.schema.json"
    schema = a.json(schema_rel)
    validator = Draft202012Validator(schema) if isinstance(schema, dict) else None
    a.check(
        "schema/section.schema.json parses strictly",
        validator is not None,
        a.json_errors.get(schema_rel, "") if validator is None else "",
    )

    ideas_dir = a.root / "ideas"
    missing_dirs: list[str] = []
    missing_files: list[str] = []
    schema_errors: list[str] = []
    section_parse_errors: list[str] = []
    metadata_errors: list[str] = []
    excerpt_errors: list[str] = []
    placeholder_errors: list[str] = []
    active_errors: list[str] = []
    gnn_errors: list[str] = []
    matrix_errors: list[str] = []
    readme_errors: list[str] = []
    section_by_code: dict[str, dict[str, Any]] = {}
    parsed_matrices: dict[str, dict[str, Any]] = {}
    model_texts: dict[str, str] = {}
    fresh_errors_by_code: dict[str, list[str]] = {}

    def record_fresh(code: str, message: str) -> None:
        fresh_errors_by_code.setdefault(code, []).append(message)

    for idea in ideas:
        code = str(idea.get("code", ""))
        slug = str(idea.get("slug", ""))
        d_rel = f"ideas/{code}_{slug}"
        d = a.root / d_rel
        sp = d / "section.yaml"
        mp = d / "model.gnn.md"
        rp = d / "README.md"
        fresh_errors_by_code.setdefault(code, [])
        if not d.is_dir():
            missing_dirs.append(code)
            record_fresh(code, "missing idea directory")
            continue
        if not (sp.exists() and mp.exists()):
            missing_files.append(code)
            record_fresh(code, "missing section.yaml or model.gnn.md")
            continue
        stext = a.read_text(f"{d_rel}/section.yaml") or ""
        mtext = a.read_text(f"{d_rel}/model.gnn.md") or ""
        model_texts[code] = mtext

        # Placeholders scanned on raw text (case-insensitive, plus template markers).
        for fn, text in (("section.yaml", stext), ("model.gnn.md", mtext)):
            hit = PLACEHOLDER_RE.search(text)
            if hit:
                placeholder_errors.append(f"{code}/{fn}: {hit.group(0)!r}")
                record_fresh(code, f"placeholder in {fn}")

        sec = a.yaml(f"{d_rel}/section.yaml")
        if sec is None:
            section_parse_errors.append(f"{code}: {a.yaml_errors.get(f'{d_rel}/section.yaml', 'parse error')}")
            record_fresh(code, "section.yaml parse error")
            continue
        if not isinstance(sec, dict):
            section_parse_errors.append(f"{code}: section is not a mapping")
            record_fresh(code, "section.yaml is not a mapping")
            continue
        section_by_code[code] = sec

        if validator is not None:
            errs = sorted(validator.iter_errors(sec), key=lambda e: list(e.path))
            for err in errs[:6]:
                loc = ".".join(str(x) for x in err.path) or "$"
                schema_errors.append(f"{code}: schema {loc}: {err.message}")
                record_fresh(code, f"schema {loc}: {err.message}")
            if len(errs) > 6:
                schema_errors.append(f"{code}: +{len(errs) - 6} more schema errors")
        else:
            schema_errors.append(f"{code}: schema unavailable")
            record_fresh(code, "schema unavailable")

        meta_errs = repo_validate.validate_section_metadata(sec, idea)
        metadata_errors.extend(f"{code}: {e}" for e in meta_errs if isinstance(e, str))
        for e in meta_errs:
            if isinstance(e, str):
                record_fresh(code, e)
        # Verbatim excerpt check independent of the helper's TODO exemption.
        src = sec.get("source") if isinstance(sec.get("source"), dict) else {}
        excerpt = _norm_ws(str(src.get("excerpt", "")))
        paras = [_norm_ws(str(p)) for p in idea.get("paragraphs", []) if isinstance(p, str)]
        if not excerpt or not any(excerpt in p for p in paras):
            excerpt_errors.append(code)
            record_fresh(code, "source excerpt is not verbatim")

        try:
            todos = repo_validate.find_todos(sec)
            if todos:
                placeholder_errors.append(f"{code}: structured placeholder {todos[0]}")
                record_fresh(code, f"structured placeholder {todos[0]}")
        except Exception as exc:  # noqa: BLE001
            placeholder_errors.append(f"{code}: placeholder scan error {exc}")
            record_fresh(code, f"placeholder scan error {exc}")

        active = sec.get("active_inference")
        ai_errs = []
        if not isinstance(active, dict):
            ai_errs.append("missing active_inference mapping")
        else:
            for key in ("inference_problem", "epistemic_value", "pragmatic_value", "policy_reading"):
                val = active.get(key)
                if not isinstance(val, str) or not val.strip():
                    ai_errs.append(f"active_inference.{key} is empty/non-string")
                elif PLACEHOLDER_RE.search(val):
                    ai_errs.append(f"active_inference.{key} contains placeholder text")
        if ai_errs:
            active_errors.append(f"{code}: " + ", ".join(ai_errs))
            for msg in ai_errs:
                record_fresh(code, msg)

        if mp.exists():
            try:
                g_errs, secs = repo_validate.validate_gnn_text(mp, sec)
            except Exception as exc:  # noqa: BLE001
                g_errs = [f"validator exception: {exc}"]
            gnn_errors.extend(f"{code}: {e}" for e in g_errs)
            for e in g_errs:
                record_fresh(code, e)
            # Independent parse for cross-checking against extracted.json.
            try:
                parsed_model = parse_model_file(mp)
                mats = {
                    "A": [list(row) for row in parsed_model.A],
                    "B": [[list(row) for row in block] for block in parsed_model.B],
                    "C": list(parsed_model.C),
                    "D": list(parsed_model.D),
                    "E": list(parsed_model.E),
                }
                validate_matrices(mats["A"], mats["B"], mats["C"], mats["D"], mats["E"])
                parsed_matrices[code] = mats
            except Exception as exc:  # noqa: BLE001
                matrix_errors.append(f"{code}: model parameter parse/validation error: {exc}")
                record_fresh(code, f"model parameter parse/validation error: {exc}")

        if not rp.exists():
            readme_errors.append(f"{code}: missing README.md")
        else:
            rtxt = a.read_text(f"{d_rel}/README.md") or ""
            if f"figures/models/{code}.png" not in rtxt or "Active inference" not in rtxt:
                readme_errors.append(f"{code}: README missing figure link or Active Inference reading")
            if "Scholarship and modeling rationale" not in rtxt:
                readme_errors.append(f"{code}: README missing scholarship and modeling rationale")

    # Directory inventory.
    expected_dirs = {f"{x.get('code')}_{x.get('slug')}" for x in ideas}
    if ideas_dir.is_dir():
        actual_dirs = {
            p.name
            for p in ideas_dir.iterdir()
            if p.is_dir() and not p.name.startswith(".") and p.name != "__pycache__"
        }
        extra_dirs = sorted(actual_dirs - expected_dirs)
    else:
        extra_dirs = []
    a.check("idea directory inventory matches corpus", not missing_dirs and not extra_dirs,
            _fmt_errors([f"missing {missing_dirs[:5]}", f"extra {extra_dirs[:5]}"]))
    a.check("46 idea dirs have section.yaml + model.gnn.md", not missing_files, ",".join(missing_files[:10]))
    a.check("all 46 section.yaml parse as strict YAML (duplicate-key safe)", not section_parse_errors,
            _fmt_errors(section_parse_errors))
    a.check("all 46 section.yaml validate against JSON Schema (Draft 2020-12)", not schema_errors,
            _fmt_errors(schema_errors))
    a.check("all 46 sections match frozen corpus metadata", not metadata_errors, _fmt_errors(metadata_errors))
    a.check("all 46 source excerpts are verbatim corpus substrings", not excerpt_errors,
            ",".join(excerpt_errors[:10]))
    a.check("no placeholders in section.yaml/model.gnn.md", not placeholder_errors, _fmt_errors(placeholder_errors))
    a.check("all 46 sections have valid active_inference readings", not active_errors, _fmt_errors(active_errors))
    a.check("all 46 model.gnn.md pass in-repo GNN structure/matrix validation", not gnn_errors,
            _fmt_errors(gnn_errors))
    a.check("all 46 model matrices parse and validate strictly", not matrix_errors, _fmt_errors(matrix_errors))
    a.check("46 generated idea README.md files", not readme_errors, _fmt_errors(readme_errors))

    index_path = ideas_dir / "README.md"
    index_text = a.read_text("ideas/README.md")
    a.check("ideas/README.md exists", index_path.exists())
    index_text = index_text or ""
    missing_index = [x.get("code") for x in ideas if str(x.get("code")) not in index_text]
    missing_names = [x.get("planned_model_name") for x in ideas if str(x.get("planned_model_name")) not in index_text]
    a.check("ideas/README.md lists all 46 codes", not missing_index, ",".join(str(x) for x in missing_index[:10]))
    a.check("ideas/README.md lists all 46 model names", not missing_names, ",".join(str(x) for x in missing_names[:5]))
    return section_by_code, parsed_matrices, model_texts, fresh_errors_by_code


def _audit_standalone_evidence(
    a: Audit,
    ideas: list[dict[str, Any]],
    section_by_code: dict[str, dict[str, Any]],
    parsed_matrices: dict[str, dict[str, Any]],
    fresh_errors_by_code: dict[str, list[str]],
) -> dict[str, Any]:
    a.section("Standalone GNN evidence and provenance")
    ctx: dict[str, Any] = {
        "extracted": {},
        "simulations": {},
        "model_summaries": {},
        "provenances": {},
        "gnn_validations": {},
        "renders": {},
        "model_hashes": {},
        "rendered_hashes": {},
    }
    validation_rel = "evidence/validation.json"
    summary_rel = "evidence/summary.json"
    validation = a.json(validation_rel)
    summary = a.json(summary_rel)

    present_errors: list[str] = []
    provenance_errors: list[str] = []
    rendered_errors: list[str] = []
    gnn_val_errors: list[str] = []
    extract_errors: list[str] = []
    cross_parse_errors: list[str] = []
    sim_errors: list[str] = []
    summary_errors: list[str] = []

    per_model_files = (
        "gnn_validation.json",
        "extracted.json",
        "render.json",
        "rendered_pymdp.py",
        "rendered_pymdp.py.sha256",
        "simulation.json",
        "summary.json",
        "provenance.json",
    )

    for idea in ideas:
        code = str(idea.get("code", ""))
        slug = str(idea.get("slug", ""))
        model_rel = f"ideas/{code}_{slug}/model.gnn.md"
        model_name = idea.get("planned_model_name")
        base = f"evidence/models/{code}"
        for fn in per_model_files:
            if not (a.root / base / fn).exists():
                present_errors.append(f"{code}/{fn}")

        ext = a.json(f"{base}/extracted.json")
        sim = a.json(f"{base}/simulation.json")
        msum = a.json(f"{base}/summary.json")
        prov = a.json(f"{base}/provenance.json")
        gval = a.json(f"{base}/gnn_validation.json")
        render = a.json(f"{base}/render.json")
        ctx["extracted"][code] = ext
        ctx["simulations"][code] = sim
        ctx["model_summaries"][code] = msum
        ctx["provenances"][code] = prov
        ctx["gnn_validations"][code] = gval
        ctx["renders"][code] = render

        model_path = a.root / model_rel
        model_hash = _sha256(model_path) if model_path.exists() else None
        ctx["model_hashes"][code] = model_hash
        rendered_path = a.root / base / "rendered_pymdp.py"
        rendered_hash = _sha256(rendered_path) if rendered_path.exists() else None
        ctx["rendered_hashes"][code] = rendered_hash

        # ---- extracted.json
        extracted_mats: dict[str, Any] | None = None
        if not isinstance(ext, dict):
            extract_errors.append(f"{code}: missing/invalid extracted.json")
        else:
            if ext.get("status") != "success":
                extract_errors.append(f"{code}: status != success")
            data = ext.get("data")
            if not isinstance(data, dict):
                extract_errors.append(f"{code}: missing data object")
            else:
                for key in ("model_name", "num_states", "num_observations", "num_actions"):
                    if key not in data:
                        extract_errors.append(f"{code}: data missing {key}")
                if data.get("model_name") not in (None, model_name):
                    extract_errors.append(f"{code}: extracted model_name mismatch")
                try:
                    extracted_mats = {
                        "A": _to_floats(data["A_matrix"]),
                        "B": _to_floats(data["B_matrix"]),
                        "C": _to_floats(data["C_vector"]),
                        "D": _to_floats(data["D_vector"]),
                        "E": _to_floats(data["E_vector"]),
                    }
                    validate_matrices(
                        extracted_mats["A"],
                        extracted_mats["B"],
                        extracted_mats["C"],
                        extracted_mats["D"],
                        extracted_mats["E"],
                    )
                    dims_expected = (
                        len(extracted_mats["D"]),
                        len(extracted_mats["C"]),
                        len(extracted_mats["E"]),
                    )
                    if (data.get("num_states"), data.get("num_observations"), data.get("num_actions")) != dims_expected:
                        extract_errors.append(
                            f"{code}: cardinalities {(data.get('num_states'), data.get('num_observations'), data.get('num_actions'))} "
                            f"!= matrix dims {dims_expected}"
                        )
                    if not (2 <= dims_expected[0] <= 12 and 2 <= dims_expected[1] <= 12 and 2 <= dims_expected[2] <= 4):
                        extract_errors.append(f"{code}: factored joint dimensions {dims_expected} outside contract")
                except Exception as exc:  # noqa: BLE001
                    extract_errors.append(f"{code}: invalid A/B/C/D/E ({exc})")
                    extracted_mats = None
                if extracted_mats is not None:
                    model_mats = parsed_matrices.get(code)
                    if not _matrices_equal(model_mats, extracted_mats):
                        cross_parse_errors.append(f"{code}: model parser and extracted.json matrices differ")

        # ---- simulation.json
        sim_t = None
        if not isinstance(sim, dict):
            sim_errors.append(f"{code}: missing/invalid simulation.json")
        else:
            if sim.get("success") is not True or sim.get("schema_version") != "pymdp_simulation_v1":
                sim_errors.append(f"{code}: success/schema_version invalid")
            if sim.get("model_name") not in (None, model_name):
                sim_errors.append(f"{code}: model_name mismatch")
            sim_t = sim.get("num_timesteps")
            if not isinstance(sim_t, int) or isinstance(sim_t, bool) or sim_t <= 0:
                sim_errors.append(f"{code}: invalid num_timesteps")
                sim_t = None
            arrays = ("observations", "actions", "beliefs", "policy_posterior", "expected_free_energy")
            if sim_t:
                for key in arrays:
                    arr = sim.get(key)
                    if not isinstance(arr, list) or len(arr) != sim_t:
                        sim_errors.append(f"{code}: {key} missing or length != T")
                vfe = sim.get("variational_free_energy")
                if not isinstance(vfe, list) or len(vfe) != sim_t:
                    sim_errors.append(f"{code}: variational_free_energy length != T")
                mats_for_dims = extracted_mats if isinstance(extracted_mats, dict) else parsed_matrices.get(code) or {}
                n_states_sim = len(mats_for_dims.get("D", [])) or 3
                n_obs_sim = len(mats_for_dims.get("C", [])) or 3
                n_actions_sim = len(mats_for_dims.get("E", [])) or 3
                actions = sim.get("actions")
                if isinstance(actions, list) and any(
                    not isinstance(x, int) or isinstance(x, bool) or not 0 <= x < n_actions_sim for x in actions
                ):
                    sim_errors.append(f"{code}: actions not integers 0..{n_actions_sim - 1}")
                obs = sim.get("observations")
                if isinstance(obs, list) and any(
                    not isinstance(x, int) or isinstance(x, bool) or not 0 <= x < n_obs_sim for x in obs
                ):
                    sim_errors.append(f"{code}: observations not integers 0..{n_obs_sim - 1}")
                beliefs = sim.get("beliefs")
                if isinstance(beliefs, list):
                    for idx, row in enumerate(beliefs):
                        if not (isinstance(row, list) and len(row) == n_states_sim and all(_finite_number(x) for x in row)):
                            sim_errors.append(f"{code}: beliefs[{idx}] invalid (expected length {n_states_sim})")
                            break
                        if any(float(x) < -1e-6 or float(x) > 1.0 + 1e-6 for x in row) or abs(sum(float(x) for x in row) - 1.0) > 1e-4:
                            sim_errors.append(f"{code}: beliefs[{idx}] not a probability vector")
                            break
                for key in ("policy_posterior", "expected_free_energy"):
                    arr = sim.get(key)
                    if isinstance(arr, list):
                        for idx, row in enumerate(arr):
                            if not (isinstance(row, list) and len(row) == n_actions_sim and all(_finite_number(x) for x in row)):
                                sim_errors.append(f"{code}: {key}[{idx}] invalid (expected length {n_actions_sim})")
                                break
                vf = sim.get("validation")
                if not isinstance(vf, dict) or vf.get("all_valid") is not True or vf.get("all_beliefs_valid") is not True:
                    sim_errors.append(f"{code}: validation flags invalid")
                params = sim.get("model_parameters")
                if not isinstance(params, dict) or not _finite_number(params.get("gamma", 16.0)):
                    sim_errors.append(f"{code}: model_parameters.gamma invalid")

        # ---- gnn_validation.json
        if not isinstance(gval, dict):
            gnn_val_errors.append(f"{code}: missing/invalid gnn_validation.json")
        else:
            data = gval.get("data") if isinstance(gval.get("data"), dict) else {}
            comp = data.get("compliance") if isinstance(data.get("compliance"), dict) else {}
            semantic = data.get("semantic") if isinstance(data.get("semantic"), dict) else {}
            if gval.get("status") != "success":
                gnn_val_errors.append(f"{code}: status != success")
            if gval.get("error") is not None:
                gnn_val_errors.append(f"{code}: error not null")
            if data.get("valid") is not True:
                gnn_val_errors.append(f"{code}: data.valid != true")
            if comp.get("compliant") is not True or comp.get("level") != "compliance":
                gnn_val_errors.append(f"{code}: compliance not satisfied")
            if semantic.get("valid") is not True:
                gnn_val_errors.append(f"{code}: semantic.valid != true")
            if data.get("file") != model_rel:
                gnn_val_errors.append(f"{code}: data.file={data.get('file')!r} != {model_rel!r}")
            if not (isinstance(data.get("variables_count"), int) and data.get("variables_count") > 0
                    and isinstance(data.get("connections_count"), int) and data.get("connections_count") > 0):
                gnn_val_errors.append(f"{code}: variables/connections counts missing")
            meta = gval.get("meta") if isinstance(gval.get("meta"), dict) else {}
            if meta.get("command") != "validate" or not meta.get("version"):
                gnn_val_errors.append(f"{code}: meta validate/version missing")

        # ---- render.json
        if not isinstance(render, dict):
            rendered_errors.append(f"{code}: missing/invalid render.json")
        else:
            rdata = render.get("data") if isinstance(render.get("data"), dict) else {}
            if render.get("status") != "success" or render.get("error") is not None:
                rendered_errors.append(f"{code}: render status/error invalid")
            if rdata.get("file") != model_rel or rdata.get("framework") != "pymdp":
                rendered_errors.append(f"{code}: render file/framework mismatch")
            if not rdata.get("artifact"):
                rendered_errors.append(f"{code}: render artifact missing")
            rmeta = render.get("meta") if isinstance(render.get("meta"), dict) else {}
            if rmeta.get("command") != "render":
                rendered_errors.append(f"{code}: render meta command invalid")

        # ---- rendered script + .sha256
        if rendered_hash is None:
            rendered_errors.append(f"{code}: rendered_pymdp.py missing")
        else:
            sha_file = a.root / base / "rendered_pymdp.py.sha256"
            if sha_file.exists():
                parts = sha_file.read_text(encoding="utf-8").strip().split()
                recorded = parts[0] if parts else ""
                if recorded != rendered_hash:
                    rendered_errors.append(f"{code}: rendered_pymdp.py.sha256 does not match script")
                if recorded and not HEX64_RE.match(recorded):
                    rendered_errors.append(f"{code}: malformed simulated sha256")
            else:
                rendered_errors.append(f"{code}: rendered_pymdp.py.sha256 missing")

        # ---- provenance.json
        if not isinstance(prov, dict):
            provenance_errors.append(f"{code}: missing/invalid provenance.json")
        else:
            if prov.get("code") != code:
                provenance_errors.append(f"{code}: provenance code mismatch")
            if prov.get("model_file") != model_rel:
                provenance_errors.append(f"{code}: provenance model_file mismatch")
            if not model_hash or prov.get("model_file_sha256") != model_hash:
                provenance_errors.append(f"{code}: model_file_sha256 does not match current model")
            gv = prov.get("gnn_validation") if isinstance(prov.get("gnn_validation"), dict) else {}
            if not (gv.get("ok") is True and gv.get("valid") is True and gv.get("compliant") is True):
                provenance_errors.append(f"{code}: provenance gnn_validation not valid")
            if not (isinstance(gv.get("variables_count"), int) and gv.get("variables_count") > 0
                    and isinstance(gv.get("connections_count"), int) and gv.get("connections_count") > 0):
                provenance_errors.append(f"{code}: provenance variable/connection counts missing")
            ex = prov.get("extract") if isinstance(prov.get("extract"), dict) else {}
            pm = parsed_matrices.get(code) or {}
            exp_dims = (len(pm.get("D", [])), len(pm.get("C", [])), len(pm.get("E", [])))
            if not (ex.get("ok") is True and (ex.get("num_states"), ex.get("num_observations"), ex.get("num_actions")) == exp_dims):
                provenance_errors.append(f"{code}: provenance extract invalid")
            rd = prov.get("render") if isinstance(prov.get("render"), dict) else {}
            if not (rd.get("ok") is True and rd.get("artifact_sha256") == rendered_hash):
                provenance_errors.append(f"{code}: provenance render hash/ok mismatch")
            if rd.get("evidence_copy") != "rendered_pymdp.py":
                provenance_errors.append(f"{code}: provenance evidence_copy unexpected")
            if isinstance(render, dict):
                rdata = render.get("data") if isinstance(render.get("data"), dict) else {}
                if rd.get("artifact_filename") != rdata.get("artifact"):
                    provenance_errors.append(f"{code}: provenance render artifact name mismatch")
            exe = prov.get("execution") if isinstance(prov.get("execution"), dict) else {}
            if not (exe.get("ok") is True and exe.get("returncode") == 0 and exe.get("simulation_found") is True):
                provenance_errors.append(f"{code}: provenance execution flags invalid")
            if exe.get("artifact_sha256") != rendered_hash:
                provenance_errors.append(f"{code}: provenance execution artifact hash mismatch")
            exc_sum = exe.get("summary") if isinstance(exe.get("summary"), dict) else {}
            if exc_sum.get("simulation_success") is not True or exc_sum.get("all_beliefs_valid") is not True:
                provenance_errors.append(f"{code}: provenance execution summary flags invalid")
            if exe.get("errors"):
                provenance_errors.append(f"{code}: provenance execution errors present")
            if prov.get("errors"):
                provenance_errors.append(f"{code}: provenance errors present")

        # ---- per-model summary.json
        summary_section = section_by_code.get(code, {})
        horizon = summary_section.get("gnn_model", {}).get("horizon") if isinstance(summary_section.get("gnn_model"), dict) else None
        if not isinstance(msum, dict):
            summary_errors.append(f"{code}: missing/invalid summary.json")
        else:
            if msum.get("code") != code:
                summary_errors.append(f"{code}: summary code mismatch")
            if msum.get("model_name") != model_name:
                summary_errors.append(f"{code}: summary model_name mismatch")
            for key in ("gnn_valid", "rendered", "executed", "simulation_success", "all_beliefs_valid"):
                if msum.get(key) is not True:
                    summary_errors.append(f"{code}: summary {key} != true")
            if not (isinstance(msum.get("variables"), int) and msum.get("variables") > 0
                    and isinstance(msum.get("connections"), int) and msum.get("connections") > 0):
                summary_errors.append(f"{code}: summary variables/connections missing")
            pm = parsed_matrices.get(code) or {}
            exp_dims = (len(pm.get("D", [])), len(pm.get("C", [])), len(pm.get("E", [])))
            if (msum.get("parsed_num_states"), msum.get("parsed_num_observations"), msum.get("parsed_num_actions")) != exp_dims:
                summary_errors.append(f"{code}: summary parsed dims != {exp_dims}")
            if msum.get("num_timesteps") != horizon:
                summary_errors.append(f"{code}: summary num_timesteps != section horizon")
            for key in ("mean_variational_free_energy", "mean_neg_efe", "runtime_seconds"):
                if not _finite_number(msum.get(key)):
                    summary_errors.append(f"{code}: summary {key} not finite")
            if isinstance(sim, dict) and sim_t:
                actions = sim.get("actions") if isinstance(sim.get("actions"), list) else []
                obs = sim.get("observations") if isinstance(sim.get("observations"), list) else []
                ac = list(msum.get("action_counts") or [])
                ac = [actions.count(i) for i in range(len(ac))] if ac else [actions.count(i) for i in range(3)]
                oc = list(msum.get("observation_counts") or [])
                oc = [obs.count(i) for i in range(len(oc))] if oc else [obs.count(i) for i in range(3)]
                if msum.get("action_counts") != ac:
                    summary_errors.append(f"{code}: summary action_counts != simulation")
                if msum.get("observation_counts") != oc:
                    summary_errors.append(f"{code}: summary observation_counts != simulation")
                if msum.get("num_timesteps") != sim_t:
                    summary_errors.append(f"{code}: summary num_timesteps != simulation")
                vfe_vals = [float(x) for x in sim.get("variational_free_energy", []) if _is_number(x)]
                efe_vals = [
                    float(x)
                    for row in sim.get("expected_free_energy", [])
                    if isinstance(row, list)
                    for x in row
                    if _is_number(x)
                ]
                if vfe_vals and not _close(msum.get("mean_variational_free_energy"), sum(vfe_vals) / len(vfe_vals), 1e-9):
                    summary_errors.append(f"{code}: summary mean_variational_free_energy != simulation mean")
                if efe_vals and not _close(msum.get("mean_neg_efe"), sum(efe_vals) / len(efe_vals), 1e-9):
                    summary_errors.append(f"{code}: summary mean_neg_efe != simulation flat mean")

    # ---- aggregate evidence/summary.json
    agg_errors: list[str] = []
    per_summary_eq_errors: list[str] = []
    if not isinstance(summary, dict):
        agg_errors.append("evidence/summary.json missing/invalid")
    else:
        if summary.get("schema_version") != "1.0":
            agg_errors.append("schema_version != 1.0")
        if not isinstance(summary.get("gnn_commit"), str) or not re.fullmatch(r"[0-9a-f]{40}", summary.get("gnn_commit", "")):
            agg_errors.append("gnn_commit invalid")
        if not isinstance(summary.get("gnn_version"), str) or not summary.get("gnn_version"):
            agg_errors.append("gnn_version missing")
        if not isinstance(summary.get("pymdp_version"), str) or not summary.get("pymdp_version"):
            agg_errors.append("pymdp_version missing")
        if not isinstance(summary.get("generated_at"), str) or not re.match(r"^\d{4}-\d{2}-\d{2}T", summary.get("generated_at", "")):
            agg_errors.append("generated_at invalid")
        sm_models = summary.get("models")
        if not isinstance(sm_models, dict):
            agg_errors.append("models missing")
            sm_models = {}
        if set(sm_models) != set(MODEL_CODES):
            agg_errors.append(f"models keys mismatch (found {len(sm_models)})")
        counts = summary.get("counts") if isinstance(summary.get("counts"), dict) else {}
        derived_counts = {"models": len(MODEL_CODES), "gnn_valid": 0, "rendered": 0, "executed": 0, "simulated": 0}
        for code in MODEL_CODES:
            entry = sm_models.get(code)
            p = ctx["model_summaries"].get(code)
            if not isinstance(entry, dict):
                agg_errors.append(f"{code}: missing aggregate summary entry")
                continue
            if p != entry:
                per_summary_eq_errors.append(code)
            derived_counts["gnn_valid"] += int(entry.get("gnn_valid") is True)
            derived_counts["rendered"] += int(entry.get("rendered") is True)
            derived_counts["executed"] += int(entry.get("executed") is True)
            derived_counts["simulated"] += int(entry.get("simulation_success") is True)
        for key, want in derived_counts.items():
            if counts.get(key) != want:
                agg_errors.append(f"counts.{key}={counts.get(key)!r} != derived {want}")
        if counts.get("models") != 46:
            agg_errors.append("counts.models != 46")

    a.check("per-model evidence files present (8 each)", not present_errors, ",".join(present_errors[:10]))
    a.check("all per-model extracted.json valid and cross-parse with model matrices", not extract_errors and not cross_parse_errors,
            _fmt_errors(extract_errors + cross_parse_errors))
    a.check("all per-model simulation.json valid, finite, normalized beliefs", not sim_errors, _fmt_errors(sim_errors))
    a.check("all per-model gnn_validation.json report success/compliance", not gnn_val_errors, _fmt_errors(gnn_val_errors))
    a.check("all per-model rendered scripts and .sha256 hashes valid", not rendered_errors, _fmt_errors(rendered_errors))
    a.check("all 46 provenance hashes/flags match current models and rendered scripts", not provenance_errors,
            _fmt_errors(provenance_errors))
    a.check("all 46 per-model summary.json derive from simulation and sections", not summary_errors,
            _fmt_errors(summary_errors))
    a.check("evidence/summary.json metadata and derived counts valid", not agg_errors, _fmt_errors(agg_errors))
    a.check("every per-model summary.json equals evidence/summary.json entry exactly", not per_summary_eq_errors,
            ",".join(per_summary_eq_errors[:10]))
    a.check("provenance model hashes match current model files", all(
        isinstance(ctx["provenances"].get(code), dict)
        and ctx["provenances"][code].get("model_file_sha256") == ctx["model_hashes"].get(code)
        for code in MODEL_CODES
    ) and not provenance_errors)
    a.check("rendered script hashes match provenance and .sha256 files", all(
        ctx["rendered_hashes"].get(code)
        and isinstance(ctx["provenances"].get(code), dict)
        and ctx["provenances"][code].get("render", {}).get("artifact_sha256") == ctx["rendered_hashes"].get(code)
        for code in MODEL_CODES
    ))

    # ---- validation.json
    val_errors: list[str] = []
    fresh_errors: list[str] = []
    fresh_mismatch_errors: list[str] = []
    if not isinstance(validation, dict):
        val_errors.append("missing/invalid validation.json")
    else:
        if validation.get("ok") is not True:
            val_errors.append("ok != true")
        vc = validation.get("counts") if isinstance(validation.get("counts"), dict) else {}
        if vc != {"selected": 46, "passed": 46, "failed": 0}:
            val_errors.append(f"counts unexpected: {vc}")
        if validation.get("gnn_validation_ran") is not True:
            val_errors.append("gnn_validation_ran != true")
        if validation.get("gnn_validation_requested") is not True:
            val_errors.append("gnn_validation_requested != true")
        if validation.get("global_errors") != []:
            val_errors.append(f"global_errors non-empty: {validation.get('global_errors')}")
        if validation.get("skipped_codes") != []:
            val_errors.append("skipped_codes non-empty")
        if validation.get("selected_codes") != list(MODEL_CODES):
            val_errors.append("selected_codes != M01..M46")
        v_ideas = validation.get("ideas") if isinstance(validation.get("ideas"), dict) else {}
        if set(v_ideas) != set(MODEL_CODES):
            val_errors.append(f"ideas keys mismatch ({len(v_ideas)})")
        for code in MODEL_CODES:
            fresh_code_errors = fresh_errors_by_code.get(code, [])
            entry = v_ideas.get(code)
            if not isinstance(entry, dict):
                fresh_errors.append(f"{code}: missing validation report entry")
                continue
            if entry.get("ok") is not True:
                fresh_errors.append(f"{code}: report ok != true")
            if entry.get("errors") != []:
                fresh_errors.append(f"{code}: report errors non-empty")
            if bool(entry.get("ok")) != (not fresh_code_errors):
                fresh_mismatch_errors.append(
                    f"{code}: report ok={entry.get('ok')!r} but fresh validation errors={fresh_code_errors[:1]}"
                )
            elif fresh_code_errors and entry.get("errors") == []:
                fresh_mismatch_errors.append(f"{code}: fresh validation errors {fresh_code_errors[:1]}")
            model_name = next((x.get("planned_model_name") for x in ideas if x.get("code") == code), None)
            if entry.get("model_name") != model_name:
                val_errors.append(f"{code}: report model_name mismatch")
            g = entry.get("gnn") if isinstance(entry.get("gnn"), dict) else {}
            comp = g.get("compliance") if isinstance(g.get("compliance"), dict) else {}
            if not (g.get("ok") is True and g.get("valid") is True and comp.get("compliant") is True):
                val_errors.append(f"{code}: gnn block not valid/compliant")
            if not (isinstance(g.get("variables_count"), int) and g.get("variables_count") > 0
                    and isinstance(g.get("connections_count"), int) and g.get("connections_count") > 0):
                val_errors.append(f"{code}: gnn counts missing")
            if g.get("error") is not None:
                val_errors.append(f"{code}: gnn error non-null")
            # Fresh in-repo validation agrees: errors were accumulated in
            # `gnn_errors` and `schema_errors`/metadata earlier; any non-empty
            # report entry would fail those too. Here check accounting.
        # Validation report counts derive from per-idea entries.
        passed = sum(1 for e in v_ideas.values() if isinstance(e, dict) and e.get("ok") is True)
        failed = sum(1 for e in v_ideas.values() if not (isinstance(e, dict) and e.get("ok") is True))
        if vc.get("passed") != passed or vc.get("failed") != failed or vc.get("selected") != len(v_ideas):
            val_errors.append("counts do not derive from ideas entries")

    a.check("evidence/validation.json has 46/46 passed, gnn_validation_ran true, no errors", not val_errors,
            _fmt_errors(val_errors))
    a.check("evidence/validation.json per-idea entries agree with report/fresh validation", not fresh_errors,
            _fmt_errors(fresh_errors))
    a.check(
        "fresh in-repo schema/metadata/GNN/matrix validation agrees with validation.json (all 46 ok)",
        not fresh_mismatch_errors and isinstance(validation, dict) and validation.get("ok") is True,
        _fmt_errors(fresh_mismatch_errors),
    )

    # ---- report.md metadata consistency
    report_text = a.read_text("evidence/report.md")
    report_errors: list[str] = []
    if report_text is None:
        report_errors.append("evidence/report.md missing")
    elif isinstance(summary, dict):
        g = summary.get("generated_at", "")
        for needle, label in (
            (f"- Generated (UTC): `{g}`", "generated_at"),
            (f"- GNN commit: `{summary.get('gnn_commit', '')}`", "gnn_commit"),
            (f"- GNN version: `{summary.get('gnn_version', '')}`", "gnn_version"),
            (f"- PyMDP version: `{summary.get('pymdp_version', '')}`", "pymdp_version"),
            ("| Models | 46 |", "Models count"),
            ("| GNN valid | 46 |", "GNN valid count"),
            ("| Rendered | 46 |", "Rendered count"),
            ("| Executed | 46 |", "Executed count"),
            ("| Simulated | 46 |", "Simulated count"),
        ):
            if needle not in report_text:
                report_errors.append(f"report.md {label} does not match summary.json")
        if isinstance(validation, dict) and validation.get("ok") is True and "**PASS** (46/46 passed)" not in report_text:
            report_errors.append("report.md validation PASS line missing")
        missing_codes = [x.get("code") for x in ideas if str(x.get("code")) not in report_text]
        if missing_codes:
            report_errors.append("report.md missing codes " + ",".join(str(x) for x in missing_codes[:5]))
    a.check("evidence/report.md exists and metadata/counts align with summary.json", not report_errors,
            _fmt_errors(report_errors))

    # ---- host scratch path hygiene in evidence JSON
    host_hits: list[str] = []
    scan_files = sorted((a.root / "evidence").rglob("*.json"))
    for path in scan_files:
        text = path.read_text(encoding="utf-8", errors="ignore")
        match = HOST_SCRATCH_RE.search(text)
        if match:
            host_hits.append(f"{path.relative_to(a.root)}: {match.group(0)}")
    a.check("no host scratch paths in evidence JSON", not host_hits, _fmt_errors(host_hits))
    ctx["summary"] = summary
    ctx["validation"] = validation
    return ctx


def _audit_active_inference(
    a: Audit,
    ideas: list[dict[str, Any]],
    ctx: dict[str, Any],
) -> dict[str, Any]:
    a.section("Active Inference analysis (v1 baseline -> v2 refined)")
    summary = ctx.get("summary")
    active_rel = "evidence/active_inference_summary.json"
    baseline_rel = "evidence/baseline_v1_active_inference.json"
    ai = a.json(active_rel)
    base = a.json(baseline_rel)
    checks: dict[str, bool] = {
        "active_exists": isinstance(ai, dict),
        "baseline_exists": isinstance(base, dict),
    }
    a.check("evidence/active_inference_summary.json exists (v2_refined)", checks["active_exists"] and ai.get("label") == "v2_refined", str(ai.get("label") if isinstance(ai, dict) else None))
    a.check("evidence/baseline_v1_active_inference.json exists (v1_baseline)", checks["baseline_exists"] and base.get("label") == "v1_baseline", str(base.get("label") if isinstance(base, dict) else None))

    # Source hashes bind summaries to the current evidence snapshot.
    summary_sha = _sha256(a.root / "evidence/summary.json") if (a.root / "evidence/summary.json").exists() else None
    active_sha = _sha256(a.root / active_rel) if (a.root / active_rel).exists() else None
    baseline_sha = _sha256(a.root / baseline_rel) if (a.root / baseline_rel).exists() else None
    source_errors: list[str] = []
    meta_errors: list[str] = []
    if isinstance(ai, dict):
        asrc = ai.get("source") if isinstance(ai.get("source"), dict) else {}
        if asrc.get("evidence_summary_sha256") != summary_sha:
            source_errors.append("active source.evidence_summary_sha256 != sha256(evidence/summary.json)")
        if isinstance(summary, dict):
            for key in ("gnn_version", "gnn_commit", "pymdp_version"):
                if asrc.get(key) != summary.get(key):
                    meta_errors.append(f"active source.{key} != summary.{key}")
            if asrc.get("evidence_generated_at") != summary.get("generated_at"):
                meta_errors.append("active source.evidence_generated_at != summary.generated_at")
    if isinstance(base, dict):
        bsrc = base.get("source") if isinstance(base.get("source"), dict) else {}
        if bsrc.get("evidence_summary_sha256") != BASELINE_V1_SOURCE_SHA256:
            source_errors.append("baseline frozen source.evidence_summary_sha256 changed")
    a.check("active_inference_summary source evidence SHA matches evidence/summary.json", not source_errors,
            _fmt_errors(source_errors))
    a.check("active_inference_summary metadata matches evidence/summary.json", not meta_errors,
            _fmt_errors(meta_errors))

    # Recompute metrics from committed extracted matrices + simulations.
    recompute_errors: list[str] = []
    model_errors: list[str] = []
    per_ai_missing: list[str] = []
    ai_models = ai.get("models") if isinstance(ai, dict) and isinstance(ai.get("models"), dict) else {}
    compact_recomputed: dict[str, dict[str, Any]] = {}
    for idea in ideas:
        code = str(idea.get("code", ""))
        per_rel = f"evidence/active_inference/{code}.json"
        per_ai = a.json(per_rel)
        if not isinstance(per_ai, dict):
            per_ai_missing.append(code)
            continue
        entry = ai_models.get(code)
        if not isinstance(entry, dict):
            model_errors.append(f"{code}: missing from active summary")
            continue
        # metadata consistency
        section = a.yaml(f"ideas/{code}_{idea.get('slug')}/section.yaml") or {}
        metadata = per_ai.get("metadata") if isinstance(per_ai.get("metadata"), dict) else {}
        for key in ("code", "number", "model_name", "title", "section", "part", "contributors", "idea_kind"):
            expected = {
                "code": code,
                "number": idea.get("number"),
                "model_name": idea.get("planned_model_name"),
                "title": section.get("title", idea.get("title")) if isinstance(section, dict) else idea.get("title"),
                "section": section.get("section", idea.get("section")) if isinstance(section, dict) else idea.get("section"),
                "part": section.get("part", idea.get("part")) if isinstance(section, dict) else idea.get("part"),
                "contributors": section.get("contributors", idea.get("contributors")) if isinstance(section, dict) else idea.get("contributors"),
                "idea_kind": section.get("idea_kind") if isinstance(section, dict) else None,
            }[key]
            if metadata.get(key) != expected:
                model_errors.append(f"{code}: per-model metadata.{key} mismatch")
        if per_ai.get("schema_version") != "1.0" or per_ai.get("code") != code:
            model_errors.append(f"{code}: per-model active schema/code mismatch")
        metrics = per_ai.get("metrics") if isinstance(per_ai.get("metrics"), dict) else {}
        msrc = per_ai.get("source") if isinstance(per_ai.get("source"), dict) else {}
        if msrc.get("extracted") != f"models/{code}/extracted.json" or msrc.get("simulation") != f"models/{code}/simulation.json":
            model_errors.append(f"{code}: per-model source paths mismatch")
        if per_ai.get("thresholds_passed") is not entry.get("thresholds_passed"):
            model_errors.append(f"{code}: per-model thresholds_passed != summary")
        meta_keys = {"code", "number", "model_name", "title", "section", "part", "contributors", "idea_kind"}
        for key, val in entry.items():
            if key in meta_keys:
                continue
            if key not in metrics:
                model_errors.append(f"{code}: per-model metrics missing {key}")
                break
            if metrics[key] != val:
                model_errors.append(f"{code}: per-model metrics.{key} != summary entry")
                break
        for key in ("actions", "observations"):
            sim = ctx["simulations"].get(code)
            if isinstance(sim, dict) and isinstance(sim.get(key), list) and metrics.get(key) != sim.get(key):
                model_errors.append(f"{code}: per-model metrics.{key} != simulation")
                break

        # recompute from matrices + simulation
        ext = ctx["extracted"].get(code)
        sim = ctx["simulations"].get(code)
        if not (isinstance(ext, dict) and isinstance(sim, dict)):
            recompute_errors.append(f"{code}: missing extracted/simulation for recompute")
            continue
        try:
            data = ext.get("data") if isinstance(ext.get("data"), dict) else {}
            A = _to_floats(data.get("A_matrix"))
            B = _to_floats(data.get("B_matrix"))
            C = _to_floats(data.get("C_vector"))
            D = _to_floats(data.get("D_vector"))
            E = _to_floats(data.get("E_vector"))
            gamma = float(sim.get("model_parameters", {}).get("gamma", 16.0))
            metrics_re = compute_metrics(A, B, C, D, E, sim, gamma=gamma)
        except Exception as exc:  # noqa: BLE001
            recompute_errors.append(f"{code}: compute_metrics failed: {exc}")
            continue
        compact = {k: v for k, v in metrics_re.items() if k not in ("actions", "observations", "source")}
        compact_recomputed[code] = compact
        for key, value in compact.items():
            if key not in entry:
                recompute_errors.append(f"{code}: summary missing recomputed key {key}")
                break
            got = entry[key]
            if isinstance(value, bool) or isinstance(got, bool):
                if got is not value:
                    recompute_errors.append(f"{code}: recomputed {key} mismatch")
                    break
            elif isinstance(value, list):
                if got != value:
                    recompute_errors.append(f"{code}: recomputed {key} mismatch")
                    break
            elif _is_number(value):
                if not _close(got, value, 1e-9):
                    recompute_errors.append(f"{code}: recomputed {key} mismatch ({got} vs {value})")
                    break
            elif got != value:
                recompute_errors.append(f"{code}: recomputed {key} mismatch")
                break

    a.check("46 per-model active inference JSON files exist and are valid", not per_ai_missing and not model_errors,
            _fmt_errors([f"missing {per_ai_missing[:5]}", *model_errors[:6]]))
    a.check("active_inference_summary metrics recompute from extracted+simulation for all 46", not recompute_errors,
            _fmt_errors(recompute_errors))

    # Summary schema/counts consistency.
    counts_errors: list[str] = []
    if not isinstance(ai, dict):
        counts_errors.append("summary missing")
    else:
        if ai.get("schema_version") != "1.0":
            counts_errors.append("schema_version != 1.0")
        thresholds = ai.get("thresholds") if isinstance(ai.get("thresholds"), dict) else {}
        if thresholds != {
            "min_distinct_actions": 2,
            "max_single_action_share": 0.8,
            "min_preference_gain_exclusive": 0.0,
            "max_efe_recomputation_error": 0.01,
        }:
            counts_errors.append(f"thresholds unexpected: {thresholds}")
        if set(ai_models) != set(MODEL_CODES):
            counts_errors.append(f"models keys mismatch ({len(ai_models)})")
        counts = ai.get("counts") if isinstance(ai.get("counts"), dict) else {}
        entries = [ai_models[c] for c in MODEL_CODES if isinstance(ai_models.get(c), dict)]
        expected_counts: dict[str, Any] = {
            "models": len(entries),
            "complete": len(entries),
            "thresholds_passed": sum(1 for e in entries if e.get("thresholds_passed") is True),
        }
        for k in (1, 2, 3, 4):
            expected_counts[f"distinct_actions_{k}"] = sum(1 for e in entries if e.get("distinct_actions") == k)
        field_means = {
            "mean_distinct_actions": "distinct_actions",
            "mean_action_entropy_normalized": "action_entropy_normalized",
            "mean_max_action_share": "max_action_share",
            "mean_preference_gain": "preference_gain",
            "mean_chosen_expected_utility": "mean_chosen_expected_utility",
            "mean_chosen_info_gain": "mean_chosen_info_gain",
            "mean_belief_entropy_reduction": "belief_entropy_reduction",
            "mean_belief_entropy_final": "belief_entropy_final",
            "mean_policy_entropy_normalized": "policy_entropy_normalized_mean",
        }
        for out_key, in_key in field_means.items():
            vals = [float(e[in_key]) for e in entries if _finite_number(e.get(in_key))]
            expected_counts[out_key] = sum(vals) / len(vals) if vals else 0.0
        efe_vals = [float(e["efe_recomputation_max_abs_error"]) for e in entries if _finite_number(e.get("efe_recomputation_max_abs_error"))]
        expected_counts["max_efe_recomputation_error"] = max(efe_vals) if efe_vals else 0.0
        failed = {
            k: sum(1 for e in entries if isinstance(e.get("checks"), dict) and e["checks"].get(k) is not True)
            for k in REQUIRED_AI_CHECKS
        }
        expected_counts["checks_failed"] = failed
        for key, want in expected_counts.items():
            if key == "checks_failed":
                if counts.get(key) != want:
                    counts_errors.append(f"counts.checks_failed mismatch: {counts.get(key)} vs {want}")
            elif isinstance(want, int):
                if counts.get(key) != want:
                    counts_errors.append(f"counts.{key}={counts.get(key)!r} != {want}")
            else:
                if not _close(counts.get(key), want, 1e-9):
                    counts_errors.append(f"counts.{key}={counts.get(key)!r} != {want}")
        for code in MODEL_CODES:
            e = ai_models.get(code)
            if not isinstance(e, dict):
                continue
            if e.get("code") != code:
                counts_errors.append(f"{code}: entry code mismatch")
            ac = e.get("action_counts")
            if not (isinstance(ac, list) and 2 <= len(ac) <= 4 and all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in ac)):
                counts_errors.append(f"{code}: invalid action_counts")
            else:
                actual_da = sum(1 for x in ac if x > 0)
                if e.get("distinct_actions") != actual_da:
                    counts_errors.append(f"{code}: distinct_actions != action_counts")
                if ac and e.get("timesteps") != sum(ac):
                    counts_errors.append(f"{code}: timesteps != sum(action_counts)")
            if e.get("thresholds_passed") is not True or not isinstance(e.get("checks"), dict) or not all(e["checks"].get(k) is True for k in REQUIRED_AI_CHECKS):
                counts_errors.append(f"{code}: thresholds/checks not all pass")
            for key in (
                "max_action_share", "action_entropy_normalized", "preference_gain",
                "mean_chosen_expected_utility", "mean_chosen_info_gain", "policy_entropy_normalized_mean",
                "belief_entropy_initial", "belief_entropy_final", "belief_entropy_reduction",
                "efe_recomputation_max_abs_error",
            ):
                if not _finite_number(e.get(key)):
                    counts_errors.append(f"{code}: {key} not finite")
        if counts.get("thresholds_passed") != 46 or counts.get("models") != 46 or counts.get("distinct_actions_1") != 0:
            counts_errors.append("headline counts mismatch")
        if not _finite_number(counts.get("max_efe_recomputation_error")) or float(counts.get("max_efe_recomputation_error", 99)) > 0.01:
            counts_errors.append("max EFE recomputation error exceeds 0.01")
        # groups consistency
        groups = ai.get("groups") if isinstance(ai.get("groups"), dict) else {}
        group_codes: list[str] = []
        for gname, g in groups.items():
            if not isinstance(g, dict):
                counts_errors.append(f"group {gname}: not object")
                continue
            gc = g.get("codes") if isinstance(g.get("codes"), list) else []
            group_codes.extend(str(c) for c in gc)
            if set(gc) != {x.get("code") for x in ideas if x.get("section") == gname}:
                counts_errors.append(f"group {gname}: codes mismatch")
            if g.get("models") != len(gc):
                counts_errors.append(f"group {gname}: models != len(codes)")
            g_entries = [ai_models[c] for c in gc if isinstance(ai_models.get(c), dict)]
            if g.get("thresholds_passed") != sum(1 for e in g_entries if e.get("thresholds_passed") is True):
                counts_errors.append(f"group {gname}: thresholds_passed mismatch")
        if sorted(group_codes) != list(MODEL_CODES):
            counts_errors.append("groups do not partition all 46 models")
    a.check("active_inference_summary counts/groups/thresholds derive from models", not counts_errors,
            _fmt_errors(counts_errors))

    # Baseline validation (frozen v1).
    baseline_errors: list[str] = []
    if not isinstance(base, dict):
        baseline_errors.append("baseline missing")
    else:
        if base.get("label") != "v1_baseline" or base.get("schema_version") != "1.0":
            baseline_errors.append("baseline label/schema invalid")
        bmodels = base.get("models") if isinstance(base.get("models"), dict) else {}
        bcounts = base.get("counts") if isinstance(base.get("counts"), dict) else {}
        if set(bmodels) != set(MODEL_CODES):
            baseline_errors.append(f"baseline models keys mismatch ({len(bmodels)})")
        expected_b = {
            "models": len(bmodels),
            "thresholds_passed": sum(1 for e in bmodels.values() if isinstance(e, dict) and e.get("thresholds_passed") is True),
            "distinct_actions_1": sum(1 for e in bmodels.values() if isinstance(e, dict) and e.get("distinct_actions") == 1),
            "distinct_actions_2": sum(1 for e in bmodels.values() if isinstance(e, dict) and e.get("distinct_actions") == 2),
            "distinct_actions_3": sum(1 for e in bmodels.values() if isinstance(e, dict) and e.get("distinct_actions") == 3),
        }
        for key, want in expected_b.items():
            if bcounts.get(key) != want:
                baseline_errors.append(f"baseline counts.{key}={bcounts.get(key)!r} != {want}")
        if bcounts.get("models") != 46 or bcounts.get("thresholds_passed") != 7 or (
            bcounts.get("distinct_actions_1"), bcounts.get("distinct_actions_2"), bcounts.get("distinct_actions_3")
        ) != (30, 16, 0):
            baseline_errors.append("baseline documented frozen counts changed")
        bthresholds = base.get("thresholds") if isinstance(base.get("thresholds"), dict) else {}
        if bthresholds != {
            "min_distinct_actions": 2,
            "max_single_action_share": 0.8,
            "min_preference_gain_exclusive": 0.0,
            "max_efe_recomputation_error": 0.01,
        }:
            baseline_errors.append("baseline thresholds changed")
        for code, e in bmodels.items():
            if not isinstance(e, dict):
                baseline_errors.append(f"{code}: baseline entry not object")
                break
            if not _finite_number(e.get("preference_gain")) or not _finite_number(e.get("efe_recomputation_max_abs_error")):
                baseline_errors.append(f"{code}: baseline non-finite metric")
                break
            if e.get("thresholds_passed") is not all(
                isinstance(e.get("checks"), dict) and e["checks"].get(k) is True for k in REQUIRED_AI_CHECKS
            ):
                baseline_errors.append(f"{code}: baseline thresholds/checks inconsistent")
                break
            bac = e.get("action_counts")
            if not (isinstance(bac, list) and len(bac) == 3 and all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in bac)):
                baseline_errors.append(f"{code}: baseline action_counts invalid")
                break
            if e.get("timesteps") != sum(bac) or e.get("distinct_actions") != sum(1 for x in bac if x > 0):
                baseline_errors.append(f"{code}: baseline action histogram/timesteps inconsistent")
                break
        # internally derive means too
        bfield_means = {
            "mean_distinct_actions": "distinct_actions",
            "mean_action_entropy_normalized": "action_entropy_normalized",
            "mean_max_action_share": "max_action_share",
            "mean_preference_gain": "preference_gain",
            "mean_chosen_expected_utility": "mean_chosen_expected_utility",
            "mean_chosen_info_gain": "mean_chosen_info_gain",
            "mean_belief_entropy_reduction": "belief_entropy_reduction",
            "mean_belief_entropy_final": "belief_entropy_final",
            "mean_policy_entropy_normalized": "policy_entropy_normalized_mean",
        }
        for out_key, in_key in bfield_means.items():
            vals = [float(e[in_key]) for e in bmodels.values() if isinstance(e, dict) and _finite_number(e.get(in_key))]
            if vals and not _close(bcounts.get(out_key), sum(vals) / len(vals), 1e-9):
                baseline_errors.append(f"baseline counts.{out_key} mismatch")
    a.check("baseline_v1_active_inference.json frozen label/counts/source hash and internals valid", not baseline_errors,
            _fmt_errors(baseline_errors))

    ctx["active"] = ai
    ctx["baseline"] = base
    ctx["active_sha"] = active_sha
    ctx["baseline_sha"] = baseline_sha
    ctx["summary_sha"] = summary_sha
    return ctx


def _audit_worked_examples(a: Audit, ideas: list[dict[str, Any]], ctx: dict[str, Any]) -> None:
    a.section("Worked two-step examples (t = 0 policy, t = 1 belief update)")
    wsum_rel = "evidence/worked_examples_summary.json"
    wsum = a.json(wsum_rel)
    per_errors: list[str] = []
    t1_errors: list[str] = []
    wsum_errors: list[str] = []
    model_records: dict[str, dict[str, Any]] = {}
    tol = 1e-5

    for idea in ideas:
        code = str(idea.get("code", ""))
        rel = f"evidence/worked_examples/{code}.json"
        worked = a.json(rel)
        if not isinstance(worked, dict):
            per_errors.append(f"{code}: missing/invalid worked example")
            continue
        section = a.yaml(f"ideas/{code}_{idea.get('slug')}/section.yaml") or {}
        model = section.get("gnn_model") if isinstance(section, dict) and isinstance(section.get("gnn_model"), dict) else {}
        if not isinstance(section, dict) or not model:
            per_errors.append(f"{code}: missing/invalid section for worked example check")
            continue
        ext = ctx["extracted"].get(code)
        sim = ctx["simulations"].get(code)
        if not (isinstance(ext, dict) and isinstance(sim, dict)):
            per_errors.append(f"{code}: missing extracted/simulation")
            continue
        if worked.get("schema_version") != "1.1" or worked.get("code") != code:
            per_errors.append(f"{code}: schema/code mismatch")
        if worked.get("number") != idea.get("number") or worked.get("model_name") != idea.get("planned_model_name"):
            per_errors.append(f"{code}: number/model_name mismatch")
        if worked.get("title") != idea.get("title") or worked.get("section") != idea.get("section"):
            per_errors.append(f"{code}: title/section mismatch")
        gamma = float(sim.get("model_parameters", {}).get("gamma", 16.0))
        if not _close(worked.get("gamma"), gamma, 1e-9):
            per_errors.append(f"{code}: gamma mismatch")
        labels = worked.get("labels") if isinstance(worked.get("labels"), dict) else {}
        ext_data_pre = ext.get("data") if isinstance(ext.get("data"), dict) else {}
        expected_state_count = len(_to_floats(ext_data_pre.get("D_vector")))
        expected_obs_count = len(_to_floats(ext_data_pre.get("C_vector")))
        expected_action_count = len(_to_floats(ext_data_pre.get("E_vector")))

        def _expected_labels(key: str, expected: int, model: dict[str, Any] = model) -> list[str]:
            items = model.get(key, [])
            if key == "actions":
                return [str(x.get("name", f"u{i}")) for i, x in enumerate(items) if isinstance(x, dict)]
            if any(isinstance(x, dict) and isinstance(x.get("levels"), list) for x in items):
                import itertools as _it
                level_lists = []
                for x in items:
                    if not isinstance(x, dict):
                        return []
                    levels = [str(level) for level in (x.get("levels") or [])]
                    size = int(x.get("size") or len(levels))
                    if len(levels) != size:
                        levels = [f"level {j}" for j in range(size)]
                    level_lists.append(levels)
                return [" × ".join(str(part) for part in combo) for combo in _it.product(*level_lists)]
            return [str(x.get("name", f"{key[:1]}{i}")) for i, x in enumerate(items) if isinstance(x, dict)]

        for lkey, mkey, exp_n in (
            ("states", "hidden_states", expected_state_count),
            ("observations", "observations", expected_obs_count),
            ("actions", "actions", expected_action_count),
        ):
            sec_names = _expected_labels(mkey, exp_n)
            if labels.get(lkey) != sec_names:
                per_errors.append(f"{code}: labels.{lkey} mismatch with section")
        data = ext.get("data") if isinstance(ext.get("data"), dict) else {}
        try:
            A = _to_floats(data.get("A_matrix"))
            B = _to_floats(data.get("B_matrix"))
            C = _to_floats(data.get("C_vector"))
            D = _to_floats(data.get("D_vector"))
            E = _to_floats(data.get("E_vector"))
            T = int(sim.get("num_timesteps", 0))
            actions = sim.get("actions", [])
            observations = sim.get("observations", [])
            beliefs = sim.get("beliefs", [])
            efe = sim.get("expected_free_energy", [])
            policy = sim.get("policy_posterior", [])
            if not (T and len(actions) == T and len(observations) == T and len(beliefs) == T):
                raise ValueError("simulation arrays incomplete")
            o0 = observations[0]
            q0 = [float(x) for x in beliefs[0]]
            rows = decompose_efe(A, B, C, q0, gamma=gamma, E=E)
            n_states = len(D)
            n_obs = len(C)
            n_actions = len(E)
            prior_obs = [sum(A[o][s] * D[s] for s in range(n_states)) for o in range(n_obs)]
            prior_expected = sum(prior_obs[o] * C[o] for o in range(n_obs))
        except Exception as exc:  # noqa: BLE001
            per_errors.append(f"{code}: recompute setup failed ({exc})")
            continue
        t0 = worked.get("t0")
        if not isinstance(t0, dict):
            per_errors.append(f"{code}: missing t0")
            continue
        if t0.get("observation_index") != o0:
            per_errors.append(f"{code}: observation_index != simulation")
        obs_names = labels.get("observations", []) if isinstance(labels.get("observations"), list) else _expected_labels("observations", n_obs)
        if not (isinstance(o0, int) and 0 <= o0 < len(obs_names) and t0.get("observation_label") == obs_names[o0]):
            per_errors.append(f"{code}: observation_label mismatch")
        if not _same_nested_numbers(t0.get("prior_D"), D, 1e-9):
            per_errors.append(f"{code}: prior_D mismatch")
        if not _same_nested_numbers(t0.get("posterior_q0"), q0, 1e-9):
            per_errors.append(f"{code}: posterior_q0 mismatch")
        if not _close(t0.get("prior_predictive_expected_preference"), prior_expected, 1e-9):
            per_errors.append(f"{code}: prior predictive preference mismatch")
        if not _close(t0.get("observed_preference_C_o0"), C[o0], 1e-9):
            per_errors.append(f"{code}: observed preference mismatch")
        t0_actions = t0.get("actions")
        action_names = labels.get("actions", []) if isinstance(labels.get("actions"), list) else _expected_labels("actions", n_actions)
        if not (isinstance(t0_actions, list) and len(t0_actions) == n_actions and 2 <= n_actions <= 4):
            per_errors.append(f"{code}: t0.actions not length {n_actions}")
        else:
            computed_efe_err = 0.0
            computed_pol_err = 0.0
            for u, row in enumerate(t0_actions):
                if not isinstance(row, dict):
                    per_errors.append(f"{code}: action row {u} not object")
                    break
                if row.get("index") != u:
                    per_errors.append(f"{code}: action row {u} index mismatch")
                if u < len(action_names) and row.get("action_label") != action_names[u]:
                    per_errors.append(f"{code}: action label {u} mismatch")
                try:
                    q_next = [sum(B[u][nxt][prev] * q0[prev] for prev in range(n_states)) for nxt in range(n_states)]
                    q_obs = [sum(A[o][s] * q_next[s] for s in range(n_states)) for o in range(n_obs)]
                except Exception as exc:  # noqa: BLE001
                    per_errors.append(f"{code}: action prediction failed ({exc})")
                    break
                if not _same_nested_numbers(row.get("predicted_next_state"), q_next, 1e-9):
                    per_errors.append(f"{code}: predicted_next_state {u} mismatch")
                if not _same_nested_numbers(row.get("predicted_observation"), q_obs, 1e-9):
                    per_errors.append(f"{code}: predicted_observation {u} mismatch")
                for key, want in (
                    ("expected_utility", rows[u]["expected_utility"]),
                    ("info_gain", rows[u]["info_gain"]),
                    ("neg_efe", rows[u]["neg_efe"]),
                    ("policy_probability", rows[u]["policy_prob"]),
                ):
                    if not _close(row.get(key), want, 1e-9):
                        per_errors.append(f"{code}: {key} {u} mismatch")
                for key, src_val in (
                    ("pymdp_neg_efe", efe[0][u]),
                    ("pymdp_policy_probability", policy[0][u]),
                ):
                    if not _close(row.get(key), src_val, 1e-9):
                        per_errors.append(f"{code}: {key} {u} != simulation")
                computed_efe_err = max(computed_efe_err, abs(float(row["neg_efe"]) - float(row["pymdp_neg_efe"])))
                computed_pol_err = max(
                    computed_pol_err,
                    abs(float(row["policy_probability"]) - float(row["pymdp_policy_probability"])),
                )
                # EU and IG arithmetic decompositions must recompute and sum to the scalars.
                try:
                    eu_terms = [q_obs[o] * C[o] for o in range(n_obs)]
                    ig_terms = [
                        [
                            q_next[state] * A[o][state] * math.log(A[o][state] / q_obs[o])
                            if q_next[state] * A[o][state] > 0.0 and q_obs[o] > 0.0
                            else 0.0
                            for o in range(n_obs)
                        ]
                        for state in range(n_states)
                    ]
                    ig_by_obs = [sum(ig_terms[state][o] for state in range(n_states)) for o in range(n_obs)]
                except Exception as exc:  # noqa: BLE001
                    t1_errors.append(f"{code}: term decomposition failed for u{u} ({exc})")
                else:
                    if not _same_nested_numbers(row.get("expected_utility_terms"), eu_terms, 1e-9):
                        t1_errors.append(f"{code}: expected_utility_terms {u} mismatch")
                    if not _close(sum(eu_terms), row.get("expected_utility"), 1e-9):
                        t1_errors.append(f"{code}: EU terms do not sum to expected_utility {u}")
                    if not _same_nested_numbers(row.get("info_gain_by_observation"), ig_by_obs, 1e-9):
                        t1_errors.append(f"{code}: info_gain_by_observation {u} mismatch")
                    if not _same_nested_numbers(row.get("info_gain_terms"), ig_terms, 1e-9):
                        t1_errors.append(f"{code}: info_gain_terms {u} mismatch")
                    if not _close(sum(ig_by_obs), row.get("info_gain"), 1e-9):
                        t1_errors.append(f"{code}: IG terms do not sum to info_gain {u}")
            if not _close(t0.get("max_abs_efe_error"), computed_efe_err, 1e-9):
                per_errors.append(f"{code}: max_abs_efe_error mismatch")
            if not _close(t0.get("max_abs_policy_probability_error"), computed_pol_err, 1e-9):
                per_errors.append(f"{code}: max_abs_policy_probability_error mismatch")
            if not (_finite_number(t0.get("max_abs_efe_error")) and float(t0["max_abs_efe_error"]) <= tol):
                per_errors.append(f"{code}: EFE error exceeds tolerance")
            if not (_finite_number(t0.get("max_abs_policy_probability_error")) and float(t0["max_abs_policy_probability_error"]) <= tol):
                per_errors.append(f"{code}: policy error exceeds tolerance")
        sel = t0.get("selected_action_index")
        if sel != actions[0]:
            per_errors.append(f"{code}: selected_action_index != simulation actions[0]")
        if not (isinstance(sel, int) and 0 <= sel < n_actions):
            per_errors.append(f"{code}: selected_action_index out of range")
        else:
            if sel >= len(action_names):
                per_errors.append(f"{code}: selected_action_index out of section action range")
            elif t0.get("selected_action_label") != action_names[sel]:
                per_errors.append(f"{code}: selected_action_label mismatch")
            best = max(range(n_actions), key=lambda u: rows[u]["policy_prob"])
            if t0.get("selected_action_is_highest_probability") is not (sel == best):
                per_errors.append(f"{code}: selected_action_is_highest_probability mismatch")
            if t0.get("highest_policy_probability_action_index") != best:
                per_errors.append(f"{code}: highest_policy_probability_action_index mismatch")
            if best >= len(action_names) or t0.get("highest_policy_probability_action_label") != action_names[best]:
                per_errors.append(f"{code}: highest_policy_probability_action_label mismatch")
        # t=1 Bayesian belief update from the recorded first action and second observation.
        t1 = worked.get("t1") if isinstance(worked.get("t1"), dict) else {}
        if not t1:
            t1_errors.append(f"{code}: missing t1 block")
        else:
            try:
                if len(observations) < 2 or len(beliefs) < 2:
                    raise ValueError("simulation lacks t=1 observation/belief")
                obs1 = observations[1]
                q1_pymdp = [float(x) for x in beliefs[1]]
                p1 = [sum(B[sel][nxt][prev] * q0[prev] for prev in range(n_states)) for nxt in range(n_states)]
                q_obs1 = [sum(A[o][s] * p1[s] for s in range(n_states)) for o in range(n_obs)]
                unnorm = [A[int(obs1)][s] * p1[s] for s in range(n_states)]
                z = sum(unnorm)
                if z <= 0:
                    raise ValueError("non-positive t=1 normalizer")
                q1 = [x / z for x in unnorm]
            except Exception as exc:  # noqa: BLE001
                t1_errors.append(f"{code}: t=1 recompute failed ({exc})")
            else:
                if t1.get("action_index") != sel or t1.get("action_label") != t0.get("selected_action_label"):
                    t1_errors.append(f"{code}: t1 action fields mismatch")
                if t1.get("observation_index") != obs1:
                    t1_errors.append(f"{code}: t1 observation_index mismatch")
                if not (isinstance(obs1, int) and 0 <= obs1 < len(obs_names) and t1.get("observation_label") == obs_names[obs1]):
                    t1_errors.append(f"{code}: t1 observation_label mismatch")
                if not _same_nested_numbers(t1.get("predicted_next_state"), p1, 1e-9):
                    t1_errors.append(f"{code}: t1 predicted_next_state mismatch")
                if not _same_nested_numbers(t1.get("predicted_observation"), q_obs1, 1e-9):
                    t1_errors.append(f"{code}: t1 predicted_observation mismatch")
                if not _same_nested_numbers(t1.get("unnormalized_posterior"), unnorm, 1e-9):
                    t1_errors.append(f"{code}: t1 unnormalized_posterior mismatch")
                if not _same_nested_numbers(t1.get("posterior_q1"), q1, 1e-9):
                    t1_errors.append(f"{code}: t1 posterior_q1 mismatch")
                if not _same_nested_numbers(t1.get("pymdp_q1"), q1_pymdp, 1e-9):
                    t1_errors.append(f"{code}: t1 pymdp_q1 mismatch")
                computed_t1_err = max(abs(q1[i] - q1_pymdp[i]) for i in range(n_states))
                if not _close(t1.get("max_abs_belief_error"), computed_t1_err, 1e-9):
                    t1_errors.append(f"{code}: t1 max_abs_belief_error mismatch")
                if not (_finite_number(t1.get("max_abs_belief_error")) and float(t1["max_abs_belief_error"]) <= tol):
                    t1_errors.append(f"{code}: t1 belief error exceeds tolerance")
                if not isinstance(t1.get("interpretation"), str) or not t1.get("interpretation", "").strip():
                    t1_errors.append(f"{code}: t1 interpretation missing")
        check = worked.get("check") if isinstance(worked.get("check"), dict) else {}
        if (
            check.get("all_finite") is not True
            or check.get("pymdp_efe_within_tolerance") is not True
            or check.get("pymdp_policy_within_tolerance") is not True
            or check.get("pymdp_t1_belief_within_tolerance") is not True
        ):
            per_errors.append(f"{code}: worked check flags not all true")
        if not _close(check.get("tolerance"), tol, 1e-12):
            per_errors.append(f"{code}: worked check tolerance unexpected")
        sources = worked.get("sources") if isinstance(worked.get("sources"), dict) else {}
        if sources.get("extracted") != f"models/{code}/extracted.json" or sources.get("simulation") != f"models/{code}/simulation.json":
            per_errors.append(f"{code}: worked sources paths mismatch")
        if not isinstance(t0.get("interpretation"), str) or not t0.get("interpretation", "").strip():
            per_errors.append(f"{code}: interpretation missing")
        model_records[code] = {
            "number": worked.get("number"),
            "model_name": worked.get("model_name"),
            "selected_action": sel,
            "selected_action_label": t0.get("selected_action_label"),
            "selected_action_is_highest_probability": t0.get("selected_action_is_highest_probability"),
            "highest_policy_probability_action": t0.get("highest_policy_probability_action_index"),
            "highest_policy_probability_action_label": t0.get("highest_policy_probability_action_label"),
            "max_abs_efe_error": t0.get("max_abs_efe_error"),
            "max_abs_policy_probability_error": t0.get("max_abs_policy_probability_error"),
            "t1_action": t1.get("action_index"),
            "t1_observation": t1.get("observation_index"),
            "max_abs_t1_belief_error": t1.get("max_abs_belief_error"),
            "all_checks": all(
                check.get(k) is True
                for k in ("all_finite", "pymdp_efe_within_tolerance", "pymdp_policy_within_tolerance", "pymdp_t1_belief_within_tolerance")
            ),
        }

    if not isinstance(wsum, dict):
        wsum_errors.append("worked_examples_summary.json missing/invalid")
    else:
        if wsum.get("schema_version") != "1.1":
            wsum_errors.append("schema_version != 1.1")
        if wsum.get("models") != 46:
            wsum_errors.append("models != 46")
        if wsum.get("all_checks_passed") is not True:
            wsum_errors.append("all_checks_passed != true")
        if not _close(wsum.get("tolerance"), tol, 1e-12):
            wsum_errors.append("tolerance != 1e-5")
        per_model = wsum.get("per_model") if isinstance(wsum.get("per_model"), dict) else {}
        if set(per_model) != set(MODEL_CODES):
            wsum_errors.append("per_model keys mismatch")
        max_efe = max((float(r["max_abs_efe_error"]) for r in model_records.values() if _finite_number(r.get("max_abs_efe_error"))), default=0.0)
        max_pol = max((float(r["max_abs_policy_probability_error"]) for r in model_records.values() if _finite_number(r.get("max_abs_policy_probability_error"))), default=0.0)
        max_t1 = max((float(r["max_abs_t1_belief_error"]) for r in model_records.values() if _finite_number(r.get("max_abs_t1_belief_error"))), default=0.0)
        if not _close(wsum.get("max_abs_efe_error"), max_efe, 1e-12):
            wsum_errors.append("max_abs_efe_error != max over models")
        if not _close(wsum.get("max_abs_policy_probability_error"), max_pol, 1e-12):
            wsum_errors.append("max_abs_policy_probability_error != max over models")
        if not _close(wsum.get("max_abs_t1_belief_error"), max_t1, 1e-12):
            wsum_errors.append("max_abs_t1_belief_error != max over models")
        if max_efe > tol or max_pol > tol or max_t1 > tol:
            wsum_errors.append("summary max error exceeds tolerance")
        for code in MODEL_CODES:
            entry = per_model.get(code)
            rec = model_records.get(code)
            if not isinstance(entry, dict) or not isinstance(rec, dict):
                wsum_errors.append(f"{code}: missing per_model entry")
                continue
            for key in rec:
                if entry.get(key) != rec[key]:
                    wsum_errors.append(f"{code}: per_model.{key} mismatch")
                    break
            if "all_checks" in entry and entry.get("all_checks") is not True:
                wsum_errors.append(f"{code}: per_model.all_checks != true")
    a.check("all 46 worked_examples/<code>.json recompute t=0 policy math from current evidence", not per_errors,
            _fmt_errors(per_errors))
    a.check(
        "all 46 worked examples: EU/IG term decompositions sum and t=1 belief updates match PyMDP",
        not t1_errors,
        _fmt_errors(t1_errors),
    )
    a.check("worked_examples_summary.json checks/aggregates match per-model files", not wsum_errors,
            _fmt_errors(wsum_errors))


def _audit_robustness(a: Audit, ideas: list[dict[str, Any]], ctx: dict[str, Any]) -> None:
    a.section("Multi-seed robustness, sensitivity, and paired analyses")
    rel = "evidence/robustness_summary.json"
    rob = a.json(rel)
    errors: list[str] = []
    ms_errors: list[str] = []
    sens_errors: list[str] = []
    paired_errors: list[str] = []
    seed0_errors: list[str] = []
    if not isinstance(rob, dict):
        a.check("evidence/robustness_summary.json valid schema and internal consistency", False, "missing/invalid JSON")
        return
    if rob.get("schema_version") != "1.0":
        errors.append("schema_version != 1.0")
    source = rob.get("source") if isinstance(rob.get("source"), dict) else {}
    summary = ctx.get("summary") if isinstance(ctx.get("summary"), dict) else {}
    active = ctx.get("active") if isinstance(ctx.get("active"), dict) else {}
    baseline = ctx.get("baseline") if isinstance(ctx.get("baseline"), dict) else {}
    actual_active_sha = _sha256(a.root / "evidence/active_inference_summary.json") if (a.root / "evidence/active_inference_summary.json").exists() else None
    actual_baseline_sha = _sha256(a.root / "evidence/baseline_v1_active_inference.json") if (a.root / "evidence/baseline_v1_active_inference.json").exists() else None
    if source.get("active_summary_sha256") != actual_active_sha:
        errors.append("source.active_summary_sha256 != current active summary")
    if source.get("baseline_summary_sha256") != actual_baseline_sha:
        errors.append("source.baseline_summary_sha256 != current baseline summary")
    if source.get("active_summary_label") != "v2_refined" or source.get("baseline_label") != "v1_baseline":
        errors.append("source labels mismatch")
    if source.get("seeds") != [0, 1, 2, 3, 4]:
        errors.append("source.seeds != 0..4")
    if list(source.get("codes", [])) != list(MODEL_CODES):
        errors.append("source.codes != M01..M46")
    for key in ("gnn_commit", "gnn_version", "pymdp_version"):
        if isinstance(summary, dict) and source.get(key) != summary.get(key):
            errors.append(f"source.{key} != summary.{key}")
    if not isinstance(rob.get("multiseed"), dict) or not isinstance(rob.get("sensitivity"), dict) or not isinstance(rob.get("paired_analysis"), dict) or not isinstance(rob.get("validation"), dict):
        errors.append("missing top-level subobjects")
    a.check("robustness_summary schema/source hashes valid", not errors, _fmt_errors(errors))

    # ---- multiseed
    ms = rob.get("multiseed") if isinstance(rob.get("multiseed"), dict) else {}
    if not isinstance(ms, dict) or not ms:
        ms_errors.append("multiseed missing")
    else:
        if ms.get("seeds") != [0, 1, 2, 3, 4]:
            ms_errors.append("multiseed.seeds != 0..4")
        per_seed = ms.get("per_seed") if isinstance(ms.get("per_seed"), dict) else {}
        models_ms = ms.get("models") if isinstance(ms.get("models"), dict) else {}
        overall = ms.get("overall") if isinstance(ms.get("overall"), dict) else {}
        if set(models_ms) != set(MODEL_CODES):
            ms_errors.append("multiseed.models keys mismatch")
        if set(per_seed) != {str(s) for s in range(5)}:
            ms_errors.append("multiseed.per_seed keys != 0..4")
        metric_keys = [
            "distinct_actions", "max_action_share", "action_entropy_normalized", "action_switch_rate",
            "mean_observed_preference", "prior_expected_preference", "preference_gain",
            "mean_chosen_expected_utility", "mean_chosen_info_gain", "mean_chosen_neg_efe",
            "policy_entropy_normalized_mean", "max_policy_prob_mean", "belief_entropy_initial",
            "belief_entropy_final", "belief_entropy_mean", "belief_entropy_reduction",
            "efe_recomputation_max_abs_error",
        ]
        for code in MODEL_CODES:
            entry = models_ms.get(code)
            if not isinstance(entry, dict):
                ms_errors.append(f"{code}: missing multiseed model entry")
                continue
            mbs = entry.get("metrics_by_seed") if isinstance(entry.get("metrics_by_seed"), dict) else {}
            if set(mbs) != {str(s) for s in range(5)}:
                ms_errors.append(f"{code}: metrics_by_seed keys mismatch")
                continue
            for seed in range(5):
                m = mbs[str(seed)]
                if not isinstance(m, dict):
                    ms_errors.append(f"{code}: seed {seed} not object")
                    break
                checks = m.get("checks") if isinstance(m.get("checks"), dict) else {}
                if not all(isinstance(checks.get(k), bool) for k in REQUIRED_AI_CHECKS):
                    ms_errors.append(f"{code}: seed {seed} checks incomplete")
                    break
                if m.get("thresholds_passed") is not all(checks[k] is True for k in REQUIRED_AI_CHECKS):
                    ms_errors.append(f"{code}: seed {seed} thresholds_passed inconsistent")
                    break
                ac = m.get("action_counts")
                if not (isinstance(ac, list) and 2 <= len(ac) <= 4 and all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in ac)):
                    ms_errors.append(f"{code}: seed {seed} action_counts invalid")
                    break
                if m.get("timesteps") != sum(ac) or m.get("distinct_actions") != sum(1 for x in ac if x > 0):
                    ms_errors.append(f"{code}: seed {seed} action histogram stats mismatch")
                    break
                for key in (
                    "max_action_share", "action_entropy_normalized", "preference_gain",
                    "mean_chosen_expected_utility", "mean_chosen_info_gain", "efe_recomputation_max_abs_error",
                ):
                    if not _finite_number(m.get(key)):
                        ms_errors.append(f"{code}: seed {seed} {key} non-finite")
                        break
            passes = [mbs[str(s)].get("thresholds_passed") is True for s in range(5)]
            if entry.get("pass_count") != sum(passes):
                ms_errors.append(f"{code}: pass_count mismatch")
            if not _close(entry.get("pass_rate"), sum(passes) / 5.0, 1e-9):
                ms_errors.append(f"{code}: pass_rate mismatch")
            if entry.get("passes_all_seeds") is not all(passes):
                ms_errors.append(f"{code}: passes_all_seeds mismatch")
            # per model mean/std/min/max across seeds
            for stat_key in ("mean", "std", "min", "max"):
                block = entry.get(stat_key) if isinstance(entry.get(stat_key), dict) else {}
                for key in block:
                    if key not in metric_keys:
                        continue
                    vals = [float(mbs[str(s)][key]) for s in range(5) if _finite_number(mbs[str(s)].get(key))]
                    if len(vals) != 5:
                        ms_errors.append(f"{code}: seed metric {key} missing")
                        break
                    stats = _float_list_stats(vals)
                    if not _close(block[key], stats[stat_key], 1e-8):
                        ms_errors.append(f"{code}: {stat_key}.{key} mismatch")
                        break
            da_hist = entry.get("distinct_action_histogram")
            if isinstance(da_hist, dict):
                exp_hist = {str(k): sum(1 for s in range(5) if mbs[str(s)].get("distinct_actions") == k) for k in (1, 2, 3, 4)}
                if da_hist != exp_hist:
                    ms_errors.append(f"{code}: distinct_action_histogram mismatch")
            if entry.get("distinct_actions_by_seed") != {str(s): mbs[str(s)].get("distinct_actions") for s in range(5)}:
                ms_errors.append(f"{code}: distinct_actions_by_seed mismatch")
            failing_any: list[str] = []
            gfbs = entry.get("gate_failures_by_seed") if isinstance(entry.get("gate_failures_by_seed"), dict) else {}
            for s in range(5):
                checks = mbs[str(s)].get("checks", {})
                exp_fail = {k: checks.get(k) is not True for k in REQUIRED_AI_CHECKS}
                if gfbs.get(str(s)) != exp_fail:
                    ms_errors.append(f"{code}: gate_failures_by_seed[{s}] mismatch")
                    break
                for k, failed in exp_fail.items():
                    if failed and k not in failing_any:
                        failing_any.append(k)
            if entry.get("failing_gates_any_seed") != failing_any:
                ms_errors.append(f"{code}: failing_gates_any_seed mismatch")
            worst = entry.get("worst_seed") if isinstance(entry.get("worst_seed"), dict) else {}
            ws = worst.get("seed")
            if ws not in range(5) or worst.get("metrics") != mbs.get(str(ws)):
                ms_errors.append(f"{code}: worst_seed invalid")

        # per-seed aggregation
        for seed in range(5):
            key = str(seed)
            block = per_seed.get(key) if isinstance(per_seed.get(key), dict) else {}
            ms_list = [models_ms[c]["metrics_by_seed"][key] for c in MODEL_CODES if isinstance(models_ms.get(c), dict) and isinstance(models_ms[c].get("metrics_by_seed"), dict)]
            if len(ms_list) != 46:
                ms_errors.append(f"seed {key}: missing model metrics")
                continue
            if block.get("models") != 46:
                ms_errors.append(f"seed {key}: models != 46")
            if block.get("thresholds_passed") != sum(1 for m in ms_list if m.get("thresholds_passed") is True):
                ms_errors.append(f"seed {key}: thresholds_passed mismatch")
            if not _close(block.get("pass_rate"), (block.get("thresholds_passed") or 0) / 46.0, 1e-9):
                ms_errors.append(f"seed {key}: pass_rate mismatch")
            exp_hist = {str(k): sum(1 for m in ms_list if m.get("distinct_actions") == k) for k in (1, 2, 3, 4)}
            if block.get("distinct_actions_histogram") != exp_hist:
                ms_errors.append(f"seed {key}: histogram mismatch")
            exp_failed = {k: sum(1 for m in ms_list if not (isinstance(m.get("checks"), dict) and m["checks"].get(k) is True)) for k in REQUIRED_AI_CHECKS}
            if block.get("checks_failed") != exp_failed:
                ms_errors.append(f"seed {key}: checks_failed mismatch")
            exp_failing = [c for c, m in zip(MODEL_CODES, ms_list, strict=False) if m.get("thresholds_passed") is not True]
            if block.get("failing_codes") != exp_failing:
                ms_errors.append(f"seed {key}: failing_codes mismatch")
            for stat_key in ("mean", "std", "min", "max"):
                block_stats = block.get(stat_key) if isinstance(block.get(stat_key), dict) else {}
                for metric in metric_keys:
                    vals = [float(m[metric]) for m in ms_list if _finite_number(m.get(metric))]
                    if len(vals) != 46:
                        ms_errors.append(f"seed {key}: metric {metric} missing")
                        break
                    stats = _float_list_stats(vals)
                    if not _close(block_stats.get(metric), stats[stat_key], 1e-8):
                        ms_errors.append(f"seed {key}: {stat_key}.{metric} mismatch")
                        break
            if block.get("seed") != seed:
                ms_errors.append(f"seed {key}: seed field mismatch")

        # overall aggregation
        all_runs = [models_ms[c]["metrics_by_seed"][str(s)] for c in MODEL_CODES for s in range(5)]
        if overall.get("models") != 46 or overall.get("model_seeds") != 230:
            ms_errors.append("overall models/model_seeds mismatch")
        pass_count_total = sum(int(models_ms[c].get("pass_count", 0)) for c in MODEL_CODES)
        if overall.get("thresholds_passed") != pass_count_total or pass_count_total != sum(
            per_seed[str(s)].get("thresholds_passed", 0) for s in range(5)
        ):
            ms_errors.append("overall thresholds_passed not consistent with per_seed/models")
        if not _close(overall.get("pass_rate"), pass_count_total / 230.0, 1e-9):
            ms_errors.append("overall pass_rate mismatch")
        all_codes = [c for c in MODEL_CODES if models_ms[c].get("pass_count") == 5]
        any_codes = [c for c in MODEL_CODES if models_ms[c].get("pass_count", 0) > 0]
        if overall.get("models_passing_all_seeds") != len(all_codes) or overall.get("models_passing_all_seeds_codes") != all_codes:
            ms_errors.append("overall models_passing_all_seeds mismatch")
        if overall.get("models_passing_any_seed") != len(any_codes) or overall.get("models_passing_any_seed_codes") != any_codes:
            ms_errors.append("overall models_passing_any_seed mismatch")
        exp_hist_all = {str(k): sum(1 for m in all_runs if m.get("distinct_actions") == k) for k in (1, 2, 3, 4)}
        if overall.get("distinct_actions_histogram") != exp_hist_all:
            ms_errors.append("overall distinct_actions_histogram mismatch")
        exp_failed_all = {k: sum(1 for m in all_runs if not (isinstance(m.get("checks"), dict) and m["checks"].get(k) is True)) for k in REQUIRED_AI_CHECKS}
        if overall.get("checks_failed") != exp_failed_all:
            ms_errors.append("overall checks_failed mismatch")
        if overall.get("pass_rate_by_seed") != {str(s): per_seed[str(s)].get("pass_rate") for s in range(5)}:
            ms_errors.append("overall pass_rate_by_seed mismatch")
        for stat_key in ("mean", "std", "min", "max"):
            block_stats = overall.get(stat_key) if isinstance(overall.get(stat_key), dict) else {}
            for metric in metric_keys:
                vals = [float(m[metric]) for m in all_runs if _finite_number(m.get(metric))]
                if len(vals) != 230:
                    ms_errors.append(f"overall metric {metric} missing")
                    break
                stats = _float_list_stats(vals)
                if not _close(block_stats.get(metric), stats[stat_key], 1e-8):
                    ms_errors.append(f"overall {stat_key}.{metric} mismatch")
                    break

        # seed-0 vs official active summary
        active_models = active.get("models") if isinstance(active, dict) and isinstance(active.get("models"), dict) else {}
        for code in MODEL_CODES:
            m0 = models_ms.get(code, {}).get("metrics_by_seed", {}).get("0")
            ae = active_models.get(code)
            if not (isinstance(m0, dict) and isinstance(ae, dict)):
                seed0_errors.append(f"{code}: missing seed0/active entry")
                continue
            for key, val in m0.items():
                if key not in ae:
                    continue
                got = ae[key]
                if isinstance(val, list) or isinstance(got, list):
                    if val != got:
                        seed0_errors.append(f"{code}: {key} seed0 != active")
                        break
                elif isinstance(val, dict) or isinstance(got, dict):
                    if val != got:
                        seed0_errors.append(f"{code}: {key} seed0 != active")
                        break
                elif isinstance(val, bool) or isinstance(got, bool) or isinstance(val, str):
                    if val != got:
                        seed0_errors.append(f"{code}: {key} seed0 != active")
                        break
                elif not _close(val, got, 1e-9):
                    seed0_errors.append(f"{code}: {key} seed0 != active")
                    break
        validation = rob.get("validation") if isinstance(rob.get("validation"), dict) else {}
        if validation.get("seed0_matches_official") is not True:
            seed0_errors.append("validation.seed0_matches_official != true")
        if validation.get("seed0_mismatch_count") != 0 or validation.get("seed0_mismatches") != []:
            seed0_errors.append("validation reports seed0 mismatches")
        if validation.get("seed0_models_compared") != 46:
            seed0_errors.append("seed0_models_compared != 46")
        if validation.get("matrix_validation_errors") != 0 or validation.get("simulation_errors") != 0:
            seed0_errors.append("validation matrix/simulation errors nonzero")
        if not _finite_number(validation.get("max_seed0_abs_difference")) or not _finite_number(validation.get("seed0_tolerance")):
            seed0_errors.append("validation seed0 error fields not finite")
        elif float(validation["max_seed0_abs_difference"]) > float(validation["seed0_tolerance"]):
            seed0_errors.append("seed0 max difference exceeds tolerance")
    a.check("robustness multiseed schema/46 models/seeds 0-4/per-seed and overall consistency", not ms_errors,
            _fmt_errors(ms_errors))
    a.check("robustness seed 0 matches official active_inference_summary exactly", not seed0_errors,
            _fmt_errors(seed0_errors))

    # ---- sensitivity
    sens = rob.get("sensitivity") if isinstance(rob.get("sensitivity"), dict) else {}
    if not isinstance(sens, dict) or not sens:
        sens_errors.append("sensitivity missing")
    else:
        if sens.get("baseline_condition") != "baseline":
            sens_errors.append("baseline_condition != baseline")
        design = sens.get("design") if isinstance(sens.get("design"), dict) else {}
        design_conditions = design.get("conditions") if isinstance(design.get("conditions"), list) else []
        all_conditions = design.get("all_conditions") if isinstance(design.get("all_conditions"), list) else []
        conditions = sens.get("conditions") if isinstance(sens.get("conditions"), dict) else {}
        expected_perturb = [
            "c_scale_0.5", "c_scale_1.5", "b_mix_uniform_0.2", "a_mix_uniform_0.2",
            "d_mix_uniform_0.3", "gamma_8", "gamma_32",
        ]
        if design_conditions != expected_perturb:
            sens_errors.append("design.conditions unexpected")
        if all_conditions != ["baseline"] + expected_perturb:
            sens_errors.append("design.all_conditions unexpected")
        if set(conditions) != set(["baseline"] + expected_perturb):
            sens_errors.append("conditions keys unexpected")
        base_cond = conditions.get("baseline") if isinstance(conditions.get("baseline"), dict) else {}
        base_models = base_cond.get("models") if isinstance(base_cond.get("models"), dict) else {}
        if set(base_models) != set(MODEL_CODES):
            sens_errors.append("baseline condition models keys mismatch")
        base_summary = base_cond.get("summary") if isinstance(base_cond.get("summary"), dict) else {}
        base_metrics = {
            key: float(base_summary.get("mean", {}).get(key, 0.0))
            for key in ("action_entropy_normalized", "preference_gain", "mean_chosen_expected_utility", "mean_chosen_info_gain")
            if isinstance(base_summary.get("mean"), dict)
        }
        summary_comparison = sens.get("summary_comparison") if isinstance(sens.get("summary_comparison"), dict) else {}
        for cname in ["baseline"] + expected_perturb:
            cond = conditions.get(cname)
            if not isinstance(cond, dict):
                sens_errors.append(f"{cname}: missing condition")
                continue
            summ = cond.get("summary") if isinstance(cond.get("summary"), dict) else {}
            cmodels = cond.get("models") if isinstance(cond.get("models"), dict) else {}
            if set(cmodels) != set(MODEL_CODES):
                sens_errors.append(f"{cname}: models keys mismatch")
                continue
            for code in MODEL_CODES:
                entry = cmodels.get(code)
                if not isinstance(entry, dict):
                    sens_errors.append(f"{cname}/{code}: entry not object")
                    continue
                checks = entry.get("checks") if isinstance(entry.get("checks"), dict) else {}
                if not all(isinstance(checks.get(k), bool) for k in REQUIRED_AI_CHECKS):
                    sens_errors.append(f"{cname}/{code}: checks incomplete")
                    continue
                if entry.get("thresholds_passed") is not all(checks[k] is True for k in REQUIRED_AI_CHECKS):
                    sens_errors.append(f"{cname}/{code}: thresholds_passed inconsistent")
                if entry.get("gates_passed") != sum(1 for k in REQUIRED_AI_CHECKS if checks.get(k) is True):
                    sens_errors.append(f"{cname}/{code}: gates_passed mismatch")
                if not _finite_number(entry.get("efe_recomputation_max_abs_error")):
                    sens_errors.append(f"{cname}/{code}: EFE error non-finite")
                b = base_models.get(code)
                if isinstance(b, dict):
                    exp_lost = [k for k in REQUIRED_AI_CHECKS if b.get("checks", {}).get(k) is True and checks.get(k) is not True]
                    if sorted(entry.get("checks_lost", [])) != sorted(exp_lost):
                        sens_errors.append(f"{cname}/{code}: checks_lost mismatch")
                    deltas = entry.get("delta_vs_baseline") if isinstance(entry.get("delta_vs_baseline"), dict) else {}
                    for key, val in deltas.items():
                        if key in entry and key in b and _finite_number(entry.get(key)) and _finite_number(b.get(key)):
                            if not _close(val, float(entry[key]) - float(b[key]), 1e-9):
                                sens_errors.append(f"{cname}/{code}: delta_vs_baseline.{key} mismatch")
                                break
            # summary derivation
            entries = [cmodels[c] for c in MODEL_CODES if isinstance(cmodels.get(c), dict)]
            if summ.get("models") != len(entries):
                sens_errors.append(f"{cname}: summary.models mismatch")
            passed = sum(1 for e in entries if e.get("thresholds_passed") is True)
            if summ.get("thresholds_passed") != passed:
                sens_errors.append(f"{cname}: summary.thresholds_passed mismatch")
            if not _close(summ.get("pass_rate"), passed / 46.0, 1e-9):
                sens_errors.append(f"{cname}: summary.pass_rate mismatch")
            exp_hist = {str(k): sum(1 for e in entries if e.get("distinct_actions") == k) for k in (1, 2, 3, 4)}
            if summ.get("distinct_actions_histogram") != exp_hist:
                sens_errors.append(f"{cname}: summary distinct_actions_histogram mismatch")
            exp_failed = {k: sum(1 for e in entries if e.get("checks", {}).get(k) is not True) for k in REQUIRED_AI_CHECKS}
            if summ.get("checks_failed") != exp_failed:
                sens_errors.append(f"{cname}: summary checks_failed mismatch")
            exp_failing = [c for c in MODEL_CODES if cmodels.get(c, {}).get("thresholds_passed") is not True]
            if summ.get("failing_codes") != exp_failing:
                sens_errors.append(f"{cname}: summary failing_codes mismatch")
            if summ.get("gates_passed") != sum(int(e.get("gates_passed", 0)) for e in entries):
                sens_errors.append(f"{cname}: summary gates_passed mismatch")
            if summ.get("gates_available") != 184:
                sens_errors.append(f"{cname}: summary gates_available != 184")
            if summ.get("models_preserving_all_gates") != passed:
                sens_errors.append(f"{cname}: summary models_preserving_all_gates mismatch")
            for key in ("mean", "std", "min", "max"):
                block = summ.get(key) if isinstance(summ.get(key), dict) else {}
                for metric in block:
                    if metric in ("timesteps", "code"):
                        continue
                    vals = [float(e[metric]) for e in entries if _finite_number(e.get(metric))]
                    if len(vals) == 46:
                        stats = _float_list_stats(vals)
                        if not _close(block[metric], stats[key], 1e-8):
                            sens_errors.append(f"{cname}: summary {key}.{metric} mismatch")
                            break
            # summary comparison baseline delta
            comparison = summary_comparison.get(cname) if isinstance(summary_comparison.get(cname), dict) else {}
            if cname != "baseline":
                if not _close(comparison.get("delta_mean_action_entropy"), float(summ.get("mean", {}).get("action_entropy_normalized", 0.0)) - base_metrics.get("action_entropy_normalized", 0.0), 1e-8):
                    sens_errors.append(f"{cname}: delta_mean_action_entropy mismatch")
                if not _close(comparison.get("delta_mean_preference_gain"), float(summ.get("mean", {}).get("preference_gain", 0.0)) - base_metrics.get("preference_gain", 0.0), 1e-8):
                    sens_errors.append(f"{cname}: delta_mean_preference_gain mismatch")
            if not _finite_number(comparison.get("gates_passed")) and isinstance(comparison, dict):
                pass
        # baseline condition must equal official active seed 0
        active_models = active.get("models") if isinstance(active, dict) and isinstance(active.get("models"), dict) else {}
        for code in MODEL_CODES:
            bm = base_models.get(code)
            ae = active_models.get(code)
            if isinstance(bm, dict) and isinstance(ae, dict):
                for key in (
                    "action_counts", "observation_counts", "distinct_actions", "max_action_share",
                    "action_entropy_normalized", "preference_gain", "mean_chosen_expected_utility",
                    "mean_chosen_info_gain", "policy_entropy_normalized_mean",
                    "belief_entropy_reduction", "efe_recomputation_max_abs_error",
                    "thresholds_passed",
                ):
                    if key in ae and key in bm:
                        same = bm[key] == ae[key] if isinstance(ae[key], list) or isinstance(ae[key], bool) else _close(bm[key], ae[key], 1e-9)
                        if not same:
                            sens_errors.append(f"baseline condition {code}.{key} != active summary")
                            break
        fragile = sens.get("fragile_models") if isinstance(sens.get("fragile_models"), list) else []
        if not fragile:
            sens_errors.append("fragile_models missing/empty")
        for item in fragile:
            if not isinstance(item, dict) or item.get("code") not in MODEL_CODES or not _finite_number(item.get("fragility_score")):
                sens_errors.append("fragile_models entry invalid")
                break
    a.check("robustness sensitivity conditions 46 models/7 perturbations internally consistent", not sens_errors,
            _fmt_errors(sens_errors))

    # ---- paired analysis
    paired = rob.get("paired_analysis") if isinstance(rob.get("paired_analysis"), dict) else {}
    if not isinstance(paired, dict) or not paired:
        paired_errors.append("paired_analysis missing")
    else:
        if paired.get("n") != 46:
            paired_errors.append("paired_analysis.n != 46")
        codes = paired.get("codes") if isinstance(paired.get("codes"), list) else []
        if codes != list(MODEL_CODES):
            paired_errors.append("paired_analysis.codes != M01..M46")
        if paired.get("missing_baseline_codes") != [] or paired.get("missing_refined_codes") != []:
            paired_errors.append("paired_analysis missing lists non-empty")
        metrics = paired.get("metrics") if isinstance(paired.get("metrics"), dict) else {}
        expected_metrics = {
            "gate_pass", "distinct_actions", "action_entropy_normalized", "max_action_share",
            "preference_gain", "mean_chosen_expected_utility", "mean_chosen_info_gain",
            "mean_chosen_neg_efe", "belief_entropy_reduction", "policy_entropy_normalized_mean",
        }
        if set(metrics) != expected_metrics:
            paired_errors.append("paired_analysis.metrics keys mismatch")
        active_models = active.get("models") if isinstance(active, dict) and isinstance(active.get("models"), dict) else {}
        base_models = baseline.get("models") if isinstance(baseline, dict) and isinstance(baseline.get("models"), dict) else {}
        field_map = {
            "gate_pass": None,
            "distinct_actions": "distinct_actions",
            "action_entropy_normalized": "action_entropy_normalized",
            "max_action_share": "max_action_share",
            "preference_gain": "preference_gain",
            "mean_chosen_expected_utility": "mean_chosen_expected_utility",
            "mean_chosen_info_gain": "mean_chosen_info_gain",
            "mean_chosen_neg_efe": "mean_chosen_neg_efe",
            "belief_entropy_reduction": "belief_entropy_reduction",
            "policy_entropy_normalized_mean": "policy_entropy_normalized_mean",
        }
        for name, field in field_map.items():
            block = metrics.get(name)
            if not isinstance(block, dict):
                paired_errors.append(f"{name}: missing metric block")
                continue
            if block.get("n") != 46:
                paired_errors.append(f"{name}: n != 46")
            if field is None:
                bvals = [1.0 if base_models.get(c, {}).get("thresholds_passed") is True else 0.0 for c in MODEL_CODES]
                rvals = [1.0 if active_models.get(c, {}).get("thresholds_passed") is True else 0.0 for c in MODEL_CODES]
            else:
                bvals = [float(base_models.get(c, {}).get(field, 0.0)) for c in MODEL_CODES]
                rvals = [float(active_models.get(c, {}).get(field, 0.0)) for c in MODEL_CODES]
            diffs = [r - b for r, b in zip(rvals, bvals, strict=True)]
            if not _close(block.get("baseline_mean"), sum(bvals) / 46.0, 1e-9):
                paired_errors.append(f"{name}: baseline_mean mismatch")
            if not _close(block.get("refined_mean"), sum(rvals) / 46.0, 1e-9):
                paired_errors.append(f"{name}: refined_mean mismatch")
            mean_diff = sum(diffs) / 46.0
            if not _close(block.get("mean_diff"), mean_diff, 1e-9):
                paired_errors.append(f"{name}: mean_diff mismatch")
            sd_diff = math.sqrt(sum((d - mean_diff) ** 2 for d in diffs) / 45.0)
            if not _close(block.get("sd_diff"), sd_diff, 1e-8):
                paired_errors.append(f"{name}: sd_diff mismatch")
            sign_pos = sum(1 for d in diffs if d > 1e-15)
            sign_zero = sum(1 for d in diffs if abs(d) <= 1e-15)
            sign_neg = sum(1 for d in diffs if d < -1e-15)
            if block.get("n_positive") != sign_pos or block.get("n_zero") != sign_zero or block.get("n_negative") != sign_neg:
                paired_errors.append(f"{name}: sign counts mismatch")
            if "n_up" in block or "n_tie" in block or "n_down" in block:
                if block.get("n_up") != sign_pos or block.get("n_tie") != sign_zero or block.get("n_down") != sign_neg:
                    paired_errors.append(f"{name}: n_up/tie/down mismatch")
            ci = block.get("bootstrap_ci_95")
            if not (isinstance(ci, list) and len(ci) == 2 and all(_finite_number(x) for x in ci)):
                paired_errors.append(f"{name}: bootstrap_ci_95 invalid")
            effect = mean_diff / sd_diff if sd_diff > 0 else None
            hedges = effect * (1 - 3 / (4 * (46 - 1) - 1)) if effect is not None else None
            if effect is not None and not _close(block.get("standardized_paired_effect"), effect, 1e-8):
                paired_errors.append(f"{name}: standardized_paired_effect mismatch")
            if hedges is not None and not _close(block.get("hedges_g"), hedges, 1e-8):
                paired_errors.append(f"{name}: hedges_g mismatch")
        # gate transitions + McNemar
        gate_block = metrics.get("gate_pass") if isinstance(metrics.get("gate_pass"), dict) else {}
        gt = paired.get("gate_transitions") if isinstance(paired.get("gate_transitions"), dict) else {}
        bpass = {c: base_models.get(c, {}).get("thresholds_passed") is True for c in MODEL_CODES}
        rpass = {c: active_models.get(c, {}).get("thresholds_passed") is True for c in MODEL_CODES}
        exp_gt = {
            "fail_to_pass": sum(1 for c in MODEL_CODES if not bpass[c] and rpass[c]),
            "pass_to_fail": sum(1 for c in MODEL_CODES if bpass[c] and not rpass[c]),
            "both_pass": sum(1 for c in MODEL_CODES if bpass[c] and rpass[c]),
            "both_fail": sum(1 for c in MODEL_CODES if not bpass[c] and not rpass[c]),
        }
        if gt != exp_gt:
            paired_errors.append(f"gate_transitions mismatch: {gt} vs {exp_gt}")
        if isinstance(gate_block, dict):
            base_pass_n = sum(bpass.values())
            ref_pass_n = sum(rpass.values())
            if not _close(gate_block.get("baseline_mean"), base_pass_n / 46.0, 1e-9):
                paired_errors.append("gate_pass baseline_mean mismatch")
            if not _close(gate_block.get("refined_mean"), ref_pass_n / 46.0, 1e-9):
                paired_errors.append("gate_pass refined_mean mismatch")
        b, c = exp_gt["fail_to_pass"], exp_gt["pass_to_fail"]
        if b + c == 0:
            pval = 1.0
        else:
            tail = sum(math.comb(b + c, k) for k in range(0, min(b, c) + 1))
            pval = min(1.0, 2.0 * tail / (2 ** (b + c)))
        if not _close(paired.get("mcnemar_or_binomial_p"), pval, 1e-12):
            paired_errors.append("mcnemar/binomial p mismatch")
        if not isinstance(paired.get("caveats"), list) or not paired.get("caveats"):
            paired_errors.append("paired caveats missing")
    a.check("robustness paired_analysis n=46, means/signs/effects/transitions derive from summaries", not paired_errors,
            _fmt_errors(paired_errors))


def _audit_state_contingency(a: Audit, ideas: list[dict[str, Any]], ctx: dict[str, Any]) -> None:
    a.section("State-contingency and normalized metrics")
    sc = a.json("evidence/state_contingency_summary.json")
    errors: list[str] = []
    grid_errors: list[str] = []
    summary = ctx.get("summary") if isinstance(ctx.get("summary"), dict) else {}
    active = ctx.get("active") if isinstance(ctx.get("active"), dict) else {}
    active_models = active.get("models") if isinstance(active.get("models"), dict) else {}
    if not isinstance(sc, dict):
        errors.append("state_contingency_summary.json missing/invalid")
    else:
        if sc.get("schema_version") != "1.0":
            errors.append("schema_version != 1.0")
        src = sc.get("source") if isinstance(sc.get("source"), dict) else {}
        if src.get("evidence_summary_sha256") != ctx.get("summary_sha"):
            errors.append("source.evidence_summary_sha256 != current summary")
        if src.get("active_inference_summary_sha256") != ctx.get("active_sha"):
            errors.append("source.active_inference_summary_sha256 != current active summary")
        for key in ("gnn_version", "gnn_commit", "pymdp_version"):
            if isinstance(summary, dict) and src.get(key) != summary.get(key):
                errors.append(f"source.{key} != summary.{key}")
        if isinstance(summary, dict) and src.get("evidence_generated_at") != summary.get("generated_at"):
            errors.append("source.evidence_generated_at != summary.generated_at")
        defs = sc.get("thresholds_or_definitions") if isinstance(sc.get("thresholds_or_definitions"), dict) else {}
        if not _close(src.get("simplex_step", defs.get("simplex_step")), 0.05, 1e-12):
            errors.append("simplex_step != 0.05")
        if src.get("grid_points") != 231 or defs.get("grid_points") != 231:
            errors.append("grid_points != 231")
        if not _close(src.get("gamma_default", defs.get("gamma_default")), 16.0, 1e-9):
            errors.append("gamma_default != 16")
        models_sc = sc.get("models") if isinstance(sc.get("models"), dict) else {}
        if set(models_sc) != set(MODEL_CODES):
            errors.append(f"models keys mismatch ({len(models_sc)})")
        model_entries: dict[str, dict[str, Any]] = {}
        for idea in ideas:
            code = str(idea.get("code", ""))
            e = models_sc.get(code)
            if not isinstance(e, dict):
                errors.append(f"{code}: missing model entry")
                continue
            model_entries[code] = e
            if e.get("code") != code:
                errors.append(f"{code}: code mismatch")
            if e.get("section") != idea.get("section") or e.get("part") != idea.get("part"):
                errors.append(f"{code}: section/part mismatch")
            if e.get("grid_points") != 231:
                errors.append(f"{code}: grid_points != 231")
            oac = e.get("optimal_action_counts")
            bigh = e.get("best_ig_action_counts")
            for label, counts, fracs_key in (
                ("optimal_action_counts", oac, "optimal_action_fractions"),
                ("best_ig_action_counts", bigh, "best_ig_action_fractions"),
            ):
                if not (isinstance(counts, list) and 2 <= len(counts) <= 4 and all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in counts)):
                    errors.append(f"{code}: invalid {label}")
                    continue
                if sum(counts) != 231:
                    errors.append(f"{code}: {label} does not sum to 231")
                fracs = e.get(fracs_key)
                if not (isinstance(fracs, list) and len(fracs) == len(counts) and all(_finite_number(x) for x in fracs)):
                    errors.append(f"{code}: invalid {fracs_key}")
                else:
                    exp_fracs = [x / 231.0 for x in counts]
                    if not all(_close(a, b, 1e-9) for a, b in zip(fracs, exp_fracs, strict=True)):
                        errors.append(f"{code}: {fracs_key} mismatch")
                    if abs(sum(fracs) - 1.0) > 1e-9:
                        errors.append(f"{code}: {fracs_key} does not sum to 1")
            if isinstance(oac, list):
                nopt = sum(1 for x in oac if x > 0)
                if e.get("n_optimal_actions") != nopt:
                    errors.append(f"{code}: n_optimal_actions mismatch")
                if e.get("all_actions_ever_optimal") is not (nopt == len(oac)):
                    errors.append(f"{code}: all_actions_ever_optimal mismatch")
                if not _close(e.get("simplex_action_entropy_normalized"), _normalized_entropy([float(x) for x in oac]), 1e-9):
                    errors.append(f"{code}: simplex entropy mismatch")
                grid_opt = [i for i, x in enumerate(oac) if x > 0]
                if e.get("grid_optimal_actions") != grid_opt:
                    errors.append(f"{code}: grid_optimal_actions mismatch")
                if e.get("grid_never_optimal_actions") != [i for i in range(len(oac)) if i not in grid_opt]:
                    errors.append(f"{code}: grid_never_optimal_actions mismatch")
            if isinstance(bigh, list) and e.get("n_best_ig_actions") != sum(1 for x in bigh if x > 0):
                errors.append(f"{code}: n_best_ig_actions mismatch")
            ac = active_models.get(code, {}).get("action_counts") if isinstance(active_models.get(code), dict) else None
            if ac is not None:
                if e.get("observed_action_counts") != ac:
                    errors.append(f"{code}: observed_action_counts != active summary")
                exp_obs = [i for i, x in enumerate(ac) if x > 0]
                if e.get("observed_distinct_actions") != sum(1 for x in ac if x > 0):
                    errors.append(f"{code}: observed_distinct_actions mismatch")
                if e.get("observed_actions") != exp_obs:
                    errors.append(f"{code}: observed_actions mismatch")
                n_actions_here = len(ac)
                if e.get("unused_actions") != [i for i in range(n_actions_here) if i not in exp_obs]:
                    errors.append(f"{code}: unused_actions mismatch")
                if isinstance(oac, list):
                    grid_opt = [i for i, x in enumerate(oac) if x > 0]
                    never_on_grid_obs = [i for i in exp_obs if i not in grid_opt]
                    never_obs_opt = [i for i in grid_opt if i not in exp_obs]
                    inter = [i for i in range(len(ac)) if i in exp_obs and i in grid_opt]
                    if e.get("never_optimal_on_grid_but_observed") != never_on_grid_obs:
                        errors.append(f"{code}: never_optimal_on_grid_but_observed mismatch")
                    if e.get("never_observed_but_optimal_on_grid") != never_obs_opt:
                        errors.append(f"{code}: never_observed_but_optimal_on_grid mismatch")
                    if e.get("grid_optimal_observed_fraction") is not None:
                        frac_exp = len(inter) / len(grid_opt) if grid_opt else 1.0
                        if not _close(e.get("grid_optimal_observed_fraction"), frac_exp, 1e-9):
                            errors.append(f"{code}: grid_optimal_observed_fraction mismatch")
                    if "observed_grid_optimal_fraction" in e and exp_obs:
                        if not _close(e.get("observed_grid_optimal_fraction"), len(inter) / len(exp_obs), 1e-9):
                            errors.append(f"{code}: observed_grid_optimal_fraction mismatch")

        # aggregates
        agg = sc.get("aggregates") if isinstance(sc.get("aggregates"), dict) else {}
        if agg.get("models") != 46 or agg.get("grid_points") != 231:
            errors.append("aggregates models/grid_points mismatch")
        entries = [model_entries[c] for c in MODEL_CODES if c in model_entries]
        if len(entries) == 46:
            exp_opt_hist = {str(k): sum(1 for e in entries if e.get("n_optimal_actions") == k) for k in (1, 2, 3, 4)}
            exp_ig_hist = {str(k): sum(1 for e in entries if e.get("n_best_ig_actions") == k) for k in (1, 2, 3, 4)}
            exp_obs_hist = {str(k): sum(1 for e in entries if e.get("observed_distinct_actions") == k) for k in (1, 2, 3, 4)}
            if agg.get("optimal_action_count_histogram") != exp_opt_hist:
                errors.append("aggregates optimal_action_count_histogram mismatch")
            if agg.get("best_ig_action_count_histogram") != exp_ig_hist:
                errors.append("aggregates best_ig_action_count_histogram mismatch")
            if agg.get("observed_distinct_actions_histogram") != exp_obs_hist:
                errors.append("aggregates observed_distinct_actions_histogram mismatch")
            if not _close(agg.get("mean_n_optimal_actions"), sum(float(e.get("n_optimal_actions", 0)) for e in entries) / 46, 1e-9):
                errors.append("aggregates mean_n_optimal_actions mismatch")
            if not _close(agg.get("mean_simplex_action_entropy_normalized"), sum(float(e.get("simplex_action_entropy_normalized", 0)) for e in entries) / 46, 1e-9):
                errors.append("aggregates mean_simplex_action_entropy_normalized mismatch")
            if not _close(agg.get("mean_n_best_ig_actions"), sum(float(e.get("n_best_ig_actions", 0)) for e in entries) / 46, 1e-9):
                errors.append("aggregates mean_n_best_ig_actions mismatch")
            if agg.get("total_tie_points") != sum(int(e.get("tie_points", 0)) for e in entries):
                errors.append("aggregates total_tie_points mismatch")
            if agg.get("models_unexercised_grid_optimal_actions") != [c for c in MODEL_CODES if model_entries.get(c, {}).get("never_observed_but_optimal_on_grid")]:
                errors.append("aggregates models_unexercised_grid_optimal_actions mismatch")
            if agg.get("models_with_never_optimal_on_grid_but_observed") != [c for c in MODEL_CODES if model_entries.get(c, {}).get("never_optimal_on_grid_but_observed")]:
                errors.append("aggregates models_with_never_optimal_on_grid_but_observed mismatch")
            if not _close(agg.get("mean_grid_optimal_observed_fraction"), sum(float(e.get("grid_optimal_observed_fraction", 0)) for e in entries) / 46, 1e-9):
                errors.append("aggregates mean_grid_optimal_observed_fraction mismatch")
        # groups
        groups = sc.get("groups") if isinstance(sc.get("groups"), dict) else {}
        group_codes: list[str] = []
        for gname, g in groups.items():
            if not isinstance(g, dict):
                errors.append(f"group {gname}: not object")
                continue
            gc = g.get("codes") if isinstance(g.get("codes"), list) else []
            group_codes.extend(str(c) for c in gc)
            expected_gc = [x.get("code") for x in ideas if x.get("section") == gname]
            if gc != expected_gc:
                errors.append(f"group {gname}: codes mismatch")
            if g.get("models") != len(gc):
                errors.append(f"group {gname}: models mismatch")
            g_entries = [model_entries[c] for c in gc if c in model_entries]
            if len(g_entries) == len(gc):
                if g.get("optimal_action_count_histogram") != {str(k): sum(1 for e in g_entries if e.get("n_optimal_actions") == k) for k in (1, 2, 3, 4)}:
                    errors.append(f"group {gname}: optimal histogram mismatch")
                if g.get("observed_distinct_actions_histogram") != {str(k): sum(1 for e in g_entries if e.get("observed_distinct_actions") == k) for k in (1, 2, 3, 4)}:
                    errors.append(f"group {gname}: observed histogram mismatch")
                if gc and not _close(g.get("mean_n_optimal_actions"), sum(float(e.get("n_optimal_actions", 0)) for e in g_entries) / len(g_entries), 1e-9):
                    errors.append(f"group {gname}: mean_n_optimal_actions mismatch")
        if sorted(group_codes) != list(MODEL_CODES):
            errors.append("groups do not partition all 46 models")

    # Recompute the full 231-point simplex grid for a deterministic sample.
    sample = ["M01", "M20", "M32", "M46"]
    for code in sample:
        e = (sc or {}).get("models", {}).get(code) if isinstance(sc, dict) else None
        ext = ctx["extracted"].get(code)
        sim = ctx["simulations"].get(code)
        if not (isinstance(e, dict) and isinstance(ext, dict) and isinstance(sim, dict)):
            grid_errors.append(f"{code}: missing data for grid spot-check")
            continue
        try:
            data = ext.get("data", {})
            A = _to_floats(data["A_matrix"])
            B = _to_floats(data["B_matrix"])
            C = _to_floats(data["C_vector"])
            E = _to_floats(data["E_vector"])
            gamma = float(e.get("gamma", sim.get("model_parameters", {}).get("gamma", 16.0)))
            n_states = len(_to_floats(data.get("D_vector")))
            n_actions = len(E)
            counts = [0] * n_actions
            if n_states == 3:
                n = 20
                points = []
                for i in range(n + 1):
                    for j in range(n + 1 - i):
                        k = n - i - j
                        points.append([i / n, j / n, k / n])
            else:
                from gnn_a16z_2027.state_contingency import simplex_points
                points = simplex_points(n_states)
            for q in points:
                rows = decompose_efe(A, B, C, q, gamma=gamma, E=E)
                best = max(range(n_actions), key=lambda u: (rows[u]["policy_prob"], -u))
                counts[best] += 1
            if counts != e.get("optimal_action_counts"):
                grid_errors.append(f"{code}: grid recompute {counts} != {e.get('optimal_action_counts')}")
        except Exception as exc:  # noqa: BLE001
            grid_errors.append(f"{code}: grid recompute failed ({exc})")
    a.check("state_contingency_summary 46 models, 231-point simplex counts/fractions/histograms consistent", not errors,
            _fmt_errors(errors))
    a.check("state-contingency simplex grid recomputation matches sample models", not grid_errors,
            _fmt_errors(grid_errors))

    # ---- normalized metrics
    norm = a.json("evidence/normalized_metrics_summary.json")
    n_errors: list[str] = []
    active_models = active.get("models") if isinstance(active.get("models"), dict) else {}
    base = ctx.get("baseline") if isinstance(ctx.get("baseline"), dict) else {}
    base_models = base.get("models") if isinstance(base.get("models"), dict) else {}
    if not isinstance(norm, dict):
        n_errors.append("normalized_metrics_summary.json missing/invalid")
    else:
        if norm.get("schema_version") != "1.0":
            n_errors.append("schema_version != 1.0")
        nsrc = norm.get("source") if isinstance(norm.get("source"), dict) else {}
        if nsrc.get("baseline_summary_sha256") != ctx.get("baseline_sha"):
            n_errors.append("source.baseline_summary_sha256 mismatch")
        if nsrc.get("refined_summary_sha256") != ctx.get("active_sha"):
            n_errors.append("source.refined_summary_sha256 mismatch")
        if nsrc.get("baseline_label") != "v1_baseline" or nsrc.get("refined_label") != "v2_refined":
            n_errors.append("source labels mismatch")
        nmodels = norm.get("models") if isinstance(norm.get("models"), dict) else {}
        if set(nmodels) != set(MODEL_CODES):
            n_errors.append(f"models keys mismatch ({len(nmodels)})")
        fallback = norm.get("v1_c_ranges_fallback") if isinstance(norm.get("v1_c_ranges_fallback"), dict) else {}
        if set(fallback) != set(MODEL_CODES):
            n_errors.append("v1_c_ranges_fallback keys mismatch")
        for code in MODEL_CODES:
            entry = nmodels.get(code)
            if not isinstance(entry, dict):
                n_errors.append(f"{code}: missing normalized entry")
                continue
            for version in ("v1", "v2"):
                block = entry.get(version)
                if not isinstance(block, dict):
                    n_errors.append(f"{code}.{version}: missing block")
                    continue
                for key in ("c_min", "c_max", "c_range", "c_mean", "preference_gain_raw", "preference_gain_normalized", "chosen_eu_raw", "chosen_eu_quantile"):
                    if not _finite_number(block.get(key)):
                        n_errors.append(f"{code}.{version}.{key} not finite")
                        break
                if not _finite_number(block.get("c_range")) or float(block["c_range"]) <= 0:
                    n_errors.append(f"{code}.{version}: c_range <= 0")
                    continue
                exp_range = float(block["c_max"]) - float(block["c_min"])
                if not _close(block.get("c_range"), exp_range, 1e-9):
                    n_errors.append(f"{code}.{version}: c_range != max-min")
                r = float(block["c_range"])
                if not _close(block.get("preference_gain_normalized"), float(block["preference_gain_raw"]) / r, 1e-9):
                    n_errors.append(f"{code}.{version}: preference_gain_normalized mismatch")
                if not _close(block.get("chosen_eu_quantile"), (float(block["chosen_eu_raw"]) - float(block["c_min"])) / r, 1e-9):
                    n_errors.append(f"{code}.{version}: chosen_eu_quantile mismatch")
                if version == "v2":
                    ext = ctx["extracted"].get(code)
                    data = ext.get("data") if isinstance(ext, dict) and isinstance(ext.get("data"), dict) else {}
                    C = _to_floats(data.get("C_vector"))
                    if isinstance(C, list) and len(C) >= 2:
                        if not (
                            _close(block.get("c_min"), min(C), 1e-9)
                            and _close(block.get("c_max"), max(C), 1e-9)
                            and _close(block.get("c_mean"), sum(C) / float(len(C)), 1e-9)
                        ):
                            n_errors.append(f"{code}.v2: C range/mean != extracted C")
                    ae = active_models.get(code)
                    if isinstance(ae, dict):
                        if not _close(block.get("preference_gain_raw"), ae.get("preference_gain"), 1e-9):
                            n_errors.append(f"{code}.v2: preference_gain_raw != active summary")
                        if not _close(block.get("chosen_eu_raw"), ae.get("mean_chosen_expected_utility"), 1e-9):
                            n_errors.append(f"{code}.v2: chosen_eu_raw != active summary")
                else:
                    fb = fallback.get(code)
                    if isinstance(fb, dict):
                        for key in ("c_min", "c_max", "c_range", "c_mean"):
                            if not _close(block.get(key), fb.get(key), 1e-9):
                                n_errors.append(f"{code}.v1: {key} != v1 fallback")
                                break
                    be = base_models.get(code)
                    if isinstance(be, dict):
                        if not _close(block.get("preference_gain_raw"), be.get("preference_gain"), 1e-9):
                            n_errors.append(f"{code}.v1: preference_gain_raw != baseline summary")
                        if not _close(block.get("chosen_eu_raw"), be.get("mean_chosen_expected_utility"), 1e-9):
                            n_errors.append(f"{code}.v1: chosen_eu_raw != baseline summary")
        # paired normalized stats
        paired = norm.get("paired") if isinstance(norm.get("paired"), dict) else {}
        for key in ("preference_gain_normalized", "chosen_eu_quantile", "preference_gain_raw", "chosen_eu_raw", "c_range"):
            block = paired.get(key)
            if not isinstance(block, dict):
                n_errors.append(f"paired.{key} missing")
                continue
            if block.get("n") != 46:
                n_errors.append(f"paired.{key}.n != 46")
            bvals = [float(nmodels.get(c, {}).get("v1", {}).get(key, 0.0)) for c in MODEL_CODES]
            rvals = [float(nmodels.get(c, {}).get("v2", {}).get(key, 0.0)) for c in MODEL_CODES]
            diffs = [r - b for r, b in zip(rvals, bvals, strict=True)]
            if not _close(block.get("baseline_mean"), sum(bvals) / 46.0, 1e-9):
                n_errors.append(f"paired.{key}.baseline_mean mismatch")
            if not _close(block.get("refined_mean"), sum(rvals) / 46.0, 1e-9):
                n_errors.append(f"paired.{key}.refined_mean mismatch")
            mean_diff = sum(diffs) / 46.0
            if not _close(block.get("mean_diff"), mean_diff, 1e-9):
                n_errors.append(f"paired.{key}.mean_diff mismatch")
            sd_diff = math.sqrt(sum((d - mean_diff) ** 2 for d in diffs) / 45.0)
            if not _close(block.get("sd_diff"), sd_diff, 1e-8):
                n_errors.append(f"paired.{key}.sd_diff mismatch")
            signs = (sum(1 for d in diffs if d > 1e-15), sum(1 for d in diffs if abs(d) <= 1e-15), sum(1 for d in diffs if d < -1e-15))
            if (block.get("n_up"), block.get("n_tie"), block.get("n_down")) != signs:
                n_errors.append(f"paired.{key}: sign counts mismatch")
            ci = block.get("bootstrap_ci_95")
            if not (isinstance(ci, list) and len(ci) == 2 and all(_finite_number(x) for x in ci)):
                n_errors.append(f"paired.{key}: bootstrap CI invalid")
            effect = mean_diff / sd_diff if sd_diff > 0 else None
            hedges = effect * (1 - 3 / (4 * (46 - 1) - 1)) if effect is not None else None
            if effect is not None and not _close(block.get("standardized_paired_effect"), effect, 1e-8):
                n_errors.append(f"paired.{key}: standardized_paired_effect mismatch")
            if hedges is not None and not _close(block.get("hedges_g"), hedges, 1e-8):
                n_errors.append(f"paired.{key}: hedges_g mismatch")
        # decomposition
        decomp = norm.get("decomposition") if isinstance(norm.get("decomposition"), dict) else {}
        if not decomp:
            n_errors.append("decomposition missing")
        else:
            r1 = [float(nmodels[c]["v1"]["c_range"]) for c in MODEL_CODES]
            r2 = [float(nmodels[c]["v2"]["c_range"]) for c in MODEL_CODES]
            pg1 = [float(nmodels[c]["v1"]["preference_gain_raw"]) for c in MODEL_CODES]
            pg2 = [float(nmodels[c]["v2"]["preference_gain_raw"]) for c in MODEL_CODES]
            pgn1 = [float(nmodels[c]["v1"]["preference_gain_normalized"]) for c in MODEL_CODES]
            pgn2 = [float(nmodels[c]["v2"]["preference_gain_normalized"]) for c in MODEL_CODES]
            mean1, mean2 = sum(pg1) / 46.0, sum(pg2) / 46.0
            drop = mean2 - mean1
            within = sum(a * (b - c) for a, b, c in zip(r1, pgn2, pgn1, strict=True)) / 46.0
            cscale = sum((b - a) * c for a, b, c in zip(r1, r2, pgn2, strict=True)) / 46.0
            cscale_alt = sum((b - a) * c for a, b, c in zip(r1, r2, pgn1, strict=True)) / 46.0
            within_alt = sum(b * (c - d) for b, c, d in zip(r2, pgn2, pgn1, strict=True)) / 46.0
            shapley = (cscale + cscale_alt) / 2.0
            checks = (
                ("raw_preference_gain_mean_v1", mean1),
                ("raw_preference_gain_mean_v2", mean2),
                ("raw_preference_gain_drop", drop),
                ("within_model_normalized_contribution_at_v1_scale", within),
                ("c_scale_contribution_at_v2_normalized_pg", cscale),
                ("alternative_c_scale_contribution_at_v1_normalized_pg", cscale_alt),
                ("alternative_within_model_normalized_contribution_at_v2_scale", within_alt),
                ("shapley_c_scale_contribution", shapley),
            )
            for key, want in checks:
                if not _close(decomp.get(key), want, 1e-8):
                    n_errors.append(f"decomposition.{key} mismatch")
            if drop != 0:
                if not _close(decomp.get("within_model_normalized_share"), within / drop, 1e-8):
                    n_errors.append("decomposition.within_model_normalized_share mismatch")
                if not _close(decomp.get("c_scale_share"), cscale / drop, 1e-8):
                    n_errors.append("decomposition.c_scale_share mismatch")
                if not _close(decomp.get("shapley_c_scale_share"), shapley / drop, 1e-8):
                    n_errors.append("decomposition.shapley_c_scale_share mismatch")
            if not _close(within + cscale, drop, 1e-8):
                n_errors.append("decomposition contributions do not sum to drop")
    a.check("normalized_metrics_summary 46 models, paired stats, decomposition consistent", not n_errors,
            _fmt_errors(n_errors))


def _audit_interop(a: Audit, ideas: list[dict[str, Any]], ctx: dict[str, Any]) -> None:
    a.section("Interoperability")
    interop = a.json("evidence/interop_results.json")
    errors: list[str] = []
    chain_errors: list[str] = []
    sensitivity_errors: list[str] = []
    all_codes = {str(x.get("code")) for x in ideas}
    if not isinstance(interop, dict):
        a.check("evidence/interop_results.json exists and is valid", False, "missing/invalid JSON")
        return
    if interop.get("schema_version") != "1.0":
        errors.append("schema_version != 1.0")
    chains = interop.get("chains") if isinstance(interop.get("chains"), list) else []
    if len(chains) != 11:
        errors.append(f"chains != 11 (found {len(chains)})")
    sections = [c for c in chains if isinstance(c, dict) and c.get("kind") == "section_loop"]
    spanning = [c for c in chains if isinstance(c, dict) and c.get("kind") == "spanning_loop"]
    if len(sections) != 6 or len(spanning) != 5:
        errors.append(f"chain kind counts {len(sections)} section / {len(spanning)} spanning != 6/5")
    cov = interop.get("coverage") if isinstance(interop.get("coverage"), dict) else {}
    covered = cov.get("models_covered") if isinstance(cov.get("models_covered"), list) else []
    if cov.get("models_expected") != 46 or cov.get("uncovered") != [] or cov.get("chains_covering_all") is not True:
        errors.append("coverage metadata invalid")
    if len(covered) != 46 or set(covered) != all_codes:
        errors.append(f"coverage models_covered mismatch ({len(covered)})")
    section_codes = {code for c in sections if isinstance(c, dict) for code in (c.get("sequence") or [])}
    if section_codes != all_codes:
        errors.append("section loops do not cover all 46 models")
    chain_codes = {code for c in chains if isinstance(c, dict) for code in (c.get("sequence") or [])}
    if chain_codes != all_codes:
        errors.append("chain sequences do not cover all 46 models")

    all_edge_rates: list[float] = []
    chain_by_id: dict[str, dict[str, Any]] = {}
    total_edges = 0
    for chain in chains:
        if not isinstance(chain, dict):
            chain_errors.append("chain is not an object")
            continue
        cid = str(chain.get("id", ""))
        chain_by_id[cid] = chain
        kind = chain.get("kind")
        if kind not in ("section_loop", "spanning_loop"):
            chain_errors.append(f"{cid}: invalid kind {kind!r}")
        seq = chain.get("sequence") if isinstance(chain.get("sequence"), list) else []
        if not seq or any(c not in all_codes for c in seq):
            chain_errors.append(f"{cid}: invalid sequence")
        edges = chain.get("edges") if isinstance(chain.get("edges"), list) else []
        total_edges += len(edges)
        if len(edges) != max(0, len(seq) - 1):
            chain_errors.append(f"{cid}: edge count != len(sequence)-1")
        expected_keys: list[str] = []
        for idx, e in enumerate(edges):
            if not isinstance(e, dict):
                chain_errors.append(f"{cid}: edge {idx} not object")
                continue
            if idx + 1 < len(seq) and (e.get("from") != seq[idx] or e.get("to") != seq[idx + 1]):
                chain_errors.append(f"{cid}: edge {idx} does not connect sequence")
            if e.get("from") not in all_codes or e.get("to") not in all_codes:
                chain_errors.append(f"{cid}: edge {idx} unknown model")
            if e.get("mapping") not in ALLOWED_PERMUTATIONS:
                chain_errors.append(f"{cid}: edge {idx} mapping invalid")
            if not isinstance(e.get("rationale"), str) or not e.get("rationale", "").strip():
                chain_errors.append(f"{cid}: edge {idx} rationale missing")
            expected_keys.append(f"{e.get('from')}->{e.get('to')}")
        steps = chain.get("steps")
        seeds = chain.get("seeds") if isinstance(chain.get("seeds"), list) else []
        if not isinstance(steps, int) or isinstance(steps, bool) or steps <= 0:
            chain_errors.append(f"{cid}: invalid steps")
            steps = 0
        if not seeds or len(seeds) != len(set(seeds)) or any(not isinstance(s, int) or isinstance(s, bool) for s in seeds):
            chain_errors.append(f"{cid}: invalid seeds")
        effects = chain.get("per_edge_effects") if isinstance(chain.get("per_edge_effects"), dict) else {}
        if list(effects) != expected_keys:
            chain_errors.append(f"{cid}: per_edge_effects keys do not match edges")
        traces = chain.get("traces") if isinstance(chain.get("traces"), dict) else {}
        if set(traces) != set(seq):
            chain_errors.append(f"{cid}: traces nodes mismatch sequence")
        rates: list[float] = []
        for key in expected_keys:
            eff = effects.get(key)
            if not isinstance(eff, dict):
                chain_errors.append(f"{cid}/{key}: missing effect")
                continue
            rate = eff.get("response_rate")
            if not _finite_number(rate) or not (0.0 <= float(rate) <= 1.0):
                chain_errors.append(f"{cid}/{key}: invalid response_rate")
                continue
            n_obs = eff.get("n_observations")
            expected_obs = len(seeds) * steps if steps else 0
            if n_obs != expected_obs:
                chain_errors.append(f"{cid}/{key}: n_observations {n_obs} != {expected_obs}")
            for ckey in ("coupled_action_counts", "baseline_action_counts"):
                counts = eff.get(ckey)
                if not (isinstance(counts, list) and 2 <= len(counts) <= 4 and all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in counts)):
                    chain_errors.append(f"{cid}/{key}: invalid {ckey}")
                elif sum(counts) != expected_obs:
                    chain_errors.append(f"{cid}/{key}: {ckey} sum != n_observations")
            # Recompute rate and action totals from committed traces.
            to = key.split("->", 1)[1]
            mismatches = 0
            n = 0
            n_actions_edge = max(
                len(eff.get("coupled_action_counts") or []),
                len(eff.get("baseline_action_counts") or []),
                2,
            )
            cc = [0] * n_actions_edge
            bc = [0] * n_actions_edge
            ok_trace = True
            trace_node = traces.get(to) if isinstance(traces, dict) else None
            if not isinstance(trace_node, dict):
                ok_trace = False
            else:
                for seed in seeds:
                    rec = trace_node.get(str(seed))
                    if not isinstance(rec, dict):
                        ok_trace = False
                        break
                    cobs, bobs = rec.get("coupled"), rec.get("baseline")
                    if not (isinstance(cobs, str) and isinstance(bobs, str) and len(cobs) == steps and len(bobs) == steps):
                        ok_trace = False
                        break
                    if any(ch not in "0123" for ch in cobs + bobs):
                        ok_trace = False
                        break
                    n += len(cobs)
                    mismatches += sum(1 for x, y in zip(cobs, bobs, strict=True) if x != y)
                    for ch in cobs:
                        cc[int(ch)] += 1
                    for ch in bobs:
                        bc[int(ch)] += 1
            if not ok_trace:
                chain_errors.append(f"{cid}/{key}: missing/invalid traces")
            else:
                exp_rate = mismatches / n if n else 0.0
                if not _close(rate, exp_rate, 1e-12):
                    chain_errors.append(f"{cid}/{key}: trace-derived rate {exp_rate} != {rate}")
                if eff.get("coupled_action_counts") != cc or eff.get("baseline_action_counts") != bc:
                    chain_errors.append(f"{cid}/{key}: trace-derived action counts mismatch")
            rates.append(float(rate))
        all_edge_rates.extend(rates)
        if rates:
            if not _close(chain.get("mean_response_rate"), sum(rates) / len(rates), 1e-12):
                chain_errors.append(f"{cid}: mean_response_rate != mean edge rates")
        else:
            chain_errors.append(f"{cid}: no edge rates")
    if total_edges != 63:
        errors.append(f"total edges != 63 (found {total_edges})")
    summary = interop.get("summary") if isinstance(interop.get("summary"), dict) else {}
    if summary.get("n_chains") != 11 or summary.get("section_loops") != 6 or summary.get("spanning_loops") != 5:
        errors.append("summary chain counts mismatch")
    if all_edge_rates:
        want_mean = sum(all_edge_rates) / len(all_edge_rates)
        if not _close(summary.get("mean_response_rate"), want_mean, 1e-12):
            errors.append("summary mean_response_rate != mean per-edge rates")
        if not _close(summary.get("min_edge_response_rate"), min(all_edge_rates), 1e-12):
            errors.append("summary min_edge_response_rate mismatch")
        if not _close(summary.get("max_edge_response_rate"), max(all_edge_rates), 1e-12):
            errors.append("summary max_edge_response_rate mismatch")
    # chains.yaml structure consistency
    chains_yaml = a.yaml("interop/chains.yaml")
    yaml_errors: list[str] = []
    if not isinstance(chains_yaml, dict) or not isinstance(chains_yaml.get("chains"), list):
        yaml_errors.append("interop/chains.yaml missing/invalid chains list")
    else:
        ychains = chains_yaml["chains"]
        if len(ychains) != 11:
            yaml_errors.append(f"chains.yaml has {len(ychains)} chains, expected 11")
        y_edges = sum(len(c.get("edges", [])) for c in ychains if isinstance(c, dict))
        if y_edges != 63:
            yaml_errors.append(f"chains.yaml has {y_edges} edges, expected 63")
        yids = {c.get("id") for c in ychains if isinstance(c, dict)}
        if yids != set(chain_by_id):
            yaml_errors.append("chains.yaml ids do not match interop_results")
        for c in ychains:
            if not isinstance(c, dict):
                continue
            res = chain_by_id.get(c.get("id"))
            if not isinstance(res, dict):
                continue
            if c.get("steps") != res.get("sequence") or c.get("kind") != res.get("kind"):
                yaml_errors.append(f"chains.yaml {c.get('id')}: sequence/kind mismatch")
            y_edges_list = [
                {"from": e.get("from"), "to": e.get("to"), "mapping": e.get("mapping")}
                for e in c.get("edges", [])
                if isinstance(e, dict)
            ]
            r_edges_list = [
                {"from": e.get("from"), "to": e.get("to"), "mapping": e.get("mapping")}
                for e in res.get("edges", [])
                if isinstance(e, dict)
            ]
            if y_edges_list != r_edges_list:
                yaml_errors.append(f"chains.yaml {c.get('id')}: edges mismatch")
    a.check("interop_results 11 chains (6 section/5 spanning), 63 edges, 46/46 coverage", not errors, _fmt_errors(errors))
    a.check("interop per-chain/per-edge rates/counts recompute from traces and summary", not chain_errors and not yaml_errors,
            _fmt_errors(chain_errors + yaml_errors))
    a.check("interop/chains.yaml exists and matches interop_results", not yaml_errors, _fmt_errors(yaml_errors))

    # ---- interop_sensitivity.json
    sens = a.json("evidence/interop_sensitivity.json")
    if not isinstance(sens, dict):
        a.check("interop_sensitivity.json all 5 conditions consistent and default matches committed", False, "missing/invalid JSON")
        return
    if sens.get("schema_version") != "1.0":
        sensitivity_errors.append("schema_version != 1.0")
    conditions = sens.get("conditions") if isinstance(sens.get("conditions"), dict) else {}
    if set(conditions) != set(REQUIRED_SENSITIVITY_CONDITIONS):
        sensitivity_errors.append(f"conditions keys unexpected: {sorted(conditions)}")
    condition_means: dict[str, list[float]] = {}
    condition_edges: dict[str, list[float]] = {}
    for cname in REQUIRED_SENSITIVITY_CONDITIONS:
        cond = conditions.get(cname)
        if not isinstance(cond, dict):
            sensitivity_errors.append(f"{cname}: missing condition")
            continue
        steps = cond.get("steps")
        seeds = cond.get("seeds") if isinstance(cond.get("seeds"), list) else []
        if not isinstance(steps, int) or isinstance(steps, bool) or steps <= 0:
            sensitivity_errors.append(f"{cname}: invalid steps")
            continue
        if not seeds or len(seeds) != len(set(seeds)):
            sensitivity_errors.append(f"{cname}: invalid seeds")
        chains_c = cond.get("chains") if isinstance(cond.get("chains"), dict) else {}
        if set(chains_c) != set(chain_by_id):
            sensitivity_errors.append(f"{cname}: chains keys mismatch")
        edge_rate_map: dict[str, float] = {}
        edge_key_map: dict[str, float] = {}
        all_chain_means: list[float] = []
        max_actions_cond = 3
        for chain_res in chains_c.values():
            if not isinstance(chain_res, dict):
                continue
            for eff in (chain_res.get("per_edge_effects") or {}).values():
                if isinstance(eff, dict):
                    max_actions_cond = max(
                        max_actions_cond,
                        len(eff.get("coupled_action_counts") or []),
                        len(eff.get("baseline_action_counts") or []),
                    )
        coupled_totals = [0] * max_actions_cond
        baseline_totals = [0] * max_actions_cond
        for cid, chain_res in chain_by_id.items():
            c = chains_c.get(cid)
            if not isinstance(c, dict):
                sensitivity_errors.append(f"{cname}/{cid}: missing chain")
                continue
            if c.get("kind") != chain_res.get("kind") or c.get("sequence") != chain_res.get("sequence"):
                sensitivity_errors.append(f"{cname}/{cid}: kind/sequence mismatch")
            effects = c.get("per_edge_effects") if isinstance(c.get("per_edge_effects"), dict) else {}
            seq = c.get("sequence") if isinstance(c.get("sequence"), list) else []
            expected_keys = [f"{seq[i]}->{seq[i+1]}" for i in range(len(seq) - 1)]
            if list(effects) != expected_keys:
                sensitivity_errors.append(f"{cname}/{cid}: per_edge_effects keys mismatch")
            rates: list[float] = []
            expected_obs = len(seeds) * int(steps)
            for key in expected_keys:
                eff = effects.get(key)
                if not isinstance(eff, dict):
                    sensitivity_errors.append(f"{cname}/{cid}/{key}: missing")
                    continue
                r = eff.get("response_rate")
                if not _finite_number(r) or not 0.0 <= float(r) <= 1.0:
                    sensitivity_errors.append(f"{cname}/{cid}/{key}: invalid rate")
                    continue
                if eff.get("n_observations") != expected_obs:
                    sensitivity_errors.append(f"{cname}/{cid}/{key}: n_observations mismatch")
                for count_key, totals in (("coupled_action_counts", coupled_totals), ("baseline_action_counts", baseline_totals)):
                    counts = eff.get(count_key)
                    if not (isinstance(counts, list) and 2 <= len(counts) <= 4 and all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in counts)):
                        sensitivity_errors.append(f"{cname}/{cid}/{key}: invalid {count_key}")
                    elif sum(counts) != expected_obs:
                        sensitivity_errors.append(f"{cname}/{cid}/{key}: {count_key} sum mismatch")
                    else:
                        for i, val in enumerate(counts):
                            totals[i] += val
                rates.append(float(r))
                edge_rate_map[f"{cid}:{key}"] = float(r)
                edge_key_map[f"{cid}:{key}"] = float(r)
            if rates and not _close(c.get("mean_response_rate"), sum(rates) / len(rates), 1e-12):
                sensitivity_errors.append(f"{cname}/{cid}: chain mean_response_rate mismatch")
            if rates:
                all_chain_means.append(sum(rates) / len(rates))
        condition_means[cname] = all_chain_means
        condition_edges[cname] = list(edge_rate_map.values())
        edge_rates = list(edge_rate_map.values())
        summ = cond.get("summary") if isinstance(cond.get("summary"), dict) else {}
        cov_codes = {code for c in chains_c.values() if isinstance(c, dict) for code in (c.get("sequence") or [])}
        if summ.get("n_chains") != 11 or summ.get("edges") != 63:
            sensitivity_errors.append(f"{cname}: summary chain/edge counts mismatch")
        if summ.get("coverage_models") != 46 or summ.get("models_expected") != 46 or summ.get("uncovered") != []:
            sensitivity_errors.append(f"{cname}: summary coverage mismatch")
        if cov_codes != all_codes:
            sensitivity_errors.append(f"{cname}: chains do not cover all 46 models")
        if edge_rates:
            degenerate = sum(1 for r in edge_rates if r <= 0.0 or r >= 1.0)
            checks = [
                ("mean_response_rate", sum(edge_rates) / len(edge_rates)),
                ("min_edge_response_rate", min(edge_rates)),
                ("max_edge_response_rate", max(edge_rates)),
                ("degenerate_edges", degenerate),
                ("strict_between_0_and_1_edges", 63 - degenerate),
                ("zero_response_edges", sum(1 for r in edge_rates if r == 0.0)),
                ("full_response_edges", sum(1 for r in edge_rates if r == 1.0)),
                ("mean_chain_mean_response_rate", sum(all_chain_means) / len(all_chain_means)),
            ]
            for key, want in checks:
                got = summ.get(key)
                ok = got == want if isinstance(want, int) else _close(got, want, 1e-12)
                if not ok:
                    sensitivity_errors.append(f"{cname}: summary.{key} mismatch")
            if summ.get("coupled_action_totals") != coupled_totals:
                sensitivity_errors.append(f"{cname}: coupled_action_totals mismatch")
            if summ.get("baseline_action_totals") != baseline_totals:
                sensitivity_errors.append(f"{cname}: baseline_action_totals mismatch")
        # default condition matches committed results
        if cname == "default":
            if cond.get("matches_committed_default") is not True:
                sensitivity_errors.append("default.matches_committed_default != true")
            for cid, chain_res in chain_by_id.items():
                c = chains_c.get(cid)
                if not isinstance(c, dict):
                    continue
                if not _close(c.get("mean_response_rate"), chain_res.get("mean_response_rate"), 1e-12):
                    sensitivity_errors.append(f"default/{cid}: mean rate != committed")
                eff_c = c.get("per_edge_effects") if isinstance(c.get("per_edge_effects"), dict) else {}
                eff_r = chain_res.get("per_edge_effects") if isinstance(chain_res.get("per_edge_effects"), dict) else {}
                if set(eff_c) != set(eff_r):
                    sensitivity_errors.append(f"default/{cid}: per-edge keys != committed")
                    continue
                for key in eff_r:
                    if not _close(eff_c[key].get("response_rate"), eff_r[key].get("response_rate"), 1e-12):
                        sensitivity_errors.append(f"default/{cid}/{key}: rate != committed")
                        break
    # comparison deltas
    comparison = sens.get("comparison") if isinstance(sens.get("comparison"), dict) else {}
    deltas = comparison.get("condition_deltas") if isinstance(comparison.get("condition_deltas"), dict) else {}
    if set(deltas) != set(REQUIRED_SENSITIVITY_CONDITIONS):
        sensitivity_errors.append("comparison.condition_deltas keys mismatch")
    default_edges_map: dict[str, float] = {}
    default_chain_means: dict[str, float] = {}
    # reconstruct ordered default edge maps and chain rates
    default_cond = conditions.get("default") if isinstance(conditions.get("default"), dict) else {}
    default_chains = default_cond.get("chains") if isinstance(default_cond.get("chains"), dict) else {}
    for cid, _chain_res in chain_by_id.items():
        dc = default_chains.get(cid) if isinstance(default_chains.get(cid), dict) else {}
        if isinstance(dc.get("mean_response_rate"), (int, float)):
            default_chain_means[cid] = float(dc["mean_response_rate"])
        deff = dc.get("per_edge_effects") if isinstance(dc.get("per_edge_effects"), dict) else {}
        for key, eff in deff.items():
            if isinstance(eff, dict) and _finite_number(eff.get("response_rate")):
                default_edges_map[f"{cid}:{key}"] = float(eff["response_rate"])
    default_mean = (conditions.get("default") or {}).get("summary", {}).get("mean_response_rate") if isinstance(conditions.get("default"), dict) else None
    if isinstance(default_mean, (int, float)):
        chain_ids = list(chain_by_id)
        default_vec = [default_chain_means.get(cid, 0.0) for cid in chain_ids]
        for cname in REQUIRED_SENSITIVITY_CONDITIONS:
            dlt = deltas.get(cname) if isinstance(deltas.get(cname), dict) else {}
            summ = (conditions.get(cname) or {}).get("summary", {}) if isinstance(conditions.get(cname), dict) else {}
            if condition_edges.get(cname):
                if not _close(dlt.get("mean_response_rate_delta"), float(summ.get("mean_response_rate", 0.0)) - float(default_mean), 1e-12):
                    sensitivity_errors.append(f"deltas.{cname}: mean_response_rate_delta mismatch")
                if not _close(dlt.get("min_edge_delta"), float(summ.get("min_edge_response_rate", 0.0)) - float((conditions.get("default") or {}).get("summary", {}).get("min_edge_response_rate", 0.0)), 1e-12):
                    sensitivity_errors.append(f"deltas.{cname}: min_edge_delta mismatch")
                if not _close(dlt.get("max_edge_delta"), float(summ.get("max_edge_response_rate", 0.0)) - float((conditions.get("default") or {}).get("summary", {}).get("max_edge_response_rate", 0.0)), 1e-12):
                    sensitivity_errors.append(f"deltas.{cname}: max_edge_delta mismatch")
                cond_chain_vals: list[float] = []
                cond_chains = (conditions.get(cname) or {}).get("chains", {})
                for cid in chain_ids:
                    cc = cond_chains.get(cid) if isinstance(cond_chains, dict) else None
                    val = cc.get("mean_response_rate") if isinstance(cc, dict) else 0.0
                    cond_chain_vals.append(float(val))
                rho = _spearman(default_vec, cond_chain_vals)
                if rho is not None and not _close(dlt.get("rank_correlation_vs_default"), rho, 1e-8):
                    sensitivity_errors.append(f"deltas.{cname}: rank_correlation_vs_default mismatch")
                # per-edge abs deltas
                c_chains = (conditions.get(cname) or {}).get("chains", {})
                edge_deltas: dict[str, float] = {}
                for cid, cc in c_chains.items() if isinstance(c_chains, dict) else []:
                    if not isinstance(cc, dict):
                        continue
                    for key, eff in (cc.get("per_edge_effects") or {}).items():
                        if isinstance(eff, dict) and _finite_number(eff.get("response_rate")):
                            full_key = f"{cid}:{key}"
                            if full_key in default_edges_map:
                                edge_deltas[full_key] = float(eff["response_rate"]) - default_edges_map[full_key]
                if edge_deltas:
                    if not _close(dlt.get("mean_abs_edge_rate_delta"), sum(abs(v) for v in edge_deltas.values()) / len(edge_deltas), 1e-8):
                        sensitivity_errors.append(f"deltas.{cname}: mean_abs_edge_rate_delta mismatch")
                    max_abs = max(abs(v) for v in edge_deltas.values())
                    if not _close(dlt.get("max_abs_edge_rate_delta"), max_abs, 1e-8):
                        sensitivity_errors.append(f"deltas.{cname}: max_abs_edge_rate_delta mismatch")
    # seed-block and horizon range summaries
    for block_key, block_vals in (
        ("seed_blocks", ["default", "shifted_seeds", "third_seed_block"]),
        ("horizon_effect", ["short_horizon", "default", "long_horizon"]),
    ):
        block = comparison.get(block_key) if isinstance(comparison.get(block_key), dict) else {}
        n_edges = block.get("n_edges")
        if n_edges != 63:
            sensitivity_errors.append(f"comparison.{block_key}.n_edges != 63")
        per_edge_range = block.get("per_edge_range") if isinstance(block.get("per_edge_range"), dict) else {}
        if len(per_edge_range) != 63:
            sensitivity_errors.append(f"comparison.{block_key}.per_edge_range has {len(per_edge_range)} entries")
        # check each range value against conditions
        value_key = "values_by_block" if block_key == "seed_blocks" else "values_by_condition"
        range_values: list[float] = []
        max_range_key = None
        max_range_val = -1.0
        for key, rng in per_edge_range.items():
            if not isinstance(rng, dict):
                continue
            vals_map = rng.get(value_key) if isinstance(rng.get(value_key), dict) else {}
            vals = []
            for cond_name in block_vals:
                cond = conditions.get(cond_name) if isinstance(conditions.get(cond_name), dict) else {}
                cid, _, edge_key = key.partition(":")
                chains_c = cond.get("chains") if isinstance(cond.get("chains"), dict) else {}
                ratio = (
                    chains_c.get(cid, {}).get("per_edge_effects", {}).get(edge_key, {}).get("response_rate")
                    if isinstance(chains_c.get(cid), dict)
                    else None
                )
                if _finite_number(ratio):
                    vals.append(float(ratio))
                    if not _close(vals_map.get(cond_name), ratio, 1e-12):
                        sensitivity_errors.append(f"{block_key}.per_edge_range.{key}: value mismatch for {cond_name}")
            if vals:
                rmin, rmax = min(vals), max(vals)
                if not _close(rng.get("min"), rmin, 1e-12) or not _close(rng.get("max"), rmax, 1e-12):
                    sensitivity_errors.append(f"{block_key}.per_edge_range.{key}: min/max mismatch")
                if not _close(rng.get("mean"), sum(vals) / len(vals), 1e-10):
                    sensitivity_errors.append(f"{block_key}.per_edge_range.{key}: mean mismatch")
                stats = _float_list_stats(vals)
                if not _close(rng.get("sd"), stats["std"], 1e-8):
                    sensitivity_errors.append(f"{block_key}.per_edge_range.{key}: sd mismatch")
                rv = rmax - rmin
                range_values.append(rv)
                if rv > max_range_val:
                    max_range_val = rv
                    max_range_key = key
        if range_values:
            if not _close(block.get("mean_edge_range"), sum(range_values) / len(range_values), 1e-10):
                sensitivity_errors.append(f"comparison.{block_key}.mean_edge_range mismatch")
            if not _close(block.get("max_edge_range"), max_range_val, 1e-10):
                sensitivity_errors.append(f"comparison.{block_key}.max_edge_range mismatch")
            if block.get("max_edge_range_key") != max_range_key:
                sensitivity_errors.append(f"comparison.{block_key}.max_edge_range_key mismatch")
    validation = sens.get("validation") if isinstance(sens.get("validation"), dict) else {}
    if validation.get("committed_default_matches") is not True:
        sensitivity_errors.append("validation.committed_default_matches != true")
    if validation.get("default_confirmation_ran") is not True:
        sensitivity_errors.append("validation.default_confirmation_ran != true")
    if validation.get("conditions_run") != list(REQUIRED_SENSITIVITY_CONDITIONS):
        sensitivity_errors.append("validation.conditions_run mismatch")
    for key in ("coverage_all_conditions", "chains_all_conditions", "edges_all_conditions"):
        if validation.get(key) is not True:
            sensitivity_errors.append(f"validation.{key} != true")
    a.check("interop_sensitivity default matches committed interop and all conditions/coverage consistent",
            not sensitivity_errors, _fmt_errors(sensitivity_errors))
    ctx["interop"] = interop


def _audit_figures_and_paper(
    a: Audit,
    ideas: list[dict[str, Any]],
    ctx: dict[str, Any],
    *,
    run_pdf_tools: bool = True,
) -> None:
    a.section("Figures, manuscript manifest, outputs, PDF, and formalisms")
    fig_errors: list[str] = []
    expected_png: list[str] = []
    expected_pdf: list[str] = []
    for name in SUMMARY_FIGURES:
        expected_png.append(f"manuscript/figures/{name}")
        expected_pdf.append(f"manuscript/figures/pdf/{Path(name).stem}.pdf")
    for idea in ideas:
        code = str(idea.get("code"))
        expected_png.append(f"manuscript/figures/models/{code}.png")
        expected_pdf.append(f"manuscript/figures/models_pdf/{code}.pdf")
    expected_ga_png = [GRAPHICAL_ABSTRACT_COVER_PNG] + [f"manuscript/figures/abstracts/{code}.png" for code in MODEL_CODES]
    expected_ga_pdf = [GRAPHICAL_ABSTRACT_COVER_PDF] + [f"manuscript/figures/abstracts/{code}.pdf" for code in MODEL_CODES]
    png_dims: dict[str, tuple[int, int]] = {}
    for rel in expected_png:
        info, err = _check_png(a.root / rel)
        if err:
            fig_errors.append(f"{rel}: {err}")
        if info:
            png_dims[rel] = info
            if info[0] != PNG_WIDTH:
                fig_errors.append(f"{rel}: width {info[0]} != expected {PNG_WIDTH} px")
            if info[1] <= 400 or info[1] > 4000:
                fig_errors.append(f"{rel}: implausible height {info[1]}")
    for rel in expected_pdf:
        err = _check_vector_pdf(a.root / rel)
        if err:
            fig_errors.append(f"{rel}: {err}")
    a.check("49 PNG figures exist with valid signature, non-trivial size, 1860px width", not fig_errors,
            _fmt_errors(fig_errors) or f"{len(expected_png)} PNGs; widths={sorted({v[0] for v in png_dims.values()})}")
    pdf_errors: list[str] = []
    for rel in expected_pdf:
        err = _check_vector_pdf(a.root / rel)
        if err:
            pdf_errors.append(f"{rel}: {err}")
    a.check("49 vector PDF figures exist with valid PDF signature and non-empty content", not pdf_errors,
            _fmt_errors(pdf_errors) or f"{len(expected_pdf)} vector PDFs")
    ga_png_errors: list[str] = []
    for rel in expected_ga_png:
        info, err = _check_png(a.root / rel)
        if err:
            ga_png_errors.append(f"{rel}: {err}")
        elif info:
            if info[0] != PNG_WIDTH or abs(info[1] - GRAPHICAL_ABSTRACT_PNG_HEIGHT) > 4:
                ga_png_errors.append(
                    f"{rel}: dimensions {info[0]}x{info[1]} != {PNG_WIDTH}x{GRAPHICAL_ABSTRACT_PNG_HEIGHT}"
                )
    a.check(
        "47 full-page graphical abstract PNG plates exist (1860x2556 px; cover + 46 ideas)",
        not ga_png_errors,
        _fmt_errors(ga_png_errors) or f"{len(expected_ga_png)} PNG plates",
    )
    ga_pdf_errors: list[str] = []
    for rel in expected_ga_pdf:
        err = _check_vector_pdf(a.root / rel)
        if err:
            ga_pdf_errors.append(f"{rel}: {err}")
    a.check(
        "47 vector PDF graphical abstract plates exist (cover + 46 ideas)",
        not ga_pdf_errors,
        _fmt_errors(ga_pdf_errors) or f"{len(expected_ga_pdf)} PDF plates",
    )

    # ---- manifest
    manifest_rel = "manuscript/generated/manifest.json"
    manifest = a.json(manifest_rel)
    m_errors: list[str] = []
    input_errors: list[str] = []
    output_errors: list[str] = []
    if not isinstance(manifest, dict):
        m_errors.append("manifest missing/invalid")
    else:
        if manifest.get("schema_version") != "2.1":
            m_errors.append("schema_version != 2.1")
        if manifest.get("paper") != "gnn-a16z-2027" or manifest.get("paper_version") != "6.0":
            m_errors.append("paper slug/version mismatch")
        if manifest.get("complete_inputs") is not True or manifest.get("partial") is not False:
            m_errors.append("complete_inputs/partial flags invalid")
        if manifest.get("n_models_included") != 46 or manifest.get("n_models_expected") != 46:
            m_errors.append("n_models counts mismatch")
        models_list = manifest.get("models") if isinstance(manifest.get("models"), list) else []
        if len(models_list) != 46:
            m_errors.append(f"manifest models list length {len(models_list)} != 46")
        else:
            for idx, (entry, idea) in enumerate(zip(models_list, ideas, strict=False), start=1):
                if not isinstance(entry, dict):
                    m_errors.append(f"models[{idx}] not object")
                    break
                code = str(idea.get("code"))
                name = str(idea.get("planned_model_name"))
                if (
                    entry.get("number") != idx
                    or entry.get("code") != code
                    or entry.get("model_name") != name
                    or entry.get("card_path") != f"generated/models/{code}.md"
                    or entry.get("figure") != f"figures/models/{code}.png"
                    or entry.get("figure_number") != idx + 3
                    or entry.get("subsection_heading") != f"## 3.{8 + idx} Model {idx} ({code}) — {name}"
                    or not entry.get("worked_table")
                    or not all(
                        entry.get(k) is True
                        for k in (
                            "evidence_available", "active_inference_available", "baseline_available",
                            "worked_available", "model_equations_available",
                        )
                    )
                ):
                    m_errors.append(f"manifest model entry {code} inconsistent")
                    break
        # formalisms registry
        registry = build_formalism_registry()
        if manifest.get("formalisms") != registry.numbering():
            m_errors.append("manifest formalisms != build_formalism_registry().numbering()")
        # tables
        tables = manifest.get("tables") if isinstance(manifest.get("tables"), list) else []
        if len(tables) != 60:
            m_errors.append(f"manifest tables count {len(tables)} != 60")
        numbered_tables = [t for t in tables if isinstance(t, dict) and t.get("numbered")]
        if [t.get("number") for t in numbered_tables] != list(range(1, 60)):
            m_errors.append("numbered tables not sequential 1..59")
        if not any(isinstance(t, dict) and t.get("label") == "tab:model-index" and t.get("numbered") is False for t in tables):
            m_errors.append("unnumbered Model Index table missing")
        # figures block
        figs = manifest.get("figures") if isinstance(manifest.get("figures"), dict) else {}
        if figs.get("summary") != [f"figures/{n}" for n in SUMMARY_FIGURES]:
            m_errors.append("manifest figures.summary mismatch")
        if figs.get("summary_pdf") != [f"figures/pdf/{Path(n).stem}.pdf" for n in SUMMARY_FIGURES]:
            m_errors.append("manifest figures.summary_pdf mismatch")
        model_fig_map = figs.get("models") if isinstance(figs.get("models"), dict) else {}
        model_pdf_map = figs.get("models_pdf") if isinstance(figs.get("models_pdf"), dict) else {}
        if set(model_fig_map) != set(MODEL_CODES) or any(model_fig_map[c] != f"figures/models/{c}.png" for c in MODEL_CODES):
            m_errors.append("manifest figures.models mismatch")
        if set(model_pdf_map) != set(MODEL_CODES) or any(model_pdf_map[c] != f"figures/models_pdf/{c}.pdf" for c in MODEL_CODES):
            m_errors.append("manifest figures.models_pdf mismatch")
        if figs.get("n_expected") != 49 or figs.get("n_available") != 49:
            m_errors.append("manifest figures n_expected/n_available != 49")
        ga_figs = figs.get("graphical_abstracts") if isinstance(figs.get("graphical_abstracts"), dict) else {}
        if (
            ga_figs.get("cover_png") != "figures/graphical_abstract_cover.png"
            or ga_figs.get("cover_pdf") != "figures/graphical_abstract_cover.pdf"
            or ga_figs.get("n_expected") != GRAPHICAL_ABSTRACT_COUNT
            or ga_figs.get("n_available") != GRAPHICAL_ABSTRACT_COUNT
            or ga_figs.get("files_expected") != 2 * GRAPHICAL_ABSTRACT_COUNT
        ):
            m_errors.append("manifest figures.graphical_abstracts metadata mismatch")
        ga_ideas = ga_figs.get("ideas") if isinstance(ga_figs.get("ideas"), dict) else {}
        ga_ideas_pdf = ga_figs.get("ideas_pdf") if isinstance(ga_figs.get("ideas_pdf"), dict) else {}
        if set(ga_ideas) != set(MODEL_CODES) or any(ga_ideas[c] != f"figures/abstracts/{c}.png" for c in MODEL_CODES):
            m_errors.append("manifest graphical_abstracts ideas PNG map mismatch")
        if set(ga_ideas_pdf) != set(MODEL_CODES) or any(ga_ideas_pdf[c] != f"figures/abstracts/{c}.pdf" for c in MODEL_CODES):
            m_errors.append("manifest graphical_abstracts ideas PDF map mismatch")
        # software versions / pdf metadata
        sw = manifest.get("software_versions") if isinstance(manifest.get("software_versions"), dict) else {}
        summary = ctx.get("summary") if isinstance(ctx.get("summary"), dict) else {}
        for key in ("generated_at", "gnn_version", "gnn_commit", "pymdp_version"):
            if isinstance(summary, dict) and sw.get(key) != summary.get(key):
                m_errors.append(f"software_versions.{key} != evidence/summary.json")
        for key in ("python", "pandoc", "pdf_engine", "pdf_engine_version"):
            if not isinstance(sw.get(key), str) or not sw.get(key):
                m_errors.append(f"software_versions.{key} missing")
        if manifest.get("pdf_engine") != sw.get("pdf_engine"):
            m_errors.append("manifest pdf_engine != software_versions.pdf_engine")
        if not isinstance(manifest.get("pdf_sha256"), str) or not HEX64_RE.match(manifest.get("pdf_sha256", "")):
            m_errors.append("manifest pdf_sha256 invalid")
        # expected inputs set
        expected_inputs = [
            "corpus/ideas.yaml", "corpus/manifest.json", "schema/section.schema.json",
            "interop/chains.yaml", "evidence/summary.json", "evidence/validation.json",
            "evidence/interop_results.json", "evidence/interop_sensitivity.json",
            "evidence/active_inference_summary.json", "evidence/baseline_v1_active_inference.json",
            "evidence/robustness_summary.json", "evidence/state_contingency_summary.json",
            "evidence/normalized_metrics_summary.json", "evidence/worked_examples_summary.json",
        ]
        expected_inputs += [f"manuscript/{name}" for name in NARRATIVE_FILES + SUPPORT_FILES]
        for idea in ideas:
            code = str(idea.get("code"))
            slug = str(idea.get("slug"))
            expected_inputs.extend(
                [
                    f"ideas/{code}_{slug}/section.yaml",
                    f"ideas/{code}_{slug}/model.gnn.md",
                    f"evidence/active_inference/{code}.json",
                    f"evidence/worked_examples/{code}.json",
                    f"evidence/models/{code}/extracted.json",
                    f"evidence/models/{code}/simulation.json",
                    f"evidence/models/{code}/summary.json",
                ]
            )
        expected_inputs += expected_png + expected_pdf + expected_ga_png + expected_ga_pdf
        expected_inputs = sorted(set(expected_inputs))
        recorded_inputs = manifest.get("input_sha256") if isinstance(manifest.get("input_sha256"), dict) else {}
        if set(recorded_inputs) != set(expected_inputs):
            missing = sorted(set(expected_inputs) - set(recorded_inputs))
            extra = sorted(set(recorded_inputs) - set(expected_inputs))
            input_errors.append(f"input_sha256 coverage mismatch: missing {len(missing)} (e.g. {missing[:1]}), extra {len(extra)} (e.g. {extra[:1]})")
        for rel, digest in recorded_inputs.items():
            if str(rel).startswith("/") or not HEX64_RE.match(str(digest)):
                input_errors.append(f"{rel}: absolute path or malformed digest")
                continue
            path = a.root / rel
            if not path.exists():
                input_errors.append(f"{rel}: listed input missing")
            elif _sha256(path) != digest:
                input_errors.append(f"{rel}: stale/tampered input hash")
        # expected outputs
        expected_outputs = [
            "gnn-a16z-2027.md", "gnn-a16z-2027.tex", "gnn-a16z-2027.html",
        ] + [f"generated/models/{c}.md" for c in MODEL_CODES]
        recorded_outputs = manifest.get("output_sha256") if isinstance(manifest.get("output_sha256"), dict) else {}
        if set(recorded_outputs) != set(expected_outputs):
            missing = sorted(set(expected_outputs) - set(recorded_outputs))
            extra = sorted(set(recorded_outputs) - set(expected_outputs))
            output_errors.append(f"output_sha256 coverage mismatch: missing {missing[:2]}, extra {extra[:2]}")
        for rel, digest in recorded_outputs.items():
            path = a.root / "manuscript" / rel
            if not path.exists():
                output_errors.append(f"{rel}: listed output missing")
            elif _sha256(path) != digest:
                output_errors.append(f"{rel}: stale/tampered output hash")
        pdf_path = a.root / "manuscript" / "gnn-a16z-2027.pdf"
        if manifest.get("pdf_sha256") and pdf_path.exists() and _sha256(pdf_path) != manifest.get("pdf_sha256"):
            output_errors.append("gnn-a16z-2027.pdf: stale/tampered PDF hash vs manifest")
    a.check("manuscript manifest schema/formalisms/figures/tables/software metadata valid", not m_errors,
            _fmt_errors(m_errors))
    total_figure_files = len(expected_png) + len(expected_pdf) + len(expected_ga_png) + len(expected_ga_pdf)
    a.check(
        f"manifest input_sha256 covers all {len(expected_inputs)} inputs and matches current files "
        f"(incl. {total_figure_files} figure files)",
        not input_errors,
        _fmt_errors(input_errors) or f"{total_figure_files} figure files hashed",
    )
    a.check("manifest output_sha256 covers md/tex/html + 46 cards and matches disk incl. PDF", not output_errors,
            _fmt_errors(output_errors))

    # ---- Markdown / HTML / TeX outputs and formalisms
    md = a.read_text("manuscript/gnn-a16z-2027.md") or ""
    tex = a.read_text("manuscript/gnn-a16z-2027.tex") or ""
    html = a.read_text("manuscript/gnn-a16z-2027.html") or ""
    md_errors: list[str] = []
    html_errors: list[str] = []
    tex_errors: list[str] = []
    if not md:
        md_errors.append("missing/empty Markdown output")
    if not html:
        html_errors.append("missing/empty HTML output")
    if not tex:
        tex_errors.append("missing/empty TeX output")
    for label, text, errs in (("md", md, md_errors), ("tex", tex, tex_errors), ("html", html, html_errors)):
        if not text:
            continue
        if re.search(r"\{\{[^}]*\}\}|\[\[|<!--GNN|\bTODO\b|\bTBD\b|\bFIXME\b|\?\?", text):
            errs.append(f"unresolved placeholder/TODO marker remains in {label}")
    if md:
        heading_missing = []
        for idea in ideas:
            number = int(idea.get("number"))
            code = str(idea.get("code"))
            name = str(idea.get("planned_model_name"))
            heading = f"## 3.{8 + number} Model {number} ({code}) — {name}"
            if md.count(heading) != 1:
                heading_missing.append(code)
        if heading_missing:
            md_errors.append(f"model headings missing/duplicated: {heading_missing[:5]}")
        missing_figs = [c for c in MODEL_CODES if f"](figures/models/{c}.png)" not in md]
        if missing_figs:
            md_errors.append(f"missing model figure refs: {missing_figs[:5]}")
        missing_sum = [n for n in SUMMARY_FIGURES if f"](figures/{n})" not in md]
        if missing_sum:
            md_errors.append(f"missing summary figure refs: {missing_sum}")
        if md.count("# Graphical Abstracts") != 1:
            md_errors.append(f"expected one '# Graphical Abstracts' heading, found {md.count('# Graphical Abstracts')}")
        if "](figures/graphical_abstract_cover.png)" not in md:
            md_errors.append("Markdown missing cover graphical abstract reference")
        missing_ga = [
            c for c in MODEL_CODES if f"](figures/abstracts/{c}.png)" not in md
        ]
        if missing_ga:
            md_errors.append(f"missing idea graphical abstract refs: {missing_ga[:5]}")
        if len(re.findall(r"\]\(figures/abstracts/M\d\d\.png\)", md)) != 46:
            md_errors.append("Markdown graphical abstract image count != 46")
        blocks, table_errs = _check_gfm_tables(md)
        if table_errs:
            md_errors.append(f"GFM table errors: {table_errs[:3]}")
        manifest_tables = manifest.get("tables") if isinstance(manifest, dict) and isinstance(manifest.get("tables"), list) else []
        if len(manifest_tables) and blocks != len(manifest_tables):
            md_errors.append(f"GFM pipe table blocks {blocks} != manifest tables {len(manifest_tables)}")
        for t in manifest_tables:
            if isinstance(t, dict) and t.get("numbered"):
                if not re.search(rf"\*\*Table {t.get('number')}\.\s", md):
                    md_errors.append(f"missing Table {t.get('number')} caption")
                    break
        # formalisms registry in Markdown
        registry = build_formalism_registry()
        for entry in registry.entries:
            if entry.kind in ("definition", "gate", "protocol"):
                if md.count(f"### {entry.tag}:") != 1:
                    md_errors.append(f"missing/duplicated heading {entry.tag}")
            if entry.kind == "table":
                if len(re.findall(rf"\*\*Table {entry.number}\.\s", md)) < 1:
                    md_errors.append("missing Table 1 symbol table caption")
            for eq in entry.equations:
                if md.count(f"\\text{{({eq.number})}}") < 1:
                    md_errors.append(f"missing equation ({eq.number})")
        expected_formalism_headings = sum(
            1 for entry in registry.entries if entry.kind in ("definition", "gate", "protocol")
        )
        md_entry_headings = re.findall(r"^### (?:Definition|Gate|Protocol) \d+:", md, flags=re.M)
        if len(md_entry_headings) != expected_formalism_headings:
            md_errors.append(
                f"expected {expected_formalism_headings} reader-facing formalism headings, "
                f"found {len(md_entry_headings)}"
            )
        if md.count("**Worked two-step example.**") != 46:
            md_errors.append("worked example prose count != 46")
        if len(re.findall(r"Worked t=0 policy calculation and t=1 belief update for Model", md)) != 46:
            md_errors.append("worked example table count != 46")
        if len(re.findall(r"#### Instantiated one-step EFE equations for M\d{2}", md)) != 46:
            md_errors.append("instantiated model equation blocks != 46")
        for code in MODEL_CODES:
            for i in range(1, 6):
                if f"**{code}.{i}" not in md or f'id="eq-{code}.{i}"' not in md:
                    md_errors.append(f"missing model equation {code}.{i}")
                    break
            else:
                continue
            break
    if html:
        if len(html.encode("utf-8")) > 2_000_000:
            html_errors.append(f"HTML too heavy ({len(html.encode('utf-8'))} bytes > 2 MB)")
        if "data:image" in html or re.search(r"base64,[A-Za-z0-9+/=]{20,}", html):
            html_errors.append("HTML embeds base64 images instead of relative figures")
        expected_html_imgs = 49 + GRAPHICAL_ABSTRACT_COUNT
        srcs = re.findall(r'<img[^>]+src="([^"]+)"', html)
        if len(srcs) != expected_html_imgs or len(set(srcs)) != expected_html_imgs:
            html_errors.append(
                f"HTML imgs {len(srcs)} (unique {len(set(srcs))}) != {expected_html_imgs} "
                "(49 main figures + 47 graphical abstract plates)"
            )
        for src in srcs:
            if not (a.root / "manuscript" / src).exists():
                html_errors.append(f"HTML image path unresolved: {src}")
                break
        for code in MODEL_CODES:
            if f'src="figures/models/{code}.png"' not in html:
                html_errors.append(f"HTML missing model figure {code}")
                break
        for name in SUMMARY_FIGURES:
            if f'src="figures/{name}"' not in html:
                html_errors.append(f"HTML missing summary figure {name}")
        if 'src="figures/graphical_abstract_cover.png"' not in html:
            html_errors.append("HTML missing cover graphical abstract image")
        missing_html_ga = [c for c in MODEL_CODES if f'src="figures/abstracts/{c}.png"' not in html]
        if missing_html_ga:
            html_errors.append(f"HTML missing idea graphical abstract images: {missing_html_ga[:5]}")
        if html.count('class="graphical-abstract') < GRAPHICAL_ABSTRACT_COUNT:
            html_errors.append("HTML is missing graphical-abstract figure wrappers")
        if ".graphical-abstract" not in html:
            html_errors.append("HTML stylesheet missing graphical-abstract rules")
        if "Graphical Abstracts" not in _norm_ws(re.sub(r"<[^>]+>", " ", html)):
            html_errors.append("HTML missing Graphical Abstracts text/section")
        plain_html = _norm_ws(
            html.replace("&amp;", "&")
            .replace("&mdash;", "—")
            .replace("&nbsp;", " ")
            .replace("&#39;", "'")
        )
        plain_html = _norm_ws(re.sub(r"<[^>]+>", " ", plain_html))
        missing_html_models = [
            c for c in MODEL_CODES
            if f"Model {int(c[1:])} ({c})" not in plain_html
        ]
        if missing_html_models:
            html_errors.append(f"HTML missing model headings: {missing_html_models[:5]}")
        registry = build_formalism_registry()
        for entry in registry.entries:
            if entry.kind in ("definition", "gate", "protocol"):
                if f'id="{entry.label.replace(":", "-")}"' not in html:
                    html_errors.append(f"HTML missing anchor for {entry.tag}")
                if entry.tag not in plain_html:
                    html_errors.append(f"HTML missing label {entry.tag}")
            for eq in entry.equations:
                if f'id="{eq.label.replace(":", "-")}"' not in html:
                    html_errors.append(f"HTML missing equation anchor {eq.number}")
                    break
                if f"({eq.number})" not in plain_html and f"\\text{{({eq.number})}}" not in html:
                    html_errors.append(f"HTML missing equation number ({eq.number})")
                    break
        for code in MODEL_CODES:
            for i in range(1, 6):
                if f'id="eq-{code}.{i}"' not in html or f"{code}.{i}" not in plain_html:
                    html_errors.append(f"HTML missing model equation anchor/label {code}.{i}")
                    break
            else:
                continue
            break
        if len(re.findall(r"Worked t=0 policy calculation and t=1 belief update for Model", html)) != 46:
            html_errors.append("HTML worked example table count != 46")
        css_errors = _check_html_css_links(html)
        if css_errors:
            html_errors.extend(css_errors)
    if tex:
        tex_errors.extend(_check_tex_links(tex))
        if len(re.findall(r"\\label\{eq:M\d{2}\.\d\}", tex)) != 230:
            tex_errors.append("TeX model equation labels != 230")
        for idea in ideas:
            code = str(idea.get("code"))
            if f"figures/models_pdf/{code}.pdf" not in tex:
                tex_errors.append(f"TeX missing model figure PDF {code}")
                break
        for name in SUMMARY_FIGURES:
            if f"figures/pdf/{Path(name).stem}.pdf" not in tex:
                tex_errors.append(f"TeX missing summary figure PDF {name}")
                break
        if "figures/graphical_abstract_cover.pdf" not in tex:
            tex_errors.append("TeX missing cover graphical abstract PDF page")
        if "\\pdfbookmark[1]{Cover graphical abstract}{ga-cover}" not in tex:
            tex_errors.append("TeX missing cover graphical abstract bookmark")
        if "\\pdfbookmark[1]{Idea Graphical Abstracts}{ga-section}" not in tex:
            tex_errors.append("TeX missing idea graphical abstracts bookmark")
        for code in MODEL_CODES:
            if f"figures/abstracts/{code}.pdf" not in tex:
                tex_errors.append(f"TeX missing graphical abstract PDF page {code}")
                break
            if f"{{ga-{code}}}" not in tex:
                tex_errors.append(f"TeX missing graphical abstract bookmark {code}")
                break
        if len(re.findall(r"\\includegraphics", tex)) != 49 + GRAPHICAL_ABSTRACT_COUNT:
            tex_errors.append(
                f"TeX includegraphics count {len(re.findall(r'\\\\includegraphics', tex))} != 96"
            )
        registry = build_formalism_registry()
        for entry in registry.entries:
            if entry.kind in ("definition", "gate", "protocol"):
                if f"\\label{{{entry.label}}}" not in tex:
                    tex_errors.append(f"TeX missing formalism label {entry.label}")
                    break
            for eq in entry.equations:
                if f"\\tag{{{eq.number}}}" not in tex or f"\\label{{{eq.label}}}" not in tex:
                    tex_errors.append(f"TeX missing equation tag/label {eq.number}")
                    break
    a.check("manuscript Markdown headings/figures/GFM tables/formalisms/equations valid", not md_errors,
            _fmt_errors(md_errors))
    a.check("manuscript HTML lightweight relative figures, red CSS links, headings/formalisms valid", not html_errors,
            _fmt_errors(html_errors))
    a.check("manuscript TeX red hyperlinks (no hidelinks), 0.95in geometry, equations/figures valid", not tex_errors,
            _fmt_errors(tex_errors))

    # ---- PDF tool checks
    if not run_pdf_tools:
        return
    pdf_path = a.root / "manuscript" / "gnn-a16z-2027.pdf"
    tools_missing = [tool for tool in PDF_TOOLS if shutil.which(tool) is None]
    a.check(
        "required Poppler PDF tools available (pdfinfo, pdftotext, pdfimages, pdftohtml)",
        not tools_missing,
        "missing: " + ", ".join(tools_missing) if tools_missing else "all present",
    )
    if tools_missing or not pdf_path.exists():
        a.check("PDF exists and required tool inspections ran", False, "missing tools or PDF")
        return
    pdf_errors: list[str] = []
    page_count: int | None = None
    pdf_info = subprocess.run(["pdfinfo", str(pdf_path)], capture_output=True, text=True, timeout=60)
    if pdf_info.returncode != 0:
        pdf_errors.append("pdfinfo failed")
    else:
        m_pages = re.search(r"^Pages:\s+(\d+)\s*$", pdf_info.stdout, flags=re.M)
        if m_pages:
            page_count = int(m_pages.group(1))
        else:
            pdf_errors.append("pdfinfo did not report Pages")
        m_size = re.search(r"^Page size:\s+([0-9.]+)\s+x\s+([0-9.]+)\s+pts", pdf_info.stdout, flags=re.M)
        if not m_size or abs(float(m_size.group(1)) - 612.0) > 1.0 or abs(float(m_size.group(2)) - 792.0) > 1.0:
            pdf_errors.append("page size not US Letter 612x792 pt")
    if page_count is not None and not (80 <= page_count <= 500):
        pdf_errors.append(f"page count {page_count} outside reasonable range 80..500")
    if not pdf_path.exists() or pdf_path.stat().st_size <= 500_000:
        pdf_errors.append("PDF missing or too small")
    a.check("PDF exists, valid page count/size (pdfinfo, no regex fallback)", not pdf_errors,
            _fmt_errors(pdf_errors) or f"{page_count} pages, {pdf_path.stat().st_size} bytes")

    # pdftotext full text content
    text_proc = subprocess.run(["pdftotext", str(pdf_path), "-"], capture_output=True, text=True, timeout=180)
    text_errors: list[str] = []
    norm_text = ""
    if text_proc.returncode != 0:
        text_errors.append("pdftotext failed")
    else:
        norm_text = _norm_ws(text_proc.stdout)
        pages_text = text_proc.stdout.split("\f")
        if len(pages_text) < GRAPHICAL_ABSTRACT_COUNT + 2:
            text_errors.append(
                f"PDF has only {len(pages_text)} text-extractable pages; expected cover + 46 idea plates + contents"
            )
        else:
            cover_norm = _norm_ws(pages_text[0])
            if "GRAPHICAL ABSTRACT" not in cover_norm or "COVER" not in cover_norm:
                text_errors.append("PDF page 1 is not the cover graphical abstract")
            ga_pages: list[int] = []
            for idx, code in enumerate(MODEL_CODES):
                page_index = idx + 1
                page_norm = _norm_ws(pages_text[page_index])
                if "IDEA GRAPHICAL ABSTRACT" not in page_norm or f"({code})" not in page_norm:
                    text_errors.append(
                        f"PDF page {page_index + 1} is not the graphical abstract for {code}"
                    )
                    break
            for page_index, page in enumerate(pages_text):
                if "IDEA GRAPHICAL ABSTRACT" in _norm_ws(page):
                    ga_pages.append(page_index + 1)
            if ga_pages != list(range(2, 2 + len(MODEL_CODES))):
                text_errors.append(
                    f"idea graphical abstract plates are not exactly on PDF pages 2-{1 + len(MODEL_CODES)} "
                    f"(found on {ga_pages[:3]}...{ga_pages[-2:] if ga_pages else []})"
                )
            contents_norm = _norm_ws(pages_text[1 + len(MODEL_CODES)])
            if "Contents" not in contents_norm:
                text_errors.append(
                    f"PDF page {2 + len(MODEL_CODES)} (after the 46 idea plates) is not the Contents page"
                )
        if not norm_text:
            text_errors.append("pdftotext returned empty text")
        if re.search(r"\{\{[^}]*\}\}|\[\[|\bTODO\b|\bTBD\b|\bFIXME\b", norm_text):
            text_errors.append("unresolved TODO/placeholder/[[ marker in PDF text")
        for idea in ideas:
            number = int(idea.get("number"))
            code = str(idea.get("code"))
            name = str(idea.get("planned_model_name"))
            if f"Model {number} ({code})" not in norm_text:
                text_errors.append(f"PDF missing model heading {code}")
                break
            if name not in norm_text:
                text_errors.append(f"PDF missing model name for {code}")
                break
        if len(re.findall(r"Worked t=0 policy calculation and t=1 belief update for Model", norm_text)) != 46:
            text_errors.append("PDF worked-example table count != 46")
        registry = build_formalism_registry()
        for entry in registry.entries:
            if entry.kind in ("definition", "gate", "protocol") and entry.tag not in norm_text:
                text_errors.append(f"PDF missing formal object label {entry.tag}")
                break
        for number in range(1, 4):
            if f"Figure {number}:" not in norm_text:
                text_errors.append(f"PDF missing summary Figure {number} caption")
                break
        for number in range(4, 50):
            if f"Figure {number}:" not in norm_text and f"Figure {number} shows" not in norm_text:
                text_errors.append(f"PDF missing Figure {number} caption/reference")
                break
        if "Gate 1" not in norm_text or "Protocol 1" not in norm_text or "Protocol 2" not in norm_text:
            text_errors.append("PDF missing Gate/Protocol formal labels")
    a.check("PDF text contains all 46 model headings/names/codes, figures, formalisms, no placeholders",
            not text_errors, _fmt_errors(text_errors))

    # pdfimages real-image count (ignore smask/mask rows, count unique image objects)
    img_errors: list[str] = []
    image_rows = 0
    unique_objects: set[str] = set()
    image_pages: set[str] = set()
    img_proc = subprocess.run(["pdfimages", "-list", str(pdf_path)], capture_output=True, text=True, timeout=120)
    if img_proc.returncode != 0:
        img_errors.append("pdfimages -list failed")
    else:
        for line in img_proc.stdout.splitlines():
            parts = line.split()
            if len(parts) < 12 or not parts[0].isdigit():
                continue
            if parts[2] in ("smask", "mask") or "smask" in line.lower():
                continue
            if parts[2] not in ("image", "stencil"):
                continue
            image_rows += 1
            image_pages.add(parts[0])
            unique_objects.add(parts[10] if len(parts) > 10 else f"{parts[0]}:{parts[1]}")
            try:
                if int(parts[3]) <= 0 or int(parts[4]) <= 0:
                    img_errors.append("pdfimages reported non-positive dimensions")
                    break
            except ValueError:
                pass
    if image_rows < 49 or len(unique_objects) < 49:
        img_errors.append(f"only {image_rows} raster image rows / {len(unique_objects)} unique images (<49)")
    if len(image_pages) < 46:
        img_errors.append(f"raster images appear on only {len(image_pages)} pages (<46)")
    a.check("PDF embeds >=49 real raster image objects (excluding smask) on >=46 pages", not img_errors,
            _fmt_errors(img_errors) or f"{image_rows} image rows, {len(unique_objects)} unique on {len(image_pages)} pages (49 figure PDFs embedded; model figures include vector+raster panels)")

    # layout via pdftotext -bbox
    bbox_proc = subprocess.run(["pdftotext", "-bbox", str(pdf_path), "-"], capture_output=True, text=True, timeout=180)
    layout_errors: list[str] = []
    layout_detail = ""
    if bbox_proc.returncode != 0:
        layout_errors.append("pdftotext -bbox failed")
    else:
        pages = _parse_pdf_bbox(bbox_proc.stdout)
        layout_errors, layout_detail = _check_pdf_layout(pages)
        if page_count is not None and len(pages) != page_count:
            layout_errors.append(f"bbox page count {len(pages)} != pdfinfo pages {page_count}")
    a.check("PDF side margins ~0.95in and no gross overflow (pdftotext -bbox)", not layout_errors,
            _fmt_errors(layout_errors) + ("; " + layout_detail if layout_detail else ""))

    # PDF link colors via pdftohtml XML (locate the Contents page dynamically:
    # graphical abstract plates precede the TOC).
    link_errors: list[str] = []
    link_detail = ""
    toc_page = 1
    if text_proc.returncode == 0:
        for page_index, page_text in enumerate(text_proc.stdout.split("\f")):
            page_norm = _norm_ws(page_text)
            if "Contents" in page_norm[:120] or ("Contents" in page_norm and "Abstract" in page_norm):
                toc_page = page_index + 1
                break
    try:
        xml_proc = subprocess.run(
            ["pdftohtml", "-f", str(toc_page), "-l", str(toc_page + 2), "-xml", "-stdout", str(pdf_path)],
            capture_output=True, text=True, timeout=120,
        )
    except Exception as exc:  # noqa: BLE001
        xml_proc = None
        link_errors.append(f"pdftohtml failed to run: {exc}")
    if xml_proc is not None:
        if xml_proc.returncode != 0:
            link_errors.append("pdftohtml XML failed")
        else:
            link_errors, link_detail = _check_pdf_links(xml_proc.stdout)
    a.check("PDF contents-page internal links rendered dark red (#B00020-ish)", not link_errors,
            _fmt_errors(link_errors) + ("; " + link_detail if link_detail else ""))

    # Whole-document link colour scan: every alphanumeric body link span
    # (internal citations, cross-references, TOC, Model Index, URLs) is red.
    all_link_errors: list[str] = []
    all_link_detail = ""
    try:
        full_xml_proc = subprocess.run(
            ["pdftohtml", "-xml", "-stdout", "-i", str(pdf_path)],
            capture_output=True, text=True, timeout=240,
        )
    except Exception as exc:  # noqa: BLE001
        full_xml_proc = None
        all_link_errors.append(f"whole-document pdftohtml failed to run: {exc}")
    if full_xml_proc is not None:
        if full_xml_proc.returncode != 0:
            all_link_errors.append("whole-document pdftohtml XML failed")
        else:
            all_link_errors, all_link_detail = _check_all_pdf_links(full_xml_proc.stdout)
    a.check("PDF body hyperlinks across all pages rendered dark red", not all_link_errors,
            _fmt_errors(all_link_errors) + ("; " + all_link_detail if all_link_detail else ""))


def _audit_publication(a: Audit) -> None:
    """Verify DOI/release metadata agrees across canonical publication sidecars."""
    errs: list[str] = []
    publication = a.json("manuscript/publication.json")
    citation = a.yaml("CITATION.cff")
    codemeta = a.json("codemeta.json")
    zenodo = a.json(".zenodo.json")
    manifest = a.json("manuscript/generated/manifest.json")
    readme = a.read_text("README.md") or ""
    if not isinstance(publication, dict):
        errs.append("manuscript/publication.json missing/invalid")
    else:
        concept = publication.get("concept_doi")
        version_doi = publication.get("version_doi")
        version = publication.get("version")
        release = publication.get("github_release")
        for key, value in (("concept_doi", concept), ("version_doi", version_doi)):
            if not isinstance(value, str) or not re.fullmatch(r"10\.5281/zenodo\.\d+", value):
                errs.append(f"publication.{key} is not a Zenodo DOI")
        if concept and version_doi and concept == version_doi:
            errs.append("concept DOI and version DOI must differ")
        if not isinstance(version, str) or not version:
            errs.append("publication.version missing")
        if isinstance(citation, dict):
            if citation.get("doi") != concept:
                errs.append("CITATION.cff doi != concept DOI")
            if str(citation.get("version")) != str(version):
                errs.append("CITATION.cff version != publication.version")
            identifiers = citation.get("identifiers") if isinstance(citation.get("identifiers"), list) else []
            values = {str(item.get("value")) for item in identifiers if isinstance(item, dict)}
            if version_doi not in values:
                errs.append("CITATION.cff identifiers missing version DOI")
        else:
            errs.append("CITATION.cff missing/invalid")
        if isinstance(codemeta, dict):
            if str(codemeta.get("version")) != str(version):
                errs.append("codemeta.json version != publication.version")
            cm_text = json.dumps(codemeta)
            if concept not in cm_text or version_doi not in cm_text:
                errs.append("codemeta.json missing concept or version DOI")
        else:
            errs.append("codemeta.json missing/invalid")
        if isinstance(zenodo, dict):
            if str(zenodo.get("version")) != str(version):
                errs.append(".zenodo.json version != publication.version")
            ztext = json.dumps(zenodo)
            if concept not in ztext or version_doi not in ztext:
                errs.append(".zenodo.json missing concept or version DOI")
        else:
            errs.append(".zenodo.json missing/invalid")
        if isinstance(manifest, dict):
            mpub = manifest.get("publication") if isinstance(manifest.get("publication"), dict) else {}
            if mpub.get("concept_doi") != concept or mpub.get("version_doi") != version_doi:
                errs.append("manifest publication DOIs mismatch publication.json")
            inputs = manifest.get("input_sha256") if isinstance(manifest.get("input_sha256"), dict) else {}
            if "manuscript/publication.json" not in inputs:
                errs.append("manifest input_sha256 missing manuscript/publication.json")
        else:
            errs.append("manifest missing/invalid")
        if concept not in readme or version_doi not in readme:
            errs.append("README missing concept or version DOI")
        if isinstance(release, str) and "releases/tag/" in release and release.rsplit("/", 1)[-1] not in readme:
            errs.append("README missing GitHub release tag")
    a.check(
        "publication/DOI metadata consistent across publication.json, CITATION.cff, codemeta.json, .zenodo.json, README, manifest",
        not errs,
        _fmt_errors(errs)
        or (
            f"release {publication.get('version')}; concept {publication.get('concept_doi')}; "
            f"version {publication.get('version_doi')}; 538 inputs"
            if isinstance(publication, dict) else ""
        ),
    )


def _audit_docs(a: Audit, ctx: dict[str, Any]) -> None:
    a.section("Repository completeness, docs, links, and hygiene")
    required = [
        "README.md", "AGENTS.md", "docs/README.md", "docs/architecture.md",
        "docs/model_authoring.md", "docs/claims_and_limits.md", "docs/verification.md",
        "docs/corpus_audit.md", "docs/interoperability.md", "docs/visualization.md",
        "docs/active_inference_metrics.md", "docs/v2_active_inference_refinement.md",
        "docs/formalisms.md", "docs/robustness_analysis.md", "docs/graphical_abstracts.md",
        "docs/state_contingency_analysis.md", "docs/interop_sensitivity.md",
        "docs/scholarship_notes.md", "docs/red_team_code.md", "docs/red_team_science.md",
        "docs/red_team_paper.md", "docs/red_team_models.md", "manuscript/README.md",
        "evidence/README.md", "interop/README.md", ".github/workflows/ci.yml",
        "schema/section.schema.json", "templates/model_factored.gnn.md",
        "scripts/score_active_inference.py", "scripts/analyze_active_inference.py",
        "scripts/build_visualizations.py", "scripts/build_paper.py",
        "scripts/build_graphical_abstracts.py",
        "scripts/build_repo.py", "scripts/build_worked_examples.py",
        "scripts/run_robustness.py", "scripts/analyze_state_contingency.py",
        "scripts/run_interop.py", "scripts/run_interop_sensitivity.py",
        "tests/test_corpus.py", "tests/test_interop.py", "tests/test_evidence.py",
        "tests/test_paper.py", "tests/test_catalog.py", "tests/test_active_inference.py",
        "tests/test_active_analysis.py", "tests/test_visualize.py", "tests/test_validate.py",
        "tests/test_hardening.py", "tests/test_formalisms.py", "tests/test_robustness.py",
        "tests/test_state_contingency.py", "tests/test_interop_sensitivity.py",
        "tests/test_audit_release.py", "tests/test_abstracts.py",
    ]
    missing = [rel for rel in required if not (a.root / rel).exists()]
    a.check("required docs/scripts/tests exist (incl. red-team and v3 docs)", not missing,
            ",".join(missing[:8]))
    a.check("docs/red_team_remediation.md optional", True,
            "present" if (a.root / "docs/red_team_remediation.md").exists() else "not present")

    # Relative Markdown links in docs/readmes
    md_files = [a.root / "README.md", a.root / "AGENTS.md"] + sorted((a.root / "docs").glob("*.md"))
    md_files += [a.root / "manuscript/README.md", a.root / "evidence/README.md", a.root / "interop/README.md"]
    broken_links: list[str] = []
    link_re = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
    for path in md_files:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        for match in link_re.finditer(text):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "#", "<")):
                continue
            target = target.split("#")[0].strip()
            if not target or "{" in target or "*" in target:
                continue
            if not ((path.parent / target).resolve().exists() or (a.root / target).exists()):
                broken_links.append(f"{path.relative_to(a.root)} -> {target}")
    a.check("no broken relative Markdown links in docs/readmes", not broken_links,
            _fmt_errors(broken_links))

    # Host scratch path hygiene in manifest + generated cards.
    hygiene_hits: list[str] = []
    scan_paths = [a.root / "manuscript" / "generated" / "manifest.json"]
    cards_dir = a.root / "manuscript" / "generated" / "models"
    if cards_dir.is_dir():
        scan_paths.extend(sorted(cards_dir.glob("M*.md")))
    for path in scan_paths:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        match = HOST_SCRATCH_RE.search(text)
        if match:
            hygiene_hits.append(f"{path.relative_to(a.root)}: {match.group(0)}")
    a.check("no host scratch paths in paper manifest/generated cards", not hygiene_hits,
            _fmt_errors(hygiene_hits))

    # Strict parsing summary for all loaded JSON/YAML.
    json_parse_errors = {k: v for k, v in a.json_errors.items()}
    yaml_parse_errors = {k: v for k, v in a.yaml_errors.items()}
    a.check("all loaded JSON inputs parse strictly (no NaN/Infinity/malformed/duplicate keys)",
            not json_parse_errors, _fmt_errors(json_parse_errors))
    a.check("all loaded YAML inputs parse strictly (no duplicate keys/non-finite)", not yaml_parse_errors,
            _fmt_errors(yaml_parse_errors))


def audit(root: Path = ROOT, *, run_pdf_tools: bool = True) -> Audit:
    """Run the full independent release audit against ``root`` and return Audit.

    ``run_pdf_tools=False`` is intended only for fast unit tests of
    non-PDF/tamper behavior; the CLI and release acceptance always run with
    PDF tool checks enabled.
    """
    a = Audit(root)
    ideas, _corpus_manifest = _audit_corpus(a)
    section_by_code, parsed_matrices, _model_texts, fresh_errors = _audit_ideas(a, ideas)
    ctx = _audit_standalone_evidence(a, ideas, section_by_code, parsed_matrices, fresh_errors)
    ctx = _audit_active_inference(a, ideas, ctx)
    _audit_worked_examples(a, ideas, ctx)
    _audit_robustness(a, ideas, ctx)
    _audit_state_contingency(a, ideas, ctx)
    _audit_interop(a, ideas, ctx)
    _audit_figures_and_paper(a, ideas, ctx, run_pdf_tools=run_pdf_tools)
    _audit_publication(a)
    _audit_docs(a, ctx)
    return a


run_audit = audit


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="repository root to audit")
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    args = parser.parse_args(argv)
    a = audit(args.root)
    if args.json:
        payload = {
            "ok": a.ok,
            "summary": a.summary_counts,
            "checks": [
                {"name": name, "ok": ok, "detail": detail}
                for name, ok, detail in a.results
                if not name.startswith("== ")
            ],
        }
        print(json.dumps(payload, indent=2))
    else:
        print(a.report())
    return 0 if a.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
