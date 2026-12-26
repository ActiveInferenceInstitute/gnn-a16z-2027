"""Deterministic, evidence-grounded visualizations for gnn-a16z-2027.

Every figure is rendered from real repository artifacts: the illustrative GNN
matrices in ``evidence/models/<code>/extracted.json`` and the seeded PyMDP
rollout in ``evidence/models/<code>/simulation.json`` (plus ``section.yaml``
labels and ``corpus/ideas.yaml`` identity). Matplotlib and NumPy are imported
lazily inside the plotting functions so that pure-Python helpers and the
non-plotting test suite work in an environment without the visualization stack.

Figures display the mechanics of illustrative factored categorical POMDP models;
they are not empirical forecasts. Model figures are authored at print size
(6.2 in wide, 300 dpi PNG plus vector PDF) with every text element >= 7 pt.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import struct
import sys
import textwrap
from pathlib import Path
from typing import Any

from .active_inference import (
    MAX_SINGLE_ACTION_SHARE,
    MIN_DISTINCT_ACTIONS,
    MIN_PREFERENCE_GAIN,
    compute_metrics,
    decompose_efe,
)
from .paths import ROOT, load_yaml

# ---------------------------------------------------------------------------
# Print-first layout constants
# ---------------------------------------------------------------------------

DEFAULT_DPI = 300
MODEL_FIGSIZE = (6.2, 4.3)
DASHBOARD_FIGSIZE = (6.2, 6.4)
CORPUS_MAP_FIGSIZE = (6.2, 7.8)
INTEROP_FIGSIZE = (6.2, 5.0)

DEFAULT_FORMATS = ("png", "pdf")
VALID_FORMATS = ("png", "pdf")

# Every text element in every figure must be at least this large.
MIN_FONT_SIZE = 7.0
PANEL_TITLE_FONT_SIZE = 8.0
PANEL_LETTER_FONT_SIZE = 9.0
TITLE_FONT_SIZE = 8.0
AXIS_LABEL_FONT_SIZE = 7.2
TICK_FONT_SIZE = 7.0
CELL_FONT_SIZE = 7.0
LEGEND_FONT_SIZE = 7.0
DIAGNOSTIC_FONT_SIZE = 7.0
SUBTITLE_FONT_SIZE = 7.2

DASHBOARD_FILENAME = "fig_active_inference_dashboard.png"
CORPUS_MAP_FILENAME = "fig_corpus_map.png"
INTEROP_FILENAME = "fig_interop_chains.png"

# Okabe-Ito colorblind-friendly qualitative palette.
STATE_COLORS = ("#0072B2", "#E69F00", "#009E73", "#CC79A7", "#56B4E9", "#D55E00", "#999999", "#882255", "#117733", "#44AA99", "#DDCC77", "#AA4499")
OBS_COLORS = ("#CC79A7", "#56B4E9", "#D55E00", "#009E73", "#E69F00", "#0072B2", "#999999", "#882255", "#117733", "#44AA99", "#DDCC77", "#AA4499")
ACTION_COLORS = ("#332288", "#117733", "#AA4499", "#DDCC77", "#88CCEE", "#CC6677")
EU_COLOR = "#0072B2"
IG_COLOR = "#009E73"
SECTION_PALETTE = ("#0072B2", "#E69F00", "#009E73", "#D55E00", "#CC79A7", "#56B4E9")
SECTION_HATCHES = ("", "//", "\\\\", "..", "xx", "++")
SECTION_MARKERS = ("o", "s", "^", "D", "v", "P")
KIND_COLORS = {"section_loop": "#0072B2", "spanning_loop": "#D55E00"}
KIND_HATCHES = {"section_loop": "", "spanning_loop": "////"}

VECTOR_COLORS = (OBS_COLORS[2], STATE_COLORS[0], STATE_COLORS[2])  # C, D, E
VECTOR_HATCHES = ("", "//", "\\\\")

SECTION_SHORT_NAMES = {
    "Intelligence Gets Physical": "Intelligence",
    "The Company That Learns": "Company",
    "Life, Reengineered": "Life",
    "Trust Under Fire": "Trust",
    "The New Founder Class": "Founders",
    "What We Buy, Watch, and Play": "Consumer",
}
SECTION_SHORT_BY_NUMBER = {
    1: "Intelligence",
    2: "Company",
    3: "Life",
    4: "Trust",
    5: "Founders",
    6: "Consumer",
}
SPANNING_SHORT_NAMES = {
    "spanning-trustworthy-atoms": "Trustworthy atoms",
    "spanning-science-to-care": "Science to care",
    "spanning-agent-economy": "Agent economy",
    "spanning-verifiable-software-to-capital": "Software to capital",
    "spanning-attention-to-capital": "Attention to capital",
}
SPANNING_CODES = {
    "spanning-trustworthy-atoms": "SpTr",
    "spanning-science-to-care": "SpSc",
    "spanning-agent-economy": "SpAg",
    "spanning-verifiable-software-to-capital": "SpSw",
    "spanning-attention-to-capital": "SpAt",
}

BASE_RC = {
    "font.family": "DejaVu Sans",
    "font.size": TICK_FONT_SIZE,
    "axes.titlesize": TITLE_FONT_SIZE,
    "axes.titleweight": "bold",
    "axes.labelsize": AXIS_LABEL_FONT_SIZE,
    "xtick.labelsize": TICK_FONT_SIZE,
    "ytick.labelsize": TICK_FONT_SIZE,
    "legend.fontsize": LEGEND_FONT_SIZE,
    "figure.titlesize": TITLE_FONT_SIZE,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    "axes.edgecolor": "#444444",
    "axes.linewidth": 0.6,
    "savefig.bbox": None,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "mathtext.default": "regular",
}


# ---------------------------------------------------------------------------
# Lazy plotting imports
# ---------------------------------------------------------------------------


def _mpl() -> tuple[Any, Any, Any]:
    """Import matplotlib (Agg) and NumPy lazily and return (plt, patches, np)."""
    import matplotlib

    matplotlib.use("Agg", force=True)
    import matplotlib.pyplot as plt
    import numpy as np
    from matplotlib import patches

    return plt, patches, np


# ---------------------------------------------------------------------------
# Pure helpers (no matplotlib / numpy)
# ---------------------------------------------------------------------------


def _clean_text(text: Any) -> str:
    return " ".join(str(text or "").split())


def _wrap_plain(text: Any, width: int) -> str:
    cleaned = _clean_text(text)
    if not cleaned:
        return ""
    return textwrap.fill(
        cleaned,
        width=width,
        break_long_words=False,
        break_on_hyphens=False,
    )


def _short_label(text: Any, width: int = 18) -> str:
    """Wrap a label into lines at ``width`` characters without truncation."""
    return _wrap_plain(text, width)


def _normalized_entropy(probabilities: list[float]) -> float:
    n = len(probabilities)
    if n <= 1:
        return 0.0
    cleaned = [max(0.0, float(p)) for p in probabilities]
    total = sum(cleaned)
    if total <= 0:
        return 0.0
    normalized = [p / total for p in cleaned]
    entropy = 0.0
    for p in normalized:
        if p > 1e-15:
            entropy -= p * math.log(p)
    return entropy / math.log(n)


def _rgb_channels(hex_color: str) -> tuple[float, float, float] | None:
    value = str(hex_color).strip().lstrip("#")
    if len(value) != 6:
        return None
    try:
        return (
            int(value[0:2], 16) / 255.0,
            int(value[2:4], 16) / 255.0,
            int(value[4:6], 16) / 255.0,
        )
    except ValueError:
        return None


def _relative_luminance(hex_color: str) -> float:
    channels = _rgb_channels(hex_color)
    if channels is None:
        return 0.0

    def linearize(channel: float) -> float:
        return channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4

    red, green, blue = (linearize(channel) for channel in channels)
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def _contrast_ratio(first: str, second: str) -> float:
    lum_a = _relative_luminance(first)
    lum_b = _relative_luminance(second)
    lighter, darker = max(lum_a, lum_b), min(lum_a, lum_b)
    return (lighter + 0.05) / (darker + 0.05)


def _text_color(hex_color: str) -> str:
    """Pick dark or white text, whichever gives higher WCAG contrast on the fill."""
    if _rgb_channels(hex_color) is None:
        return "#111111"
    dark = "#111111"
    light = "#FFFFFF"
    return dark if _contrast_ratio(hex_color, dark) >= _contrast_ratio(hex_color, light) else light


def _rgba_to_hex(rgba: Any) -> str:
    try:
        red, green, blue = (int(round(max(0.0, min(1.0, float(value))) * 255)) for value in list(rgba)[:3])
    except (TypeError, ValueError):
        return "#FFFFFF"
    return f"#{red:02x}{green:02x}{blue:02x}"


def _resolve_root(root: Path | str | None) -> Path:
    return Path(root) if root is not None else ROOT


def _read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _load_corpus_ideas(root: Path) -> list[dict[str, Any]]:
    corpus_path = root / "corpus" / "ideas.yaml"
    data = load_yaml(corpus_path)
    ideas = data.get("ideas") if isinstance(data, dict) else data
    if not isinstance(ideas, list):
        raise ValueError(f"Unexpected corpus structure in {corpus_path}")
    return sorted(ideas, key=lambda idea: int(idea["number"]))


def _split_codes(values: list[str] | str | None) -> list[str] | None:
    if values is None:
        return None
    if isinstance(values, str):
        values = [values]
    out: list[str] = []
    for value in values:
        for part in str(value).split(","):
            code = part.strip().upper()
            if code and code not in out:
                out.append(code)
    return out


def resolve_codes(codes: list[str] | str | None = None, root: Path | str | None = None) -> list[str]:
    """Resolve requested codes against the corpus, preserving requested order."""
    root_path = _resolve_root(root)
    known = [idea["code"] for idea in _load_corpus_ideas(root_path)]
    split = _split_codes(codes)
    if split is None:
        return known
    if not split:
        raise ValueError("no model codes selected")
    unknown = [code for code in split if code not in known]
    if unknown:
        raise ValueError(f"unknown model code(s): {', '.join(unknown)}")
    return split


def parse_formats(formats: list[str] | tuple[str, ...] | str | None) -> tuple[str, ...]:
    """Normalize an output-format selection to a deduplicated tuple of png/pdf."""
    if formats is None:
        return DEFAULT_FORMATS
    raw_items = [formats] if isinstance(formats, str) else list(formats)
    out: list[str] = []
    for raw in raw_items:
        for piece in str(raw).split(","):
            fmt = piece.strip().lower()
            if not fmt:
                continue
            if fmt not in VALID_FORMATS:
                raise ValueError(f"unsupported figure format: {fmt} (expected png or pdf)")
            if fmt not in out:
                out.append(fmt)
    if not out:
        raise ValueError("no output formats selected")
    return tuple(out)


def model_figure_path(out_dir: Path | str, code: str, fmt: str = "png") -> Path:
    fmt_value = fmt.strip().lower()
    if fmt_value == "png":
        return Path(out_dir) / "models" / f"{code}.png"
    if fmt_value == "pdf":
        return Path(out_dir) / "models_pdf" / f"{code}.pdf"
    raise ValueError(f"unsupported figure format: {fmt}")


def summary_figure_path(out_dir: Path | str, filename: str, fmt: str = "png") -> Path:
    fmt_value = fmt.strip().lower()
    stem = Path(filename).stem
    if fmt_value == "png":
        return Path(out_dir) / f"{stem}.png"
    if fmt_value == "pdf":
        return Path(out_dir) / "pdf" / f"{stem}.pdf"
    raise ValueError(f"unsupported figure format: {fmt}")


def _interop_available(root: Path) -> bool:
    interop_path = root / "evidence" / "interop_results.json"
    if not interop_path.exists():
        return False
    try:
        payload = _read_json(interop_path)
    except (OSError, ValueError):
        return False
    if not isinstance(payload, dict):
        return False
    chains = payload.get("chains")
    return isinstance(chains, list) and any(isinstance(chain, dict) for chain in chains)


def summary_figure_names(*, root: Path | str | None = None, skip_summary: bool = False) -> list[str]:
    if skip_summary:
        return []
    root_path = _resolve_root(root)
    names = [DASHBOARD_FILENAME, CORPUS_MAP_FILENAME]
    if _interop_available(root_path):
        names.append(INTEROP_FILENAME)
    return names


def summary_figure_paths(
    out_dir: Path | str,
    *,
    root: Path | str | None = None,
    skip_summary: bool = False,
    formats: list[str] | tuple[str, ...] | str | None = None,
) -> list[Path]:
    fmt_tuple = parse_formats(formats)
    paths: list[Path] = []
    for filename in summary_figure_names(root=root, skip_summary=skip_summary):
        for fmt in fmt_tuple:
            paths.append(summary_figure_path(out_dir, filename, fmt))
    return paths


def expected_figure_paths(
    codes: list[str] | str | None = None,
    out_dir: Path | str | None = None,
    *,
    root: Path | str | None = None,
    skip_summary: bool = False,
    formats: list[str] | tuple[str, ...] | str | None = None,
) -> list[Path]:
    root_path = _resolve_root(root)
    out = Path(out_dir) if out_dir is not None else root_path / "manuscript" / "figures"
    fmt_tuple = parse_formats(formats)
    resolved = resolve_codes(codes, root_path)
    paths: list[Path] = []
    for code in resolved:
        for fmt in fmt_tuple:
            paths.append(model_figure_path(out, code, fmt))
    paths.extend(summary_figure_paths(out, root=root_path, skip_summary=skip_summary, formats=fmt_tuple))
    return paths


def _validate_png(path: Path) -> str | None:
    try:
        with path.open("rb") as handle:
            header = handle.read(24)
    except OSError as exc:
        return f"unreadable: {path} ({exc})"
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        return f"invalid PNG signature: {path}"
    if header[12:16] != b"IHDR":
        return f"invalid PNG header: {path}"
    try:
        width, height = struct.unpack(">II", header[16:24])
    except struct.error:
        return f"invalid PNG dimensions: {path}"
    if width < 100 or height < 100:
        return f"implausible PNG dimensions {width}x{height}: {path}"
    return None


def _validate_pdf(path: Path) -> str | None:
    try:
        with path.open("rb") as handle:
            header = handle.read(8)
    except OSError as exc:
        return f"unreadable: {path} ({exc})"
    if not header.startswith(b"%PDF-"):
        return f"invalid PDF header: {path}"
    return None


def check_figures(
    codes: list[str] | str | None = None,
    out_dir: Path | str | None = None,
    *,
    root: Path | str | None = None,
    skip_summary: bool = False,
    formats: list[str] | tuple[str, ...] | str | None = None,
) -> list[str]:
    """Return human-readable problems for missing, empty, or invalid expected figures."""
    problems: list[str] = []
    for path in expected_figure_paths(
        codes, out_dir, root=root, skip_summary=skip_summary, formats=formats
    ):
        if not path.exists():
            problems.append(f"missing: {path}")
            continue
        if not path.is_file():
            problems.append(f"not a file: {path}")
            continue
        if path.stat().st_size <= 0:
            problems.append(f"empty: {path}")
            continue
        suffix = path.suffix.lower()
        if suffix == ".png":
            problem = _validate_png(path)
        elif suffix == ".pdf":
            problem = _validate_pdf(path)
        else:
            problem = f"unexpected format: {path}"
        if problem:
            problems.append(problem)
    return problems


# ---------------------------------------------------------------------------
# Data loading
# ---------------------------------------------------------------------------


def _versions(root: Path) -> dict[str, str]:
    summary_path = root / "evidence" / "summary.json"
    if summary_path.exists():
        try:
            summary = _read_json(summary_path)
        except (OSError, ValueError):
            summary = {}
        if isinstance(summary, dict):
            return {
                "gnn": str(summary.get("gnn_version") or "unknown"),
                "pymdp": str(summary.get("pymdp_version") or "unknown"),
            }
    return {"gnn": "unknown", "pymdp": "unknown"}


def _find_section_path(root: Path, idea: dict[str, Any]) -> Path | None:
    code = str(idea.get("code", ""))
    slug = str(idea.get("slug", ""))
    direct = root / "ideas" / f"{code}_{slug}" / "section.yaml"
    if direct.exists():
        return direct
    ideas_dir = root / "ideas"
    if ideas_dir.exists():
        for child in sorted(ideas_dir.glob(f"{code}_*")):
            candidate = child / "section.yaml"
            if candidate.exists():
                return candidate
    return None


def _extract_labels(section: dict[str, Any]) -> dict[str, Any]:
    gnn_model = section.get("gnn_model") if isinstance(section, dict) else None
    if not isinstance(gnn_model, dict):
        gnn_model = {}

    def joint_items(key: str, prefix: str) -> tuple[list[str], list[str]]:
        raw = gnn_model.get(key)
        items = raw if isinstance(raw, list) else []
        if key in ("hidden_states", "observations") and items and any(
            isinstance(item, dict) and isinstance(item.get("levels"), list) for item in items
        ):
            import itertools as _it
            level_lists: list[list[str]] = []
            meanings: list[str] = []
            for item in items:
                if not isinstance(item, dict):
                    continue
                levels = [str(x) for x in (item.get("levels") or [])]
                size = int(item.get("size") or len(levels) or 1)
                if len(levels) != size:
                    levels = [f"level {i}" for i in range(size)]
                level_lists.append(levels)
                meanings.append(str(item.get("meaning") or ""))
            combos = [" × ".join(str(x) for x in combo) for combo in _it.product(*level_lists)]
            return combos, [meaning for meaning in meanings]
        names: list[str] = []
        meanings: list[str] = []
        for index, item in enumerate(items):
            if isinstance(item, dict):
                name = item.get("name")
                names.append(str(name) if name not in (None, "") else f"{prefix}{index}")
                meanings.append(str(item.get("meaning") or ""))
            elif item not in (None, ""):
                names.append(str(item))
                meanings.append("")
        if not names:
            names = [f"{prefix}{index}" for index in range(3)]
            meanings = ["" for _ in range(3)]
        return names, meanings

    state_names, state_meanings = joint_items("hidden_states", "s")
    obs_names, obs_meanings = joint_items("observations", "o")
    action_names, action_meanings = joint_items("actions", "u")
    return {
        "states": state_names,
        "observations": obs_names,
        "actions": action_names,
        "meanings": {
            "states": state_meanings,
            "observations": obs_meanings,
            "actions": action_meanings,
        },
    }


def _matrix_any(value: Any, name: str) -> list[list[float]]:
    rows = [[float(x) for x in row] for row in value]
    if not rows or not rows[0] or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError(f"{name} must be a non-empty rectangular matrix")
    return rows


def _tensor_any(value: Any, name: str) -> list[list[list[float]]]:
    slices = [[[float(x) for x in row] for row in block] for block in value]
    if not slices:
        raise ValueError(f"{name} must have action slices")
    n = len(slices[0])
    for u, block in enumerate(slices):
        if len(block) != n or any(len(row) != n for row in block):
            raise ValueError(f"{name}[{u}] must be {n}x{n}")
    return slices


def _vector_any(value: Any, name: str) -> list[float]:
    vec = [float(x) for x in value]
    if not vec:
        raise ValueError(f"{name} must be non-empty")
    return vec


def _extract_matrices(data: dict[str, Any]) -> dict[str, Any]:
    sources: list[dict[str, Any]] = [data]
    for key in ("matrices", "initial_parameterization"):
        nested = data.get(key)
        if isinstance(nested, dict):
            sources.append(nested)

    def pick(*names: str) -> Any:
        for source in sources:
            for name in names:
                value = source.get(name)
                if value is not None:
                    return value
        raise ValueError(f"extracted evidence is missing {'/'.join(names)}")

    return {
        "A": _matrix_any(pick("A_matrix", "A"), "A"),
        "B": _tensor_any(pick("B_matrix", "B"), "B"),
        "C": _vector_any(pick("C_vector", "C"), "C"),
        "D": _vector_any(pick("D_vector", "D"), "D"),
        "E": _vector_any(pick("E_vector", "E"), "E"),
    }


def load_model_data(code: str, root: Path | str | None = None) -> dict[str, Any]:
    """Load corpus identity, labels, GNN matrices, simulation and metrics for a code."""
    root_path = _resolve_root(root)
    ideas = _load_corpus_ideas(root_path)
    idea = next((item for item in ideas if item.get("code") == code), None)
    if idea is None:
        raise KeyError(f"unknown model code: {code}")

    section_path = _find_section_path(root_path, idea)
    section: dict[str, Any] = {}
    if section_path is not None:
        loaded = load_yaml(section_path)
        if isinstance(loaded, dict):
            section = loaded

    evidence_dir = root_path / "evidence" / "models" / code
    extracted_path = evidence_dir / "extracted.json"
    if not extracted_path.exists():
        raise FileNotFoundError(f"missing extracted evidence: {extracted_path}")
    extracted_raw = _read_json(extracted_path)
    if not isinstance(extracted_raw, dict):
        raise ValueError(f"unexpected extracted evidence in {extracted_path}")
    extracted = extracted_raw.get("data")
    if not isinstance(extracted, dict):
        raise ValueError(f"extracted evidence has no data payload: {extracted_path}")
    if extracted_raw.get("status") not in (None, "success"):
        raise ValueError(f"extracted evidence failed for {code}: {extracted_raw.get('error')}")

    matrices = _extract_matrices(extracted)

    simulation_path = evidence_dir / "simulation.json"
    simulation: dict[str, Any] = {}
    simulation_error: str | None = None
    if simulation_path.exists():
        try:
            loaded_sim = _read_json(simulation_path)
            if isinstance(loaded_sim, dict):
                simulation = loaded_sim
            else:
                simulation_error = "simulation.json does not contain an object"
        except (OSError, ValueError) as exc:
            simulation_error = f"could not read simulation.json: {exc}"
    else:
        simulation_error = "simulation.json not found"

    params = simulation.get("model_parameters")
    if not isinstance(params, dict):
        params = {}
    gamma_raw = params.get("gamma", 16.0)
    try:
        gamma = float(gamma_raw)
    except (TypeError, ValueError):
        gamma = 16.0

    metrics: dict[str, Any] | None = None
    metrics_error: str | None = simulation_error
    if simulation:
        try:
            metrics = compute_metrics(
                matrices["A"],
                matrices["B"],
                matrices["C"],
                matrices["D"],
                matrices["E"],
                simulation,
                gamma=gamma,
            )
            metrics_error = None
        except Exception as exc:  # noqa: BLE001 - degrade gracefully into the figure
            metrics = None
            metrics_error = str(exc)

    gnn_model = section.get("gnn_model") if isinstance(section.get("gnn_model"), dict) else {}
    model_name = (
        gnn_model.get("name")
        or extracted.get("model_name")
        or simulation.get("model_name")
        or idea.get("planned_model_name")
        or code
    )
    contributors = idea.get("contributors") or section.get("contributors") or []
    if not isinstance(contributors, list):
        contributors = [str(contributors)]
    part = idea.get("part", section.get("part", ""))
    try:
        part_int = int(part)
    except (TypeError, ValueError):
        part_int = 0
    try:
        number = int(idea.get("number", section.get("number", 0)))
    except (TypeError, ValueError):
        number = 0

    extracted_meta = extracted_raw.get("meta") if isinstance(extracted_raw.get("meta"), dict) else {}
    versions = _versions(root_path)
    if versions["gnn"] == "unknown" and extracted_meta.get("version"):
        versions["gnn"] = str(extracted_meta["version"])
    if versions["pymdp"] == "unknown" and simulation.get("pymdp_version"):
        versions["pymdp"] = str(simulation["pymdp_version"])

    validation = simulation.get("validation")
    if not isinstance(validation, dict):
        validation = {}

    return {
        "code": code,
        "number": number,
        "model_name": str(model_name),
        "part": part_int,
        "part_title": str(idea.get("part_title") or section.get("part_title") or f"Part {part_int}"),
        "section": str(idea.get("section") or section.get("section") or ""),
        "title": str(idea.get("title") or section.get("title") or ""),
        "contributors": [str(name) for name in contributors],
        "labels": _extract_labels(section),
        "A": matrices["A"],
        "B": matrices["B"],
        "C": matrices["C"],
        "D": matrices["D"],
        "E": matrices["E"],
        "simulation": simulation,
        "metrics": metrics,
        "metrics_error": metrics_error,
        "validation": validation,
        "factorization": extracted.get("factorization") if isinstance(extracted.get("factorization"), dict) else {},
        "model_parameters": params,
        "gamma": gamma,
        "versions": versions,
        "evidence_dir_rel": f"evidence/models/{code}/",
    }


def collect_summary_records(root: Path | str | None = None) -> list[dict[str, Any]]:
    """Collect lightweight per-model records for corpus-level figures."""
    root_path = _resolve_root(root)
    versions = _versions(root_path)
    records: list[dict[str, Any]] = []
    for idea in _load_corpus_ideas(root_path):
        code = str(idea["code"])
        try:
            data = load_model_data(code, root=root_path)
            records.append(
                {
                    "code": code,
                    "number": int(data["number"]),
                    "part": data["part"],
                    "section": data["section"],
                    "title": data["title"],
                    "model_name": data["model_name"],
                    "metrics": data["metrics"],
                    "metrics_error": data["metrics_error"],
                    "versions": data["versions"],
                }
            )
        except Exception as exc:  # noqa: BLE001 - keep the corpus map complete
            try:
                number = int(idea.get("number", 0))
                part = int(idea.get("part", 0))
            except (TypeError, ValueError):
                number, part = 0, 0
            records.append(
                {
                    "code": code,
                    "number": number,
                    "part": part,
                    "section": str(idea.get("section") or ""),
                    "title": str(idea.get("title") or ""),
                    "model_name": str(idea.get("planned_model_name") or code),
                    "metrics": None,
                    "metrics_error": str(exc),
                    "versions": versions,
                }
            )
    return records


# ---------------------------------------------------------------------------
# Shared plotting helpers
# ---------------------------------------------------------------------------


def _behavior_series(data: dict[str, Any]) -> dict[str, list[float]]:
    """Per-timestep chosen EU, chosen IG, max policy probability, policy entropy."""
    simulation = data.get("simulation") or {}
    actions = [int(a) for a in (simulation.get("actions") or [])]
    n_states = len(data["D"])
    n_actions = len(data["E"])
    beliefs_raw = simulation.get("beliefs") or []
    beliefs: list[list[float]] = []
    for row in beliefs_raw:
        if isinstance(row, (list, tuple)) and len(row) == n_states:
            beliefs.append([float(x) for x in row])
        else:
            beliefs = []
            break
    timesteps = min(len(actions), len(beliefs))
    if timesteps <= 0:
        return {"t": [], "eu": [], "ig": [], "max_policy_prob": [], "policy_entropy": []}

    policy = simulation.get("policy_posterior") or []
    gamma = float(data.get("gamma", 16.0))
    A, B, C, E = data["A"], data["B"], data["C"], data["E"]
    series: dict[str, list[float]] = {
        "t": [],
        "eu": [],
        "ig": [],
        "max_policy_prob": [],
        "policy_entropy": [],
    }
    for timestep in range(timesteps):
        action = actions[timestep]
        if action < 0 or action >= n_actions:
            continue
        try:
            rows = decompose_efe(A, B, C, beliefs[timestep], gamma=gamma, E=E)
        except (ValueError, KeyError, IndexError):
            break
        chosen = rows[action]
        probs: list[float]
        if timestep < len(policy) and isinstance(policy[timestep], (list, tuple)):
            raw = [max(0.0, float(x)) for x in policy[timestep]]
            if len(raw) == n_actions and sum(raw) > 0:
                total = sum(raw)
                probs = [x / total for x in raw]
            else:
                probs = [float(rows[u]["policy_prob"]) for u in range(n_actions)]
        else:
            probs = [float(rows[u]["policy_prob"]) for u in range(n_actions)]
        series["t"].append(float(timestep))
        series["eu"].append(float(chosen["expected_utility"]))
        series["ig"].append(float(chosen["info_gain"]))
        series["max_policy_prob"].append(float(max(probs)) if probs else 0.0)
        series["policy_entropy"].append(float(_normalized_entropy(probs)))
    return series


def _diagnostic_lines(data: dict[str, Any]) -> list[str]:
    metrics = data.get("metrics")
    lines: list[str] = []
    if isinstance(metrics, dict):
        counts = list(metrics.get("action_counts") or [0, 0, 0])
        n_actions = int(metrics.get("num_actions") or len(counts))
        lines.append(f"actions {metrics.get('distinct_actions', 'n/a')}/{n_actions} · counts {counts}")
        lines.append(
            f"action H {float(metrics.get('action_entropy_normalized', 0.0)):.2f}"
            f" · max share {float(metrics.get('max_action_share', 0.0)):.2f}"
        )
        lines.append(f"preference gain {float(metrics.get('preference_gain', 0.0)):+.3f} nats")
        lines.append(
            f"chosen EU {float(metrics.get('mean_chosen_expected_utility', 0.0)):+.3f}"
            f" · IG {float(metrics.get('mean_chosen_info_gain', 0.0)):+.3f}"
        )
        lines.append(
            f"policy H {float(metrics.get('policy_entropy_normalized_mean', 0.0)):.2f}"
            f" · max p {float(metrics.get('max_policy_prob_mean', 0.0)):.2f}"
        )
        lines.append(
            f"belief H {float(metrics.get('belief_entropy_initial', 0.0)):.2f}"
            f" \u2192 {float(metrics.get('belief_entropy_final', 0.0)):.2f}"
        )
        error = metrics.get("efe_recomputation_max_abs_error")
        error_text = "n/a" if error is None else f"{float(error):.2e}"
        checks = metrics.get("checks")
        if isinstance(checks, dict) and checks:
            total_checks = len(checks)
            met_checks = sum(1 for value in checks.values() if bool(value))
        else:
            total_checks = 4
            met_checks = total_checks if bool(metrics.get("thresholds_passed")) else 0
        lines.append(f"EFE err {error_text} · thresholds {met_checks}/{total_checks} met")
    else:
        lines.append("metrics unavailable")
        if data.get("metrics_error"):
            lines.extend(_wrap_plain(str(data["metrics_error"]), 34).splitlines())
    return lines


def _annotate_heatmap(ax: Any, matrix: Any, cmap: Any, *, vmin: float = 0.0, vmax: float = 1.0) -> None:
    rows, cols = matrix.shape
    for row in range(rows):
        for col in range(cols):
            value = float(matrix[row, col])
            normalized = (value - vmin) / (vmax - vmin) if vmax > vmin else 0.0
            fill_hex = _rgba_to_hex(cmap(max(0.0, min(1.0, normalized))))
            ax.text(
                col,
                row,
                f"{value:.2f}",
                ha="center",
                va="center",
                fontsize=CELL_FONT_SIZE,
                color=_text_color(fill_hex),
            )


def _style_section_map(records: list[dict[str, Any]]) -> dict[str, dict[str, str]]:
    sections: list[str] = []
    for record in records:
        name = str(record.get("section") or "Unsorted")
        if name not in sections:
            sections.append(name)
    styles: dict[str, dict[str, str]] = {}
    for index, name in enumerate(sections):
        styles[name] = {
            "color": SECTION_PALETTE[index % len(SECTION_PALETTE)],
            "hatch": SECTION_HATCHES[index % len(SECTION_HATCHES)],
            "marker": SECTION_MARKERS[index % len(SECTION_MARKERS)],
        }
    return styles


def _section_color_map(records: list[dict[str, Any]]) -> dict[str, str]:
    return {name: style["color"] for name, style in _style_section_map(records).items()}


def _save_png(figure: Any, destination: Path, dpi: int) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(
        destination,
        format="png",
        dpi=dpi,
        facecolor="white",
        metadata={"Software": "gnn-a16z-2027"},
    )


def _save_pdf(figure: Any, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(
        destination,
        format="pdf",
        facecolor="white",
        metadata={"Creator": "gnn-a16z-2027", "CreationDate": None},
    )


def _save_figure_formats(
    figure: Any,
    out_dir: Path | str,
    filename: str,
    *,
    formats: tuple[str, ...],
    dpi: int,
) -> list[Path]:
    written: list[Path] = []
    for fmt in formats:
        destination = summary_figure_path(out_dir, filename, fmt)
        if fmt == "png":
            _save_png(figure, destination, dpi)
        else:
            _save_pdf(figure, destination)
        written.append(destination)
    return written


def _panel_header(figure: Any, cell: Any, letter: str, title: str) -> Any:
    """Create a small header row (bold panel letter + short title) and content cell."""
    sub = cell.subgridspec(2, 1, height_ratios=[0.19, 1.0], hspace=0.02)
    header = figure.add_subplot(sub[0])
    header.axis("off")
    header.set_xlim(0.0, 1.0)
    header.set_ylim(0.0, 1.0)
    header.text(
        0.0,
        0.08,
        letter,
        transform=header.transAxes,
        ha="left",
        va="bottom",
        fontsize=PANEL_LETTER_FONT_SIZE,
        fontweight="bold",
        color="#111111",
    )
    header.text(
        0.088,
        0.10,
        title,
        transform=header.transAxes,
        ha="left",
        va="bottom",
        fontsize=PANEL_TITLE_FONT_SIZE,
        fontweight="bold",
        color="#111111",
    )
    return sub[1]


# ---------------------------------------------------------------------------
# Per-model figure
# ---------------------------------------------------------------------------


def _index_palette(index: int, palette: tuple[str, ...]) -> str:
    if index < len(palette):
        return palette[index]
    import colorsys
    hue = (0.61803398875 * (index + 1)) % 1.0
    r, g, b = colorsys.hsv_to_rgb(hue, 0.55, 0.85)
    return f"#{int(r * 255):02x}{int(g * 255):02x}{int(b * 255):02x}"


def _short_ticks(prefix: str, n: int) -> list[str]:
    return [f"{prefix}{i}" for i in range(n)]


def _plot_likelihood_panel(figure: Any, cell: Any, data: dict[str, Any], plt: Any, np: Any) -> None:
    content = _panel_header(figure, cell, "A", "Joint likelihood A[o,s]")
    ax = figure.add_subplot(content)
    A = np.asarray(data["A"], dtype=float)
    cmap = plt.get_cmap("Blues")
    ax.imshow(A, cmap=cmap, vmin=0.0, vmax=1.0, aspect="auto", interpolation="nearest")
    rows, cols = A.shape
    if rows <= 6 and cols <= 6:
        _annotate_heatmap(ax, A, cmap)
    ax.set_xticks(range(cols), _short_ticks("s", cols), fontsize=TICK_FONT_SIZE)
    ax.set_yticks(range(rows), _short_ticks("o", rows), fontsize=TICK_FONT_SIZE)
    ax.set_xlabel("joint hidden state s", fontsize=AXIS_LABEL_FONT_SIZE, labelpad=1.5)
    ax.set_ylabel("joint observation o", fontsize=AXIS_LABEL_FONT_SIZE, labelpad=2.0)
    ax.tick_params(length=2, pad=1.5)
    for boundary in [x + 0.5 for x in range(cols - 1)]:
        ax.axvline(boundary, color="white", linewidth=0.4)
    for boundary in [y + 0.5 for y in range(rows - 1)]:
        ax.axhline(boundary, color="white", linewidth=0.4)


def _plot_dynamics_panel(figure: Any, cell: Any, data: dict[str, Any], plt: Any, np: Any) -> None:
    content = _panel_header(figure, cell, "B", "Action-conditioned transitions B[u,s′,s]")
    B = np.asarray(data["B"], dtype=float)
    n_actions, n_states, _ = B.shape
    cols = min(n_actions, 4)
    sub = content.subgridspec(1, cols, wspace=0.18)
    cmap = plt.get_cmap("Blues")
    for action in range(n_actions):
        ax = figure.add_subplot(sub[action]) if n_actions <= cols else figure.add_subplot(sub[action % cols])
        mat = B[action]
        ax.imshow(mat, cmap=cmap, vmin=0.0, vmax=1.0, aspect="auto", interpolation="nearest")
        if n_states <= 4:
            _annotate_heatmap(ax, mat, cmap)
        ax.text(
            0.04, 0.96, f"u{action}", transform=ax.transAxes, ha="left", va="top",
            fontsize=TICK_FONT_SIZE, fontweight="bold", color="#111111",
            bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.85, "pad": 1.0},
            zorder=6,
        )
        xstep = max(1, math.ceil(n_states / 3))
        xtick_pos = list(range(0, n_states, xstep))
        ax.set_xticks(xtick_pos, [f"s{i}" for i in xtick_pos], fontsize=TICK_FONT_SIZE)
        if action == 0:
            ystep = max(1, math.ceil(n_states / 4))
            ytick_pos = list(range(0, n_states, ystep))
            ax.set_yticks(ytick_pos, [f"s′{i}" for i in ytick_pos], fontsize=TICK_FONT_SIZE)
            ax.set_ylabel("next state", fontsize=AXIS_LABEL_FONT_SIZE, labelpad=2.0)
        else:
            ax.set_yticks([])
        ax.set_xlabel("prev. s", fontsize=AXIS_LABEL_FONT_SIZE, labelpad=1.0)
        ax.tick_params(length=2, pad=1.5)


def _plot_parameters_panel(figure: Any, cell: Any, data: dict[str, Any], plt: Any, np: Any) -> None:
    content = _panel_header(figure, cell, "C", "C[o] log-pref, D[s], E[u]")
    sub = content.subgridspec(3, 1, height_ratios=[1.0, 1.0, 0.85], hspace=0.72)
    groups = [
        ("C", list(data["C"]), "o", VECTOR_COLORS[0], VECTOR_HATCHES[0]),
        ("D", list(data["D"]), "s", VECTOR_COLORS[1], VECTOR_HATCHES[1]),
        ("E", list(data["E"]), "u", VECTOR_COLORS[2], VECTOR_HATCHES[2]),
    ]
    for row, (label, values, prefix, color, hatch) in enumerate(groups):
        ax = figure.add_subplot(sub[row])
        positions = np.arange(len(values))
        bars = ax.bar(positions, values, color=color, edgecolor="#222222", linewidth=0.5, width=0.72)
        for patch in bars:
            patch.set_hatch(hatch)
        ax.axhline(0.0, color="#333333", linewidth=0.7)
        low = min(0.0, min(values)) if values else 0.0
        high = max(0.0, max(values)) if values else 0.0
        span = high - low or 1.0
        ax.set_ylim(low - 0.22 * span, high + 0.22 * span)
        if len(values) > 6:
            step = max(1, math.ceil(len(values) / 6))
            tick_pos = list(range(0, len(values), step))
            ax.set_xticks(tick_pos, [f"{prefix}{i}" for i in tick_pos], fontsize=TICK_FONT_SIZE)
        else:
            ax.set_xticks(positions, _short_ticks(prefix, len(values)), fontsize=TICK_FONT_SIZE)
        ax.set_ylabel(label, fontsize=AXIS_LABEL_FONT_SIZE, labelpad=2.0)
        ax.tick_params(axis="y", labelsize=TICK_FONT_SIZE, length=2, pad=1.0)
        ax.tick_params(axis="x", labelsize=TICK_FONT_SIZE, length=2, pad=0.8)
        ax.grid(axis="y", alpha=0.2, linewidth=0.4)
        ax.set_axisbelow(True)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)


def _plot_belief_panel(figure: Any, cell: Any, data: dict[str, Any], np: Any, patches: Any) -> None:
    content = _panel_header(figure, cell, "D", "Beliefs q(s_t) + s/o/u strips")
    sub = content.subgridspec(1, 2, width_ratios=[1.0, 0.32], wspace=0.05)
    left = sub[0].subgridspec(2, 1, height_ratios=[1.45, 1.0], hspace=0.08)
    ax_bel = figure.add_subplot(left[0])
    ax_strip = figure.add_subplot(left[1])
    ax_side = figure.add_subplot(sub[1])
    ax_side.axis("off")

    simulation = data.get("simulation") or {}
    actions = [int(a) for a in (simulation.get("actions") or [])]
    observations = [int(o) for o in (simulation.get("observations") or [])]
    n_states = len(data["D"])
    n_obs = len(data["C"])
    n_actions = len(data["E"])
    beliefs: list[list[float]] = []
    for row in simulation.get("beliefs") or []:
        if not (isinstance(row, (list, tuple)) and len(row) == n_states):
            beliefs = []
            break
        beliefs.append([float(x) for x in row])
    timesteps = min(len(actions), len(observations), len(beliefs))

    if timesteps <= 0:
        ax_bel.axis("off")
        ax_strip.axis("off")
        message = data.get("metrics_error") or "simulation evidence unavailable"
        ax_bel.text(0.5, 0.5, _wrap_plain(f"Simulation evidence unavailable\n{message}", 38),
                    ha="center", va="center", fontsize=TICK_FONT_SIZE, color="#333333",
                    transform=ax_bel.transAxes)
        return

    belief_matrix = np.asarray(beliefs[:timesteps], dtype=float).T  # shape (n_states, timesteps)
    ax_bel.imshow(belief_matrix, aspect="auto", cmap="viridis", vmin=0.0, vmax=1.0, interpolation="nearest")
    if n_states > 6:
        bstep = max(1, math.ceil(n_states / 6))
        btick = list(range(0, n_states, bstep))
        ax_bel.set_yticks(btick, [f"s{i}" for i in btick], fontsize=TICK_FONT_SIZE)
    else:
        ax_bel.set_yticks(range(n_states), _short_ticks("s", n_states), fontsize=TICK_FONT_SIZE)
    ax_bel.set_xticks(range(timesteps), [str(i) for i in range(timesteps)] if timesteps <= 12 else [])
    ax_bel.tick_params(axis="both", length=2, pad=1.0, labelsize=TICK_FONT_SIZE)
    ax_bel.set_ylabel("q(s) rows", fontsize=AXIS_LABEL_FONT_SIZE, labelpad=2.0)
    ax_bel.set_xlabel("timestep t", fontsize=AXIS_LABEL_FONT_SIZE, labelpad=1.0)

    true_states_raw = simulation.get("true_states")
    if not isinstance(true_states_raw, list):
        hidden = simulation.get("hidden_states_by_factor")
        if isinstance(hidden, dict):
            true_states_raw = hidden.get("joint_state")
    true_states: list[int] | None = None
    if isinstance(true_states_raw, list) and len(true_states_raw) >= timesteps:
        try:
            true_states = [int(v) for v in true_states_raw[:timesteps]]
        except (TypeError, ValueError):
            true_states = None
    if true_states is not None and all(0 <= state < n_states for state in true_states):
        ax_bel.scatter(list(range(timesteps)), true_states, marker="D", s=14, facecolors="white",
                       edgecolors="#111111", linewidths=0.8, zorder=5)

    rows = [
        ("s_t", true_states, STATE_COLORS),
        ("o_t", observations[:timesteps], OBS_COLORS),
        ("u_t", actions[:timesteps], ACTION_COLORS),
    ]
    for row_index, (_, values, palette) in enumerate(rows):
        for step in range(timesteps):
            if values is None or step >= len(values):
                color = "#E6E6E6"
                label = "–"
            else:
                value = values[step]
                limit = n_states if row_index == 0 else (n_obs if row_index == 1 else n_actions)
                if 0 <= value < limit:
                    color = _index_palette(value, palette)
                    label = str(value)
                else:
                    color = "#E6E6E6"
                    label = "?"
            ax_strip.add_patch(patches.Rectangle((step - 0.5, row_index - 0.5), 1.0, 1.0,
                                                 facecolor=color, edgecolor="white", linewidth=0.4))
            ax_strip.text(step, row_index, label, ha="center", va="center",
                          fontsize=CELL_FONT_SIZE, color=_text_color(color))
    ax_strip.set_xlim(-0.5, timesteps - 0.5)
    ax_strip.set_ylim(2.5, -0.5)
    ax_strip.set_yticks([0, 1, 2], ["s_t", "o_t", "u_t"], fontsize=TICK_FONT_SIZE)
    step_size = max(1, math.ceil(timesteps / 8))
    ticks = list(range(0, timesteps, step_size))
    ax_strip.set_xticks(ticks, [str(v) for v in ticks], fontsize=TICK_FONT_SIZE)
    ax_strip.set_xlabel("timestep t", fontsize=AXIS_LABEL_FONT_SIZE, labelpad=1.0)
    ax_strip.tick_params(axis="y", length=0, pad=1.0)
    ax_strip.tick_params(axis="x", labelsize=TICK_FONT_SIZE, length=2, pad=1.0)
    for spine in ax_strip.spines.values():
        spine.set_visible(False)
    ax_side.text(0.0, 1.0, f"{n_states} states\n{n_obs} obs\n{n_actions} actions\n\n◆ true s_t",
                 transform=ax_side.transAxes, ha="left", va="top", fontsize=LEGEND_FONT_SIZE, color="#111111")


def _plot_behavior_panel(figure: Any, cell: Any, data: dict[str, Any], np: Any, patches: Any) -> None:
    content = _panel_header(figure, cell, "E", "Chosen EU/IG + max policy p")
    sub = content.subgridspec(2, 1, height_ratios=[0.16, 1.0], hspace=0.02)
    ax = figure.add_subplot(sub[1])
    from matplotlib.lines import Line2D

    series = _behavior_series(data)
    timesteps = len(series["t"])
    if timesteps <= 0:
        ax.axis("off")
        ax.text(
            0.5,
            0.5,
            "Simulation evidence unavailable",
            ha="center",
            va="center",
            fontsize=TICK_FONT_SIZE,
            color="#333333",
            transform=ax.transAxes,
        )
        return

    t = np.asarray(series["t"], dtype=float)
    eu = np.asarray(series["eu"], dtype=float)
    ig = np.asarray(series["ig"], dtype=float)
    width = 0.38 if timesteps > 1 else 0.28
    ax.bar(t - width / 2, eu, width, color=EU_COLOR, edgecolor="#222222", linewidth=0.35, label="EU")
    ax.bar(
        t + width / 2,
        ig,
        width,
        color=IG_COLOR,
        edgecolor="#222222",
        linewidth=0.35,
        hatch="//",
        label="IG",
    )
    ax.axhline(0.0, color="#444444", linewidth=0.7)
    low = min(0.0, float(eu.min()), float(ig.min()))
    high = max(0.0, float(eu.max()), float(ig.max()))
    span = high - low
    if span <= 1e-12:
        low, high, span = -1.0, 1.0, 2.0
    ax.set_ylim(low - 0.12 * span, high + 0.12 * span)
    ax.set_xlim(-0.6, timesteps - 0.4)
    step_size = max(1, math.ceil(timesteps / 8))
    ticks = list(range(0, timesteps, step_size))
    ax.set_xticks(ticks, [str(value) for value in ticks], fontsize=TICK_FONT_SIZE)
    ax.set_xlabel("timestep t", fontsize=AXIS_LABEL_FONT_SIZE, labelpad=1.0)
    ax.set_ylabel("EU / IG (nats)", fontsize=AXIS_LABEL_FONT_SIZE, labelpad=2.0)
    ax.tick_params(axis="y", labelsize=TICK_FONT_SIZE, length=2, pad=1.5)
    ax.tick_params(axis="x", labelsize=TICK_FONT_SIZE, length=2, pad=1.5)
    ax.grid(axis="y", alpha=0.2, linewidth=0.4)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)

    ax_policy = ax.twinx()
    ax_policy.plot(
        t,
        np.asarray(series["max_policy_prob"], dtype=float),
        color="#111111",
        linestyle="--",
        linewidth=1.0,
        marker="o",
        markersize=2.2,
        label="max \u03c0",
    )
    ax_policy.set_ylim(0.0, 1.05)
    ax_policy.set_yticks([0.0, 0.5, 1.0], ["0", "0.5", "1"], fontsize=TICK_FONT_SIZE)
    ax_policy.set_ylabel("max \u03c0", fontsize=AXIS_LABEL_FONT_SIZE, labelpad=1.5)
    ax_policy.tick_params(axis="y", labelsize=TICK_FONT_SIZE, length=2, pad=1.5)
    ax_policy.spines["top"].set_visible(False)

    legend_handles = [
        patches.Patch(facecolor=EU_COLOR, edgecolor="#222222", linewidth=0.35, label="EU"),
        patches.Patch(
            facecolor=IG_COLOR,
            edgecolor="#222222",
            linewidth=0.35,
            hatch="//",
            label="IG",
        ),
        Line2D(
            [0],
            [0],
            color="#111111",
            linestyle="--",
            linewidth=1.0,
            marker="o",
            markersize=2.6,
            label="max \u03c0",
        ),
    ]
    ax.legend(
        handles=legend_handles,
        loc="lower left",
        bbox_to_anchor=(0.0, 1.02),
        ncol=3,
        frameon=False,
        fontsize=LEGEND_FONT_SIZE,
        borderaxespad=0.0,
        borderpad=0.1,
        labelspacing=0.1,
        handlelength=1.2,
        handleheight=0.8,
        columnspacing=0.8,
        handletextpad=0.35,
    )


def _plot_diagnostics_panel(figure: Any, cell: Any, data: dict[str, Any]) -> None:
    content = _panel_header(figure, cell, "F", "Diagnostics")
    ax = figure.add_subplot(content)
    ax.axis("off")
    lines = _diagnostic_lines(data)
    ax.text(
        0.0,
        1.0,
        "\n".join(lines),
        transform=ax.transAxes,
        ha="left",
        va="top",
        fontsize=DIAGNOSTIC_FONT_SIZE,
        family="DejaVu Sans Mono",
        linespacing=1.08,
        color="#111111",
    )


def build_model_figure(
    code: str,
    out_dir: Path | str,
    *,
    root: Path | str | None = None,
    dpi: int = DEFAULT_DPI,
    formats: list[str] | tuple[str, ...] | str | None = None,
) -> list[Path]:
    """Render the per-model 6-panel print figure in the requested formats."""
    fmt_tuple = parse_formats(formats)
    data = load_model_data(code, root=root)
    plt, patches, np = _mpl()

    with plt.rc_context(BASE_RC):
        figure = plt.figure(figsize=MODEL_FIGSIZE)
        grid = figure.add_gridspec(
            3,
            2,
            left=0.088,
            right=0.942,
            top=0.95,
            bottom=0.075,
            hspace=0.46,
            wspace=0.30,
        )
        _plot_likelihood_panel(figure, grid[0, 0], data, plt, np)
        _plot_dynamics_panel(figure, grid[0, 1], data, plt, np)
        _plot_parameters_panel(figure, grid[1, 0], data, plt, np)
        _plot_belief_panel(figure, grid[1, 1], data, np, patches)
        _plot_behavior_panel(figure, grid[2, 0], data, np, patches)
        _plot_diagnostics_panel(figure, grid[2, 1], data)

        written: list[Path] = []
        for fmt in fmt_tuple:
            destination = model_figure_path(out_dir, code, fmt)
            if fmt == "png":
                _save_png(figure, destination, dpi)
            else:
                _save_pdf(figure, destination)
            written.append(destination)
        plt.close(figure)
    return written


# ---------------------------------------------------------------------------
# Summary figures
# ---------------------------------------------------------------------------


def _metric_value(record: dict[str, Any], key: str, default: float = 0.0) -> float:
    metrics = record.get("metrics")
    if not isinstance(metrics, dict):
        return default
    try:
        return float(metrics.get(key, default))
    except (TypeError, ValueError):
        return default


def _metric_int(record: dict[str, Any], key: str, default: int = 0) -> int:
    metrics = record.get("metrics")
    if not isinstance(metrics, dict):
        return default
    try:
        return int(metrics.get(key, default))
    except (TypeError, ValueError):
        return default


def _sparse_indices(count: int, step: int = 3) -> list[int]:
    if count <= 0:
        return []
    indices = list(range(0, count, step))
    if indices[-1] != count - 1 and count - 1 - indices[-1] >= 2:
        indices.append(count - 1)
    return indices


def _build_dashboard(
    records: list[dict[str, Any]],
    version_info: dict[str, str],
    out_dir: Path | str,
    dpi: int,
    formats: tuple[str, ...],
) -> list[Path]:
    plt, patches, np = _mpl()
    from matplotlib.legend_handler import HandlerTuple
    from matplotlib.lines import Line2D

    styles = _style_section_map(records)
    section_names = list(styles)
    codes = [record["code"] for record in records]
    x = np.arange(len(records))
    colors = [styles[str(record.get("section") or "Unsorted")]["color"] for record in records]
    hatches = [styles[str(record.get("section") or "Unsorted")]["hatch"] for record in records]

    distinct = [_metric_int(record, "distinct_actions", 0) for record in records]
    max_share = [_metric_value(record, "max_action_share", 0.0) for record in records]
    pref_gain = [_metric_value(record, "preference_gain", 0.0) for record in records]
    mean_eu = [_metric_value(record, "mean_chosen_expected_utility", 0.0) for record in records]
    mean_ig = [_metric_value(record, "mean_chosen_info_gain", 0.0) for record in records]

    n_total = len(records)
    n_meet_actions = sum(1 for value in distinct if value >= MIN_DISTINCT_ACTIONS)
    n_meet_concentration = sum(1 for value in max_share if value <= MAX_SINGLE_ACTION_SHARE)
    n_positive_gain = sum(1 for value in pref_gain if value > MIN_PREFERENCE_GAIN)

    def style_bars(ax: Any, values: list[float], ylim: tuple[float, float], ylabel: str, title: str) -> None:
        heights = [0.0 if record.get("metrics") is None else value for record, value in zip(records, values, strict=True)]
        bars = ax.bar(x, heights, color=colors, edgecolor="#222222", linewidth=0.35, width=0.78)
        for patch, hatch in zip(bars, hatches, strict=True):
            patch.set_hatch(hatch)
        ax.set_ylim(*ylim)
        ax.set_xlim(-0.7, len(records) - 0.3)
        tick_indices = _sparse_indices(len(records), 3)
        ax.set_xticks(tick_indices, [codes[index] for index in tick_indices], rotation=90, fontsize=TICK_FONT_SIZE)
        ax.tick_params(axis="x", labelsize=TICK_FONT_SIZE, length=2, pad=1.0)
        ax.tick_params(axis="y", labelsize=TICK_FONT_SIZE, length=2, pad=1.5)
        ax.set_ylabel(ylabel, fontsize=AXIS_LABEL_FONT_SIZE, labelpad=2.0)
        ax.set_title(title, fontsize=TITLE_FONT_SIZE, loc="left", fontweight="bold", pad=4)
        ax.grid(axis="y", alpha=0.2, linewidth=0.4)
        ax.set_axisbelow(True)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        for boundary in range(1, len(records)):
            if str(records[boundary].get("section") or "Unsorted") != str(records[boundary - 1].get("section") or "Unsorted"):
                ax.axvline(boundary - 0.5, color="#888888", linewidth=0.45, zorder=0.5)

    with plt.rc_context(BASE_RC):
        figure = plt.figure(figsize=DASHBOARD_FIGSIZE)
        grid = figure.add_gridspec(
            2,
            2,
            left=0.095,
            right=0.985,
            top=0.965,
            bottom=0.145,
            hspace=0.24,
            wspace=0.27,
        )

        # (a) distinct actions
        ax_actions = figure.add_subplot(grid[0, 0])
        max_actions = max([3] + [int((record.get("metrics") or {}).get("num_actions", 3)) for record in records])
        style_bars(
            ax_actions,
            distinct,
            (0.0, max_actions + 0.35),
            "distinct actions used",
            f"(a) Distinct actions \u2014 {n_meet_actions}/{n_total} \u2265{MIN_DISTINCT_ACTIONS}",
        )
        ax_actions.set_yticks(list(range(max_actions + 1)), [str(i) for i in range(max_actions + 1)], fontsize=TICK_FONT_SIZE)
        ax_actions.axhline(MIN_DISTINCT_ACTIONS, color="#222222", linestyle="--", linewidth=1.0)

        # (b) max single-action share
        ax_share = figure.add_subplot(grid[0, 1])
        style_bars(
            ax_share,
            max_share,
            (0.0, 1.08),
            "max single-action share",
            f"(b) Max action share \u2014 {n_meet_concentration}/{n_total} \u2264{MAX_SINGLE_ACTION_SHARE:.2f}",
        )
        ax_share.set_yticks([0.0, 0.5, 1.0], ["0", "0.5", "1.0"], fontsize=TICK_FONT_SIZE)
        ax_share.axhline(MAX_SINGLE_ACTION_SHARE, color="#222222", linestyle="--", linewidth=1.0)

        # (c) preference gain
        ax_gain = figure.add_subplot(grid[1, 0])
        gain_heights = [0.0 if record.get("metrics") is None else value for record, value in zip(records, pref_gain, strict=True)]
        low_gain = min(0.0, min(gain_heights, default=0.0))
        high_gain = max(0.0, max(gain_heights, default=0.0))
        span_gain = high_gain - low_gain
        if span_gain <= 1e-12:
            low_gain, high_gain, span_gain = -1.0, 1.0, 2.0
        style_bars(
            ax_gain,
            pref_gain,
            (low_gain - 0.10 * span_gain, high_gain + 0.16 * span_gain),
            "preference gain (nats)",
            f"(c) Preference gain \u2014 {n_positive_gain}/{n_total} > {MIN_PREFERENCE_GAIN:g}",
        )
        ax_gain.axhline(MIN_PREFERENCE_GAIN, color="#222222", linestyle="--", linewidth=1.0)

        # (d) mean chosen EU vs IG scatter
        ax_scatter = figure.add_subplot(grid[1, 1])
        points: list[tuple[str, float, float, str]] = []
        for record, eu, ig in zip(records, mean_eu, mean_ig, strict=True):
            if record.get("metrics") is None:
                continue
            points.append((record["code"], eu, ig, str(record.get("section") or "Unsorted")))
        for section_name in section_names:
            subset = [point for point in points if point[3] == section_name]
            if not subset:
                continue
            style = styles[section_name]
            ax_scatter.scatter(
                [point[1] for point in subset],
                [point[2] for point in subset],
                c=style["color"],
                marker=style["marker"],
                s=24,
                edgecolors="#222222",
                linewidths=0.45,
                alpha=0.92,
                zorder=3,
            )
        if points:
            xs = [point[1] for point in points]
            ys = [point[2] for point in points]
            x_span = max(xs) - min(xs)
            y_span = max(ys) - min(ys)
            x_pad = max(0.08, 0.10 * x_span)
            y_pad = max(0.03, 0.12 * y_span)
            ax_scatter.set_xlim(min(xs) - x_pad, max(xs) + x_pad)
            ax_scatter.set_ylim(min(ys) - y_pad, max(ys) + y_pad)

            extremes: list[tuple[str, str, tuple[float, float]]] = []
            seen: set[str] = set()
            for role, point in (
                ("min_eu", min(points, key=lambda item: item[1])),
                ("max_eu", max(points, key=lambda item: item[1])),
                ("min_ig", min(points, key=lambda item: item[2])),
                ("max_ig", max(points, key=lambda item: item[2])),
            ):
                if point[0] in seen:
                    continue
                seen.add(point[0])
                offsets = {
                    "min_eu": ((4, 2), "left", "bottom"),
                    "max_eu": ((-4, 3), "right", "bottom"),
                    "min_ig": ((4, -7), "left", "top"),
                    "max_ig": ((0, 6), "center", "bottom"),
                }
                extremes.append((role, point[0], offsets[role]))
            for _role, code_value, (xy_abs, ha, va) in extremes:
                point = next(item for item in points if item[0] == code_value)
                ax_scatter.annotate(
                    code_value,
                    (point[1], point[2]),
                    xytext=xy_abs,
                    textcoords="offset points",
                    ha=ha,
                    va=va,
                    fontsize=CELL_FONT_SIZE,
                    color="#111111",
                    zorder=6,
                    bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.72, "pad": 0.4},
                )
        ax_scatter.axhline(0.0, color="#999999", linewidth=0.7)
        ax_scatter.axvline(0.0, color="#999999", linewidth=0.7)
        ax_scatter.set_xlabel("mean chosen EU (nats)", fontsize=AXIS_LABEL_FONT_SIZE, labelpad=1.5)
        ax_scatter.set_ylabel("mean chosen IG (nats)", fontsize=AXIS_LABEL_FONT_SIZE, labelpad=2.0)
        ax_scatter.tick_params(axis="both", labelsize=TICK_FONT_SIZE, length=2, pad=1.5)
        ax_scatter.set_title(
            f"(d) Mean chosen EU vs IG (n={len(points)})",
            fontsize=TITLE_FONT_SIZE,
            loc="left",
            fontweight="bold",
            pad=4,
        )
        ax_scatter.grid(alpha=0.18, linewidth=0.4)
        ax_scatter.set_axisbelow(True)
        ax_scatter.spines["top"].set_visible(False)
        ax_scatter.spines["right"].set_visible(False)

        # Shared legend: colour + hatch + marker for each section group.
        handles = []
        labels = []
        for section_name in section_names:
            style = styles[section_name]
            patch = patches.Patch(
                facecolor=style["color"],
                edgecolor="#222222",
                linewidth=0.4,
                hatch=style["hatch"],
            )
            marker = Line2D(
                [0],
                [0],
                color="none",
                marker=style["marker"],
                markerfacecolor=style["color"],
                markeredgecolor="#222222",
                markersize=4.5,
            )
            handles.append((patch, marker))
            labels.append(section_name)
        figure.legend(
            handles=handles,
            labels=labels,
            handler_map={tuple: HandlerTuple(ndivide=None)},
            loc="lower center",
            bbox_to_anchor=(0.5, 0.008),
            ncol=2,
            fontsize=LEGEND_FONT_SIZE,
            frameon=False,
            handlelength=1.6,
            columnspacing=1.4,
            labelspacing=0.32,
        )

        written = _save_figure_formats(
            figure, out_dir, DASHBOARD_FILENAME, formats=formats, dpi=dpi
        )
        plt.close(figure)
    return written


def _corpus_groups_by_part(records: list[dict[str, Any]]) -> tuple[list[int], dict[int, list[tuple[str, list[dict[str, Any]]]]]]:
    parts: list[int] = []
    grouped: dict[int, list[tuple[str, list[dict[str, Any]]]]] = {}
    for record in records:
        part = int(record.get("part", 0))
        section = str(record.get("section") or "Unsorted")
        if part not in grouped:
            parts.append(part)
            grouped[part] = []
        for group_section, items in grouped[part]:
            if group_section == section:
                items.append(record)
                break
        else:
            grouped[part].append((section, [record]))
    return parts, grouped


def _build_corpus_map(
    records: list[dict[str, Any]],
    version_info: dict[str, str],
    out_dir: Path | str,
    dpi: int,
    formats: tuple[str, ...],
) -> list[Path]:
    plt, patches, _np = _mpl()

    styles = _style_section_map(records)
    parts, grouped = _corpus_groups_by_part(records)
    n_cols = max(1, min(2, len(parts)))
    n_rows = max((len(grouped[part]) for part in parts), default=1)

    width_in, height_in = CORPUS_MAP_FIGSIZE
    left_in, right_in = 0.16, 0.12
    top_header_in = 0.30
    bottom_key_in = 0.24
    gap_x_in = 0.24
    gap_y_in = 0.12

    col_width_in = (width_in - left_in - right_in - gap_x_in * (n_cols - 1)) / n_cols
    identity_wrap = max(26, int((col_width_in * 72 - 14) / (7.2 * 0.55)))
    header_units = 1.25
    pad_units = 0.35

    panel_info: dict[tuple[int, str], dict[str, Any]] = {}
    row_units: list[float] = [0.0] * n_rows
    for part in parts:
        for section, items in grouped[part]:
            prepared: list[tuple[dict[str, Any], list[str], str]] = []
            total_units = header_units + pad_units
            for record in items:
                identity = f"{record['code']} \u00b7 {record['model_name']}"
                wrapped = _wrap_plain(identity, identity_wrap)
                identity_lines = wrapped.splitlines() if wrapped else [identity]
                metrics = record.get("metrics")
                if isinstance(metrics, dict):
                    n_actions = int(metrics.get("num_actions") or len(metrics.get("action_counts") or []) or 3)
                    diagnostics = (
                        f"{int(metrics.get('distinct_actions', 0))}/{n_actions} \u00b7 "
                        f"H {float(metrics.get('action_entropy_normalized', 0.0)):.2f} \u00b7 "
                        f"\u0394C {float(metrics.get('preference_gain', 0.0)):+.2f}"
                    )
                else:
                    diagnostics = "no run metrics"
                prepared.append((record, identity_lines, diagnostics))
                total_units += len(identity_lines) + 1
            panel_info[(part, section)] = {
                "items": prepared,
                "units": total_units,
            }
            row_index = [sec for sec, _ in grouped[part]].index(section)
            row_units[row_index] = max(row_units[row_index], total_units)

    content_height_in = height_in - top_header_in - bottom_key_in
    usable_units_height = content_height_in - gap_y_in * max(0, n_rows - 1)
    unit_in = usable_units_height / max(1.0, sum(row_units))

    row_tops_in: list[float] = []
    cursor_from_top = top_header_in
    for row_index in range(n_rows):
        row_tops_in.append(cursor_from_top)
        cursor_from_top += row_units[row_index] * unit_in + gap_y_in

    group_colors = styles

    def rect_axes(part_index: int, row_index: int, units: float) -> list[float]:
        x_in = left_in + part_index * (col_width_in + gap_x_in)
        top_in = row_tops_in[row_index]
        axes_height_in = row_units[row_index] * unit_in
        y_in = height_in - (top_in + axes_height_in)
        return [
            x_in / width_in,
            y_in / height_in,
            col_width_in / width_in,
            axes_height_in / height_in,
        ]

    with plt.rc_context(BASE_RC):
        figure = plt.figure(figsize=CORPUS_MAP_FIGSIZE)

        for part_index, part in enumerate(parts):
            x_center = (left_in + part_index * (col_width_in + gap_x_in) + col_width_in / 2.0) / width_in
            part_count = sum(len(items) for _, items in grouped[part])
            figure.text(
                x_center,
                1.0 - 0.055 / height_in,
                f"Part {part} \u00b7 {part_count} models",
                ha="center",
                va="top",
                fontsize=TITLE_FONT_SIZE + 0.5,
                fontweight="bold",
                color="#111111",
            )
            for row_index, (section, items) in enumerate(grouped[part]):
                info = panel_info[(part, section)]
                ax = figure.add_axes(rect_axes(part_index, row_index, info["units"]))
                ax.set_xlim(0.0, 1.0)
                ax.set_ylim(0.0, row_units[row_index])
                ax.axis("off")
                color = group_colors.get(section, {"color": SECTION_PALETTE[0]})["color"]

                top_y = row_units[row_index]
                ax.text(
                    0.015,
                    top_y - 0.13,
                    section,
                    ha="left",
                    va="top",
                    fontsize=TITLE_FONT_SIZE - 0.1,
                    fontweight="bold",
                    color=color,
                )
                ax.text(
                    0.985,
                    top_y - 0.13,
                    f"{len(items)} models",
                    ha="right",
                    va="top",
                    fontsize=TICK_FONT_SIZE,
                    color="#444444",
                )

                cursor_y = top_y - header_units
                for item_index, (_record, identity_lines, diagnostics) in enumerate(info["items"]):
                    row_units_item = len(identity_lines) + 1
                    row_bottom = cursor_y - row_units_item
                    if item_index % 2 == 0:
                        ax.add_patch(
                            patches.Rectangle(
                                (0.0, row_bottom),
                                1.0,
                                row_units_item,
                                facecolor="#F3F6F8",
                                edgecolor="none",
                                zorder=0,
                            )
                        )
                    ax.add_patch(
                        patches.Rectangle(
                            (0.0, row_bottom),
                            0.012,
                            row_units_item,
                            facecolor=color,
                            edgecolor="none",
                            zorder=1,
                        )
                    )
                    identity_text = "\n".join(identity_lines)
                    ax.text(
                        0.032,
                        cursor_y - len(identity_lines) / 2.0,
                        identity_text,
                        ha="left",
                        va="center",
                        fontsize=7.2,
                        linespacing=1.05,
                        color="#111111",
                        zorder=2,
                    )
                    ax.text(
                        0.032,
                        cursor_y - len(identity_lines) - 0.5,
                        diagnostics,
                        ha="left",
                        va="center",
                        fontsize=TICK_FONT_SIZE,
                        color="#333333",
                        zorder=2,
                    )
                    cursor_y = row_bottom

        key = (
            "k/n = distinct actions used / available \u00b7 H = normalized action entropy \u00b7 "
            "\u0394C = preference gain (nats)"
        )
        figure.text(
            0.5,
            0.018,
            key,
            ha="center",
            va="bottom",
            fontsize=7.0,
            color="#333333",
        )

        written = _save_figure_formats(
            figure, out_dir, CORPUS_MAP_FILENAME, formats=formats, dpi=dpi
        )
        plt.close(figure)
    return written


def _chain_short_label(chain: dict[str, Any]) -> str:
    kind = str(chain.get("kind") or "")
    chain_id = str(chain.get("id") or "")
    if kind == "section_loop":
        match = re.search(r"section-(\d+)", chain_id)
        number = int(match.group(1)) if match else 0
        short = SECTION_SHORT_BY_NUMBER.get(number)
        if not short:
            title = str(chain.get("title") or chain_id)
            title = title.split("\u2014", 1)[-1].split(":", 1)[0]
            words = _clean_text(title).split()
            short = " ".join(words[:2]) if words else chain_id
        return f"S{number} {short}" if number else short
    if kind == "spanning_loop":
        short = SPANNING_SHORT_NAMES.get(chain_id)
        if not short:
            suffix = chain_id.removeprefix("spanning-").replace("-", " ")
            words = _clean_text(suffix).split()
            short = " ".join(words[:3]) if words else chain_id
        return f"Span: {short}"
    return str(chain.get("id") or "")


def _chain_matrix_label(chain: dict[str, Any]) -> str:
    kind = str(chain.get("kind") or "")
    chain_id = str(chain.get("id") or "")
    if kind == "section_loop":
        match = re.search(r"section-(\d+)", chain_id)
        return f"S{match.group(1)}" if match else chain_id
    if kind == "spanning_loop":
        return SPANNING_CODES.get(chain_id, chain_id.removeprefix("spanning-")[:4].title())
    return chain_id


def summarize_interop(payload: dict[str, Any], codes: list[str] | None = None) -> dict[str, Any]:
    """Extract sorted chain rows and clearly named edge/chain response-rate summaries."""
    raw_chains = payload.get("chains")
    if not isinstance(raw_chains, list):
        return {"chains": [], "summary": {}}
    chains = [chain for chain in raw_chains if isinstance(chain, dict)]
    chains.sort(
        key=lambda chain: (
            -float(chain.get("mean_response_rate", 0.0) or 0.0),
            str(chain.get("id", "")),
        )
    )
    rows: list[dict[str, Any]] = []
    edge_rates: list[float] = []
    chain_means: list[float] = []
    covered_codes: set[str] = set()
    n_edges = 0
    for chain in chains:
        mean_rate = float(chain.get("mean_response_rate", 0.0) or 0.0)
        chain_means.append(mean_rate)
        sequence = [str(code) for code in (chain.get("sequence") or [])]
        covered_codes.update(sequence)
        edges = chain.get("edges") or []
        n_edges += len(edges)
        effects = chain.get("per_edge_effects")
        if isinstance(effects, dict):
            for effect in effects.values():
                if isinstance(effect, dict) and effect.get("response_rate") is not None:
                    edge_rates.append(float(effect["response_rate"]))
        rows.append(
            {
                "id": str(chain.get("id") or ""),
                "kind": str(chain.get("kind") or ""),
                "short_label": _chain_short_label(chain),
                "matrix_label": _chain_matrix_label(chain),
                "mean_response_rate": mean_rate,
                "sequence": sequence,
                "n_edges": len(edges),
            }
        )

    payload_summary = payload.get("summary") if isinstance(payload.get("summary"), dict) else {}
    known_codes = list(codes) if codes is not None else sorted(covered_codes)
    if edge_rates:
        mean_edge = sum(edge_rates) / len(edge_rates)
        min_edge = min(edge_rates)
        max_edge = max(edge_rates)
    else:
        mean_edge = float(payload_summary.get("mean_response_rate", 0.0) or 0.0)
        min_edge = float(payload_summary.get("min_edge_response_rate", 0.0) or 0.0)
        max_edge = float(payload_summary.get("max_edge_response_rate", 0.0) or 0.0)

    first = chains[0] if chains else {}
    summary = {
        "n_chains": int(payload_summary.get("n_chains", len(chains)) or len(chains)),
        "n_section": int(
            payload_summary.get(
                "section_loops", sum(1 for chain in chains if chain.get("kind") == "section_loop")
            )
            or 0
        ),
        "n_spanning": int(
            payload_summary.get(
                "spanning_loops", sum(1 for chain in chains if chain.get("kind") == "spanning_loop")
            )
            or 0
        ),
        "n_edges": n_edges,
        "steps": int(first.get("steps", 0) or 0),
        "seeds": len(first.get("seeds") or []),
        "mean_edge_rate": mean_edge,
        "min_edge_rate": min_edge,
        "max_edge_rate": max_edge,
        "min_chain_mean": min(chain_means) if chain_means else 0.0,
        "max_chain_mean": max(chain_means) if chain_means else 0.0,
        "covered": len(covered_codes & set(known_codes)) if codes is not None else len(covered_codes),
        "total": len(known_codes),
    }
    return {"chains": rows, "summary": summary}


def _build_interop_figure(
    root: Path,
    out_dir: Path | str,
    dpi: int,
    version_info: dict[str, str],
    formats: tuple[str, ...],
) -> list[Path] | None:
    interop_path = root / "evidence" / "interop_results.json"
    if not interop_path.exists():
        return None
    try:
        payload = _read_json(interop_path)
    except (OSError, ValueError):
        return None
    if not isinstance(payload, dict):
        return None
    idea_codes = [str(idea["code"]) for idea in _load_corpus_ideas(root)]
    idea_part = {str(idea["code"]): int(idea.get("part", 0) or 0) for idea in _load_corpus_ideas(root)}
    interop = summarize_interop(payload, idea_codes)
    chains = interop["chains"]
    if not chains:
        return None
    summary = interop["summary"]

    plt, patches, np = _mpl()
    from matplotlib.lines import Line2D

    sorted_chains = chains
    width_in, height_in = INTEROP_FIGSIZE

    def rect(x_in: float, y_in: float, w_in: float, h_in: float) -> list[float]:
        return [x_in / width_in, y_in / height_in, w_in / width_in, h_in / height_in]

    with plt.rc_context(BASE_RC):
        figure = plt.figure(figsize=INTEROP_FIGSIZE)

        subtitle = (
            f"{summary['n_chains']} chains ({summary['n_section']} section loops + "
            f"{summary['n_spanning']} spanning loops) \u00b7 {summary['n_edges']} typed edges \u00b7 "
            f"{summary['steps']} steps \u00d7 {summary['seeds']} seeds \u00b7 default mean edge "
            f"response rate {summary['mean_edge_rate']:.4f} \u00b7 edge range "
            f"{summary['min_edge_rate']:.3f}\u2013{summary['max_edge_rate']:.3f} \u00b7 chain-mean range "
            f"{summary['min_chain_mean']:.3f}\u2013{summary['max_chain_mean']:.3f}"
        )
        figure.text(
            0.5,
            1.0 - 0.07 / height_in,
            _wrap_plain(subtitle, 118),
            ha="center",
            va="top",
            fontsize=SUBTITLE_FONT_SIZE,
            linespacing=1.12,
            color="#222222",
        )

        title_y = 4.53 / height_in
        figure.text(
            0.35 / width_in,
            title_y,
            "(a) Chain mean response rate",
            ha="left",
            va="bottom",
            fontsize=TITLE_FONT_SIZE,
            fontweight="bold",
            color="#111111",
        )
        figure.text(
            2.68 / width_in,
            title_y,
            "(b) Coverage by chain (deg = chains/model)",
            ha="left",
            va="bottom",
            fontsize=TITLE_FONT_SIZE,
            fontweight="bold",
            color="#111111",
        )

        # (a) horizontal bars with short labels and kind hatching
        ax_bars = figure.add_axes(rect(1.25, 0.86, 1.23, 3.60))
        y = np.arange(len(sorted_chains))
        rates = [float(chain["mean_response_rate"]) for chain in sorted_chains]
        bar_colors = [KIND_COLORS.get(str(chain["kind"]), "#777777") for chain in sorted_chains]
        bars = ax_bars.barh(y, rates, color=bar_colors, edgecolor="#222222", linewidth=0.45, height=0.70)
        for patch, chain in zip(bars, sorted_chains, strict=True):
            patch.set_hatch(KIND_HATCHES.get(str(chain["kind"]), ""))
        ax_bars.set_yticks(
            y,
            [_wrap_plain(str(chain["short_label"]), 20) for chain in sorted_chains],
            fontsize=TICK_FONT_SIZE,
        )
        ax_bars.invert_yaxis()
        ax_bars.set_xlabel("chain mean response rate", fontsize=AXIS_LABEL_FONT_SIZE, labelpad=1.5)
        ax_bars.tick_params(axis="both", labelsize=TICK_FONT_SIZE, length=2, pad=1.5)
        max_rate = max(rates) if rates else 1.0
        x_max = max_rate if max_rate > 0 else 1.0
        ax_bars.set_xlim(0.0, x_max * 1.55)
        ax_bars.axvline(summary["mean_edge_rate"], color="#222222", linestyle="--", linewidth=0.9)
        label_x = x_max * 1.18
        for index, (_chain, rate) in enumerate(zip(sorted_chains, rates, strict=True)):
            ax_bars.text(
                label_x,
                index,
                f"{rate:.3f}",
                ha="left",
                va="center",
                fontsize=CELL_FONT_SIZE,
                color="#111111",
            )
        ax_bars.grid(axis="x", alpha=0.2, linewidth=0.4)
        ax_bars.set_axisbelow(True)
        ax_bars.spines["top"].set_visible(False)
        ax_bars.spines["right"].set_visible(False)
        ax_bars.set_ylim(len(sorted_chains) - 0.4, -0.6)

        legend_handles = [
            patches.Patch(
                facecolor=KIND_COLORS["section_loop"],
                edgecolor="#222222",
                linewidth=0.45,
                label="section loop",
            ),
            patches.Patch(
                facecolor=KIND_COLORS["spanning_loop"],
                edgecolor="#222222",
                linewidth=0.45,
                hatch=KIND_HATCHES["spanning_loop"],
                label="spanning loop",
            ),
            Line2D(
                [0],
                [0],
                color="#222222",
                linestyle="--",
                linewidth=0.9,
                label=f"mean edge rate {summary['mean_edge_rate']:.3f}",
            ),
        ]
        figure.legend(
            handles=legend_handles,
            loc="lower left",
            bbox_to_anchor=(0.045, 0.012),
            ncol=2,
            fontsize=LEGEND_FONT_SIZE,
            frameon=False,
            handlelength=1.3,
            columnspacing=0.9,
            labelspacing=0.3,
        )

        # (b) coverage matrix split into Part 1 and Part 2 halves (46 rows total)
        codes_part1 = [code for code in idea_codes if idea_part.get(code, 0) == 1]
        codes_part2 = [code for code in idea_codes if idea_part.get(code, 0) != 1]
        halves = [(f"Part 1 ({len(codes_part1)} models)", codes_part1)]
        if codes_part2:
            halves.append((f"Part 2 ({len(codes_part2)} models)", codes_part2))
        half_gap = 0.10
        panel_b_start = 2.68
        half_width = (6.06 - panel_b_start - half_gap * (len(halves) - 1)) / len(halves)
        chain_kind = {chain["id"]: chain["kind"] for chain in sorted_chains}
        matrix_labels = [chain["matrix_label"] for chain in sorted_chains]
        chain_sets = [(chain["id"], set(chain["sequence"])) for chain in sorted_chains]
        n_chains = len(sorted_chains)

        for half_index, (part_title, part_codes) in enumerate(halves):
            axes_x_in = panel_b_start + half_index * (half_width + half_gap) + 0.21
            axes_w_in = half_width - 0.21
            ax_matrix = figure.add_axes(rect(axes_x_in, 0.86, axes_w_in, 3.60))
            n_models = len(part_codes)
            for row_index, code in enumerate(part_codes):
                for col_index, (chain_id, sequence_set) in enumerate(chain_sets):
                    covered = code in sequence_set
                    if covered:
                        kind = chain_kind.get(chain_id, "")
                        facecolor = KIND_COLORS.get(kind, "#777777")
                        hatch = KIND_HATCHES.get(kind, "")
                    else:
                        facecolor = "#F2F2F2"
                        hatch = ""
                    ax_matrix.add_patch(
                        patches.Rectangle(
                            (col_index - 0.5, row_index - 0.5),
                            1.0,
                            1.0,
                            facecolor=facecolor,
                            edgecolor="white",
                            linewidth=0.45,
                            hatch=hatch,
                        )
                    )
                degree = sum(1 for _, sequence_set in chain_sets if code in sequence_set)
                ax_matrix.text(
                    n_chains + 0.75,
                    row_index,
                    str(degree),
                    ha="center",
                    va="center",
                    fontsize=CELL_FONT_SIZE,
                    color="#111111",
                )
            ax_matrix.set_xlim(-0.5, n_chains + 1.4)
            ax_matrix.set_ylim(n_models - 0.5, -1.85)
            ax_matrix.set_yticks(np.arange(n_models), part_codes, fontsize=TICK_FONT_SIZE)
            ax_matrix.set_xticks(np.arange(n_chains), matrix_labels, rotation=90, fontsize=TICK_FONT_SIZE)
            ax_matrix.tick_params(axis="y", labelsize=TICK_FONT_SIZE, length=0, pad=1.0)
            ax_matrix.tick_params(axis="x", labelsize=TICK_FONT_SIZE, length=2, pad=1.0)
            for spine in ax_matrix.spines.values():
                spine.set_visible(False)
            ax_matrix.text(
                (n_chains - 1) / 2.0,
                -1.15,
                part_title,
                ha="center",
                va="center",
                fontsize=TICK_FONT_SIZE,
                fontweight="bold",
                color="#111111",
            )
            ax_matrix.text(
                n_chains + 0.75,
                -1.15,
                "deg",
                ha="center",
                va="center",
                fontsize=TICK_FONT_SIZE,
                fontweight="bold",
                color="#111111",
            )

        written = _save_figure_formats(
            figure, out_dir, INTEROP_FILENAME, formats=formats, dpi=dpi
        )
        plt.close(figure)
    return written


def build_summary_figures(
    out_dir: Path | str,
    *,
    root: Path | str | None = None,
    dpi: int = DEFAULT_DPI,
    verbose: bool = False,
    formats: list[str] | tuple[str, ...] | str | None = None,
) -> list[Path]:
    """Build dashboard, corpus map, and (when available) interop summary figures."""
    fmt_tuple = parse_formats(formats)
    root_path = _resolve_root(root)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    records = collect_summary_records(root_path)
    version_info = _versions(root_path)
    written: list[Path] = []

    dashboard = _build_dashboard(records, version_info, out, dpi, fmt_tuple)
    written.extend(dashboard)
    corpus_map = _build_corpus_map(records, version_info, out, dpi, fmt_tuple)
    written.extend(corpus_map)
    interop = _build_interop_figure(root_path, out, dpi, version_info, fmt_tuple)
    if interop is not None:
        written.extend(interop)
    elif verbose:
        print(f"skipped {INTEROP_FILENAME}: evidence/interop_results.json missing or empty")
    if verbose:
        for path in written:
            print(f"wrote {path}")
    return written


# ---------------------------------------------------------------------------
# Builder orchestration and CLI
# ---------------------------------------------------------------------------


def build_all(
    codes: list[str] | str | None = None,
    out_dir: Path | str | None = None,
    *,
    root: Path | str | None = None,
    dpi: int = DEFAULT_DPI,
    skip_summary: bool = False,
    verbose: bool = False,
    formats: list[str] | tuple[str, ...] | str | None = None,
) -> dict[str, list[Any]]:
    """Build requested per-model figures plus summary figures; collect errors."""
    root_path = _resolve_root(root)
    out = Path(out_dir) if out_dir is not None else root_path / "manuscript" / "figures"
    fmt_tuple = parse_formats(formats)
    resolved = resolve_codes(codes, root_path)
    written: list[Path] = []
    errors: list[str] = []
    for code in resolved:
        try:
            paths = build_model_figure(
                code, out, root=root_path, dpi=dpi, formats=fmt_tuple
            )
            written.extend(paths)
            if verbose:
                for path in paths:
                    print(f"wrote {path}")
        except Exception as exc:  # noqa: BLE001 - report and continue over the corpus
            errors.append(f"{code}: {exc}")
            if verbose:
                print(f"failed {code}: {exc}", file=sys.stderr)
    if not skip_summary:
        try:
            summary_paths = build_summary_figures(
                out, root=root_path, dpi=dpi, verbose=verbose, formats=fmt_tuple
            )
            written.extend(summary_paths)
        except Exception as exc:  # noqa: BLE001 - report summary failure in CLI result
            errors.append(f"summary: {exc}")
            if verbose:
                print(f"failed summary: {exc}", file=sys.stderr)
    return {"written": written, "errors": errors}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--codes",
        "-c",
        action="append",
        help="Comma-separated model codes, e.g. M01,M02 (default: all 46)",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=None,
        help="Output directory (default: <repo>/manuscript/figures)",
    )
    parser.add_argument(
        "--dpi",
        type=int,
        default=DEFAULT_DPI,
        help=f"Figure resolution in dots per inch (default: {DEFAULT_DPI})",
    )
    parser.add_argument(
        "--formats",
        default=",".join(DEFAULT_FORMATS),
        help="Comma-separated output formats, subset of png,pdf (default: png,pdf)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify that expected figures exist, are non-empty, and have valid headers; exit nonzero otherwise",
    )
    parser.add_argument(
        "--skip-summary",
        action="store_true",
        help="Skip dashboard, corpus map, and interoperability summary figures",
    )
    parser.add_argument("--verbose", "-v", action="store_true", help="List files written or skipped")
    parser.add_argument(
        "--root",
        type=Path,
        default=None,
        help="Override repository root (used by tests/fixtures)",
    )
    args = parser.parse_args(argv)
    if args.dpi <= 0:
        parser.error("--dpi must be a positive integer")
    try:
        formats = parse_formats(args.formats)
    except ValueError as exc:
        parser.error(str(exc))

    root_path = _resolve_root(args.root)
    out_dir = Path(args.out_dir) if args.out_dir is not None else root_path / "manuscript" / "figures"
    try:
        codes = resolve_codes(args.codes, root_path)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.check:
        expected = expected_figure_paths(
            codes,
            out_dir,
            root=root_path,
            skip_summary=args.skip_summary,
            formats=formats,
        )
        problems = check_figures(
            codes,
            out_dir,
            root=root_path,
            skip_summary=args.skip_summary,
            formats=formats,
        )
        if problems:
            print(f"CHECK FAILED: {len(problems)} of {len(expected)} expected figures invalid, missing, or empty:")
            for problem in problems:
                print(f"  {problem}")
            return 1
        print(f"CHECK OK: {len(expected)} figures present and valid in {out_dir}")
        return 0

    result = build_all(
        codes=codes,
        out_dir=out_dir,
        root=root_path,
        dpi=args.dpi,
        skip_summary=args.skip_summary,
        verbose=args.verbose,
        formats=formats,
    )
    written = result["written"]
    errors = result["errors"]
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    print(f"Wrote {len(written)} figure(s) to {out_dir}.")
    if args.verbose:
        for path in written:
            print(f"  {path}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
