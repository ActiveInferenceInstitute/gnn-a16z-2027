"""Cross-model interoperability runtime for gnn-a16z-2027.

The numeric core is pure Python (stdlib only): GNN matrix parsing from
``InitialParameterization``, an exact horizon-1 Active Inference agent,
coupled chain execution, uncoupled baselines, and JSON reporting. YAML
loading of ``interop/chains.yaml`` and ``corpus/ideas.yaml`` goes through
``gnn_a16z_2027.paths`` (PyYAML, a project dependency).

Conventions in one paragraph
----------------------------
Each model is a categorical POMDP (factored or classic) flattened to joint
``A[o, s] = P(o | s)``, ``B[u, s_next, s_prev] = P(s_next | s_prev, u)`` in action-slice order,
``C[o]`` log-preferences in nats, ``D[s]`` the initial-state prior, and
``E[u]`` the habit prior over actions. An uncoupled root runs generatively:
state from D, observation from A, action from the policy, next state from B.
A coupled child receives its parent's chosen action mapped through the edge's
``mapping`` as its observation, updates its belief, and chooses an action; its
belief prior still propagates through B. Every downstream action is compared
with its own uncoupled generative baseline under the same per-node seed and
the same action-sampling RNG stream (see ``docs/interoperability.md``).
"""

from __future__ import annotations

import hashlib
import itertools
import math
import random
import re
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any

from .paths import EVIDENCE_DIR, IDEAS_DIR, INTEROP_DIR, corpus_ideas, load_yaml, write_json

SCHEMA_VERSION = "1.0"
# Legacy defaults retained for backward-compatible imports; runtime sizes are data-driven.
N_STATES = 3
N_OBS = 3
N_ACTIONS = 3
DEFAULT_STEPS = 24
DEFAULT_SEEDS: tuple[int, ...] = tuple(range(8))
PROB_TOL = 1e-6
TENSOR_ORDER = "action_next_state_previous_state"

SEMANTIC_TYPES: frozenset[str] = frozenset(
    {
        "capability",
        "risk",
        "trust",
        "resource",
        "evidence",
        "coordination",
        "market",
        "attention",
        "state",
        "option",
        "outcome",
        "information",
    }
)
CHAIN_KINDS: frozenset[str] = frozenset({"section_loop", "spanning_loop"})

DEFAULT_CHAINS_PATH = INTEROP_DIR / "chains.yaml"
DEFAULT_MODELS_DIR = IDEAS_DIR
DEFAULT_OUT_PATH = EVIDENCE_DIR / "interop_results.json"


# ---------------------------------------------------------------------------
# Errors
# ---------------------------------------------------------------------------


class InteropError(RuntimeError):
    """Base class for clean interoperability failures."""


class ModelNotFoundError(InteropError):
    """A referenced model file does not exist."""


class ModelParseError(InteropError):
    """A GNN model file cannot be parsed or violates the categorical POMDP contract."""


class ChainValidationError(InteropError):
    """An interoperability chain configuration is invalid."""


class CoverageError(InteropError):
    """The chain configuration does not cover every expected model code."""


class InferenceError(InteropError):
    """An Active Inference computation received invalid numeric input."""


# ---------------------------------------------------------------------------
# GNN model parsing
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Model:
    """Validated categorical POMDP joint matrices (immutable tuples).

    ``A[o][s]`` is flattened joint observation x joint state, ``B[u][next][prev]``
    is action-first joint transition, and ``C``/``D``/``E`` are joint preference,
    prior, and habit vectors. For factored models, ``factors``, ``modalities``
    and ``action_name`` preserve the per-situation factor structure.
    """

    A: tuple[tuple[float, ...], ...]
    B: tuple[tuple[tuple[float, ...], ...], ...]
    C: tuple[float, ...]
    D: tuple[float, ...]
    E: tuple[float, ...]
    code: str | None = None
    name: str | None = None
    path: Path | None = None
    factors: tuple[dict[str, Any], ...] = ()
    modalities: tuple[dict[str, Any], ...] = ()
    action_name: str = "u"
    factorized: bool = False

    @property
    def n_states(self) -> int:
        return len(self.D)

    @property
    def n_obs(self) -> int:
        return len(self.C)

    @property
    def n_actions(self) -> int:
        return len(self.B)


@dataclass(frozen=True)
class _Token:
    kind: str
    value: str
    pos: int


_NUMBER_RE = re.compile(r"[+-]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][+-]?\d+)?")
_IDENT_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
_SECTION_RE = re.compile(r"^##\s+([A-Za-z0-9_]+)\s*$")


def _strip_comments(text: str) -> str:
    """Remove ``#`` comments line-by-line (GNN matrix/parameter comments)."""
    return "\n".join(line.split("#", 1)[0] for line in text.splitlines())


def parse_gnn_sections(text: str) -> dict[str, str]:
    """Split a GNN model file into its level-2 sections (independent of validate.py)."""
    sections: dict[str, str] = {}
    current: str | None = None
    buf: list[str] = []
    for line in text.splitlines():
        m = _SECTION_RE.match(line)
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


def _line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def _tokenize(text: str, context: str) -> list[_Token]:
    tokens: list[_Token] = []
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch.isspace():
            i += 1
            continue
        if ch in "{}()[],=":
            tokens.append(_Token(ch, ch, i))
            i += 1
            continue
        m = _NUMBER_RE.match(text, i)
        if m:
            tokens.append(_Token("NUMBER", m.group(0), i))
            i = m.end()
            continue
        m = _IDENT_RE.match(text, i)
        if m:
            tokens.append(_Token("IDENT", m.group(0), i))
            i = m.end()
            continue
        raise ModelParseError(f"{context}: unexpected character {ch!r} at line {_line_of(text, i)}")
    return tokens


class _ExpressionParser:
    """Recursive-descent parser for nested ``{}``, ``[]``, ``()`` number literals."""

    _CLOSE = {"{": "}", "[": "]", "(": ")"}

    def __init__(self, tokens: list[_Token], text: str, context: str) -> None:
        self.tokens = tokens
        self.text = text
        self.context = context
        self.pos = 0

    def peek(self) -> _Token | None:
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def pop(self) -> _Token:
        tok = self.peek()
        if tok is None:
            raise ModelParseError(f"{self.context}: unexpected end of expression")
        self.pos += 1
        return tok

    def parse_value(self) -> Any:
        tok = self.pop()
        if tok.kind == "NUMBER":
            try:
                value = float(tok.value)
            except ValueError as exc:  # pragma: no cover - regex guarantees a float
                raise ModelParseError(
                    f"{self.context}: invalid number {tok.value!r} at line {_line_of(self.text, tok.pos)}"
                ) from exc
            if not math.isfinite(value):
                raise ModelParseError(f"{self.context}: non-finite number {tok.value!r}")
            return value
        if tok.kind in self._CLOSE:
            close_kind = self._CLOSE[tok.kind]
            items: list[Any] = []
            nxt = self.peek()
            if nxt is not None and nxt.kind == close_kind:
                self.pop()
                return items
            while True:
                items.append(self.parse_value())
                sep = self.peek()
                if sep is not None and sep.kind == ",":
                    self.pop()
                    # Allow a trailing comma before the closing bracket.
                    after = self.peek()
                    if after is not None and after.kind == close_kind:
                        self.pop()
                        break
                    continue
                if sep is not None and sep.kind == close_kind:
                    self.pop()
                    break
                raise ModelParseError(
                    f"{self.context}: expected ',' or {close_kind!r} at line "
                    f"{_line_of(self.text, sep.pos) if sep else 'EOF'}"
                )
            return items
        raise ModelParseError(
            f"{self.context}: expected a number or container at line {_line_of(self.text, tok.pos)}"
        )


def parse_parameter_assignments(body: str) -> dict[str, Any]:
    """Parse ``SYMBOL = nested-number-literal`` assignments in a parameter block."""
    text = _strip_comments(body)
    tokens = _tokenize(text, "InitialParameterization")
    parser = _ExpressionParser(tokens, text, "InitialParameterization")
    assignments: dict[str, Any] = {}
    while parser.peek() is not None:
        tok = parser.pop()
        if tok.kind != "IDENT":
            raise ModelParseError(
                f"InitialParameterization: expected a symbol name at line {_line_of(text, tok.pos)}, "
                f"got {tok.value!r}"
            )
        eq = parser.pop()
        if eq.kind != "=":
            raise ModelParseError(
                f"InitialParameterization: expected '=' after {tok.value!r} at line {_line_of(text, eq.pos)}"
            )
        if tok.value in assignments:
            raise ModelParseError(f"InitialParameterization: duplicate assignment for {tok.value}")
        assignments[tok.value] = parser.parse_value()
    return assignments


def parse_model_parameters(body: str) -> dict[str, str]:
    """Parse ``key: value`` lines from the ModelParameters section."""
    out: dict[str, str] = {}
    for raw_line in body.splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        key, val = line.split(":", 1)
        out[key.strip()] = val.strip()
    return out


def _is_seq(value: Any) -> bool:
    return isinstance(value, (list, tuple))


def _shape_text(value: Any) -> str:
    if _is_seq(value):
        if not value:
            return "0"
        return f"{len(value)}x{_shape_text(value[0])}" if _is_seq(value[0]) else f"{len(value)}"
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return "scalar"
    return type(value).__name__


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _as_vector(value: Any, name: str, *, expected_len: int | None = None,
               probability: bool = False) -> list[float]:
    if _is_seq(value):
        if len(value) == 1 and _is_seq(value[0]):
            value = value[0]
        if _is_seq(value) and all(_is_number(x) for x in value):
            vals = [float(x) for x in value]
            if expected_len is not None and len(vals) != expected_len:
                raise ModelParseError(f"{name} must have {expected_len} entries, got {len(vals)}")
            if not vals or any(not math.isfinite(x) for x in vals):
                raise ModelParseError(f"{name} must contain finite numbers")
            if probability:
                if any(x < 0.0 or x > 1.0 + 1e-9 for x in vals):
                    raise ModelParseError(f"{name} entries must lie in [0, 1]")
                total = sum(vals)
                if abs(total - 1.0) > PROB_TOL:
                    raise ModelParseError(f"{name} probabilities sum to {total:.12g}, expected 1")
            return vals
    raise ModelParseError(f"{name} must be a numeric vector, got shape {_shape_text(value)}")


def _as_matrix_2d(value: Any, name: str) -> list[list[float]]:
    if not _is_seq(value) or not value or not all(_is_seq(row) for row in value):
        raise ModelParseError(f"{name} must be a rectangular 2D matrix, got shape {_shape_text(value)}")
    n_cols = len(value[0])
    if n_cols < 1 or any(len(row) != n_cols for row in value):
        raise ModelParseError(f"{name} must be rectangular, got shape {_shape_text(value)}")
    rows: list[list[float]] = []
    for row in value:
        if not all(_is_number(x) for x in row):
            raise ModelParseError(f"{name} must contain only numbers")
        vals = [float(x) for x in row]
        if any(not math.isfinite(x) for x in vals):
            raise ModelParseError(f"{name} contains non-finite values")
        rows.append(vals)
    return rows


def _as_tensor_3d(value: Any, name: str) -> list[list[list[float]]]:
    if not _is_seq(value) or not value:
        raise ModelParseError(f"{name} must be a non-empty action tensor, got shape {_shape_text(value)}")
    blocks: list[list[list[float]]] = []
    n_states: int | None = None
    for u, block in enumerate(value):
        mat = _as_matrix_2d(block, f"{name}[{u}]")
        if n_states is None:
            n_states = len(mat)
        if len(mat) != n_states or any(len(row) != n_states for row in mat):
            raise ModelParseError(f"{name} must have square state blocks of equal size")
        blocks.append(mat)
    return blocks


def validate_matrices(
    A: Any, B: Any, C: Any, D: Any, E: Any, *, context: str = "model", tol: float = PROB_TOL
) -> tuple[
    tuple[tuple[float, ...], ...],
    tuple[tuple[tuple[float, ...], ...], ...],
    tuple[float, ...],
    tuple[float, ...],
    tuple[float, ...],
]:
    """Validate arbitrary-size joint matrices; return immutable tuples."""
    A_mat = _as_matrix_2d(A, f"{context}: A")
    n_obs = len(A_mat)
    n_states = len(A_mat[0])
    if n_obs < 1 or n_states < 1:
        raise ModelParseError(f"{context}: A must be non-empty")
    for o in range(n_obs):
        for s in range(n_states):
            x = A_mat[o][s]
            if x < 0.0 or x > 1.0 + 1e-9:
                raise ModelParseError(f"{context}: A[{o},{s}]={x} is not a probability in [0, 1]")
    for s in range(n_states):
        col_sum = sum(A_mat[o][s] for o in range(n_obs))
        if abs(col_sum - 1.0) > tol:
            raise ModelParseError(f"{context}: A column {s} sums to {col_sum:.12g}, expected 1")

    B_ten = _as_tensor_3d(B, f"{context}: B")
    n_actions = len(B_ten)
    if len(B_ten[0]) != n_states:
        raise ModelParseError(
            f"{context}: B state dimension {len(B_ten[0])} does not match A state dimension {n_states}"
        )
    for u in range(n_actions):
        for sp in range(n_states):
            for s in range(n_states):
                x = B_ten[u][sp][s]
                if x < 0.0 or x > 1.0 + 1e-9:
                    raise ModelParseError(f"{context}: B[{u},{sp},{s}]={x} is not a probability in [0, 1]")
        for s in range(n_states):
            col_sum = sum(B_ten[u][sp][s] for sp in range(n_states))
            if abs(col_sum - 1.0) > tol:
                raise ModelParseError(
                    f"{context}: B action {u} previous-state column {s} sums to "
                    f"{col_sum:.12g}, expected 1 (B[u,s_next,s_prev] columns sum to 1)"
                )

    C_vec = _as_vector(C, f"{context}: C", expected_len=n_obs)
    if any(not math.isfinite(x) for x in C_vec):
        raise ModelParseError(f"{context}: C must contain finite log-preferences")
    D_vec = _as_vector(D, f"{context}: D", expected_len=n_states, probability=True)
    E_vec = _as_vector(E, f"{context}: E", expected_len=n_actions, probability=True)

    return (
        tuple(tuple(float(x) for x in row) for row in A_mat),
        tuple(tuple(tuple(float(x) for x in row) for row in sl) for sl in B_ten),
        tuple(float(x) for x in C_vec),
        tuple(float(x) for x in D_vec),
        tuple(float(x) for x in E_vec),
    )


def make_model(
    A: Any,
    B: Any,
    C: Any,
    D: Any,
    E: Any,
    *,
    code: str | None = None,
    name: str | None = None,
    path: Path | None = None,
    factors: tuple[dict[str, Any], ...] = (),
    modalities: tuple[dict[str, Any], ...] = (),
    action_name: str = "u",
    factorized: bool = False,
) -> Model:
    """Build a validated :class:`Model` from nested numeric sequences."""
    A_t, B_t, C_t, D_t, E_t = validate_matrices(A, B, C, D, E)
    return Model(
        A=A_t, B=B_t, C=C_t, D=D_t, E=E_t, code=code, name=name, path=path,
        factors=factors, modalities=modalities, action_name=action_name, factorized=factorized,
    )


def _nested_get(matrix: Any, index: tuple[int, ...]) -> float:
    cur = matrix
    for i in index:
        cur = cur[i]
    return float(cur)


def _parse_dims(section_body: str) -> dict[str, list[int]]:
    dims: dict[str, list[int]] = {}
    for raw in section_body.splitlines():
        line = raw.split("#", 1)[0].strip()
        m = re.match(r"^([A-Za-z_\u03c0][A-Za-z0-9_\u03c0]*)\s*\[([^\]]+)\]", line)
        if not m:
            continue
        name = m.group(1)
        entries = [part.strip() for part in m.group(2).split(",")]
        ints: list[int] = []
        for part in entries:
            if "=" in part:
                break
            try:
                ints.append(int(float(part)))
            except ValueError:
                break
        if ints:
            dims[name] = ints
    return dims


def _parse_connections(section_body: str) -> dict[str, list[str]]:
    parents: dict[str, list[str]] = {}
    ident_re = re.compile(r"[A-Za-z_\u03c0][A-Za-z0-9_\u03c0]*")
    for raw in section_body.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        m = re.match(
            r"^\s*(\([^)]*\)|[A-Za-z_\u03c0][A-Za-z0-9_\u03c0]*)\s*(->|>|-)\s*"
            r"(\([^)]*\)|[A-Za-z_\u03c0][A-Za-z0-9_\u03c0]*)\s*$",
            line,
        )
        if not m:
            continue
        left = ident_re.findall(m.group(1))
        right = ident_re.findall(m.group(3))
        relation = m.group(2)
        if relation in (">", "->"):
            for src in left:
                for dst in right:
                    bucket = parents.setdefault(dst, [])
                    if src not in bucket:
                        bucket.append(src)
    return parents


def parse_factored_sections(sections: Mapping[str, str]) -> Model:
    """Parse a custom factored GNN model and compose its joint POMDP matrices."""
    params = parse_model_parameters(sections.get("ModelParameters", ""))
    dims = _parse_dims(sections.get("StateSpaceBlock", ""))
    parents = _parse_connections(sections.get("Connections", ""))
    assignments = parse_parameter_assignments(sections.get("InitialParameterization", ""))
    factor_names = [name for name in dims if name.startswith("s_") and not name.startswith("s_prime")]
    modality_names = [name for name in dims if name.startswith("o_") and not name.startswith("o_prime")]
    if not factor_names or not modality_names:
        raise ModelParseError("factored model needs s_* state factors and o_* observation modalities")
    factor_sizes = [dims[name][0] for name in factor_names]
    modality_sizes = [dims[name][0] for name in modality_names]
    factor_by_suffix = {name[2:]: (idx, name) for idx, name in enumerate(factor_names)}
    modality_by_suffix = {name[2:]: (idx, name) for idx, name in enumerate(modality_names)}
    action_vars = [name for name in dims if name == "u" or name.startswith("u_")]
    if "num_actions" in params:
        try:
            n_actions = int(params["num_actions"])
        except ValueError as exc:
            raise ModelParseError("ModelParameters.num_actions must be an integer") from exc
    elif action_vars and dims[action_vars[0]]:
        n_actions = dims[action_vars[0]][0]
    else:
        raise ModelParseError("factored model must declare num_actions or a u variable")
    if n_actions < 1:
        raise ModelParseError("num_actions must be positive")
    if "num_hidden_states" in params:
        try:
            declared_states = int(params["num_hidden_states"])
        except ValueError as exc:
            raise ModelParseError("ModelParameters.num_hidden_states must be an integer") from exc
        if declared_states != math.prod(factor_sizes):
            raise ModelParseError(
                f"num_hidden_states={declared_states} does not match factor product {math.prod(factor_sizes)}"
            )
    if "num_obs" in params:
        try:
            declared_obs = int(params["num_obs"])
        except ValueError as exc:
            raise ModelParseError("ModelParameters.num_obs must be an integer") from exc
        if declared_obs != math.prod(modality_sizes):
            raise ModelParseError(
                f"num_obs={declared_obs} does not match modality product {math.prod(modality_sizes)}"
            )

    A_mods: dict[str, dict[str, Any]] = {}
    C_mods: dict[str, list[float]] = {}
    B_facts: dict[str, dict[str, Any]] = {}
    D_facts: dict[str, list[float]] = {}
    for key, value in assignments.items():
        if key.startswith("A_"):
            suffix = key[2:]
            if suffix not in modality_by_suffix:
                raise ModelParseError(f"{key} does not match any o_{suffix} modality")
            mod_idx, mod_name = modality_by_suffix[suffix]
            arr = _as_nested_rect(value, f"{key}")
            obs_size = modality_sizes[mod_idx]
            if len(arr) != obs_size:
                raise ModelParseError(f"{key} outcome dimension {len(arr)} != modality size {obs_size}")
            linked = [p for p in parents.get(key, []) if p in factor_names]
            if linked:
                parent_indices = [factor_names.index(p) for p in linked]
            else:
                parent_indices = list(range(len(factor_names)))
            expected_shape = [obs_size] + [factor_sizes[i] for i in parent_indices]
            if _nested_shape(arr) != expected_shape:
                raise ModelParseError(
                    f"{key} shape {_nested_shape(arr)} does not match declared parent shape {expected_shape}"
                )
            numeric = _as_nested_floats(arr, key)
            for coords in itertools.product(*[range(factor_sizes[i]) for i in parent_indices]):
                total = sum(_nested_get(numeric, (o,) + coords) for o in range(obs_size))
                if abs(total - 1.0) > PROB_TOL:
                    raise ModelParseError(
                        f"{key} conditional for parents {coords} sums to {total:.12g}, expected 1"
                    )
            A_mods[mod_name] = {"matrix": numeric, "parents": parent_indices}
        elif key.startswith("B_"):
            suffix = key[2:]
            if suffix not in factor_by_suffix:
                raise ModelParseError(f"{key} does not match any s_{suffix} state factor")
            fac_idx, fac_name = factor_by_suffix[suffix]
            n_i = factor_sizes[fac_idx]
            slices = _coerce_factor_b_slices(value, key, n_i, n_actions, params, suffix)
            B_facts[fac_name] = {"slices": slices, "index": fac_idx}
        elif key.startswith("C_"):
            suffix = key[2:]
            if suffix not in modality_by_suffix:
                raise ModelParseError(f"{key} does not match any o_{suffix} modality")
            mod_idx, mod_name = modality_by_suffix[suffix]
            C_mods[mod_name] = _as_vector(value, key, expected_len=modality_sizes[mod_idx])
        elif key.startswith("D_"):
            suffix = key[2:]
            if suffix not in factor_by_suffix:
                raise ModelParseError(f"{key} does not match any s_{suffix} state factor")
            fac_idx, fac_name = factor_by_suffix[suffix]
            D_facts[fac_name] = _as_vector(value, key, expected_len=factor_sizes[fac_idx], probability=True)
        elif key == "E":
            pass
        elif key in ("A", "B", "C", "D"):
            raise ModelParseError(f"factored model mixes classic {key} with factorized matrices")
    if set(A_mods) != set(modality_names):
        raise ModelParseError(f"missing A_* matrices for modalities {sorted(set(modality_names) - set(A_mods))}")
    if set(B_facts) != set(factor_names):
        raise ModelParseError(f"missing B_* matrices for factors {sorted(set(factor_names) - set(B_facts))}")
    if set(C_mods) != set(modality_names):
        raise ModelParseError(f"missing C_* vectors for modalities {sorted(set(modality_names) - set(C_mods))}")
    if set(D_facts) != set(factor_names):
        raise ModelParseError(f"missing D_* vectors for factors {sorted(set(factor_names) - set(D_facts))}")
    if "E" not in assignments:
        raise ModelParseError("factored model must declare an E habit prior vector")
    E_vec = _as_vector(assignments["E"], "E", expected_len=n_actions, probability=True)

    state_tuples = list(itertools.product(*[range(sz) for sz in factor_sizes]))
    obs_tuples = list(itertools.product(*[range(sz) for sz in modality_sizes]))
    A_joint = [[0.0] * len(state_tuples) for _ in obs_tuples]
    for oi, otup in enumerate(obs_tuples):
        for si, stup in enumerate(state_tuples):
            val = 1.0
            for mod_idx, mod_name in enumerate(modality_names):
                info = A_mods[mod_name]
                coords = (otup[mod_idx],) + tuple(stup[p] for p in info["parents"])
                val *= _nested_get(info["matrix"], coords)
            A_joint[oi][si] = val
    for si in range(len(state_tuples)):
        total = sum(A_joint[oi][si] for oi in range(len(obs_tuples)))
        if abs(total - 1.0) > PROB_TOL:
            raise ModelParseError(f"composed joint A column {si} sums to {total:.12g}, expected 1")
    B_joint = [[[0.0] * len(state_tuples) for _ in state_tuples] for _ in range(n_actions)]
    for action in range(n_actions):
        for pi, ptup in enumerate(state_tuples):
            for ni, ntup in enumerate(state_tuples):
                val = 1.0
                for fac_idx, fac_name in enumerate(factor_names):
                    slices = B_facts[fac_name]["slices"]
                    sl = slices[0] if len(slices) == 1 else slices[action]
                    val *= float(sl[ntup[fac_idx]][ptup[fac_idx]])
                B_joint[action][ni][pi] = val
    C_joint = [0.0] * len(obs_tuples)
    for oi, otup in enumerate(obs_tuples):
        C_joint[oi] = sum(C_mods[mod_name][otup[mi]] for mi, mod_name in enumerate(modality_names))
    D_joint = [1.0] * len(state_tuples)
    for si, stup in enumerate(state_tuples):
        for fi, fac_name in enumerate(factor_names):
            D_joint[si] *= D_facts[fac_name][stup[fi]]
    dtotal = sum(D_joint)
    if dtotal <= 0 or not math.isfinite(dtotal):
        raise ModelParseError("composed joint D has invalid mass")
    D_joint = [x / dtotal for x in D_joint]

    A_t, B_t, C_t, D_t, E_t = validate_matrices(A_joint, B_joint, C_joint, D_joint, E_vec)
    factors_meta = tuple(
        {"name": name[2:], "gnn_name": name, "size": factor_sizes[idx], "index": idx}
        for idx, name in enumerate(factor_names)
    )
    mods_meta = tuple(
        {"name": name[2:], "gnn_name": name, "size": modality_sizes[idx], "index": idx}
        for idx, name in enumerate(modality_names)
    )
    action_name = action_vars[0] if action_vars else "u"
    return Model(
        A=A_t, B=B_t, C=C_t, D=D_t, E=E_t,
        factors=factors_meta, modalities=mods_meta, action_name=action_name, factorized=True,
    )


def _nested_shape(value: Any) -> list[int]:
    if _is_seq(value):
        return [len(value)] + (_nested_shape(value[0]) if value and _is_seq(value[0]) else [])
    return []


def _as_nested_rect(value: Any, name: str) -> list[Any]:
    shape = _nested_shape(value)
    if len(shape) < 2:
        raise ModelParseError(f"{name} must be a nested matrix, got shape {_shape_text(value)}")
    def check(node: Any, dims: list[int]) -> None:
        if not dims:
            if not _is_number(node):
                raise ModelParseError(f"{name} must contain only numbers")
            return
        if not _is_seq(node) or len(node) != dims[0]:
            raise ModelParseError(f"{name} is not rectangular at shape {shape}")
        for child in node:
            check(child, dims[1:])
    check(value, shape)
    return value


def _as_nested_floats(value: Any, name: str) -> Any:
    if _is_seq(value):
        return [_as_nested_floats(v, name) for v in value]
    if not _is_number(value):
        raise ModelParseError(f"{name} contains non-numeric entry")
    val = float(value)
    if not math.isfinite(val):
        raise ModelParseError(f"{name} contains non-finite entry")
    return val


def _coerce_factor_b_slices(value: Any, name: str, n_i: int, n_actions: int,
                            params: Mapping[str, str], suffix: str) -> list[list[list[float]]]:
    raw = _as_nested_floats(_as_nested_rect(value, name), name)
    shape = _nested_shape(raw)
    declared = params.get(f"b_tensor_order_{suffix}") or params.get("b_tensor_order") or ""
    canonical_orders = {"action_next_state_previous_state"}
    if declared and declared not in canonical_orders:
        raise ModelParseError(
            f"{name}: unsupported declared order {declared!r}; use action_next_state_previous_state"
        )
    slices: list[list[list[float]]]
    if shape == [n_i, n_i]:
        slices = [raw]
    elif len(shape) == 3 and shape[1:] == [n_i, n_i] and shape[0] in (1, n_actions):
        slices = raw
    else:
        raise ModelParseError(
            f"{name} shape {shape} must be [{n_i},{n_i}] or [1-or-{n_actions},{n_i},{n_i}]"
        )
    if len(slices) == n_actions and n_actions == 1:
        pass
    for ai, sl in enumerate(slices):
        for prev in range(n_i):
            total = sum(float(sl[nxt][prev]) for nxt in range(n_i))
            if abs(total - 1.0) > PROB_TOL:
                raise ModelParseError(
                    f"{name} action {ai} previous-state column {prev} sums to {total:.12g}, expected 1"
                )
        for row in sl:
            for x in row:
                if x < 0.0 or x > 1.0 + 1e-9:
                    raise ModelParseError(f"{name} contains probability out of [0,1]")
    return slices


def parse_model_text(
    text: str,
    *,
    code: str | None = None,
    name: str | None = None,
    path: Path | None = None,
) -> Model:
    """Parse and validate a complete GNN model file's text (classic or factored)."""
    sections = parse_gnn_sections(text)
    if "InitialParameterization" not in sections:
        raise ModelParseError("missing ## InitialParameterization section")
    if "ModelParameters" not in sections:
        raise ModelParseError("missing ## ModelParameters section")
    assignments = parse_parameter_assignments(sections["InitialParameterization"])
    factored = any(
        key.startswith(("A_", "B_", "C_", "D_")) for key in assignments
    ) or any(key in sections.get("ModelParameters", "") for key in ("num_factors:", "num_factors :"))
    model_name = name if name is not None else sections.get("ModelName")
    clean_name = model_name.strip() if isinstance(model_name, str) else None
    if factored:
        parsed = parse_factored_sections(sections)
        return Model(
            A=parsed.A, B=parsed.B, C=parsed.C, D=parsed.D, E=parsed.E,
            code=code, name=clean_name, path=path,
            factors=parsed.factors, modalities=parsed.modalities,
            action_name=parsed.action_name, factorized=True,
        )
    params = parse_model_parameters(sections["ModelParameters"])
    order = params.get("b_tensor_order")
    if order is None:
        raise ModelParseError("ModelParameters must declare b_tensor_order: action_next_state_previous_state")
    if order != TENSOR_ORDER:
        raise ModelParseError(
            f"unsupported b_tensor_order={order!r}; expected {TENSOR_ORDER!r} (action-slice B convention)"
        )
    missing = [sym for sym in ("A", "B", "C", "D", "E") if sym not in assignments]
    if missing:
        raise ModelParseError(f"InitialParameterization is missing matrices: {missing}")
    A_t, B_t, C_t, D_t, E_t = validate_matrices(
        assignments["A"], assignments["B"], assignments["C"], assignments["D"], assignments["E"]
    )
    for key, actual in (
        ("num_hidden_states", len(D_t)),
        ("num_obs", len(C_t)),
        ("num_actions", len(B_t)),
    ):
        if key in params:
            try:
                declared = int(params[key])
            except ValueError as exc:
                raise ModelParseError(f"ModelParameters.{key}={params[key]!r} is not an integer") from exc
            if declared != actual:
                raise ModelParseError(f"ModelParameters.{key}={declared} does not match parsed dimension {actual}")
    return Model(A=A_t, B=B_t, C=C_t, D=D_t, E=E_t, code=code, name=clean_name, path=path)


def apply_model_to_spec(spec: dict[str, Any], model: Model) -> dict[str, Any]:
    """Inject joint action-first matrices into a parsed GNN spec for in-process PyMDP."""
    init = spec.setdefault("initialparameterization", {})
    init.update(
        {
            "A": [list(row) for row in model.A],
            "B": [[list(row) for row in block] for block in model.B],
            "C": list(model.C),
            "D": list(model.D),
            "E": list(model.E),
        }
    )
    params = spec.setdefault("model_parameters", {})
    params.update(
        {
            "num_hidden_states": model.n_states,
            "num_obs": model.n_obs,
            "num_actions": model.n_actions,
            "b_tensor_order": TENSOR_ORDER,
        }
    )
    return spec


def parse_model_file(path: Path | str, *, code: str | None = None) -> Model:
    """Read, parse, and validate one ``model.gnn.md`` file."""
    p = Path(path)
    if not p.is_file():
        raise ModelNotFoundError(f"model file not found: {p}")
    text = p.read_text(encoding="utf-8")
    try:
        return parse_model_text(text, code=code, path=p)
    except ModelParseError as exc:
        raise ModelParseError(f"{p}: {exc}") from exc


@lru_cache(maxsize=1)
def _corpus_index() -> dict[str, dict[str, Any]]:
    return {str(idea["code"]): idea for idea in corpus_ideas()}


def expected_model_codes() -> list[str]:
    """All 46 model codes from corpus/ideas.yaml, sorted."""
    codes = sorted(_corpus_index())
    if len(codes) != 46:
        raise InteropError(f"corpus/ideas.yaml has {len(codes)} ideas, expected 46")
    return codes


def resolve_model_path(code: str, models_dir: Path | str) -> Path:
    """Locate ``ideas/Mxx_slug/model.gnn.md`` (or a flat ``Mxx.gnn.md``) under models_dir."""
    root = Path(models_dir)
    idea = _corpus_index().get(code)
    candidates: list[Path] = []
    if idea is not None:
        candidates.append(root / f"{code}_{idea['slug']}" / "model.gnn.md")
    candidates.append(root / code / "model.gnn.md")
    candidates.append(root / f"{code}.gnn.md")
    candidates.append(root / f"{code}.md")
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    if root.is_dir():
        matches = sorted(root.glob(f"{code}_*/model.gnn.md"))
        if len(matches) == 1:
            return matches[0]
    expected = candidates[0] if candidates else root / code
    raise ModelNotFoundError(f"model file for {code} not found under {root} (expected e.g. {expected})")


def load_model(code: str, models_dir: Path | str) -> Model:
    """Resolve, parse, and validate the model for ``code``."""
    path = resolve_model_path(code, models_dir)
    return parse_model_file(path, code=code)


# ---------------------------------------------------------------------------
# Chain configuration
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Edge:
    from_code: str
    to_code: str
    semantic_type: str
    mapping: tuple[int, ...]
    rationale: str


@dataclass(frozen=True)
class Chain:
    id: str
    title: str
    kind: str
    rationale: str
    steps: tuple[str, ...]
    seeds: tuple[int, ...]
    edges: tuple[Edge, ...]


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def parse_chains(data: Any, *, expected_codes: Sequence[str] | None = None) -> list[Chain]:
    """Parse and validate chain configuration data (raises ChainValidationError)."""
    expected = set(expected_codes if expected_codes is not None else expected_model_codes())
    errors: list[str] = []

    if isinstance(data, list):
        raw_chains = data
    elif isinstance(data, dict) and isinstance(data.get("chains"), list):
        raw_chains = data["chains"]
    else:
        raise ChainValidationError("chain configuration must be a mapping with a 'chains' list")

    if not raw_chains:
        raise ChainValidationError("chain configuration has no chains")

    chains: list[Chain] = []
    seen_ids: set[str] = set()
    for idx, raw in enumerate(raw_chains):
        label = f"chains[{idx}]"
        if not isinstance(raw, dict):
            errors.append(f"{label}: must be a mapping")
            continue
        chain_id = raw.get("id")
        if isinstance(chain_id, str) and chain_id.strip():
            label = f"chains[{idx}] ({chain_id})"
        else:
            errors.append(f"{label}: id must be a non-empty string")

        title = raw.get("title")
        if not isinstance(title, str) or not title.strip():
            errors.append(f"{label}: title must be a non-empty string")
        kind = raw.get("kind")
        if kind not in CHAIN_KINDS:
            errors.append(f"{label}: kind={kind!r} must be one of {sorted(CHAIN_KINDS)}")
        rationale = raw.get("rationale")
        if not isinstance(rationale, str) or not rationale.strip():
            errors.append(f"{label}: rationale must be a non-empty string")

        raw_steps = raw.get("steps")
        sequence: list[Any] | None = None
        if isinstance(raw_steps, list):
            sequence = raw_steps
        elif _is_int(raw_steps) and isinstance(raw.get("sequence"), list):
            # Tolerate a chain file that uses `steps` for the horizon and
            # `sequence` for the node list; result JSON always uses that naming.
            sequence = raw["sequence"]
        elif isinstance(raw.get("sequence"), list):
            sequence = raw["sequence"]
        if sequence is None:
            errors.append(f"{label}: steps must be a non-empty list of model codes")
            sequence = []
        if not sequence:
            errors.append(f"{label}: steps must not be empty")
        steps: list[str] = []
        for step in sequence:
            if not isinstance(step, str):
                errors.append(f"{label}: step {step!r} must be a model code string")
                continue
            if step not in expected:
                errors.append(f"{label}: unknown model code {step!r}")
            if step in steps:
                errors.append(f"{label}: duplicate model code {step!r} in steps")
            steps.append(step)
        step_index = {code: i for i, code in enumerate(steps)}

        raw_seeds = raw.get("seeds", list(DEFAULT_SEEDS))
        seeds: list[int] = []
        if not isinstance(raw_seeds, list) or not raw_seeds:
            errors.append(f"{label}: seeds must be a non-empty list of integers")
        else:
            for seed in raw_seeds:
                if not _is_int(seed):
                    errors.append(f"{label}: seed {seed!r} must be an integer")
                else:
                    seeds.append(seed)
            if len(set(seeds)) != len(seeds):
                errors.append(f"{label}: seeds must be unique")

        raw_edges = raw.get("edges")
        edges: list[Edge] = []
        if not isinstance(raw_edges, list) or not raw_edges:
            errors.append(f"{label}: edges must be a non-empty list")
            raw_edges = []
        seen_edge_pairs: set[tuple[str, str]] = set()
        indegree: dict[str, int] = {}
        for eidx, raw_edge in enumerate(raw_edges):
            elabel = f"{label} edges[{eidx}]"
            if not isinstance(raw_edge, dict):
                errors.append(f"{elabel}: must be a mapping")
                continue
            src = raw_edge.get("from")
            dst = raw_edge.get("to")
            if not isinstance(src, str) or src not in step_index:
                errors.append(f"{elabel}: from={src!r} is not in steps")
                continue
            if not isinstance(dst, str) or dst not in step_index:
                errors.append(f"{elabel}: to={dst!r} is not in steps")
                continue
            pair = (src, dst)
            if pair in seen_edge_pairs:
                errors.append(f"{elabel}: duplicate edge {src}->{dst}")
                continue
            seen_edge_pairs.add(pair)
            if src != dst and step_index[src] > step_index[dst]:
                errors.append(
                    f"{elabel}: edge {src}->{dst} runs backwards in steps order "
                    f"(position {step_index[src]} > {step_index[dst]})"
                )
            indegree[dst] = indegree.get(dst, 0) + 1
            if indegree[dst] > 1:
                errors.append(
                    f"{elabel}: node {dst} has multiple incoming edges; coupled children "
                    "may have at most one incoming edge"
                )
            semantic_type = raw_edge.get("semantic_type")
            if semantic_type not in SEMANTIC_TYPES:
                errors.append(
                    f"{elabel}: semantic_type={semantic_type!r} must be one of {sorted(SEMANTIC_TYPES)}"
                )
            mapping = raw_edge.get("mapping")
            mapping_t: tuple[int, ...] | None = None
            if (
                not isinstance(mapping, (list, tuple))
                or len(mapping) != 3
                or not all(_is_int(x) and x >= 0 for x in mapping)
                or sorted(int(x) for x in mapping) != [0, 1, 2]
            ):
                errors.append(
                    f"{elabel}: mapping={mapping!r} must be a permutation of three observation slots [0, 1, 2]"
                )
            else:
                mapping_t = tuple(int(x) for x in mapping)
            edge_rationale = raw_edge.get("rationale")
            if not isinstance(edge_rationale, str) or not edge_rationale.strip():
                errors.append(f"{elabel}: rationale must be a non-empty string")
            if mapping_t is not None and isinstance(semantic_type, str) and isinstance(edge_rationale, str):
                edges.append(
                    Edge(
                        from_code=src,
                        to_code=dst,
                        semantic_type=semantic_type,
                        mapping=mapping_t,
                        rationale=edge_rationale.strip(),
                    )
                )

        if isinstance(chain_id, str) and chain_id.strip():
            if chain_id in seen_ids:
                errors.append(f"{label}: duplicate chain id {chain_id!r}")
            seen_ids.add(chain_id)
            chains.append(
                Chain(
                    id=chain_id,
                    title=title.strip() if isinstance(title, str) else "",
                    kind=str(kind),
                    rationale=rationale.strip() if isinstance(rationale, str) else "",
                    steps=tuple(steps),
                    seeds=tuple(seeds),
                    edges=tuple(edges),
                )
            )

    if errors:
        raise ChainValidationError(
            "invalid chain configuration:\n" + "\n".join(f" - {err}" for err in errors)
        )
    return chains


def load_chains(
    path: Path | str | None = None, *, expected_codes: Sequence[str] | None = None
) -> list[Chain]:
    """Load and validate a YAML chain file (default: interop/chains.yaml)."""
    p = Path(path) if path is not None else DEFAULT_CHAINS_PATH
    if not p.is_file():
        raise ChainValidationError(f"chains file not found: {p}")
    try:
        data = load_yaml(p)
    except Exception as exc:  # noqa: BLE001 - YAML parser errors vary by version
        raise ChainValidationError(f"could not parse chains YAML {p}: {exc}") from exc
    return parse_chains(data, expected_codes=expected_codes)


def coverage_report(
    chains: Sequence[Chain], *, expected_codes: Sequence[str] | None = None
) -> dict[str, Any]:
    """Coverage of expected model codes across the supplied chains."""
    expected = list(expected_codes if expected_codes is not None else expected_model_codes())
    covered = sorted({code for chain in chains for code in chain.steps})
    uncovered = sorted(set(expected) - set(covered))
    return {
        "models_expected": len(expected),
        "models_covered": covered,
        "uncovered": uncovered,
        "chains_covering_all": not uncovered and len(covered) == len(expected),
    }


# ---------------------------------------------------------------------------
# Exact horizon-1 Active Inference
# ---------------------------------------------------------------------------


def _normalize(values: Sequence[float], name: str) -> list[float]:
    vals = [float(x) for x in values]
    if not vals:
        raise InferenceError(f"{name} must be non-empty")
    for i, x in enumerate(vals):
        if not math.isfinite(x) or x < 0.0:
            raise InferenceError(f"{name}[{i}]={x!r} must be finite and nonnegative")
    total = sum(vals)
    if total <= 0.0:
        raise InferenceError(f"{name} has zero total mass")
    return [x / total for x in vals]


def update_belief(model: Model, prior: Sequence[float], observation: int) -> list[float]:
    """Bayesian belief update ``b(s) ∝ p(s) * A[o, s]`` on one observation.

    ``prior`` is the belief before seeing the observation (``D`` at t=0, or the
    B-predicted prior at later steps). If the observation has zero probability
    under the prior (``Σ p(s) A[o,s] = 0``), fall back to the normalized
    likelihood column ``A[o, :]``; this keeps structurally sparse models
    numerically defined without changing the standard update.
    """
    n_states = model.n_states
    if not _is_int(observation) or observation < 0 or observation >= model.n_obs:
        raise InferenceError(f"observation must be an integer in 0..{model.n_obs - 1}, got {observation!r}")
    p = _normalize(prior, "prior belief")
    if len(p) != n_states:
        raise InferenceError(f"prior belief must have length {n_states}")
    likelihood = [model.A[observation][s] for s in range(n_states)]
    post = [p[s] * likelihood[s] for s in range(n_states)]
    total = sum(post)
    if total <= 0.0:
        likelihood_total = sum(likelihood)
        if likelihood_total <= 0.0:
            raise InferenceError(f"observation {observation} has zero likelihood under every hidden state")
        return [x / likelihood_total for x in likelihood]
    return [x / total for x in post]


def predict_next_belief(model: Model, belief: Sequence[float], action: int) -> list[float]:
    """Belief prior for the next step: ``q(s') = Σ_s B[u, s', s] b(s)``."""
    n_states = model.n_states
    if not _is_int(action) or action < 0 or action >= model.n_actions:
        raise InferenceError(f"action must be an integer in 0..{model.n_actions - 1}, got {action!r}")
    b = _normalize(belief, "belief")
    if len(b) != n_states:
        raise InferenceError(f"belief must have length {n_states}")
    q = [sum(model.B[action][sp][s] * b[s] for s in range(n_states)) for sp in range(n_states)]
    return _normalize(q, "predicted next-state belief")


def expected_free_energy_components(model: Model, belief: Sequence[float]) -> list[dict[str, Any]]:
    """Exact horizon-1 expected free energy terms for each of the three actions.

    For action ``u`` with current belief ``b``:
      q_u(s') = Σ_s B[u, s', s] b(s)
      r_u(o)  = Σ_{s'} A[o, s'] q_u(s')
      U(u)    = Σ_o r_u(o) C[o]                       (expected utility, nats)
      I(u)    = Σ_o r_u(o) D_KL(q_u(s'|o) || q_u(s'))  (expected state info gain)
      G(u)    = -(U(u) + I(u) + log E[u])              (expected free energy)

    ``q_u(s'|o) = A[o, s'] q_u(s') / r_u(o)``. Entries with zero probability
    contribute zero to entropy/KL sums. If ``E[u] == 0`` the action is masked:
    ``habit_log``, ``score``, and ``expected_free_energy`` are ``None``.
    """
    b = _normalize(belief, "belief")
    n_states = model.n_states
    n_obs = model.n_obs
    n_actions = model.n_actions
    if len(b) != n_states:
        raise InferenceError(f"belief must have length {n_states}")
    components: list[dict[str, Any]] = []
    for u in range(n_actions):
        q_next = [sum(model.B[u][sp][s] * b[s] for s in range(n_states)) for sp in range(n_states)]
        r_obs = [sum(model.A[o][sp] * q_next[sp] for sp in range(n_states)) for o in range(n_obs)]
        expected_utility = sum(r_obs[o] * model.C[o] for o in range(n_obs))

        info_gain = 0.0
        for o in range(n_obs):
            p_o = r_obs[o]
            if p_o <= 0.0:
                continue
            posterior_next = [model.A[o][sp] * q_next[sp] / p_o for sp in range(n_states)]
            kl = 0.0
            for sp in range(n_states):
                p_post = posterior_next[sp]
                p_pred = q_next[sp]
                if p_post > 0.0 and p_pred > 0.0:
                    kl += p_post * math.log(p_post / p_pred)
            info_gain += p_o * kl
        info_gain = max(0.0, info_gain)

        habit = model.E[u]
        if habit > 0.0:
            habit_log: float | None = math.log(habit)
            score: float | None = expected_utility + info_gain + habit_log
            efe: float | None = -score
        else:
            habit_log = None
            score = None
            efe = None
        components.append(
            {
                "action": u,
                "predicted_next_state": q_next,
                "predicted_observation": r_obs,
                "expected_utility": expected_utility,
                "state_info_gain": info_gain,
                "habit_log": habit_log,
                "score": score,
                "expected_free_energy": efe,
            }
        )
    return components


def policy_from_belief(model: Model, belief: Sequence[float]) -> list[float]:
    """Policy posterior ``π(u) ∝ exp(U(u) + I(u) + log E[u])`` over the available actions."""
    components = expected_free_energy_components(model, belief)
    scores = [comp["score"] if comp["score"] is not None else float("-inf") for comp in components]
    finite = [s for s in scores if math.isfinite(s)]
    if not finite:
        raise InferenceError("all actions have zero habit probability; policy is undefined")
    max_score = max(finite)
    weights = [math.exp(s - max_score) if math.isfinite(s) else 0.0 for s in scores]
    total = sum(weights)
    return [w / total for w in weights]


def sample_categorical(probabilities: Sequence[float], rng: random.Random) -> int:
    """Sample an index from a categorical distribution using cumulative inversion."""
    probs = [float(p) for p in probabilities]
    if not probs:
        raise InferenceError("cannot sample from an empty categorical distribution")
    for i, p in enumerate(probs):
        if not math.isfinite(p) or p < 0.0:
            raise InferenceError(f"probability[{i}]={p!r} must be finite and nonnegative")
    total = sum(probs)
    if total <= 0.0:
        raise InferenceError("categorical distribution has zero total probability")
    normalized = [p / total for p in probs]
    draw = rng.random()
    cumulative = 0.0
    last_positive = 0
    for i, p in enumerate(normalized):
        if p > 0.0:
            last_positive = i
        cumulative += p
        if draw < cumulative:
            return i
    return last_positive


@dataclass(frozen=True)
class AgentStep:
    observation: int
    belief: list[float]
    policy: list[float]
    action: int


class ActiveInferenceAgent:
    """Exact horizon-1 Active Inference agent with prior propagation through B.

    The agent holds a belief prior ``prior`` (initialized to ``D``) and an
    optional latent generative state for root nodes. Call :meth:`step` with an
    observation: it updates the belief, computes the policy, samples an action
    with ``action_rng``, and sets the next-step belief prior via B. Root nodes
    additionally sample observations with :meth:`sample_observation` and
    advance their latent state with :meth:`advance_state` using ``env_rng``.
    """

    def __init__(
        self,
        model: Model,
        *,
        action_rng: random.Random,
        env_rng: random.Random | None = None,
    ) -> None:
        self.model = model
        self.action_rng = action_rng
        self.env_rng = env_rng
        self.prior: list[float] = [float(x) for x in model.D]
        self.state: int | None = None
        self.steps_taken = 0

    def reset(self) -> None:
        self.prior = [float(x) for x in self.model.D]
        self.state = None
        self.steps_taken = 0

    def _require_env(self) -> random.Random:
        if self.env_rng is None:
            raise InferenceError("environment RNG is required for generative sampling")
        return self.env_rng

    def ensure_initial_state(self) -> int:
        if self.state is None:
            self.state = sample_categorical(self.model.D, self._require_env())
        return self.state

    def sample_observation(self) -> int:
        """Sample ``o ~ A[:, s]`` from the current latent state (initializing s ~ D)."""
        state = self.ensure_initial_state()
        obs_dist = [self.model.A[o][state] for o in range(self.model.n_obs)]
        return sample_categorical(obs_dist, self._require_env())

    def advance_state(self, action: int) -> int:
        """Sample the next latent state ``s' ~ B[action, :, s]``."""
        if self.state is None:
            raise InferenceError("cannot advance state before initializing state")
        if not _is_int(action) or not 0 <= action < self.model.n_actions:
            raise InferenceError(f"action must be an integer in 0..{self.model.n_actions - 1}, got {action!r}")
        col = [self.model.B[action][sp][self.state] for sp in range(len(self.model.D))]
        self.state = sample_categorical(col, self._require_env())
        return self.state

    def step(self, observation: int) -> AgentStep:
        """Update beliefs on one observation, select an action, propagate prior via B."""
        belief = update_belief(self.model, self.prior, observation)
        policy = policy_from_belief(self.model, belief)
        action = sample_categorical(policy, self.action_rng)
        self.prior = predict_next_belief(self.model, belief, action)
        self.steps_taken += 1
        return AgentStep(observation=observation, belief=belief, policy=policy, action=action)


# ---------------------------------------------------------------------------
# Chain execution
# ---------------------------------------------------------------------------


def _stream_rng(seed: int, code: str, stream: str) -> random.Random:
    """Stable per-model, per-seed RNG stream (independent of Python hash randomization)."""
    payload = f"gnn-a16z-2027|v1|{seed}|{code}|{stream}".encode()
    digest = hashlib.sha256(payload).digest()
    return random.Random(int.from_bytes(digest[:8], "big"))


def _validate_chain_topology(chain: Chain) -> dict[str, Edge | None]:
    steps = list(chain.steps)
    if not steps:
        raise ChainValidationError(f"chain {chain.id}: no steps")
    if len(set(steps)) != len(steps):
        raise ChainValidationError(f"chain {chain.id}: duplicate model codes in steps")
    index = {code: i for i, code in enumerate(steps)}
    incoming: dict[str, Edge | None] = {code: None for code in steps}
    for edge in chain.edges:
        if edge.from_code not in index or edge.to_code not in index:
            raise ChainValidationError(
                f"chain {chain.id}: edge {edge.from_code}->{edge.to_code} references a missing step"
            )
        if edge.from_code != edge.to_code and index[edge.from_code] > index[edge.to_code]:
            raise ChainValidationError(
                f"chain {chain.id}: edge {edge.from_code}->{edge.to_code} runs backwards in steps order"
            )
        if incoming[edge.to_code] is not None:
            raise ChainValidationError(f"chain {chain.id}: node {edge.to_code} has multiple incoming edges")
        incoming[edge.to_code] = edge
    return incoming


def _project_observation(
    mapping: Sequence[int],
    upstream_action: int,
    upstream_actions: int,
    downstream_obs: int,
) -> int:
    """Project a legacy 3-slot edge mapping onto arbitrary factored dimensions.

    The authored chain mappings use three ordered slots (0, 1, 2) for upstream
    actions and downstream observation bands. For factored models with 2-4
    actions and multi-modality joint observations, the action is projected onto
    the mapping slot by even interpolation and the slot value is projected onto
    the downstream joint observation range by quantile rounding. This keeps the
    paired coupling deterministic and order-preserving; it is a mechanism
    demonstration, not a semantic claim that the legacy slot labels still match
    the models' custom factor and modality levels.
    """
    if not mapping:
        raise ChainValidationError("edge mapping must be non-empty")
    slots = len(mapping)
    actions = max(1, int(upstream_actions))
    if actions <= 1:
        slot_index = 0
    else:
        slot_index = (int(upstream_action) * (slots - 1) + (actions - 1) // 2) // (actions - 1)
    slot_index = min(max(slot_index, 0), slots - 1)
    base = max(0, int(mapping[slot_index]))
    obs_count = max(1, int(downstream_obs))
    if obs_count <= 1:
        return 0
    # Map the legacy 0/1/2 slot scale onto 0..obs_count-1 with rounding.
    if base <= 2:
        obs = (base * (obs_count - 1) + 1) // 2
    else:
        obs = base % obs_count
    return min(obs_count - 1, max(0, obs))


def _run_coupled(
    chain: Chain,
    models: Mapping[str, Model],
    steps: int,
    seed: int,
    incoming: Mapping[str, Edge | None],
) -> dict[str, list[int]]:
    agents: dict[str, ActiveInferenceAgent] = {}
    actions: dict[str, list[int]] = {code: [] for code in chain.steps}
    for code in chain.steps:
        edge = incoming[code]
        action_rng = _stream_rng(seed, code, "action")
        if edge is None or edge.from_code == code:
            env_rng = _stream_rng(seed, code, "env")
            agents[code] = ActiveInferenceAgent(models[code], action_rng=action_rng, env_rng=env_rng)
        else:
            agents[code] = ActiveInferenceAgent(models[code], action_rng=action_rng)

    for t in range(steps):
        for code in chain.steps:
            edge = incoming[code]
            agent = agents[code]
            if edge is None:
                observation = agent.sample_observation()
                step = agent.step(observation)
                agent.advance_state(step.action)
            elif edge.from_code == code:
                # Lagged self-feedback: bootstrap generatively at t=0, then read
                # the previous step's own action mapped to an observation.
                if t == 0:
                    observation = agent.sample_observation()
                    step = agent.step(observation)
                    agent.advance_state(step.action)
                else:
                    observation = _project_observation(
                        edge.mapping,
                        actions[code][-1],
                        models[code].n_actions,
                        models[code].n_obs,
                    )
                    step = agent.step(observation)
            else:
                parent_action = actions[edge.from_code][-1]
                observation = _project_observation(
                    edge.mapping,
                    parent_action,
                    models[edge.from_code].n_actions,
                    models[code].n_obs,
                )
                step = agent.step(observation)
            actions[code].append(step.action)
    return actions


def _run_baseline(chain: Chain, models: Mapping[str, Model], steps: int, seed: int) -> dict[str, list[int]]:
    """Every node runs standalone and generatively with the same per-node seed streams."""
    out: dict[str, list[int]] = {}
    for code in chain.steps:
        env_rng = _stream_rng(seed, code, "env")
        action_rng = _stream_rng(seed, code, "action")
        agent = ActiveInferenceAgent(models[code], action_rng=action_rng, env_rng=env_rng)
        seq: list[int] = []
        for _ in range(steps):
            observation = agent.sample_observation()
            step = agent.step(observation)
            agent.advance_state(step.action)
            seq.append(step.action)
        out[code] = seq
    return out


def run_chain(
    chain: Chain,
    models: Mapping[str, Model],
    *,
    steps: int = DEFAULT_STEPS,
    seeds: Sequence[int] | None = None,
) -> dict[str, Any]:
    """Run one chain coupled and uncoupled; return the per-chain result object."""
    if not _is_int(steps) or steps < 1:
        raise ChainValidationError(f"steps must be a positive integer, got {steps!r}")
    seed_list = list(chain.seeds if seeds is None else seeds)
    if not seed_list or any(not _is_int(s) for s in seed_list):
        raise ChainValidationError("seeds must be a non-empty list of integers")
    missing = [code for code in chain.steps if code not in models]
    if missing:
        raise ModelNotFoundError(f"chain {chain.id}: models not loaded for {missing}")
    incoming = _validate_chain_topology(chain)
    for edge in chain.edges:
        if not edge.mapping or any((not _is_int(value)) or value < 0 for value in edge.mapping):
            raise ChainValidationError(
                f"chain {chain.id} edge {edge.from_code}->{edge.to_code}: mapping must be a "
                "non-empty list of nonnegative integer observation slots"
            )

    coupled_by_seed: dict[int, dict[str, list[int]]] = {}
    baseline_by_seed: dict[int, dict[str, list[int]]] = {}
    for seed in seed_list:
        coupled_by_seed[seed] = _run_coupled(chain, models, steps, seed, incoming)
        baseline_by_seed[seed] = _run_baseline(chain, models, steps, seed)

    per_edge_effects: dict[str, dict[str, Any]] = {}
    for edge in chain.edges:
        key = f"{edge.from_code}->{edge.to_code}"
        target_actions = models[edge.to_code].n_actions
        coupled_counts = [0] * target_actions
        baseline_counts = [0] * target_actions
        mismatches = 0
        n_observations = 0
        for seed in seed_list:
            coupled_seq = coupled_by_seed[seed][edge.to_code]
            baseline_seq = baseline_by_seed[seed][edge.to_code]
            for coupled_action, baseline_action in zip(coupled_seq, baseline_seq, strict=False):
                coupled_counts[coupled_action] += 1
                baseline_counts[baseline_action] += 1
                n_observations += 1
                if coupled_action != baseline_action:
                    mismatches += 1
        per_edge_effects[key] = {
            "response_rate": (mismatches / n_observations) if n_observations else 0.0,
            "coupled_action_counts": coupled_counts,
            "baseline_action_counts": baseline_counts,
            "n_observations": n_observations,
        }

    rates = [effect["response_rate"] for effect in per_edge_effects.values()]
    mean_response_rate = (sum(rates) / len(rates)) if rates else 0.0

    traces: dict[str, dict[str, dict[str, str]]] = {}
    for code in chain.steps:
        traces[code] = {}
        for seed in seed_list:
            traces[code][str(seed)] = {
                "coupled": "".join(str(a) for a in coupled_by_seed[seed][code]),
                "baseline": "".join(str(a) for a in baseline_by_seed[seed][code]),
            }

    return {
        "id": chain.id,
        "title": chain.title,
        "kind": chain.kind,
        "rationale": chain.rationale,
        "sequence": list(chain.steps),
        "edges": [
            {
                "from": edge.from_code,
                "to": edge.to_code,
                "semantic_type": edge.semantic_type,
                "mapping": list(edge.mapping),
                "rationale": edge.rationale,
            }
            for edge in chain.edges
        ],
        "steps": steps,
        "seeds": seed_list,
        "per_edge_effects": per_edge_effects,
        "mean_response_rate": mean_response_rate,
        "traces": traces,
    }


def _method_description(
    *,
    steps: int,
    seeds_override: Sequence[int] | None,
    allow_partial: bool,
    skipped_chains: list[str],
) -> dict[str, Any]:
    return {
        "name": "exact_horizon1_active_inference",
        "description": (
            "Pure-Python exact horizon-1 Active Inference over each model's joint factored GNN "
            "matrices. The 46 models are illustrative formalizations, not empirical forecasts."
        ),
        "matrix_conventions": {
            "A": "A[o,s] = P(o|s); rows are observations, columns are hidden states; each column sums to 1.",
            "B": (
                "B[u,s_next,s_prev] = P(s_next|s_prev,u); b_tensor_order="
                "action_next_state_previous_state; within each action slice u, rows are next "
                "states and columns are previous states; each column sums to 1."
            ),
            "C": "C[o]: real log-preference over observations in nats; only differences matter.",
            "D": "D[s]: prior probability over initial hidden states; sums to 1.",
            "E": "E[u]: habit prior probability over actions; sums to 1.",
        },
        "belief_update": (
            "b(s) ∝ p(s) * A[o,s], normalized. p = D at t=0; after choosing action u_t, "
            "p_{t+1}(s') = Σ_s B[u_t,s',s] b_t(s). If Σ_s p(s) A[o,s] = 0, fall back to "
            "b(s) ∝ A[o,s]."
        ),
        "state_prediction": "q_u(s') = Σ_s B[u,s',s] b(s).",
        "observation_prediction": "r_u(o) = Σ_{s'} A[o,s'] q_u(s').",
        "expected_utility": "U(u) = Σ_o r_u(o) * C[o].",
        "state_information_gain": (
            "I(u) = Σ_o r_u(o) * D_KL(q_u(s'|o) || q_u(s')), where "
            "q_u(s'|o) = A[o,s'] q_u(s') / r_u(o); the expected Bayesian surprise "
            "(state information gain) of the next state given the predicted observation."
        ),
        "habit_term": "log E[u].",
        "policy": (
            "π(u) ∝ exp(U(u) + I(u) + log E[u]); equivalently G(u) = -(U(u) + I(u) + log E[u]) "
            "and π(u) ∝ exp(-G(u)). Natural logs (nats). Actions with E[u] = 0 get policy "
            "weight 0."
        ),
        "action_selection": (
            "Sample u_t ~ Categorical(π) by cumulative inversion with random.Random.random()."
        ),
        "rng_seeding": (
            "Each model and seed uses independent 'env' and 'action' streams: "
            "random.Random(int.from_bytes(sha256('gnn-a16z-2027|v1|{seed}|{code}|{stream}')"
            ".digest()[:8], 'big')). Coupled and uncoupled runs use the same per-step action "
            "stream for a node, so an action difference reflects a policy difference rather "
            "than a different uniform draw."
        ),
        "root_node": (
            "Generative: sample initial state s_0 ~ D once; each step sample o_t ~ A[:,s_t], "
            "update belief and choose u_t, then sample s_{t+1} ~ B[u_t,:,s_t]."
        ),
        "coupled_node": (
            "With one incoming edge (u,v): observation o_t = mapping[u_t] from the upstream "
            "model's action at the same step, using the legacy three-slot mapping projected "
            "onto factored action counts and joint observation ranges; update belief on o_t, "
            "choose v's action, and propagate v's belief prior through B under that action. "
            "No own-state observation is sampled for a coupled child."
        ),
        "uncoupled_baseline": (
            "Every node runs standalone and generatively for the same seed and steps with its "
            "own env/action streams, ignoring all incoming edges."
        ),
        "self_edge": (
            "A self-edge u->u is lagged feedback: at t=0 the node bootstraps generatively "
            "(D, A observation, action, B state advance); at t>=1 its observation is "
            "mapping[its own previous action]."
        ),
        "response_rate": (
            "Fraction of downstream seed-steps where the coupled chosen action differs from "
            "the uncoupled-baseline chosen action for the edge's downstream model; "
            "n_observations = len(seeds) * steps per edge. Comparable action streams make "
            "this a policy-response measure, not an independent-samples effect size."
        ),
        "traces": (
            "Per chain, traces[code][seed] stores compact action strings ('0'..'2' per step) "
            "for the coupled and uncoupled runs."
        ),
        "steps": steps,
        "seeds_override": list(seeds_override) if seeds_override is not None else None,
        "allow_partial": allow_partial,
        "skipped_chains": skipped_chains,
    }


def _resolve_optional_path(value: Path | str | None, default: Path) -> Path:
    return Path(value) if value is not None else default


def run_interop(
    chains_path: Path | str | None = None,
    models_dir: Path | str | None = None,
    *,
    steps: int = DEFAULT_STEPS,
    seeds: Sequence[int] | None = None,
    allow_partial: bool = False,
    out: Path | str | None = None,
    log: Callable[[str], None] | None = None,
) -> dict[str, Any]:
    """Run interoperability chains and return (optionally write) the result JSON.

    Full mode (``allow_partial=False``) requires all 46 model codes to be covered
    by the configured chains and every referenced model file to exist and parse.
    Partial mode skips chains with missing model files (present-but-invalid files
    still fail loudly), reports uncovered codes in ``coverage``, and still
    requires at least one runnable chain. Results are written only after a fully
    successful run.
    """
    if not _is_int(steps) or steps < 1:
        raise ChainValidationError(f"steps must be a positive integer, got {steps!r}")
    if seeds is not None:
        seeds_override = list(seeds)
        if not seeds_override or any(not _is_int(s) for s in seeds_override):
            raise ChainValidationError("seeds must be a non-empty list of integers")
    else:
        seeds_override = None

    config_path = _resolve_optional_path(chains_path, DEFAULT_CHAINS_PATH)
    models_root = _resolve_optional_path(models_dir, DEFAULT_MODELS_DIR)
    expected = expected_model_codes()
    all_chains = load_chains(config_path, expected_codes=expected)

    if not allow_partial:
        coverage = coverage_report(all_chains, expected_codes=expected)
        if not coverage["chains_covering_all"]:
            raise CoverageError(
                "chain configuration does not cover all 46 model codes; uncovered: "
                + ", ".join(coverage["uncovered"])
            )

    model_cache: dict[str, Model | None] = {}

    def get_model(code: str) -> Model | None:
        if code not in model_cache:
            try:
                model_cache[code] = load_model(code, models_root)
            except ModelNotFoundError:
                model_cache[code] = None
        return model_cache[code]

    selected: list[tuple[Chain, dict[str, Model]]] = []
    skipped_chains: list[str] = []
    for chain in all_chains:
        chain_models: dict[str, Model] = {}
        missing: list[str] = []
        for code in chain.steps:
            model = get_model(code)
            if model is None:
                missing.append(code)
            else:
                chain_models[code] = model
        if missing:
            if not allow_partial:
                raise ModelNotFoundError(
                    f"chain {chain.id}: missing model file(s) for {', '.join(missing)} under {models_root}"
                )
            skipped_chains.append(chain.id)
            if log is not None:
                log(f"skip {chain.id}: missing model(s) {', '.join(missing)}")
            continue
        selected.append((chain, chain_models))

    if not selected:
        raise InteropError(
            "no runnable chains: every configured chain references at least one missing "
            f"model file under {models_root} (skipped: {', '.join(skipped_chains)})"
        )

    chain_results: list[dict[str, Any]] = []
    for chain, chain_models in selected:
        chain_results.append(run_chain(chain, chain_models, steps=steps, seeds=seeds_override))

    selected_chains = [chain for chain, _ in selected]
    coverage = coverage_report(selected_chains, expected_codes=expected)
    edge_rates = [
        effect["response_rate"] for result in chain_results for effect in result["per_edge_effects"].values()
    ]
    summary = {
        "n_chains": len(chain_results),
        "section_loops": sum(1 for r in chain_results if r["kind"] == "section_loop"),
        "spanning_loops": sum(1 for r in chain_results if r["kind"] == "spanning_loop"),
        "mean_response_rate": (sum(edge_rates) / len(edge_rates)) if edge_rates else 0.0,
        "min_edge_response_rate": min(edge_rates) if edge_rates else 0.0,
        "max_edge_response_rate": max(edge_rates) if edge_rates else 0.0,
    }
    result = {
        "schema_version": SCHEMA_VERSION,
        "method": _method_description(
            steps=steps,
            seeds_override=seeds_override,
            allow_partial=allow_partial,
            skipped_chains=skipped_chains,
        ),
        "chains": chain_results,
        "coverage": coverage,
        "summary": summary,
    }
    if out is not None:
        write_json(result, Path(out))
    return result


def parse_seeds_option(value: str | None) -> list[int] | None:
    """Parse a CLI ``--seeds`` value.

    ``None`` keeps each chain's configured seeds. Explicit seeds are given as a
    comma- or whitespace-separated list of integers (e.g. ``0,1,2`` or
    ``"0 1 2"``); a single integer is a one-seed override (``--seeds 0`` runs
    seed 0 only). Use the chain configuration for the default seeds 0-7.
    """
    if value is None:
        return None
    text = value.strip()
    if not text:
        raise ValueError("--seeds must not be empty")
    parts = [part for chunk in text.split(",") for part in chunk.split()]
    if not parts:
        raise ValueError("--seeds must not be empty")
    try:
        return [int(part) for part in parts]
    except ValueError as exc:
        raise ValueError(f"--seeds must be integers, got {value!r}") from exc


__all__ = [
    "ActiveInferenceAgent",
    "AgentStep",
    "CHAIN_KINDS",
    "Chain",
    "ChainValidationError",
    "CoverageError",
    "DEFAULT_CHAINS_PATH",
    "DEFAULT_MODELS_DIR",
    "DEFAULT_OUT_PATH",
    "DEFAULT_SEEDS",
    "DEFAULT_STEPS",
    "Edge",
    "InferenceError",
    "InteropError",
    "Model",
    "ModelNotFoundError",
    "ModelParseError",
    "SEMANTIC_TYPES",
    "SCHEMA_VERSION",
    "coverage_report",
    "expected_free_energy_components",
    "expected_model_codes",
    "load_chains",
    "load_model",
    "make_model",
    "parse_chains",
    "parse_gnn_sections",
    "parse_model_file",
    "parse_model_parameters",
    "parse_model_text",
    "parse_parameter_assignments",
    "parse_seeds_option",
    "policy_from_belief",
    "predict_next_belief",
    "resolve_model_path",
    "run_chain",
    "run_interop",
    "sample_categorical",
    "update_belief",
    "validate_matrices",
]
