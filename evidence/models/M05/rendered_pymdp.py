#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Bits-to-Atoms Crossing\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Bits-to-Atoms Crossing\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.74, 0.22, 0.05], [0.21, 0.46, 0.33], [0.05, 0.32, 0.62]]
    B_data = [[[0.8, 0.3400000000000001, 0.76], [0.14, 0.08, 0.06], [0.04, 0.06, 0.08]], [[0.16, 0.5800000000000001, 0.18], [0.64, 0.42, 0.32], [0.2, 0.38, 0.24]], [[0.04, 0.08000000000000002, 0.06], [0.22, 0.5, 0.62], [0.76, 0.56, 0.68]]]
    C_data = [-1.1, 0.15, 1.25]
    D_data = [0.66, 0.25, 0.09]
    E_data = [0.48, 0.3, 0.22]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Bits-to-Atoms Crossing', 'model_name': 'Bits-to-Atoms Crossing', 'description': "A software-native founder in a niche vertical chooses the next crossing step: deepen the bits operating system (u0), deploy AI glasses and teleoperation at partial autonomy (u1), or deploy an owned autonomous machine fleet (u2). Hidden states are s0 a bits-only wedge with software ownership and trust, s1 an assisted atoms deployment using glasses and teleoperation, and s2 owned autonomous operations. Observations are noisy crossing readouts: o0 bits-only traction, o1 partial-autonomy atoms, and o2 autonomous physical work, where s1 leaks to bits-only-looking o0 because humans still do the physical work and s2 still emits o1 for edge-case teleoperation. Preferences C = (-1.10, 0.15, 1.25) rank o2 above o1 above o0; prior D = (0.66, 0.25, 0.09) starts mostly in the bits-only wedge, and habit E = (0.48, 0.30, 0.22) reflects a software team's bias toward its native bits stack. Transitions are rotated: glasses and teleoperation u1 open the wedge from s0 and convert more strongly from assisted deployment to owned operations as weekly footage and teleoperation data accumulate, the autonomous fleet u2 converts assisted deployment from s1 into owned operations, and the bits OS u0 becomes the orchestration control plane that holds autonomy at s2; premature fleet deployment stalls at s0. This is an illustrative 3x3x3 categorical POMDP, not an empirical startup-outcome model.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 18, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=bits-only wedge, s[1]=assisted atoms deployment, s[2]=owned autonomous operations', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three crossing states', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=bits-only traction, o[1]=partial-autonomy atoms, o[2]=autonomous physical work', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=deepen bits operating system, u[1]=deploy glasses and teleoperation, u[2]=deploy autonomous machine fleet', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.74, 0.22, 0.05], [0.21, 0.46, 0.33], [0.05, 0.32, 0.62]], 'B': [[[0.8, 0.3400000000000001, 0.76], [0.14, 0.08, 0.06], [0.04, 0.06, 0.08]], [[0.16, 0.5800000000000001, 0.18], [0.64, 0.42, 0.32], [0.2, 0.38, 0.24]], [[0.04, 0.08000000000000002, 0.06], [0.22, 0.5, 0.62], [0.76, 0.56, 0.68]]], 'C': [-1.1, 0.15, 1.25], 'D': [0.66, 0.25, 0.09], 'E': [0.48, 0.3, 0.22]}, 'structured_pomdp': {'matrices': {'A': [[0.74, 0.22, 0.05], [0.21, 0.46, 0.33], [0.05, 0.32, 0.62]], 'B': [[[0.8, 0.14, 0.04], [0.16, 0.64, 0.2], [0.04, 0.22, 0.76]], [[0.34, 0.08, 0.06], [0.58, 0.42, 0.38], [0.08, 0.5, 0.56]], [[0.76, 0.06, 0.08], [0.18, 0.32, 0.24], [0.06, 0.62, 0.68]]], 'C': [-1.1, 0.15, 1.25], 'D': [0.66, 0.25, 0.09], 'E': [0.48, 0.3, 0.22]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=bits-only wedge, s[1]=assisted atoms deployment, s[2]=owned autonomous operations', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three crossing states', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=bits-only traction, o[1]=partial-autonomy atoms, o[2]=autonomous physical work', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=deepen bits operating system, u[1]=deploy glasses and teleoperation, u[2]=deploy autonomous machine fleet', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=bits-only wedge, s[1]=assisted atoms deployment, s[2]=owned autonomous operations'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three crossing states'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=bits-only traction, o[1]=partial-autonomy atoms, o[2]=autonomous physical work'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=deepen bits operating system, u[1]=deploy glasses and teleoperation, u[2]=deploy autonomous machine fleet'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=18', 'equations': "# Generative model over the bits-to-atoms crossing:\n#   s_t in {s0 bits-only wedge, s1 assisted atoms deployment, s2 owned autonomous operations}\n#   o_t in {o0 bits-only traction, o1 partial-autonomy atoms, o2 autonomous physical work}\n#   u_t in {u0 deepen bits OS, u1 glasses/teleoperation, u2 autonomous fleet}\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o | s) (rows o, columns s) and\n# B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction under action u:\n#    q(s' | u) = B[u] q(s),  q(o | u) = A q(s' | u) = sum_{s'} A[o, s'] q(s' | u).\n#    Glasses/teleoperation u1 is the route out of the bits-only wedge and, once\n#    footage accumulates, the stronger converter from assisted deployment to\n#    owned autonomy; the autonomous fleet u2 also converts assisted deployment\n#    into owned operations, and bits-OS work u0 holds autonomy as an orchestration\n#    layer while remaining sticky in s0 and premature fleet deployment stalls in s0.\n#\n# 2. Bayesian belief update after observing o_t (having taken u_{t-1}):\n#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )\n#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).\n#    Footage that still shows humans working leaks toward o0/o1, and edge-case\n#    teleoperation at s2 emits o1, so crossing depth must be updated over time.\n#\n# 3. Pragmatic term, expected utility of owned autonomous operations with C substituted:\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -1.10 q(o0 | u) + 0.15 q(o1 | u) + 1.25 q(o2 | u).\n#    Physical work done by owned autonomous machines is the valued outcome.\n#\n# 4. Epistemic term, expected state information gain about crossing stage:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ),\n#    with 0 log 0 = 0. Transition uncertainty separates bits-only traction,\n#    assisted deployment, and autonomous operations.\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):\n#    neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.\n#    With precision gamma = 16, habit E = (0.48, 0.30, 0.22), and u_t sampled\n#    from the policy posterior:\n#    q(pi = u) ∝ E[u] exp( 16 * neg-EFE(u) ).\n#\n# The structure is designed so a bits-only belief favors glasses/teleoperation\n# u1, an assisted-deployment belief favors the autonomous fleet u2, and an\n# owned-operations belief favors bits-OS orchestration u0. Exact t=0/t=1 worked\n# values are generated from these committed parameters in\n# evidence/worked_examples/M05.json and the manuscript table, not hand-copied here.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 18)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Bits-to-Atoms Crossing'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Bits-to-Atoms Crossing')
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
