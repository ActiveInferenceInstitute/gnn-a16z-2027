"""Full-page cover and per-idea graphical abstracts (print-first, evidence-derived).

The graphical abstracts are *plates*, not numbered main figures: the cover plate
opens the PDF (page 1) and the 46 idea plates follow on pages 2-47, one full page
per idea.  Every number, label, matrix, and trajectory is read from the committed
model cards and evidence; nothing is hand-typed or fabricated.

Pure helpers (paths, checks, text wrapping) import without matplotlib.  Rendering
functions import matplotlib/NumPy lazily through :mod:`gnn_a16z_2027.visualize`.
"""

from __future__ import annotations

import math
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
    "Illustrative factored GNN model \u2014 not an empirical forecast or validation."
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


def _wrap_measured(text: Any, max_width_in: float, fontsize: float, weight: str = "normal") -> list[str]:
    """Greedy wrap by measured DejaVu Sans advance width (inches), never splitting words."""
    cleaned = _clean(text)
    if not cleaned:
        return []
    from matplotlib.font_manager import FontProperties
    from matplotlib.textpath import TextToPath

    prop = FontProperties(family="DejaVu Sans", weight=weight, size=fontsize)
    width_engine = TextToPath()

    def width_in(value: str) -> float:
        width_pt, _, _ = width_engine.get_text_width_height_descent(value, prop, ismath=False)
        return float(width_pt) / 72.0

    max_width = max_width_in * 0.97
    lines: list[str] = []
    current = ""
    for word in cleaned.split():
        candidate = word if not current else f"{current} {word}"
        if not current or width_in(candidate) <= max_width:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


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


def _concise_excerpt(text: Any, max_chars: int = 260) -> str:
    """Return whole leading sentence(s) up to max_chars; never truncates mid-sentence."""
    cleaned = _clean(text)
    if not cleaned:
        return ""
    sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\u201c(\[])", cleaned)
    out: list[str] = []
    for sentence in sentences:
        if not out:
            out.append(sentence.strip())
            continue
        candidate = " ".join(out + [sentence.strip()])
        if len(candidate) <= max_chars:
            out.append(sentence.strip())
        else:
            break
    return " ".join(out).strip()


def _obs_mutual_info(A: list[list[float]], D: list[float]) -> float:
    """Mutual information I(S;O) in nats when S~D and O|S~A[o,s]."""
    n_obs = len(A)
    n_states = len(D)
    q_o = [sum(float(A[o][s]) * float(D[s]) for s in range(n_states)) for o in range(n_obs)]
    total = 0.0
    for o in range(n_obs):
        if q_o[o] <= 0.0:
            continue
        for s in range(n_states):
            a = float(A[o][s])
            if a <= 0.0 or float(D[s]) <= 0.0:
                continue
            total += float(D[s]) * a * math.log(a / q_o[o])
    return max(0.0, total)


def _mean_self_transition(B: list[list[list[float]]]) -> float:
    n_actions = len(B)
    n_states = len(B[0]) if n_actions else 0
    if n_actions <= 0 or n_states <= 0:
        return 0.0
    return sum(float(B[u][s][s]) for u in range(n_actions) for s in range(n_states)) / float(n_actions * n_states)


def _corpus_ranks(active_models: dict[str, Any], code: str) -> dict[str, Any]:
    """Ranks (1 = best) among the 46 models for selected performance metrics."""
    metric_spec = {
        "H": ("action_entropy_normalized", True),
        "IG": ("mean_chosen_info_gain", True),
        "PG": ("preference_gain", True),
        "EU": ("mean_chosen_expected_utility", True),
        "share": ("max_action_share", False),
    }
    entries = [entry for entry in active_models.values() if isinstance(entry, dict)]
    ranks: dict[str, Any] = {}
    for label, (key, higher_better) in metric_spec.items():
        values = []
        for entry in entries:
            try:
                value = float(entry[key])
            except (KeyError, TypeError, ValueError):
                continue
            if math.isfinite(value):
                values.append((str(entry.get("code", "")), value))
        current = next((value for model_code, value in values if model_code == code), None)
        if current is None:
            ranks[label] = {"rank": None, "total": len(values)}
            continue
        better = sum(1 for _, value in values if (value > current if higher_better else value < current))
        ranks[label] = {"rank": 1 + better, "total": len(values), "value": current}
    return ranks


def _situation_texts(section: dict[str, Any]) -> dict[str, str]:
    model = section.get("gnn_model") if isinstance(section.get("gnn_model"), dict) else {}
    decision_maker = _concise_excerpt(model.get("decision_maker", ""), max_chars=260)
    bottleneck = _concise_excerpt(section.get("bottleneck", ""), max_chars=400)
    tradeoff = _concise_excerpt(model.get("key_tradeoff", ""), max_chars=400)
    if bottleneck and tradeoff:
        if len(bottleneck) <= len(tradeoff):
            tension, label = bottleneck, "BOTTLENECK"
        else:
            tension, label = tradeoff, "KEY TRADEOFF"
    elif bottleneck:
        tension, label = bottleneck, "BOTTLENECK"
    else:
        tension, label = tradeoff, "KEY TRADEOFF"
    return {
        "decision_maker": decision_maker,
        "tension": tension,
        "tension_label": label,
    }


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
    active_summary = _require_json(
        root_path / "evidence" / "active_inference_summary.json",
        "evidence/active_inference_summary.json",
    )
    baseline_summary = _require_json(
        root_path / "evidence" / "baseline_v1_active_inference.json",
        "evidence/baseline_v1_active_inference.json",
    )
    interop = _require_json(root_path / "evidence" / "interop_results.json", "evidence/interop_results.json")
    try:
        multiseed = robustness["multiseed"]["models"][code]
        seeds = robustness["multiseed"].get("seeds", [0, 1, 2, 3, 4])
        conditions = robustness["sensitivity"]["conditions"]
        condition_status: dict[str, bool] = {}
        condition_details: dict[str, dict[str, Any]] = {}
        for name, cond in conditions.items():
            if not (isinstance(cond, dict) and code in (cond.get("models") or {})):
                continue
            entry = cond["models"][code]
            checks = entry.get("checks") if isinstance(entry.get("checks"), dict) else {}
            gates_passed = entry.get("gates_passed")
            if not isinstance(gates_passed, int):
                gates_passed = sum(1 for key in ("distinct_actions", "max_action_share", "preference_gain", "efe_recomputed") if checks.get(key))
            passed = bool(entry.get("thresholds_passed"))
            condition_status[str(name)] = passed
            condition_details[str(name)] = {
                "passed": passed,
                "gates_passed": int(gates_passed),
                "checks_lost": [str(x) for x in (entry.get("checks_lost") or [])],
                "preference_gain": float(entry.get("preference_gain", 0.0)),
                "action_entropy_normalized": float(entry.get("action_entropy_normalized", 0.0)),
                "max_action_share": float(entry.get("max_action_share", 0.0)),
                "distinct_actions": int(entry.get("distinct_actions", 0)),
            }
    except (KeyError, TypeError) as exc:
        raise ValueError(f"robustness summary missing entry for {code}: {exc}") from exc
    try:
        state_entry = state["models"][code]
        norm_entry = normalized["models"][code]
        norm_v2 = norm_entry["v2"]
        norm_v1 = norm_entry["v1"]
    except (KeyError, TypeError) as exc:
        raise ValueError(f"state/normalized evidence missing entry for {code}: {exc}") from exc
    try:
        active_entry = active_summary["models"][code]
        active_models = active_summary["models"]
        baseline_metrics = dict(baseline_summary["models"][code])
    except (KeyError, TypeError) as exc:
        raise ValueError(f"active/baseline summary missing entry for {code}: {exc}") from exc
    seeds_detail: list[dict[str, Any]] = []
    metrics_by_seed = multiseed.get("metrics_by_seed") if isinstance(multiseed.get("metrics_by_seed"), dict) else {}
    for seed_key in sorted(metrics_by_seed, key=lambda x: int(x)):
        entry = metrics_by_seed[seed_key]
        if not isinstance(entry, dict):
            continue
        seeds_detail.append(
            {
                "seed": int(seed_key),
                "distinct_actions": int(entry.get("distinct_actions", 0)),
                "action_entropy_normalized": float(entry.get("action_entropy_normalized", 0.0)),
                "max_action_share": float(entry.get("max_action_share", 0.0)),
                "preference_gain": float(entry.get("preference_gain", 0.0)),
                "passed": bool(entry.get("thresholds_passed")),
            }
        )
    interop_chains = [
        chain
        for chain in interop.get("chains", [])
        if isinstance(chain, dict) and code in (chain.get("sequence") or [])
    ]
    interoperability = section.get("interoperability") if isinstance(section.get("interoperability"), dict) else {}
    situation = _situation_texts(section)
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
        "normalized_v1": norm_v1,
        "normalized_v2": norm_v2,
        "multiseed": multiseed,
        "seeds_detail": seeds_detail,
        "seeds_total": len(seeds),
        "active_entry": active_entry,
        "baseline_metrics": baseline_metrics,
        "corpus_ranks": _corpus_ranks(active_models, code),
        "sensitivity_status": condition_status,
        "sensitivity_details": condition_details,
        "sensitivity_passed": sum(1 for ok in condition_status.values() if ok),
        "sensitivity_total": len(condition_status),
        "failed_conditions": sorted(name for name, ok in condition_status.items() if not ok and name != "baseline"),
        "interop_chains": [str(chain.get("id", "")) for chain in interop_chains],
        "interop_section_chains": sum(1 for chain in interop_chains if chain.get("kind") == "section_loop"),
        "interop_spanning_chains": sum(1 for chain in interop_chains if chain.get("kind") == "spanning_loop"),
        "ports_consumed": len(interoperability.get("consumes") or []),
        "ports_exposed": len(interoperability.get("exposes") or []),
        "situation": situation,
        "matrix_stats": {
            "obs_mutual_info": _obs_mutual_info(base["A"], base["D"]),
            "mean_self_transition": _mean_self_transition(base["B"]),
            "c_range": max(float(x) for x in base["C"]) - min(float(x) for x in base["C"]),
        },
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
        if not (isinstance(counts_list, list) and len(counts_list) >= 2):
            raise ValueError(f"invalid action counts for {code}")
        n_actions = int(entry.get("num_actions") or len(counts_list))
        tiles.append(
            {
                "code": code,
                "number": int(idea.get("number", 0)),
                "section": str(idea.get("section", "")),
                "color": group_colors.get(str(idea.get("section", "")), SECTION_COLORS[0]),
                "action_counts": [int(x) for x in counts_list],
                "n_actions": n_actions,
                "distinct_actions": int(entry.get("distinct_actions", sum(1 for x in counts_list if x > 0))),
                "action_entropy": float(entry.get("action_entropy_normalized", 0.0)),
            }
        )
    bib_path = root_path / "manuscript" / "references.bib"
    n_references = 0
    if bib_path.exists():
        n_references = len(re.findall(r"^@\w+\s*\{", bib_path.read_text(encoding="utf-8"), flags=re.M))
    publication_path = root_path / "manuscript" / "publication.json"
    publication: dict[str, Any] = {}
    if publication_path.exists():
        try:
            loaded_publication = load_json_strict(publication_path)
        except Exception:  # noqa: BLE001
            loaded_publication = {}
        if isinstance(loaded_publication, dict):
            publication = loaded_publication
    # Example model (M01) for the cover anatomy / state-space matrix exhibit.
    example_idea = next((item for item in ideas if item.get("code") == "M01"), ideas[0])
    example_base = load_model_data(str(example_idea["code"]), root=root_path)
    example_section = load_yaml(_section_path(root_path, example_idea))
    example_model = example_section.get("gnn_model") if isinstance(example_section, dict) else {}
    example = {
        "code": str(example_idea["code"]),
        "name": str(example_base.get("model_name") or example_idea.get("planned_model_name") or "M01"),
        "decision_maker": _concise_excerpt((example_model or {}).get("decision_maker", ""), max_chars=260),
        "A": example_base["A"],
        "B": example_base["B"],
        "C": example_base["C"],
        "D": example_base["D"],
        "E": example_base["E"],
        "labels": example_base["labels"],
        "factorization": example_base.get("factorization") or {},
        "n_actions": len(example_base["E"]),
    }
    return {
        "root": root_path,
        "ideas": ideas,
        "example": example,
        "n_references": n_references,
        "publication": publication,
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
    n_actions = int(metrics.get("num_actions") or len(data.get("E") or []) or 3)
    try:
        action_counts = [int(x) for x in metrics.get("action_counts", [0] * n_actions)]
    except (TypeError, ValueError):
        action_counts = [0] * n_actions
    grid_counts = data["state"].get("optimal_action_counts") or [0] * n_actions
    try:
        grid_counts = [int(x) for x in grid_counts]
    except (TypeError, ValueError):
        grid_counts = [0] * n_actions
    worked_t0 = data["worked"].get("t0") if isinstance(data["worked"], dict) else {}
    t0_actions = worked_t0.get("actions") if isinstance(worked_t0, dict) else []
    if not isinstance(t0_actions, list) or len(t0_actions) < 2:
        raise ValueError(f"worked example actions missing for {data['code']}")
    selected_idx = int(worked_t0.get("selected_action_index", 0))
    selected_action = next((row for row in t0_actions if int(row.get("index", -1)) == selected_idx), t0_actions[0])
    policy_probs = [float(row.get("policy_probability", 0.0)) for row in t0_actions]
    n_actions = len(policy_probs) if policy_probs else n_actions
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
        "n_actions": n_actions,
        "n_states": len(data["D"]),
        "n_obs": len(data["C"]),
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
    sub = content.subgridspec(2, 1, height_ratios=[0.42, 0.58], hspace=0.36)
    ax = figure.add_subplot(sub[0])
    probs = facts["policy_probs"]
    selected = facts["selected_idx"]
    positions = np.arange(len(probs))
    colors = [ACTION_COLORS[i % len(ACTION_COLORS)] for i in range(len(probs))]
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
    ax.set_yticks(positions, [f"u{i}" for i in range(len(probs))], fontsize=7.0)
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
        f"seed-0 counts {'/'.join(str(x) for x in counts)} \u00b7 grid opt {'/'.join(str(x) for x in grid)}",
        f"seeds {facts['seeds_passed']}/{facts['seeds_total']} \u00b7 sensitivity {facts['sensitivity_passed']}/{facts['sensitivity_total']} \u00b7 PG {_fmt_signed(facts['preference_gain'])}",
    ]
    y_positions = [0.88, 0.62, 0.37, 0.12]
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


SENSITIVITY_ORDER = (
    "baseline",
    "c_scale_0.5",
    "c_scale_1.5",
    "b_mix_uniform_0.2",
    "a_mix_uniform_0.2",
    "d_mix_uniform_0.3",
    "gamma_8",
    "gamma_32",
)
SENSITIVITY_LABELS = {
    "baseline": "base",
    "c_scale_0.5": "C\u00d70.5",
    "c_scale_1.5": "C\u00d71.5",
    "b_mix_uniform_0.2": "B mix",
    "a_mix_uniform_0.2": "A mix",
    "d_mix_uniform_0.3": "D mix",
    "gamma_8": "\u03b3=8",
    "gamma_32": "\u03b3=32",
}


def _rank_text(entry: Any) -> str:
    if not isinstance(entry, dict) or not isinstance(entry.get("rank"), int):
        return "\u2013"
    return str(entry["rank"])


def _draw_benchmark_band(
    figure: Any,
    width: float,
    height: float,
    top: float,
    band_h: float,
    data: dict[str, Any],
    facts: dict[str, Any],
    patches: Any,
) -> None:
    """Full-width benchmark/performance/state-space band above the vocabulary."""
    metrics = data["metrics"]
    baseline = data["baseline_metrics"]
    norm1 = data["normalized_v1"]
    norm2 = data["normalized_v2"]
    state = data["state"]
    stats = data["matrix_stats"]
    ranks = data.get("corpus_ranks") or {}
    seeds_detail = data.get("seeds_detail") or []
    sens = data.get("sensitivity_details") or {}
    worked_t0 = (data.get("worked") or {}).get("t0") or {}
    max_q = max(facts["policy_probs"]) if facts["policy_probs"] else 0.0
    min_pg_seed = min((d["preference_gain"] for d in seeds_detail), default=float(metrics.get("preference_gain", 0.0)))
    seed_actions = ",".join(str(d["distinct_actions"]) for d in seeds_detail) or "n/a"
    grid_counts = facts["grid_counts"]
    n_actions = int(metrics.get("num_actions") or len(data.get("E") or []) or 3)
    best_ig = state.get("best_ig_action_counts") or [0] * n_actions
    simplex_h = float(state.get("simplex_action_entropy_normalized", 0.0))
    sens_values = [sens[name] for name in SENSITIVITY_ORDER if name in sens]
    sens_pass = sum(1 for item in sens_values if item.get("passed"))
    sens_total = len(sens_values)
    min_pg_sens = min((float(item.get("preference_gain", 0.0)) for item in sens_values), default=0.0)
    min_pg_name = ""
    for name in SENSITIVITY_ORDER:
        item = sens.get(name)
        if item and abs(float(item.get("preference_gain", 0.0)) - min_pg_sens) <= 1e-12:
            min_pg_name = SENSITIVITY_LABELS.get(name, name)
            break
    n_chains = len(data.get("interop_chains") or [])
    dq_err = worked_t0.get("max_abs_policy_probability_error")
    efe_err = metrics.get("efe_recomputation_max_abs_error")
    c_range = stats["c_range"]
    D = data["D"]
    E = data["E"]
    obs_mi = stats["obs_mutual_info"]
    self_tr = stats["mean_self_transition"]
    T = int(metrics.get("timesteps", data.get("simulation", {}).get("num_timesteps", 0)) or 0)
    gamma = float(data.get("gamma", 16.0))
    crit = facts["criteria_met"]
    distinct = facts["distinct_actions"]
    H = float(metrics.get("action_entropy_normalized", 0.0))
    share = float(metrics.get("max_action_share", 0.0))
    pg = float(metrics.get("preference_gain", 0.0))
    eu = float(metrics.get("mean_chosen_expected_utility", 0.0))
    ig = float(metrics.get("mean_chosen_info_gain", 0.0))
    h1 = float(baseline.get("action_entropy_normalized", 0.0))
    s1 = float(baseline.get("max_action_share", 1.0))
    ig1 = float(baseline.get("mean_chosen_info_gain", 0.0))
    p1 = float(norm1.get("preference_gain_normalized", 0.0))
    p2 = float(norm2.get("preference_gain_normalized", 0.0))
    q1 = float(norm1.get("chosen_eu_quantile", 0.0))
    q2 = float(norm2.get("chosen_eu_quantile", 0.0))

    left_x, left_w = 0.10, 2.55
    mid_x, mid_w = 2.71, 1.58
    right_x, right_w = 4.35, 1.65
    for bx, bw, fill in (
        (left_x, left_w, "#F6FAFE"),
        (mid_x, mid_w, "#F5FBF7"),
        (right_x, right_w, "#FAF7FD"),
    ):
        _box_top(
            figure,
            width,
            height,
            bx,
            top,
            bw,
            band_h,
            face=fill,
            edge=BOX_EDGE,
            lw=0.55,
            radius=0.008,
            patches=patches,
        )

    # ---- Left: performance benchmarks (seed 0, multi-seed, simplex, baseline, ranks).
    lx = left_x + 0.065
    _text_top(
        figure,
        width,
        height,
        lx,
        top + 0.040,
        "PERFORMANCE BENCHMARK",
        fontsize=7.2,
        fontweight="bold",
        color=ACCENT,
    )
    lines = [
        f"Seed 0: {crit}/4 criteria \u00b7 {distinct}/{n_actions} actions \u00b7 H {H:.2f}",
        f"share {share:.2f} \u00b7 PG {_fmt_signed(pg)} \u00b7 EU {_fmt_signed(eu)} \u00b7 IG {_fmt_signed(ig)}",
        f"Seeds 0-4: {facts['seeds_passed']}/{facts['seeds_total']} \u00b7 acts {seed_actions} \u00b7 minPG {_fmt_signed(min_pg_seed)}",
        f"Simplex 231: {facts['n_optimal_actions']}/{n_actions} opt {'/'.join(str(x) for x in grid_counts)} \u00b7 H {simplex_h:.2f}",
        f"v1\u2192v3: H {h1:.2f}\u2192{H:.2f} \u00b7 share {s1:.2f}\u2192{share:.2f}",
        f"IG {ig1:.2f}\u2192{ig:.2f} \u00b7 PGn {p1:.2f}\u2192{p2:.2f} \u00b7 EUq {q1:.2f}\u2192{q2:.2f}",
        f"Rank/46: H {_rank_text(ranks.get('H'))} \u00b7 sh {_rank_text(ranks.get('share'))} \u00b7 "
        f"IG {_rank_text(ranks.get('IG'))} \u00b7 PG {_rank_text(ranks.get('PG'))} \u00b7 EU {_rank_text(ranks.get('EU'))}",
        f"t=0 q={max_q:.2f} \u00b7 EFE err {_sci(efe_err)} \u00b7 |\u0394q| {_sci(dq_err)}",
    ]
    for idx, line in enumerate(lines):
        _text_top(
            figure,
            width,
            height,
            lx,
            top + 0.135 + idx * 0.075,
            line,
            fontsize=7.0,
            color=INK,
        )

    # ---- Middle: sensitivity screen (8 conditions as pass/fail cells).
    mx = mid_x + 0.06
    _text_top(
        figure,
        width,
        height,
        mx,
        top + 0.040,
        "SENSITIVITY SCREEN (8)",
        fontsize=7.2,
        fontweight="bold",
        color=ACCENT,
    )
    cell_gap = 0.022
    cell_w = (mid_w - 0.12 - 3 * cell_gap) / 4.0
    cell_h = 0.24
    cells_top = top + 0.135
    for idx, name in enumerate(SENSITIVITY_ORDER):
        item = sens.get(name)
        if not item:
            continue
        row, col = divmod(idx, 4)
        cx = mx + col * (cell_w + cell_gap)
        cy = cells_top + row * (cell_h + 0.022)
        passed = bool(item.get("passed"))
        fill = "#E4F2E8" if passed else "#F9E5E5"
        edge = "#2C7A4B" if passed else "#B00020"
        _box_top(
            figure,
            width,
            height,
            cx,
            cy,
            cell_w,
            cell_h,
            face=fill,
            edge=edge,
            lw=0.55,
            radius=0.006,
            patches=patches,
        )
        _text_top(
            figure,
            width,
            height,
            cx + cell_w / 2.0,
            cy + 0.030,
            SENSITIVITY_LABELS.get(name, name[:7]),
            fontsize=7.0,
            color=INK,
            ha="center",
        )
        mark = "\u2713" if passed else "\u2717"
        _text_top(
            figure,
            width,
            height,
            cx + cell_w / 2.0,
            cy + 0.135,
            f"{int(item.get('gates_passed', 0))}/4 {mark}",
            fontsize=7.0,
            color=edge,
            ha="center",
            fontweight="bold",
        )
    summary = f"{sens_pass}/{sens_total} pass \u00b7 minPG {_fmt_signed(min_pg_sens)} ({min_pg_name})"
    if len(summary) > 33:
        summary = f"{sens_pass}/{sens_total} pass \u00b7 minPG {_fmt_signed(min_pg_sens)}"
    _text_top(
        figure,
        width,
        height,
        mx,
        top + 0.700,
        summary,
        fontsize=7.0,
        color=INK,
    )

    # ---- Right: state-space facts, grid distribution, and interop context.
    rx = right_x + 0.06
    _text_top(
        figure,
        width,
        height,
        rx,
        top + 0.040,
        "STATE SPACE & CONTEXT",
        fontsize=7.2,
        fontweight="bold",
        color=ACCENT,
    )
    factorization = data.get("factorization") if isinstance(data.get("factorization"), dict) else {}
    n_factors = int(factorization.get("num_factors") or len(factorization.get("state_factors") or []) or 0)
    n_modalities = int(factorization.get("num_modalities") or len(factorization.get("observation_modalities") or []) or 0)
    shape_text = f"{n_factors}f/{n_modalities}m \u00b7 {facts['n_states']}\u00d7{facts['n_obs']}\u00d7{n_actions} \u00b7 T={T}"
    right_lines = [
        shape_text,
        f"\u03b3={gamma:.0f} \u00b7 C range {c_range:.2f}",
        f"D max {max(D):.2f} \u00b7 min {min(D):.2f}",
        f"E max {max(E):.2f} \u00b7 min {min(E):.2f}",
        f"I(O;S) {obs_mi:.2f} nats \u00b7 self {self_tr:.2f}",
        f"Best-IG {'/'.join(str(x) for x in best_ig)} \u00b7 ties {int(state.get('tie_points', 0))}",
        f"Interop {n_chains} chain(s) \u00b7 {data.get('ports_consumed', 0)}\u2192{data.get('ports_exposed', 0)} ports",
    ]
    for idx, line in enumerate(right_lines):
        _text_top(
            figure,
            width,
            height,
            rx,
            top + 0.135 + idx * 0.075,
            line,
            fontsize=7.0,
            color=INK,
        )
    # Stacked grid-optimal action-share bar (231-point simplex).
    bar_x = rx
    bar_top = top + 0.700
    bar_w = right_w - 0.12
    bar_h = 0.050
    total = sum(int(x) for x in grid_counts) or 1
    cursor = bar_x
    figure.add_artist(
        patches.Rectangle(
            (_fx(bar_x, width), _fy_top(bar_top + bar_h, height)),
            bar_w / width,
            bar_h / height,
            facecolor="#E8EDF3",
            edgecolor="#B8C4D2",
            linewidth=0.3,
            transform=figure.transFigure,
            zorder=2,
            clip_on=False,
        )
    )
    for action_idx, count in enumerate(grid_counts):
        if int(count) <= 0:
            continue
        seg_w = bar_w * int(count) / total
        figure.add_artist(
            patches.Rectangle(
                (_fx(cursor, width), _fy_top(bar_top + bar_h, height)),
                seg_w / width,
                bar_h / height,
                facecolor=ACTION_COLORS[action_idx % len(ACTION_COLORS)],
                edgecolor="white",
                linewidth=0.25,
                transform=figure.transFigure,
                zorder=3,
                clip_on=False,
            )
        )
        cursor += seg_w


def _vocab_columns(data: dict[str, Any]) -> list[tuple[str, list[tuple[str, str]], tuple[str, ...]]]:
    section = data.get("section_data") or {}
    model = section.get("gnn_model") if isinstance(section, dict) else None
    if not isinstance(model, dict):
        model = {}
    labels = data["labels"]

    def factors(key: str) -> list[dict[str, Any]]:
        raw = model.get(key)
        if not isinstance(raw, list):
            return []
        return [item for item in raw if isinstance(item, dict)]

    state_factors = factors("hidden_states")
    obs_modalities = factors("observations")
    actions_raw = factors("actions")
    if state_factors and all(isinstance(item.get("levels"), list) for item in state_factors):
        state_rows = [
            (str(item.get("gnn_name") or f"s{i}"), str(item.get("name") or ""))
            for i, item in enumerate(state_factors)
        ]
        state_detail = [
            (str(item.get("gnn_name") or f"s{i}"), " / ".join(str(x) for x in item.get("levels") or []))
            for i, item in enumerate(state_factors)
        ]
        state_title = f"HIDDEN STATE FACTORS ({len(state_factors)})"
        state_rows = state_detail
    else:
        state_rows = [(f"s{i}", str(name)) for i, name in enumerate(labels["states"])]
        state_title = f"HIDDEN STATES (s0\u2013s{max(0, len(state_rows) - 1)})"
    if obs_modalities and all(isinstance(item.get("levels"), list) for item in obs_modalities):
        obs_rows = [
            (str(item.get("gnn_name") or f"o{i}"), " / ".join(str(x) for x in item.get("levels") or []))
            for i, item in enumerate(obs_modalities)
        ]
        obs_title = f"OBSERVATION MODALITIES ({len(obs_modalities)})"
    else:
        obs_rows = [(f"o{i}", str(name)) for i, name in enumerate(labels["observations"])]
        obs_title = f"OBSERVATIONS (o0\u2013o{max(0, len(obs_rows) - 1)})"
    action_rows = [(f"u{i}", f"{a.get('name', '')}") for i, a in enumerate(actions_raw)] if actions_raw else [
        (f"u{i}", str(name)) for i, name in enumerate(labels["actions"])
    ]
    action_title = f"ACTIONS ({len(action_rows)})"
    return [
        (state_title, state_rows, STATE_COLORS),
        (obs_title, obs_rows, OBS_COLORS),
        (action_title, action_rows, ACTION_COLORS),
    ]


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
    columns = _vocab_columns(data)
    max_items = max((len(items) for _, items, _ in columns), default=3)
    x_positions = [0.10, 2.28, 4.48]
    col_widths = [2.15, 2.15, 1.50]
    vocab_heading_top = height - 1.39
    items_top = vocab_heading_top + 0.115
    line_h = 0.084 if max_items <= 6 else 0.072
    item_gap = 0.004 if max_items <= 6 else 0.004
    max_bottom = items_top
    for x_in, col_w, (title, items, palette) in zip(x_positions, col_widths, columns, strict=True):
        _text_top(figure, width, height, x_in, vocab_heading_top, title, fontsize=7.0, fontweight="bold", color=ACCENT)
        y_cursor = items_top
        for idx, (code, name) in enumerate(items):
            swatch = patches.Rectangle(
                (_fx(x_in, width), _fy_top(y_cursor + 0.072, height)),
                0.070 / width,
                0.070 / height,
                facecolor=palette[idx % len(palette)],
                edgecolor="#333333",
                linewidth=0.35,
                transform=figure.transFigure,
                zorder=2,
                clip_on=False,
            )
            figure.add_artist(swatch)
            label_text = f"{code}  {name}"
            wrapped = _wrap_measured(label_text, col_w, VOCAB_FONT, weight="bold")
            if len(wrapped) > 2:
                # Keep the graphical-abstract vocabulary to at most two lines per
                # item by trimming the trailing level list with an ellipsis.
                text = label_text
                while len(text) > len(code) + 4:
                    candidate = text[:-1].rstrip(" /") + "\u2026"
                    wrapped = _wrap_measured(candidate, col_w, VOCAB_FONT, weight="bold")
                    if len(wrapped) <= 2:
                        label_text = candidate
                        break
                    text = text[:-1]
                else:
                    wrapped = _wrap_measured(label_text, col_w, VOCAB_FONT, weight="bold")
            else:
                label_text = label_text
            for line_idx, line in enumerate(wrapped):
                _text_top(
                    figure,
                    width,
                    height,
                    x_in + 0.095,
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
    """Draw divider, benchmark band, vocabulary legend, and provenance footer."""
    divider_top = height - 2.30
    figure.add_artist(_line(figure, width, height, (0.10, divider_top), (width - 0.10, divider_top)))
    band_top = height - 2.25
    _draw_benchmark_band(figure, width, height, band_top, 0.82, data, facts, patches)
    vocab_bottom = _draw_vocabulary_columns(figure, width, height, data, patches)
    how_to = (
        "Reading: A joint likelihood \u00b7 B action-conditioned joint dynamics \u00b7 C log-pref, D prior, E habit \u00b7 "
        "D beliefs + strips \u00b7 E EU/IG + max q(\u03c0) \u00b7 F decision. H entropy, sh share, PG gain, opt grid-optimal."
    )
    commit = data.get("gnn_commit", "unknown")
    provenance = (
        f"{COMMENT} Evidence: evidence/models/{data['code']}/ \u00b7 GNN {data['gnn_version']} "
        f"({commit}) \u00b7 PyMDP {data['pymdp_version']} \u00b7 Model: "
        f"\u00a73.{8 + int(data['number'])} / ideas/{data['code']}_{data['slug']}/."
    )
    blocks: list[tuple[list[str], str]] = [
        (_wrap_measured(how_to, 5.90, READING_FONT), MUTED),
        (_wrap_measured(provenance, 5.90, READING_FONT), MUTED),
    ]
    line_h = 0.084
    block_gap = 0.004
    total_height = sum(len(lines) * line_h for lines, _ in blocks) + block_gap * (len(blocks) - 1)
    bottom_margin = 0.025
    start_top = max(vocab_bottom + 0.016, height - bottom_margin - total_height)
    if start_top + total_height > height - 0.025:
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
        # Two-column front panel: idea in brief (left) + decision situation (right).
        box_x = 0.11
        box_w = width - 0.22
        box_pad = 0.13
        col_gap = 0.16
        usable = box_w - 2 * box_pad - col_gap
        left_col_w = usable * 0.48
        right_col_w = usable * 0.52
        left_x = box_x + box_pad
        right_x = left_x + left_col_w + col_gap
        box_top = y_cursor + 0.035
        idea_font = 8.0
        idea_lines: list[str] = []
        idea_line_h = idea_font * 1.16 / 72.0
        while idea_font >= IDEA_FONT_MIN - 1e-9:
            idea_lines = _wrap_measured(thesis, left_col_w, idea_font)
            idea_line_h = idea_font * 1.16 / 72.0
            if len(idea_lines) <= 7:
                break
            idea_font = round(idea_font - 0.2, 2)
        idea_font = max(idea_font, IDEA_FONT_MIN)
        idea_line_h = idea_font * 1.16 / 72.0
        situation = data.get("situation") or {}
        dm_text = situation.get("decision_maker") or "\u2014"
        tension_text = situation.get("tension") or "\u2014"
        tension_label = situation.get("tension_label") or "KEY TRADEOFF"
        right_font = 7.0
        dm_lines = _wrap_measured(dm_text, right_col_w, right_font)
        tension_lines = _wrap_measured(tension_text, right_col_w, right_font)
        right_line_h = 0.090
        left_body_end = 0.195 + len(idea_lines) * idea_line_h
        right_who_label = 0.190
        right_dm_start = right_who_label + 0.090
        right_tension_label = right_dm_start + len(dm_lines) * right_line_h + 0.022
        right_tension_start = right_tension_label + 0.090
        right_body_end = right_tension_start + len(tension_lines) * right_line_h
        box_h = max(left_body_end, right_body_end) + 0.050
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
        divider_x = right_x - col_gap / 2.0
        figure.add_artist(
            _line(figure, width, height, (divider_x, box_top + 0.075), (divider_x, box_top + box_h - 0.065))
        )
        _text_top(
            figure,
            width,
            height,
            left_x,
            box_top + 0.055,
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
                left_x,
                box_top + 0.200 + idx * idea_line_h,
                line,
                fontsize=idea_font,
                color=INK,
            )
        _text_top(
            figure,
            width,
            height,
            right_x,
            box_top + 0.055,
            "DECISION SITUATION",
            fontsize=7.0,
            fontweight="bold",
            color=ACCENT,
        )
        _text_top(
            figure,
            width,
            height,
            right_x,
            box_top + right_who_label,
            "WHO DECIDES",
            fontsize=7.0,
            fontweight="bold",
            color=MUTED,
        )
        for idx, line in enumerate(dm_lines):
            _text_top(
                figure,
                width,
                height,
                right_x,
                box_top + right_dm_start + idx * right_line_h,
                line,
                fontsize=right_font,
                color=INK,
            )
        _text_top(
            figure,
            width,
            height,
            right_x,
            box_top + right_tension_label,
            tension_label,
            fontsize=7.0,
            fontweight="bold",
            color=MUTED,
        )
        for idx, line in enumerate(tension_lines):
            _text_top(
                figure,
                width,
                height,
                right_x,
                box_top + right_tension_start + idx * right_line_h,
                line,
                fontsize=right_font,
                color=INK,
            )
        grid_top_in = height - (box_top + box_h + 0.090)
        grid_bottom_in = 2.60
        grid = figure.add_gridspec(
            3,
            2,
            left=0.078,
            right=0.922,
            top=grid_top_in / height,
            bottom=grid_bottom_in / height,
            hspace=0.24,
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


def _mini_heat_fill(value: float) -> tuple[str, str]:
    """Sequential blue fill + contrast-safe text colour for a 3x3 matrix cell."""
    v = max(0.0, min(1.0, float(value)))
    light = (247.0, 251.0, 255.0)
    dark = (8.0, 48.0, 107.0)
    rgb = tuple(light[i] + (dark[i] - light[i]) * v for i in range(3))
    hex_color = "#{:02X}{:02X}{:02X}".format(*(int(round(c)) for c in rgb))

    def channel(c: float) -> float:
        c = c / 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    lum = 0.2126 * channel(rgb[0]) + 0.7152 * channel(rgb[1]) + 0.0722 * channel(rgb[2])
    contrast_white = 1.05 / (lum + 0.05)
    contrast_black = (lum + 0.05) / 0.05
    return hex_color, "#FFFFFF" if contrast_white > contrast_black else INK


def _draw_mini_matrix(
    figure: Any,
    width: float,
    height: float,
    x: float,
    y_top: float,
    w: float,
    h: float,
    matrix: list[list[float]],
    row_labels: list[str],
    col_labels: list[str],
    patches: Any,
) -> None:
    """Draw a compact annotated 3x3 heatmap in figure (top-origin) coordinates."""
    rows = len(matrix)
    cols = len(matrix[0]) if rows else 0
    if rows == 0 or cols == 0:
        return
    cw = w / cols
    ch = h / rows
    show_numbers = rows <= 6 and cols <= 6
    for r in range(rows):
        for c in range(cols):
            fill, text_color = _mini_heat_fill(matrix[r][c])
            figure.add_artist(
                patches.Rectangle(
                    (_fx(x + c * cw, width), _fy_top(y_top + (r + 1) * ch, height)),
                    cw / width,
                    ch / height,
                    facecolor=fill,
                    edgecolor="#FFFFFF",
                    linewidth=0.35 if not show_numbers else 0.45,
                    transform=figure.transFigure,
                    zorder=2,
                    clip_on=False,
                )
            )
            if not show_numbers:
                continue
            figure.text(
                _fx(x + (c + 0.5) * cw, width),
                _fy_top(y_top + (r + 0.5) * ch, height),
                f"{float(matrix[r][c]):.2f}",
                ha="center",
                va="center",
                fontsize=max(2.8, min(7.0, min(cw, ch) * 72.0 * 0.42)),
                color=text_color,
                transform=figure.transFigure,
                zorder=3,
            )
    row_step = 1 if rows <= 6 else max(1, (rows + 3) // 4)
    col_step = 1 if cols <= 6 else max(1, (cols + 3) // 4)
    row_items = [r for r in range(rows) if r % row_step == 0 or r == rows - 1]
    col_items = [c for c in range(cols) if c % col_step == 0 or c == cols - 1]
    if rows > 6:
        col_items = col_items[:4]
    if cols > 6:
        col_items = col_items[:4]
    row_font = 7.0
    col_font = 7.0
    for r in row_items[:4]:
        label = row_labels[r] if r < len(row_labels) else str(r)
        figure.text(
            _fx(x - 0.018, width),
            _fy_top(y_top + (r + 0.5) * ch, height),
            str(label),
            ha="right",
            va="center",
            fontsize=row_font,
            color=INK,
            transform=figure.transFigure,
        )
    for c in col_items:
        label = col_labels[c] if c < len(col_labels) else str(c)
        figure.text(
            _fx(x + (c + 0.5) * cw, width),
            _fy_top(y_top + h + 0.020, height),
            str(label),
            ha="center",
            va="top",
            fontsize=col_font,
            color=INK,
            transform=figure.transFigure,
        )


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
    mean_distinct = float(active.get("mean_distinct_actions", 0.0))
    entropy = float(active.get("mean_action_entropy_normalized", 0.0))
    base_entropy = float(base.get("mean_action_entropy_normalized", 0.0))
    edges = int(cover["interop_edges"])
    chains = int(interop.get("n_chains", 0))
    return [
        (f"{valid_passed}/{models_total}", "GNN strict + matrix validation"),
        (f"{runs_passed}/{runs_total}", "model-seed runs (0\u20134) pass criteria"),
        (f"{mean_distinct:.2f}", "mean distinct actions at seed 0"),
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
            "Daniel Ari Friedman \u00b7 Active Inference Institute \u00b7 2026-12-25",
            fontsize=8.2,
            color=INK,
        )
        _text_top(
            figure,
            width,
            height,
            0.11,
            1.37,
            "46 illustrative factored categorical POMDPs \u2014 a formal-methods corpus, not a forecast or empirical validation",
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
            ("2 \u00b7 MODEL CARDS", [f"{cover['n_models']} card sections", "2 state factors", "2\u20134 obs + actions", "GNN v1 + model card"]),
            ("3 \u00b7 GNN MODELS", [f"{cover['n_models']} factored POMDPs", "strict GNN checks", "factorized A\u2013E", "custom elements"]),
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

        # Middle band: worked-example anatomy + state-space matrices (left) and
        # benchmark/performance KPIs (right).
        mid_top = 2.70
        mid_h = 2.02
        left_x = 0.11
        left_w = 2.88
        right_x = 3.12
        right_w = width - 0.11 - right_x
        _box_top(figure, width, height, left_x, mid_top, left_w, mid_h, face="#FAFBFD", edge=BOX_EDGE, lw=0.6, radius=0.010, patches=patches)
        example = cover.get("example") or {}
        ex_code = str(example.get("code") or "M01")
        _text_top(
            figure,
            width,
            height,
            left_x + 0.10,
            mid_top + 0.075,
            f"MODEL ANATOMY \u2014 WORKED EXAMPLE {ex_code}",
            fontsize=7.2,
            fontweight="bold",
            color=ACCENT,
        )
        who_lines = _wrap(f"WHO DECIDES: {example.get('decision_maker') or ''}", 51)
        for idx, line in enumerate(who_lines[:4]):
            _text_top(
                figure,
                width,
                height,
                left_x + 0.10,
                mid_top + 0.185 + idx * 0.094,
                line,
                fontsize=7.0,
                color=INK,
            )
        matrix_top = mid_top + 0.72
        matrix_header_top = matrix_top - 0.108
        if example.get("A") and example.get("B"):
            grid_w, grid_h = 0.95, 0.52
            a_x = left_x + 0.48
            b_x = left_x + 1.62
            _text_top(
                figure,
                width,
                height,
                a_x + grid_w / 2.0,
                matrix_header_top,
                "A[o,s] likelihood",
                fontsize=7.0,
                fontweight="bold",
                color=ACCENT,
                ha="center",
            )
            _text_top(
                figure,
                width,
                height,
                b_x + grid_w / 2.0,
                matrix_header_top,
                "B[u0,s\u2032,s] dynamics",
                fontsize=7.0,
                fontweight="bold",
                color=ACCENT,
                ha="center",
            )
            A_ex = example["A"]
            B_ex = example["B"][0]
            obs_labels = [f"o{i}" for i in range(len(A_ex))]
            state_labels = [f"s{i}" for i in range(len(A_ex[0]) if A_ex else 0)]
            b_state_labels = [f"s{i}" for i in range(len(B_ex))]
            _draw_mini_matrix(
                figure,
                width,
                height,
                a_x,
                matrix_top,
                grid_w,
                grid_h,
                A_ex,
                obs_labels or [f"o{i}" for i in range(len(A_ex))],
                state_labels or [f"s{i}" for i in range(len(A_ex[0]) if A_ex else 0)],
                patches,
            )
            _draw_mini_matrix(
                figure,
                width,
                height,
                b_x,
                matrix_top,
                grid_w,
                grid_h,
                [row for row in B_ex],
                b_state_labels,
                state_labels or [f"s{i}" for i in range(len(B_ex[0]) if B_ex else 0)],
                patches,
            )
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
                mid_top + 1.47 + idx * 0.145,
                formula,
                fontsize=7.0,
                color=INK,
            )

        _box_top(figure, width, height, right_x, mid_top, right_w, mid_h, face="#FAFBFD", edge=BOX_EDGE, lw=0.6, radius=0.010, patches=patches)
        _text_top(
            figure,
            width,
            height,
            right_x + 0.10,
            mid_top + 0.085,
            "KEY VERIFIED RESULTS \u00b7 BENCHMARKS",
            fontsize=7.4,
            fontweight="bold",
            color=ACCENT,
        )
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
            "Each tile: model code \u00b7 distinct actions / available \u00b7 seed-0 action share bar (u slices; length = T). Colour = section group.",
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
                f"{tile['distinct_actions']}/{tile.get('n_actions', len(tile['action_counts']))}",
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
                        facecolor=ACTION_COLORS[action_idx % len(ACTION_COLORS)],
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
        publication = cover.get("publication") or {}
        if publication.get("concept_doi") and publication.get("version_doi"):
            doi_line = (
                f"Release {publication.get('version', 'n/a')} ({publication.get('release_date', 'n/a')}) "
                f"\u00b7 Concept DOI {publication['concept_doi']} \u00b7 Version DOI {publication['version_doi']}"
            )
            for line in _wrap(doi_line, 112):
                _text_top(figure, width, height, 0.11, footer_y, line, fontsize=7.0, color=ACCENT)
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
