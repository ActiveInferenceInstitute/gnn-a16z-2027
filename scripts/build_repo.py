#!/usr/bin/env python3
"""Build or check generated idea READMEs and the ideas/ catalog.

Examples:
    python scripts/build_repo.py
    python scripts/build_repo.py --check --verbose
    python scripts/build_repo.py --only-existing --verbose
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from gnn_a16z_2027 import catalog  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument(
        "--check",
        action="store_true",
        help="Exit nonzero if any generated README is missing or differs from expected output (no writes)",
    )
    ap.add_argument(
        "--only-existing",
        action="store_true",
        help="Dev mode: skip missing or incomplete sections with a warning and mark them pending in the catalog",
    )
    ap.add_argument("--verbose", "-v", action="store_true", help="List every expected/generated file")
    ap.add_argument(
        "--root",
        type=Path,
        default=ROOT,
        help="Repository root (default: this checkout; mainly for development and tests)",
    )
    args = ap.parse_args(argv)
    root = args.root if args.root.is_absolute() else (Path.cwd() / args.root)
    try:
        if args.check:
            result = catalog.check_repo(root, only_existing=args.only_existing)
        else:
            result = catalog.build_repo(root, only_existing=args.only_existing)
    except catalog.CatalogError as exc:
        print(f"ERROR: {exc}")
        return 1
    print(catalog.format_build_result(result, verbose=args.verbose))
    return 0 if result.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
