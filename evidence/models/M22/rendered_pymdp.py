#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Continuous-Efficacy Defense Stack\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Continuous-Efficacy Defense Stack\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.74, 0.15, 0.04], [0.21, 0.67, 0.18], [0.05, 0.18, 0.78]]
    B_data = [[[0.75, 0.12, 0.3], [0.35, 0.08, 0.05], [0.55, 0.05, 0.05]], [[0.18, 0.68, 0.55], [0.5, 0.52, 0.15], [0.3, 0.17, 0.25]], [[0.07, 0.2, 0.15], [0.15, 0.4, 0.8], [0.15, 0.78, 0.7]]]
    C_data = [-2.5, 0.0, 2.5]
    D_data = [0.6, 0.25, 0.15]
    E_data = [0.42, 0.32, 0.26]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Continuous-Efficacy Defense Stack', 'model_name': 'Continuous-Efficacy Defense Stack', 'description': 'A compact categorical Active Inference model of the cyber-stack rebuild thesis in "The cyber stack (finally) gets rebuilt for efficacy". The decision maker is a CISO or security engineering lead choosing among buying another tool (u0), deploying a defensive swarm to test the stack continuously (u1), or subtracting and narrowing by retiring products and connections (u2). Hidden state s[0..2] tracks the stack\'s posture: bloated and unproven (s0), continuously tested (s1), or lean and efficacy-proven (s2), while noisy observations o[0..2] read out unproven coverage or expanding exposure (o0), gaps exposed by testing (o1), or efficacy demonstrated with exposure contained (o2). The log-preference vector C ranks demonstrated efficacy with contained exposure above exposed gaps above unproven coverage, and the prior D starts mostly on the bloated unproven stack left by legacy procurement. Because whether products actually stop attacks is not directly observed until agents probe the stack, the agent must infer posture from continuous efficacy telemetry and decide when to test and when to subtract. The intended adaptive policy deploys defensive swarms when the stack looks bloated or unproven, subtracts and narrows once testing has exposed what fails or over-exposes the enterprise, and returns to continuous testing to keep a lean proven stack validated against agentic offense. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of the cyber stack in 2027.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=bloated unproven stack, s[1]=continuously tested stack, s[2]=lean efficacy-proven stack', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=bloated unproven, s'[1]=continuously tested, s'[2]=lean efficacy-proven", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=unproven coverage or expanding exposure, o[1]=gaps exposed by testing, o[2]=efficacy demonstrated and exposure contained', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=buy another tool, u[1]=deploy defensive swarm to test, u[2]=subtract and narrow', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.74, 0.15, 0.04], [0.21, 0.67, 0.18], [0.05, 0.18, 0.78]], 'B': [[[0.75, 0.12, 0.3], [0.35, 0.08, 0.05], [0.55, 0.05, 0.05]], [[0.18, 0.68, 0.55], [0.5, 0.52, 0.15], [0.3, 0.17, 0.25]], [[0.07, 0.2, 0.15], [0.15, 0.4, 0.8], [0.15, 0.78, 0.7]]], 'C': [-2.5, 0.0, 2.5], 'D': [0.6, 0.25, 0.15], 'E': [0.42, 0.32, 0.26]}, 'structured_pomdp': {'matrices': {'A': [[0.74, 0.15, 0.04], [0.21, 0.67, 0.18], [0.05, 0.18, 0.78]], 'B': [[[0.75, 0.35, 0.55], [0.18, 0.5, 0.3], [0.07, 0.15, 0.15]], [[0.12, 0.08, 0.05], [0.68, 0.52, 0.17], [0.2, 0.4, 0.78]], [[0.3, 0.05, 0.05], [0.55, 0.15, 0.25], [0.15, 0.8, 0.7]]], 'C': [-2.5, 0.0, 2.5], 'D': [0.6, 0.25, 0.15], 'E': [0.42, 0.32, 0.26]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=bloated unproven stack, s[1]=continuously tested stack, s[2]=lean efficacy-proven stack', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=bloated unproven, s'[1]=continuously tested, s'[2]=lean efficacy-proven", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=unproven coverage or expanding exposure, o[1]=gaps exposed by testing, o[2]=efficacy demonstrated and exposure contained', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=buy another tool, u[1]=deploy defensive swarm to test, u[2]=subtract and narrow', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=bloated unproven stack, s[1]=continuously tested stack, s[2]=lean efficacy-proven stack'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=bloated unproven, s'[1]=continuously tested, s'[2]=lean efficacy-proven"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=unproven coverage or expanding exposure, o[1]=gaps exposed by testing, o[2]=efficacy demonstrated and exposure contained'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=buy another tool, u[1]=deploy defensive swarm to test, u[2]=subtract and narrow'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).\n# Prediction under action u: q(s') = B[u] q(s), and predicted observation q(o | u) = A q(s').\n# Bayesian belief update after observing o_t:\n#   q(s_t) ∝ exp( log A[o_t, s_t] + log sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}) ),\n#   with q(s_0) initialized from D.\n# Pragmatic value (expected utility): EU(u) = sum_o q(o | u) C[o].\n# Epistemic value (expected state information gain): IG(u) = I(S'; O)\n#   = sum_{s', o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 convention):\n#   neg-EFE(u) = EU(u) + IG(u).\n# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0; action u_t ~ q(pi).\n# The pragmatic term rewards demonstrated efficacy with contained exposure (o2); the epistemic\n# term rewards probing actions that make stack efficacy measurable and resolve exposure uncertainty.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Continuous-Efficacy Defense Stack'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Continuous-Efficacy Defense Stack')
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
