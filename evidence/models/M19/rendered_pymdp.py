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
    A_data = [[0.44, 0.30000000000000004, 0.02], [0.34, 0.5800000000000001, 0.24], [0.22, 0.12000000000000001, 0.74]]
    B_data = [[[0.68, 0.24, 0.74], [0.14, 0.18, 0.04], [0.06, 0.24, 0.12]], [[0.24, 0.66, 0.2], [0.62, 0.54, 0.18], [0.14, 0.44, 0.32]], [[0.08, 0.1, 0.06], [0.24, 0.28, 0.78], [0.8, 0.32, 0.56]]]
    C_data = [-2.6, 0.3, 2.8]
    D_data = [0.6, 0.26, 0.14]
    E_data = [0.5, 0.3, 0.2]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Inverse-Question World Model', 'model_name': 'Inverse-Question World Model', 'description': 'This is a compact categorical Active Inference model of the world-model intuition thesis in "AI will start to see straight to the answer": the decision maker is a scientific research lead deciding how to turn an AI world model\'s intuition into a grounded discovery. Hidden states track grounding: s[0] an unverified guess, s[1] a checkable candidate with a concrete prediction, and s[2] a verified insight that survived physical-world checking. Observations are noisy model-and-check readouts: o[0] an ungrounded answer, o[1] a testable lead, and o[2] a verified answer, where fluent world-model outputs can masquerade as verified answers or testable leads from s[0] and verified insights continue to generate testable predictions. Actions differ in mechanism: u[0] conventional forward simulation is slow and assumption-locked, u[1] inverse questioning ("What would make this happen?") is a cheap, broad candidate generator that can confabulate and disturb verified insights, and u[2] a fast physical check in a self-driving-lab loop verifies checkable candidates but wastes effort on vague ungrounded guesses. C=(-2.6, 0.3, 2.8) ranks verified answers above testable leads above ungrounded answers, D=(0.60, 0.26, 0.14) starts mostly on unverified guesses, E=(0.50, 0.30, 0.20) reflects conventional-simulation habit, and the intended adaptive policy asks inverse questions while ungrounded, runs a fast physical check once a candidate is testable, and preserves verified insights with forward simulation; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of AI world-model capability.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=unverified guess, s[1]=checkable candidate, s[2]=verified insight', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=unverified guess, s'[1]=checkable candidate, s'[2]=verified insight", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=ungrounded answer, o[1]=testable lead, o[2]=verified answer', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=forward simulation, u[1]=inverse question, u[2]=fast physical check', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.44, 0.30000000000000004, 0.02], [0.34, 0.5800000000000001, 0.24], [0.22, 0.12000000000000001, 0.74]], 'B': [[[0.68, 0.24, 0.74], [0.14, 0.18, 0.04], [0.06, 0.24, 0.12]], [[0.24, 0.66, 0.2], [0.62, 0.54, 0.18], [0.14, 0.44, 0.32]], [[0.08, 0.1, 0.06], [0.24, 0.28, 0.78], [0.8, 0.32, 0.56]]], 'C': [-2.6, 0.3, 2.8], 'D': [0.6, 0.26, 0.14], 'E': [0.5, 0.3, 0.2]}, 'structured_pomdp': {'matrices': {'A': [[0.44, 0.3, 0.02], [0.34, 0.58, 0.24], [0.22, 0.12, 0.74]], 'B': [[[0.68, 0.14, 0.06], [0.24, 0.62, 0.14], [0.08, 0.24, 0.8]], [[0.24, 0.18, 0.24], [0.66, 0.54, 0.44], [0.1, 0.28, 0.32]], [[0.74, 0.04, 0.12], [0.2, 0.18, 0.32], [0.06, 0.78, 0.56]]], 'C': [-2.6, 0.3, 2.8], 'D': [0.6, 0.26, 0.14], 'E': [0.5, 0.3, 0.2]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.44, 0.3, 0.02], [0.34, 0.58, 0.24], [0.22, 0.12, 0.74]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=unverified guess, s[1]=checkable candidate, s[2]=verified insight', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=unverified guess, s'[1]=checkable candidate, s'[2]=verified insight", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=ungrounded answer, o[1]=testable lead, o[2]=verified answer', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=forward simulation, u[1]=inverse question, u[2]=fast physical check', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.44, 0.3, 0.02], [0.34, 0.58, 0.24], [0.22, 0.12, 0.74]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=unverified guess, s[1]=checkable candidate, s[2]=verified insight'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=unverified guess, s'[1]=checkable candidate, s'[2]=verified insight"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=ungrounded answer, o[1]=testable lead, o[2]=verified answer'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=forward simulation, u[1]=inverse question, u[2]=fast physical check'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model for the inverse-question world model:\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s) maps s[0]=unverified guess, s[1]=checkable candidate,\n# s[2]=verified insight to o[0]=ungrounded answer, o[1]=testable lead,\n# o[2]=verified answer.\n# B[u, s', s] = P(s' | s, u) for u[0]=forward simulation, u[1]=inverse question,\n# u[2]=fast physical check.\n# Prediction under action u: q(s') = B[u] q(s), with\n# q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i); predicted observation q(o | u) = A q(s').\n# Bayesian belief update after observing o_t:\n# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),\n# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).\n# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]\n# = -2.6 q(o0 | u) + 0.3 q(o1 | u) + 2.8 q(o2 | u), with C = (-2.6, 0.3, 2.8).\n# Epistemic term (expected state information gain): IG(u) = I(S'; O)\n# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).\n# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).\n# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with\n# E = (0.50, 0.30, 0.20) and gamma = 16.\n# Mechanism reading: pragmatic value rewards moving from unverified guess to checked\n# insight and preserving verified insight; epistemic value rewards inverse questions\n# from s0 (broad candidate generation) and physical checks from s1 (decisive test),\n# while forward simulation is assumption-locked from s0 and inverse questioning risks\n# disturbing a verified insight at s2.\n# Exact t=0 and t=1 worked values for this parameterization are generated in\n# evidence/worked_examples/M19.json and the manuscript table; no hand-copied\n# numerics are asserted here.", 'source_file': 'model.gnn.md'}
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
