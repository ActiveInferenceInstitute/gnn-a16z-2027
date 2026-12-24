"""Thin wrapper around the external GNN CLI (validate / extract / render / run).

The GNN pipeline is an external dependency of this repository. Point ``GNN_HOME``
at a checkout of ActiveInferenceInstitute/Generalized_Notation_Notation whose
``.venv/bin/gnn`` is installed, or set ``GNN_BIN`` directly, or put ``gnn`` on
PATH. This module never vendors or modifies the GNN repository.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any


class GNNUnavailable(RuntimeError):
    """Raised when no GNN CLI can be located."""


@dataclass(frozen=True)
class GNNResult:
    ok: bool
    command: list[str]
    returncode: int
    payload: dict[str, Any] | None
    stdout: str
    stderr: str


def find_gnn() -> str | None:
    """Locate a GNN CLI executable without hard-coding a user-specific checkout."""
    explicit = os.environ.get("GNN_BIN")
    if explicit and Path(explicit).exists():
        return explicit
    home = os.environ.get("GNN_HOME")
    if home:
        root = Path(home).expanduser()
        for candidate in (root / ".venv" / "bin" / "gnn", root / "bin" / "gnn"):
            if candidate.exists():
                return str(candidate)
    on_path = shutil.which("gnn")
    if on_path:
        return on_path
    return None


def gnn_python() -> str | None:
    """Locate a Python interpreter that can import gnn (for running rendered scripts)."""
    for var in ("GNN_PYTHON",):
        val = os.environ.get(var)
        if val and Path(val).exists():
            return val
    home = os.environ.get("GNN_HOME")
    if home:
        candidate = Path(home).expanduser() / ".venv" / "bin" / "python"
        if candidate.exists():
            return str(candidate)
    gnn_bin = find_gnn()
    if gnn_bin:
        candidate = Path(gnn_bin).parent / "python"
        if candidate.exists():
            return str(candidate)
    return None


def gnn_root() -> str | None:
    """Return the GNN checkout root when GNN_HOME or a .venv layout reveals it."""
    home = os.environ.get("GNN_HOME")
    if home and (Path(home).expanduser() / "src" / "gnn").is_dir():
        return str(Path(home).expanduser().resolve())
    gnn_bin = find_gnn()
    if gnn_bin:
        candidate = Path(gnn_bin).parent.parent.parent
        if (candidate / "src" / "gnn").is_dir():
            return str(candidate)
    return None


def call_gnn(args: list[str], timeout: int = 300) -> GNNResult:
    """Run a gnn subcommand and parse its JSON stdout envelope when present."""
    exe = find_gnn()
    if exe is None:
        raise GNNUnavailable(
            "No GNN CLI found. Set GNN_HOME to a Generalized_Notation_Notation checkout "
            "with .venv installed, set GNN_BIN, or put gnn on PATH."
        )
    cmd = [exe, *args]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    payload = None
    text = proc.stdout.strip()
    if text:
        try:
            payload = json.loads(text)
        except json.JSONDecodeError:
            # Some commands log before the JSON envelope; try the last JSON object.
            start = text.find("{")
            if start >= 0:
                try:
                    payload = json.loads(text[start:])
                except json.JSONDecodeError:
                    payload = None
    return GNNResult(
        ok=proc.returncode == 0,
        command=cmd,
        returncode=proc.returncode,
        payload=payload,
        stdout=proc.stdout,
        stderr=proc.stderr,
    )


def validate_file(path: Path, strict: bool = True) -> GNNResult:
    args = ["validate", str(path), "--json"]
    if strict:
        args.append("--strict")
    return call_gnn(args)


def extract_file(path: Path) -> GNNResult:
    return call_gnn(["extract", str(path), "--json"])


def render_file(path: Path, framework: str = "pymdp", output: Path | None = None) -> GNNResult:
    args = ["render", str(path), "--framework", framework, "--json"]
    if output is not None:
        args += ["--output", str(output)]
    return call_gnn(args, timeout=600)


def run_rendered_script(
    artifact: Path,
    cwd: Path,
    python_exe: str | None = None,
    timeout: int = 300,
    extra_env: dict[str, str] | None = None,
) -> subprocess.CompletedProcess[str]:
    """Run a rendered PyMDP script in a clean working directory."""
    python_exe = python_exe or gnn_python()
    if python_exe is None:
        raise GNNUnavailable("No Python interpreter with GNN/PyMDP found (set GNN_PYTHON or GNN_HOME).")
    env = os.environ.copy()
    root = gnn_root()
    if root:
        env["GNN_PROJECT_ROOT"] = root
    env.setdefault("JAX_PLATFORMS", "cpu")
    env.setdefault("PYTHONWARNINGS", "ignore")
    if extra_env:
        env.update(extra_env)
    cwd.mkdir(parents=True, exist_ok=True)
    return subprocess.run(
        [python_exe, str(artifact.resolve())],
        cwd=str(cwd),
        capture_output=True,
        text=True,
        timeout=timeout,
        env=env,
    )
