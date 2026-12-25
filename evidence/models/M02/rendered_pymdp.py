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
    A_data = [[0.72, 0.16, 0.04], [0.22, 0.7, 0.16], [0.06, 0.14, 0.8]]
    B_data = [[[0.68, 0.3400000000000001, 0.82], [0.06, 0.14, 0.1], [0.2, 0.08, 0.1]], [[0.26, 0.5800000000000001, 0.14], [0.32, 0.56, 0.58], [0.42, 0.42, 0.3]], [[0.06, 0.08000000000000002, 0.04], [0.62, 0.3, 0.32], [0.38, 0.5, 0.6]]]
    C_data = [-1.45, 0.1, 1.3]
    D_data = [0.68, 0.25, 0.07]
    E_data = [0.36, 0.34, 0.3]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Atoms-in-the-Loop Hardware Studio', 'model_name': 'Atoms-in-the-Loop Hardware Studio', 'description': "A hardware studio engineering lead decides where the next iteration goes: improving simulation and world models (u0), building a physical test pipeline (u1), or codifying master-technician process knowledge and manufacturing/supply capacity (u2). The hidden state is how tightly the design-build-test-iterate loop is closed: s0 design is decoupled from atoms, s1 the loop is partially closed with sparse physical feedback, and s2 the loop is tight and repeatable with atoms in it. Observations are late and lossy readouts of loop feedback - lossy physical feedback (o0), partial loop closure (o1), or tight physical feedback (o2) - and sparse, non-uniform measurements mean the stage must be inferred rather than read off. C = (-1.45, 0.10, 1.30) favors o2 over o1 over o0; B encodes the essay's mechanism in a different order from a simple ladder: a physical test pipeline (u1) is what creates a partial loop from s0 (0.58), calibrated simulation and world models (u0) are what tighten a partial loop to s2 (0.62) but drift back toward decoupled design if over-used at s2, and codification plus supply capacity (u2) holds the tight cycle (0.60 from s2) after physical evidence exists. D = (0.68, 0.25, 0.07) starts mostly decoupled because frontier design tools are already strong while the atoms interface is the lossy bottleneck, and E = (0.36, 0.34, 0.30) mildly favors simulation and testing over codification. The intended policy is a minimal horizon-1 Active Inference policy that tests when decoupled, simulates when partially closed, and codifies when tight, with switching driven by evidence about loop closure. This is an illustrative 3x3x3 categorical POMDP formalizing the decision structure of the essay, not an empirical model of hardware engineering productivity.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 14, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=decoupled, s[1]=partially closed loop, s[2]=tight atoms-in-the-loop', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three loop states', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=lossy feedback, o[1]=partial closure, o[2]=tight physical feedback', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=simulation, u[1]=physical test pipeline, u[2]=codify knowledge and supply', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.72, 0.16, 0.04], [0.22, 0.7, 0.16], [0.06, 0.14, 0.8]], 'B': [[[0.68, 0.3400000000000001, 0.82], [0.06, 0.14, 0.1], [0.2, 0.08, 0.1]], [[0.26, 0.5800000000000001, 0.14], [0.32, 0.56, 0.58], [0.42, 0.42, 0.3]], [[0.06, 0.08000000000000002, 0.04], [0.62, 0.3, 0.32], [0.38, 0.5, 0.6]]], 'C': [-1.45, 0.1, 1.3], 'D': [0.68, 0.25, 0.07], 'E': [0.36, 0.34, 0.3]}, 'structured_pomdp': {'matrices': {'A': [[0.72, 0.16, 0.04], [0.22, 0.7, 0.16], [0.06, 0.14, 0.8]], 'B': [[[0.68, 0.06, 0.2], [0.26, 0.32, 0.42], [0.06, 0.62, 0.38]], [[0.34, 0.14, 0.08], [0.58, 0.56, 0.42], [0.08, 0.3, 0.5]], [[0.82, 0.1, 0.1], [0.14, 0.58, 0.3], [0.04, 0.32, 0.6]]], 'C': [-1.45, 0.1, 1.3], 'D': [0.68, 0.25, 0.07], 'E': [0.36, 0.34, 0.3]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=decoupled, s[1]=partially closed loop, s[2]=tight atoms-in-the-loop', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three loop states', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=lossy feedback, o[1]=partial closure, o[2]=tight physical feedback', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=simulation, u[1]=physical test pipeline, u[2]=codify knowledge and supply', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=decoupled, s[1]=partially closed loop, s[2]=tight atoms-in-the-loop'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three loop states'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=lossy feedback, o[1]=partial closure, o[2]=tight physical feedback'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=simulation, u[1]=physical test pipeline, u[2]=codify knowledge and supply'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=14', 'equations': "# Generative model over the hardware studio loop:\n#   s_t in {s0 decoupled from atoms, s1 partially closed loop, s2 tight cycle}\n#   o_t in {o0 lossy feedback, o1 partial closure, o2 tight physical feedback}\n#   u_t in {u0 simulation, u1 physical test pipeline, u2 codify knowledge/supply}\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o | s) (rows o, columns s) and\n# B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s'), with A[o, :] the\n#    likelihood row over hidden states.\n#\n# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:\n#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )\n#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).\n#    A fast physical measurement that arrives when simulation predicted drift raises\n#    belief on s2 and shifts investment from testing/simulation toward codification.\n#\n# 3. Pragmatic term, expected utility of closing the loop with atoms in it, with C substituted:\n#    EU(u) = sum_o q(o | u) C[o] = -1.45 q(o0|u) + 0.10 q(o1|u) + 1.30 q(o2|u).\n#\n# 4. Epistemic term, expected state information gain about loop closure:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ),\n#    with 0 log 0 = 0. Simulation is IG-maximal on 162 of 231 simplex points\n#    because its transitions fan out among all three loop states; at pure s0 the\n#    physical test pipeline is IG-best (0.240 vs 0.211 for simulation).\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):\n#    neg-EFE(u) = EU(u) + IG(u), and with precision gamma = 16\n#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), E = (0.36, 0.34, 0.30), u_t ~ q(pi).\n#\n# Worked t=0 check at the seed-0 first observation o0 and posterior\n# q0 = sigma(log A[o0,:] + log D) = (0.9196, 0.0751, 0.0053):\n#   action   q(s'|u)                q(o|u)                EU      IG     neg-EFE  q(pi=u)\n#   u0       (0.631, 0.265, 0.104)  (0.501, 0.341, 0.158)  -0.487  0.259  -0.227   0.011\n#   u1       (0.324, 0.578, 0.099)  (0.329, 0.491, 0.179)  -0.195  0.252   0.057   0.989\n#   u2       (0.762, 0.174, 0.064)  (0.579, 0.300, 0.121)  -0.652  0.190  -0.462   0.000\n# The policy chooses the physical test pipeline u1 at t=0 because it is both the\n# EU-best and IG-best action from the decoupled loop.\n#\n# Reading: test (u1) while s0 is believed, simulate (u0) while s1 dominates, and\n# codify/supply (u2) while s2 dominates. On a 21x21 simplex grid the EFE-optimal\n# counts are u0=93, u1=96, u2=42 (of 231), with u0 IG-max at 162 points, u1 at 14,\n# and u2 at 55. The pure-state policy is sharp: p(u1|s0)=0.997, p(u0|s1)=0.992,\n# p(u2|s2)=0.751, so switching is evidence-driven rather than a fixed cycle.", 'source_file': 'model.gnn.md'}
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
