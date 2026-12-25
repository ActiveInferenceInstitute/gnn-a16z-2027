#!/usr/bin/env python3
"""Validate structured sections and GNN models.

Examples:
    python scripts/validate_repo.py --codes M01,M02 --gnn
    python scripts/validate_repo.py --gnn --verbose
    python scripts/validate_repo.py --no-gnn
    python scripts/validate_repo.py --gnn --json --write-report evidence/validation.json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from gnn_a16z_2027.validate import format_text_report, validate_all  # noqa: E402


def parse_codes(values: list[str] | None) -> list[str] | None:
    if values is None:
        return None
    out: list[str] = []
    for v in values:
        for part in v.split(","):
            part = part.strip().upper()
            if part:
                out.append(part)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--codes", "-c", action="append", help="Comma-separated codes, e.g. M01,M02")
    ap.add_argument("--gnn", dest="gnn", action="store_true", default=True, help="Run GNN validate --strict (default)")
    ap.add_argument("--no-gnn", dest="gnn", action="store_false", help="Skip external GNN CLI validation")
    ap.add_argument("--json", action="store_true", help="Print the JSON report")
    ap.add_argument("--verbose", "-v", action="store_true")
    ap.add_argument("--only-existing", action="store_true", help="Skip codes whose directory is absent (fails if nothing is validated)")
    ap.add_argument("--write-report", type=Path, default=None, help="Write JSON report to this path")
    args = ap.parse_args()

    codes = parse_codes(args.codes)
    report = validate_all(codes=codes, run_gnn=args.gnn, only_existing=args.only_existing)
    if args.write_report:
        p = args.write_report if args.write_report.is_absolute() else ROOT / args.write_report
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(
            json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
            encoding="utf-8",
        )
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False))
    else:
        print(format_text_report(report, verbose=args.verbose))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
