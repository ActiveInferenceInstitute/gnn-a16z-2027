"""Robustness and sensitivity analysis for the cross-model interoperability chains.

This module reruns the 11 configured interoperability chains under alternate seed
blocks and horizons, confirms the committed default run against
``evidence/interop_results.json``, and summarizes seed/resampling and horizon
stability. It is a thin analysis layer over the public :mod:`gnn_a16z_2027.interop`
runtime: every condition is executed through :func:`interop.run_interop`, so the
simulation semantics cannot drift from the main runner.

Epistemic status: response rates are mechanism demonstrations on illustrative
3x3x3 POMDP priors, not empirical forecasts or population inferences.
"""

from __future__ import annotations

import json
import math
import os
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from .interop import (
    DEFAULT_CHAINS_PATH,
    DEFAULT_MODELS_DIR,
    InteropError,
    run_interop,
)
from .paths import EVIDENCE_DIR, ROOT, write_json

SCHEMA_VERSION = "1.0"
DEFAULT_OUT_PATH = EVIDENCE_DIR / "interop_sensitivity.json"
DEFAULT_COMMITTED_PATH = EVIDENCE_DIR / "interop_results.json"

FLOAT_TOL = 1e-12

# Expected default-run invariants (T=24, seeds 0-7, full 46-model coverage).
EXPECTED_DEFAULT_MODELS = 46
EXPECTED_DEFAULT_CHAINS = 11
EXPECTED_DEFAULT_EDGES = 63
EXPECTED_DEFAULT_MEAN = 0.08622685185185186
EXPECTED_DEFAULT_MIN = 0.005208333333333333
EXPECTED_DEFAULT_MAX = 0.24479166666666666


class SensitivityMismatchError(InteropError):
    """The default sensitivity run does not reproduce the committed interop evidence."""


@dataclass(frozen=True)
class Condition:
    """One sensitivity condition: a horizon T and an explicit seed block."""

    name: str
    steps: int
    seeds: tuple[int, ...]


DEFAULT_CONDITION_NAMES: tuple[str, ...] = (
    "default",
    "shifted_seeds",
    "short_horizon",
    "long_horizon",
    "third_seed_block",
)

SEED_BLOCK_NAMES: tuple[str, ...] = ("default", "shifted_seeds", "third_seed_block")
HORIZON_CONDITION_NAMES: tuple[str, ...] = ("short_horizon", "default", "long_horizon")

CONDITION_SPECS: dict[str, Condition] = {
    "default": Condition("default", 24, tuple(range(0, 8))),
    "shifted_seeds": Condition("shifted_seeds", 24, tuple(range(8, 16))),
    "short_horizon": Condition("short_horizon", 12, tuple(range(0, 8))),
    "long_horizon": Condition("long_horizon", 48, tuple(range(0, 8))),
    "third_seed_block": Condition("third_seed_block", 24, tuple(range(16, 24))),
}


# ---------------------------------------------------------------------------
# Statistics helpers (pure Python, tie-aware)
# ---------------------------------------------------------------------------


def _mean(values: Sequence[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def population_sd(values: Sequence[float]) -> float:
    """Population standard deviation (divides by n; deterministic, n >= 1)."""
    if not values:
        return 0.0
    m = _mean(values)
    return math.sqrt(sum((x - m) ** 2 for x in values) / len(values))


def average_ranks(values: Sequence[float]) -> list[float]:
    """1-based ranks with ties receiving the average of their rank positions."""
    n = len(values)
    order = sorted(range(n), key=lambda i: values[i])
    ranks = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and values[order[j + 1]] == values[order[i]]:
            j += 1
        avg_rank = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg_rank
        i = j + 1
    return ranks


def spearman_rank_correlation(xs: Sequence[float], ys: Sequence[float]) -> float | None:
    """Spearman's rho as Pearson correlation of average ranks, with tie handling.

    Returns ``None`` when fewer than two paired observations exist or either
    ranked vector has zero variance (correlation undefined). The result is
    clamped to ``[-1, 1]`` to absorb floating-point drift.
    """
    if len(xs) != len(ys):
        raise ValueError(f"spearman_rank_correlation length mismatch: {len(xs)} != {len(ys)}")
    n = len(xs)
    if n < 2:
        return None
    rx = average_ranks(xs)
    ry = average_ranks(ys)
    mx = _mean(rx)
    my = _mean(ry)
    vx = sum((x - mx) ** 2 for x in rx)
    vy = sum((y - my) ** 2 for y in ry)
    if vx <= 0.0 or vy <= 0.0:
        return None
    cov = sum((x - mx) * (y - my) for x, y in zip(rx, ry, strict=True))
    rho = cov / math.sqrt(vx * vy)
    return max(-1.0, min(1.0, rho))


# ---------------------------------------------------------------------------
# Condensing and summarizing a single condition
# ---------------------------------------------------------------------------


def condense_chains(raw_result: Mapping[str, Any]) -> dict[str, dict[str, Any]]:
    """Reduce a raw ``run_interop`` result to compact per-chain / per-edge entries."""
    out: dict[str, dict[str, Any]] = {}
    for chain in raw_result["chains"]:
        per_edge: dict[str, dict[str, Any]] = {}
        for key, effect in chain["per_edge_effects"].items():
            per_edge[key] = {
                "response_rate": effect["response_rate"],
                "coupled_action_counts": list(effect["coupled_action_counts"]),
                "baseline_action_counts": list(effect["baseline_action_counts"]),
                "n_observations": effect["n_observations"],
            }
        out[chain["id"]] = {
            "kind": chain["kind"],
            "sequence": list(chain["sequence"]),
            "mean_response_rate": chain["mean_response_rate"],
            "per_edge_effects": per_edge,
        }
    return out


def summarize_condition(
    chains: Mapping[str, Mapping[str, Any]],
    coverage: Mapping[str, Any],
) -> dict[str, Any]:
    """Summarize per-edge rates, action totals, and degeneracy for one condition."""
    rates: list[float] = []
    coupled_totals = [0, 0, 0]
    baseline_totals = [0, 0, 0]
    for chain in chains.values():
        for effect in chain["per_edge_effects"].values():
            rates.append(float(effect["response_rate"]))
            for idx in range(3):
                coupled_totals[idx] += int(effect["coupled_action_counts"][idx])
                baseline_totals[idx] += int(effect["baseline_action_counts"][idx])
    zero_edges = sum(1 for r in rates if r <= 0.0)
    full_edges = sum(1 for r in rates if r >= 1.0)
    degenerate = zero_edges + full_edges
    chain_means = [float(chain["mean_response_rate"]) for chain in chains.values()]
    return {
        "n_chains": len(chains),
        "edges": len(rates),
        "coverage_models": len(coverage.get("models_covered", [])),
        "models_expected": coverage.get("models_expected", len(coverage.get("models_covered", []))),
        "uncovered": list(coverage.get("uncovered", [])),
        "mean_response_rate": _mean(rates),
        "min_edge_response_rate": min(rates) if rates else 0.0,
        "max_edge_response_rate": max(rates) if rates else 0.0,
        "degenerate_edges": degenerate,
        "strict_between_0_and_1_edges": len(rates) - degenerate,
        "zero_response_edges": zero_edges,
        "full_response_edges": full_edges,
        "mean_chain_mean_response_rate": _mean(chain_means),
        "coupled_action_totals": coupled_totals,
        "baseline_action_totals": baseline_totals,
    }


def _edge_rate_map(chains: Mapping[str, Mapping[str, Any]]) -> dict[str, float]:
    """Map ``chain_id:from->to`` to its response rate (63 chain-edge occurrences)."""
    out: dict[str, float] = {}
    for chain_id, chain in chains.items():
        for edge_key, effect in chain["per_edge_effects"].items():
            out[f"{chain_id}:{edge_key}"] = float(effect["response_rate"])
    return out


# ---------------------------------------------------------------------------
# Default confirmation
# ---------------------------------------------------------------------------


def _close(a: float, b: float, tol: float = FLOAT_TOL) -> bool:
    return abs(float(a) - float(b)) <= tol


def confirm_default(
    raw_result: Mapping[str, Any],
    committed: Mapping[str, Any],
    *,
    expected_steps: int = 24,
    expected_seeds: Sequence[int] = tuple(range(8)),
) -> list[str]:
    """Return a list of mismatches between a default run and committed evidence.

    An empty list means the run reproduces the committed default: coverage
    46/46, 11 chains, 63 chain-edges, headline mean/min/max, and per-chain
    sequence, mean response rate, and per-edge response rates.
    """
    mismatches: list[str] = []
    summary = raw_result["summary"]
    coverage = raw_result["coverage"]
    chains = raw_result["chains"]

    covered = list(coverage.get("models_covered", []))
    expected_models = int(coverage.get("models_expected", -1))
    total_edges = sum(len(chain["per_edge_effects"]) for chain in chains)

    if expected_models != EXPECTED_DEFAULT_MODELS:
        mismatches.append(f"coverage.models_expected={expected_models} != {EXPECTED_DEFAULT_MODELS}")
    if len(covered) != EXPECTED_DEFAULT_MODELS or len(set(covered)) != EXPECTED_DEFAULT_MODELS:
        mismatches.append(f"coverage.models_covered has {len(set(covered))} unique codes != {EXPECTED_DEFAULT_MODELS}")
    if coverage.get("uncovered"):
        mismatches.append(f"coverage.uncovered is non-empty: {coverage.get('uncovered')}")
    if coverage.get("chains_covering_all") is not True:
        mismatches.append("coverage.chains_covering_all is not true")
    if len(chains) != EXPECTED_DEFAULT_CHAINS:
        mismatches.append(f"n_chains={len(chains)} != {EXPECTED_DEFAULT_CHAINS}")
    if total_edges != EXPECTED_DEFAULT_EDGES:
        mismatches.append(f"edges={total_edges} != {EXPECTED_DEFAULT_EDGES}")
    if summary.get("n_chains") != len(chains):
        mismatches.append(f"summary.n_chains={summary.get('n_chains')} != {len(chains)}")

    for label, observed, expected in (
        ("summary.mean_response_rate", summary.get("mean_response_rate"), EXPECTED_DEFAULT_MEAN),
        ("summary.min_edge_response_rate", summary.get("min_edge_response_rate"), EXPECTED_DEFAULT_MIN),
        ("summary.max_edge_response_rate", summary.get("max_edge_response_rate"), EXPECTED_DEFAULT_MAX),
    ):
        if observed is None or not _close(observed, expected):
            mismatches.append(f"{label}={observed!r} != {expected!r}")

    committed_summary = committed.get("summary", {})
    for key in ("mean_response_rate", "min_edge_response_rate", "max_edge_response_rate"):
        observed = summary.get(key)
        expected = committed_summary.get(key)
        if observed is None or expected is None or not _close(observed, expected):
            mismatches.append(f"summary.{key}={observed!r} != committed {expected!r}")

    committed_method = committed.get("method", {})
    if committed_method.get("steps") != expected_steps:
        mismatches.append(
            f"committed method.steps={committed_method.get('steps')!r} != expected {expected_steps}"
        )

    committed_chains = committed.get("chains", [])
    committed_by_id = {str(chain["id"]): chain for chain in committed_chains}
    observed_by_id = {str(chain["id"]): chain for chain in chains}
    if set(committed_by_id) != set(observed_by_id):
        mismatches.append(
            "chain id sets differ: "
            f"observed={sorted(observed_by_id)} committed={sorted(committed_by_id)}"
        )
    for chain_id in [str(chain["id"]) for chain in committed_chains]:
        if chain_id not in observed_by_id:
            continue
        cur = observed_by_id[chain_id]
        ref = committed_by_id[chain_id]
        if list(cur.get("sequence", [])) != list(ref.get("sequence", [])):
            mismatches.append(f"chain {chain_id}: sequence differs from committed")
        if cur.get("kind") != ref.get("kind"):
            mismatches.append(f"chain {chain_id}: kind differs from committed")
        if cur.get("steps") != expected_steps:
            mismatches.append(f"chain {chain_id}: steps={cur.get('steps')!r} != {expected_steps}")
        if list(cur.get("seeds", [])) != list(expected_seeds):
            mismatches.append(f"chain {chain_id}: seeds={cur.get('seeds')!r} != {list(expected_seeds)}")
        if not _close(cur.get("mean_response_rate", math.nan), ref.get("mean_response_rate", math.nan)):
            mismatches.append(
                f"chain {chain_id}: mean_response_rate={cur.get('mean_response_rate')!r} "
                f"!= committed {ref.get('mean_response_rate')!r}"
            )
        cur_edges = cur.get("per_edge_effects", {})
        ref_edges = ref.get("per_edge_effects", {})
        if set(cur_edges) != set(ref_edges):
            mismatches.append(
                f"chain {chain_id}: edge keys differ: "
                f"only_observed={sorted(set(cur_edges) - set(ref_edges))} "
                f"only_committed={sorted(set(ref_edges) - set(cur_edges))}"
            )
            continue
        for edge_key, ref_effect in ref_edges.items():
            cur_rate = cur_edges[edge_key].get("response_rate")
            ref_rate = ref_effect.get("response_rate")
            if cur_rate is None or ref_rate is None or not _close(cur_rate, ref_rate):
                mismatches.append(
                    f"chain {chain_id} edge {edge_key}: response_rate={cur_rate!r} != committed {ref_rate!r}"
                )
    return mismatches


# ---------------------------------------------------------------------------
# Comparison across conditions
# ---------------------------------------------------------------------------


def compute_condition_deltas(
    conditions: Mapping[str, Mapping[str, Any]],
) -> dict[str, dict[str, Any]]:
    """Deltas and chain-rank correlations of every condition against ``default``."""
    if "default" not in conditions:
        raise ValueError("compute_condition_deltas requires a 'default' condition")
    reference = conditions["default"]
    ref_chain_means = {cid: float(chain["mean_response_rate"]) for cid, chain in reference["chains"].items()}
    chain_order = list(reference["chains"])
    ref_rates = _edge_rate_map(reference["chains"])
    ref_summary = reference["summary"]

    out: dict[str, dict[str, Any]] = {}
    for name, entry in conditions.items():
        summary = entry["summary"]
        chains = entry["chains"]
        cur_chain_means = {cid: float(chain["mean_response_rate"]) for cid, chain in chains.items()}
        if set(cur_chain_means) != set(ref_chain_means):
            raise ValueError(f"condition {name}: chain id set differs from default")
        cur_rates = _edge_rate_map(chains)
        if set(cur_rates) != set(ref_rates):
            raise ValueError(f"condition {name}: chain-edge key set differs from default")

        chain_deltas = {cid: cur_chain_means[cid] - ref_chain_means[cid] for cid in chain_order}
        edge_deltas = {key: cur_rates[key] - ref_rates[key] for key in ref_rates}
        max_chain_ref = max(chain_order, key=lambda cid: abs(chain_deltas[cid]))
        max_edge_ref = max(ref_rates, key=lambda key: abs(edge_deltas[key]))
        rho = spearman_rank_correlation(
            [ref_chain_means[cid] for cid in chain_order],
            [cur_chain_means[cid] for cid in chain_order],
        )
        out[name] = {
            "reference": "default",
            "mean_response_rate_delta": float(summary["mean_response_rate"]) - float(ref_summary["mean_response_rate"]),
            "min_edge_delta": float(summary["min_edge_response_rate"])
            - float(ref_summary["min_edge_response_rate"]),
            "max_edge_delta": float(summary["max_edge_response_rate"])
            - float(ref_summary["max_edge_response_rate"]),
            "degenerate_edges": summary["degenerate_edges"],
            "degenerate_edges_delta": summary["degenerate_edges"] - ref_summary["degenerate_edges"],
            "strict_between_0_and_1_edges": summary["strict_between_0_and_1_edges"],
            "rank_correlation_vs_default": rho,
            "spearman_n_chains": len(chain_order),
            "chain_mean_deltas": chain_deltas,
            "mean_abs_chain_mean_delta": _mean([abs(v) for v in chain_deltas.values()]),
            "max_abs_chain_mean_delta": abs(chain_deltas[max_chain_ref]),
            "max_abs_chain_mean_delta_chain": max_chain_ref,
            "mean_abs_edge_rate_delta": _mean([abs(v) for v in edge_deltas.values()]),
            "max_abs_edge_rate_delta": abs(edge_deltas[max_edge_ref]),
            "max_abs_edge_rate_delta_edge": max_edge_ref,
        }
    return out


def _cross_condition_ranges(
    conditions: Mapping[str, Mapping[str, Any]],
    names: Sequence[str],
) -> dict[str, Any]:
    """Per-edge and per-chain ranges across the named conditions."""
    if not names:
        raise ValueError("at least one condition is required")
    for name in names:
        if name not in conditions:
            raise ValueError(f"condition {name!r} not present")
    first = conditions[names[0]]
    first_rates = _edge_rate_map(first["chains"])
    per_edge: dict[str, dict[str, Any]] = {}
    for edge_key in first_rates:
        values: dict[str, float] = {}
        for name in names:
            cur = _edge_rate_map(conditions[name]["chains"])
            if edge_key not in cur:
                raise ValueError(f"condition {name!r} missing edge {edge_key}")
            values[name] = cur[edge_key]
        vals = list(values.values())
        lo, hi = min(vals), max(vals)
        per_edge[edge_key] = {
            "min": lo,
            "max": hi,
            "range": hi - lo,
            "mean": _mean(vals),
            "sd": population_sd(vals),
            "values": values,
        }

    chain_order = list(first["chains"])
    chain_mean_values: dict[str, dict[str, float]] = {}
    for chain_id in chain_order:
        values_by_cond: dict[str, float] = {}
        for name in names:
            chain = conditions[name]["chains"].get(chain_id)
            if chain is None:
                raise ValueError(f"condition {name!r} missing chain {chain_id}")
            values_by_cond[name] = float(chain["mean_response_rate"])
        chain_mean_values[chain_id] = values_by_cond
    chain_mean_ranges = {
        chain_id: [
            min(values.values()),
            max(values.values()),
        ]
        for chain_id, values in chain_mean_values.items()
    }

    all_edge_values = [value for entry in per_edge.values() for value in entry["values"].values()]
    max_edge_key = max(per_edge, key=lambda key: per_edge[key]["range"])
    max_sd_key = max(per_edge, key=lambda key: per_edge[key]["sd"])
    max_chain_key = max(chain_order, key=lambda cid: chain_mean_ranges[cid][1] - chain_mean_ranges[cid][0])
    return {
        "n_edges": len(per_edge),
        "per_edge": per_edge,
        "chain_mean_values": chain_mean_values,
        "chain_mean_ranges": chain_mean_ranges,
        "overall_range": [min(all_edge_values), max(all_edge_values)],
        "max_edge_range": per_edge[max_edge_key]["range"],
        "max_edge_range_key": max_edge_key,
        "mean_edge_range": _mean([entry["range"] for entry in per_edge.values()]),
        "max_edge_sd": per_edge[max_sd_key]["sd"],
        "max_edge_sd_key": max_sd_key,
        "mean_edge_sd": _mean([entry["sd"] for entry in per_edge.values()]),
        "max_chain_mean_range": chain_mean_ranges[max_chain_key][1] - chain_mean_ranges[max_chain_key][0],
        "max_chain_mean_range_chain": max_chain_key,
    }


def compute_seed_blocks(
    conditions: Mapping[str, Mapping[str, Any]],
    block_names: Sequence[str] = SEED_BLOCK_NAMES,
) -> dict[str, Any]:
    """Per-edge and per-chain stability across independent seed blocks."""
    present = [name for name in block_names if name in conditions]
    base = _cross_condition_ranges(conditions, present)
    per_edge_range: dict[str, dict[str, Any]] = {}
    for key, entry in base["per_edge"].items():
        per_edge_range[key] = {
            "min": entry["min"],
            "max": entry["max"],
            "mean": entry["mean"],
            "sd": entry["sd"],
            "values_by_block": entry["values"],
        }
    return {
        "blocks": present,
        "n_edges": base["n_edges"],
        "per_edge_range": per_edge_range,
        "chain_mean_ranges": base["chain_mean_ranges"],
        "chain_mean_values": base["chain_mean_values"],
        "overall_range": base["overall_range"],
        "max_edge_range": base["max_edge_range"],
        "max_edge_range_key": base["max_edge_range_key"],
        "mean_edge_range": base["mean_edge_range"],
        "max_edge_sd": base["max_edge_sd"],
        "max_edge_sd_key": base["max_edge_sd_key"],
        "mean_edge_sd": base["mean_edge_sd"],
        "max_chain_mean_range": base["max_chain_mean_range"],
        "max_chain_mean_range_chain": base["max_chain_mean_range_chain"],
    }


def compute_horizon_effect(
    conditions: Mapping[str, Mapping[str, Any]],
    horizon_names: Sequence[str] = HORIZON_CONDITION_NAMES,
) -> dict[str, Any]:
    """Per-edge and per-chain stability across horizons T=12/24/48."""
    present = [name for name in horizon_names if name in conditions]
    base = _cross_condition_ranges(conditions, present)
    per_edge_range: dict[str, dict[str, Any]] = {}
    for key, entry in base["per_edge"].items():
        per_edge_range[key] = {
            "min": entry["min"],
            "max": entry["max"],
            "mean": entry["mean"],
            "sd": entry["sd"],
            "values_by_condition": entry["values"],
        }
    rank_corr: dict[str, float | None] = {}
    if "default" in conditions:
        ref_chains = conditions["default"]["chains"]
        chain_order = list(ref_chains)
        ref_means = [float(ref_chains[cid]["mean_response_rate"]) for cid in chain_order]
        for name in present:
            cur_chains = conditions[name]["chains"]
            cur_means = [float(cur_chains[cid]["mean_response_rate"]) for cid in chain_order]
            rank_corr[name] = spearman_rank_correlation(ref_means, cur_means)
    return {
        "conditions": present,
        "n_edges": base["n_edges"],
        "per_edge_range": per_edge_range,
        "chain_mean_ranges": base["chain_mean_ranges"],
        "chain_mean_values": base["chain_mean_values"],
        "overall_range": base["overall_range"],
        "mean_response_rate_by_condition": {
            name: float(conditions[name]["summary"]["mean_response_rate"]) for name in present
        },
        "min_edge_by_condition": {
            name: float(conditions[name]["summary"]["min_edge_response_rate"]) for name in present
        },
        "max_edge_by_condition": {
            name: float(conditions[name]["summary"]["max_edge_response_rate"]) for name in present
        },
        "degenerate_edges_by_condition": {
            name: int(conditions[name]["summary"]["degenerate_edges"]) for name in present
        },
        "rank_correlation_vs_default": rank_corr,
        "max_edge_range": base["max_edge_range"],
        "max_edge_range_key": base["max_edge_range_key"],
        "mean_edge_range": base["mean_edge_range"],
        "max_edge_sd": base["max_edge_sd"],
        "max_edge_sd_key": base["max_edge_sd_key"],
        "mean_edge_sd": base["mean_edge_sd"],
        "max_chain_mean_range": base["max_chain_mean_range"],
        "max_chain_mean_range_chain": base["max_chain_mean_range_chain"],
    }


# ---------------------------------------------------------------------------
# Provenance and orchestration
# ---------------------------------------------------------------------------


def _utc_now() -> str:
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _relative_label(path: Path) -> str:
    try:
        return path.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        try:
            return Path(os.path.relpath(path.resolve(), ROOT.resolve())).as_posix()
        except ValueError:
            return str(path)


def _provenance(probe_versions: bool) -> dict[str, str]:
    commit = ""
    gnn_version = ""
    pymdp_version = ""
    if probe_versions:
        try:
            from .evidence import discover_gnn_commit, probe_gnn_version, probe_pymdp_version

            commit = discover_gnn_commit()
            gnn_version = probe_gnn_version()
            pymdp_version = probe_pymdp_version()
        except Exception:  # noqa: BLE001 - provenance probes are best-effort
            pass
    return {
        "gnn_commit": commit,
        "gnn_version": gnn_version,
        "pymdp_version": pymdp_version,
    }


def _resolve_conditions(
    condition_names: Sequence[str] | None,
    conditions: Sequence[Condition] | None,
    log: Callable[[str], None] | None,
) -> list[Condition]:
    if conditions is not None:
        resolved = list(conditions)
        if not resolved:
            raise ValueError("conditions must not be empty")
        if all(c.name != "default" for c in resolved):
            raise ValueError("conditions must include a 'default' condition")
    else:
        names = list(DEFAULT_CONDITION_NAMES if condition_names is None else condition_names)
        if not names:
            raise ValueError("condition_names must not be empty")
        unknown = [name for name in names if name not in CONDITION_SPECS]
        if unknown:
            raise ValueError(
                f"unknown condition(s) {unknown}; known: {sorted(CONDITION_SPECS)}"
            )
        if "default" not in names:
            if log is not None:
                log("adding required condition: default")
            names.insert(0, "default")
        deduped: list[str] = []
        for name in names:
            if name not in deduped:
                deduped.append(name)
        resolved = [CONDITION_SPECS[name] for name in deduped]
    seen: set[str] = set()
    for cond in resolved:
        if cond.name in seen:
            raise ValueError(f"duplicate condition name {cond.name!r}")
        seen.add(cond.name)
    return resolved


def run_sensitivity(
    chains_path: Path | str | None = None,
    models_dir: Path | str | None = None,
    *,
    condition_names: Sequence[str] | None = None,
    conditions: Sequence[Condition] | None = None,
    allow_partial: bool = False,
    committed_path: Path | str | None = None,
    check_committed: bool = True,
    probe_versions: bool = True,
    now: str | None = None,
    log: Callable[[str], None] | None = None,
) -> dict[str, Any]:
    """Run all sensitivity conditions and return the evidence object.

    Every condition is executed through :func:`interop.run_interop` with an
    explicit ``steps`` and ``seeds`` list, ``allow_partial``, and ``out=None``
    (no writes). For the default condition the committed
    ``evidence/interop_results.json`` is compared against the fresh run and a
    :class:`SensitivityMismatchError` is raised on any mismatch.
    """
    config_path = Path(chains_path) if chains_path is not None else DEFAULT_CHAINS_PATH
    models_root = Path(models_dir) if models_dir is not None else DEFAULT_MODELS_DIR
    committed_file = Path(committed_path) if committed_path is not None else DEFAULT_COMMITTED_PATH
    resolved = _resolve_conditions(condition_names, conditions, log)

    condition_entries: dict[str, dict[str, Any]] = {}
    default_mismatches: list[str] = []
    committed: Mapping[str, Any] | None = None
    if check_committed:
        if not committed_file.is_file():
            raise SensitivityMismatchError(f"committed interop evidence not found: {committed_file}")
        committed = json.loads(committed_file.read_text(encoding="utf-8"))

    for cond in resolved:
        if log is not None:
            log(
                f"running condition {cond.name}: steps={cond.steps} "
                f"seeds={cond.seeds[0]}..{cond.seeds[-1]} (n={len(cond.seeds)})"
            )
        raw = run_interop(
            chains_path=config_path,
            models_dir=models_root,
            steps=cond.steps,
            seeds=list(cond.seeds),
            allow_partial=allow_partial,
            out=None,
        )
        chains = condense_chains(raw)
        summary = summarize_condition(chains, raw["coverage"])
        entry: dict[str, Any] = {
            "steps": cond.steps,
            "seeds": list(cond.seeds),
            "summary": summary,
            "chains": chains,
        }
        if cond.name == "default":
            if check_committed and committed is not None:
                mismatches = confirm_default(
                    raw,
                    committed,
                    expected_steps=cond.steps,
                    expected_seeds=cond.seeds,
                )
                default_mismatches = mismatches
                if mismatches:
                    raise SensitivityMismatchError(
                        "default sensitivity run does not match committed evidence:\n"
                        + "\n".join(f" - {m}" for m in mismatches)
                    )
            entry["matches_committed_default"] = check_committed and not default_mismatches
        condition_entries[cond.name] = entry
        if log is not None:
            s = summary
            log(
                f"  {cond.name}: mean={s['mean_response_rate']:.6f} "
                f"min={s['min_edge_response_rate']:.6f} max={s['max_edge_response_rate']:.6f} "
                f"degenerate={s['degenerate_edges']}/{s['edges']} "
                f"coverage={s['coverage_models']}/{s['models_expected']}"
            )

    deltas = compute_condition_deltas(condition_entries)
    seed_blocks = compute_seed_blocks(condition_entries)
    horizon_effect = compute_horizon_effect(condition_entries)

    name_list = list(condition_entries)
    coverage_all = all(
        entry["summary"]["coverage_models"] == entry["summary"]["models_expected"]
        and not entry["summary"]["uncovered"]
        for entry in condition_entries.values()
    )
    validation = {
        "committed_default_matches": bool(check_committed and default_mismatches == []),
        "default_confirmation_ran": bool(check_committed),
        "conditions_run": name_list,
        "coverage_all_conditions": coverage_all,
        "chains_all_conditions": all(
            entry["summary"]["n_chains"] == EXPECTED_DEFAULT_CHAINS for entry in condition_entries.values()
        ),
        "edges_all_conditions": all(
            entry["summary"]["edges"] == EXPECTED_DEFAULT_EDGES for entry in condition_entries.values()
        ),
        "seed_blocks_present": list(seed_blocks["blocks"]),
        "horizon_conditions_present": list(horizon_effect["conditions"]),
    }

    source = {
        "chains_file": _relative_label(config_path),
        "models_dir": _relative_label(models_root),
        **_provenance(probe_versions),
    }

    return {
        "schema_version": SCHEMA_VERSION,
        "generated_at": now if now is not None else _utc_now(),
        "source": source,
        "conditions": condition_entries,
        "comparison": {
            "condition_deltas": deltas,
            "seed_blocks": seed_blocks,
            "horizon_effect": horizon_effect,
        },
        "validation": validation,
    }


def write_sensitivity(result: Mapping[str, Any], out: Path | str | None = None) -> Path:
    """Write the sensitivity evidence JSON (default: evidence/interop_sensitivity.json)."""
    path = Path(out) if out is not None else DEFAULT_OUT_PATH
    write_json(dict(result), path)
    return path


__all__ = [
    "CONDITION_SPECS",
    "Condition",
    "DEFAULT_CONDITION_NAMES",
    "DEFAULT_OUT_PATH",
    "EXPECTED_DEFAULT_CHAINS",
    "EXPECTED_DEFAULT_EDGES",
    "EXPECTED_DEFAULT_MAX",
    "EXPECTED_DEFAULT_MEAN",
    "EXPECTED_DEFAULT_MIN",
    "EXPECTED_DEFAULT_MODELS",
    "SCHEMA_VERSION",
    "SensitivityMismatchError",
    "average_ranks",
    "compute_condition_deltas",
    "compute_horizon_effect",
    "compute_seed_blocks",
    "condense_chains",
    "confirm_default",
    "population_sd",
    "run_sensitivity",
    "spearman_rank_correlation",
    "summarize_condition",
    "write_sensitivity",
]
