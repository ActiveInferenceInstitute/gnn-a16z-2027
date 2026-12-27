import hashlib
import json
from pathlib import Path

import pytest

from gnn_a16z_2027.interop import parse_model_file
from gnn_a16z_2027.paths import model_path
from gnn_a16z_2027.survey import stage


def test_source_isolation_and_destination(tmp_path: Path) -> None:
    root = tmp_path / "inputs"
    folder = stage(root, ["m02", "m01", "M02"])
    rows = json.loads((root / "sources.json").read_text())
    assert [r["code"] for r in rows] == ["M01", "M02"]
    assert sorted(p.name for p in folder.iterdir()) == [r["staged"] for r in rows]
    for row in rows:
        assert (folder / row["staged"]).read_bytes() == model_path(row["code"]).read_bytes()
        assert row["sha256"] == row["staged_sha256"]
    with pytest.raises(FileExistsError):
        stage(root, ["M01"])
    with pytest.raises(ValueError, match="Unknown"):
        stage(tmp_path / "invalid", ["wrong"])
    assert not (tmp_path / "invalid").exists()


def test_joint_view_replays_every_table(tmp_path: Path) -> None:
    folder = stage(tmp_path / "inputs", joint=True)
    rows = json.loads((folder.parent / "sources.json").read_text())
    assert len(rows) == 46
    for row in rows:
        path = folder / row["staged"]
        source = parse_model_file(model_path(row["code"]))
        derived = parse_model_file(path)
        assert source.factorized and not derived.factorized
        assert row["representation"] == "joint"
        assert hashlib.sha256(path.read_bytes()).hexdigest() == row["staged_sha256"] != row["sha256"]
        for key in "ABCDE":
            assert getattr(source, key) == getattr(derived, key)
