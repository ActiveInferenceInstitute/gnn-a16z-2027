"""Full-page cover and per-idea graphical abstracts (print-first, evidence-derived).

The graphical abstracts are *plates*, not numbered main figures: the cover plate
opens the PDF (page 1) and the 46 idea plates follow on pages 2-47, one full page
per idea.  Every number, label, matrix, and trajectory is read from the committed
model cards and evidence; nothing is hand-typed or fabricated.

Pure helpers (paths, checks, text wrapping) import without matplotlib.  Rendering
functions import matplotlib/NumPy lazily through :mod:`gnn_a16z_2027.visualize`.
"""

from __future__ import annotations

import re
import sys
import textwrap
from pathlib import Path
from typing import Any

from .paths import ROOT, load_json_strict, load_yaml
from .visualize import (
    ACTION_COLORS,
    BASE_RC,
    DEFAULT_DPI,
    OBS_COLORS,
    STATE_COLORS,
    _mpl,
    _panel_header,
    _plot_behavior_panel,
    _plot_belief_panel,
    _plot_dynamics_panel,
    _plot_likelihood_panel,
    _plot_parameters_panel,
    _save_pdf,
    _save_png,
    load_model_data,
)
from .visualize import SECTION_PALETTE as SECTION_COLORS

# ---------------------------------------------------------------------------
# Layout constants (inches / points)
# ---------------------------------------------------------------------------

PAGE_FIGSIZE = (6.2, 8.52)  # fits inside the 6.2 x ~8.7 in text block
COVER_FIGSIZE = PAGE_FIGSIZE
DEFAULT_FORMATS = ("png", "pdf")
VALID_FORMATS = ("png", "pdf")
EXPECTED_PLATES = 47  # 1 cover + 46 idea pages (per format = 94 files)
PRINT_WIDTH = 6.2
MIN_FONT_SIZE = 7.0

TITLE_FONT = 13.0
COVER_TITLE_FONT = 19.0
COVER_SUBTITLE_FONT = 10.5
LABEL_FONT = 7.6
SOURCE_FONT = 7.1
IDEA_FONT_MAX = 8.2
IDEA_FONT_MIN = 7.0
VOCAB_FONT = 7.0
READING_FONT = 7.0
KPI_VALUE_FONT = 11.5
KPI_CAPTION_FONT = 7.0

ABSTRACT_SUBDIR = "abstracts"
COVER_STEM = "graphical_abstract_cover"
COMMENT = (
    "Illustrative 3\u00d73\u00d73 GNN model \u2014 not an empirical forecast or validation."
)

INK = "#111111"
MUTED = "#444444"
ACCENT = "#1F4E79"
BOX_FILL = "#F3F7FB"
BOX_EDGE = "#C9D6E3"


# ---------------------------------------------------------------------------
# Pure helpers (no matplotlib / numpy)
# ---------------------------------------------------------------------------


def _resolve_root(root: Path | str | None) -> Path:
    return Path(root).resolve() if root is not None else ROOT


def _clean(text: Any) -> str:
    return re.sub(r"\s+", " ", str(text or "")).strip()


def _wrap(text: Any, width: int) -> list[str]:
    """Wrap text without ellipsis; never drops words."""
    cleaned = _clean(text)
    if not cleaned:
        return [""]
    lines = textwrap.wrap(
        cleaned,
        width=max(8, int(width)),
        break_long_words=False,
        break_on_hyphens=False,
    )
    return lines or [""]


def _wrap_lines_block(text: Any, width: int) -> str:
    return "\n".join(_wrap(text, width))


def _fmt_signed(value: float, digits: int = 2) -> str:
    text = f"{float(value):+.{digits}f}"
    if text.startswith("+"):
        return "+" + text[1:]
    if text.startswith("-"):
        return "\u2212" + text[1:]
    return text


def _fmt_plain(value: float, digits: int = 2) -> str:
    return f"{float(value):.{digits}f}"


def _sci(value: Any, digits: int = 1) -> str:
    try:
        return f"{float(value):.{digits}e}"
    except (TypeError, ValueError):
        return "n/a"


def parse_formats(formats: list[str] | tuple[str, ...] | str | None) -> tuple[str, ...]:
    if formats is None:
        return DEFAULT_FORMATS
    raw = [formats] if isinstance(formats, str) else list(formats)
    out: list[str] = []
    for item in raw:
        for piece in str(item).split(","):
            fmt = piece.strip().lower().lstrip(".")
            if not fmt:
                continue
            if fmt not in VALID_FORMATS:
                raise ValueError(f"unsupported abstract format {fmt!r}; expected png and/or pdf")
            if fmt not in out:
                out.append(fmt)
    if not out:
        raise ValueError("no output formats selected")
    return tuple(out)


def parse_codes(codes: list[str] | str | None, root: Path | str | None = None) -> list[str]:
    root_path = _resolve_root(root)
    corpus_path = root_path / "corpus" / "ideas.yaml"
    corpus = load_yaml(corpus_path)
    ideas = corpus.get("ideas") if isinstance(corpus, dict) else None
    if not isinstance(ideas, list) or not ideas:
        raise ValueError("corpus/ideas.yaml has no ideas list")
    all_codes = [str(idea["code"]) for idea in sorted(ideas, key=lambda x: int(x.get("number", 0)))]
    if codes is None:
        return all_codes
    raw = [codes] if isinstance(codes, str) else list(codes)
    requested: list[str] = []
    for item in raw:
        for piece in str(item).split(","):
            code = piece.strip().upper()
            if code and code not in requested:
                requested.append(code)
    if not requested:
        raise ValueError("no model codes selected")
    unknown = [code for code in requested if code not in all_codes]
    if unknown:
        raise ValueError(f"unknown model code(s): {', '.join(unknown)}")
    return requested


def cover_abstract_path(out_dir: Path | str, fmt: str = "png") -> Path:
    return Path(out_dir) / f"{COVER_STEM}.{fmt}"


def idea_abstract_path(out_dir: Path | str, code: str, fmt: str = "png") -> Path:
    return Path(out_dir) / ABSTRACT_SUBDIR / f"{code}.{fmt}"


def expected_abstract_paths(
    codes: list[str] | None = None,
    out_dir: Path | str = "manuscript/figures",
    *,
    formats: list[str] | tuple[str, ...] | str | None = None,
    skip_cover: bool = False,
    root: Path | str | None = None,
) -> list[Path]:
    fmt_tuple = parse_formats(formats)
    resolved = parse_codes(codes, root=root)
    paths: list[Path] = []
    if not skip_cover:
        for fmt in fmt_tuple:
            paths.append(cover_abstract_path(out_dir, fmt))
    for code in resolved:
        for fmt in fmt_tuple:
            paths.append(idea_abstract_path(out_dir, code, fmt))
    return paths


def _validate_png(path: Path, *, expected_width: int = round(PRINT_WIDTH * DEFAULT_DPI)) -> str | None:
    if not path.exists():
        return f"missing: {path}"
    data = path.read_bytes()
    if len(data) < 24:
        return f"truncated PNG: {path}"
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return f"invalid PNG signature: {path}"
    import struct

    width, height = struct.unpack(">II", data[16:24])
    if width != expected_width:
        return f"unexpected PNG width {width} (expected {expected_width}) in {path}"
    expected_height = round(PAGE_FIGSIZE[1] * DEFAULT_DPI)
    if abs(height - expected_height) > 2:
        return f"unexpected PNG height {height} (expected {expected_height}) in {path}"
    if path.stat().st_size < 20_000:
        return f"PNG suspiciously small ({path.stat().st_size} bytes): {path}"
    return None


def _validate_pdf(path: Path) -> str | None:
    if not path.exists():
        return f"missing: {path}"
    if path.stat().st_size < 5000:
        return f"PDF missing or too small: {path}"
    data = path.read_bytes()
    if not data.startswith(b"%PDF-"):
        return f"invalid PDF signature: {path}"
    if b"%%EOF" not in data[-2048:]:
        return f"missing PDF trailer: {path}"
    return None


def check_graphical_abstracts(
    codes: list[str] | None = None,
    out_dir: Path | str = "manuscript/figures",
    *,
    root: Path | str | None = None,
    formats: list[str] | tuple[str, ...] | str | None = None,
    skip_cover: bool = False,
) -> list[str]:
    """Return a list of problems with the generated graphical abstract files."""
    fmt_tuple = parse_formats(formats)
    problems: list[str] = []
    for path in expected_abstract_paths(
        codes,
        out_dir,
        formats=fmt_tuple,
        skip_cover=skip_cover,
        root=root,
    ):
        error = _validate_png(path) if path.suffix == ".png" else _validate_pdf(path)
        if error:
            problems.append(error)
    return problems


# ---------------------------------------------------------------------------
# Evidence loaders
# ---------------------------------------------------------------------------


def _require_json(path: Path, label: str) -> Any:
    if not path.exists():
        raise FileNotFoundError(f"required evidence file missing for graphical abstract: {label}")
    return load_json_strict(path)


def _section_group_colors(root: Path) -> dict[str, str]:
    state_path = root / "evidence" / "state_contingency_summary.json"
    if state_path.exists():
        payload = load_json_strict(state_path)
        groups = payload.get("groups") if isinstance(payload, dict) else None
        if isinstance(groups, dict) and groups:
            return {str(name): SECTION_COLORS[index % len(SECTION_COLORS)] for index, name in enumerate(groups)}
    return {}


def _section_path(root: Path, idea: dict[str, Any]) -> Path:
    path = root / "ideas" / f"{idea['code']}_{idea.get('slug', '')}" / "section.yaml"
    if not path.exists():
        raise FileNotFoundError(f"required section missing: {path}")
    return path


def load_idea_abstract_data(code: str, root: Path | str | None = None) -> dict[str, Any]:
    """Load card, matrices, simulation, worked example, and v3 diagnostics for one idea."""
    root_path = _resolve_root(root)
    corpus = load_yaml(root_path / "corpus" / "ideas.yaml")
    ideas = corpus.get("ideas") if isinstance(corpus, dict) else None
    if not isinstance(ideas, list):
        raise ValueError("corpus/ideas.yaml has no ideas list")
    idea = next((item for item in ideas if item.get("code") == code), None)
    if idea is None:
        raise KeyError(f"unknown model code: {code}")
    base = load_model_data(code, root=root_path)
    section = load_yaml(_section_path(root_path, idea))
    if not isinstance(section, dict):
        raise ValueError(f"section.yaml is not an object for {code}")
    metrics = base.get("metrics")
    if not isinstance(metrics, dict):
        raise ValueError(f"could not compute metrics for {code}: {base.get('metrics_error')}")
    robustness = _require_json(root_path / "evidence" / "robustness_summary.json", "evidence/robustness_summary.json")
    state = _require_json(
        root_path / "evidence" / "state_contingency_summary.json",
        "evidence/state_contingency_summary.json",
    )
    normalized = _require_json(
        root_path / "evidence" / "normalized_metrics_summary.json",
        "evidence/normalized_metrics_summary.json",
    )
    worked = _require_json(root_path / "evidence" / "worked_examples" / f"{code}.json", f"worked_examples/{code}.json")
    try:
        multiseed = robustness["multiseed"]["models"][code]
        seeds = robustness["multiseed"].get("seeds", [0, 1, 2, 3, 4])
        conditions = robustness["sensitivity"]["conditions"]
        condition_status = {
            str(name): bool(cond["models"][code].get("thresholds_passed"))
            for name, cond in conditions.items()
            if isinstance(cond, dict) and code in (cond.get("models") or {})
        }
    except (KeyError, TypeError) as exc:
        raise ValueError(f"robustness summary missing entry for {code}: {exc}") from exc
    try:
        state_entry = state["models"][code]
        norm_v2 = normalized["models"][code]["v2"]
    except (KeyError, TypeError) as exc:
        raise ValueError(f"state/normalized evidence missing entry for {code}: {exc}") from exc
    summary_path = root_path / "evidence" / "summary.json"
    evidence_summary = load_json_strict(summary_path) if summary_path.exists() else {}
    gnn_version = base["versions"].get("gnn") or evidence_summary.get("gnn_version") or "unknown"
    pymdp_version = base["versions"].get("pymdp") or evidence_summary.get("pymdp_version") or "unknown"
    gnn_commit = str(evidence_summary.get("gnn_commit") or "")[:12]
    groups = _section_group_colors(root_path)
    group_color = groups.get(str(section.get("section")), SECTION_COLORS[0])
    return {
        **base,
        "section_data": section,
        "slug": idea.get("slug", ""),
        "metrics": metrics,
        "worked": worked,
        "state": state_entry,
        "normalized_v2": norm_v2,
        "multiseed": multiseed,
        "seeds_total": len(seeds),
        "sensitivity_status": condition_status,
        "sensitivity_passed": sum(1 for ok in condition_status.values() if ok),
        "sensitivity_total": len(condition_status),
        "failed_conditions": sorted(name for name, ok in condition_status.items() if not ok and name != "baseline"),
        "gnn_version": str(gnn_version),
        "pymdp_version": str(pymdp_version),
        "gnn_commit": gnn_commit or "unknown",
        "group_color": group_color,
    }


def load_cover_abstract_data(root: Path | str | None = None) -> dict[str, Any]:
    """Load corpus-level evidence for the cover graphical abstract."""
    root_path = _resolve_root(root)
    corpus = load_yaml(root_path / "corpus" / "ideas.yaml")
    ideas = corpus.get("ideas") if isinstance(corpus, dict) else None
    if not isinstance(ideas, list) or not ideas:
        raise ValueError("corpus/ideas.yaml has no ideas list")
    ideas = sorted(ideas, key=lambda item: int(item.get("number", 0)))
    active = _require_json(root_path / "evidence" / "active_inference_summary.json", "active_inference_summary.json")
    baseline = _require_json(root_path / "evidence" / "baseline_v1_active_inference.json", "baseline_v1_active_inference.json")
    robustness = _require_json(root_path / "evidence" / "robustness_summary.json", "robustness_summary.json")
    state = _require_json(root_path / "evidence" / "state_contingency_summary.json", "state_contingency_summary.json")
    interop = _require_json(root_path / "evidence" / "interop_results.json", "interop_results.json")
    worked = _require_json(root_path / "evidence" / "worked_examples_summary.json", "worked_examples_summary.json")
    validation = _require_json(root_path / "evidence" / "validation.json", "validation.json")
    summary = _require_json(root_path / "evidence" / "summary.json", "summary.json")
    try:
        active_models = active["models"]
        counts = active["counts"]
        baseline_counts = baseline["counts"]
        overall = robustness["multiseed"]["overall"]
        state_agg = state["aggregates"]
        interop_summary = interop["summary"]
        edges = sum(len(chain.get("edges", [])) for chain in interop.get("chains", []))
        validation_counts = validation["counts"]
        models_summary = summary["counts"]
    except (KeyError, TypeError) as exc:
        raise ValueError(f"cover evidence missing required fields: {exc}") from exc
    groups: list[str] = []
    for item in ideas:
        name = str(item.get("section", ""))
        if name and name not in groups:
            groups.append(name)
    group_colors = {name: SECTION_COLORS[idx % len(SECTION_COLORS)] for idx, name in enumerate(groups)}
    tiles: list[dict[str, Any]] = []
    for idea in ideas:
        code = str(idea["code"])
        entry = active_models.get(code)
        if not isinstance(entry, dict):
            raise ValueError(f"active inference summary missing model {code}")
        counts_list = entry.get("action_counts")
        if not (isinstance(counts_list, list) and len(counts_list) == 3):
            raise ValueError(f"invalid action counts for {code}")
        tiles.append(
            {
                "code": code,
                "number": int(idea.get("number", 0)),
                "section": str(idea.get("section", "")),
                "color": group_colors.get(str(idea.get("section", "")), SECTION_COLORS[0]),
                "action_counts": [int(x) for x in counts_list],
                "distinct_actions": int(entry.get("distinct_actions", sum(1 for x in counts_list if x > 0))),
                "action_entropy": float(entry.get("action_entropy_normalized", 0.0)),
            }
        )
    bib_path = root_path / "manuscript" / "references.bib"
    n_references = 0
    if bib_path.exists():
        n_references = len(re.findall(r"^@\w+\s*\{", bib_path.read_text(encoding="utf-8"), flags=re.M))
    return {
        "root": root_path,
        "ideas": ideas,
        "n_references": n_references,
        "n_models": len(ideas),
        "n_part1": sum(1 for item in ideas if int(item.get("part", 0)) == 1),
        "n_part2": sum(1 for item in ideas if int(item.get("part", 0)) == 2),
        "n_groups": len(groups),
        "groups": groups,
        "group_colors": group_colors,
        "tiles": tiles,
        "active_counts": counts,
        "baseline_counts": baseline_counts,
        "robustness_overall": overall,
        "state_aggregates": state_agg,
        "interop_summary": interop_summary,
        "interop_edges": edges,
        "worked": worked,
        "validation_counts": validation_counts,
        "summary_counts": models_summary,
        "gnn_version": str(summary.get("gnn_version") or "unknown"),
        "gnn_commit": str(summary.get("gnn_commit") or "")[:12] or "unknown",
        "pymdp_version": str(summary.get("pymdp_version") or "unknown"),
    }


# ---------------------------------------------------------------------------
# Figure-coordinate drawing helpers (matplotlib)
# ---------------------------------------------------------------------------


def _fx(x: float, width: float) -> float:
    return x / width


def _fy_top(y_top: float, height: float) -> float:
    return 1.0 - y_top / height


def _text_top(
    figure: Any,
    width: float,
    height: float,
    x: float,
    y_top: float,
    text: str,
    **kwargs: Any,
) -> Any:
    kwargs.setdefault("ha", "left")
    kwargs.setdefault("va", "top")
    kwargs.setdefault("transform", figure.transFigure)
    kwargs.setdefault("fontsize", READING_FONT)
    kwargs.setdefault("color", INK)
    return figure.text(_fx(x, width), _fy_top(y_top, height), text, **kwargs)


def _box_top(
    figure: Any,
    width: float,
    height: float,
    x: float,
    y_top: float,
    w: float,
    h: float,
    *,
    face: str,
    edge: str,
    lw: float = 0.6,
    radius: float = 0.008,
    zorder: float = 1.0,
    patches: Any,
) -> Any:
    box = patches.FancyBboxPatch(
        (_fx(x, width), _fy_top(y_top + h, height)),
        w / width,
        h / height,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        mutation_aspect=width / height,
        facecolor=face,
        edgecolor=edge,
        linewidth=lw,
        transform=figure.transFigure,
        zorder=zorder,
        clip_on=False,
    )
    figure.add_artist(box)
    return box


def _arrow(
    figure: Any,
    width: float,
    height: float,
    x1: float,
    y1_top: float,
    x2: float,
    y2_top: float,
    *,
    color: str = "#555555",
    lw: float = 0.9,
    rad: float = 0.0,
    patches: Any,
) -> None:
    arrow = patches.FancyArrowPatch(
        (_fx(x1, width), _fy_top(y1_top, height)),
        (_fx(x2, width), _fy_top(y2_top, height)),
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle="-|>",
        mutation_scale=7,
        linewidth=lw,
        color=color,
        transform=figure.transFigure,
        zorder=3,
        clip_on=False,
    )
    figure.add_artist(arrow)


# ---------------------------------------------------------------------------
# Idea graphical abstract
# ---------------------------------------------------------------------------


def _idea_outcome_facts(data: dict[str, Any]) -> dict[str, Any]:
    metrics = data["metrics"]
    checks = metrics.get("checks") if isinstance(metrics.get("checks"), dict) else {}
    criteria_met = sum(1 for key in ("distinct_actions", "max_action_share", "preference_gain", "efe_recomputed") if checks.get(key))
    try:
        action_counts = [int(x) for x in metrics.get("action_counts", [0, 0, 0])]
    except (TypeError, ValueError):
        action_counts = [0, 0, 0]
    grid_counts = data["state"].get("optimal_action_counts") or [0, 0, 0]
    try:
        grid_counts = [int(x) for x in grid_counts]
    except (TypeError, ValueError):
        grid_counts = [0, 0, 0]
    worked_t0 = data["worked"].get("t0") if isinstance(data["worked"], dict) else {}
    t0_actions = worked_t0.get("actions") if isinstance(worked_t0, dict) else []
    if not isinstance(t0_actions, list) or len(t0_actions) != 3:
        raise ValueError(f"worked example actions missing for {data['code']}")
    selected_idx = int(worked_t0.get("selected_action_index", 0))
    selected_action = next((row for row in t0_actions if int(row.get("index", -1)) == selected_idx), t0_actions[0])
    policy_probs = [float(row.get("policy_probability", 0.0)) for row in t0_actions]
    actions_path = [int(a) for a in (data.get("simulation", {}).get("actions") or [])]
    return {
        "criteria_met": criteria_met,
        "action_counts": action_counts,
        "distinct_actions": int(metrics.get("distinct_actions", sum(1 for x in action_counts if x > 0))),
        "max_action_share": float(metrics.get("max_action_share", 0.0)),
        "action_entropy": float(metrics.get("action_entropy_normalized", 0.0)),
        "preference_gain": float(metrics.get("preference_gain", 0.0)),
        "grid_counts": grid_counts,
        "n_optimal_actions": int(data["state"].get("n_optimal_actions", sum(1 for x in grid_counts if x > 0))),
        "selected_idx": selected_idx,
        "selected_action": selected_action,
        "policy_probs": policy_probs,
        "actions_path": actions_path,
        "seeds_passed": int(data["multiseed"].get("pass_count", 0)),
        "seeds_total": int(data.get("seeds_total", 5)),
        "sensitivity_passed": int(data.get("sensitivity_passed", 0)),
        "sensitivity_total": int(data.get("sensitivity_total", 0)),
        "pg_norm": float(data["normalized_v2"].get("preference_gain_normalized", 0.0)),
    }


def _plot_glance_panel(
    figure: Any,
    cell: Any,
    data: dict[str, Any],
    facts: dict[str, Any],
    plt: Any,
    np: Any,
    patches: Any,
) -> None:
    content = _panel_header(figure, cell, "F", "Decision at a glance")
    sub = content.subgridspec(2, 1, height_ratios=[0.50, 0.50], hspace=0.22)
    ax = figure.add_subplot(sub[0])
    probs = facts["policy_probs"]
    selected = facts["selected_idx"]
    positions = np.arange(3)
    colors = list(ACTION_COLORS)
    bars = ax.barh(positions, probs, color=colors, edgecolor="#222222", linewidth=0.5, height=0.62)
    for idx, bar in enumerate(bars):
        if idx == selected:
            bar.set_edgecolor("#111111")
            bar.set_linewidth(1.5)
    for idx, value in enumerate(probs):
        ax.text(
            min(float(value) + 0.03, 1.20),
            idx,
            f"{float(value):.2f}",
            va="center",
            ha="left",
            fontsize=7.0,
            color=INK,
            fontweight="bold" if idx == selected else "normal",
        )
    ax.set_yticks(positions, [f"u{i}" for i in range(3)], fontsize=7.0)
    ax.invert_yaxis()
    ax.set_xlim(0.0, 1.30)
    ax.set_xticks([0.0, 0.5, 1.0], ["0", "0.5", "1"], fontsize=7.0)
    ax.tick_params(length=2, pad=1.0)
    ax.grid(axis="x", alpha=0.18, linewidth=0.4)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    info = figure.add_subplot(sub[1])
    info.axis("off")
    info.set_xlim(0.0, 1.0)
    info.set_ylim(0.0, 1.0)
    sel = facts["selected_action"]
    eu = float(sel.get("expected_utility", 0.0))
    ig = float(sel.get("info_gain", 0.0))
    efe = float(sel.get("neg_efe", 0.0))
    max_q = max(probs) if probs else 0.0
    counts = facts["action_counts"]
    grid = facts["grid_counts"]
    lines = [
        f"t=0  u{facts['selected_idx']} selected  q(\u03c0)={max_q:.2f}  share {facts['max_action_share']:.2f}",
        f"EU {_fmt_signed(eu)} \u00b7 IG {_fmt_signed(ig)} \u00b7 neg-EFE {_fmt_signed(efe)}",
        f"seed-0 counts {counts[0]}/{counts[1]}/{counts[2]} \u00b7 grid opt {grid[0]}/{grid[1]}/{grid[2]}",
        f"seeds {facts['seeds_passed']}/{facts['seeds_total']} \u00b7 sensitivity {facts['sensitivity_passed']}/{facts['sensitivity_total']} \u00b7 PG {_fmt_signed(facts['preference_gain'])}",
    ]
    y_positions = [0.86, 0.62, 0.38, 0.14]
    for line, y_pos in zip(lines, y_positions, strict=True):
        info.text(
            0.0,
            y_pos,
            line,
            fontsize=7.0,
            color=INK,
            ha="left",
            va="center",
            transform=info.transAxes,
        )


def _draw_vocabulary_columns(
    figure: Any,
    width: float,
    height: float,
    data: dict[str, Any],
    patches: Any,
) -> float:
    """Draw the state/observation/action vocabulary in the bottom band.

    Returns the lowest top-coordinate (in inches) occupied by any vocabulary
    line, so the footer block can be placed below it without overlap.
    """
    labels = data["labels"]
    columns = [
        ("HIDDEN STATES  s\u2080\u2013s\u2082", [f"s{i}  {name}" for i, name in enumerate(labels["states"])], STATE_COLORS),
        ("OBSERVATIONS  o\u2080\u2013o\u2082", [f"o{i}  {name}" for i, name in enumerate(labels["observations"])], OBS_COLORS),
        ("ACTIONS  u\u2080\u2013u\u2082", [f"u{i}  {name}" for i, name in enumerate(labels["actions"])], ACTION_COLORS),
    ]
    x_positions = [0.11, 2.13, 4.15]
    vocab_heading_top = height - 1.95
    items_top = vocab_heading_top + 0.145
    line_h = 0.102
    item_gap = 0.034
    max_bottom = items_top
    for x_in, (title, items, palette) in zip(x_positions, columns, strict=True):
        _text_top(figure, width, height, x_in, vocab_heading_top, title, fontsize=7.0, fontweight="bold", color=ACCENT)
        y_cursor = items_top
        for idx, item in enumerate(items):
            code, name = item.split("  ", 1) if "  " in item else (item, "")
            swatch = patches.Rectangle(
                (_fx(x_in, width), _fy_top(y_cursor + 0.082, height)),
                0.072 / width,
                0.072 / height,
                facecolor=palette[idx % 3],
                edgecolor="#333333",
                linewidth=0.35,
                transform=figure.transFigure,
                zorder=2,
                clip_on=False,
            )
            figure.add_artist(swatch)
            wrapped = _wrap(f"{code}  {name}", 32)
            for line_idx, line in enumerate(wrapped):
                _text_top(
                    figure,
                    width,
                    height,
                    x_in + 0.105,
                    y_cursor + line_idx * line_h,
                    line,
                    fontsize=VOCAB_FONT,
                    color=INK,
                    fontweight="bold" if line_idx == 0 else "normal",
                )
            y_cursor += len(wrapped) * line_h + item_gap
            max_bottom = max(max_bottom, y_cursor - item_gap)
    return max_bottom


def _draw_idea_footer(
    figure: Any,
    width: float,
    height: float,
    data: dict[str, Any],
    facts: dict[str, Any],
    patches: Any,
) -> None:
    """Draw the divider, vocabulary legend, and reading/provenance footer."""
    divider_top = height - 2.02
    figure.add_artist(_line(figure, width, height, (0.10, divider_top), (width - 0.10, divider_top)))
    vocab_bottom = _draw_vocabulary_columns(figure, width, height, data, patches)
    how_to = (
        "How to read: A likelihood A[o,s] \u00b7 B transitions B[u,s\u2032,s] (rows next state, columns previous) "
        "\u00b7 C log-preference, D prior, E habit \u00b7 D closed-loop beliefs q(s_t) with s/o/u strips "
        "\u00b7 E chosen EU/IG and max policy probability \u00b7 F decision summary."
    )
    reading = (
        f"Reading (evidence-derived): seed-0 rollout uses {facts['distinct_actions']}/3 actions "
        f"(counts {facts['action_counts'][0]}/{facts['action_counts'][1]}/{facts['action_counts'][2]}; "
        f"max share {facts['max_action_share']:.2f}; PG {_fmt_signed(facts['preference_gain'])}); "
        f"recorded criteria met {facts['criteria_met']}/4; over 231 beliefs optimal actions "
        f"{facts['grid_counts'][0]}/{facts['grid_counts'][1]}/{facts['grid_counts'][2]} "
        f"({facts['n_optimal_actions']} distinct); seeds {facts['seeds_passed']}/{facts['seeds_total']}; "
        f"sensitivity {facts['sensitivity_passed']}/{facts['sensitivity_total']}."
    )
    commit = data.get("gnn_commit", "unknown")
    provenance = (
        f"{COMMENT} Evidence: evidence/models/{data['code']}/ \u00b7 GNN {data['gnn_version']} "
        f"(commit {commit}) \u00b7 PyMDP {data['pymdp_version']} \u00b7 Full model, equations, and worked table: "
        f"\u00a73.{8 + int(data['number'])} / ideas/{data['code']}_{data['slug']}/."
    )
    blocks: list[tuple[list[str], str]] = []
    for text, color in ((how_to, MUTED), (reading, INK), (provenance, MUTED)):
        blocks.append((_wrap(text, 116), color))
    line_h = 0.102
    block_gap = 0.018
    total_height = sum(len(lines) * line_h for lines, _ in blocks) + block_gap * (len(blocks) - 1)
    bottom_margin = 0.17
    start_top = max(vocab_bottom + 0.075, height - bottom_margin - total_height)
    if start_top + total_height > height - 0.08:
        # Last-resort compression: keep 7 pt but tighten paragraph gaps.
        block_gap = 0.008
        total_height = sum(len(lines) * line_h for lines, _ in blocks) + block_gap * (len(blocks) - 1)
        start_top = max(vocab_bottom + 0.045, height - bottom_margin - total_height)
    if start_top + total_height > height - 0.05:
        raise ValueError(f"idea footer text overflows the page for {data['code']}")
    y_cursor = start_top
    for lines, color in blocks:
        for line in lines:
            _text_top(figure, width, height, 0.11, y_cursor, line, fontsize=READING_FONT, color=color)
            y_cursor += line_h
        y_cursor += block_gap


def _line(figure: Any, width: float, height: float, p1: tuple[float, float], p2: tuple[float, float]) -> Any:
    from matplotlib.lines import Line2D

    return Line2D(
        [_fx(p1[0], width), _fx(p2[0], width)],
        [_fy_top(p1[1], height), _fy_top(p2[1], height)],
        transform=figure.transFigure,
        color="#C9D6E3",
        linewidth=0.6,
        zorder=2,
    )


def build_idea_abstract(
    code: str,
    out_dir: Path | str,
    *,
    root: Path | str | None = None,
    dpi: int = DEFAULT_DPI,
    formats: list[str] | tuple[str, ...] | str | None = None,
) -> list[Path]:
    """Render the full-page graphical abstract for one idea."""
    fmt_tuple = parse_formats(formats)
    data = load_idea_abstract_data(code, root=root)
    facts = _idea_outcome_facts(data)
    plt, patches, np = _mpl()
    width, height = PAGE_FIGSIZE
    section = data["section_data"]
    group_color = data["group_color"]
    title = _clean(section.get("title", ""))
    contributors = ", ".join(str(c) for c in section.get("contributors", []))
    team = _clean(section.get("contributor_team", ""))
    part = section.get("part", "")
    section_name = _clean(section.get("section", ""))
    model_name = data["model_name"]
    number = int(data["number"])
    thesis = _clean(section.get("thesis") or section.get("request_or_prediction") or "")

    with plt.rc_context(BASE_RC):
        figure = plt.figure(figsize=PAGE_FIGSIZE, facecolor="white")
        # Top section-colour rule.
        figure.add_artist(
            patches.Rectangle(
                (0.0, _fy_top(0.075, height)),
                1.0,
                0.075 / height,
                facecolor=group_color,
                edgecolor="none",
                transform=figure.transFigure,
                zorder=4,
            )
        )
        _text_top(
            figure,
            width,
            height,
            0.11,
            0.17,
            f"IDEA GRAPHICAL ABSTRACT  \u00b7  {data['code']}",
            fontsize=LABEL_FONT,
            fontweight="bold",
            color=ACCENT,
        )
        _text_top(
            figure,
            width,
            height,
            width - 0.11,
            0.17,
            f"Part {part}  \u00b7  {section_name}",
            fontsize=7.1,
            color=MUTED,
            ha="right",
        )
        _text_top(
            figure,
            width,
            height,
            0.11,
            0.35,
            f"Model {number} ({data['code']}) \u2014 {model_name}",
            fontsize=TITLE_FONT,
            fontweight="bold",
            color=INK,
        )
        source = f"Source idea: \u201c{title}\u201d \u2014 {contributors}"
        if team:
            source += f" ({team})"
        source_lines = _wrap(source, 108)
        y_cursor = 0.60
        for line in source_lines:
            _text_top(figure, width, height, 0.11, y_cursor, line, fontsize=SOURCE_FONT, color=MUTED, style="italic")
            y_cursor += 0.108
        # Idea-in-brief box with auto-fit font (never below 7 pt, never truncated).
        box_x = 0.11
        box_w = width - 0.22
        inner_w = box_w - 0.22
        idea_font = IDEA_FONT_MAX
        idea_lines: list[str] = []
        while idea_font >= IDEA_FONT_MIN - 1e-9:
            char_width_in = idea_font * 0.52 / 72.0
            chars = max(40, int(inner_w / char_width_in))
            idea_lines = _wrap(thesis, chars)
            line_h = idea_font * 1.18 / 72.0
            if len(idea_lines) <= 4 and len(idea_lines) * line_h <= 0.56:
                break
            idea_font = round(idea_font - 0.2, 2)
        idea_font = max(idea_font, IDEA_FONT_MIN)
        line_h = idea_font * 1.18 / 72.0
        box_top = y_cursor + 0.035
        box_h = 0.215 + len(idea_lines) * line_h + 0.065
        _box_top(
            figure,
            width,
            height,
            box_x,
            box_top,
            box_w,
            box_h,
            face=BOX_FILL,
            edge=BOX_EDGE,
            lw=0.6,
            radius=0.010,
            patches=patches,
        )
        figure.add_artist(
            patches.Rectangle(
                (_fx(box_x, width), _fy_top(box_top + box_h, height)),
                0.045 / width,
                box_h / height,
                facecolor=group_color,
                edgecolor="none",
                transform=figure.transFigure,
                zorder=3,
            )
        )
        _text_top(
            figure,
            width,
            height,
            box_x + 0.13,
            box_top + 0.070,
            "IDEA IN BRIEF",
            fontsize=7.0,
            fontweight="bold",
            color=ACCENT,
        )
        for idx, line in enumerate(idea_lines):
            _text_top(
                figure,
                width,
                height,
                box_x + 0.13,
                box_top + 0.205 + idx * line_h,
                line,
                fontsize=idea_font,
                color=INK,
            )
        grid_top_in = height - (box_top + box_h + 0.115)
        grid_bottom_in = 2.34
        grid = figure.add_gridspec(
            3,
            2,
            left=0.078,
            right=0.922,
            top=grid_top_in / height,
            bottom=grid_bottom_in / height,
            hspace=0.32,
            wspace=0.26,
        )
        _plot_likelihood_panel(figure, grid[0, 0], data, plt, np)
        _plot_dynamics_panel(figure, grid[0, 1], data, plt, np)
        _plot_parameters_panel(figure, grid[1, 0], data, plt, np)
        _plot_belief_panel(figure, grid[1, 1], data, np, patches)
        _plot_behavior_panel(figure, grid[2, 0], data, np, patches)
        _plot_glance_panel(figure, grid[2, 1], data, facts, plt, np, patches)
        _draw_idea_footer(figure, width, height, data, facts, patches)
        written: list[Path] = []
        for fmt in fmt_tuple:
            destination = idea_abstract_path(out_dir, code, fmt)
            if fmt == "png":
                _save_png(figure, destination, dpi)
            else:
                _save_pdf(figure, destination)
            written.append(destination)
        plt.close(figure)
    return written


# ---------------------------------------------------------------------------
# Cover graphical abstract
# ---------------------------------------------------------------------------


def _kpi_rows(cover: dict[str, Any]) -> list[tuple[str, str]]:
    active = cover["active_counts"]
    base = cover["baseline_counts"]
    overall = cover["robustness_overall"]
    interop = cover["interop_summary"]
    worked = cover["worked"]
    validation = cover["validation_counts"]
    models_total = cover["n_models"]
    valid_passed = int(validation.get("passed", 0))
    runs_total = overall.get("model_seeds", 0)
    runs_passed = overall.get("thresholds_passed", 0)
    d3 = int(active.get("distinct_actions_3", 0))
    d2 = int(active.get("distinct_actions_2", 0))
    entropy = float(active.get("mean_action_entropy_normalized", 0.0))
    base_entropy = float(base.get("mean_action_entropy_normalized", 0.0))
    edges = int(cover["interop_edges"])
    chains = int(interop.get("n_chains", 0))
    return [
        (f"{valid_passed}/{models_total}", "GNN strict + matrix validation"),
        (f"{runs_passed}/{runs_total}", "model-seed runs (0\u20134) pass criteria"),
        (f"{d3} / {d2}", "models: 3 / 2 grid-optimal actions"),
        (f"{entropy:.3f}", f"mean action entropy (v1 {base_entropy:.3f})"),
        (f"{chains} \u00b7 {edges}", f"interop chains \u00b7 edges; {models_total}/{models_total} covered"),
        (
            f"{worked.get('models', 0)}/{models_total}",
            f"worked t=0 match PyMDP; max \u0394EFE {_sci(worked.get('max_abs_efe_error'))}",
        ),
    ]


def build_cover_abstract(
    out_dir: Path | str = "manuscript/figures",
    *,
    root: Path | str | None = None,
    dpi: int = DEFAULT_DPI,
    formats: list[str] | tuple[str, ...] | str | None = None,
) -> list[Path]:
    """Render the full-page cover graphical abstract (page 1 of the PDF)."""
    fmt_tuple = parse_formats(formats)
    cover = load_cover_abstract_data(root)
    plt, patches, np = _mpl()
    width, height = COVER_FIGSIZE
    with plt.rc_context(BASE_RC):
        figure = plt.figure(figsize=COVER_FIGSIZE, facecolor="white")
        # Top accent bar: dark blue + dark red.
        figure.add_artist(
            patches.Rectangle(
                (0.0, _fy_top(0.085, height)),
                0.68,
                0.085 / height,
                facecolor=ACCENT,
                edgecolor="none",
                transform=figure.transFigure,
                zorder=5,
            )
        )
        figure.add_artist(
            patches.Rectangle(
                (0.68, _fy_top(0.085, height)),
                0.32,
                0.085 / height,
                facecolor="#B00020",
                edgecolor="none",
                transform=figure.transFigure,
                zorder=5,
            )
        )
        _text_top(
            figure,
            width,
            height,
            0.11,
            0.17,
            "GRAPHICAL ABSTRACT  \u00b7  COVER",
            fontsize=LABEL_FONT,
            fontweight="bold",
            color=ACCENT,
        )
        _text_top(
            figure,
            width,
            height,
            width - 0.11,
            0.17,
            f"46 idea plates (pp. 2\u201347) + {cover['n_models']} model sections",
            fontsize=7.0,
            color=MUTED,
            ha="right",
        )
        _text_top(figure, width, height, 0.11, 0.34, "Forty-Six Ideas as", fontsize=COVER_TITLE_FONT, fontweight="bold", color=INK)
        _text_top(figure, width, height, 0.11, 0.65, "Formal Decision Models", fontsize=COVER_TITLE_FONT, fontweight="bold", color=INK)
        _text_top(
            figure,
            width,
            height,
            0.11,
            1.01,
            "A reproducible GNN corpus for a16z Big Ideas 2027",
            fontsize=COVER_SUBTITLE_FONT,
            fontweight="bold",
            color=ACCENT,
        )
        _text_top(
            figure,
            width,
            height,
            0.11,
            1.22,
            "Daniel Ari Friedman \u00b7 Active Inference Institute \u00b7 2026-12-24",
            fontsize=8.2,
            color=INK,
        )
        _text_top(
            figure,
            width,
            height,
            0.11,
            1.37,
            "46 illustrative 3\u00d73\u00d73 categorical POMDPs \u2014 a formal-methods corpus, not a forecast or empirical validation",
            fontsize=7.2,
            color=MUTED,
            style="italic",
        )

        # Pipeline strip (five boxes with arrows).
        pipe_top = 1.62
        pipe_h = 0.86
        box_gap = 0.10
        box_w = (width - 0.22 - 4 * box_gap) / 5.0
        pipeline = [
            ("1 \u00b7 SOURCE CORPUS", [f"{cover['n_models']} Big Ideas 2027", f"{cover['n_part1']} + {cover['n_part2']} = {cover['n_models']} essays", f"{cover['n_groups']} section groups"]),
            ("2 \u00b7 MODEL CARDS", [f"{cover['n_models']} card sections", "s, o, u each \u00d7 3", "GNN v1 + model card"]),
            ("3 \u00b7 GNN MODELS", [f"{cover['n_models']} \u00d7 3\u00d73\u00d73 POMDP", "strict GNN checks", "A\u2013E matrix tensors"]),
            ("4 \u00b7 LIVE EVIDENCE", ["GNN\u2192PyMDP evidence", "seeded, T = 10\u201320", f"{cover['worked'].get('models', 0)} worked examples"]),
            ("5 \u00b7 ANALYSIS", ["EU + IG policy", "robustness screen", f"simplex \u00b7 {cover['interop_summary'].get('n_chains', 0)} chains"]),
        ]
        for _heading, lines in pipeline:
            for line in lines:
                if len(line) > 19:
                    raise ValueError(f"cover pipeline text too long for its box ({len(line)} chars): {line!r}")
        fills = ["#EAF2F8", "#EAF4EF", "#F2EFF9", "#FDF3E6", "#F7ECF1"]
        edges = [ACCENT, "#117733", "#332288", "#B36B00", "#AA4499"]
        for idx, (heading, lines) in enumerate(pipeline):
            x = 0.11 + idx * (box_w + box_gap)
            _box_top(
                figure,
                width,
                height,
                x,
                pipe_top,
                box_w,
                pipe_h,
                face=fills[idx],
                edge=edges[idx],
                lw=0.7,
                radius=0.009,
                patches=patches,
            )
            _text_top(figure, width, height, x + 0.07, pipe_top + 0.075, heading, fontsize=7.0, fontweight="bold", color=edges[idx])
            for j, line in enumerate(lines):
                _text_top(
                    figure,
                    width,
                    height,
                    x + 0.07,
                    pipe_top + 0.265 + j * 0.135,
                    line,
                    fontsize=7.0,
                    color=INK,
                )
            if idx < len(pipeline) - 1:
                _arrow(
                    figure,
                    width,
                    height,
                    x + box_w + 0.012,
                    pipe_top + pipe_h / 2,
                    x + box_w + box_gap - 0.012,
                    pipe_top + pipe_h / 2,
                    color="#666666",
                    lw=0.9,
                    patches=patches,
                )

        # Middle band: model anatomy (left) + key verified results (right).
        mid_top = 2.70
        mid_h = 2.02
        left_x = 0.11
        left_w = 2.88
        right_x = 3.12
        right_w = width - 0.11 - right_x
        _box_top(figure, width, height, left_x, mid_top, left_w, mid_h, face="#FAFBFD", edge=BOX_EDGE, lw=0.6, radius=0.010, patches=patches)
        _text_top(figure, width, height, left_x + 0.10, mid_top + 0.085, "MODEL ANATOMY \u2014 ONE OF 46", fontsize=7.6, fontweight="bold", color=ACCENT)
        s_x, s_y, s_w, s_h = left_x + 0.17, mid_top + 0.36, 1.04, 0.43
        o_x, o_y, o_w, o_h = left_x + 1.67, mid_top + 0.36, 1.04, 0.43
        _box_top(figure, width, height, s_x, s_y, s_w, s_h, face="#E6F0F8", edge=STATE_COLORS[0], lw=0.8, radius=0.008, patches=patches)
        _box_top(figure, width, height, o_x, o_y, o_w, o_h, face="#F8EAF2", edge=OBS_COLORS[0], lw=0.8, radius=0.008, patches=patches)
        _text_top(figure, width, height, s_x + 0.07, s_y + 0.065, "hidden state s\u209c", fontsize=7.2, fontweight="bold", color=INK)
        _text_top(figure, width, height, s_x + 0.07, s_y + 0.195, "s0 \u00b7 s1 \u00b7 s2   q(s\u209c)", fontsize=7.0, color=INK)
        _text_top(figure, width, height, o_x + 0.07, o_y + 0.065, "observation o\u209c", fontsize=7.2, fontweight="bold", color=INK)
        _text_top(figure, width, height, o_x + 0.07, o_y + 0.195, "o0 \u00b7 o1 \u00b7 o2   C[o]", fontsize=7.0, color=INK)
        _arrow(figure, width, height, s_x + s_w + 0.03, s_y + s_h / 2, o_x - 0.03, o_y + o_h / 2, color=STATE_COLORS[0], lw=1.0, patches=patches)
        _text_top(figure, width, height, s_x + s_w + 0.03, s_y + 0.02, "A[o,s]", fontsize=7.0, color=INK, ha="center")
        u_x, u_y, u_w, u_h = left_x + 0.70, mid_top + 0.93, 1.50, 0.36
        _box_top(figure, width, height, u_x, u_y, u_w, u_h, face="#EEEAF7", edge=ACTION_COLORS[0], lw=0.8, radius=0.008, patches=patches)
        _text_top(figure, width, height, u_x + 0.08, u_y + 0.055, "action u\u209c  \u2192  policy q(\u03c0)", fontsize=7.2, fontweight="bold", color=INK)
        _text_top(figure, width, height, u_x + 0.08, u_y + 0.180, "u0 \u00b7 u1 \u00b7 u2   EU + IG", fontsize=7.0, color=INK)
        _arrow(figure, width, height, u_x + 0.18, u_y - 0.015, s_x + s_w * 0.70, s_y + s_h + 0.015, color=ACTION_COLORS[0], lw=1.0, rad=0.25, patches=patches)
        _text_top(figure, width, height, u_x - 0.08, u_y - 0.13, "B[u,s\u2032,s]", fontsize=7.0, color=INK)
        formulas = [
            "q(s\u2032|u) = B[u] q(s)   \u00b7   q(o|u) = A q(s\u2032)",
            "EU(u) = \u03a3\u2092 q(o|u) C[o]   \u00b7   IG(u) = I(S\u2032; O)",
            "q(\u03c0=u) \u221d E[u] exp(\u03b3 [EU(u)+IG(u)]),  \u03b3 = 16",
        ]
        for idx, formula in enumerate(formulas):
            _text_top(
                figure,
                width,
                height,
                left_x + 0.12,
                mid_top + 1.42 + idx * 0.155,
                formula,
                fontsize=7.0,
                color=INK,
            )

        _box_top(figure, width, height, right_x, mid_top, right_w, mid_h, face="#FAFBFD", edge=BOX_EDGE, lw=0.6, radius=0.010, patches=patches)
        _text_top(figure, width, height, right_x + 0.10, mid_top + 0.085, "KEY VERIFIED RESULTS", fontsize=7.6, fontweight="bold", color=ACCENT)
        kpis = _kpi_rows(cover)
        tile_gap_x = 0.09
        tile_gap_y = 0.075
        tile_w = (right_w - 0.20 - tile_gap_x) / 2.0
        tile_h = (mid_h - 0.30 - 2 * tile_gap_y) / 3.0
        for idx, (value, caption) in enumerate(kpis):
            row, col = divmod(idx, 2)
            tx = right_x + 0.10 + col * (tile_w + tile_gap_x)
            ty = mid_top + 0.28 + row * (tile_h + tile_gap_y)
            _box_top(figure, width, height, tx, ty, tile_w, tile_h, face="#FFFFFF", edge="#D7E1EB", lw=0.6, radius=0.007, patches=patches)
            _text_top(figure, width, height, tx + 0.07, ty + 0.050, value, fontsize=KPI_VALUE_FONT, fontweight="bold", color=ACCENT)
            caption_lines = _wrap(caption, 25)
            if len(caption_lines) > 3:
                raise ValueError(f"cover KPI caption too long for its tile: {caption!r}")
            for li, line in enumerate(caption_lines):
                _text_top(figure, width, height, tx + 0.07, ty + 0.225 + li * 0.092, line, fontsize=KPI_CAPTION_FONT, color=INK)

        # Atlas band.
        atlas_top = 4.92
        _text_top(
            figure,
            width,
            height,
            0.11,
            atlas_top,
            "THE 46-MODEL ATLAS \u2014 seed-0 action shares and action diversity",
            fontsize=8.2,
            fontweight="bold",
            color=ACCENT,
        )
        _text_top(
            figure,
            width,
            height,
            0.11,
            atlas_top + 0.165,
            "Each tile: model code \u00b7 distinct actions / 3 \u00b7 seed-0 action share bar (u0 / u1 / u2; length = T). Colour = section group.",
            fontsize=7.0,
            color=MUTED,
        )
        grid_top = atlas_top + 0.36
        cols, rows = 8, 6
        tile_gap = 0.045
        tile_w = (width - 0.22 - (cols - 1) * tile_gap) / cols
        tile_h = 0.30
        row_gap = 0.040
        for idx, tile in enumerate(cover["tiles"]):
            row, col = divmod(idx, cols)
            tx = 0.11 + col * (tile_w + tile_gap)
            ty = grid_top + row * (tile_h + row_gap)
            _box_top(figure, width, height, tx, ty, tile_w, tile_h, face="#FFFFFF", edge=tile["color"], lw=0.9, radius=0.006, patches=patches)
            _text_top(figure, width, height, tx + 0.055, ty + 0.045, tile["code"], fontsize=7.4, fontweight="bold", color=INK)
            _text_top(
                figure,
                width,
                height,
                tx + tile_w - 0.055,
                ty + 0.050,
                f"{tile['distinct_actions']}/3",
                fontsize=7.0,
                color=MUTED,
                ha="right",
            )
            bar_x = tx + 0.055
            bar_y = ty + 0.205
            bar_w = tile_w - 0.11
            bar_h = 0.070
            figure.add_artist(
                patches.Rectangle(
                    (_fx(bar_x, width), _fy_top(bar_y + bar_h, height)),
                    bar_w / width,
                    bar_h / height,
                    facecolor="#EDF1F5",
                    edgecolor="none",
                    transform=figure.transFigure,
                    zorder=2,
                    clip_on=False,
                )
            )
            counts = tile["action_counts"]
            total = sum(counts)
            if total <= 0:
                total = 1
            cursor = bar_x
            for action_idx, count in enumerate(counts):
                if count <= 0:
                    continue
                seg_w = bar_w * count / total
                figure.add_artist(
                    patches.Rectangle(
                        (_fx(cursor, width), _fy_top(bar_y + bar_h, height)),
                        seg_w / width,
                        bar_h / height,
                        facecolor=ACTION_COLORS[action_idx],
                        edgecolor="white",
                        linewidth=0.25,
                        transform=figure.transFigure,
                        zorder=3,
                        clip_on=False,
                    )
                )
                cursor += seg_w
        # Section legend (3 columns x 2 rows).
        legend_top = grid_top + rows * (tile_h + row_gap) + 0.085
        col_w = (width - 0.22) / 3.0
        for idx, name in enumerate(cover["groups"][:6]):
            col = idx % 3
            row = idx // 3
            lx = 0.11 + col * col_w
            ly = legend_top + row * 0.135
            figure.add_artist(
                patches.Rectangle(
                    (_fx(lx, width), _fy_top(ly + 0.085, height)),
                    0.085 / width,
                    0.085 / height,
                    facecolor=cover["group_colors"].get(name, SECTION_COLORS[idx % len(SECTION_COLORS)]),
                    edgecolor="#333333",
                    linewidth=0.35,
                    transform=figure.transFigure,
                    zorder=3,
                    clip_on=False,
                )
            )
            _text_top(figure, width, height, lx + 0.13, ly + 0.006, name, fontsize=7.0, color=INK)

        # Footer provenance / caveat.
        footer_y = height - 0.72
        footer_lines = _wrap(
            f"{COMMENT} Illustrative priors, descriptive analyses, and mechanism demonstrations only \u2014 "
            "not a forecast, empirical validation, or investment advice.",
            112,
        )
        for line in footer_lines:
            _text_top(figure, width, height, 0.11, footer_y, line, fontsize=7.0, color=MUTED)
            footer_y += 0.105
        provenance = (
            f"Evidence: evidence/models/Mxx/ \u00b7 GNN {cover['gnn_version']} (commit {cover['gnn_commit']}) "
            f"\u00b7 PyMDP {cover['pymdp_version']} \u00b7 {3 + cover['n_models']} main figures + "
            f"{1 + cover['n_models']} graphical abstracts \u00b7 {cover.get('n_references', 0)} references "
            "\u00b7 CC BY 4.0 / Apache-2.0"
        )
        for line in _wrap(provenance, 112):
            _text_top(figure, width, height, 0.11, footer_y, line, fontsize=7.0, color=MUTED)
            footer_y += 0.105

        written: list[Path] = []
        for fmt in fmt_tuple:
            destination = cover_abstract_path(out_dir, fmt)
            if fmt == "png":
                _save_png(figure, destination, dpi)
            else:
                _save_pdf(figure, destination)
            written.append(destination)
        plt.close(figure)
    return written


# ---------------------------------------------------------------------------
# Build all / CLI
# ---------------------------------------------------------------------------


def build_all(
    out_dir: Path | str = "manuscript/figures",
    *,
    codes: list[str] | str | None = None,
    root: Path | str | None = None,
    dpi: int = DEFAULT_DPI,
    formats: list[str] | tuple[str, ...] | str | None = None,
    skip_cover: bool = False,
    verbose: bool = False,
) -> list[Path]:
    fmt_tuple = parse_formats(formats)
    resolved = parse_codes(codes, root=root)
    out_path = Path(out_dir)
    written: list[Path] = []
    if not skip_cover:
        cover_paths = build_cover_abstract(out_path, root=root, dpi=dpi, formats=fmt_tuple)
        written.extend(cover_paths)
        if verbose:
            print(f"[cover] {', '.join(p.name for p in cover_paths)}")
    for code in resolved:
        paths = build_idea_abstract(code, out_path, root=root, dpi=dpi, formats=fmt_tuple)
        written.extend(paths)
        if verbose:
            print(f"[{code}] {', '.join(p.name for p in paths)}")
    return written


def main(argv: list[str] | None = None) -> int:
    import argparse

    parser = argparse.ArgumentParser(
        description="Build full-page cover and per-idea graphical abstracts from committed evidence.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python scripts/build_graphical_abstracts.py --verbose\n"
            "  python scripts/build_graphical_abstracts.py --codes M01 --out-dir /tmp/ga\n"
            "  python scripts/build_graphical_abstracts.py --check\n"
        ),
    )
    parser.add_argument("--codes", action="append", help="Comma-separated model codes (default: all 46)")
    parser.add_argument("--out-dir", default="manuscript/figures", help="Output directory (default: manuscript/figures)")
    parser.add_argument("--dpi", type=int, default=DEFAULT_DPI, help=f"PNG dots per inch (default: {DEFAULT_DPI})")
    parser.add_argument("--formats", default=None, help="Comma-separated formats: png,pdf (default: both)")
    parser.add_argument("--skip-cover", action="store_true", help="Skip the cover plate")
    parser.add_argument("--check", action="store_true", help="Verify expected files exist and are valid (no writes)")
    parser.add_argument("--root", default=None, help="Repository root to read evidence from (default: module root)")
    parser.add_argument("--verbose", "-v", action="store_true")
    args = parser.parse_args(argv)

    try:
        root_path = _resolve_root(args.root)
        out_dir = Path(args.out_dir)
        if not out_dir.is_absolute():
            out_dir = root_path / out_dir
        fmt_tuple = parse_formats(args.formats)
        if args.check:
            problems = check_graphical_abstracts(
                args.codes,
                out_dir,
                root=root_path,
                formats=fmt_tuple,
                skip_cover=args.skip_cover,
            )
            if problems:
                for problem in problems:
                    print(f"PROBLEM: {problem}", file=sys.stderr)
                return 1
            count = len(
                expected_abstract_paths(
                    args.codes,
                    out_dir,
                    formats=fmt_tuple,
                    skip_cover=args.skip_cover,
                    root=root_path,
                )
            )
            print(f"CHECK OK: {count} graphical abstract file(s) present and valid in {out_dir}")
            return 0
        written = build_all(
            out_dir,
            codes=args.codes,
            root=root_path,
            dpi=args.dpi,
            formats=fmt_tuple,
            skip_cover=args.skip_cover,
            verbose=args.verbose,
        )
        print(f"Wrote {len(written)} graphical abstract file(s) to {out_dir}")
        return 0
    except (ValueError, FileNotFoundError, KeyError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
