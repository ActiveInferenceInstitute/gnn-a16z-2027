#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Inverse-Question World Model\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Inverse-Question World Model\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.78, 0.22, 0.14], [0.14, 0.66, 0.16], [0.08, 0.12, 0.7]]
    B_data = [[[0.8, 0.3, 0.7000000000000001], [0.22, 0.24, 0.12], [0.1, 0.18, 0.12]], [[0.14, 0.36, 0.22000000000000003], [0.64, 0.4, 0.17], [0.14, 0.38, 0.22]], [[0.06, 0.34, 0.08000000000000002], [0.14, 0.36, 0.71], [0.76, 0.44, 0.66]]]
    C_data = [-2.2, 0.4, 2.4]
    D_data = [0.62, 0.24, 0.14]
    E_data = [0.42, 0.34, 0.24]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Inverse-Question World Model', 'model_name': 'Inverse-Question World Model', 'description': 'A compact categorical Active Inference model of the world-model intuition thesis in "AI will start to see straight to the answer". The decision maker is a scientific research lead choosing among running a conventional forward simulation (u0), asking the AI world model an inverse question such as "What would make this happen?" (u1), or running a fast physical check on the proposed answer (u2). Hidden state s[0..2] tracks how far an answer has been grounded: an unverified guess (s0), a checkable candidate (s1), or a verified insight (s2), while noisy observations o[0..2] read out an ungrounded answer (o0), a testable lead (o1), or a verified answer (o2). The preference vector C=(-2.2, 0.4, 2.4) ranks verified answers above testable leads above ungrounded answers, and D=(0.62, 0.24, 0.14) starts mostly on unverified guesses because the world model\'s intuition must still be grounded. Because grounding status is only read through noisy outputs, the agent must infer s from observations and weigh inverse questioning\'s broad, information-rich candidate generation against fast checking\'s pragmatically decisive conversion and forward simulation\'s preservation of verified insight. The design is meant to ask inverse questions when the belief is ungrounded, run fast physical checks once a candidate is testable, and preserve verified insight with forward simulation; the seed-0 rollout exercises all three tools (u0=6, u1=4, u2=2). This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of AI world-model capability.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=unverified guess, s[1]=checkable candidate, s[2]=verified insight', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=unverified guess, s'[1]=checkable candidate, s'[2]=verified insight", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=ungrounded answer, o[1]=testable lead, o[2]=verified answer', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=run forward simulation, u[1]=ask inverse question, u[2]=run fast physical check', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.78, 0.22, 0.14], [0.14, 0.66, 0.16], [0.08, 0.12, 0.7]], 'B': [[[0.8, 0.3, 0.7000000000000001], [0.22, 0.24, 0.12], [0.1, 0.18, 0.12]], [[0.14, 0.36, 0.22000000000000003], [0.64, 0.4, 0.17], [0.14, 0.38, 0.22]], [[0.06, 0.34, 0.08000000000000002], [0.14, 0.36, 0.71], [0.76, 0.44, 0.66]]], 'C': [-2.2, 0.4, 2.4], 'D': [0.62, 0.24, 0.14], 'E': [0.42, 0.34, 0.24]}, 'structured_pomdp': {'matrices': {'A': [[0.78, 0.22, 0.14], [0.14, 0.66, 0.16], [0.08, 0.12, 0.7]], 'B': [[[0.8, 0.22, 0.1], [0.14, 0.64, 0.14], [0.06, 0.14, 0.76]], [[0.3, 0.24, 0.18], [0.36, 0.4, 0.38], [0.34, 0.36, 0.44]], [[0.7, 0.12, 0.12], [0.22, 0.17, 0.22], [0.08, 0.71, 0.66]]], 'C': [-2.2, 0.4, 2.4], 'D': [0.62, 0.24, 0.14], 'E': [0.42, 0.34, 0.24]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=unverified guess, s[1]=checkable candidate, s[2]=verified insight', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=unverified guess, s'[1]=checkable candidate, s'[2]=verified insight", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=ungrounded answer, o[1]=testable lead, o[2]=verified answer', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=run forward simulation, u[1]=ask inverse question, u[2]=run fast physical check', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=unverified guess, s[1]=checkable candidate, s[2]=verified insight'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=unverified guess, s'[1]=checkable candidate, s'[2]=verified insight"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=ungrounded answer, o[1]=testable lead, o[2]=verified answer'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=run forward simulation, u[1]=ask inverse question, u[2]=run fast physical check'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).\n# Prediction under action u: q(s') = B[u] q(s), and predicted observation\n# q(o | u) = sum_{s'} A[o, s'] q(s').\n# Bayesian belief update after observing o_t:\n#   q_t(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q_{t-1}(s_{t-1}),\n#   equivalently q_t(s_t) ∝ A[o_t, s_t] * q_pred(s_t); q_0 is initialized from D.\n# Pragmatic value (explicit C substitution):\n#   EU(u) = sum_o q(o | u) C[o] = -2.2 q(o0 | u) + 0.4 q(o1 | u) + 2.4 q(o2 | u).\n# Epistemic value (expected state information gain):\n#   IG(u) = I(S'; O) = sum_{s', o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 convention):\n#   neg-EFE(u) = EU(u) + IG(u).\n# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0 and\n#   E = (0.42, 0.34, 0.24); action u_t ~ q(pi).\n# Worked one-step check at the prior D = (0.62, 0.24, 0.14):\n#   u0: EU = -0.554, IG = 0.271, neg-EFE = -0.283, q(pi = u0) = 0.000\n#   u1: EU = +0.146, IG = 0.303, neg-EFE = +0.449, q(pi = u1) = 0.999\n#   u2: EU = -0.241, IG = 0.305, neg-EFE = +0.064, q(pi = u2) = 0.001\n# Pure-state policy: s0 -> u1 (p = 1.000); s1 -> u2 (p = 1.000); s2 -> u0 (p = 0.924).\n# Epistemic reading: u1 has the highest mean IG over the 21x21 simplex grid\n# (0.298 vs 0.274 for u0 and 0.278 for u2), is IG-maximal at every pure state, and\n# wins IG on 126/231 grid beliefs; at the prior D, u2 is essentially tied on IG\n# (0.305 vs 0.303), so u1's first-step choice is driven mainly by its pragmatic edge.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Inverse-Question World Model'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Inverse-Question World Model')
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
