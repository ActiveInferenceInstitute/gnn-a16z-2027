"""Reproducible, source-bound GNN evidence collection.

For each selected model this module drives the live external GNN pipeline:

1. ``gnn validate <model> --strict --json``
2. ``gnn extract <model> --json`` (3x3x3 cardinality and matrix-shape check)
3. ``gnn render <model> --framework pymdp --json`` into a temporary directory
4. execute the rendered PyMDP script in a clean temporary working directory

Every source-bound artifact is copied under ``<out_dir>/models/<code>/`` and the
aggregate results are written to ``<out_dir>/summary.json`` (schema 1.0),
``<out_dir>/validation.json`` (repository validator output), and
``<out_dir>/report.md``. The GNN checkout is never modified and rendered scripts
are never executed inside it.
"""

from __future__ import annotations

import hashlib
import math
import os
import platform
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
from collections.abc import Callable, Iterable, Mapping
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from . import gnn
from .paths import (
    EVIDENCE_DIR,
    IDEAS_DIR,
    ROOT,
    corpus_ideas,
    loads_json_strict,
    write_json,
)
from .validate import validate_all

SCHEMA_VERSION = "1.0"
MAX_WORKERS = 4
DEFAULT_TIMEOUT = 300

SUMMARY_KEYS = (
    "schema_version",
    "generated_at",
    "gnn_commit",
    "gnn_version",
    "pymdp_version",
    "counts",
    "models",
)
COUNT_KEYS = ("models", "gnn_valid", "rendered", "executed", "simulated")
MODEL_ENTRY_KEYS = (
    "code",
    "model_name",
    "gnn_valid",
    "variables",
    "connections",
    "parsed_num_states",
    "parsed_num_observations",
    "parsed_num_actions",
    "rendered",
    "executed",
    "simulation_success",
    "num_timesteps",
    "observation_counts",
    "action_counts",
    "mean_variational_free_energy",
    "mean_neg_efe",
    "all_beliefs_valid",
    "runtime_seconds",
)

# Files this module owns inside <out_dir>/models/<code>/, removed before a rerun so
# stale artifacts from an earlier attempt can never masquerade as current evidence.
_MODEL_FILES = (
    "gnn_validation.json",
    "extracted.json",
    "render.json",
    "rendered_pymdp.py",
    "rendered_pymdp.py.sha256",
    "simulation.json",
    "run.log",
    "summary.json",
    "provenance.json",
)


class EvidenceError(RuntimeError):
    """Base error for evidence collection."""


class MissingModelFilesError(EvidenceError):
    """Raised when required model files are absent (unless --only-existing is used)."""

    def __init__(self, missing: list[tuple[str, str]]):
        self.missing = list(missing)
        lines = "\n".join(f"  {code}: {rel}" for code, rel in self.missing)
        super().__init__(
            f"Missing model file(s) for {len(self.missing)} code(s); all selected models are "
            "required by default (use --only-existing to skip missing models for development):\n"
            f"{lines}"
        )


@dataclass
class ModelRun:
    """Outcome of collecting evidence for one model code."""

    code: str
    entry: dict[str, Any]
    errors: list[str] = field(default_factory=list)
    skipped_simulation: bool = False
    gnn_version: str = ""
    pymdp_version: str = ""

    @property
    def ok(self) -> bool:
        return not self.errors


# ---------------------------------------------------------------------------
# Corpus / model selection helpers
# ---------------------------------------------------------------------------


def _corpus_by_code() -> dict[str, dict[str, Any]]:
    return {idea["code"]: idea for idea in corpus_ideas()}


def all_codes() -> list[str]:
    return [idea["code"] for idea in corpus_ideas()]


def resolve_codes(codes: Iterable[str] | None = None) -> list[str]:
    """Normalize selected codes and return them in corpus order.

    ``None`` selects all 46 corpus ideas. Unknown codes raise ``ValueError``.
    """
    known = all_codes()
    if codes is None:
        return known
    selected: list[str] = []
    for raw in codes:
        code = str(raw).strip().upper()
        if code and code not in selected:
            selected.append(code)
    unknown = [code for code in selected if code not in known]
    if unknown:
        raise ValueError(f"Unknown model code(s): {', '.join(unknown)}")
    if not selected:
        raise ValueError("No model codes selected.")
    order = {code: index for index, code in enumerate(known)}
    return sorted(selected, key=lambda code: order[code])


def model_file_path(code: str) -> Path:
    """Expected ``model.gnn.md`` path for a corpus code."""
    idea = _corpus_by_code().get(code)
    if idea is None:
        raise ValueError(f"Unknown model code: {code}")
    return IDEAS_DIR / f"{code}_{idea['slug']}" / "model.gnn.md"


def planned_model_name(code: str) -> str:
    idea = _corpus_by_code().get(code)
    if idea and idea.get("planned_model_name"):
        return str(idea["planned_model_name"])
    return code


def partition_model_files(codes: Iterable[str]) -> tuple[list[str], list[tuple[str, str]]]:
    """Split codes into those whose model file exists and those missing it."""
    existing: list[str] = []
    missing: list[tuple[str, str]] = []
    for code in codes:
        path = model_file_path(code)
        if path.is_file():
            existing.append(code)
            continue
        try:
            rel = str(path.relative_to(ROOT))
        except ValueError:
            rel = str(path)
        missing.append((code, rel))
    return existing, missing


# ---------------------------------------------------------------------------
# Pure summary statistics and schema builders
# ---------------------------------------------------------------------------


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _histogram_n(values: Any, field_name: str, size: int) -> list[int]:
    if not isinstance(values, list):
        raise ValueError(f"simulation field {field_name!r} must be a list")
    if size < 1:
        raise ValueError("histogram size must be positive")
    counts = [0] * size
    for value in values:
        if isinstance(value, bool) or not isinstance(value, int) or value < 0 or value >= size:
            raise ValueError(
                f"simulation field {field_name!r} contains out-of-range value {value!r}; "
                f"expected 0..{size - 1}"
            )
        counts[value] += 1
    return counts


def _flatten_numbers(value: Any) -> list[float]:
    """Flatten nested numeric arrays; ``None`` entries (e.g. unavailable VFE) are omitted."""
    if value is None:
        return []
    if isinstance(value, (list, tuple)):
        out: list[float] = []
        for item in value:
            out.extend(_flatten_numbers(item))
        return out
    if _is_number(value):
        number = float(value)
        if not math.isfinite(number):
            raise ValueError(f"non-finite value in simulation numeric array: {value!r}")
        return [number]
    raise ValueError(f"non-numeric value in simulation numeric array: {value!r}")


def _mean_or_zero(values: list[float]) -> float:
    if not values:
        return 0.0
    if any(not math.isfinite(float(v)) for v in values):
        raise ValueError("non-finite value in numeric summary")
    return float(sum(values) / len(values))


def summarize_simulation(sim: Mapping[str, Any], *, n_obs: int = 3, n_actions: int = 3) -> dict[str, Any]:
    """Extract summary statistics from a ``pymdp_simulation_v1`` result dict.

    ``mean_neg_efe`` is the arithmetic mean of every numeric entry in the legacy
    ``expected_free_energy`` field, which PyMDP 1.0 populates with ``neg_efe``
    values (not EFE). See ``evidence/README.md``.
    """
    if not isinstance(sim, Mapping):
        raise ValueError("simulation result must be a JSON object")

    schema_version = sim.get("schema_version")
    success = sim.get("success")
    simulation_success = success is True and schema_version == "pymdp_simulation_v1"

    raw_timesteps = sim.get("num_timesteps", 0)
    if isinstance(raw_timesteps, int) and not isinstance(raw_timesteps, bool):
        num_timesteps = raw_timesteps
    else:
        num_timesteps = 0

    observation_counts = _histogram_n(sim.get("observations", []), "observations", n_obs)
    action_counts = _histogram_n(sim.get("actions", []), "actions", n_actions)
    vfe_values = _flatten_numbers(sim.get("variational_free_energy", []))
    neg_efe_values = _flatten_numbers(sim.get("expected_free_energy", []))

    validation = sim.get("validation")
    if not isinstance(validation, Mapping):
        validation = {}
    all_beliefs_valid = bool(validation.get("all_beliefs_valid")) and bool(validation.get("all_valid"))

    raw_pymdp_version = sim.get("pymdp_version")
    pymdp_version = raw_pymdp_version if isinstance(raw_pymdp_version, str) else ""

    return {
        "simulation_success": bool(simulation_success),
        "schema_version": schema_version if isinstance(schema_version, str) else "",
        "success": success,
        "num_timesteps": num_timesteps,
        "observation_counts": observation_counts,
        "action_counts": action_counts,
        "mean_variational_free_energy": _mean_or_zero(vfe_values),
        "mean_neg_efe": _mean_or_zero(neg_efe_values),
        "all_beliefs_valid": all_beliefs_valid,
        "validation": dict(validation),
        "pymdp_version": pymdp_version,
    }


def make_model_entry(code: str, model_name: str = "") -> dict[str, Any]:
    """A schema-complete default entry for one model (all failures/zero values)."""
    return {
        "code": code,
        "model_name": model_name or planned_model_name(code),
        "gnn_valid": False,
        "variables": 0,
        "connections": 0,
        "parsed_num_states": 0,
        "parsed_num_observations": 0,
        "parsed_num_actions": 0,
        "rendered": False,
        "executed": False,
        "simulation_success": False,
        "num_timesteps": 0,
        "observation_counts": [0, 0, 0],
        "action_counts": [0, 0, 0],
        "mean_variational_free_energy": 0.0,
        "mean_neg_efe": 0.0,
        "all_beliefs_valid": False,
        "runtime_seconds": 0.0,
    }


def normalize_model_entry(entry: Mapping[str, Any]) -> dict[str, Any]:
    """Copy an entry with exactly the documented keys in schema order."""
    missing = [key for key in MODEL_ENTRY_KEYS if key not in entry]
    if missing:
        raise KeyError(f"model entry missing keys: {missing}")
    return {key: entry[key] for key in MODEL_ENTRY_KEYS}


def count_entries(entries: Iterable[Mapping[str, Any]]) -> dict[str, int]:
    items = list(entries)
    return {
        "models": len(items),
        "gnn_valid": sum(1 for item in items if item.get("gnn_valid") is True),
        "rendered": sum(1 for item in items if item.get("rendered") is True),
        "executed": sum(1 for item in items if item.get("executed") is True),
        "simulated": sum(1 for item in items if item.get("simulation_success") is True),
    }


def now_utc_iso() -> str:
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def build_aggregate_summary(
    models: Mapping[str, Mapping[str, Any]],
    *,
    gnn_commit: str,
    gnn_version: str,
    pymdp_version: str,
    generated_at: str | None = None,
) -> dict[str, Any]:
    """Build the aggregate ``summary.json`` payload with the exact schema 1.0 keys."""
    normalized = {code: normalize_model_entry(entry) for code, entry in models.items()}
    return {
        "schema_version": SCHEMA_VERSION,
        "generated_at": generated_at or now_utc_iso(),
        "gnn_commit": str(gnn_commit or ""),
        "gnn_version": str(gnn_version or ""),
        "pymdp_version": str(pymdp_version or ""),
        "counts": count_entries(normalized.values()),
        "models": normalized,
    }


# ---------------------------------------------------------------------------
# Provenance probes
# ---------------------------------------------------------------------------


def discover_gnn_commit() -> str:
    """Return ``git -C <GNN checkout> rev-parse HEAD`` when available, else ``""``."""
    roots: list[str] = []
    root = gnn.gnn_root()
    if root:
        roots.append(root)
    home = os.environ.get("GNN_HOME")
    if home:
        expanded = str(Path(home).expanduser())
        if expanded not in roots:
            roots.append(expanded)
    for candidate in roots:
        if not Path(candidate).exists():
            continue
        try:
            proc = subprocess.run(
                ["git", "-C", candidate, "rev-parse", "HEAD"],
                capture_output=True,
                text=True,
                timeout=15,
            )
        except Exception:  # noqa: BLE001 - provenance probe is best-effort
            continue
        if proc.returncode == 0 and proc.stdout.strip():
            return proc.stdout.strip()
    return ""


def probe_gnn_version() -> str:
    """Ask ``gnn --version`` for the CLI version when no validate envelope had it."""
    try:
        if gnn.find_gnn() is None:
            return ""
        res = gnn.call_gnn(["--version"], timeout=30)
    except Exception:  # noqa: BLE001
        return ""
    lines = [line.strip() for line in (res.stdout or "").splitlines() if line.strip()]
    if res.ok and lines:
        return lines[-1]
    return ""


def probe_pymdp_version(python_exe: str | None = None) -> str:
    """Read the installed PyMDP distribution version from GNN's Python."""
    exe = python_exe or gnn.gnn_python()
    if not exe:
        return ""
    probe = (
        "import importlib.metadata as m\n"
        "version = ''\n"
        "for name in ('inferactively-pymdp', 'pymdp'):\n"
        "    try:\n"
        "        version = m.version(name)\n"
        "        break\n"
        "    except Exception:\n"
        "        continue\n"
        "if not version:\n"
        "    try:\n"
        "        import pymdp\n"
        "        version = str(getattr(pymdp, '__version__', '') or '')\n"
        "    except Exception:\n"
        "        version = ''\n"
        "print(version)\n"
    )
    try:
        proc = subprocess.run([exe, "-c", probe], capture_output=True, text=True, timeout=30)
    except Exception:  # noqa: BLE001
        return ""
    if proc.returncode != 0:
        return ""
    lines = [line.strip() for line in proc.stdout.splitlines() if line.strip()]
    return lines[0] if lines else ""


# ---------------------------------------------------------------------------
# Small GNN step helpers
# ---------------------------------------------------------------------------


def _as_int(value: Any) -> int:
    if isinstance(value, bool):
        return 0
    if isinstance(value, int):
        return value
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return 0


def _matrix_shape(value: Any) -> list[int] | None:
    """Return the rectangular list shape of ``value`` or ``None`` if ragged/not a list."""
    if not isinstance(value, list):
        return None
    if not value:
        return [0]
    if all(not isinstance(item, list) for item in value):
        return [len(value)]
    shapes = [_matrix_shape(item) for item in value]
    first = shapes[0]
    if first is None or any(shape != first for shape in shapes):
        return None
    return [len(value)] + first


def _extract_problems(data: Mapping[str, Any]) -> list[str]:
    problems: list[str] = []
    ns = _as_int(data.get("num_states"))
    no = _as_int(data.get("num_observations"))
    na = _as_int(data.get("num_actions"))
    if min(ns, no, na) < 1:
        problems.append(f"parsed cardinalities states/observations/actions={ns}/{no}/{na} must be positive")
        return problems
    expected = {
        "A_matrix": [no, ns],
        "B_matrix": [na, ns, ns],
        "C_vector": [no],
        "D_vector": [ns],
        "E_vector": [na],
    }
    for key, want in expected.items():
        shape = _matrix_shape(data.get(key))
        if shape != want:
            problems.append(f"{key} shape {shape}, expected {want}")
    return problems


def _failure_detail(res: gnn.GNNResult) -> str:
    payload = res.payload if isinstance(res.payload, dict) else None
    if payload is not None:
        error = payload.get("error")
        if error:
            return f"status={payload.get('status')!r} error={error}"
        if payload.get("status") not in (None, "success"):
            return f"status={payload.get('status')!r} (returncode {res.returncode})"
    stderr_lines = [line.strip() for line in (res.stderr or "").splitlines() if line.strip()]
    if stderr_lines:
        return f"returncode={res.returncode} stderr={stderr_lines[-1][:400]}"
    stdout_tail = (res.stdout or "").strip()[-400:]
    if stdout_tail:
        return f"returncode={res.returncode} stdout={stdout_tail}"
    return f"returncode={res.returncode}"


_ABS_HOST_PATH_RE = re.compile(
    r"(?:/Users/|/home/|/private/var/|/Volumes/|/tmp/|/var/folders/)[^\s\"'`<>)]*"
)


def _display_path(path: Path) -> str:
    """Normalize a host path to a repository-relative path or basename."""
    try:
        return path.resolve().relative_to(ROOT.resolve()).as_posix()
    except (OSError, ValueError):
        return path.name or "."


def _sanitize_path_arg(value: str) -> str:
    try:
        path = Path(value)
    except (TypeError, ValueError):
        return value
    if not path.is_absolute():
        return value
    return _display_path(path)


def _sanitize_text_paths(text: str) -> str:
    return _ABS_HOST_PATH_RE.sub(
        lambda match: _sanitize_path_arg(match.group(0)), text
    )


def _sanitize_command(command: Any) -> list[str]:
    if isinstance(command, (list, tuple)):
        out: list[str] = []
        for index, token in enumerate(command):
            text = str(token)
            if index == 0:
                out.append(Path(text).name or "gnn")
            else:
                out.append(_sanitize_path_arg(text))
        return out
    if command is None:
        return []
    return [_sanitize_path_arg(str(command))]


def _sanitize_envelope_value(value: Any) -> Any:
    if isinstance(value, dict):
        return {key: _sanitize_envelope_value(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_sanitize_envelope_value(item) for item in value]
    if isinstance(value, str):
        if value.startswith("/") and "\n" not in value and "\x00" not in value:
            try:
                if Path(value).is_absolute():
                    return _sanitize_path_arg(value)
            except (OSError, ValueError):
                return _sanitize_text_paths(value)
        return _sanitize_text_paths(value)
    return value


def _sanitize_envelope(envelope: Mapping[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for key, value in envelope.items():
        if key == "command":
            out[key] = _sanitize_command(value)
        else:
            out[key] = _sanitize_envelope_value(value)
    return out


def _envelope_or_error(res: gnn.GNNResult) -> dict[str, Any]:
    """Return the GNN JSON envelope with host paths normalized, or an error envelope."""
    if isinstance(res.payload, dict):
        return _sanitize_envelope(res.payload)
    return {
        "status": "error",
        "error": "GNN CLI did not emit a JSON envelope",
        "data": None,
        "command": _sanitize_command(res.command),
        "returncode": res.returncode,
        "stdout_tail": _sanitize_text_paths((res.stdout or "")[-4000:]),
        "stderr_tail": _sanitize_text_paths((res.stderr or "")[-4000:]),
    }


def _error_envelope(command: list[str], message: str) -> dict[str, Any]:
    return {
        "status": "error",
        "error": _sanitize_text_paths(message),
        "data": None,
        "command": _sanitize_command(command),
    }


def _contained_in(path: Path, root: Path) -> bool:
    try:
        resolved_path = path.resolve()
        resolved_root = root.resolve()
    except OSError:
        return False
    return resolved_path == resolved_root or resolved_path.is_relative_to(resolved_root)


def _clean_model_dir(model_dir: Path) -> None:
    for name in _MODEL_FILES:
        path = model_dir / name
        if path.is_symlink():
            try:
                path.unlink()
            except OSError:
                pass
            continue
        if path.exists():
            try:
                path.chmod(0o644)
            except OSError:
                pass
            try:
                path.unlink()
            except OSError:
                pass


def _copy_readonly(src: Path, dest: Path) -> None:
    if dest.is_symlink():
        dest.unlink()
    if dest.exists():
        try:
            dest.chmod(0o644)
        except OSError:
            pass
    shutil.copyfile(src, dest)
    dest.chmod(0o444)


def _locate_rendered_artifact(
    data: Mapping[str, Any], render_out: Path
) -> Path | None:
    candidates: list[Path] = []
    artifact = data.get("artifact")
    if isinstance(artifact, str):
        candidates.append(Path(artifact))
    output = data.get("output")
    if isinstance(output, str):
        out_path = Path(output)
        if _contained_in(out_path, render_out) and out_path.is_file():
            candidates.append(out_path)
        elif _contained_in(out_path, render_out) and out_path.is_dir():
            candidates.extend(sorted(out_path.glob("*.py")))
    for candidate in candidates:
        if (
            candidate.is_file()
            and candidate.suffix == ".py"
            and _contained_in(candidate, render_out)
        ):
            return candidate
    found = [
        path
        for path in sorted(render_out.rglob("*.py"))
        if path.is_file() and _contained_in(path, render_out)
    ]
    if len(found) == 1:
        return found[0]
    preferred = [path for path in found if path.name.endswith("_pymdp.py")]
    if len(preferred) == 1:
        return preferred[0]
    return None


def _is_safe_model_dir_name(model_name: Any) -> bool:
    if not isinstance(model_name, str) or not model_name.strip():
        return False
    if any(ch in model_name for ch in ("/", "\\", "\x00")):
        return False
    if ".." in model_name or model_name in {".", ".."}:
        return False
    return True


def _locate_simulation_file(run_dir: Path, model_name: str) -> Path | None:
    if not _is_safe_model_dir_name(model_name):
        return None
    base = run_dir / "output" / "pymdp_simulations"
    exact = base / model_name / "simulation_results.json"
    if exact.is_file() and _contained_in(exact, base):
        return exact
    if base.is_dir():
        matches = sorted(
            match
            for match in base.glob("*/simulation_results.json")
            if match.is_file() and _contained_in(match, base)
        )
        if len(matches) == 1:
            return matches[0]
    return None


def _cap(text: str, limit: int = 20000) -> str:
    if len(text) <= limit:
        return text
    return f"[truncated to last {limit} chars]\n" + text[-limit:]


def _write_run_log(
    path: Path,
    *,
    code: str,
    model_name: str,
    artifact_sha256: str,
    returncode: int | None = None,
    runtime_seconds: float | None = None,
    stdout: str = "",
    stderr: str = "",
    skipped: bool = False,
    note: str = "",
) -> None:
    lines = [
        f"code: {code}",
        f"model_name: {model_name}",
        f"artifact_sha256: {artifact_sha256}",
    ]
    if skipped:
        lines.append("skipped: true")
    if note:
        lines.append(f"note: {note}")
    if not skipped:
        lines.append(f"returncode: {returncode if returncode is not None else 'none'}")
        if runtime_seconds is not None:
            lines.append(f"runtime_seconds: {runtime_seconds:.4f}")
    lines.append("--- stdout ---")
    lines.append(_sanitize_text_paths(stdout).rstrip())
    lines.append("--- stderr ---")
    lines.append(_sanitize_text_paths(stderr).rstrip())
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _parse_model_name_fallback(model_path: Path) -> str:
    try:
        text = model_path.read_text(encoding="utf-8")
    except OSError:
        return ""
    match = re.search(r"^##\s+ModelName\s*$(.*?)(?=^##\s+|\Z)", text, flags=re.M | re.S)
    if not match:
        return ""
    lines = [line.strip() for line in match.group(1).splitlines() if line.strip()]
    if not lines:
        return ""
    name = lines[0]
    if "TODO" in name or name.startswith("<"):
        return ""
    return name


# ---------------------------------------------------------------------------
# Per-model collection
# ---------------------------------------------------------------------------


def collect_model(
    code: str,
    out_dir: Path | str,
    *,
    timeout: int = DEFAULT_TIMEOUT,
    skip_simulation: bool = False,
    log: Callable[[str], None] | None = None,
) -> ModelRun:
    """Run validate/extract/render/execute for one model and write its evidence files."""
    log = log or (lambda _msg: None)
    out_path = Path(out_dir)
    model_dir = out_path / "models" / code
    model_dir.mkdir(parents=True, exist_ok=True)
    _clean_model_dir(model_dir)

    entry = make_model_entry(code)
    errors: list[str] = []
    skipped_sim = False
    gnn_version = ""
    pymdp_version = ""
    parsed_model = None
    mp = model_file_path(code)

    model_rel = _display_path(mp)

    provenance: dict[str, Any] = {
        "code": code,
        "model_file": model_rel,
        "model_file_sha256": None,
        "gnn_validation": None,
        "extract": None,
        "render": None,
        "execution": None,
        "errors": errors,
    }

    if not mp.is_file():
        errors.append(f"missing model file: {model_rel}")
        provenance["gnn_validation"] = {"ok": False, "error": "model file missing"}
        write_json(entry, model_dir / "summary.json")
        write_json(provenance, model_dir / "provenance.json")
        return ModelRun(code=code, entry=entry, errors=errors)

    provenance["model_file_sha256"] = hashlib.sha256(mp.read_bytes()).hexdigest()
    fallback_name = _parse_model_name_fallback(mp)
    if fallback_name:
        entry["model_name"] = fallback_name

    # ---- 1. gnn validate --strict --json -------------------------------------
    validate_cmd = ["validate", str(mp), "--strict", "--json"]
    log(f"[{code}] gnn validate --strict")
    res: gnn.GNNResult | None = None
    validate_transport_error: str | None = None
    try:
        res = gnn.call_gnn(validate_cmd, timeout=timeout)
    except subprocess.TimeoutExpired:
        validate_transport_error = f"gnn validate timed out after {timeout}s"
        write_json(_error_envelope(validate_cmd, validate_transport_error), model_dir / "gnn_validation.json")
    except Exception as exc:  # noqa: BLE001
        validate_transport_error = f"gnn validate error: {type(exc).__name__}: {exc}"
        write_json(_error_envelope(validate_cmd, validate_transport_error), model_dir / "gnn_validation.json")

    if validate_transport_error is not None:
        errors.append(validate_transport_error)
        provenance["gnn_validation"] = {"valid": False, "error": validate_transport_error}
    elif res is not None:
        write_json(_envelope_or_error(res), model_dir / "gnn_validation.json")
        payload = res.payload if isinstance(res.payload, dict) else {}
        data = payload.get("data") if isinstance(payload.get("data"), dict) else {}
        meta = payload.get("meta") if isinstance(payload.get("meta"), dict) else {}
        if isinstance(meta.get("version"), str) and meta["version"]:
            gnn_version = meta["version"]
        valid = bool(res.ok and payload.get("status") == "success" and data.get("valid") is True)
        entry["gnn_valid"] = valid
        entry["variables"] = _as_int(data.get("variables_count"))
        entry["connections"] = _as_int(data.get("connections_count"))
        compliance = data.get("compliance")
        compliance_level = compliance.get("level") if isinstance(compliance, dict) else compliance
        provenance["gnn_validation"] = {
            "ok": valid,
            "valid": data.get("valid"),
            "compliance": compliance_level,
            "compliant": compliance.get("compliant") if isinstance(compliance, dict) else None,
            "variables_count": entry["variables"],
            "connections_count": entry["connections"],
            "envelope_status": payload.get("status"),
            "error": payload.get("error"),
        }
        if not valid:
            errors.append(f"gnn validate --strict failed: {_failure_detail(res)}")

    # ---- 2. gnn extract --json ------------------------------------------------
    extract_cmd = ["extract", str(mp), "--json"]
    log(f"[{code}] gnn extract")
    extract_ok = False
    res = None
    extract_transport_error: str | None = None
    try:
        res = gnn.call_gnn(extract_cmd, timeout=timeout)
    except subprocess.TimeoutExpired:
        extract_transport_error = f"gnn extract timed out after {timeout}s"
        write_json(_error_envelope(extract_cmd, extract_transport_error), model_dir / "extracted.json")
    except Exception as exc:  # noqa: BLE001
        extract_transport_error = f"gnn extract error: {type(exc).__name__}: {exc}"
        write_json(_error_envelope(extract_cmd, extract_transport_error), model_dir / "extracted.json")

    if extract_transport_error is not None:
        errors.append(extract_transport_error)
        provenance["extract"] = {"ok": False, "error": extract_transport_error}
    elif res is not None:
        envelope = _envelope_or_error(res)
        payload = res.payload if isinstance(res.payload, dict) else {}
        data = payload.get("data") if isinstance(payload.get("data"), dict) else {}
        extract_command_ok = bool(res.ok and payload.get("status") == "success" and data)
        if isinstance(data.get("model_name"), str) and data["model_name"].strip():
            entry["model_name"] = data["model_name"].strip()
        if not extract_command_ok:
            write_json(envelope, model_dir / "extracted.json")
            errors.append(f"gnn extract failed: {_failure_detail(res)}")
            provenance["extract"] = {
                "ok": False,
                "envelope_status": payload.get("status"),
                "error": payload.get("error"),
            }
        else:
            try:
                from .interop import parse_model_file
                parsed_model = parse_model_file(mp)
            except Exception as exc:  # noqa: BLE001
                parsed_model = None
                data["A_matrix"] = None
                data["B_matrix"] = None
                data["C_vector"] = None
                data["D_vector"] = None
                data["E_vector"] = None
                problems = [f"model matrix parse failed: {exc}"]
            else:
                data["A_matrix"] = [list(row) for row in parsed_model.A]
                data["B_matrix"] = [[list(row) for row in block] for block in parsed_model.B]
                data["C_vector"] = list(parsed_model.C)
                data["D_vector"] = list(parsed_model.D)
                data["E_vector"] = list(parsed_model.E)
                data["matrices"] = {
                    "A": [list(row) for row in parsed_model.A],
                    "B": [[list(row) for row in block] for block in parsed_model.B],
                    "C": list(parsed_model.C),
                    "D": list(parsed_model.D),
                    "E": list(parsed_model.E),
                }
                data["num_states"] = parsed_model.n_states
                data["num_observations"] = parsed_model.n_obs
                data["num_actions"] = parsed_model.n_actions
                data["factorization"] = {
                    "factorized": parsed_model.factorized,
                    "state_factors": [dict(x) for x in parsed_model.factors],
                    "observation_modalities": [dict(x) for x in parsed_model.modalities],
                    "action_name": parsed_model.action_name,
                }
                problems = _extract_problems(data)
            if isinstance(envelope, dict):
                envelope["data"] = data
            write_json(envelope, model_dir / "extracted.json")
            ns = _as_int(data.get("num_states"))
            no = _as_int(data.get("num_observations"))
            na = _as_int(data.get("num_actions"))
            entry["parsed_num_states"] = ns
            entry["parsed_num_observations"] = no
            entry["parsed_num_actions"] = na
            shapes = {
                key: _matrix_shape(data.get(key))
                for key in ("A_matrix", "B_matrix", "C_vector", "D_vector", "E_vector")
            }
            provenance["extract"] = {
                "ok": not problems,
                "num_states": ns,
                "num_observations": no,
                "num_actions": na,
                "matrix_shapes": shapes,
            }
            if problems:
                errors.append("gnn extract cardinality/shape check failed: " + "; ".join(problems))
            else:
                extract_ok = True

    # ---- 3/4. render into temp dir, execute in clean temp cwd -----------------
    if not extract_ok:
        log(f"[{code}] skipping render/execution (extract did not pass matrix/cardinality checks)")
        provenance["render"] = {"ok": False, "skipped": True, "reason": "extract failed"}
        provenance["execution"] = {"ok": False, "skipped": True, "reason": "extract failed"}
    else:
        with tempfile.TemporaryDirectory(prefix=f"gnn-evidence-{code}-") as tmp_name:
            temp_root = Path(tmp_name)
            render_out = temp_root / "render"
            render_out.mkdir()
            render_cmd = [
                "render",
                str(mp),
                "--framework",
                "pymdp",
                "--json",
                "--output",
                str(render_out),
            ]
            log(f"[{code}] gnn render --framework pymdp")
            res = None
            render_transport_error: str | None = None
            try:
                res = gnn.call_gnn(render_cmd, timeout=timeout)
            except subprocess.TimeoutExpired:
                render_transport_error = f"gnn render timed out after {timeout}s"
                write_json(_error_envelope(render_cmd, render_transport_error), model_dir / "render.json")
            except Exception as exc:  # noqa: BLE001
                render_transport_error = f"gnn render error: {type(exc).__name__}: {exc}"
                write_json(_error_envelope(render_cmd, render_transport_error), model_dir / "render.json")

            if render_transport_error is not None:
                errors.append(render_transport_error)
                provenance["render"] = {"ok": False, "error": render_transport_error}
                provenance["execution"] = {"ok": False, "skipped": True, "reason": "render failed"}
            elif res is not None:
                write_json(_envelope_or_error(res), model_dir / "render.json")
                payload = res.payload if isinstance(res.payload, dict) else {}
                data = payload.get("data") if isinstance(payload.get("data"), dict) else {}
                artifact = _locate_rendered_artifact(data, render_out)
                render_command_ok = bool(res.ok and payload.get("status") == "success")
                if not render_command_ok or artifact is None:
                    if not render_command_ok:
                        errors.append(f"gnn render failed: {_failure_detail(res)}")
                    else:
                        errors.append("gnn render produced no .py artifact")
                    raw_artifact = data.get("artifact")
                    artifact_label = (
                        _sanitize_path_arg(raw_artifact)
                        if isinstance(raw_artifact, str)
                        else None
                    )
                    provenance["render"] = {
                        "ok": False,
                        "envelope_status": payload.get("status"),
                        "error": payload.get("error"),
                        "artifact": artifact_label,
                    }
                    provenance["execution"] = {"ok": False, "skipped": True, "reason": "render failed"}
                else:
                    dest = model_dir / "rendered_pymdp.py"
                    _copy_readonly(artifact, dest)
                    artifact_sha = hashlib.sha256(dest.read_bytes()).hexdigest()
                    (model_dir / "rendered_pymdp.py.sha256").write_text(
                        f"{artifact_sha}  rendered_pymdp.py\n", encoding="utf-8"
                    )
                    entry["rendered"] = True
                    provenance["render"] = {
                        "ok": True,
                        "artifact_filename": artifact.name,
                        "artifact_sha256": artifact_sha,
                        "evidence_copy": "rendered_pymdp.py",
                    }

                    if skip_simulation:
                        skipped_sim = True
                        log(f"[{code}] skipping simulation (--skip-simulation)")
                        provenance["execution"] = {
                            "ok": False,
                            "skipped": True,
                            "reason": "--skip-simulation",
                            "artifact_sha256": artifact_sha,
                        }
                        _write_run_log(
                            model_dir / "run.log",
                            code=code,
                            model_name=entry["model_name"],
                            artifact_sha256=artifact_sha,
                            skipped=True,
                            note="--skip-simulation",
                        )
                    else:
                        run_dir = temp_root / "run"
                        run_dir.mkdir()
                        log(f"[{code}] execute rendered PyMDP script in clean temp dir")
                        t0 = time.perf_counter()
                        proc: subprocess.CompletedProcess[str] | None = None
                        exec_error: str | None = None
                        try:
                            proc = gnn.run_rendered_script(
                                artifact,
                                run_dir,
                                timeout=timeout,
                                extra_env={"JAX_PLATFORMS": "cpu"},
                            )
                        except subprocess.TimeoutExpired:
                            exec_error = f"rendered PyMDP script timed out after {timeout}s"
                        except Exception as exc:  # noqa: BLE001
                            exec_error = f"rendered PyMDP script error: {type(exc).__name__}: {exc}"
                        runtime = time.perf_counter() - t0
                        entry["runtime_seconds"] = round(float(runtime), 4)

                        if proc is None:
                            errors.append(exec_error or "rendered PyMDP script did not run")
                            _write_run_log(
                                model_dir / "run.log",
                                code=code,
                                model_name=entry["model_name"],
                                artifact_sha256=artifact_sha,
                                returncode=None,
                                runtime_seconds=runtime,
                                stderr=exec_error or "",
                            )
                            provenance["execution"] = {
                                "ok": False,
                                "error": exec_error,
                                "runtime_seconds": entry["runtime_seconds"],
                                "artifact_sha256": artifact_sha,
                            }
                        else:
                            executed = proc.returncode == 0
                            entry["executed"] = executed
                            sim_path = _locate_simulation_file(run_dir, entry["model_name"])
                            _write_run_log(
                                model_dir / "run.log",
                                code=code,
                                model_name=entry["model_name"],
                                artifact_sha256=artifact_sha,
                                returncode=proc.returncode,
                                runtime_seconds=runtime,
                                stdout=_cap(proc.stdout or ""),
                                stderr=_cap(proc.stderr or ""),
                            )
                            if not executed:
                                errors.append(
                                    f"rendered PyMDP script exited with returncode {proc.returncode}"
                                )
                            sim_stats: dict[str, Any] | None = None
                            if sim_path is None:
                                errors.append(
                                    "simulation_results.json not found under "
                                    "output/pymdp_simulations/<ModelName>/"
                                )
                            else:
                                dest_sim = model_dir / "simulation.json"
                                shutil.copyfile(sim_path, dest_sim)
                                try:
                                    sim = loads_json_strict(dest_sim.read_text(encoding="utf-8"))
                                except Exception as exc:  # noqa: BLE001
                                    errors.append(f"simulation.json parse error: {exc}")
                                    sim = None
                                if isinstance(sim, dict):
                                    try:
                                        stats = summarize_simulation(
                                            sim,
                                            n_obs=parsed_model.n_obs if parsed_model is not None else 3,
                                            n_actions=parsed_model.n_actions if parsed_model is not None else 3,
                                        )
                                    except ValueError as exc:
                                        errors.append(f"simulation summary error: {exc}")
                                    else:
                                        entry["simulation_success"] = bool(
                                            executed and stats["simulation_success"]
                                        )
                                        entry["num_timesteps"] = stats["num_timesteps"]
                                        entry["observation_counts"] = stats["observation_counts"]
                                        entry["action_counts"] = stats["action_counts"]
                                        entry["mean_variational_free_energy"] = stats[
                                            "mean_variational_free_energy"
                                        ]
                                        entry["mean_neg_efe"] = stats["mean_neg_efe"]
                                        entry["all_beliefs_valid"] = stats["all_beliefs_valid"]
                                        if stats["pymdp_version"]:
                                            pymdp_version = stats["pymdp_version"]
                                        sim_stats = {
                                            "simulation_success": entry["simulation_success"],
                                            "all_beliefs_valid": entry["all_beliefs_valid"],
                                            "num_timesteps": entry["num_timesteps"],
                                            "validation": stats["validation"],
                                            "schema_version": stats["schema_version"],
                                        }
                                        if not entry["simulation_success"]:
                                            errors.append(
                                                "simulation did not report success/schema: "
                                                f"success={stats['success']!r}, "
                                                f"schema_version={stats['schema_version']!r}"
                                            )
                                        if not entry["all_beliefs_valid"]:
                                            errors.append(
                                                "simulation validation flags failed: "
                                                f"{stats['validation']}"
                                            )
                                elif sim is not None:
                                    errors.append("simulation.json is not a JSON object")
                            provenance["execution"] = {
                                "ok": bool(
                                    executed
                                    and entry["simulation_success"]
                                    and entry["all_beliefs_valid"]
                                    and sim_stats is not None
                                ),
                                "returncode": proc.returncode,
                                "runtime_seconds": entry["runtime_seconds"],
                                "artifact_sha256": artifact_sha,
                                "simulation_found": sim_path is not None,
                                "summary": sim_stats,
                            }

    log(f"[{code}] done: {'ok' if not errors else 'FAILED'}")
    provenance["errors"] = [_sanitize_text_paths(str(err)) for err in errors]
    write_json(entry, model_dir / "summary.json")
    write_json(provenance, model_dir / "provenance.json")
    return ModelRun(
        code=code,
        entry=entry,
        errors=errors,
        skipped_simulation=skipped_sim,
        gnn_version=gnn_version,
        pymdp_version=pymdp_version,
    )


def _safe_collect_model(
    code: str,
    out_path: Path,
    *,
    timeout: int,
    skip_simulation: bool,
    log: Callable[[str], None] | None,
) -> ModelRun:
    """Never let an unexpected exception abort the whole collection run."""
    try:
        return collect_model(
            code,
            out_path,
            timeout=timeout,
            skip_simulation=skip_simulation,
            log=log,
        )
    except Exception as exc:  # noqa: BLE001
        entry = make_model_entry(code)
        errors = [f"unexpected error: {type(exc).__name__}: {exc}"]
        model_dir = out_path / "models" / code
        try:
            model_dir.mkdir(parents=True, exist_ok=True)
            write_json(entry, model_dir / "summary.json")
            write_json(
                {
                    "code": code,
                    "gnn_validation": None,
                    "extract": None,
                    "render": None,
                    "execution": None,
                    "errors": errors,
                },
                model_dir / "provenance.json",
            )
        except Exception:  # noqa: BLE001
            pass
        return ModelRun(code=code, entry=entry, errors=errors)


# ---------------------------------------------------------------------------
# Markdown report
# ---------------------------------------------------------------------------


def _yes_no(value: Any) -> str:
    return "yes" if value is True else "no"


def _md_cell(text: Any) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def format_report_markdown(
    summary: Mapping[str, Any],
    *,
    total_wall_time_seconds: float,
    python_version: str,
    command: str,
    failures: Mapping[str, list[str]] | None = None,
    validation_report: Mapping[str, Any] | None = None,
    skipped_simulation_codes: Iterable[str] = (),
    not_attempted: Iterable[str] = (),
) -> str:
    failures = failures or {}
    skipped = set(skipped_simulation_codes)
    counts = summary["counts"]
    models = summary["models"]
    lines: list[str] = [
        "# GNN Evidence Report",
        "",
        "## Provenance",
        "",
        f"- Generated (UTC): `{summary['generated_at']}`",
        f"- GNN commit: `{summary['gnn_commit'] or 'unavailable'}`",
        f"- GNN version: `{summary['gnn_version'] or 'unavailable'}`",
        f"- PyMDP version: `{summary['pymdp_version'] or 'unavailable'}`",
        f"- Python version: `{python_version}`",
        f"- Total wall time: `{total_wall_time_seconds:.3f}` s",
        f"- Command: `{_md_cell(_sanitize_text_paths(command))}`",
        "",
        "## Counts",
        "",
        "| Metric | Count |",
        "| --- | ---: |",
        f"| Models | {counts['models']} |",
        f"| GNN valid | {counts['gnn_valid']} |",
        f"| Rendered | {counts['rendered']} |",
        f"| Executed | {counts['executed']} |",
        f"| Simulated | {counts['simulated']} |",
        "",
    ]
    if validation_report is not None:
        vc = validation_report.get("counts", {})
        status = "PASS" if validation_report.get("ok") else "FAIL"
        lines.append(
            f"Repo validation (`validation.json`): **{status}** "
            f"({vc.get('passed', 0)}/{vc.get('selected', 0)} passed)"
        )
        lines.append("")
    lines += [
        "## Models",
        "",
        "| Code | Model | Valid | Rendered | Executed | T | Action histogram | Mean VFE | Mean neg-EFE |",
        "| --- | --- | --- | --- | --- | ---: | --- | ---: | ---: |",
    ]
    for code, entry in models.items():
        if code in skipped:
            executed_cell = "skipped"
        else:
            executed_cell = _yes_no(entry["executed"])
        action_hist = "[" + ", ".join(str(int(x)) for x in entry["action_counts"]) + "]"
        lines.append(
            "| "
            + " | ".join(
                [
                    _md_cell(code),
                    _md_cell(entry["model_name"]),
                    _yes_no(entry["gnn_valid"]),
                    _yes_no(entry["rendered"]),
                    executed_cell,
                    str(int(entry["num_timesteps"])),
                    action_hist,
                    f"{float(entry['mean_variational_free_energy']):.4f}",
                    f"{float(entry['mean_neg_efe']):.4f}",
                ]
            )
            + " |"
        )
    lines += ["", "## Failures", ""]
    failure_lines: list[str] = []
    for code in models:
        if failures.get(code):
            failure_lines.append(f"- `{code}`: " + "; ".join(failures[code]))
    for key, errs in failures.items():
        if key not in models and errs:
            failure_lines.append(f"- `{key}`: " + "; ".join(errs))
    if validation_report is not None and not validation_report.get("ok"):
        vc = validation_report.get("counts", {})
        failed_codes = [
            code for code, result in validation_report.get("ideas", {}).items() if not result.get("ok")
        ]
        detail = (
            f"- Repo validation: {vc.get('failed', 0)} failed of "
            f"{vc.get('selected', 0)} selected"
        )
        if failed_codes:
            detail += "; failed codes: " + ", ".join(failed_codes)
        global_errors = validation_report.get("global_errors") or []
        if global_errors:
            detail += "; global errors: " + "; ".join(str(err) for err in global_errors)
        failure_lines.append(detail)
    if failure_lines:
        lines.extend(failure_lines)
    else:
        lines.append("None.")
    not_attempted_list = list(not_attempted)
    if not_attempted_list:
        lines += [
            "",
            "## Not Attempted",
            "",
            "Stopped after a failure before processing: "
            + ", ".join(f"`{code}`" for code in not_attempted_list)
            + " (rerun with `--keep-going` to process every selected code).",
        ]
    lines += [
        "",
        "## Conventions",
        "",
        "- `mean_variational_free_energy` is the arithmetic mean of the numeric entries in the "
        "simulation field `variational_free_energy` (any `null` entries are omitted).",
        "- `mean_neg_efe` is the arithmetic mean of every numeric entry in the simulation field "
        "`expected_free_energy`. PyMDP 1.0 emits `neg_efe` (negative expected free energy) under "
        "that historical key; these values are **not** EFE. See `evidence/README.md`.",
        "- `observation_counts` and `action_counts` are joint-histogram bins over the rollout's "
        "`observations` and `actions`.",
        "- Rollouts use the GNN pipeline's PyMDP defaults (seeded); bitwise determinism across "
        "JAX/PyMDP versions is not claimed.",
        "- These are illustrative categorical POMDP rollouts, not empirical forecasts or tests of the "
        "a16z Big Ideas 2027 theses.",
        "",
    ]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Collection orchestrator
# ---------------------------------------------------------------------------


def _noop_log(_msg: str) -> None:
    return None


def collect_evidence(
    codes: Iterable[str] | None = None,
    out_dir: Path | str | None = None,
    *,
    workers: int = 1,
    timeout: int = DEFAULT_TIMEOUT,
    only_existing: bool = False,
    skip_simulation: bool = False,
    keep_going: bool = False,
    verbose: bool = False,
    log: Callable[[str], None] | None = None,
    command: str | None = None,
) -> dict[str, Any]:
    """Collect evidence for selected models and write summary/validation/report files.

    Raises ``MissingModelFilesError`` when required model files are missing,
    ``gnn.GNNUnavailable`` when no GNN CLI can be located, and ``ValueError`` for
    invalid options. Model-level step failures are recorded and reported via the
    returned ``ok`` flag (and the written files); they do not raise.
    """
    started = time.perf_counter()
    out_path = Path(out_dir) if out_dir is not None else EVIDENCE_DIR

    selected = resolve_codes(codes)
    existing, missing = partition_model_files(selected)
    if missing and not only_existing:
        raise MissingModelFilesError(missing)
    codes_to_run = existing if only_existing else selected
    if not codes_to_run:
        raise EvidenceError("No model files found for the selected scope.")

    try:
        timeout_int = int(timeout)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"invalid timeout: {timeout!r}") from exc
    if timeout_int <= 0:
        raise ValueError("timeout must be a positive number of seconds")

    try:
        workers_int = int(workers)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"invalid workers: {workers!r}") from exc
    if workers_int < 1:
        raise ValueError("workers must be >= 1")
    bounded_workers = min(workers_int, MAX_WORKERS)

    if gnn.find_gnn() is None:
        raise gnn.GNNUnavailable(
            "No GNN CLI found. Set GNN_HOME to a Generalized_Notation_Notation checkout "
            "with .venv installed, set GNN_BIN, or put gnn on PATH."
        )

    if out_path.exists() and not out_path.is_dir():
        raise EvidenceError(f"out-dir exists and is not a directory: {out_path}")
    out_path.mkdir(parents=True, exist_ok=True)

    emit: Callable[[str], None] = _noop_log
    if log is not None:
        emit = log
    elif verbose:
        emit = lambda msg: print(msg, flush=True)  # noqa: E731

    def run_one(code: str) -> ModelRun:
        return _safe_collect_model(
            code,
            out_path,
            timeout=timeout_int,
            skip_simulation=skip_simulation,
            log=emit,
        )

    runs: dict[str, ModelRun] = {}
    failures: dict[str, list[str]] = {}
    stopped_early = False

    if bounded_workers == 1 or len(codes_to_run) == 1:
        for code in codes_to_run:
            run = run_one(code)
            runs[code] = run
            if not run.ok:
                failures[code] = list(run.errors)
                if not keep_going:
                    stopped_early = True
                    break
    else:
        executor = ThreadPoolExecutor(max_workers=bounded_workers)
        future_to_code = {
            executor.submit(run_one, code): code for code in codes_to_run
        }
        try:
            for future in as_completed(future_to_code):
                code = future_to_code[future]
                run = future.result()
                runs[code] = run
                if not run.ok:
                    failures[code] = list(run.errors)
                    if not keep_going:
                        stopped_early = True
                        for pending in future_to_code:
                            pending.cancel()
                        break
        finally:
            for pending in future_to_code:
                pending.cancel()
            executor.shutdown(wait=True, cancel_futures=True)
            # Keep evidence from tasks that had already completed before cancellation.
            for pending, code in future_to_code.items():
                if code in runs or pending.cancelled() or not pending.done():
                    continue
                try:
                    run = pending.result()
                except Exception:  # noqa: BLE001
                    continue
                runs[code] = run
                if not run.ok:
                    failures[code] = list(run.errors)
        # Restore corpus order for deterministic output.
        runs = {code: runs[code] for code in codes_to_run if code in runs}

    attempted_codes = list(runs.keys())
    not_attempted = [code for code in codes_to_run if code not in runs]
    entries = {code: runs[code].entry for code in attempted_codes}

    gnn_version = next((run.gnn_version for run in runs.values() if run.gnn_version), "")
    if not gnn_version:
        gnn_version = probe_gnn_version()
    pymdp_version = next((run.pymdp_version for run in runs.values() if run.pymdp_version), "")
    if not pymdp_version:
        pymdp_version = probe_pymdp_version()
    gnn_commit = discover_gnn_commit()
    generated_at = now_utc_iso()

    summary = build_aggregate_summary(
        entries,
        gnn_commit=gnn_commit,
        gnn_version=gnn_version,
        pymdp_version=pymdp_version,
        generated_at=generated_at,
    )
    write_json(summary, out_path / "summary.json")

    # Repository validation over the same scope.
    emit("Running repository validation (validate_all, run_gnn=True)")
    all_corpus = set(all_codes())
    full_scope = (
        not only_existing
        and not stopped_early
        and set(attempted_codes) == all_corpus
    )
    validation_codes = None if full_scope else attempted_codes
    try:
        validation_report = validate_all(codes=validation_codes, run_gnn=True)
    except Exception as exc:  # noqa: BLE001
        validation_report = {
            "ok": False,
            "counts": {
                "selected": len(attempted_codes),
                "passed": 0,
                "failed": len(attempted_codes),
            },
            "ideas": {},
            "global_errors": [f"validate_all raised {type(exc).__name__}: {exc}"],
        }
    write_json(validation_report, out_path / "validation.json")

    wall_seconds = round(time.perf_counter() - started, 3)
    command_str = command or shlex.join([str(arg) for arg in sys.argv])
    skipped_codes = [code for code in attempted_codes if runs[code].skipped_simulation]
    report = format_report_markdown(
        summary,
        total_wall_time_seconds=wall_seconds,
        python_version=platform.python_version(),
        command=command_str,
        failures=failures,
        validation_report=validation_report,
        skipped_simulation_codes=skipped_codes,
        not_attempted=not_attempted,
    )
    (out_path / "report.md").write_text(report, encoding="utf-8")

    validation_ok = bool(validation_report.get("ok"))
    ok = (not failures) and validation_ok and not not_attempted
    return {
        "ok": ok,
        "stopped_early": stopped_early,
        "selected_codes": codes_to_run,
        "attempted_codes": attempted_codes,
        "not_attempted": not_attempted,
        "missing_model_files": missing,
        "summary": summary,
        "validation": validation_report,
        "failures": {code: list(errs) for code, errs in failures.items()},
        "out_dir": str(out_path),
        "summary_path": str(out_path / "summary.json"),
        "validation_path": str(out_path / "validation.json"),
        "report_path": str(out_path / "report.md"),
        "total_wall_time_seconds": wall_seconds,
    }
