#!/usr/bin/env python3
"""Build print-first per-model and corpus-level figures from committed evidence.

Examples:
    python scripts/build_visualizations.py --codes M01 --out-dir /tmp/vis-M01 --verbose
    python scripts/build_visualizations.py --codes M01 --out-dir /tmp/vis-M01 --formats png
    python scripts/build_visualizations.py --out-dir manuscript/figures
    python scripts/build_visualizations.py --check --out-dir manuscript/figures

By default this writes 46 model PNGs + 46 model PDFs and 3 summary PNGs + 3
summary PDFs under the output directory (98 files). The implementation lives in
:mod:`gnn_a16z_2027.visualize`; this entry point only makes the repository root
importable. Matplotlib and NumPy are required for building figures, not for
importing pure helpers.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from gnn_a16z_2027.visualize import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
