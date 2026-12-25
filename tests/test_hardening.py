"""Cross-cutting hardening regression tests for validator/report soundness."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from gnn_a16z_2027 import paths

ROOT = Path(__file__).resolve().parents[1]


def _clean_env() -> dict[str, str]:
    env = os.environ.copy()
    for key in ("GNN_HOME", "GNN_BIN", "GNN_PYTHON"):
        env.pop(key, None)
    env["PATH"] = "/usr/bin:/bin"
    return env


def test_validate_repo_script_cli_fail_closed_semantics(tmp_path):
    script = str(ROOT / "scripts" / "validate_repo.py")
    env = _clean_env()

    def run(*args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, script, *args],
            cwd=ROOT,
            env=env,
            capture_output=True,
            text=True,
            timeout=120,
        )

    missing_gnn = run("--gnn", "--codes", "M01")
    assert missing_gnn.returncode != 0
    assert "FAIL" in missing_gnn.stdout
    assert "GLOBAL ERROR" in missing_gnn.stdout

    no_gnn = run("--no-gnn", "--codes", "M01", "--verbose")
    assert no_gnn.returncode == 0, no_gnn.stdout + no_gnn.stderr
    assert "OK" in no_gnn.stdout and "M01" in no_gnn.stdout

    unknown = run("--no-gnn", "--codes", "M99")
    assert unknown.returncode != 0
    assert "unknown model code" in unknown.stdout

    empty = run("--no-gnn", "--codes", "")
    assert empty.returncode != 0
    assert "empty model-code selection" in empty.stdout

    report_path = tmp_path / "validation.json"
    written = run("--no-gnn", "--codes", "M01", "--json", "--write-report", str(report_path))
    assert written.returncode == 0, written.stdout + written.stderr
    payload = json.loads(written.stdout)
    assert payload["ok"] is True
    assert payload["gnn_validation_ran"] is False
    assert json.loads(report_path.read_text(encoding="utf-8")) == payload


def test_validate_repo_script_only_existing_zero_validated_fails(tmp_path):
    script = str(ROOT / "scripts" / "validate_repo.py")
    env = _clean_env()
    # Import in a subprocess where IDEAS_DIR is pointed at an empty temp tree.
    driver = (
        "import sys\n"
        f"sys.path.insert(0, {str(ROOT / 'src')!r})\n"
        "from pathlib import Path\n"
        "import gnn_a16z_2027.validate as v\n"
        "import importlib.util\n"
        f"spec = importlib.util.spec_from_file_location('vr', {script!r})\n"
        "mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)\n"
        f"empty = Path({str(tmp_path)!r}) / 'empty_ideas'; empty.mkdir()\n"
        "v.IDEAS_DIR = empty\n"
        "sys.argv = ['validate_repo.py', '--no-gnn', '--only-existing', '--codes', 'M01']\n"
        "raise SystemExit(mod.main())\n"
    )
    proc = subprocess.run(
        [sys.executable, "-c", driver],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert proc.returncode != 0
    assert "no ideas were validated" in proc.stdout


def test_strict_yaml_loader_rejects_duplicate_keys(tmp_path):
    path = tmp_path / "section.yaml"
    path.write_text("title: first\nthesis: real\ntitle: second\n", encoding="utf-8")
    with pytest.raises(ValueError, match="duplicate YAML key 'title'"):
        paths.load_yaml(path)
    good = tmp_path / "good.yaml"
    good.write_text("title: first\nthesis: real\n", encoding="utf-8")
    assert paths.load_yaml(good) == {"title": "first", "thesis": "real"}


@pytest.mark.parametrize("token", ["NaN", "Infinity", "-Infinity"])
def test_strict_json_loaders_reject_nonstandard_constants(tmp_path, token):
    with pytest.raises(ValueError, match="non-standard JSON constant"):
        paths.loads_json_strict(f'{{"value": {token}}}')
    path = tmp_path / "bad.json"
    path.write_text(f'{{"value": {token}}}\n', encoding="utf-8")
    with pytest.raises(ValueError, match="non-standard JSON constant"):
        paths.load_json_strict(path)


def test_write_json_rejects_nonfinite_floats(tmp_path):
    with pytest.raises(ValueError):
        paths.write_json({"value": float("inf")}, tmp_path / "out.json")
