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
    A_data = [[0.8, 0.1, 0.1], [0.1, 0.8, 0.1], [0.1, 0.1, 0.8]]
    B_data = [[[0.33, 0.87, 0.89], [0.28, 0.05, 0.15], [0.19, 0.12, 0.03]], [[0.64, 0.11, 0.09], [0.2, 0.41, 0.47], [0.46, 0.35, 0.2]], [[0.03, 0.02, 0.02], [0.52, 0.54, 0.38], [0.35, 0.53, 0.77]]]
    C_data = [-1.15, 0.17, 1.08]
    D_data = [0.75, 0.18, 0.07]
    E_data = [0.42, 0.34, 0.24]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Bits-to-Atoms Crossing', 'model_name': 'Bits-to-Atoms Crossing', 'description': "A software-native founder in a niche vertical chooses the next crossing step: deepen the bits operating system (u0), deploy AI glasses and teleoperation at partial autonomy (u1), or deploy an owned autonomous machine fleet (u2). The hidden state s is the crossing stage: s0 a bits-only wedge with software ownership and trust but no physical deployment, s1 an assisted atoms deployment generating footage and training data, s2 owned autonomous operations. Observations o are noisy progress readouts - o0 bits-only traction, o1 partial-autonomy atoms, o2 autonomous physical work - and the stage is never observed directly, so the team must infer whether its field deployments are actually converting into physical capability. C prefers o2 to o1 to o0, so pragmatic value rewards machines doing the physical work rather than software traction alone, while expected state information gain rewards assisted deployment while the crossing is uncertain because glasses and teleoperation generate the data that resolves it. B encodes the essay's sequencing: from s0 assisted deployment is what produces a physical foothold and training data, whereas committing to an autonomous fleet from a bits-only team mostly stalls, and deepening the software wedge alone slowly loses physical ground; from s1 the autonomous fleet is what converts assisted deployment into owned operations, and at s2 fleet deployment holds and expands those operations while glasses and teleoperation taper off. At the autonomous stage assisted deployment stays within a small expected-free-energy margin of fleet expansion, so the policy keeps a residual teleoperation share instead of freezing. This is an illustrative 3x3x3 categorical POMDP formalizing the crossing decision structure of the essay, not an empirical startup-outcome model.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 18, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=bits-only wedge, s[1]=assisted atoms deployment, s[2]=owned autonomous operations', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three crossing stages', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=bits-only traction, o[1]=partial-autonomy atoms, o[2]=autonomous physical work', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=deepen bits OS, u[1]=glasses and teleoperation, u[2]=autonomous fleet', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.8, 0.1, 0.1], [0.1, 0.8, 0.1], [0.1, 0.1, 0.8]], 'B': [[[0.33, 0.87, 0.89], [0.28, 0.05, 0.15], [0.19, 0.12, 0.03]], [[0.64, 0.11, 0.09], [0.2, 0.41, 0.47], [0.46, 0.35, 0.2]], [[0.03, 0.02, 0.02], [0.52, 0.54, 0.38], [0.35, 0.53, 0.77]]], 'C': [-1.15, 0.17, 1.08], 'D': [0.75, 0.18, 0.07], 'E': [0.42, 0.34, 0.24]}, 'structured_pomdp': {'matrices': {'A': [[0.8, 0.1, 0.1], [0.1, 0.8, 0.1], [0.1, 0.1, 0.8]], 'B': [[[0.33, 0.28, 0.19], [0.64, 0.2, 0.46], [0.03, 0.52, 0.35]], [[0.87, 0.05, 0.12], [0.11, 0.41, 0.35], [0.02, 0.54, 0.53]], [[0.89, 0.15, 0.03], [0.09, 0.47, 0.2], [0.02, 0.38, 0.77]]], 'C': [-1.15, 0.17, 1.08], 'D': [0.75, 0.18, 0.07], 'E': [0.42, 0.34, 0.24]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=bits-only wedge, s[1]=assisted atoms deployment, s[2]=owned autonomous operations', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three crossing stages', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=bits-only traction, o[1]=partial-autonomy atoms, o[2]=autonomous physical work', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=deepen bits OS, u[1]=glasses and teleoperation, u[2]=autonomous fleet', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=bits-only wedge, s[1]=assisted atoms deployment, s[2]=owned autonomous operations'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three crossing stages'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=bits-only traction, o[1]=partial-autonomy atoms, o[2]=autonomous physical work'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=deepen bits OS, u[1]=glasses and teleoperation, u[2]=autonomous fleet'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=18', 'equations': "# Generative model over the bits-to-atoms crossing:\n#   s_t in {s0 bits-only wedge, s1 assisted atoms deployment, s2 owned autonomous operations}\n#   o_t in {o0 bits-only traction, o1 partial-autonomy atoms, o2 autonomous physical work}\n#   u_t in {u0 deepen bits OS, u1 glasses/teleoperation, u2 autonomous fleet}\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o | s) and B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').\n#\n# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:\n#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).\n#    Footage that still shows humans doing the work keeps belief on s1 and delays the\n#    autonomous fleet commitment until evidence of machine work arrives.\n#\n# 3. Pragmatic term, expected utility of owned autonomous operations:\n#    EU(u) = sum_o q(o | u) C[o] = -1.15 q(o0|u) + 0.17 q(o1|u) + 1.08 q(o2|u).\n#\n# 4. Epistemic term, expected state information gain about crossing stage:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).\n#    Assisted deployment is informative from s0 because its footage reveals whether\n#    the vertical's work is actually automatable with off-the-shelf hardware.\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):\n#    neg-EFE(u) = EU(u) + IG(u), and with gamma = 16\n#    q(pi = u) ∝ E[u] exp( gamma * neg-EFE(u) ),  u_t ~ q(pi).\n#\n# Reading: deploy glasses and teleoperation while the team is bits-only or the crossing\n# is uncertain, commit to the autonomous fleet once assisted deployment is evidenced,\n# and keep expanding owned operations at s2; assisted deployment keeps a real share of\n# the mature policy because it stays close in expected free energy to fleet expansion.", 'source_file': 'model.gnn.md'}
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
