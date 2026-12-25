#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Conversational Offline Marketplace\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Conversational Offline Marketplace\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.73, 0.15, 0.04], [0.22, 0.67, 0.16], [0.05, 0.18, 0.8]]
    B_data = [[[0.78, 0.30000000000000004, 0.55], [0.55, 0.08, 0.32], [0.45, 0.04, 0.03]], [[0.17, 0.5800000000000001, 0.32], [0.35, 0.6, 0.48], [0.35, 0.3, 0.1]], [[0.05, 0.12000000000000001, 0.13], [0.1, 0.32, 0.2], [0.2, 0.66, 0.87]]]
    C_data = [-2.2, 0.5, 2.2]
    D_data = [0.76, 0.18, 0.06]
    E_data = [0.48, 0.32, 0.2]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Conversational Offline Marketplace', 'model_name': 'Conversational Offline Marketplace', 'description': 'An AI procurement agent acting for a customer chooses whether to require formal vendor onboarding, contact vendors on their existing channels, or coordinate a purchase, while the true state of an offline transaction is hidden. State s[0] is offline unlisted supply with prices and availability locked in conversations, s[1] is a conversational quote in progress across email, SMS, or phone, and s[2] is a coordinated offline purchase using the tools the vendor already has. Observations o[0] (unlisted or stalled response), o[1] (quote and availability gathered), and o[2] (purchase completed with an offline vendor) are noisy because a slow vendor can look unwilling and a promising quote can still fail to close. Actions u[0] require formal onboarding, u[1] contact on existing channels, and u[2] coordinate the purchase; C prefers o[2] over o[1] over o[0], and D starts mostly unlisted while allowing that some vendor conversations may already be underway. B is state-contingent: demanding onboarding leaves offline vendors stuck, contacting existing channels is the informative route into conversational quoting, and coordinating can close a gathered quote, though follow-up is often needed, while coordinating an uncontacted vendor stalls. The intended policy is to contact vendors while availability is unknown, coordinate once a quote is in hand, and return to contacting if a purchase stalls. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of offline-commerce adoption.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 14, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=unlisted, s[1]=quote in progress, s[2]=coordinated purchase', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=unlisted/stalled, o[1]=quote gathered, o[2]=purchase completed', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=require onboarding, u[1]=contact, u[2]=coordinate', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.73, 0.15, 0.04], [0.22, 0.67, 0.16], [0.05, 0.18, 0.8]], 'B': [[[0.78, 0.30000000000000004, 0.55], [0.55, 0.08, 0.32], [0.45, 0.04, 0.03]], [[0.17, 0.5800000000000001, 0.32], [0.35, 0.6, 0.48], [0.35, 0.3, 0.1]], [[0.05, 0.12000000000000001, 0.13], [0.1, 0.32, 0.2], [0.2, 0.66, 0.87]]], 'C': [-2.2, 0.5, 2.2], 'D': [0.76, 0.18, 0.06], 'E': [0.48, 0.32, 0.2]}, 'structured_pomdp': {'matrices': {'A': [[0.73, 0.15, 0.04], [0.22, 0.67, 0.16], [0.05, 0.18, 0.8]], 'B': [[[0.78, 0.55, 0.45], [0.17, 0.35, 0.35], [0.05, 0.1, 0.2]], [[0.3, 0.08, 0.04], [0.58, 0.6, 0.3], [0.12, 0.32, 0.66]], [[0.55, 0.32, 0.03], [0.32, 0.48, 0.1], [0.13, 0.2, 0.87]]], 'C': [-2.2, 0.5, 2.2], 'D': [0.76, 0.18, 0.06], 'E': [0.48, 0.32, 0.2]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=unlisted, s[1]=quote in progress, s[2]=coordinated purchase', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=unlisted/stalled, o[1]=quote gathered, o[2]=purchase completed', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=require onboarding, u[1]=contact, u[2]=coordinate', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=unlisted, s[1]=quote in progress, s[2]=coordinated purchase'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=unlisted/stalled, o[1]=quote gathered, o[2]=purchase completed'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=require onboarding, u[1]=contact, u[2]=coordinate'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=14', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# Prediction from the current belief q(s):\n#   q(s') = B[u] q(s)          for u in {require onboarding, contact, coordinate}\n#   q(o)  = A q(s')\n#\n# Bayesian belief update after observing o_t following u_{t-1}:\n#   q(s_t) proportional to A[o_t, :] .* (B[u_{t-1}] q(s_{t-1}))\n#\n# Pragmatic value, expected utility of action u:\n#   EU(u) = sum_o q(o | u) C[o]\n#\n# Epistemic value, expected state information gain:\n#   IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u))\n#\n# One-step negative expected free energy (PyMDP 1.0 convention):\n#   neg-EFE(u) = EU(u) + IG(u)\n#\n# Policy posterior and action selection with gamma = 16:\n#   q(pi = u) proportional to E[u] exp(16 * neg-EFE(u));  u_t ~ q(pi)\n#\n# Interpretation for this idea: contacting vendors on their existing channels is the\n# epistemically useful action that turns unlisted supply into comparable quotes,\n# while C makes a completed offline purchase the pragmatic target. Coordinating is\n# pragmatic mainly once a quote exists; coordinating an uncontacted vendor stalls.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 14)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Conversational Offline Marketplace'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Conversational Offline Marketplace')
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
