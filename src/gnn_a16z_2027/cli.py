"""Command-line entry point for gnn-a16z-2027.

``validate`` runs the repository validator (structured sections, strict local
matrix checks, and live GNN validation unless ``--no-gnn`` is passed). The
other pipeline stages are standalone scripts under ``scripts/``.
"""

from __future__ import annotations

import argparse
import sys


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="gnn-a16z")
    sub = parser.add_subparsers(dest="command")
    p_val = sub.add_parser("validate", help="Validate structured sections and GNN models")
    p_val.add_argument("--codes", "-c", action="append")
    p_val.add_argument("--no-gnn", action="store_true")
    p_val.add_argument("--only-existing", action="store_true")
    p_val.add_argument("--verbose", "-v", action="store_true")
    args = parser.parse_args(argv)
    if args.command == "validate":
        from .validate import format_text_report, validate_all

        codes = None
        if args.codes is not None:
            codes = [
                c.strip().upper()
                for v in args.codes
                for c in v.split(",")
                if c.strip()
            ]
        report = validate_all(
            codes=codes,
            run_gnn=not args.no_gnn,
            only_existing=args.only_existing,
        )
        print(format_text_report(report, verbose=args.verbose))
        return 0 if report["ok"] else 1
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
