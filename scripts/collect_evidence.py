#!/usr/bin/env python3
"""Collect source-bound GNN evidence (validate, extract, render, PyMDP rollout).

Examples:
    python scripts/collect_evidence.py --codes M01 --out-dir /tmp/evidence-M01
    python scripts/collect_evidence.py --codes M01,M02 --workers 2 --verbose
    python scripts/collect_evidence.py --only-existing --skip-simulation
    python scripts/collect_evidence.py            # requires all 46 model files

Requires a live GNN checkout: set GNN_HOME (or GNN_BIN, or put gnn on PATH).
Outputs default to ``evidence/`` and must not be committed from partial runs.
"""

from __future__ import annotations

import argparse
import shlex
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from gnn_a16z_2027 import evidence as evidence_mod  # noqa: E402
from gnn_a16z_2027.paths import EVIDENCE_DIR  # noqa: E402


def parse_codes(values: list[str] | None) -> list[str] | None:
    if not values:
        return None
    out: list[str] = []
    for value in values:
        for part in value.split(","):
            code = part.strip().upper()
            if code:
                out.append(code)
    return out or None


def build_parser() -> argparse.ArgumentParser:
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
        help=f"Evidence output directory (default: {EVIDENCE_DIR})",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=1,
        help=f"Parallel model workers, 1-{evidence_mod.MAX_WORKERS} (default: 1)",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=evidence_mod.DEFAULT_TIMEOUT,
        help=f"Per-step subprocess timeout in seconds (default: {evidence_mod.DEFAULT_TIMEOUT})",
    )
    parser.add_argument(
        "--only-existing",
        action="store_true",
        help="Skip selected codes whose model.gnn.md is missing (development mode)",
    )
    parser.add_argument(
        "--skip-simulation",
        action="store_true",
        help="Run validate/extract/render but skip the rendered PyMDP rollout",
    )
    parser.add_argument(
        "--keep-going",
        action="store_true",
        help="Continue with remaining codes after a model fails (exit is still nonzero if any failed)",
    )
    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="Print per-step progress",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.workers < 1:
        print("ERROR: --workers must be >= 1", file=sys.stderr)
        return 2
    if args.timeout <= 0:
        print("ERROR: --timeout must be > 0", file=sys.stderr)
        return 2
    if args.workers > evidence_mod.MAX_WORKERS:
        print(
            f"NOTE: capping --workers at {evidence_mod.MAX_WORKERS} (requested {args.workers})",
            file=sys.stderr,
        )

    codes = parse_codes(args.codes)
    out_dir = args.out_dir.expanduser() if args.out_dir is not None else EVIDENCE_DIR
    if argv is None:
        command = shlex.join([sys.executable, *sys.argv])
    else:
        command = shlex.join([sys.executable, "scripts/collect_evidence.py", *argv])

    try:
        result = evidence_mod.collect_evidence(
            codes=codes,
            out_dir=out_dir,
            workers=args.workers,
            timeout=args.timeout,
            only_existing=args.only_existing,
            skip_simulation=args.skip_simulation,
            keep_going=args.keep_going,
            verbose=args.verbose,
            command=command,
        )
    except evidence_mod.MissingModelFilesError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    except evidence_mod.gnn.GNNUnavailable as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    except (evidence_mod.EvidenceError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    summary = result["summary"]
    counts = summary["counts"]
    print(f"Evidence written to {result['out_dir']}")
    print(
        f"Models: {counts['models']} | GNN valid: {counts['gnn_valid']} | "
        f"Rendered: {counts['rendered']} | Executed: {counts['executed']} | "
        f"Simulated: {counts['simulated']}"
    )
    print(f"Summary: {result['summary_path']}")
    print(f"Report: {result['report_path']}")
    if not result["ok"]:
        for code, errs in result["failures"].items():
            print(f"FAILED {code}: " + "; ".join(errs), file=sys.stderr)
        if not result["validation"].get("ok"):
            print("FAILED repo validation (see validation.json)", file=sys.stderr)
        if result["not_attempted"]:
            print("NOT ATTEMPTED: " + ", ".join(result["not_attempted"]), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
