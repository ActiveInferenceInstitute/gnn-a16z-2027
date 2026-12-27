#!/usr/bin/env python3
"""Prepare a new, model-only target for a GNN backend survey."""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from gnn_a16z_2027.survey import stage  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--codes", help="Comma-separated codes, default all 46 models")
    parser.add_argument(
        "--joint",
        action="store_true",
        help="Export verified derived joint tables instead of original source bytes",
    )
    args = parser.parse_args()
    try:
        print(
            stage(args.destination, None if args.codes is None else args.codes.split(","), joint=args.joint)
        )
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
