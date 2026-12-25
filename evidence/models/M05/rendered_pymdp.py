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
    A_data = [[0.74, 0.28, 0.08], [0.2, 0.56, 0.16], [0.06, 0.16, 0.76]]
    B_data = [[[0.84, 0.36, 0.8], [0.16, 0.1, 0.08], [0.04, 0.08, 0.03]], [[0.12, 0.6, 0.16], [0.62, 0.52, 0.32], [0.14, 0.38, 0.22]], [[0.04, 0.04, 0.04], [0.22, 0.38, 0.6], [0.82, 0.54, 0.75]]]
    C_data = [-1.05, 0.2, 1.12]
    D_data = [0.7200000000000001, 0.20000000000000004, 0.08000000000000002]
    E_data = [0.4, 0.34, 0.26]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Bits-to-Atoms Crossing', 'model_name': 'Bits-to-Atoms Crossing', 'description': 'A software-native founder in a niche vertical chooses the next crossing step: deepening the bits operating system (u0), deploying AI glasses and teleoperation at partial autonomy (u1), or deploying an owned autonomous machine fleet (u2). The hidden state is the crossing stage: s0 a bits-only wedge with software ownership and trust but no physical deployment, s1 an assisted atoms deployment where glasses and teleoperation generate footage and training data, and s2 owned autonomous operations. Observations are noisy crossing readouts - bits-only traction (o0), partial-autonomy atoms (o1), or autonomous physical work (o2) - and field deployments are sparse, so the founder must infer whether activity is really converting into physical capability. C = (-1.05, 0.20, 1.12) ranks o2 above o1 above o0; B is explicit that deepening the bits OS is sticky in the bits-only wedge (0.84 from s0) and is not the crossing move, while glasses/teleoperation is what carries s0 into assisted deployment (0.60) and generates training data, the autonomous fleet converts assisted deployment into owned operations (0.60 from s1), and once operations are autonomous the bits OS acts as the orchestration/control plane that holds s2 best (0.82 from s2), slightly ahead of fleet expansion (0.75). D = (0.72, 0.20, 0.08) starts mostly in the bits-only wedge because software founding teams begin with software ownership and distribution, and E = (0.40, 0.34, 0.26) mildly favors the native software wedge. The intended policy is a minimal horizon-1 Active Inference policy that crosses with glasses/teleoperation while bits-only, converts to an autonomous fleet once assisted deployment is evidenced, and keeps deepening the bits OS to orchestrate owned operations at maturity. This is an illustrative 3x3x3 categorical POMDP formalizing the crossing decision structure of the essay, not an empirical startup-outcome model.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 18, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=bits-only wedge, s[1]=assisted atoms deployment, s[2]=owned autonomous operations', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three crossing stages', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=bits-only traction, o[1]=partial-autonomy atoms, o[2]=autonomous physical work', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=deepen bits OS, u[1]=glasses and teleoperation, u[2]=autonomous fleet', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.74, 0.28, 0.08], [0.2, 0.56, 0.16], [0.06, 0.16, 0.76]], 'B': [[[0.84, 0.36, 0.8], [0.16, 0.1, 0.08], [0.04, 0.08, 0.03]], [[0.12, 0.6, 0.16], [0.62, 0.52, 0.32], [0.14, 0.38, 0.22]], [[0.04, 0.04, 0.04], [0.22, 0.38, 0.6], [0.82, 0.54, 0.75]]], 'C': [-1.05, 0.2, 1.12], 'D': [0.7200000000000001, 0.20000000000000004, 0.08000000000000002], 'E': [0.4, 0.34, 0.26]}, 'structured_pomdp': {'matrices': {'A': [[0.74, 0.28, 0.08], [0.2, 0.56, 0.16], [0.06, 0.16, 0.76]], 'B': [[[0.84, 0.16, 0.04], [0.12, 0.62, 0.14], [0.04, 0.22, 0.82]], [[0.36, 0.1, 0.08], [0.6, 0.52, 0.38], [0.04, 0.38, 0.54]], [[0.8, 0.08, 0.03], [0.16, 0.32, 0.22], [0.04, 0.6, 0.75]]], 'C': [-1.05, 0.2, 1.12], 'D': [0.72, 0.2, 0.08], 'E': [0.4, 0.34, 0.26]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.72, 0.2, 0.08]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=bits-only wedge, s[1]=assisted atoms deployment, s[2]=owned autonomous operations', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three crossing stages', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=bits-only traction, o[1]=partial-autonomy atoms, o[2]=autonomous physical work', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=deepen bits OS, u[1]=glasses and teleoperation, u[2]=autonomous fleet', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.72, 0.2, 0.08]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=bits-only wedge, s[1]=assisted atoms deployment, s[2]=owned autonomous operations'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three crossing stages'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=bits-only traction, o[1]=partial-autonomy atoms, o[2]=autonomous physical work'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=deepen bits OS, u[1]=glasses and teleoperation, u[2]=autonomous fleet'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=18', 'equations': "# Generative model over the bits-to-atoms crossing:\n#   s_t in {s0 bits-only wedge, s1 assisted atoms deployment, s2 owned autonomous operations}\n#   o_t in {o0 bits-only traction, o1 partial-autonomy atoms, o2 autonomous physical work}\n#   u_t in {u0 deepen bits OS, u1 glasses/teleoperation, u2 autonomous fleet}\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o | s) (rows o, columns s) and\n# B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s'), where A[o, :] gives\n#    P(o | s') over hidden states.\n#\n# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:\n#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )\n#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).\n#    Footage that still shows humans doing the work keeps belief on s1 and delays\n#    the autonomous-fleet commitment until evidence of machine work arrives.\n#\n# 3. Pragmatic term, expected utility of owned autonomous operations, with C substituted:\n#    EU(u) = sum_o q(o | u) C[o] = -1.05 q(o0|u) + 0.20 q(o1|u) + 1.12 q(o2|u).\n#\n# 4. Epistemic term, expected state information gain about crossing stage:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ),\n#    with 0 log 0 = 0. At pure s0 the crossing action u1 is both EU-best and\n#    IG-best (0.140 vs 0.104 for u0 and 0.115 for u2); across the 21x21 simplex,\n#    u2 is the most frequent IG-maximal action (114 of 231 points), with u0 at\n#    89 and u1 at 28.\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):\n#    neg-EFE(u) = EU(u) + IG(u), and with precision gamma = 16\n#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), E = (0.40, 0.34, 0.26), u_t ~ q(pi).\n#\n# Worked t=0 check at the seed-0 first observation o0 and posterior\n# q0 = sigma(log A[o0,:] + log D) = (0.8952, 0.0941, 0.0108):\n#   action   q(s'|u)                q(o|u)                EU      IG     neg-EFE  q(pi=u)\n#   u0       (0.767, 0.167, 0.065)  (0.620, 0.258, 0.122)  -0.462  0.146  -0.316   0.007\n#   u1       (0.333, 0.590, 0.077)  (0.417, 0.409, 0.173)  -0.163  0.167   0.005   0.973\n#   u2       (0.724, 0.176, 0.100)  (0.593, 0.259, 0.148)  -0.405  0.184  -0.221   0.020\n# The policy chooses glasses/teleoperation u1 at t=0 on expected utility; u2's\n# slightly larger immediate IG (0.184 vs 0.167) does not offset its poor EU from\n# a bits-only belief, so u0 is not a bits-only fallback and u1 is not rejected.\n#\n# Reading: cross with glasses/teleoperation (u1) while s0 is believed, convert\n# with the autonomous fleet (u2) while s1 dominates, and deepen the bits OS (u0)\n# as the orchestration layer once s2 dominates. On the 21x21 simplex the\n# EFE-optimal counts are u0=25, u1=49, u2=157 (of 231). Pure-state policy is\n# sharp at s0/s1: p(u1|s0)=0.991, p(u2|s1)=0.932, p(u0|s2)=0.665 vs 0.287 for\n# fleet expansion; at s2 teleoperation has the highest raw IG (0.237) but u0\n# wins on EU (0.628 vs 0.579 for u2).", 'source_file': 'model.gnn.md'}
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
