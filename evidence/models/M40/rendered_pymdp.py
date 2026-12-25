#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Agentic Marketplace Mechanism\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Agentic Marketplace Mechanism\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.74, 0.18, 0.05], [0.21, 0.64, 0.19], [0.05, 0.18, 0.76]]
    B_data = [[[0.35, 0.8, 0.55], [0.15, 0.55, 0.1], [0.1, 0.45, 0.2]], [[0.55, 0.15, 0.35], [0.6, 0.35, 0.3], [0.4, 0.35, 0.16]], [[0.1, 0.05, 0.1], [0.25, 0.1, 0.6], [0.5, 0.2, 0.64]]]
    C_data = [-2.2, 0.4, 2.1]
    D_data = [0.7200000000000001, 0.18000000000000002, 0.10000000000000002]
    E_data = [0.46, 0.3, 0.24]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Agentic Marketplace Mechanism', 'model_name': 'Agentic Marketplace Mechanism', 'description': 'A two-sided marketplace designer chooses whether to keep human-style flows, block agents, or build an agent-native mechanism, while the true quality of the market mechanism is hidden. State s[0] is a legacy or blocked agent channel with thin interfaces, s[1] is a rich interface without shared offer visibility, and s[2] is an agent-native mechanism in which buyer and seller agents negotiate with rich context and shared offers. Observations o[0] (strained agent interaction), o[1] (partial agent fit), and o[2] (well-run agent market) are noisy because friction can look like agent misbehavior and a richer interface can still lack the shared offer board that makes negotiation work. Actions u[0] treat agents as humans, u[1] block or restrict agents, and u[2] design an agent-native mechanism; C prefers o[2] over o[1] over o[0], and D starts mostly legacy while leaving uncertainty about how much interface work already exists. Treating agents as humans is the incumbent diagnostic: it exposes where human flows strain and can build partial fit, while blocking preserves the legacy state. B is state-contingent: native design consolidates a well-run market from partial fit but can regress to legacy friction when agents game or stall the mechanism, which sends the designer back to experimentation. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of agentic marketplace design.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 15, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=legacy/blocked, s[1]=rich interface, s[2]=agent-native', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=strained, o[1]=partial fit, o[2]=well-run market', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=treat as humans, u[1]=block, u[2]=design native', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.74, 0.18, 0.05], [0.21, 0.64, 0.19], [0.05, 0.18, 0.76]], 'B': [[[0.35, 0.8, 0.55], [0.15, 0.55, 0.1], [0.1, 0.45, 0.2]], [[0.55, 0.15, 0.35], [0.6, 0.35, 0.3], [0.4, 0.35, 0.16]], [[0.1, 0.05, 0.1], [0.25, 0.1, 0.6], [0.5, 0.2, 0.64]]], 'C': [-2.2, 0.4, 2.1], 'D': [0.7200000000000001, 0.18000000000000002, 0.10000000000000002], 'E': [0.46, 0.3, 0.24]}, 'structured_pomdp': {'matrices': {'A': [[0.74, 0.18, 0.05], [0.21, 0.64, 0.19], [0.05, 0.18, 0.76]], 'B': [[[0.35, 0.15, 0.1], [0.55, 0.6, 0.4], [0.1, 0.25, 0.5]], [[0.8, 0.55, 0.45], [0.15, 0.35, 0.35], [0.05, 0.1, 0.2]], [[0.55, 0.1, 0.2], [0.35, 0.3, 0.16], [0.1, 0.6, 0.64]]], 'C': [-2.2, 0.4, 2.1], 'D': [0.72, 0.18, 0.1], 'E': [0.46, 0.3, 0.24]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.72, 0.18, 0.1]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=legacy/blocked, s[1]=rich interface, s[2]=agent-native', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=strained, o[1]=partial fit, o[2]=well-run market', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=treat as humans, u[1]=block, u[2]=design native', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.72, 0.18, 0.1]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=legacy/blocked, s[1]=rich interface, s[2]=agent-native'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=strained, o[1]=partial fit, o[2]=well-run market'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=treat as humans, u[1]=block, u[2]=design native'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=15', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# Prediction from the current belief q(s):\n#   q(s') = B[u] q(s)          for u in {treat as humans, block, design native}\n#   q(o)  = A q(s')\n#\n# Bayesian belief update after observing o_t following u_{t-1}:\n#   q(s_t) proportional to A[o_t, :] .* (B[u_{t-1}] q(s_{t-1}))\n#\n# Pragmatic value, expected utility of action u:\n#   EU(u) = sum_o q(o | u) C[o]\n#\n# Epistemic value, expected state information gain:\n#   IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u))\n#\n# One-step negative expected free energy (PyMDP 1.0 convention):\n#   neg-EFE(u) = EU(u) + IG(u)\n#\n# Policy posterior and action selection with gamma = 16:\n#   q(pi = u) proportional to E[u] exp(16 * neg-EFE(u));  u_t ~ q(pi)\n#\n# Interpretation for this idea: human-style treatment is the incumbent diagnostic\n# that reveals where agent flows strain and can build partial fit, while C makes a\n# well-run agent market the pragmatic target. Native design is pragmatic from\n# partial fit; blocking is dominated because it preserves the strained legacy state.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 15)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Agentic Marketplace Mechanism'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Agentic Marketplace Mechanism')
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
