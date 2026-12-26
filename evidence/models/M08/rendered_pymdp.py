#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Sovereign Enterprise Reward Model\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Sovereign Enterprise Reward Model\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.58, 0.18, 0.06], [0.36, 0.4, 0.2], [0.06, 0.42, 0.74]]
    B_data = [[[0.30000000000000004, 0.68, 0.74], [0.1, 0.08, 0.14], [0.06, 0.1, 0.04]], [[0.6200000000000001, 0.24, 0.2], [0.56, 0.36, 0.48], [0.34, 0.46, 0.22]], [[0.08000000000000002, 0.08, 0.06], [0.34, 0.56, 0.38], [0.6, 0.44, 0.74]]]
    C_data = [-2.25, -0.2, 2.4]
    D_data = [0.58, 0.28, 0.14]
    E_data = [0.44, 0.32, 0.24]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Sovereign Enterprise Reward Model', 'model_name': 'Sovereign Enterprise Reward Model', 'description': "An enterprise AI lead, working with a vertical AI partner, chooses how to convert proprietary data and employee judgment into sovereign specialized intelligence: make data and rubrics AI-ready (u0), train the proprietary reward model (u1), or deploy and refine in production (u2). Hidden states are s0 generic and moat-exposed, s1 data and rubrics AI-ready with a reward model calibrating, and s2 sovereign specialized intelligence. Observations are noisy evaluation signals: o0 a data and rubric gap, o1 specialization gains emerging, and o2 defensible performance, where prompt-tuned generic models can look specialized (o1 at s0 0.36) and calibration on the company's own rubric can overfit and read as defensible performance (o2 at s1 0.42). Preferences C = (-2.25, -0.20, 2.40) rank o2 above o1 above o0; prior D = (0.58, 0.28, 0.14) starts heavily on generic s0 with residual calibration and sovereignty, and habit E = (0.44, 0.32, 0.24) tilts toward data/rubric preparation. Transitions encode the essay's mechanism: data and rubric preparation moves s0 into calibration, reward-model training without AI-ready data and employee rubrics wastes effort at s0 while converting calibration more strongly into sovereignty and disturbing deployed models at s2, and production deployment holds sovereignty while stale data and rubrics pull it back. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=generic/moat-exposed, s[1]=data and rubrics AI-ready with reward model calibrating, s[2]=sovereign specialized intelligence', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three ownership states', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=data and rubric gap, o[1]=specialization gains emerging, o[2]=defensible performance', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=make data and rubrics AI-ready, u[1]=train proprietary reward model, u[2]=deploy and refine in production', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.58, 0.18, 0.06], [0.36, 0.4, 0.2], [0.06, 0.42, 0.74]], 'B': [[[0.30000000000000004, 0.68, 0.74], [0.1, 0.08, 0.14], [0.06, 0.1, 0.04]], [[0.6200000000000001, 0.24, 0.2], [0.56, 0.36, 0.48], [0.34, 0.46, 0.22]], [[0.08000000000000002, 0.08, 0.06], [0.34, 0.56, 0.38], [0.6, 0.44, 0.74]]], 'C': [-2.25, -0.2, 2.4], 'D': [0.58, 0.28, 0.14], 'E': [0.44, 0.32, 0.24]}, 'structured_pomdp': {'matrices': {'A': [[0.58, 0.18, 0.06], [0.36, 0.4, 0.2], [0.06, 0.42, 0.74]], 'B': [[[0.3, 0.1, 0.06], [0.62, 0.56, 0.34], [0.08, 0.34, 0.6]], [[0.68, 0.08, 0.1], [0.24, 0.36, 0.46], [0.08, 0.56, 0.44]], [[0.74, 0.14, 0.04], [0.2, 0.48, 0.22], [0.06, 0.38, 0.74]]], 'C': [-2.25, -0.2, 2.4], 'D': [0.58, 0.28, 0.14], 'E': [0.44, 0.32, 0.24]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=generic/moat-exposed, s[1]=data and rubrics AI-ready with reward model calibrating, s[2]=sovereign specialized intelligence', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three ownership states', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=data and rubric gap, o[1]=specialization gains emerging, o[2]=defensible performance', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=make data and rubrics AI-ready, u[1]=train proprietary reward model, u[2]=deploy and refine in production', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=generic/moat-exposed, s[1]=data and rubrics AI-ready with reward model calibrating, s[2]=sovereign specialized intelligence'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three ownership states'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=data and rubric gap, o[1]=specialization gains emerging, o[2]=defensible performance'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=make data and rubrics AI-ready, u[1]=train proprietary reward model, u[2]=deploy and refine in production'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model over enterprise intelligence ownership:\n#   s_t in {s0 generic/moat-exposed, s1 data/rubrics ready and reward model calibrating, s2 sovereign specialized intelligence}\n#   o_t in {o0 data and rubric gap, o1 specialization gains emerging, o2 defensible performance}\n#   u_t in {u0 make data/rubrics AI-ready, u1 train proprietary reward model, u2 deploy and refine in production}\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o | s) (rows o, columns s) and\n# B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction under action u:\n#    q(s' | u) = B[u] q(s),  q(o | u) = A q(s' | u) = sum_{s'} A[o, s'] q(s' | u).\n#    Data/rubric preparation u0 moves generic s0 into calibration s1, reward-model\n#    training u1 wastes effort without AI-ready data at s0, converts calibration\n#    into sovereignty more strongly from s1 (s2 0.56), and disturbs a deployed\n#    model at s2; production deployment/refinement u2 holds sovereignty at s2.\n#\n# 2. Bayesian belief update after observing o_t (having taken u_{t-1}):\n#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )\n#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).\n#    Because s1 emits o2 0.42 under rubric overfitting and s0 emits o1 0.36,\n#    defensibility on the company's own book of business must be inferred across trials.\n#\n# 3. Pragmatic term, expected utility of sovereign performance with C substituted:\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -2.25 q(o0 | u) - 0.20 q(o1 | u) + 2.40 q(o2 | u).\n#    Defensible specialized performance dominates; data/rubric gaps are costly.\n#\n# 4. Epistemic term, expected state information gain about ownership state:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ),\n#    with 0 log 0 = 0. Transitions across generic, calibrating, and sovereign\n#    states make evaluation outcomes informative about actual defensibility.\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):\n#    neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.\n#    With precision gamma = 16, habit E = (0.44, 0.32, 0.24), and u_t sampled\n#    from the policy posterior:\n#    q(pi = u) ∝ E[u] exp( 16 * neg-EFE(u) ).\n#\n# The structure is designed so a generic belief favors preparing data/rubrics u0,\n# a calibrating belief favors training the reward model u1, and a sovereign\n# belief favors production deployment and refinement u2. Exact t=0/t=1 worked\n# values are generated from these committed parameters in\n# evidence/worked_examples/M08.json and the manuscript table, not hand-copied here.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Sovereign Enterprise Reward Model'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Sovereign Enterprise Reward Model')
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
