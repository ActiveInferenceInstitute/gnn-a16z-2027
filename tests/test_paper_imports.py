"""Load each paper entry point in a separate interpreter to expose import cycles."""

import subprocess
import sys

import pytest


@pytest.mark.parametrize("first", ["paper", "paper_render", "paper_validation"])
def test_paper_helpers_import_in_any_order(first: str) -> None:
    subprocess.run(
        [
            sys.executable,
            "-c",
            (
                "import importlib, sys\n"
                "importlib.import_module('gnn_a16z_2027.' + sys.argv[1])\n"
                "from gnn_a16z_2027 import paper, paper_render, paper_validation\n"
                "assert paper._run is paper_render._run\n"
                "assert paper._section_errors is paper_validation._section_errors\n"
            ),
            first,
        ],
        check=True,
    )
