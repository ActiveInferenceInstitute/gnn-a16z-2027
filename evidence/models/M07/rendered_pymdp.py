#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Goal-to-Experiment Business Loop\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Goal-to-Experiment Business Loop\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.54, 0.24, 0.1], [0.4, 0.68, 0.28], [0.06, 0.08, 0.62]]
    B_data = [[[0.26, 0.6000000000000001, 0.7200000000000001], [0.2, 0.08, 0.2], [0.14, 0.1, 0.08]], [[0.64, 0.30000000000000004, 0.20000000000000004], [0.5, 0.32, 0.4], [0.44, 0.44, 0.18]], [[0.1, 0.10000000000000002, 0.08000000000000002], [0.3, 0.6, 0.4], [0.42, 0.46, 0.74]]]
    C_data = [-2.1, -0.25, 2.3]
    D_data = [0.5, 0.34, 0.16]
    E_data = [0.46, 0.32, 0.22]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Goal-to-Experiment Business Loop', 'model_name': 'Goal-to-Experiment Business Loop', 'description': "An experiment-orchestrating agent, or the business experiment system guiding it, chooses how to spend the next unit of effort on a measurable business goal: simulate candidates (u0), run a small live pilot (u1), or scale a validated move (u2). Hidden states are s0 off-target and uncalibrated, s1 a promising candidate under live test, and s2 a validated outcome. Observations are noisy experiment evidence: o0 a prediction-reality gap, o1 a promising but unconfirmed signal, and o2 validated goal progress; o1 is the least diagnostic readout because simulated buyers produce promising signals at s0 (0.40) and small live pilots produce them at s1 (0.68), while validated-looking o2 remains rare off target. Preferences C = (-2.10, -0.25, 2.30) rank o2 above o1 above o0; prior D = (0.50, 0.34, 0.16) spreads mass across uncalibrated hypotheses and candidates already under test, and habit E = (0.46, 0.32, 0.22) tilts toward cheap simulation. Transitions encode the essay's loop: simulation searches broadly from s0 (moving to promising s1 with 0.64) but is uncalibrated against live buyers, a small live pilot validates a candidate from s1 but exposes customers and disrupts a validated rollout, and scaling a validated move with an audit record holds s2 while calibration drift pulls it back. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast or business-outcome model.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=off-target/uncalibrated, s[1]=promising candidate under live test, s[2]=validated outcome', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three experiment states', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=prediction-reality gap, o[1]=promising unconfirmed signal, o[2]=validated goal progress', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=simulate candidates, u[1]=small live pilot, u[2]=scale validated move', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.54, 0.24, 0.1], [0.4, 0.68, 0.28], [0.06, 0.08, 0.62]], 'B': [[[0.26, 0.6000000000000001, 0.7200000000000001], [0.2, 0.08, 0.2], [0.14, 0.1, 0.08]], [[0.64, 0.30000000000000004, 0.20000000000000004], [0.5, 0.32, 0.4], [0.44, 0.44, 0.18]], [[0.1, 0.10000000000000002, 0.08000000000000002], [0.3, 0.6, 0.4], [0.42, 0.46, 0.74]]], 'C': [-2.1, -0.25, 2.3], 'D': [0.5, 0.34, 0.16], 'E': [0.46, 0.32, 0.22]}, 'structured_pomdp': {'matrices': {'A': [[0.54, 0.24, 0.1], [0.4, 0.68, 0.28], [0.06, 0.08, 0.62]], 'B': [[[0.26, 0.2, 0.14], [0.64, 0.5, 0.44], [0.1, 0.3, 0.42]], [[0.6, 0.08, 0.1], [0.3, 0.32, 0.44], [0.1, 0.6, 0.46]], [[0.72, 0.2, 0.08], [0.2, 0.4, 0.18], [0.08, 0.4, 0.74]]], 'C': [-2.1, -0.25, 2.3], 'D': [0.5, 0.34, 0.16], 'E': [0.46, 0.32, 0.22]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=off-target/uncalibrated, s[1]=promising candidate under live test, s[2]=validated outcome', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three experiment states', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=prediction-reality gap, o[1]=promising unconfirmed signal, o[2]=validated goal progress', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=simulate candidates, u[1]=small live pilot, u[2]=scale validated move', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=off-target/uncalibrated, s[1]=promising candidate under live test, s[2]=validated outcome'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three experiment states'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=prediction-reality gap, o[1]=promising unconfirmed signal, o[2]=validated goal progress'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=simulate candidates, u[1]=small live pilot, u[2]=scale validated move'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model over the goal-to-experiment business loop:\n#   s_t in {s0 off-target/uncalibrated, s1 promising under live test, s2 validated outcome}\n#   o_t in {o0 prediction-reality gap, o1 promising unconfirmed signal, o2 validated goal progress}\n#   u_t in {u0 simulate candidates, u1 small live pilot, u2 scale validated move}\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o | s) (rows o, columns s) and\n# B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction under action u:\n#    q(s' | u) = B[u] q(s),  q(o | u) = A q(s' | u) = sum_{s'} A[o, s'] q(s' | u).\n#    Simulation u0 is the cheap broad search out of s0 (moving to promising s1\n#    with 0.64), a small live pilot u1 validates the promising candidate from s1\n#    by comparing predicted and actual outcomes, and scaling u2 with an audit\n#    record holds validated progress at s2.\n#\n# 2. Bayesian belief update after observing o_t (having taken u_{t-1}):\n#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )\n#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).\n#    Because s0 emits the promising-signal readout o1 0.40 and s1 emits o2 only\n#    0.08, promising results are common but validated progress remains rare.\n#\n# 3. Pragmatic term, expected utility of validated goal progress with C substituted:\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -2.10 q(o0 | u) - 0.25 q(o1 | u) + 2.30 q(o2 | u).\n#    Measured progress closes the goal gap; a prediction-reality gap is heavily penalized.\n#\n# 4. Epistemic term, expected state information gain about validation status:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ),\n#    with 0 log 0 = 0. Transitions that separate uncalibrated, live-tested, and\n#    validated states reveal whether a promising signal reflects real progress.\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):\n#    neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.\n#    With precision gamma = 16, habit E = (0.46, 0.32, 0.22), and u_t sampled\n#    from the policy posterior:\n#    q(pi = u) ∝ E[u] exp( 16 * neg-EFE(u) ).\n#\n# The structure is designed so an off-target belief favors simulation u0, a\n# promising-under-test belief favors a small live pilot u1, and a validated\n# belief favors scaling with a decision record u2. Exact t=0/t=1 worked values\n# are generated from these committed parameters in evidence/worked_examples/M07.json\n# and the manuscript table, not hand-copied here.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Goal-to-Experiment Business Loop'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Goal-to-Experiment Business Loop')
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
