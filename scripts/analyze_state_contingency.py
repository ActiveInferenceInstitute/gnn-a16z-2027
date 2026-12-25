#!/usr/bin/env python3
"""Gate-independent state-contingency and scale-free payoff analysis.

Examples:
    python scripts/analyze_state_contingency.py --verbose
    python scripts/analyze_state_contingency.py --simplex-step 0.05
    python scripts/analyze_state_contingency.py --skip-normalized --out /tmp/sc.json
    python scripts/analyze_state_contingency.py --check
    python scripts/analyze_state_contingency.py --models-git-ref 00354ec \\
        --v1-c-fallback evidence/normalized_metrics_summary.json

The default run writes ``evidence/state_contingency_summary.json`` and
``evidence/normalized_metrics_summary.json``. ``--check`` recomputes both and
compares them with committed files, ignoring volatile fields such as
``generated_at``.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from gnn_a16z_2027.state_contingency import (  # noqa: E402
    DEFAULT_MODELS_GIT_REF,
    DEFAULT_SIMPLEX_STEP,
    StateContingencyError,
    analyze_evidence,
    build_normalized_metrics,
    compare_documents,
    write_summary,
)


def _resolve(value: Path | None, default: Path) -> Path:
    if value is None:
        return default
    return value if value.is_absolute() else (ROOT / value)


def _load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise StateContingencyError(f"Missing committed JSON: {path}") from exc
    except json.JSONDecodeError as exc:
        raise StateContingencyError(f"Cannot parse {path}: {exc}") from exc


def _print_state_headline(summary: dict) -> None:
    agg = summary["aggregates"]
    hist = agg["optimal_action_count_histogram"]
    best = agg["best_ig_action_count_histogram"]
    print(
        f"state-contingency: {agg['models']} models; grid={agg['grid_points']} points; "
        f"n_optimal_actions histogram={hist}; best_ig histogram={best}; "
        f"mean entropy={agg['mean_simplex_action_entropy_normalized']:.4f}"
    )
    print(
        "  models with <2 grid-optimal actions: "
        f"{agg['models_with_effectively_single_optimal_action'] or 'none'}"
    )
    print(
        "  models with unexercised grid-optimal actions: "
        f"{agg['models_unexercised_grid_optimal_actions'] or 'none'}"
    )
    print(
        "  never-optimal-on-grid but observed: "
        f"{agg['never_optimal_on_grid_but_observed_by_model'] or 'none'}"
    )


def _print_normalized_headline(summary: dict) -> None:
    paired = summary["paired"]
    print("normalized metrics (v2 - v1, paired n=46):")
    for key in (
        "preference_gain_normalized",
        "chosen_eu_quantile",
        "preference_gain_raw",
        "chosen_eu_raw",
        "c_range",
    ):
        block = paired[key]
        ci = block.get("bootstrap_ci_95")
        ci_text = f"[{ci[0]:+.4f}, {ci[1]:+.4f}]" if ci else "n/a"
        print(
            f"  {key}: {block['baseline_mean']:.6f} -> {block['refined_mean']:.6f} "
            f"(diff {block['mean_diff']:+.6f}, CI {ci_text}, "
            f"up/down/tie={block['n_up']}/{block['n_down']}/{block['n_tie']}, "
            f"dz={block['standardized_paired_effect']})"
        )
    dec = summary.get("decomposition") or {}
    if dec:
        print(
            "  PG drop decomposition: raw "
            f"{dec['raw_preference_gain_drop']:+.6f}, within-model normalized "
            f"{dec['within_model_normalized_contribution_at_v1_scale']:+.6f} "
            f"({dec['within_model_normalized_share']:.1%}), C-scale "
            f"{dec['c_scale_contribution_at_v2_normalized_pg']:+.6f} "
            f"({dec['c_scale_share']:.1%})"
        )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--simplex-step",
        type=float,
        default=DEFAULT_SIMPLEX_STEP,
        help=f"belief-simplex grid step (default {DEFAULT_SIMPLEX_STEP})",
    )
    parser.add_argument(
        "--evidence-dir",
        type=Path,
        default=None,
        help="evidence directory (default <repo>/evidence)",
    )
    parser.add_argument(
        "--models-git-ref",
        default=DEFAULT_MODELS_GIT_REF,
        help=f"git commit/ref for v1 C vectors (default {DEFAULT_MODELS_GIT_REF})",
    )
    parser.add_argument(
        "--v1-c-fallback",
        type=Path,
        default=None,
        help="committed normalized_metrics_summary.json to use for v1 C bounds if git fails",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="state-contingency JSON output (default <evidence-dir>/state_contingency_summary.json)",
    )
    parser.add_argument(
        "--normalized-out",
        type=Path,
        default=None,
        help="normalized-metrics JSON output (default <evidence-dir>/normalized_metrics_summary.json)",
    )
    parser.add_argument(
        "--skip-normalized",
        action="store_true",
        help="do not compute or write normalized metrics",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="recompute and compare with committed JSON files; do not write",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="print per-model grid and observed-action lines",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    evidence_dir = _resolve(args.evidence_dir, ROOT / "evidence")
    out_path = _resolve(
        args.out, evidence_dir / "state_contingency_summary.json"
    )
    normalized_out = _resolve(
        args.normalized_out, evidence_dir / "normalized_metrics_summary.json"
    )
    fallback_path = _resolve(args.v1_c_fallback, ROOT) if args.v1_c_fallback else None
    try:
        state_summary = analyze_evidence(evidence_dir, step=args.simplex_step)
    except StateContingencyError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    normalized_summary = None
    if not args.skip_normalized:
        try:
            normalized_summary = build_normalized_metrics(
                evidence_dir,
                git_ref=args.models_git_ref,
                v1_fallback_path=fallback_path,
            )
        except StateContingencyError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2

    if args.verbose:
        for code in sorted(state_summary["models"]):
            entry = state_summary["models"][code]
            print(
                f"{code}: grid={entry['optimal_action_counts']} "
                f"n_opt={entry['n_optimal_actions']} H={entry['simplex_action_entropy_normalized']:.3f} "
                f"bestIG={entry['best_ig_action_counts']} ties={entry['tie_points']} "
                f"observed={entry['observed_action_counts']} "
                f"unused={entry['unused_actions']} "
                f"grid_unobserved={entry['never_observed_but_optimal_on_grid']} "
                f"grid_never_observed={entry['never_optimal_on_grid_but_observed']}"
            )
        if normalized_summary is not None:
            for code in sorted(normalized_summary["models"]):
                e = normalized_summary["models"][code]
                print(
                    f"{code}: C_range v1={e['v1']['c_range']:.4f} v2={e['v2']['c_range']:.4f} "
                    f"PG_norm {e['v1']['preference_gain_normalized']:.4f}->"
                    f"{e['v2']['preference_gain_normalized']:.4f} "
                    f"EU_q {e['v1']['chosen_eu_quantile']:.4f}->"
                    f"{e['v2']['chosen_eu_quantile']:.4f}"
                )

    if args.check:
        status = 0
        checks: list[tuple[str, object, Path]] = [
            ("state_contingency", state_summary, out_path)
        ]
        if normalized_summary is not None:
            checks.append(("normalized_metrics", normalized_summary, normalized_out))
        for label, fresh, path in checks:
            try:
                committed = _load_json(path)
            except StateContingencyError as exc:
                print(f"ERROR: {exc}", file=sys.stderr)
                status = 2
                continue
            mismatches = compare_documents(fresh, committed)
            if mismatches:
                print(
                    f"CHECK FAILED: {label} differs from {path} "
                    f"({len(mismatches)} mismatches)",
                    file=sys.stderr,
                )
                for line in mismatches[:25]:
                    print(f"  {line}", file=sys.stderr)
                if len(mismatches) > 25:
                    print(f"  ... and {len(mismatches) - 25} more", file=sys.stderr)
                status = 1
            else:
                print(f"CHECK OK: {label} matches {path}")
        return status

    try:
        write_summary(state_summary, out_path)
        print(f"Wrote {out_path}")
        _print_state_headline(state_summary)
        if normalized_summary is not None:
            write_summary(normalized_summary, normalized_out)
            print(f"Wrote {normalized_out}")
            _print_normalized_headline(normalized_summary)
    except StateContingencyError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
