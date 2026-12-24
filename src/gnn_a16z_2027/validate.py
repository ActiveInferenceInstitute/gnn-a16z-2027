"""Structural, semantic and (optionally) GNN-pipeline validation for the corpus."""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator

from . import gnn
from .paths import (
    IDEA_DIR_RE,
    IDEAS_DIR,
    ROOT,
    SCHEMA_DIR,
    corpus_ideas,
    idea_dir,
    load_section,
    load_yaml,
    model_path,
    section_path,
)

CANONICAL_SECTIONS = [
    "GNNSection",
    "GNNVersionAndFlags",
    "ModelName",
    "ModelAnnotation",
    "StateSpaceBlock",
    "Connections",
    "InitialParameterization",
    "Equations",
    "Time",
    "ActInfOntologyAnnotation",
    "ModelParameters",
    "Footer",
    "Signature",
]
REQUIRED_GNNSECTION_VALUE = "ActInfPOMDP"
REQUIRED_ONTOLOGY_KEYS = {
    "A",
    "B",
    "C",
    "D",
    "E",
    "G",
    "s",
    "s_prime",
    "o",
    "π",
    "u",
    "t",
}


def _norm_ws(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def find_todos(obj: Any, path: str = "$") -> list[str]:
    """Return JSON-ish paths of any placeholders left in a structured section."""
    hits: list[str] = []
    if isinstance(obj, str):
        if "TODO" in obj or obj.strip() in {"", "pending", "TBD"}:
            hits.append(f"{path}={obj[:48]!r}")
    elif isinstance(obj, list):
        if not obj:
            hits.append(f"{path}=[]")
        for i, v in enumerate(obj):
            hits.extend(find_todos(v, f"{path}[{i}]"))
    elif isinstance(obj, dict):
        for k, v in obj.items():
            hits.extend(find_todos(v, f"{path}.{k}"))
    return hits


def parse_gnn_sections(text: str) -> dict[str, str]:
    """Split a GNN model file into its level-2 sections."""
    sections: dict[str, str] = {}
    current: str | None = None
    buf: list[str] = []
    for line in text.splitlines():
        m = re.match(r"^##\s+([A-Za-z0-9_]+)\s*$", line)
        if m:
            if current is not None:
                sections[current] = "\n".join(buf).strip()
            current = m.group(1)
            buf = []
        elif current is not None:
            buf.append(line)
    if current is not None:
        sections[current] = "\n".join(buf).strip()
    return sections


def parse_model_parameters(body: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for line in body.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, val = line.split(":", 1)
        out[key.strip()] = val.strip()
    return out


def validate_section_metadata(
    section: dict[str, Any], corpus_idea: dict[str, Any]
) -> list[str]:
    errs: list[str] = []
    pairs = [
        ("code", "code"),
        ("number", "number"),
        ("slug", "slug"),
        ("part", "part"),
        ("part_title", "part_title"),
        ("section", "section"),
        ("title", "title"),
        ("contributors", "contributors"),
        ("contributor_team", "contributor_team"),
        ("call_to_builders", "call_to_builders"),
    ]
    for sk, ck in pairs:
        if section.get(sk) != corpus_idea.get(ck):
            errs.append(f"section.{sk}={section.get(sk)!r} != corpus.{ck}={corpus_idea.get(ck)!r}")
    src = section.get("source", {})
    if src.get("url") != corpus_idea.get("source_url"):
        errs.append("source.url does not match corpus")
    if src.get("anchor") != corpus_idea.get("source_anchor"):
        errs.append("source.anchor does not match corpus")
    if src.get("heading") != corpus_idea.get("source_heading"):
        errs.append("source.heading does not match corpus")
    if section.get("gnn_model", {}).get("name") != corpus_idea.get("planned_model_name"):
        errs.append(
            f"gnn_model.name={section.get('gnn_model', {}).get('name')!r} "
            f"!= planned {corpus_idea.get('planned_model_name')!r}"
        )
    # Excerpt must be a verbatim substring of at least one source paragraph.
    excerpt = _norm_ws(str(src.get("excerpt", "")))
    if excerpt and "TODO" not in excerpt:
        paras = [_norm_ws(p) for p in corpus_idea.get("paragraphs", [])]
        if not any(excerpt in p for p in paras):
            errs.append("source.excerpt is not a verbatim substring of any source paragraph")
    # Semantic index ordering.
    for key in ("hidden_states", "observations", "actions"):
        items = section.get("gnn_model", {}).get(key, [])
        if [x.get("index") for x in items] != [0, 1, 2]:
            errs.append(f"gnn_model.{key} indices must be [0, 1, 2] in order")
    return errs


def validate_gnn_text(path: Path, section: dict[str, Any]) -> tuple[list[str], dict[str, Any]]:
    """Fast local checks of the GNN source text; returns errors and parsed sections."""
    errs: list[str] = []
    if not path.exists():
        return [f"missing model file {path.relative_to(ROOT)}"], {}
    text = path.read_text(encoding="utf-8")
    if "TODO" in text:
        errs.append("model.gnn.md still contains TODO placeholder text")
    secs = parse_gnn_sections(text)
    found_order = [s for s in CANONICAL_SECTIONS if s in secs]
    missing = [s for s in CANONICAL_SECTIONS if s not in secs]
    if missing:
        errs.append(f"model.gnn.md missing canonical sections: {missing}")
    # Check order of those present using their positions in the file.
    positions = []
    for s in CANONICAL_SECTIONS:
        m = re.search(rf"^##\s+{re.escape(s)}\s*$", text, flags=re.M)
        if m:
            positions.append((s, m.start()))
    if [name for name, _ in sorted(positions, key=lambda x: x[1])] != [name for name, _ in positions]:
        errs.append("canonical GNN sections are not in canonical order")
    extra = [s for s in secs if s not in CANONICAL_SECTIONS]
    if extra:
        errs.append(f"unexpected top-level sections: {extra}")
    if secs.get("GNNSection") != REQUIRED_GNNSECTION_VALUE:
        errs.append(f"GNNSection must be {REQUIRED_GNNSECTION_VALUE!r}")
    if secs.get("GNNVersionAndFlags") != "GNN v1":
        errs.append("GNNVersionAndFlags must be 'GNN v1'")
    model = section.get("gnn_model", {})
    want_name = model.get("name")
    if secs.get("ModelName") != want_name:
        errs.append(f"ModelName {secs.get('ModelName')!r} != section gnn_model.name {want_name!r}")
    horizon = model.get("horizon")
    time_body = secs.get("Time", "")
    m_h = re.search(r"ModelTimeHorizon\s*=\s*(\d+)", time_body)
    if not m_h or int(m_h.group(1)) != horizon:
        errs.append(f"Time.ModelTimeHorizon must equal horizon {horizon}")
    if not re.search(r"^Dynamic\s*$", time_body, flags=re.M):
        errs.append("Time must declare Dynamic")
    params = parse_model_parameters(secs.get("ModelParameters", ""))
    if params.get("b_tensor_order") != "action_next_state_previous_state":
        errs.append("ModelParameters.b_tensor_order must be action_next_state_previous_state")
    for key, want in (
        ("num_hidden_states", "3"),
        ("num_obs", "3"),
        ("num_actions", "3"),
        ("num_timesteps", str(horizon)),
    ):
        if params.get(key) != want:
            errs.append(f"ModelParameters.{key}={params.get(key)!r}, expected {want!r}")
    # Ontology keys.
    onto_body = secs.get("ActInfOntologyAnnotation", "")
    onto_keys = {line.split("=", 1)[0].strip() for line in onto_body.splitlines() if "=" in line}
    missing_onto = sorted(REQUIRED_ONTOLOGY_KEYS - onto_keys)
    if missing_onto:
        errs.append(f"ActInfOntologyAnnotation missing keys: {missing_onto}")
    # Parameter symbols should all be present in A/B/C/D/E blocks.
    init_body = secs.get("InitialParameterization", "")
    for sym in ("A", "B", "C", "D", "E"):
        if not re.search(rf"^{sym}\s*=", init_body, flags=re.M):
            errs.append(f"InitialParameterization missing {sym}=...")
    return errs, secs


def validate_all(
    codes: list[str] | None = None,
    run_gnn: bool = True,
    only_existing: bool = False,
) -> dict[str, Any]:
    """Validate all ideas (or a subset).

    Returns a JSON-serializable report with ``ok``, counts, and per-idea results.
    """
    schema = json.loads((SCHEMA_DIR / "section.schema.json").read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    ideas = corpus_ideas()
    corpus_by_code = {x["code"]: x for x in ideas}
    selected = [x for x in ideas if codes is None or x["code"] in codes]
    gnn_exe = gnn.find_gnn()
    use_gnn = bool(run_gnn and gnn_exe)

    report: dict[str, Any] = {
        "ok": True,
        "gnn_cli": gnn_exe,
        "gnn_validation_requested": run_gnn,
        "gnn_validation_ran": use_gnn,
        "selected_codes": [x["code"] for x in selected],
        "counts": {"selected": len(selected), "passed": 0, "failed": 0},
        "ideas": {},
        "global_errors": [],
    }

    # Corpus-level integrity.
    if len(ideas) != 46:
        report["global_errors"].append(f"corpus has {len(ideas)} ideas, expected 46")
    for field in ("code", "number", "slug", "planned_model_name"):
        dupes = [k for k, v in Counter(x[field] for x in ideas).items() if v > 1]
        if dupes:
            report["global_errors"].append(f"duplicate corpus {field}: {dupes}")
    if [x["number"] for x in ideas] != list(range(1, 47)):
        report["global_errors"].append("corpus numbering is not 1..46 in order")

    if codes is None:
        # Directory inventory.
        dirs = [p for p in IDEAS_DIR.iterdir() if p.is_dir() and not p.name.startswith(".")]
        expected = {f"{x['code']}_{x['slug']}" for x in ideas}
        actual = {p.name for p in dirs}
        missing_dirs = sorted(expected - actual)
        extra_dirs = sorted(name for name in actual - expected if name != "README.md")
        if missing_dirs:
            report["global_errors"].append(f"missing idea directories: {missing_dirs}")
        if extra_dirs:
            report["global_errors"].append(f"unexpected idea directories: {extra_dirs}")

    if not use_gnn and run_gnn:
        report["warnings"] = [
            "GNN CLI not found (set GNN_HOME or GNN_BIN); GNN pipeline validation did not run."
        ]

    for idea in selected:
        code = idea["code"]
        errs: list[str] = []
        warnings: list[str] = []
        expected_dir = f"{code}_{idea['slug']}"
        d = IDEAS_DIR / expected_dir
        if not d.exists():
            if only_existing:
                continue
            errs.append(f"missing directory ideas/{expected_dir}")
            report["ideas"][code] = {"ok": False, "errors": errs}
            continue
        sp = d / "section.yaml"
        mp = d / "model.gnn.md"
        if not sp.exists():
            errs.append("missing section.yaml")
            report["ideas"][code] = {"ok": False, "errors": errs}
            continue
        try:
            section = load_yaml(sp)
        except Exception as exc:  # noqa: BLE001
            errs.append(f"section.yaml parse error: {exc}")
            report["ideas"][code] = {"ok": False, "errors": errs}
            continue
        schema_errors = sorted(validator.iter_errors(section), key=lambda e: list(e.path))
        for e in schema_errors:
            loc = ".".join(str(x) for x in e.path) or "$"
            errs.append(f"schema {loc}: {e.message}")
        if not schema_errors:
            errs.extend(validate_section_metadata(section, idea))
        errs.extend(find_todos(section))
        gnn_secs: dict[str, Any] = {}
        gnn_errs, gnn_secs = validate_gnn_text(mp, section)
        errs.extend(gnn_errs)
        gnn_result = None
        if use_gnn and mp.exists() and not gnn_errs:
            try:
                res = gnn.validate_file(mp, strict=True)
                payload = res.payload or {}
                data = payload.get("data", {}) if isinstance(payload, dict) else {}
                gnn_ok = bool(res.ok and payload.get("status") == "success" and data.get("valid"))
                gnn_result = {
                    "ok": gnn_ok,
                    "valid": data.get("valid"),
                    "compliance": data.get("compliance"),
                    "variables_count": data.get("variables_count"),
                    "connections_count": data.get("connections_count"),
                    "error": (payload.get("error") if isinstance(payload, dict) else None),
                    "stderr_tail": res.stderr[-500:] if res.stderr else "",
                    "stdout_tail": res.stdout[-500:] if not payload else "",
                }
                if not gnn_ok:
                    errs.append(f"GNN validate --strict failed: {gnn_result}")
            except Exception as exc:  # noqa: BLE001
                errs.append(f"GNN validate error: {exc}")
        ok = not errs
        report["ideas"][code] = {
            "ok": ok,
            "errors": errs,
            "warnings": warnings,
            "dir": f"ideas/{expected_dir}",
            "model_name": section.get("gnn_model", {}).get("name") if isinstance(section, dict) else None,
            "gnn": gnn_result,
        }
        if ok:
            report["counts"]["passed"] += 1
        else:
            report["counts"]["failed"] += 1

    # Cross-idea uniqueness over all sections that parse.
    if codes is None:
        sections = {}
        for idea in ideas:
            sp = section_path(idea["code"])
            if sp.exists():
                try:
                    sections[idea["code"]] = load_yaml(sp)
                except Exception:  # noqa: BLE001
                    pass
        for field, getter in (
            ("gnn_model.name", lambda s: s.get("gnn_model", {}).get("name")),
            ("slug", lambda s: s.get("slug")),
            ("title", lambda s: s.get("title")),
        ):
            vals = [getter(s) for s in sections.values() if isinstance(s, dict)]
            for val, count in Counter(vals).items():
                if val is not None and count > 1:
                    report["global_errors"].append(f"duplicate {field}: {val!r} ({count}x)")

    report["ok"] = not report["global_errors"] and report["counts"]["failed"] == 0
    return report


def format_text_report(report: dict[str, Any], verbose: bool = False) -> str:
    lines: list[str] = []
    counts = report["counts"]
    header = (
        f"Validated {counts['passed']}/{counts['selected']} ideas "
        f"(GNN CLI: {'ran' if report['gnn_validation_ran'] else 'not run'})"
    )
    lines.append(("OK  " if report["ok"] else "FAIL") + " " + header)
    for err in report.get("global_errors", []):
        lines.append(f"  GLOBAL ERROR: {err}")
    for warn in report.get("warnings", []):
        lines.append(f"  WARNING: {warn}")
    for code, res in report["ideas"].items():
        if res["ok"]:
            if verbose:
                lines.append(f"  PASS {code} {res.get('model_name') or ''}")
        else:
            lines.append(f"  FAIL {code} ({res.get('dir', '')})")
            for e in res["errors"]:
                lines.append(f"       - {e}")
    return "\n".join(lines)
