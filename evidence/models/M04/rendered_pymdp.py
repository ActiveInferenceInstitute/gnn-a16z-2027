#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Physical Design Verification Loop\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Physical Design Verification Loop\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.84, 0.32, 0.08], [0.12, 0.52, 0.16], [0.04, 0.16, 0.76]]
    B_data = [[[0.36, 0.74, 0.78], [0.22, 0.1, 0.08], [0.16, 0.05, 0.08]], [[0.59, 0.21, 0.17], [0.68, 0.72, 0.32], [0.48, 0.23, 0.34]], [[0.05, 0.05, 0.05], [0.1, 0.18, 0.6], [0.36, 0.72, 0.58]]]
    C_data = [-1.3, 0.12, 1.25]
    D_data = [0.64, 0.27, 0.09]
    E_data = [0.36, 0.33, 0.31]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Physical Design Verification Loop', 'model_name': 'Physical Design Verification Loop', 'description': "A physical-design engineer or AI design agent chooses the next verification step for an electrical or mechanical design: run the AI edit-and-check CAD loop (u0), run simulation and world models (u1), or build, measure, and test a prototype (u2). The hidden state is the design's verification stage: s0 unverified, s1 digitally verified by spelled-out rules and checks, and s2 physically validated at the frontier. Observations are noisy verification readouts - verification failures (o0), digital checks passing (o1), or a physical test confirming the prototype (o2) - and passing every digital check does not guarantee survival in a non-uniform physical world, so the stage must be inferred. C = (-1.30, 0.12, 1.25) ranks o2 above o1 above o0; B differs from a simple stage ladder: fast CAD edit-checks resolve rule failures from s0 to s1 (0.59), build-measure-test converts digital verification into physical validation (0.60 from s1), and simulation/world models are calibrated at the validated frontier where they preserve s2 (0.72 from s2), while simulation before the rules are right and CAD at the validated frontier mostly waste effort or slip back. D = (0.64, 0.27, 0.09) starts mostly unverified with meaningful mass on digitally verified designs so the first readout can change the action, and E = (0.36, 0.33, 0.31) is nearly flat across the three loop levers. The intended policy is a minimal horizon-1 Active Inference policy that edits and checks from the unverified corner, builds and tests once digital checks pass, and simulates to iterate at the validated frontier; physical non-determinism (the same file can produce slightly different parts) makes build-test outcomes informative but noisy. This is an illustrative 3x3x3 categorical POMDP formalizing the verification-loop decision structure of the essay, not an empirical model of engineering cycle time.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 14, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=unverified, s[1]=digitally verified, s[2]=physically validated', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three verification stages', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=verification failures, o[1]=digital checks pass, o[2]=physical test confirms', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=AI edit-and-check CAD loop, u[1]=simulation and world models, u[2]=build/measure/test', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.84, 0.32, 0.08], [0.12, 0.52, 0.16], [0.04, 0.16, 0.76]], 'B': [[[0.36, 0.74, 0.78], [0.22, 0.1, 0.08], [0.16, 0.05, 0.08]], [[0.59, 0.21, 0.17], [0.68, 0.72, 0.32], [0.48, 0.23, 0.34]], [[0.05, 0.05, 0.05], [0.1, 0.18, 0.6], [0.36, 0.72, 0.58]]], 'C': [-1.3, 0.12, 1.25], 'D': [0.64, 0.27, 0.09], 'E': [0.36, 0.33, 0.31]}, 'structured_pomdp': {'matrices': {'A': [[0.84, 0.32, 0.08], [0.12, 0.52, 0.16], [0.04, 0.16, 0.76]], 'B': [[[0.36, 0.22, 0.16], [0.59, 0.68, 0.48], [0.05, 0.1, 0.36]], [[0.74, 0.1, 0.05], [0.21, 0.72, 0.23], [0.05, 0.18, 0.72]], [[0.78, 0.08, 0.08], [0.17, 0.32, 0.34], [0.05, 0.6, 0.58]]], 'C': [-1.3, 0.12, 1.25], 'D': [0.64, 0.27, 0.09], 'E': [0.36, 0.33, 0.31]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=unverified, s[1]=digitally verified, s[2]=physically validated', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three verification stages', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=verification failures, o[1]=digital checks pass, o[2]=physical test confirms', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=AI edit-and-check CAD loop, u[1]=simulation and world models, u[2]=build/measure/test', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=unverified, s[1]=digitally verified, s[2]=physically validated'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three verification stages'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=verification failures, o[1]=digital checks pass, o[2]=physical test confirms'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=AI edit-and-check CAD loop, u[1]=simulation and world models, u[2]=build/measure/test'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=14', 'equations': "# Generative model over the physical-design verification loop:\n#   s_t in {s0 unverified, s1 digitally verified, s2 physically validated}\n#   o_t in {o0 verification failures, o1 digital checks pass, o2 physical test confirms}\n#   u_t in {u0 AI CAD loop, u1 simulation/world models, u2 build, measure, test}\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o | s) (rows o, columns s) and\n# B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s'), where A[o, :] is the\n#    likelihood row over hidden states.\n#\n# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:\n#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )\n#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).\n#    A physical test that fails after digital checks pass moves belief back toward s1\n#    and re-opens CAD or simulation checks instead of blindly repeating expensive builds.\n#\n# 3. Pragmatic term, expected utility of a confirmed design, with C substituted:\n#    EU(u) = sum_o q(o | u) C[o] = -1.30 q(o0|u) + 0.12 q(o1|u) + 1.25 q(o2|u).\n#\n# 4. Epistemic term, expected state information gain about verification stage:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ),\n#    with 0 log 0 = 0. At pure s0 the CAD loop is IG-best (0.183 vs 0.175 for\n#    simulation and 0.164 for build-test); across the simplex build-measure-test\n#    is IG-maximal on 193 of 231 points because physical tests resolve\n#    non-determinism and verification status.\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):\n#    neg-EFE(u) = EU(u) + IG(u), and with precision gamma = 16\n#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), E = (0.36, 0.33, 0.31), u_t ~ q(pi).\n#\n# Worked t=0 check at the seed-0 first observation o0 and posterior\n# q0 = sigma(log A[o0,:] + log D) = (0.8517, 0.1369, 0.0114):\n#   action   q(s'|u)                q(o|u)                EU      IG     neg-EFE  q(pi=u)\n#   u0       (0.339, 0.601, 0.060)  (0.482, 0.363, 0.156)  -0.388  0.188  -0.200   0.909\n#   u1       (0.645, 0.280, 0.075)  (0.637, 0.235, 0.128)  -0.640  0.217  -0.423   0.024\n#   u2       (0.676, 0.192, 0.131)  (0.640, 0.202, 0.158)  -0.611  0.257  -0.353   0.068\n# The policy chooses the CAD loop u0 at t=0 on expected utility; build-test has\n# slightly higher immediate IG (0.257) but much lower EU from the unverified\n# belief, while at s1 build-test is both EU-best and IG-best.\n#\n# Reading: edit-and-check (u0) while s0 is believed, build-measure-test (u2)\n# while s1 dominates, and simulate (u1) while s2 dominates. On a 21x21 simplex\n# grid the EFE-optimal counts are u0=24, u1=61, u2=146 (of 231), and IG-maximal\n# counts are u0=16, u1=22, u2=193. Pure-state policy is sharp: p(u0|s0)=0.994,\n# p(u2|s1)=1.000, p(u1|s2)=0.874; at s2 simulation wins on EU (0.536 vs 0.367\n# for build-test) even though CAD/build carry higher raw state information gain.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 14)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Physical Design Verification Loop'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Physical Design Verification Loop')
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
