"""Stage originals or verified joint model sources without section metadata for GNN surveys."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from .evidence import resolve_codes
from .paths import model_path


def stage(destination: Path, codes: list[str] | None = None, *, joint: bool = False) -> Path:
    """Use stable code names instead of forty-six identical model.gnn.md stems."""
    sources = []
    rows = []
    for code in resolve_codes(codes):
        path = model_path(code)
        if path.parent.is_symlink() or path.is_symlink() or not path.is_file():
            raise ValueError(f"Missing or linked model source for {code}")
        content = path.read_bytes()
        digest = hashlib.sha256(content).hexdigest()
        if joint:
            content = joint_source(content, code)
        suffix = "_joint" if joint else ""
        name = f"{path.parent.name}{suffix}.md"
        sources.append((name, content))
        rows.append(
            {
                "code": code,
                "source": f"ideas/{path.parent.name}/{path.name}",
                "staged": name,
                "sha256": digest,
                "representation": "joint" if joint else "original",
                "staged_sha256": hashlib.sha256(content).hexdigest(),
            }
        )
    destination.mkdir(parents=True, exist_ok=False)
    models = destination / "models"
    models.mkdir()
    for name, content in sources:
        (models / name).write_bytes(content)
    (destination / "sources.json").write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
    return models


def _literal(value: tuple) -> str:
    return "(" + ",".join(_literal(x) if isinstance(x, tuple) else repr(x) for x in value) + ")"


def joint_source(source: bytes, code: str) -> bytes:
    """Derive a stationary joint view of this corpus using its independent parser."""
    from .interop import TENSOR_ORDER, parse_gnn_sections, parse_model_parameters, parse_model_text

    text = source.decode("utf-8")
    model = parse_model_text(text, code=code)
    if not model.factorized:
        raise ValueError("Joint export expects the factored corpus")
    parameters = parse_model_parameters(parse_gnn_sections(text)["ModelParameters"])
    t = int(parameters["num_timesteps"])
    s, o, u = model.n_states, model.n_obs, model.n_actions
    body = f"""## GNNSection
ActInfPOMDP

## GNNVersionAndFlags
GNN v1

## ModelName
{model.name} Joint

## ModelAnnotation
Derived joint representation of {code}. Illustrative priors. Factor labels and
modality axes are collapsed in corpus order. No empirical forecast.

## StateSpaceBlock
s[{s},1,type=float]
s_prime[{s},1,type=float]
o[{o},1,type=int]
u[{u},1,type=int]
A[{o},{s},type=float]
B[{u},{s},{s},type=float]
C[{o},type=float]
D[{s},type=float]
E[{u},type=float]
G[{u},type=float]

## Connections
D>s
s-A
A-o
s>B
u>B
B>s_prime
C>G
G>u
E>u

## InitialParameterization
A={{{_literal(model.A)[1:-1]}}}
B={{{_literal(model.B)[1:-1]}}}
C={{{_literal(model.C)}}}
D={{{_literal(model.D)}}}
E={{{_literal(model.E)}}}

## Equations
# q(s_t) is proportional to A[o_t,s_t] times the predictive prior.
# At t=0 use D. Thereafter propagate through the previous action slice of B.

## Time
Dynamic
Discrete
Time=t
ModelTimeHorizon={t}

## ActInfOntologyAnnotation
A=LikelihoodMatrix
B=TransitionMatrix
C=LogPreferenceVector
D=PriorOverHiddenStates
E=Habit
G=ExpectedFreeEnergy
s=HiddenState
s_prime=NextHiddenState
o=Observation
u=Action
t=Time

## ModelParameters
num_hidden_states: {s}
num_obs: {o}
num_actions: {u}
num_timesteps: {t}
gamma: {parameters["gamma"]}
b_tensor_order: {TENSOR_ORDER}

## Footer
Derived joint view for {code}

## Signature
pending
"""
    replay = parse_model_text(body)
    for key in "ABCDE":
        if getattr(model, key) != getattr(replay, key):
            raise ValueError(f"{code}: joint export changed {key}")
    return body.encode()
