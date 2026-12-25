#!/usr/bin/env python3
"""Run the v3 robustness, sensitivity, and paired-effect analysis.

Examples:
    python scripts/run_robustness.py --verbose
    python scripts/run_robustness.py --modes paired
    python scripts/run_robustness.py --modes multiseed,sensitivity --codes M01,M02 --seeds 0,1

The default command re-runs all 46 models for seeds 0-4 and the seven parameter
conditions (552 in-process PyMDP rollouts), pairs the frozen v1 baseline with the
v2 refined summary, and writes ``evidence/robustness_summary.json``.

Requires an interpreter with the live GNN package and PyMDP for the multiseed
and sensitivity modes (use the GNN checkout's ``.venv/bin/python``). The paired
mode alone needs only the project environment and committed evidence.
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from gnn_a16z_2027.paths import EVIDENCE_DIR  # noqa: E402
from gnn_a16z_2027.robustness import (  # noqa: E402
    DEFAULT_BOOTSTRAP_RESAMPLES,
    DEFAULT_MODES,
    DEFAULT_SEEDS,
    RobustnessError,
    run_robustness,
)


def parse_codes(values: list[str] | None) -> list[str] | None:
    if not values:
        return None
    out: list[str] = []
    for value in values:
        for part in value.split(","):
            code = part.strip().upper()
            if code and code not in out:
                out.append(code)
    return out or None


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--out",
        default="evidence/robustness_summary.json",
        help="output JSON path (default: evidence/robustness_summary.json)",
    )
    parser.add_argument(
        "--modes",
        default=",".join(DEFAULT_MODES),
        help="comma-separated modes from paired,multiseed,sensitivity (default: all)",
    )
    parser.add_argument(
        "--seeds",
        default=",".join(str(seed) for seed in DEFAULT_SEEDS),
        help="comma-separated nonnegative seeds (default: 0,1,2,3,4)",
    )
    parser.add_argument(
        "--codes",
        action="append",
        help="optional model codes (repeatable or comma-separated); default: all 46",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="print per-mode and per-model digest lines in addition to progress",
    )
    parser.add_argument(
        "--bootstrap-resamples",
        type=int,
        default=DEFAULT_BOOTSTRAP_RESAMPLES,
        help="paired bootstrap resamples (default: 10000)",
    )
    return parser


def _print_headline(summary: dict) -> None:
    multiseed = summary.get("multiseed") or {}
    overall = multiseed.get("overall") or {}
    if overall.get("model_seeds"):
        print(
            "multiseed: "
            f"{overall.get('thresholds_passed')}/{overall.get('model_seeds')} model-seeds passed; "
            f"{overall.get('models_passing_all_seeds')}/{overall.get('models')} models passed all seeds"
        )
    sensitivity = summary.get("sensitivity") or {}
    comparison = sensitivity.get("summary_comparison") or {}
    if comparison:
        baseline = comparison.get(sensitivity.get("baseline_condition", "baseline"), {})
        drops = sorted(
            (
                (value.get("delta_gates_passed", 0), condition)
                for condition, value in comparison.items()
                if condition != sensitivity.get("baseline_condition", "baseline")
            ),
            key=lambda item: (item[0], item[1]),
        )
        worst = drops[0] if drops else None
        print(
            "sensitivity: "
            f"{baseline.get('gates_passed', 0)} gates passed at baseline; "
            + (f"worst condition {worst[1]} ({worst[0]:+d} gates)" if worst else "no conditions")
        )
    paired = summary.get("paired_analysis") or {}
    if paired.get("n"):
        transitions = paired.get("gate_transitions") or {}
        print(
            "paired: "
            f"n={paired.get('n')}; gate transitions {transitions}; "
            f"McNemar p={paired.get('mcnemar_or_binomial_p')}"
        )
    validation = summary.get("validation") or {}
    print(
        "validation: "
        f"seed0_match={validation.get('seed0_matches_official')} "
        f"max_diff={validation.get('max_seed0_abs_difference')} "
        f"sims={validation.get('total_simulations')} "
        f"matrix_errors={validation.get('matrix_validation_errors')} "
        f"simulation_errors={validation.get('simulation_errors')}"
    )
    print(f"runtime: {validation.get('runtime_seconds', 0.0):.1f}s")


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    out_path = Path(args.out)
    if not out_path.is_absolute():
        out_path = ROOT / out_path

    def progress(message: str) -> None:
        print(message, file=sys.stderr, flush=True)

    started = time.monotonic()
    try:
        summary = run_robustness(
            codes=parse_codes(args.codes),
            modes=[args.modes],
            seeds=[args.seeds],
            evidence_dir=EVIDENCE_DIR,
            out_path=out_path,
            progress=progress,
            bootstrap_resamples=args.bootstrap_resamples,
        )
    except RobustnessError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    print(f"wrote {out_path}", file=sys.stderr)
    _print_headline(summary)
    if args.verbose:
        source = summary.get("source") or {}
        print(
            "source: "
            f"active={source.get('active_summary_label')} baseline={source.get('baseline_label')} "
            f"gnn={source.get('gnn_version')}@{str(source.get('gnn_commit'))[:12]} "
            f"pymdp={source.get('pymdp_version')}"
        )
        print(f"wall_clock: {time.monotonic() - started:.1f}s", file=sys.stderr)

    validation = summary.get("validation") or {}
    if validation.get("seed0_matches_official") is False:
        print(
            "ERROR: in-process seed 0 does NOT reproduce the committed official evidence; "
            f"{validation.get('seed0_mismatch_count')} mismatch(es), "
            f"max abs difference {validation.get('max_seed0_abs_difference')}.",
            file=sys.stderr,
        )
        for mismatch in validation.get("seed0_mismatches") or []:
            print(f"  {mismatch}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
