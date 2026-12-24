#!/usr/bin/env python3
"""Build the reproducible IMRAD manuscript from structured repository artifacts.

Examples:
    python scripts/build_paper.py
    python scripts/build_paper.py --skip-pdf
    python scripts/build_paper.py --allow-partial --out-dir /tmp/paper-partial --skip-pdf
    python scripts/build_paper.py --check
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from gnn_a16z_2027.paper import (  # noqa: E402
    PAPER_SLUG,
    PaperBuildError,
    PaperInputError,
    build_paper,
    check_paper,
)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument(
        "--allow-partial",
        action="store_true",
        help="Development build from available complete sections/evidence; marks outputs as partial",
    )
    ap.add_argument(
        "--out-dir",
        type=Path,
        default=None,
        help="Output directory (default: <root>/manuscript)",
    )
    ap.add_argument(
        "--skip-pdf",
        action="store_true",
        help="Skip PDF compilation (Markdown, LaTeX, HTML, and model cards are still written)",
    )
    ap.add_argument(
        "--check",
        action="store_true",
        help="Check input completeness and existing outputs instead of building",
    )
    ap.add_argument(
        "--root",
        type=Path,
        default=None,
        help="Repository root to read inputs from (default: this repository)",
    )
    args = ap.parse_args(argv)

    root = (args.root if args.root is not None else ROOT).resolve()
    out_dir = args.out_dir.resolve() if args.out_dir is not None else root / "manuscript"

    if args.check:
        report = check_paper(
            root=root,
            out_dir=out_dir,
            allow_partial=args.allow_partial,
            skip_pdf=args.skip_pdf,
        )
        if report["ok"]:
            print(
                f"OK  paper inputs and outputs check passed "
                f"({report['n_complete_sections']} complete sections; {report['out_dir']})"
            )
            return 0
        print("FAIL paper check", file=sys.stderr)
        for err in report["errors"]:
            print(f"  - {err}", file=sys.stderr)
        return 1

    try:
        report = build_paper(
            root=root,
            out_dir=out_dir,
            allow_partial=args.allow_partial,
            skip_pdf=args.skip_pdf,
        )
    except PaperInputError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    except PaperBuildError as exc:
        print(f"Paper build failed: {exc}", file=sys.stderr)
        return 1

    mode = "partial development build" if report["partial"] else "full build"
    print(
        f"OK  built {PAPER_SLUG} ({mode}; {report['n_models_included']} models"
        + (f"; PDF engine: {report['pdf_engine']}" if report.get("pdf_engine") else "")
        + ")"
    )
    for label in ("md", "tex", "html", "pdf"):
        if label in report["outputs"]:
            print(f"  {label}: {report['outputs'][label]}")
    print(f"  manifest: {report['manifest']}")
    if report.get("incomplete_sections"):
        print(
            "  skipped incomplete sections: "
            + ", ".join(report["incomplete_sections"])
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
