#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Atoms-in-the-Loop Hardware Studio\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Atoms-in-the-Loop Hardware Studio\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.68, 0.36, 0.1], [0.24, 0.56, 0.28], [0.08, 0.08, 0.62]]
    B_data = [[[0.76, 0.4, 0.82], [0.06, 0.14, 0.06], [0.16, 0.1, 0.08]], [[0.18, 0.5, 0.14], [0.38, 0.42, 0.46], [0.44, 0.34, 0.32]], [[0.06, 0.1, 0.04], [0.56, 0.44, 0.48], [0.4, 0.56, 0.6]]]
    C_data = [-1.8, 0.05, 1.7]
    D_data = [0.7000000000000001, 0.22000000000000003, 0.08000000000000002]
    E_data = [0.45, 0.33, 0.22]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Atoms-in-the-Loop Hardware Studio', 'model_name': 'Atoms-in-the-Loop Hardware Studio', 'description': "A hardware studio engineering lead chooses where the next iteration goes: improve simulation and world models (u0), build a physical test pipeline (u1), or codify master-technician process knowledge and supply capacity (u2). Hidden states are s0 design decoupled from atoms, s1 a partially closed design-build-test loop, and s2 a tight, repeatable atoms-in-the-loop cycle. Observations are late and lossy readouts of physical closure: o0 lossy physical feedback, o1 partial loop closure, and o2 tight physical feedback, with s1 still leaking lossy feedback 0.36 and small early-success o2 leakage 0.08 alongside partial closure 0.56, while tight s2 emits o2 0.62 with o1 0.28 and o0 0.10. Preferences C = (-1.80, 0.05, 1.70) rank o2 above o1 above o0; prior D = (0.70, 0.22, 0.08) starts mostly decoupled because design tools are already strong, and habit E = (0.45, 0.33, 0.22) reflects engineers' bias toward simulation over atoms. Transitions make simulation an amplifier of existing physical evidence (strongest from partial closure s1, where calibrated simulation tightens s2 with 0.56, drifting from atoms if overused at s2), the physical test pipeline the only route putting atoms in the loop from s0, and codification plus supply capacity the repeatable hold on a tight cycle. This is an illustrative 3x3x3 categorical POMDP, not an empirical model of hardware engineering productivity.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 14, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=design decoupled from atoms, s[1]=partially closed loop, s[2]=tight atoms-in-the-loop cycle', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three loop-closure states', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=lossy physical feedback, o[1]=partial loop closure, o[2]=tight physical feedback', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=improve simulation and world models, u[1]=build physical test pipeline, u[2]=codify process knowledge and supply capacity', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.68, 0.36, 0.1], [0.24, 0.56, 0.28], [0.08, 0.08, 0.62]], 'B': [[[0.76, 0.4, 0.82], [0.06, 0.14, 0.06], [0.16, 0.1, 0.08]], [[0.18, 0.5, 0.14], [0.38, 0.42, 0.46], [0.44, 0.34, 0.32]], [[0.06, 0.1, 0.04], [0.56, 0.44, 0.48], [0.4, 0.56, 0.6]]], 'C': [-1.8, 0.05, 1.7], 'D': [0.7000000000000001, 0.22000000000000003, 0.08000000000000002], 'E': [0.45, 0.33, 0.22]}, 'structured_pomdp': {'matrices': {'A': [[0.68, 0.36, 0.1], [0.24, 0.56, 0.28], [0.08, 0.08, 0.62]], 'B': [[[0.76, 0.06, 0.16], [0.18, 0.38, 0.44], [0.06, 0.56, 0.4]], [[0.4, 0.14, 0.1], [0.5, 0.42, 0.34], [0.1, 0.44, 0.56]], [[0.82, 0.06, 0.08], [0.14, 0.46, 0.32], [0.04, 0.48, 0.6]]], 'C': [-1.8, 0.05, 1.7], 'D': [0.7, 0.22, 0.08], 'E': [0.45, 0.33, 0.22]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.7, 0.22, 0.08]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=design decoupled from atoms, s[1]=partially closed loop, s[2]=tight atoms-in-the-loop cycle', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three loop-closure states', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=lossy physical feedback, o[1]=partial loop closure, o[2]=tight physical feedback', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=improve simulation and world models, u[1]=build physical test pipeline, u[2]=codify process knowledge and supply capacity', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.7, 0.22, 0.08]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=design decoupled from atoms, s[1]=partially closed loop, s[2]=tight atoms-in-the-loop cycle'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three loop-closure states'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=lossy physical feedback, o[1]=partial loop closure, o[2]=tight physical feedback'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=improve simulation and world models, u[1]=build physical test pipeline, u[2]=codify process knowledge and supply capacity'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=14', 'equations': "# Generative model over the hardware studio loop:\n#   s_t in {s0 design decoupled from atoms, s1 partially closed loop, s2 tight cycle}\n#   o_t in {o0 lossy physical feedback, o1 partial closure, o2 tight physical feedback}\n#   u_t in {u0 simulation/world models, u1 physical test pipeline, u2 codify knowledge/supply}\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o | s) (rows o, columns s) and\n# B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction under action u:\n#    q(s' | u) = B[u] q(s),  q(o | u) = A q(s' | u) = sum_{s'} A[o, s'] q(s' | u).\n#    The physical test pipeline u1 is the route out of decoupled s0; simulation\n#    u0 amplifies existing physical evidence from s1 into tighter closure (s2\n#    0.56) but drifts from atoms when overused at s2; codification/supply u2\n#    holds a tight repeatable cycle.\n#\n# 2. Bayesian belief update after observing o_t (having taken u_{t-1}):\n#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )\n#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).\n#    Because partial closure still emits lossy feedback 0.36 and tight feedback\n#    0.08, repeated sparse measurements are needed to distinguish s1 from its neighbors.\n#\n# 3. Pragmatic term, expected utility of loop closure with C substituted:\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -1.80 q(o0 | u) + 0.05 q(o1 | u) + 1.70 q(o2 | u).\n#    Closing the loop with atoms in it is valued; fast bits-only iteration is not.\n#\n# 4. Epistemic term, expected state information gain about loop closure:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ),\n#    with 0 log 0 = 0. The stochastic spread of simulation and test transitions\n#    makes outcomes from ambiguous beliefs separate decoupled, partial, and tight loops.\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):\n#    neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.\n#    With precision gamma = 16, habit E = (0.45, 0.33, 0.22), and u_t sampled\n#    from the policy posterior:\n#    q(pi = u) ∝ E[u] exp( 16 * neg-EFE(u) ).\n#\n# The structure is designed so a decoupled belief favors the physical test\n# pipeline u1, a partial-loop belief favors calibrated simulation u0, and a tight\n# belief favors codification and supply capacity u2. Exact t=0/t=1 worked values\n# are generated from these committed parameters in\n# evidence/worked_examples/M02.json and the manuscript table, not hand-copied here.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 14)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Atoms-in-the-Loop Hardware Studio'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Atoms-in-the-Loop Hardware Studio')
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
