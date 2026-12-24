"""Repository path and data-loading helpers."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
CORPUS_DIR = ROOT / "corpus"
IDEAS_DIR = ROOT / "ideas"
SCHEMA_DIR = ROOT / "schema"
EVIDENCE_DIR = ROOT / "evidence"
INTEROP_DIR = ROOT / "interop"
MANUSCRIPT_DIR = ROOT / "manuscript"
TEMPLATES_DIR = ROOT / "templates"

IDEA_DIR_RE = re.compile(r"^(M\d{2})_([a-z0-9]+(?:-[a-z0-9]+)*)$")


def load_yaml(path: Path) -> Any:
    """Load a YAML file with PyYAML (available in the GNN venv or project venv)."""
    import yaml

    return yaml.safe_load(path.read_text(encoding="utf-8"))


def dump_yaml(data: Any, path: Path) -> None:
    import yaml

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=110),
        encoding="utf-8",
    )


def load_corpus() -> dict[str, Any]:
    return load_yaml(CORPUS_DIR / "ideas.yaml")


def corpus_ideas() -> list[dict[str, Any]]:
    return list(load_corpus()["ideas"])


def idea_dirs() -> list[Path]:
    """All Mxx_slug directories under ideas/, sorted by code."""
    if not IDEAS_DIR.exists():
        return []
    dirs = [p for p in IDEAS_DIR.iterdir() if p.is_dir() and not p.name.startswith(".")]
    return sorted(dirs, key=lambda p: p.name)


def idea_dir(code: str) -> Path:
    for d in idea_dirs():
        m = IDEA_DIR_RE.match(d.name)
        if m and m.group(1) == code:
            return d
    raise FileNotFoundError(f"No idea directory found for {code}")


def section_path(code: str) -> Path:
    return idea_dir(code) / "section.yaml"


def model_path(code: str) -> Path:
    return idea_dir(code) / "model.gnn.md"


def load_section(code: str) -> dict[str, Any]:
    return load_yaml(section_path(code))


def load_sections(codes: list[str] | None = None) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for idea in corpus_ideas():
        code = idea["code"]
        if codes is not None and code not in codes:
            continue
        p = section_path(code)
        if p.exists():
            out[code] = load_yaml(p)
    return out


def write_json(data: Any, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
