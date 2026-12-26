"""Structural, semantic and (optionally) GNN-pipeline validation for the corpus."""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator

from . import gnn
from .paths import (
    IDEAS_DIR,
    ROOT,
    SCHEMA_DIR,
    corpus_ideas,
    load_json_strict,
    load_yaml,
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
PLACEHOLDER_RE = re.compile(
    r"\b(?:TODO|TBD|FIXME)\b|\{\{[^{}\n]*\}\}|\{\{",
    re.IGNORECASE,
)


def _norm_ws(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def find_placeholder_matches(text: str) -> list[str]:
    """Return case-insensitive placeholder hits (token plus 1-based line)."""
    hits: list[str] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        for match in PLACEHOLDER_RE.finditer(line):
            hits.append(f"{match.group(0)!r} at line {lineno}")
    return hits


def find_todos(obj: Any, path: str = "$") -> list[str]:
    """Return JSON-ish paths of any placeholders left in a structured section."""
    hits: list[str] = []
    if isinstance(obj, str):
        stripped = obj.strip()
        if (
            PLACEHOLDER_RE.search(obj)
            or stripped == ""
            or stripped.casefold() == "pending"
        ):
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


def _unwrap_vector(value: Any) -> Any:
    """Unwrap GNN's ``{(x, y, z)}`` single-row vector literal to a list."""
    if (
        isinstance(value, (list, tuple))
        and len(value) == 1
        and isinstance(value[0], (list, tuple))
    ):
        return value[0]
    return value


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
    if excerpt and "TODO" not in excerpt.upper():
        paras = [_norm_ws(p) for p in corpus_idea.get("paragraphs", [])]
        if not any(excerpt in p for p in paras):
            errs.append("source.excerpt is not a verbatim substring of any source paragraph")
    # Semantic index ordering and factor/modality/action shape checks.
    model = section.get("gnn_model", {}) if isinstance(section.get("gnn_model"), dict) else {}
    for key, lo, hi in (("hidden_states", 2, 2), ("observations", 2, 4), ("actions", 2, 4)):
        items = model.get(key, [])
        if not isinstance(items, list) or not (lo <= len(items) <= hi):
            errs.append(f"gnn_model.{key} must list {lo}-{hi} entries")
            continue
        if [x.get("index") for x in items] != list(range(len(items))):
            errs.append(f"gnn_model.{key} indices must be 0..{len(items) - 1} in order")
        for x in items:
            if key in ("hidden_states", "observations"):
                gnn_name = str(x.get("gnn_name", ""))
                prefix = "s_" if key == "hidden_states" else "o_"
                if not re.match(rf"^{prefix}[a-z][a-z0-9_]*$", gnn_name):
                    errs.append(f"gnn_model.{key} gnn_name {gnn_name!r} must match {prefix}<snake_case>")
                levels = x.get("levels", [])
                if not isinstance(levels, list) or len(levels) != int(x.get("size", -1)):
                    errs.append(f"gnn_model.{key} {gnn_name}: levels length must equal size")
        names = [str(x.get("gnn_name", "")) for x in items if key != "actions"]
        if key != "actions" and len(names) != len(set(names)):
            errs.append(f"gnn_model.{key} gnn_name values must be unique")
    custom = model.get("custom_elements", [])
    if not isinstance(custom, list) or not (4 <= len(custom) <= 8):
        errs.append("gnn_model.custom_elements must list 4-8 entries")
    elif len({c.get("name") for c in custom if isinstance(c, dict)}) != len(custom):
        errs.append("gnn_model.custom_elements names must be unique")
    return errs


def validate_gnn_text(path: Path, section: dict[str, Any]) -> tuple[list[str], dict[str, Any]]:
    """Fast local checks of the GNN source text; returns errors and parsed sections."""
    errs: list[str] = []
    if not path.exists():
        try:
            rel = path.relative_to(ROOT)
        except ValueError:
            rel = Path(path.name)
        return [f"missing model file {rel}"], {}
    text = path.read_text(encoding="utf-8")
    placeholder_hits = find_placeholder_matches(text)
    if placeholder_hits:
        errs.append(
            "model.gnn.md still contains placeholder text: "
            + ", ".join(placeholder_hits[:8])
        )
    secs = parse_gnn_sections(text)
    missing = [s for s in CANONICAL_SECTIONS if s not in secs]
    if missing:
        errs.append(f"model.gnn.md missing canonical sections: {missing}")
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
    gnnsection = secs.get("GNNSection")
    if gnnsection not in ("ActInfFactored", "ActInfPOMDP"):
        errs.append(f"GNNSection must be 'ActInfFactored' (or legacy 'ActInfPOMDP'), got {gnnsection!r}")
    if secs.get("GNNVersionAndFlags") != "GNN v1":
        errs.append("GNNVersionAndFlags must be 'GNN v1'")
    model = section.get("gnn_model", {}) if isinstance(section.get("gnn_model"), dict) else {}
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
    if params.get("b_tensor_order") not in (None, "action_next_state_previous_state"):
        errs.append(
            "ModelParameters.b_tensor_order must be action_next_state_previous_state when declared"
        )
    if "num_timesteps" in params:
        try:
            if int(params["num_timesteps"]) != horizon:
                errs.append(f"ModelParameters.num_timesteps={params['num_timesteps']!r}, expected {horizon!r}")
        except ValueError:
            errs.append("ModelParameters.num_timesteps must be an integer")
    else:
        errs.append("ModelParameters must declare num_timesteps")
    for key in ("num_hidden_states", "num_obs", "num_actions"):
        if key not in params:
            errs.append(f"ModelParameters must declare {key}")
        else:
            try:
                if int(params[key]) < 1:
                    errs.append(f"ModelParameters.{key} must be positive")
            except ValueError:
                errs.append(f"ModelParameters.{key} must be an integer")
    # Ontology annotation: must map the declared factor/modality/action variables.
    onto_body = secs.get("ActInfOntologyAnnotation", "")
    onto_keys = {line.split("=", 1)[0].strip() for line in onto_body.splitlines() if "=" in line}
    if not onto_keys:
        errs.append("ActInfOntologyAnnotation must contain variable mappings")
    else:
        for item in list(model.get("hidden_states", []) or []) + list(model.get("observations", []) or []):
            gnn_name = str(item.get("gnn_name", ""))
            if gnn_name and gnn_name not in onto_keys:
                errs.append(f"ActInfOntologyAnnotation missing mapping for {gnn_name}")
    # Independent factored/classic parse and matrix validation via interop.py.
    try:
        from .interop import ModelParseError, parse_model_file
    except Exception as exc:  # pragma: no cover - internal import failure
        errs.append(f"cannot import interop parser: {exc}")
    else:
        try:
            parsed_model = parse_model_file(path)
        except ModelParseError as exc:
            errs.append(f"GNN matrix contract failed: {exc}")
        else:
            if parsed_model.n_actions != len(model.get("actions", []) or []):
                errs.append(
                    f"parsed action count {parsed_model.n_actions} != section actions {len(model.get('actions', []) or [])}"
                )
            if model.get("hidden_states"):
                want_factors = [str(x.get("gnn_name")) for x in model.get("hidden_states", [])]
                have_factors = [str(x.get("gnn_name")) for x in parsed_model.factors]
                if have_factors and have_factors != want_factors:
                    errs.append(f"model state factors {have_factors} != section {want_factors}")
            if model.get("observations"):
                want_mods = [str(x.get("gnn_name")) for x in model.get("observations", [])]
                have_mods = [str(x.get("gnn_name")) for x in parsed_model.modalities]
                if have_mods and have_mods != want_mods:
                    errs.append(f"model observation modalities {have_mods} != section {want_mods}")
    return errs, secs


def _sanitized_gnn_cli(exe: str | None) -> str | None:
    if not exe:
        return None
    p = Path(exe)
    try:
        return p.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        return p.name


def validate_all(
    codes: list[str] | None = None,
    run_gnn: bool = True,
    only_existing: bool = False,
) -> dict[str, Any]:
    """Validate all ideas (or a subset).

    Returns a JSON-serializable report with ``ok``, counts, and per-idea results.
    Unknown/empty code selections, zero validated ideas, and a missing GNN CLI
    when GNN validation is requested all make ``ok`` false.
    """
    schema = load_json_strict(SCHEMA_DIR / "section.schema.json")
    validator = Draft202012Validator(schema)
    ideas = corpus_ideas()
    known_codes = [x["code"] for x in ideas]
    gnn_exe = gnn.find_gnn()

    report: dict[str, Any] = {
        "ok": False,
        "gnn_cli": _sanitized_gnn_cli(gnn_exe),
        "gnn_validation_requested": bool(run_gnn),
        "gnn_validation_ran": False,
        "selected_codes": [],
        "counts": {"selected": 0, "passed": 0, "failed": 0},
        "ideas": {},
        "global_errors": [],
        "skipped_codes": [],
    }

    normalized_codes: list[str] | None = None
    if codes is not None:
        normalized_codes = []
        for raw in codes:
            code = str(raw).strip().upper()
            if code and code not in normalized_codes:
                normalized_codes.append(code)
        if not normalized_codes:
            report["global_errors"].append("empty model-code selection")
        else:
            unknown = sorted(c for c in normalized_codes if c not in set(known_codes))
            if unknown:
                report["global_errors"].append(f"unknown model code(s): {', '.join(unknown)}")

    selected = [
        x for x in ideas if normalized_codes is None or x["code"] in normalized_codes
    ]
    if not selected and not report["global_errors"]:
        report["global_errors"].append("no ideas selected for validation")

    report["selected_codes"] = [x["code"] for x in selected]
    report["counts"]["selected"] = len(selected)
    use_gnn = bool(run_gnn and gnn_exe)
    if run_gnn and not gnn_exe:
        report["global_errors"].append(
            "GNN validation requested but no GNN CLI was found "
            "(set GNN_HOME or GNN_BIN; use --no-gnn for in-repo checks only)"
        )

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
        # Directory inventory. With --only-existing, missing directories are
        # recorded as skipped selected codes instead of global errors.
        dirs = [p for p in IDEAS_DIR.iterdir() if p.is_dir() and not p.name.startswith(".")]
        expected = {f"{x['code']}_{x['slug']}" for x in ideas}
        actual = {p.name for p in dirs}
        missing_dirs = sorted(expected - actual)
        extra_dirs = sorted(name for name in actual - expected if name != "README.md")
        if missing_dirs and not only_existing:
            report["global_errors"].append(f"missing idea directories: {missing_dirs}")
        if extra_dirs:
            report["global_errors"].append(f"unexpected idea directories: {extra_dirs}")

    counts = report["counts"]

    def record(code: str, entry: dict[str, Any]) -> None:
        report["ideas"][code] = entry
        if entry.get("ok"):
            counts["passed"] += 1
        else:
            counts["failed"] += 1

    gnn_ran = False
    for idea in selected:
        code = idea["code"]
        errs: list[str] = []
        warnings: list[str] = []
        expected_dir = f"{code}_{idea['slug']}"
        dir_rel = f"ideas/{expected_dir}"
        d = IDEAS_DIR / expected_dir
        if not d.exists():
            if only_existing:
                report["skipped_codes"].append(code)
                continue
            errs.append(f"missing directory {dir_rel}")
            record(
                code,
                {
                    "ok": False,
                    "errors": errs,
                    "warnings": warnings,
                    "dir": dir_rel,
                    "model_name": idea.get("planned_model_name"),
                    "gnn": None,
                },
            )
            continue
        sp = d / "section.yaml"
        mp = d / "model.gnn.md"
        if not sp.exists():
            errs.append("missing section.yaml")
            record(
                code,
                {
                    "ok": False,
                    "errors": errs,
                    "warnings": warnings,
                    "dir": dir_rel,
                    "model_name": idea.get("planned_model_name"),
                    "gnn": None,
                },
            )
            continue
        try:
            raw_section = sp.read_text(encoding="utf-8")
        except OSError as exc:
            errs.append(f"section.yaml read error: {exc}")
            record(
                code,
                {
                    "ok": False,
                    "errors": errs,
                    "warnings": warnings,
                    "dir": dir_rel,
                    "model_name": idea.get("planned_model_name"),
                    "gnn": None,
                },
            )
            continue
        section_placeholders = find_placeholder_matches(raw_section)
        if section_placeholders:
            errs.append(
                "section.yaml contains placeholder text: "
                + ", ".join(section_placeholders[:8])
            )
        try:
            section = load_yaml(sp)
        except Exception as exc:  # noqa: BLE001
            errs.append(f"section.yaml parse error: {exc}")
            record(
                code,
                {
                    "ok": False,
                    "errors": errs,
                    "warnings": warnings,
                    "dir": dir_rel,
                    "model_name": idea.get("planned_model_name"),
                    "gnn": None,
                },
            )
            continue
        if not isinstance(section, dict):
            errs.append("section.yaml must contain a mapping")
            record(
                code,
                {
                    "ok": False,
                    "errors": errs,
                    "warnings": warnings,
                    "dir": dir_rel,
                    "model_name": idea.get("planned_model_name"),
                    "gnn": None,
                },
            )
            continue
        schema_errors = sorted(validator.iter_errors(section), key=lambda e: list(e.path))
        for e in schema_errors:
            loc = ".".join(str(x) for x in e.path) or "$"
            errs.append(f"schema {loc}: {e.message}")
        if not schema_errors:
            errs.extend(validate_section_metadata(section, idea))
        errs.extend(find_todos(section))
        gnn_errs: list[str] = []
        gnn_errs, _gnn_secs = validate_gnn_text(mp, section)
        errs.extend(gnn_errs)
        gnn_result = None
        if use_gnn and mp.exists() and not gnn_errs:
            gnn_ran = True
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
        record(
            code,
            {
                "ok": ok,
                "errors": errs,
                "warnings": warnings,
                "dir": dir_rel,
                "model_name": section.get("gnn_model", {}).get("name"),
                "gnn": gnn_result,
            },
        )

    # Cross-idea uniqueness over all sections that parse.
    if codes is None:
        sections: dict[str, Any] = {}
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

    report["gnn_validation_ran"] = bool(use_gnn and gnn_ran)
    if not report["ideas"]:
        report["global_errors"].append(
            f"no ideas were validated (selected {len(selected)}, "
            f"skipped {len(report['skipped_codes'])})"
        )
    if run_gnn and not report["gnn_validation_ran"] and not any(
        "GNN" in err for err in report["global_errors"]
    ):
        report["global_errors"].append(
            "GNN validation was requested but did not run for any model"
        )
    total_accounted = (
        counts["passed"] + counts["failed"] + len(report["skipped_codes"])
    )
    if total_accounted != counts["selected"]:
        report["global_errors"].append(
            f"selection accounting mismatch: selected {counts['selected']} != "
            f"passed {counts['passed']} + failed {counts['failed']} + "
            f"skipped {len(report['skipped_codes'])}"
        )
    report["ok"] = (
        not report["global_errors"]
        and counts["failed"] == 0
        and counts["passed"] > 0
        and total_accounted == counts["selected"]
        and ((not run_gnn) or report["gnn_validation_ran"])
    )
    return report


def format_text_report(report: dict[str, Any], verbose: bool = False) -> str:
    lines: list[str] = []
    counts = report["counts"]
    skipped = report.get("skipped_codes", [])
    header = (
        f"Validated {counts['passed']}/{counts['selected']} ideas "
        f"(GNN CLI: {'ran' if report['gnn_validation_ran'] else 'not run'})"
    )
    if skipped:
        header += f" [skipped: {len(skipped)}]"
    lines.append(("OK  " if report["ok"] else "FAIL") + " " + header)
    for err in report.get("global_errors", []):
        lines.append(f"  GLOBAL ERROR: {err}")
    for warn in report.get("warnings", []):
        lines.append(f"  WARNING: {warn}")
    for code in skipped:
        if verbose:
            lines.append(f"  SKIP {code} (directory absent; --only-existing)")
    for code, res in report["ideas"].items():
        if res["ok"]:
            if verbose:
                lines.append(f"  PASS {code} {res.get('model_name') or ''}")
        else:
            lines.append(f"  FAIL {code} ({res.get('dir', '')})")
            for e in res["errors"]:
                lines.append(f"       - {e}")
    return "\n".join(lines)
