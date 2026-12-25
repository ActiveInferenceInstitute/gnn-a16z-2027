#!/usr/bin/env python3
"""Run interoperability robustness/sensitivity conditions and write evidence JSON.

Examples:
    python scripts/run_interop_sensitivity.py --verbose
    python scripts/run_interop_sensitivity.py --conditions default,shifted_seeds
    python scripts/run_interop_sensitivity.py --check
    python scripts/run_interop_sensitivity.py --out /tmp/interop_sensitivity.json
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from gnn_a16z_2027.interop import (  # noqa: E402
    DEFAULT_CHAINS_PATH,
    DEFAULT_MODELS_DIR,
    InteropError,
)
from gnn_a16z_2027.interop_sensitivity import (  # noqa: E402
    DEFAULT_CONDITION_NAMES,
    DEFAULT_OUT_PATH,
    SensitivityMismatchError,
    run_sensitivity,
    write_sensitivity,
)


def _resolve_explicit(value: str | None, default: Path) -> Path:
    if value is None:
        return default
    p = Path(value).expanduser()
    return p if p.is_absolute() else (Path.cwd() / p)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument(
        "--out",
        default=None,
        help="Output JSON path (default: evidence/interop_sensitivity.json in the repository).",
    )
    ap.add_argument(
        "--chains",
        default=None,
        help="Chain YAML file (default: interop/chains.yaml in the repository). Relative paths resolve from cwd.",
    )
    ap.add_argument(
        "--models-dir",
        default=None,
        help="Directory holding Mxx_<slug>/model.gnn.md (default: ideas/ in the repository).",
    )
    ap.add_argument(
        "--conditions",
        default=None,
        help=(
            "Comma-separated subset of sensitivity condition names "
            f"(default: all of {', '.join(DEFAULT_CONDITION_NAMES)}). "
            "'default' is always included."
        ),
    )
    ap.add_argument(
        "--check",
        action="store_true",
        help="Recompute only the default condition, verify it matches committed evidence, and do not write output.",
    )
    ap.add_argument("--verbose", action="store_true", help="Print per-condition progress and summaries.")
    args = ap.parse_args(argv)

    chains_path = _resolve_explicit(args.chains, DEFAULT_CHAINS_PATH)
    models_dir = _resolve_explicit(args.models_dir, DEFAULT_MODELS_DIR)
    out_path = _resolve_explicit(args.out, DEFAULT_OUT_PATH)

    condition_names: list[str] | None = None
    if args.conditions is not None:
        condition_names = [part.strip() for chunk in args.conditions.split(",") for part in chunk.split()]
        condition_names = [name for name in condition_names if name]
        if not condition_names:
            print("ERROR: --conditions must name at least one condition", file=sys.stderr)
            return 2
    if args.check:
        condition_names = ["default"]

    log = (lambda msg: print(msg, file=sys.stderr)) if args.verbose else None
    try:
        result = run_sensitivity(
            chains_path=chains_path,
            models_dir=models_dir,
            condition_names=condition_names,
            committed_path=None,
            check_committed=True,
            log=log,
        )
    except (SensitivityMismatchError, InteropError, ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.check:
        default = result["conditions"]["default"]
        summary = default["summary"]
        print(
            "OK: default run matches committed evidence "
            f"(coverage {summary['coverage_models']}/{summary['models_expected']}, "
            f"chains={summary['n_chains']}, edges={summary['edges']}, "
            f"mean={summary['mean_response_rate']!r}, min={summary['min_edge_response_rate']!r}, "
            f"max={summary['max_edge_response_rate']!r})"
        )
        return 0

    write_sensitivity(result, out_path)
    print(f"Wrote {out_path}")
    for name, entry in result["conditions"].items():
        s = entry["summary"]
        print(
            f"  {name}: steps={entry['steps']} seeds={entry['seeds'][0]}..{entry['seeds'][-1]} "
            f"mean={s['mean_response_rate']:.6f} min={s['min_edge_response_rate']:.6f} "
            f"max={s['max_edge_response_rate']:.6f} degenerate={s['degenerate_edges']}/{s['edges']}"
        )
    deltas = result["comparison"]["condition_deltas"]
    print("Rank correlation of chain mean response rates vs default:")
    for name, delta in deltas.items():
        rho = delta["rank_correlation_vs_default"]
        rho_text = "n/a" if rho is None else f"{rho:.3f}"
        print(f"  {name}: rho={rho_text} mean_delta={delta['mean_response_rate_delta']:+.6f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
