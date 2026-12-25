#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Anomaly-Replication Paradigm Probe\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Anomaly-Replication Paradigm Probe\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.78, 0.18, 0.05], [0.15, 0.64, 0.18], [0.07, 0.18, 0.77]]
    B_data = [[[0.88, 0.34, 0.42], [0.6000000000000001, 0.24, 0.06], [0.5, 0.14, 0.36]], [[0.09, 0.36, 0.42], [0.30000000000000004, 0.4, 0.18], [0.33, 0.56, 0.48]], [[0.03, 0.3, 0.16], [0.10000000000000002, 0.36, 0.76], [0.17, 0.3, 0.16]]]
    C_data = [-2.2, 0.4, 2.2]
    D_data = [0.64, 0.24, 0.12]
    E_data = [0.44, 0.32, 0.24]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Anomaly-Replication Paradigm Probe', 'model_name': 'Anomaly-Replication Paradigm Probe', 'description': 'A compact categorical Active Inference model of the paradigm-crack thesis in "Cracks in the scientific paradigm begin to show". The decision maker is a scientific community lead or research program director choosing how to treat an anomalous observation: dismiss it as fringe (u0), attempt independent replication (u1), or seek theoretical reconciliation (u2). Hidden state s[0..2] tracks the anomaly\'s epistemic status: dismissed fringe anomaly (s0), independently replicated result (s1), or paradigm-crack anomaly that forces theory revision (s2), while noisy observations o[0..2] read out a dismissible anomaly (o0), replication in progress (o1), or a firm replicated result (o2). The vector C=(-2.2, 0.4, 2.2) ranks firm replicated results above replication in progress above dismissible anomalies, and D=(0.64, 0.24, 0.12) starts mostly on the dismissed-fringe state matching the essay\'s claim that the candidate clues are currently dismissed. Because the status of an anomaly is only partly visible, the agent must infer whether a claim is noise, a replicated result, or a paradigm crack before spending resources on replication or theory work. Independent replication is exercised as the central probe on every seed 0-4 and on the seed-0 rollout (u1=12, u2=8; u0=0 because dismissal is a deliberately dominated illustrative foil on the stated preferences). This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast that a paradigm shift will occur in 2027.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 20, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=dismissed fringe anomaly, s[1]=independently replicated result, s[2]=paradigm-crack anomaly', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=dismissed fringe, s'[1]=replicated result, s'[2]=paradigm crack", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=dismissible anomaly, o[1]=replication in progress, o[2]=firm replicated result', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=dismiss as fringe, u[1]=attempt independent replication, u[2]=seek theoretical reconciliation', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.78, 0.18, 0.05], [0.15, 0.64, 0.18], [0.07, 0.18, 0.77]], 'B': [[[0.88, 0.34, 0.42], [0.6000000000000001, 0.24, 0.06], [0.5, 0.14, 0.36]], [[0.09, 0.36, 0.42], [0.30000000000000004, 0.4, 0.18], [0.33, 0.56, 0.48]], [[0.03, 0.3, 0.16], [0.10000000000000002, 0.36, 0.76], [0.17, 0.3, 0.16]]], 'C': [-2.2, 0.4, 2.2], 'D': [0.64, 0.24, 0.12], 'E': [0.44, 0.32, 0.24]}, 'structured_pomdp': {'matrices': {'A': [[0.78, 0.18, 0.05], [0.15, 0.64, 0.18], [0.07, 0.18, 0.77]], 'B': [[[0.88, 0.6, 0.5], [0.09, 0.3, 0.33], [0.03, 0.1, 0.17]], [[0.34, 0.24, 0.14], [0.36, 0.4, 0.56], [0.3, 0.36, 0.3]], [[0.42, 0.06, 0.36], [0.42, 0.18, 0.48], [0.16, 0.76, 0.16]]], 'C': [-2.2, 0.4, 2.2], 'D': [0.64, 0.24, 0.12], 'E': [0.44, 0.32, 0.24]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=dismissed fringe anomaly, s[1]=independently replicated result, s[2]=paradigm-crack anomaly', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=dismissed fringe, s'[1]=replicated result, s'[2]=paradigm crack", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=dismissible anomaly, o[1]=replication in progress, o[2]=firm replicated result', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=dismiss as fringe, u[1]=attempt independent replication, u[2]=seek theoretical reconciliation', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=dismissed fringe anomaly, s[1]=independently replicated result, s[2]=paradigm-crack anomaly'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=dismissed fringe, s'[1]=replicated result, s'[2]=paradigm crack"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=dismissible anomaly, o[1]=replication in progress, o[2]=firm replicated result'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=dismiss as fringe, u[1]=attempt independent replication, u[2]=seek theoretical reconciliation'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=20', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).\n# Prediction under action u: q(s') = B[u] q(s), and predicted observation\n# q(o | u) = sum_{s'} A[o, s'] q(s').\n# Bayesian belief update after observing o_t:\n#   q_t(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q_{t-1}(s_{t-1}),\n#   equivalently q_t(s_t) ∝ A[o_t, s_t] * q_pred(s_t); q_0 is initialized from D.\n# Pragmatic value (explicit C substitution):\n#   EU(u) = sum_o q(o | u) C[o] = -2.2 q(o0 | u) + 0.4 q(o1 | u) + 2.2 q(o2 | u).\n# Epistemic value (expected state information gain):\n#   IG(u) = I(S'; O) = sum_{s', o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 convention):\n#   neg-EFE(u) = EU(u) + IG(u).\n# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0 and\n#   E = (0.44, 0.32, 0.24); action u_t ~ q(pi).\n# Worked one-step check at the prior D = (0.64, 0.24, 0.12):\n#   u0: EU = -1.004, IG = 0.194, neg-EFE = -0.810, q(pi = u0) = 0.000\n#   u1: EU = +0.183, IG = 0.341, neg-EFE = +0.524, q(pi = u1) = 0.800\n#   u2: EU = +0.108, IG = 0.347, neg-EFE = +0.455, q(pi = u2) = 0.200\n# Pure-state policy: s0 -> u1 (p = 0.998); s1 -> u2 (p = 1.000); s2 -> u1 (p = 1.000).\n# Epistemic reading: u1 is IG-maximal at pure s0 (0.349) and pure s1 (0.333); its\n# mean IG over the 21x21 simplex grid is 0.322, essentially tied with u2 (0.324)\n# and clearly above dominated u0 (0.248). u1 wins IG on 86/231 grid beliefs, u2 on\n# 140, and u0 on 5. At pure s2 the IG-maximal action is actually u0 (0.315), but u0\n# is pragmatically dominated; u1 is chosen at s2 on expected utility (0.430 vs\n# -0.153 for u2) plus strong IG, not because it is the s2 IG maximum.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 20)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Anomaly-Replication Paradigm Probe'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Anomaly-Replication Paradigm Probe')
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
