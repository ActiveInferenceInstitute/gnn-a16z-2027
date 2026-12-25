#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Verifiable Cross-Enterprise Delegation\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Verifiable Cross-Enterprise Delegation\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
from __future__ import annotations

import importlib.util
import json
import logging
import os
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Script directory name 'pymdp' would shadow the installed library — drop it
# ---------------------------------------------------------------------------
if sys.path and sys.path[0] and sys.path[0].endswith("pymdp"):
    sys.path.pop(0)

# ---------------------------------------------------------------------------
# Prefer an explicit checkout, then installed GNN, then an ancestor checkout
# ---------------------------------------------------------------------------
_gnn_root = os.environ.get("GNN_PROJECT_ROOT")
if _gnn_root:
    _repo = Path(_gnn_root).resolve()
    sys.path.insert(0, str(_repo / "src"))
elif importlib.util.find_spec("gnn") is None:
    _cur = Path(__file__).resolve().parent
    _found = None
    for _ in range(24):
        if (_cur / "pyproject.toml").is_file() and (_cur / "src").is_dir():
            _found = _cur
            break
        if _cur.parent == _cur:
            break
        _cur = _cur.parent
    if _found is None:
        print(
            "ERROR: Cannot locate GNN repository root. Run via the pipeline "
            "execute step, or set GNN_PROJECT_ROOT to the checkout root.",
            file=sys.stderr,
        )
        sys.exit(1)
    sys.path.insert(0, str(_found / "src"))

# ---------------------------------------------------------------------------
# pymdp 1.0.0 presence check (hard requirement)
# ---------------------------------------------------------------------------
try:
    import pymdp  # noqa: F401
    from pymdp.agent import Agent  # noqa: F401
    if not hasattr(Agent, "update_empirical_prior"):
        raise ImportError("unsupported pymdp (<1.0.0) detected")
    print("PyMDP 1.0.0+ detected (JAX-first Agent).")
except ImportError as e:
    print(
        "ERROR: pymdp 1.0.0 required. Install with: "
        "uv pip install 'inferactively-pymdp>=1.0.5' (original error: "
        + str(e) + ")",
        file=sys.stderr,
    )
    sys.exit(1)

from gnn.execute.pymdp import execute_pymdp_simulation

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


def main() -> int:
    """Run a pymdp 1.0.0 simulation for the GNN model embedded in this file."""
    # Matrices embedded verbatim from the GNN spec.
    A_data = [[0.84, 0.12, 0.04], [0.12, 0.72, 0.12], [0.04, 0.16, 0.84]]
    B_data = [[[0.42, 0.72, 0.88], [0.3, 0.12, 0.12], [0.08, 0.05, 0.04]], [[0.52, 0.23, 0.1], [0.55, 0.7, 0.36], [0.4, 0.25, 0.08]], [[0.06, 0.05, 0.02], [0.15, 0.18, 0.52], [0.52, 0.7, 0.88]]]
    C_data = [-2.3, -0.2, 2.4]
    D_data = [0.66, 0.22, 0.12]
    E_data = [0.44, 0.3, 0.26]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Verifiable Cross-Enterprise Delegation', 'model_name': 'Verifiable Cross-Enterprise Delegation', 'description': 'A compact categorical Active Inference model of the verifiable-delegation thesis in "Unlocking multi-enterprise agents", in which the decision maker is the receiving enterprise\'s authorization gate, enforcing customer-granted policy, deciding how to handle an inbound cross-enterprise agent action request. Hidden state s[0] is invalid or revoked authority, s[1] is ambiguous or partial authority, and s[2] is verifiably authorized within limits; observations o[0] are verification failure, o[1] is a partial or ambiguous credential, and o[2] is valid delegation; actions u[0] deny or require manual approval, u[1] accept self-reported authority, and u[2] verify signed delegation and enforce limits. The preference vector C favors valid verifiable delegation o[2] > o[1] > o[0], and the prior D starts mostly with invalid or ambiguous authority because identity systems were built for one organization. Because the gate does not see authority directly—only noisy verification outcomes and partial credential evidence—it must infer whether authority is actually valid, ambiguous, or stale before acting. The redesigned transitions make action suitability belief-contingent: requiring proof or manual approval is favored when authority appears invalid, cryptographic verification is favored once a partial credential exists and maintains verified authority, while accepting self-reported authority leaves ambiguity unresolved and is never preferred. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0]=invalid/revoked, s[1]=ambiguous/partial, s[2]=verifiably authorized within limits', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0]=invalid/revoked, s'[1]=ambiguous/partial, s'[2]=verifiably authorized within limits", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=verification failure, o[1]=partial or ambiguous credential, o[2]=valid delegation', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=deny or require manual approval, u[1]=accept self-reported authority, u[2]=verify signed delegation and enforce limits', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.84, 0.12, 0.04], [0.12, 0.72, 0.12], [0.04, 0.16, 0.84]], 'B': [[[0.42, 0.72, 0.88], [0.3, 0.12, 0.12], [0.08, 0.05, 0.04]], [[0.52, 0.23, 0.1], [0.55, 0.7, 0.36], [0.4, 0.25, 0.08]], [[0.06, 0.05, 0.02], [0.15, 0.18, 0.52], [0.52, 0.7, 0.88]]], 'C': [-2.3, -0.2, 2.4], 'D': [0.66, 0.22, 0.12], 'E': [0.44, 0.3, 0.26]}, 'structured_pomdp': {'matrices': {'A': [[0.84, 0.12, 0.04], [0.12, 0.72, 0.12], [0.04, 0.16, 0.84]], 'B': [[[0.42, 0.3, 0.08], [0.52, 0.55, 0.4], [0.06, 0.15, 0.52]], [[0.72, 0.12, 0.05], [0.23, 0.7, 0.25], [0.05, 0.18, 0.7]], [[0.88, 0.12, 0.04], [0.1, 0.36, 0.08], [0.02, 0.52, 0.88]]], 'C': [-2.3, -0.2, 2.4], 'D': [0.66, 0.22, 0.12], 'E': [0.44, 0.3, 0.26]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0]=invalid/revoked, s[1]=ambiguous/partial, s[2]=verifiably authorized within limits', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0]=invalid/revoked, s'[1]=ambiguous/partial, s'[2]=verifiably authorized within limits", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=verification failure, o[1]=partial or ambiguous credential, o[2]=valid delegation', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=deny or require manual approval, u[1]=accept self-reported authority, u[2]=verify signed delegation and enforce limits', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0]=invalid/revoked, s[1]=ambiguous/partial, s[2]=verifiably authorized within limits'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0]=invalid/revoked, s'[1]=ambiguous/partial, s'[2]=verifiably authorized within limits"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=verification failure, o[1]=partial or ambiguous credential, o[2]=valid delegation'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=deny or require manual approval, u[1]=accept self-reported authority, u[2]=verify signed delegation and enforce limits'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s) with o[0]=verification failure, o[1]=partial or ambiguous credential,\n# o[2]=valid delegation, and s[0]=invalid or revoked authority, s[1]=ambiguous or partial authority,\n# s[2]=verifiably authorized within limits; B[u, s_next, s_prev] = P(s_next | s_prev, u) for\n# u[0]=deny or require manual approval, u[1]=accept self-reported authority,\n# u[2]=verify signed delegation and enforce limits.\n# Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').\n# Bayesian belief update after observation o_t:\n#   q(s_t) = sigma( log A[:, o_t] + log E_{q(s_{t-1})}[ B[u_{t-1}, :, s_{t-1}] ] ).\n# Expected utility (pragmatic value):\n#   EU(u) = sum_o q(o | u) C[o],\n#   which rewards actions whose predicted observations approach o[2]=valid delegation.\n# Expected state information gain (epistemic value):\n#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ),\n#   which rewards verification checks that distinguish valid from partial or stale authority.\n# One-step negative expected free energy (PyMDP 1.0 sign convention):\n#   neg-EFE(u) = EU(u) + IG(u),\n#   where EU(u) is pragmatic and IG(u) is epistemic.\n# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)), with gamma = 16.\n# Model-specific reading: while belief favors s[0], denying/manual escalation u[0] beats self-report\n# acceptance u[1] and keeps verification from being wasted; once s[1] is credible, verification u[2]\n# is strongly preferred; once s[2] is credible, u[2] maintains verifiable authorization while u[0] blocks it.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Verifiable Cross-Enterprise Delegation'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Verifiable Cross-Enterprise Delegation')
    logger.info("Output directory: %s", output_dir)

    try:
        success, results = execute_pymdp_simulation(
            gnn_spec=gnn_spec,
            output_dir=output_dir,
            correlation_id="render_generated_script",
        )
    except Exception as exc:  # noqa: BLE001
        import traceback
        logger.error("Unexpected error: %s", exc)
        traceback.print_exc()
        return 1

    if success:
        logger.info("Simulation completed successfully")
        logger.info("  framework:    %s", results.get("framework"))
        logger.info("  pymdp ver:    %s", results.get("pymdp_version"))
        logger.info("  backend:      %s", results.get("backend"))
        logger.info("  num_timesteps:%s", results.get("num_timesteps"))
        return 0

    logger.error("Simulation failed: %s", results.get("error", "Unknown error"))
    return 1


if __name__ == "__main__":
    sys.exit(main())
