"""Deterministic, evidence-grounded visualizations for gnn-a16z-2027.

Every figure is rendered from real repository artifacts: the illustrative GNN
matrices in ``evidence/models/<code>/extracted.json`` and the seeded PyMDP
rollout in ``evidence/models/<code>/simulation.json`` (plus ``section.yaml``
labels and ``corpus/ideas.yaml`` identity). Matplotlib and NumPy are imported
lazily inside the plotting functions so that pure-Python helpers and the
non-plotting test suite work in an environment without the visualization stack.

Figures display the mechanics of illustrative 3x3x3 categorical POMDP models;
they are not empirical forecasts.
"""

from __future__ import annotations

import argparse
import json
import math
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

DEFAULT_DPI = 200
MODEL_FIGSIZE = (14.0, 9.5)
DASHBOARD_FIGSIZE = (16.0, 10.0)
CORPUS_MAP_FIGSIZE = (16.0, 13.5)
INTEROP_FIGSIZE = (16.0, 8.5)

DASHBOARD_FILENAME = "fig_active_inference_dashboard.png"
CORPUS_MAP_FILENAME = "fig_corpus_map.png"
INTEROP_FILENAME = "fig_interop_chains.png"

# Okabe-Ito colorblind-friendly qualitative palette.
STATE_COLORS = ("#0072B2", "#E69F00", "#009E73")
OBS_COLORS = ("#CC79A7", "#56B4E9", "#D55E00")
ACTION_COLORS = ("#332288", "#117733", "#AA4499")
EU_COLOR = "#0072B2"
IG_COLOR = "#009E73"
SECTION_PALETTE = ("#0072B2", "#E69F00", "#009E73", "#D55E00", "#CC79A7", "#56B4E9")
KIND_COLORS = {"section_loop": "#0072B2", "spanning_loop": "#D55E00"}

BASE_RC = {
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 10.5,
    "axes.titleweight": "bold",
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    "axes.edgecolor": "#444444",
    "axes.linewidth": 0.8,
    "savefig.bbox": None,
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


def _short_label(text: Any, width: int = 18, max_lines: int = 2) -> str:
    """Wrap a semantic label into a compact multi-line tick label."""
    cleaned = _clean_text(text)
    if not cleaned:
        return ""
    words = cleaned.split(" ")
    lines: list[str] = []
    current = ""
    for word in words:
        if not current:
            current = word
        elif len(current) + 1 + len(word) <= width:
            current = f"{current} {word}"
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        if len(last) >= width:
            last = last[: max(1, width - 1)]
        lines[-1] = f"{last}…"
    return "\n".join(lines)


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


def _text_color(hex_color: str) -> str:
    value = hex_color.lstrip("#")
    if len(value) != 6:
        return "#111111"
    try:
        red = int(value[0:2], 16) / 255.0
        green = int(value[2:4], 16) / 255.0
        blue = int(value[4:6], 16) / 255.0
    except ValueError:
        return "#111111"
    luminance = 0.299 * red + 0.587 * green + 0.114 * blue
    return "#111111" if luminance > 0.62 else "#FFFFFF"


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


def model_figure_path(out_dir: Path | str, code: str) -> Path:
    return Path(out_dir) / "models" / f"{code}.png"


def summary_figure_paths(
    out_dir: Path | str,
    *,
    root: Path | str | None = None,
    skip_summary: bool = False,
) -> list[Path]:
    out = Path(out_dir)
    if skip_summary:
        return []
    paths = [out / DASHBOARD_FILENAME, out / CORPUS_MAP_FILENAME]
    root_path = _resolve_root(root)
    if (root_path / "evidence" / "interop_results.json").exists():
        paths.append(out / INTEROP_FILENAME)
    return paths


def expected_figure_paths(
    codes: list[str] | str | None = None,
    out_dir: Path | str | None = None,
    *,
    root: Path | str | None = None,
    skip_summary: bool = False,
) -> list[Path]:
    root_path = _resolve_root(root)
    out = Path(out_dir) if out_dir is not None else root_path / "manuscript" / "figures"
    resolved = resolve_codes(codes, root_path)
    paths = [model_figure_path(out, code) for code in resolved]
    paths.extend(summary_figure_paths(out, root=root_path, skip_summary=skip_summary))
    return paths


def check_figures(
    codes: list[str] | str | None = None,
    out_dir: Path | str | None = None,
    *,
    root: Path | str | None = None,
    skip_summary: bool = False,
) -> list[str]:
    """Return human-readable problems for missing or empty expected figures."""
    problems: list[str] = []
    for path in expected_figure_paths(codes, out_dir, root=root, skip_summary=skip_summary):
        if not path.exists():
            problems.append(f"missing: {path}")
        elif not path.is_file():
            problems.append(f"not a file: {path}")
        elif path.stat().st_size <= 0:
            problems.append(f"empty: {path}")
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

    def grab(key: str, prefix: str) -> tuple[list[str], list[str]]:
        names: list[str] = []
        meanings: list[str] = []
        raw = gnn_model.get(key)
        if isinstance(raw, list):
            for index in range(3):
                item = raw[index] if index < len(raw) else None
                if isinstance(item, dict):
                    name = item.get("name")
                    names.append(str(name) if name not in (None, "") else f"{prefix}{index}")
                    meanings.append(str(item.get("meaning") or ""))
                elif item not in (None, ""):
                    names.append(str(item))
                    meanings.append("")
                else:
                    names.append(f"{prefix}{index}")
                    meanings.append("")
        else:
            names = [f"{prefix}{index}" for index in range(3)]
            meanings = ["" for _ in range(3)]
        return names, meanings

    state_names, state_meanings = grab("hidden_states", "s")
    obs_names, obs_meanings = grab("observations", "o")
    action_names, action_meanings = grab("actions", "u")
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


def _matrix3(value: Any, name: str) -> list[list[float]]:
    rows = [[float(x) for x in row] for row in value]
    if len(rows) != 3 or any(len(row) != 3 for row in rows):
        raise ValueError(f"{name} must be 3x3")
    return rows


def _tensor3(value: Any, name: str) -> list[list[list[float]]]:
    slices = [[[float(x) for x in row] for row in block] for block in value]
    if len(slices) != 3:
        raise ValueError(f"{name} must have 3 action slices")
    for u, block in enumerate(slices):
        if len(block) != 3 or any(len(row) != 3 for row in block):
            raise ValueError(f"{name}[{u}] must be 3x3")
    return slices


def _vector3(value: Any, name: str) -> list[float]:
    vec = [float(x) for x in value]
    if len(vec) != 3:
        raise ValueError(f"{name} must have length 3")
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
        "A": _matrix3(pick("A_matrix", "A"), "A"),
        "B": _tensor3(pick("B_matrix", "B"), "B"),
        "C": _vector3(pick("C_vector", "C"), "C"),
        "D": _vector3(pick("D_vector", "D"), "D"),
        "E": _vector3(pick("E_vector", "E"), "E"),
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
# Per-model figure
# ---------------------------------------------------------------------------


def _behavior_series(data: dict[str, Any]) -> dict[str, list[float]]:
    """Per-timestep chosen EU, chosen IG, max policy probability, policy entropy."""
    simulation = data.get("simulation") or {}
    actions = [int(a) for a in (simulation.get("actions") or [])]
    beliefs_raw = simulation.get("beliefs") or []
    beliefs: list[list[float]] = []
    for row in beliefs_raw:
        if isinstance(row, (list, tuple)) and len(row) == 3:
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
        if action not in (0, 1, 2):
            continue
        try:
            rows = decompose_efe(A, B, C, beliefs[timestep], gamma=gamma, E=E)
        except (ValueError, KeyError, IndexError):
            break
        chosen = rows[action]
        probs: list[float]
        if timestep < len(policy) and isinstance(policy[timestep], (list, tuple)):
            raw = [max(0.0, float(x)) for x in policy[timestep]]
            if len(raw) == 3 and sum(raw) > 0:
                total = sum(raw)
                probs = [x / total for x in raw]
            else:
                probs = [float(rows[u]["policy_prob"]) for u in range(3)]
        else:
            probs = [float(rows[u]["policy_prob"]) for u in range(3)]
        series["t"].append(float(timestep))
        series["eu"].append(float(chosen["expected_utility"]))
        series["ig"].append(float(chosen["info_gain"]))
        series["max_policy_prob"].append(float(max(probs)) if probs else 0.0)
        series["policy_entropy"].append(float(_normalized_entropy(probs)))
    return series


def _diagnostic_lines(data: dict[str, Any]) -> list[str]:
    metrics = data.get("metrics")
    validation = data.get("validation") or {}
    lines: list[str] = ["ACTIVE-INFERENCE DIAGNOSTICS"]
    if isinstance(metrics, dict):
        counts = metrics.get("action_counts") or [0, 0, 0]
        lines.extend(
            [
                f"distinct actions       {metrics.get('distinct_actions', 'n/a')}/3   counts {list(counts)}",
                f"action entropy (norm)  {float(metrics.get('action_entropy_normalized', 0.0)):.2f}"
                f"   max share {float(metrics.get('max_action_share', 0.0)):.2f}",
                f"preference gain        {float(metrics.get('preference_gain', 0.0)):+.3f}",
                f"mean chosen EU         {float(metrics.get('mean_chosen_expected_utility', 0.0)):+.3f}",
                f"mean chosen IG         {float(metrics.get('mean_chosen_info_gain', 0.0)):+.3f}",
                f"policy entropy / max p {float(metrics.get('policy_entropy_normalized_mean', 0.0)):.2f}"
                f" / {float(metrics.get('max_policy_prob_mean', 0.0)):.2f}",
                f"belief entropy         {float(metrics.get('belief_entropy_initial', 0.0)):.2f}"
                f" -> {float(metrics.get('belief_entropy_final', 0.0)):.2f}",
            ]
        )
        error = metrics.get("efe_recomputation_max_abs_error")
        if error is None:
            lines.append("EFE recomp. max err    n/a")
        else:
            lines.append(f"EFE recomp. max err    {float(error):.2e}")
        passed = bool(metrics.get("thresholds_passed"))
        valid = bool(validation.get("all_valid")) and bool(validation.get("all_beliefs_valid"))
        lines.append(
            f"gamma {float(metrics.get('gamma', data.get('gamma', 16.0))):g} · "
            f"horizon {int(metrics.get('timesteps', 0))} · thresholds {'PASS' if passed else 'FAIL'}"
            + (f" · PyMDP {'valid' if valid else 'INVALID'}" if validation else "")
        )
    else:
        lines.append("metrics unavailable")
        if data.get("metrics_error"):
            lines.append(_wrap_plain(str(data["metrics_error"]), 52))
    return lines


def _annotate_cells(ax: Any, np: Any, matrix: Any, fontsize: float = 9.0) -> None:
    rows, cols = matrix.shape
    for row in range(rows):
        for col in range(cols):
            value = float(matrix[row, col])
            ax.text(
                col,
                row,
                f"{value:.2f}",
                ha="center",
                va="center",
                fontsize=fontsize,
                color="#FFFFFF" if value > 0.55 else "#111111",
            )


def _plot_hbar_vector(
    ax: Any,
    np: Any,
    values: list[float],
    tick_labels: list[str],
    colors: tuple[str, ...],
    title: str,
    *,
    fixed_xlim: tuple[float, float] | None = None,
) -> None:
    array = np.asarray(values, dtype=float)
    positions = np.arange(3)
    ax.barh(positions, array, color=list(colors), edgecolor="#333333", linewidth=0.5, height=0.64)
    ax.set_yticks(positions, tick_labels, fontsize=6.6)
    ax.invert_yaxis()
    ax.axvline(0.0, color="#444444", linewidth=0.7)
    if fixed_xlim is not None:
        ax.set_xlim(*fixed_xlim)
    else:
        low = min(0.0, float(array.min())) if array.size else 0.0
        high = max(0.0, float(array.max())) if array.size else 0.0
        span = high - low
        if span <= 1e-12:
            low, high, span = -1.0, 1.0, 2.0
        ax.set_xlim(low - 0.18 * span, high + 0.38 * span)
    x_low, x_high = ax.get_xlim()
    offset = 0.018 * (x_high - x_low)
    for index, value in enumerate(array):
        horizontal = float(value)
        ax.text(
            horizontal + (offset if horizontal >= 0 else -offset),
            index,
            f"{horizontal:.2f}",
            ha="left" if horizontal >= 0 else "right",
            va="center",
            fontsize=6.8,
        )
    ax.set_title(title, fontsize=8.5, loc="left", fontweight="bold", pad=3)
    ax.grid(axis="x", alpha=0.22, linewidth=0.5)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    # Bars carry their values; hiding the numeric x ticks keeps the three
    # stacked sub-panels from colliding with the next title.
    ax.tick_params(axis="x", labelbottom=False, length=0)
    ax.tick_params(axis="y", length=0)


def _plot_belief_panel(
    figure: Any,
    spec: Any,
    data: dict[str, Any],
    np: Any,
    patches: Any,
) -> None:
    sub = spec.subgridspec(2, 1, height_ratios=[4.4, 1.35], hspace=0.06)
    ax_bel = figure.add_subplot(sub[0])
    ax_strip = figure.add_subplot(sub[1])

    labels = data["labels"]
    state_names = labels["states"]
    simulation = data.get("simulation") or {}
    actions = [int(a) for a in (simulation.get("actions") or [])]
    observations = [int(o) for o in (simulation.get("observations") or [])]
    beliefs: list[list[float]] = []
    for row in simulation.get("beliefs") or []:
        if not (isinstance(row, (list, tuple)) and len(row) == 3):
            beliefs = []
            break
        beliefs.append([float(x) for x in row])
    timesteps = min(len(actions), len(observations), len(beliefs))

    if timesteps <= 0:
        ax_bel.axis("off")
        ax_strip.axis("off")
        message = data.get("metrics_error") or "simulation evidence unavailable"
        ax_bel.text(
            0.5,
            0.5,
            f"Closed-loop belief updating\n{message}",
            ha="center",
            va="center",
            fontsize=10,
            color="#444444",
            transform=ax_bel.transAxes,
            wrap=True,
        )
        return

    t = np.arange(timesteps)
    for state in range(3):
        values = [beliefs[step][state] for step in range(timesteps)]
        ax_bel.plot(
            t,
            values,
            color=STATE_COLORS[state],
            linewidth=2.2,
            label=f"q(s{state}): {_short_label(state_names[state], 20, 1)}",
            zorder=3,
        )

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

    mean_true_prob: float | None = None
    if true_states is not None and all(0 <= s <= 2 for s in true_states):
        probs = [beliefs[step][true_states[step]] for step in range(timesteps)]
        mean_true_prob = sum(probs) / len(probs)
        ax_bel.scatter(
            t,
            probs,
            marker="D",
            s=30,
            facecolors="white",
            edgecolors="#111111",
            linewidths=1.1,
            zorder=5,
            label="q(true state)",
        )

    title = "Closed-loop belief updating: q(s_t) vs true state"
    if mean_true_prob is not None:
        title = f"{title} — mean q(s_true) = {mean_true_prob:.2f}"
    ax_bel.set_title(title, fontsize=9.6, loc="left")
    ax_bel.set_ylabel("posterior belief q(s_t)", fontsize=9)
    ax_bel.set_xlim(-0.5, timesteps - 0.5)
    ax_bel.set_ylim(-0.03, 1.05)
    ax_bel.set_yticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax_bel.grid(axis="y", alpha=0.22, linewidth=0.5)
    ax_bel.spines["top"].set_visible(False)
    ax_bel.spines["right"].set_visible(False)
    ax_bel.tick_params(labelbottom=False)
    ax_bel.legend(
        loc="best",
        ncol=2,
        fontsize=6.9,
        framealpha=0.92,
        edgecolor="#CCCCCC",
        borderpad=0.3,
        handlelength=1.4,
        columnspacing=0.8,
    )

    rows = [
        ("true s_t", true_states, STATE_COLORS),
        ("o_t", observations[:timesteps], OBS_COLORS),
        ("u_t", actions[:timesteps], ACTION_COLORS),
    ]
    cell_font = 5.8 if timesteps > 24 else 6.8
    for row_index, (_, values, palette) in enumerate(rows):
        for step in range(timesteps):
            if values is None or step >= len(values):
                color = "#E6E6E6"
                label = "–"
            else:
                value = values[step]
                if 0 <= value <= 2:
                    color = palette[value]
                    label = str(value)
                else:
                    color = "#E6E6E6"
                    label = "?"
            ax_strip.add_patch(
                patches.Rectangle(
                    (step - 0.5, row_index - 0.5),
                    1.0,
                    1.0,
                    facecolor=color,
                    edgecolor="white",
                    linewidth=0.6,
                )
            )
            ax_strip.text(
                step,
                row_index,
                label,
                ha="center",
                va="center",
                fontsize=cell_font,
                color=_text_color(color) if color.startswith("#") and len(color) == 7 else "#111111",
            )
    ax_strip.set_xlim(-0.5, timesteps - 0.5)
    ax_strip.set_ylim(-0.5, 2.5)
    ax_strip.invert_yaxis()
    ax_strip.set_yticks([0, 1, 2], [row[0] for row in rows], fontsize=7.6)
    step_size = max(1, math.ceil(timesteps / 14))
    ticks = list(range(0, timesteps, step_size))
    ax_strip.set_xticks(ticks, [str(value) for value in ticks], fontsize=7.4)
    ax_strip.set_xlabel("")
    ax_strip.tick_params(length=2)
    for spine in ax_strip.spines.values():
        spine.set_visible(False)


def _plot_behavior_and_diagnostics(
    figure: Any,
    spec: Any,
    data: dict[str, Any],
    np: Any,
) -> None:
    sub = spec.subgridspec(3, 1, height_ratios=[0.10, 1.50, 1.30], hspace=0.30)
    ax_head = figure.add_subplot(sub[0])
    ax_head.axis("off")
    ax_bhv = figure.add_subplot(sub[1])
    ax_diag = figure.add_subplot(sub[2])

    series = _behavior_series(data)
    timesteps = len(series["t"])
    if timesteps <= 0:
        ax_bhv.axis("off")
        ax_bhv.text(
            0.5,
            0.5,
            "Simulation evidence unavailable",
            ha="center",
            va="center",
            fontsize=9.5,
            color="#444444",
            transform=ax_bhv.transAxes,
        )
    else:
        t = np.asarray(series["t"], dtype=float)
        eu = np.asarray(series["eu"], dtype=float)
        ig = np.asarray(series["ig"], dtype=float)
        width = 0.38 if timesteps > 1 else 0.30
        ax_bhv.bar(t - width / 2, eu, width, color=EU_COLOR, edgecolor="#222222", linewidth=0.4)
        ax_bhv.bar(t + width / 2, ig, width, color=IG_COLOR, edgecolor="#222222", linewidth=0.4)
        ax_bhv.axhline(0.0, color="#444444", linewidth=0.7)
        ax_bhv.set_ylabel("chosen EU / IG (nats)", fontsize=8.4)
        ax_bhv.set_xlim(-0.6, timesteps - 0.4)
        step_size = max(1, math.ceil(timesteps / 14))
        ticks = list(range(0, timesteps, step_size))
        ax_bhv.set_xticks(ticks, [str(value) for value in ticks], fontsize=7.4)
        ax_bhv.set_xlabel("")
        ax_bhv.grid(axis="y", alpha=0.22, linewidth=0.5)
        ax_bhv.set_axisbelow(True)
        ax_bhv.spines["top"].set_visible(False)
        ax_head.text(
            0.0,
            0.45,
            "Active inference: chosen-action value",
            ha="left",
            va="center",
            fontsize=9.8,
            fontweight="bold",
            color="#111111",
            transform=ax_head.transAxes,
        )
        ax_policy = ax_bhv.twinx()
        marker_size = 2.6 if timesteps > 20 else 3.4
        ax_policy.plot(
            t,
            np.asarray(series["max_policy_prob"], dtype=float),
            color="#111111",
            linestyle="--",
            linewidth=1.2,
            marker="o",
            markersize=marker_size,
        )
        ax_policy.set_ylim(0.0, 1.05)
        ax_policy.set_ylabel("max policy prob.", fontsize=8.2)
        ax_policy.spines["top"].set_visible(False)
        ax_policy.tick_params(axis="y", labelsize=7.2)

    ax_diag.axis("off")
    lines = _diagnostic_lines(data)
    ax_diag.text(
        0.01,
        0.95,
        "\n".join(lines),
        ha="left",
        va="top",
        fontsize=6.7,
        family="DejaVu Sans Mono",
        linespacing=1.22,
        color="#111111",
        transform=ax_diag.transAxes,
    )


def build_model_figure(
    code: str,
    out_dir: Path | str,
    *,
    root: Path | str | None = None,
    dpi: int = DEFAULT_DPI,
) -> Path:
    """Render the per-model 6-panel figure for ``code`` into ``out_dir/models/<code>.png``."""
    data = load_model_data(code, root=root)
    plt, patches, np = _mpl()

    A = np.asarray(data["A"], dtype=float)
    B = np.asarray(data["B"], dtype=float)
    C = data["C"]
    D = data["D"]
    E = data["E"]
    labels = data["labels"]
    state_names = labels["states"]
    obs_names = labels["observations"]
    action_names = labels["actions"]

    with plt.rc_context(BASE_RC):
        # Explicit gridspec layout: deterministic, and avoids constrained-layout
        # collapse when many nested panels carry long tick labels.
        figure = plt.figure(figsize=MODEL_FIGSIZE)
        figure.subplots_adjust(left=0.105, right=0.958, top=0.978, bottom=0.045)
        outer = figure.add_gridspec(
            3, 1, height_ratios=[0.14, 1.0, 0.036], hspace=0.03
        )
        header = figure.add_subplot(outer[0])
        header.axis("off")

        # Header
        title = f"Model {data['number']} ({data['code']}) — {data['model_name']}"
        header.text(
            0.5,
            0.75,
            _wrap_plain(title, 110),
            ha="center",
            va="center",
            fontsize=15,
            fontweight="bold",
            color="#111111",
            transform=header.transAxes,
        )
        contributors = ", ".join(data["contributors"]) if data["contributors"] else "unattributed"
        subtitle = (
            f"{data['part_title']} · {data['section']} · "
            f"Source Big Idea: “{_clean_text(data['title'])}” · Contributors: {contributors}"
        )
        header.text(
            0.5,
            0.30,
            _wrap_plain(subtitle, 180),
            ha="center",
            va="center",
            fontsize=8.8,
            color="#333333",
            transform=header.transAxes,
        )
        grid = outer[1].subgridspec(
            2, 3, height_ratios=[1.0, 1.05], hspace=0.36, wspace=0.52
        )

        # Panel 1: A likelihood
        ax_a = figure.add_subplot(grid[0, 0])
        ax_a.imshow(A, cmap="Blues", vmin=0.0, vmax=1.0, aspect="auto")
        _annotate_cells(ax_a, np, A, fontsize=9.2)
        ax_a.set_xticks(
            range(3),
            [f"s{i}: {_short_label(state_names[i], 12, 2)}" for i in range(3)],
            fontsize=7.6,
        )
        ax_a.set_yticks(
            range(3),
            [f"o{i}: {_short_label(obs_names[i], 15, 2)}" for i in range(3)],
            fontsize=7.6,
        )
        ax_a.set_xlabel("hidden state s", fontsize=9.0)
        ax_a.set_ylabel("observation o", fontsize=9.0)
        ax_a.set_title("Generative model: A[o, s] = P(o | s)", fontsize=10.4, loc="left")
        ax_a.tick_params(length=2)

        # Panel 2: B action-conditioned dynamics
        b_sub = grid[0, 1].subgridspec(3, 2, height_ratios=[0.11, 1.0, 1.0], wspace=0.30, hspace=0.78)
        ax_b_title = figure.add_subplot(b_sub[0, :])
        ax_b_title.axis("off")
        ax_b_title.text(
            0.5,
            0.5,
            "B — action-conditioned dynamics",
            ha="center",
            va="center",
            fontsize=9.8,
            fontweight="bold",
            color="#111111",
        )
        placements = {0: (1, 0), 1: (1, 1), 2: (2, 0)}
        for action in range(3):
            row, col = placements[action]
            ax_b = figure.add_subplot(b_sub[row, col])
            block = B[action]
            ax_b.imshow(block, cmap="Blues", vmin=0.0, vmax=1.0, aspect="auto")
            _annotate_cells(ax_b, np, block, fontsize=8.2)
            if row == 2:
                ax_b.set_xticks(range(3), [f"s{i}" for i in range(3)], fontsize=7.4)
                ax_b.set_xlabel("previous s", fontsize=7.6)
            else:
                ax_b.set_xticks([])
            if col == 0:
                ax_b.set_yticks(range(3), [f"s{i}" for i in range(3)], fontsize=7.4)
                ax_b.set_ylabel("next s′", fontsize=7.8)
            else:
                ax_b.set_yticks(range(3), [])
                ax_b.tick_params(axis="y", length=0)
            ax_b.set_title(
                f"u{action}: {_short_label(action_names[action], 17, 2)}",
                fontsize=7.8,
                pad=3,
            )
            ax_b.tick_params(length=2)
        ax_b_note = figure.add_subplot(b_sub[2, 1])
        ax_b_note.axis("off")
        ax_b_note.text(
            0.02,
            0.5,
            "rows = next s′\ncols = previous s\neach column sums to 1\ncompare u0 / u1 / u2",
            ha="left",
            va="center",
            fontsize=6.6,
            color="#444444",
            linespacing=1.30,
        )

        # Panel 3: C / D / E vectors
        cde_sub = grid[0, 2].subgridspec(3, 1, hspace=0.42)
        _plot_hbar_vector(
            figure.add_subplot(cde_sub[0]),
            np,
            C,
            [f"o{i}: {_short_label(obs_names[i], 16, 1)}" for i in range(3)],
            OBS_COLORS,
            "C[o] log-preference (pragmatic value)",
        )
        _plot_hbar_vector(
            figure.add_subplot(cde_sub[1]),
            np,
            D,
            [f"s{i}: {_short_label(state_names[i], 16, 1)}" for i in range(3)],
            STATE_COLORS,
            "D[s] initial prior belief",
            fixed_xlim=(0.0, 1.12),
        )
        _plot_hbar_vector(
            figure.add_subplot(cde_sub[2]),
            np,
            E,
            [f"u{i}: {_short_label(action_names[i], 16, 1)}" for i in range(3)],
            ACTION_COLORS,
            "E[u] habit prior over actions",
            fixed_xlim=(0.0, 1.12),
        )

        # Panel 4: beliefs + observation/action strip
        _plot_belief_panel(figure, grid[1, 0:2], data, np, patches)

        # Panel 5: behavior + diagnostics
        _plot_behavior_and_diagnostics(figure, grid[1, 2], data, np)

        # Footer
        footer = (
            f"Illustrative GNN/PyMDP model — not an empirical forecast. Source: "
            f"evidence/models/{code}/ (GNN {data['versions']['gnn']}, "
            f"PyMDP {data['versions']['pymdp']})."
        )
        footer_ax = figure.add_subplot(outer[2])
        footer_ax.axis("off")
        footer_ax.text(
            0.5,
            0.5,
            footer,
            ha="center",
            va="center",
            fontsize=7.8,
            color="#555555",
            style="italic",
            transform=footer_ax.transAxes,
        )

        destination = model_figure_path(out_dir, code)
        destination.parent.mkdir(parents=True, exist_ok=True)
        figure.savefig(destination, dpi=dpi, facecolor="white", metadata={"Software": "gnn-a16z-2027"})
        plt.close(figure)
    return destination


# ---------------------------------------------------------------------------
# Summary figures
# ---------------------------------------------------------------------------


def _section_color_map(records: list[dict[str, Any]]) -> dict[str, str]:
    sections: list[str] = []
    for record in records:
        name = str(record.get("section") or "Unsorted")
        if name not in sections:
            sections.append(name)
    return {
        name: SECTION_PALETTE[index % len(SECTION_PALETTE)]
        for index, name in enumerate(sections)
    }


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


def _build_dashboard(
    records: list[dict[str, Any]],
    version_info: dict[str, str],
    destination: Path,
    dpi: int,
) -> Path:
    plt, patches, np = _mpl()
    section_colors = _section_color_map(records)
    codes = [record["code"] for record in records]
    x = np.arange(len(records))
    colors = [section_colors[str(record.get("section") or "Unsorted")] for record in records]
    available = [record for record in records if isinstance(record.get("metrics"), dict)]

    distinct = [_metric_int(record, "distinct_actions", 0) for record in records]
    max_share = [_metric_value(record, "max_action_share", 0.0) for record in records]
    pref_gain = [_metric_value(record, "preference_gain", 0.0) for record in records]
    mean_eu = [_metric_value(record, "mean_chosen_expected_utility", 0.0) for record in records]
    mean_ig = [_metric_value(record, "mean_chosen_info_gain", 0.0) for record in records]

    n_total = len(records)
    n_meet_actions = sum(1 for value in distinct if value >= MIN_DISTINCT_ACTIONS)
    n_meet_concentration = sum(1 for value in max_share if value <= MAX_SINGLE_ACTION_SHARE)
    n_positive_gain = sum(1 for value in pref_gain if value > MIN_PREFERENCE_GAIN)
    n_part1 = sum(1 for record in records if int(record.get("part", 0)) == 1)
    n_part2 = sum(1 for record in records if int(record.get("part", 0)) == 2)

    with plt.rc_context(BASE_RC):
        figure = plt.figure(figsize=DASHBOARD_FIGSIZE, constrained_layout=True)
        engine = figure.get_layout_engine()
        if engine is not None:
            engine.set(rect=(0.006, 0.072, 0.988, 0.830))
        grid = figure.add_gridspec(2, 2)

        figure.text(
            0.5,
            0.985,
            f"Active Inference Dashboard — {n_total} models",
            ha="center",
            va="top",
            fontsize=16,
            fontweight="bold",
            color="#111111",
        )
        subtitle = (
            f"{n_part1} Part 1 + {n_part2} Part 2 · standalone GNN/PyMDP rollouts from "
            f"evidence/models/<code>/ · GNN {version_info.get('gnn', 'unknown')}, "
            f"PyMDP {version_info.get('pymdp', 'unknown')} · metrics available for "
            f"{len(available)}/{n_total} models"
        )
        figure.text(
            0.5,
            0.952,
            _wrap_plain(subtitle, 165),
            ha="center",
            va="top",
            fontsize=9.4,
            color="#333333",
        )

        # (a) distinct actions
        ax_actions = figure.add_subplot(grid[0, 0])
        heights = [0 if record.get("metrics") is None else value for record, value in zip(records, distinct, strict=True)]
        ax_actions.bar(x, heights, color=colors, edgecolor="white", linewidth=0.4, width=0.82)
        threshold_actions = MIN_DISTINCT_ACTIONS
        ax_actions.axhline(threshold_actions, color="#222222", linestyle="--", linewidth=1.1)
        ax_actions.set_ylim(0.0, 3.35)
        ax_actions.set_yticks([0, 1, 2, 3])
        ax_actions.set_xticks(x, codes, rotation=90, fontsize=6.4)
        ax_actions.set_ylabel("distinct actions used", fontsize=8.8)
        ax_actions.set_title(
            f"(a) Distinct actions (of 3) — {n_meet_actions}/{n_total} meet ≥ {threshold_actions}",
            fontsize=10.3,
            loc="left",
        )
        ax_actions.text(
            n_total - 0.5,
            threshold_actions + 0.08,
            f"threshold ≥ {threshold_actions}",
            ha="right",
            va="bottom",
            fontsize=7.4,
            color="#222222",
            bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.8, "pad": 1.0},
        )
        ax_actions.grid(axis="y", alpha=0.22, linewidth=0.5)
        ax_actions.set_axisbelow(True)
        ax_actions.spines["top"].set_visible(False)
        ax_actions.spines["right"].set_visible(False)

        # (b) max action share
        ax_share = figure.add_subplot(grid[0, 1])
        heights_share = [
            0 if record.get("metrics") is None else value for record, value in zip(records, max_share, strict=True)
        ]
        ax_share.bar(x, heights_share, color=colors, edgecolor="white", linewidth=0.4, width=0.82)
        ax_share.axhline(MAX_SINGLE_ACTION_SHARE, color="#222222", linestyle="--", linewidth=1.1)
        ax_share.set_ylim(0.0, 1.10)
        ax_share.set_xticks(x, codes, rotation=90, fontsize=6.4)
        ax_share.set_ylabel("max single-action share", fontsize=8.8)
        ax_share.set_title(
            f"(b) Policy concentration — {n_meet_concentration}/{n_total} ≤ {MAX_SINGLE_ACTION_SHARE:.2f}",
            fontsize=10.3,
            loc="left",
        )
        ax_share.text(
            n_total - 0.5,
            MAX_SINGLE_ACTION_SHARE + 0.025,
            f"threshold ≤ {MAX_SINGLE_ACTION_SHARE:.2f}",
            ha="right",
            va="bottom",
            fontsize=7.4,
            color="#222222",
            bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.8, "pad": 1.0},
        )
        ax_share.grid(axis="y", alpha=0.22, linewidth=0.5)
        ax_share.set_axisbelow(True)
        ax_share.spines["top"].set_visible(False)
        ax_share.spines["right"].set_visible(False)

        # (c) preference gain
        ax_gain = figure.add_subplot(grid[1, 0])
        heights_gain = [
            0 if record.get("metrics") is None else value for record, value in zip(records, pref_gain, strict=True)
        ]
        ax_gain.bar(x, heights_gain, color=colors, edgecolor="white", linewidth=0.4, width=0.82)
        ax_gain.axhline(MIN_PREFERENCE_GAIN, color="#222222", linestyle="--", linewidth=1.1)
        low_gain = min(0.0, min(heights_gain, default=0.0))
        high_gain = max(0.0, max(heights_gain, default=0.0))
        span_gain = high_gain - low_gain
        if span_gain <= 1e-12:
            low_gain, high_gain, span_gain = -1.0, 1.0, 2.0
        ax_gain.set_ylim(low_gain - 0.12 * span_gain, high_gain + 0.18 * span_gain)
        ax_gain.set_xticks(x, codes, rotation=90, fontsize=6.4)
        ax_gain.set_ylabel("preference gain (nats)", fontsize=8.8)
        ax_gain.set_title(
            f"(c) Preference gain: mean C[o_t] − prior-predictive E[C] — {n_positive_gain}/{n_total} > 0",
            fontsize=10.3,
            loc="left",
        )
        ax_gain.grid(axis="y", alpha=0.22, linewidth=0.5)
        ax_gain.set_axisbelow(True)
        ax_gain.spines["top"].set_visible(False)
        ax_gain.spines["right"].set_visible(False)

        # (d) EU vs IG scatter
        ax_scatter = figure.add_subplot(grid[1, 1])
        scatter_x = []
        scatter_y = []
        scatter_colors = []
        scatter_sizes = []
        scatter_codes = []
        for record, eu, ig, distinct_value, color in zip(
            records, mean_eu, mean_ig, distinct, colors, strict=True
        ):
            if record.get("metrics") is None:
                continue
            scatter_x.append(eu)
            scatter_y.append(ig)
            scatter_colors.append(color)
            scatter_sizes.append(30.0 + 22.0 * max(1, distinct_value))
            scatter_codes.append(record["code"])
        if scatter_x:
            ax_scatter.scatter(
                scatter_x,
                scatter_y,
                c=scatter_colors,
                s=scatter_sizes,
                edgecolors="#222222",
                linewidths=0.5,
                alpha=0.88,
                zorder=3,
            )
            for eu, ig, code in zip(scatter_x, scatter_y, scatter_codes, strict=True):
                ax_scatter.annotate(
                    code,
                    (eu, ig),
                    xytext=(3, 2),
                    textcoords="offset points",
                    fontsize=5.9,
                    color="#222222",
                )
            x_span = max(scatter_x) - min(scatter_x)
            y_span = max(scatter_y) - min(scatter_y)
            x_pad = max(0.08, 0.08 * x_span)
            y_pad = max(0.08, 0.08 * y_span)
            ax_scatter.set_xlim(min(scatter_x) - x_pad, max(scatter_x) + x_pad)
            ax_scatter.set_ylim(min(scatter_y) - y_pad, max(scatter_y) + y_pad)
        ax_scatter.axhline(0.0, color="#999999", linewidth=0.8)
        ax_scatter.axvline(0.0, color="#999999", linewidth=0.8)
        ax_scatter.set_xlabel("mean chosen expected utility (nats)", fontsize=8.8)
        ax_scatter.set_ylabel("mean chosen state information gain (nats)", fontsize=8.8)
        ax_scatter.set_title(
            "(d) Pragmatic vs epistemic value (marker size = distinct actions)",
            fontsize=10.3,
            loc="left",
        )
        ax_scatter.grid(alpha=0.18, linewidth=0.5)
        ax_scatter.set_axisbelow(True)
        ax_scatter.spines["top"].set_visible(False)
        ax_scatter.spines["right"].set_visible(False)

        # Shared section legend
        legend_handles = [
            patches.Patch(facecolor=section_colors[name], edgecolor="#333333", label=name)
            for name in section_colors
        ]
        figure.legend(
            handles=legend_handles,
            loc="lower center",
            bbox_to_anchor=(0.5, 0.030),
            ncol=min(6, len(legend_handles)),
            fontsize=7.6,
            frameon=False,
            handlelength=1.0,
            columnspacing=1.4,
        )
        footer = (
            "Illustrative GNN/PyMDP models — diagnostics of model mechanics, not empirical forecasts. "
            f"Source: evidence/models/<code>/ (GNN {version_info.get('gnn', 'unknown')}, "
            f"PyMDP {version_info.get('pymdp', 'unknown')})."
        )
        figure.text(0.006, 0.007, footer, ha="left", va="bottom", fontsize=7.8, color="#555555", style="italic")

        destination.parent.mkdir(parents=True, exist_ok=True)
        figure.savefig(destination, dpi=dpi, facecolor="white", metadata={"Software": "gnn-a16z-2027"})
        plt.close(figure)
    return destination


def _build_corpus_map(
    records: list[dict[str, Any]],
    version_info: dict[str, str],
    destination: Path,
    dpi: int,
) -> Path:
    plt, patches, _np = _mpl()

    section_colors = _section_color_map(records)
    groups: list[tuple[int, str, list[dict[str, Any]]]] = []
    for record in records:
        part = int(record.get("part", 0))
        section = str(record.get("section") or "Unsorted")
        for group_part, group_section, items in groups:
            if group_part == part and group_section == section:
                items.append(record)
                break
        else:
            groups.append((part, section, [record]))

    total = len(records)
    n_part1 = sum(1 for record in records if int(record.get("part", 0)) == 1)
    n_part2 = sum(1 for record in records if int(record.get("part", 0)) == 2)

    with plt.rc_context(BASE_RC):
        figure = plt.figure(figsize=CORPUS_MAP_FIGSIZE)
        figure.text(
            0.5,
            0.985,
            f"Corpus Map — {total} illustrative 3×3×3 models",
            ha="center",
            va="top",
            fontsize=16,
            fontweight="bold",
            color="#111111",
        )
        subtitle = (
            f"{n_part1} Part 1 + {n_part2} Part 2 = {total} models · exact ModelNames "
            "from section.yaml · diagnostics from real seeded PyMDP rollouts"
        )
        figure.text(
            0.5,
            0.954,
            _wrap_plain(subtitle, 180),
            ha="center",
            va="top",
            fontsize=9.4,
            color="#333333",
        )

        rows = 2 if len(groups) > 1 else 1
        cols = 3 if len(groups) > 3 else max(1, len(groups))
        grid = figure.add_gridspec(
            rows,
            cols,
            left=0.025,
            right=0.985,
            top=0.905,
            bottom=0.075,
            hspace=0.24,
            wspace=0.14,
        )

        for group_index, (part, section, items) in enumerate(groups):
            row = group_index // cols
            col = group_index % cols
            if row >= rows:
                break
            ax = figure.add_subplot(grid[row, col])
            ax.set_xlim(0.0, 1.0)
            ax.set_ylim(0.0, 1.0)
            ax.axis("off")
            color = section_colors.get(section, SECTION_PALETTE[0])
            ax.text(
                0.0,
                1.0,
                section,
                ha="left",
                va="top",
                fontsize=9.6,
                fontweight="bold",
                color=color,
            )
            ax.text(
                0.0,
                0.954,
                f"Part {part} · {len(items)} model{'s' if len(items) != 1 else ''}",
                ha="left",
                va="top",
                fontsize=7.2,
                color="#555555",
            )

            row_height = 0.86 / max(len(items), 6)
            for item_index, record in enumerate(items):
                top = 0.885 - item_index * row_height
                bottom = top - row_height + 0.008
                if item_index % 2 == 0:
                    ax.add_patch(
                        patches.Rectangle(
                            (0.0, bottom),
                            1.0,
                            row_height - 0.008,
                            facecolor="#F3F6F8",
                            edgecolor="none",
                            zorder=0,
                        )
                    )
                ax.add_patch(
                    patches.Rectangle(
                        (0.0, bottom),
                        0.007,
                        row_height - 0.008,
                        facecolor=color,
                        edgecolor="none",
                        zorder=1,
                    )
                )
                heading = f"{record['code']} · #{record['number']} · {record['model_name']}"
                wrapped = _wrap_plain(heading, 56)
                line_count = wrapped.count("\n") + 1
                ax.text(
                    0.016,
                    top - 0.004,
                    wrapped,
                    ha="left",
                    va="top",
                    fontsize=6.7,
                    fontweight="bold",
                    color="#111111",
                    linespacing=1.10,
                )
                metrics = record.get("metrics")
                if isinstance(metrics, dict):
                    diagnostics = (
                        f"acts {int(metrics.get('distinct_actions', 0))}/3 · "
                        f"H {float(metrics.get('action_entropy_normalized', 0.0)):.2f} · "
                        f"ΔC {float(metrics.get('preference_gain', 0.0)):+.2f}"
                    )
                else:
                    diagnostics = "no run metrics"
                ax.text(
                    0.016,
                    top - 0.020 * line_count - 0.006,
                    diagnostics,
                    ha="left",
                    va="top",
                    fontsize=6.0,
                    color="#444444",
                )

        footer = (
            "acts = distinct actions of 3 · H = normalized action entropy · ΔC = preference gain (nats) · "
            f"illustrative GNN/PyMDP models, not empirical forecasts. Source: evidence/models/<code>/ "
            f"(GNN {version_info.get('gnn', 'unknown')}, PyMDP {version_info.get('pymdp', 'unknown')})."
        )
        figure.text(0.5, 0.012, footer, ha="center", va="bottom", fontsize=7.6, color="#555555", style="italic")

        destination.parent.mkdir(parents=True, exist_ok=True)
        figure.savefig(destination, dpi=dpi, facecolor="white", metadata={"Software": "gnn-a16z-2027"})
        plt.close(figure)
    return destination


def _build_interop_figure(
    root: Path,
    destination: Path,
    dpi: int,
    version_info: dict[str, str],
) -> Path | None:
    interop_path = root / "evidence" / "interop_results.json"
    if not interop_path.exists():
        return None
    try:
        payload = _read_json(interop_path)
    except (OSError, ValueError):
        return None
    if not isinstance(payload, dict):
        return None
    raw_chains = payload.get("chains")
    if not isinstance(raw_chains, list) or not raw_chains:
        return None
    chains = [chain for chain in raw_chains if isinstance(chain, dict)]
    if not chains:
        return None

    idea_codes = [str(idea["code"]) for idea in _load_corpus_ideas(root)]
    code_index = {code: index for index, code in enumerate(idea_codes)}
    chains.sort(key=lambda chain: (-float(chain.get("mean_response_rate", 0.0) or 0.0), str(chain.get("id", ""))))

    rates = [float(chain.get("mean_response_rate", 0.0) or 0.0) for chain in chains]
    mean_rate = sum(rates) / len(rates) if rates else 0.0
    min_rate = min(rates) if rates else 0.0
    max_rate = max(rates) if rates else 0.0
    n_section = sum(1 for chain in chains if chain.get("kind") == "section_loop")
    n_spanning = sum(1 for chain in chains if chain.get("kind") == "spanning_loop")
    n_edges = sum(len(chain.get("edges") or []) for chain in chains)
    first = chains[0]
    steps = int(first.get("steps", 0) or 0)
    seeds = len(first.get("seeds") or [])
    covered_codes = {str(code) for chain in chains for code in (chain.get("sequence") or [])}
    covered = len(covered_codes & set(idea_codes))
    n_part1 = sum(1 for idea in _load_corpus_ideas(root) if int(idea.get("part", 0)) == 1)

    plt, patches, np = _mpl()
    from matplotlib import colors as mcolors

    with plt.rc_context(BASE_RC):
        figure = plt.figure(figsize=INTEROP_FIGSIZE, constrained_layout=True)
        engine = figure.get_layout_engine()
        if engine is not None:
            engine.set(rect=(0.006, 0.035, 0.988, 0.860))
        grid = figure.add_gridspec(1, 2, width_ratios=[1.05, 1.65])

        figure.text(
            0.5,
            0.985,
            f"Interoperability Chains — {len(chains)} chains over {len(idea_codes)} models",
            ha="center",
            va="top",
            fontsize=16,
            fontweight="bold",
            color="#111111",
        )
        subtitle = (
            f"{n_section} section loops + {n_spanning} spanning loops · {n_edges} typed edges · "
            f"{steps} steps × {seeds} seeds · mean response rate {mean_rate:.3f} "
            f"(min {min_rate:.3f}, max {max_rate:.3f})"
        )
        figure.text(
            0.5,
            0.950,
            _wrap_plain(subtitle, 160),
            ha="center",
            va="top",
            fontsize=9.4,
            color="#333333",
        )

        # (a) sorted horizontal bars
        ax_bars = figure.add_subplot(grid[0, 0])
        y = np.arange(len(chains))
        bar_colors = [KIND_COLORS.get(str(chain.get("kind")), "#777777") for chain in chains]
        ax_bars.barh(y, rates, color=bar_colors, edgecolor="#333333", linewidth=0.5, height=0.72)
        ax_bars.set_yticks(y, [str(chain.get("id", "")) for chain in chains], fontsize=7.2)
        ax_bars.invert_yaxis()
        ax_bars.set_xlabel("mean edge response rate (coupled vs autonomous)", fontsize=8.8)
        ax_bars.set_title("(a) Mean response rate by chain (sorted)", fontsize=10.3, loc="left")
        x_max = max_rate if max_rate > 0 else 1.0
        ax_bars.set_xlim(0.0, x_max * 1.48)
        ax_bars.axvline(mean_rate, color="#222222", linestyle="--", linewidth=1.0)
        offset = x_max * 0.015
        for index, (chain, rate) in enumerate(zip(chains, rates, strict=True)):
            sequence = chain.get("sequence") or []
            ax_bars.text(
                rate + offset,
                index,
                f"{rate:.3f} · {len(sequence)} models",
                ha="left",
                va="center",
                fontsize=6.7,
                color="#222222",
            )
        ax_bars.grid(axis="x", alpha=0.22, linewidth=0.5)
        ax_bars.set_axisbelow(True)
        ax_bars.spines["top"].set_visible(False)
        ax_bars.spines["right"].set_visible(False)

        legend_handles = [
            patches.Patch(facecolor=KIND_COLORS["section_loop"], edgecolor="#333333", label="section loop"),
            patches.Patch(facecolor=KIND_COLORS["spanning_loop"], edgecolor="#333333", label="spanning loop"),
        ]
        from matplotlib.lines import Line2D

        legend_handles.append(Line2D([0], [0], color="#222222", linestyle="--", linewidth=1.0, label="mean"))
        ax_bars.legend(
            handles=legend_handles,
            loc="lower right",
            fontsize=7.3,
            framealpha=0.92,
            edgecolor="#CCCCCC",
            borderpad=0.35,
        )

        # (b) chain-coverage matrix
        ax_matrix = figure.add_subplot(grid[0, 1])
        matrix = np.zeros((len(chains), len(idea_codes)), dtype=float)
        for row_index, chain in enumerate(chains):
            kind = str(chain.get("kind"))
            value = 2.0 if kind == "spanning_loop" else 1.0
            for code in chain.get("sequence") or []:
                column = code_index.get(str(code))
                if column is not None:
                    matrix[row_index, column] = value
        cmap = mcolors.ListedColormap(["#F0F0F0", KIND_COLORS["section_loop"], KIND_COLORS["spanning_loop"]])
        bounds = [-0.5, 0.5, 1.5, 2.5]
        norm = mcolors.BoundaryNorm(bounds, cmap.N)
        ax_matrix.imshow(matrix, aspect="auto", cmap=cmap, norm=norm, interpolation="nearest")
        ax_matrix.set_xticks(np.arange(len(idea_codes)), idea_codes, rotation=90, fontsize=5.9)
        ax_matrix.set_yticks(np.arange(len(chains)), [str(chain.get("id", "")) for chain in chains], fontsize=7.2)
        ax_matrix.set_title(
            f"(b) Chain coverage across models — {covered}/{len(idea_codes)} models covered",
            fontsize=10.3,
            loc="left",
        )
        if 0 < n_part1 < len(idea_codes):
            ax_matrix.axvline(n_part1 - 0.5, color="#222222", linestyle=":", linewidth=1.0)
            part_note = (
                f"model code (corpus order; Part 1 = {idea_codes[0]}–{idea_codes[n_part1 - 1]}, "
                f"Part 2 = {idea_codes[n_part1]}–{idea_codes[-1]})"
            )
        else:
            part_note = "model code (corpus order)"
        ax_matrix.set_xlabel(part_note, fontsize=8.4)
        ax_matrix.tick_params(length=2)

        footer = (
            "Illustrative GNN/PyMDP models — coupling mechanics, not economic forecasts. "
            f"Source: evidence/interop_results.json (GNN {version_info.get('gnn', 'unknown')}, "
            f"PyMDP {version_info.get('pymdp', 'unknown')})."
        )
        figure.text(0.006, 0.009, footer, ha="left", va="bottom", fontsize=7.8, color="#555555", style="italic")

        destination.parent.mkdir(parents=True, exist_ok=True)
        figure.savefig(destination, dpi=dpi, facecolor="white", metadata={"Software": "gnn-a16z-2027"})
        plt.close(figure)
    return destination


def build_summary_figures(
    out_dir: Path | str,
    *,
    root: Path | str | None = None,
    dpi: int = DEFAULT_DPI,
    verbose: bool = False,
) -> list[Path]:
    """Build dashboard, corpus map, and (when available) interop summary figures."""
    root_path = _resolve_root(root)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    records = collect_summary_records(root_path)
    version_info = _versions(root_path)
    written: list[Path] = []

    dashboard = _build_dashboard(records, version_info, out / DASHBOARD_FILENAME, dpi)
    written.append(dashboard)
    corpus_map = _build_corpus_map(records, version_info, out / CORPUS_MAP_FILENAME, dpi)
    written.append(corpus_map)
    interop = _build_interop_figure(root_path, out / INTEROP_FILENAME, dpi, version_info)
    if interop is not None:
        written.append(interop)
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
) -> dict[str, list[Any]]:
    """Build requested per-model figures plus summary figures; collect errors."""
    root_path = _resolve_root(root)
    out = Path(out_dir) if out_dir is not None else root_path / "manuscript" / "figures"
    resolved = resolve_codes(codes, root_path)
    written: list[Path] = []
    errors: list[str] = []
    for code in resolved:
        try:
            path = build_model_figure(code, out, root=root_path, dpi=dpi)
            written.append(path)
            if verbose:
                print(f"wrote {path}")
        except Exception as exc:  # noqa: BLE001 - report and continue over the corpus
            errors.append(f"{code}: {exc}")
            if verbose:
                print(f"failed {code}: {exc}", file=sys.stderr)
    if not skip_summary:
        try:
            summary_paths = build_summary_figures(out, root=root_path, dpi=dpi, verbose=verbose)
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
        "--check",
        action="store_true",
        help="Verify that expected figures exist and are non-empty; exit nonzero otherwise",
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

    root_path = _resolve_root(args.root)
    out_dir = Path(args.out_dir) if args.out_dir is not None else root_path / "manuscript" / "figures"
    try:
        codes = resolve_codes(args.codes, root_path)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.check:
        expected = expected_figure_paths(codes, out_dir, root=root_path, skip_summary=args.skip_summary)
        problems = check_figures(codes, out_dir, root=root_path, skip_summary=args.skip_summary)
        if problems:
            print(f"CHECK FAILED: {len(problems)} of {len(expected)} expected figures missing or empty:")
            for problem in problems:
                print(f"  {problem}")
            return 1
        print(f"CHECK OK: {len(expected)} figures present and non-empty in {out_dir}")
        return 0

    result = build_all(
        codes=codes,
        out_dir=out_dir,
        root=root_path,
        dpi=args.dpi,
        skip_summary=args.skip_summary,
        verbose=args.verbose,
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
