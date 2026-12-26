#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Machine-Ergonomic Factory Retrofitter\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Machine-Ergonomic Factory Retrofitter\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.8, 0.08, 0.05], [0.14, 0.5, 0.28], [0.06, 0.42, 0.67]]
    B_data = [[[0.42000000000000004, 0.68, 0.82], [0.08, 0.08, 0.06], [0.06, 0.1, 0.06]], [[0.48000000000000004, 0.24, 0.14], [0.54, 0.34, 0.42], [0.38, 0.46, 0.38]], [[0.10000000000000002, 0.08, 0.04], [0.38, 0.58, 0.52], [0.56, 0.44, 0.56]]]
    C_data = [-1.55, 0.25, 1.35]
    D_data = [0.6, 0.28, 0.12]
    E_data = [0.31, 0.41, 0.28]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Machine-Ergonomic Factory Retrofitter', 'model_name': 'Machine-Ergonomic Factory Retrofitter', 'description': "A factory operations lead chooses the next retrofit lever: instrument the plant for machine-readable data collection (u0), redesign layouts and tools for human-machine teaming cells (u1), or encode production logic for model training and fleet management (u2). Hidden states are s0 a human-ergonomic legacy plant, s1 an instrumented human-machine teaming plant, and s2 a machine-ergonomic cellular plant. Observations are noisy plant readouts: o0 human-centric friction, o1 partial instrumentation and teaming, and o2 machine-ergonomic readiness, where s1 leaks heavily into o2 and s2 into o1 because local readiness pockets coexist with legacy or partially team-based cells. Preferences C = (-1.55, 0.25, 1.35) rank o2 above o1 above o0; prior D = (0.60, 0.28, 0.12) starts mostly legacy with meaningful retrofit already underway, and habit E = (0.31, 0.41, 0.28) tilts toward the human-machine teaming story. Transitions encode the essay's sequencing: instrumentation first makes a legacy plant legible, sensor placement optimized for RL and simulation deepens partial teaming toward readiness but reworking mature sensors disturbs working cells, teaming redesign converts instrumentation into cellular readiness while disturbing working cells at s2, and encoded production logic holds readiness once cells exist. This is an illustrative 3x3x3 categorical POMDP, not an empirical factory model.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 16, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=human-ergonomic legacy plant, s[1]=instrumented human-machine teaming plant, s[2]=machine-ergonomic cellular plant', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three readiness states', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=human-centric friction, o[1]=partial instrumentation and teaming, o[2]=machine-ergonomic readiness', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=instrument for data collection, u[1]=redesign for human-machine teaming, u[2]=encode production logic', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.8, 0.08, 0.05], [0.14, 0.5, 0.28], [0.06, 0.42, 0.67]], 'B': [[[0.42000000000000004, 0.68, 0.82], [0.08, 0.08, 0.06], [0.06, 0.1, 0.06]], [[0.48000000000000004, 0.24, 0.14], [0.54, 0.34, 0.42], [0.38, 0.46, 0.38]], [[0.10000000000000002, 0.08, 0.04], [0.38, 0.58, 0.52], [0.56, 0.44, 0.56]]], 'C': [-1.55, 0.25, 1.35], 'D': [0.6, 0.28, 0.12], 'E': [0.31, 0.41, 0.28]}, 'structured_pomdp': {'matrices': {'A': [[0.8, 0.08, 0.05], [0.14, 0.5, 0.28], [0.06, 0.42, 0.67]], 'B': [[[0.42, 0.08, 0.06], [0.48, 0.54, 0.38], [0.1, 0.38, 0.56]], [[0.68, 0.08, 0.1], [0.24, 0.34, 0.46], [0.08, 0.58, 0.44]], [[0.82, 0.06, 0.06], [0.14, 0.42, 0.38], [0.04, 0.52, 0.56]]], 'C': [-1.55, 0.25, 1.35], 'D': [0.6, 0.28, 0.12], 'E': [0.31, 0.41, 0.28]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=human-ergonomic legacy plant, s[1]=instrumented human-machine teaming plant, s[2]=machine-ergonomic cellular plant', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three readiness states', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=human-centric friction, o[1]=partial instrumentation and teaming, o[2]=machine-ergonomic readiness', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=instrument for data collection, u[1]=redesign for human-machine teaming, u[2]=encode production logic', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=human-ergonomic legacy plant, s[1]=instrumented human-machine teaming plant, s[2]=machine-ergonomic cellular plant'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three readiness states'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=human-centric friction, o[1]=partial instrumentation and teaming, o[2]=machine-ergonomic readiness'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=instrument for data collection, u[1]=redesign for human-machine teaming, u[2]=encode production logic'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=16', 'equations': "# Generative model over the factory retrofit:\n#   s_t in {s0 legacy plant, s1 instrumented teaming plant, s2 machine-ergonomic plant}\n#   o_t in {o0 human-centric friction, o1 partial instrumentation/teaming, o2 machine-ergonomic readiness}\n#   u_t in {u0 instrument, u1 redesign for teaming, u2 encode production logic}\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o | s) (rows o, columns s) and\n# B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction under action u:\n#    q(s' | u) = B[u] q(s),  q(o | u) = A q(s' | u) = sum_{s'} A[o, s'] q(s' | u).\n#    Instrumentation u0 is the entry lever from legacy s0 and, with sensor\n#    placement optimized for RL/simulation, also tightens partial teaming s1\n#    toward readiness s2 while reworking sensors disturbs mature cells; teaming\n#    redesign u1 converts partial readiness into cellular s2 but can disturb\n#    working cells at s2; encoding u2 holds readiness once process knowledge exists.\n#\n# 2. Bayesian belief update after observing o_t (having taken u_{t-1}):\n#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )\n#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).\n#    Because s1 reads as o2 0.42 and s2 reads as o1 0.28, readiness must be\n#    inferred from repeated observations and the effect of the chosen lever.\n#\n# 3. Pragmatic term, expected utility of machine-ergonomic readiness with C substituted:\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -1.55 q(o0 | u) + 0.25 q(o1 | u) + 1.35 q(o2 | u).\n#    A wired plant that machines cannot actually work in earns only partial value.\n#\n# 4. Epistemic term, expected state information gain about plant readiness:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ),\n#    with 0 log 0 = 0. Levers whose transitions spread probability across legacy,\n#    teaming, and cellular states generate more information about where the plant stands.\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):\n#    neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.\n#    With precision gamma = 16, habit E = (0.31, 0.41, 0.28), and u_t sampled\n#    from the policy posterior:\n#    q(pi = u) ∝ E[u] exp( 16 * neg-EFE(u) ).\n#\n# The structure is designed so a legacy belief favors instrumentation u0, a\n# partial instrumentation/teaming belief favors teaming redesign u1, and a\n# cellular belief favors encoding production logic u2. Exact t=0/t=1 worked values\n# are generated from these committed parameters in evidence/worked_examples/M03.json\n# and the manuscript table, not hand-copied here.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 16)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Machine-Ergonomic Factory Retrofitter'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Machine-Ergonomic Factory Retrofitter')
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
