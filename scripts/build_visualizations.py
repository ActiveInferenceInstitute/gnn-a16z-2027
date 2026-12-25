#!/usr/bin/env python3
"""Build per-model and corpus-level figures from committed GNN/PyMDP evidence.

Examples:
    python scripts/build_visualizations.py --codes M01 --out-dir /tmp/vis-M01 --verbose
    python scripts/build_visualizations.py --out-dir manuscript/figures
    python scripts/build_visualizations.py --check

The implementation lives in :mod:`gnn_a16z_2027.visualize`; this entry point
only makes the repository root importable. Matplotlib and NumPy are required for
building or checking images, not for importing the module.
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
