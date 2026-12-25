#!/usr/bin/env python3
"""Build the full-page cover and per-idea graphical abstracts from committed evidence.

Examples:
    python scripts/build_graphical_abstracts.py --codes M01 --out-dir /tmp/ga --verbose
    python scripts/build_graphical_abstracts.py --out-dir manuscript/figures --verbose
    python scripts/build_graphical_abstracts.py --check --out-dir manuscript/figures

By default this writes the cover PNG/PDF plus 46 idea PNG/PDF pairs (47 plates,
94 files) under the output directory: ``graphical_abstract_cover.{png,pdf}`` and
``abstracts/Mxx.{png,pdf}``. Matplotlib and NumPy are required to build plates,
not to import the pure helpers. The implementation lives in
:mod:`gnn_a16z_2027.abstracts`; this entry point only makes the repository root
importable.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from gnn_a16z_2027.abstracts import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
