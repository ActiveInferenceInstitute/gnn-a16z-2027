#!/usr/bin/env python3
"""Run cross-model interoperability chains and write evidence JSON.

Examples:
    python scripts/run_interop.py
    python scripts/run_interop.py --steps 24 --seeds 0,1,2,3,4,5,6,7 --out evidence/interop_results.json
    python scripts/run_interop.py --steps 12 --seeds 0,1 --json-summary
    python scripts/run_interop.py --allow-partial --out /tmp/interop_partial.json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from gnn_a16z_2027.interop import (  # noqa: E402
    DEFAULT_CHAINS_PATH,
    DEFAULT_MODELS_DIR,
    DEFAULT_OUT_PATH,
    DEFAULT_STEPS,
    InteropError,
    parse_seeds_option,
    run_interop,
)


def _resolve_explicit(value: str | None, default: Path) -> Path:
    if value is None:
        return default
    p = Path(value).expanduser()
    return p if p.is_absolute() else (Path.cwd() / p)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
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
        "--steps",
        type=int,
        default=DEFAULT_STEPS,
        help=f"Number of timesteps T per chain (default: {DEFAULT_STEPS}).",
    )
    ap.add_argument(
        "--seeds",
        default=None,
        help=(
            "Override chain seeds with a comma- or space-separated integer list "
            "(e.g. 0,1,2; a single integer runs one seed). Default: per-chain seeds from chains.yaml."
        ),
    )
    ap.add_argument(
        "--out",
        default=None,
        help="Output JSON path (default: evidence/interop_results.json in the repository).",
    )
    ap.add_argument(
        "--allow-partial",
        action="store_true",
        help="Skip chains with missing model files instead of failing (default: off).",
    )
    ap.add_argument(
        "--json-summary",
        action="store_true",
        help="Print a machine-readable JSON summary to stdout.",
    )
    args = ap.parse_args(argv)

    chains_path = _resolve_explicit(args.chains, DEFAULT_CHAINS_PATH)
    models_dir = _resolve_explicit(args.models_dir, DEFAULT_MODELS_DIR)
    out_path = _resolve_explicit(args.out, DEFAULT_OUT_PATH)

    try:
        seeds = parse_seeds_option(args.seeds)
        result = run_interop(
            chains_path=chains_path,
            models_dir=models_dir,
            steps=args.steps,
            seeds=seeds,
            allow_partial=args.allow_partial,
            out=out_path,
            log=(lambda msg: print(msg, file=sys.stderr)) if args.allow_partial else None,
        )
    except (InteropError, ValueError, OSError) as exc:
        if args.json_summary:
            print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False))
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    summary = result["summary"]
    coverage = result["coverage"]
    if args.json_summary:
        payload = {
            "ok": True,
            "out": str(out_path),
            "schema_version": result["schema_version"],
            "summary": summary,
            "coverage": coverage,
            "chains": [
                {
                    "id": chain["id"],
                    "kind": chain["kind"],
                    "mean_response_rate": chain["mean_response_rate"],
                }
                for chain in result["chains"]
            ],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    print(
        f"Ran {summary['n_chains']} chains "
        f"({summary['section_loops']} section, {summary['spanning_loops']} spanning) "
        f"at T={result['chains'][0]['steps']} steps"
    )
    for chain in result["chains"]:
        print(
            f"  {chain['id']}: mean_response_rate={chain['mean_response_rate']:.6f} "
            f"({', '.join(chain['sequence'])})"
        )
    print(
        f"Coverage: {len(coverage['models_covered'])}/{coverage['models_expected']} models covered; "
        f"uncovered={coverage['uncovered']}; chains_covering_all={coverage['chains_covering_all']}"
    )
    print(
        f"Summary: mean_response_rate={summary['mean_response_rate']:.6f} "
        f"min_edge={summary['min_edge_response_rate']:.6f} "
        f"max_edge={summary['max_edge_response_rate']:.6f}"
    )
    print(f"Wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
