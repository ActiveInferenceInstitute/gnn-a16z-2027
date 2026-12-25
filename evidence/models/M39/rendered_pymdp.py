#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Pre-Intent Proactive Commerce\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Pre-Intent Proactive Commerce\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.71, 0.14, 0.04], [0.24, 0.68, 0.18], [0.05, 0.18, 0.78]]
    B_data = [[[0.82, 0.32, 0.55], [0.55, 0.08, 0.32], [0.45, 0.04, 0.02]], [[0.14, 0.56, 0.32], [0.35, 0.6, 0.48], [0.35, 0.3, 0.08]], [[0.04, 0.12, 0.13], [0.1, 0.32, 0.2], [0.2, 0.66, 0.9]]]
    C_data = [-1.8, 0.25, 2.5]
    D_data = [0.5800000000000001, 0.29000000000000004, 0.13000000000000003]
    E_data = [0.52, 0.3, 0.18]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Pre-Intent Proactive Commerce', 'model_name': 'Pre-Intent Proactive Commerce', 'description': 'A proactive shopping agent acts for a person whose need is not yet expressed, choosing whether to wait for a request, suggest a product from device signals, or buy proactively from an inferred need. State s[0] is under-informed context, s[1] is a signal-rich but ambiguous need, and s[2] is an inferred need confirmed by converging device evidence. Observations o[0] (mismatched or uncertain need), o[1] (plausible product suggestion), and o[2] (well-matched proactive purchase) are noisy because device signals can be sparse, stale, or consistent with several products. Actions u[0] wait for an explicit request, u[1] suggest from device signals, and u[2] buy proactively; C prefers o[2] over o[1] over o[0], and D starts mostly under-informed while leaving room for the agent to discover richer context. B is state-contingent: waiting keeps context sparse or lets it decay, suggesting gathers and confirms evidence, and buying pays off when the need is confirmed but is premature on thin context. The intended policy is to suggest while the need is ambiguous, buy once signals converge, and return to suggesting if a purchase misfires or context decays. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of proactive-commerce adoption.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=under-informed, s[1]=ambiguous, s[2]=confirmed need', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=mismatched/uncertain, o[1]=plausible suggestion, o[2]=matched purchase', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=wait, u[1]=suggest, u[2]=buy proactively', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.71, 0.14, 0.04], [0.24, 0.68, 0.18], [0.05, 0.18, 0.78]], 'B': [[[0.82, 0.32, 0.55], [0.55, 0.08, 0.32], [0.45, 0.04, 0.02]], [[0.14, 0.56, 0.32], [0.35, 0.6, 0.48], [0.35, 0.3, 0.08]], [[0.04, 0.12, 0.13], [0.1, 0.32, 0.2], [0.2, 0.66, 0.9]]], 'C': [-1.8, 0.25, 2.5], 'D': [0.5800000000000001, 0.29000000000000004, 0.13000000000000003], 'E': [0.52, 0.3, 0.18]}, 'structured_pomdp': {'matrices': {'A': [[0.71, 0.14, 0.04], [0.24, 0.68, 0.18], [0.05, 0.18, 0.78]], 'B': [[[0.82, 0.55, 0.45], [0.14, 0.35, 0.35], [0.04, 0.1, 0.2]], [[0.32, 0.08, 0.04], [0.56, 0.6, 0.3], [0.12, 0.32, 0.66]], [[0.55, 0.32, 0.02], [0.32, 0.48, 0.08], [0.13, 0.2, 0.9]]], 'C': [-1.8, 0.25, 2.5], 'D': [0.58, 0.29, 0.13], 'E': [0.52, 0.3, 0.18]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.58, 0.29, 0.13]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=under-informed, s[1]=ambiguous, s[2]=confirmed need', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=mismatched/uncertain, o[1]=plausible suggestion, o[2]=matched purchase', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=wait, u[1]=suggest, u[2]=buy proactively', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.58, 0.29, 0.13]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=under-informed, s[1]=ambiguous, s[2]=confirmed need'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=mismatched/uncertain, o[1]=plausible suggestion, o[2]=matched purchase'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=wait, u[1]=suggest, u[2]=buy proactively'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# Prediction from the current belief q(s):\n#   q(s') = B[u] q(s)          for u in {wait, suggest, buy proactively}\n#   q(o)  = A q(s')\n#\n# Bayesian belief update after observing o_t following u_{t-1}:\n#   q(s_t) proportional to A[o_t, :] .* (B[u_{t-1}] q(s_{t-1}))\n#\n# Pragmatic value, expected utility of action u:\n#   EU(u) = sum_o q(o | u) C[o]\n#\n# Epistemic value, expected state information gain:\n#   IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u))\n#\n# One-step negative expected free energy (PyMDP 1.0 convention):\n#   neg-EFE(u) = EU(u) + IG(u)\n#\n# Policy posterior and action selection with gamma = 16:\n#   q(pi = u) proportional to E[u] exp(16 * neg-EFE(u));  u_t ~ q(pi)\n#\n# Interpretation for this idea: suggesting from device signals is the epistemically\n# useful action that turns ambiguous context into a confirmed need; C makes a\n# well-matched proactive purchase the pragmatic target. Buying is pragmatic mainly\n# from the confirmed state, while buying from thin context risks a mismatch.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Pre-Intent Proactive Commerce'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Pre-Intent Proactive Commerce')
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
