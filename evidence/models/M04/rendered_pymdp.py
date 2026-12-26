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
    A_data = [[0.6000000000000001, 0.34, 0.12], [0.32000000000000006, 0.5, 0.28], [0.08000000000000002, 0.16, 0.6]]
    B_data = [[[0.30000000000000004, 0.68, 0.7400000000000001], [0.14, 0.08, 0.08], [0.1, 0.06, 0.1]], [[0.6200000000000001, 0.24, 0.18000000000000002], [0.68, 0.54, 0.34], [0.52, 0.3, 0.38]], [[0.08000000000000002, 0.08, 0.08000000000000002], [0.18, 0.38, 0.58], [0.38, 0.64, 0.52]]]
    C_data = [-1.25, 0.05, 1.55]
    D_data = [0.56, 0.31, 0.13]
    E_data = [0.44, 0.3, 0.26]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Physical Design Verification Loop', 'model_name': 'Physical Design Verification Loop', 'description': 'A physical-design engineer or AI design agent chooses the next verification step: run the fast AI edit-and-check CAD loop (u0), run simulation and world models (u1), or build, measure, and test a physical prototype (u2). Hidden states are s0 an unverified design, s1 a digitally verified design, and s2 a physically validated prototype. Observations are noisy verification readouts: o0 verification failures, o1 digital checks pass, and o2 physical test confirms, where rule gaps let an unverified design pass digital checks and physical non-determinism makes digitally verified designs fail or pass noisily. Preferences C = (-1.25, 0.05, 1.55) rank o2 above o1 above o0, so survival in physical test is valued well above merely passing rules because real tests grow slower, costlier, and more expert-dependent closer to product. Prior D = (0.56, 0.31, 0.13) starts mostly unverified with meaningful digital progress, and habit E = (0.44, 0.30, 0.26) reflects an AI-coding-style bias toward cheap edit-check loops. Transitions are a rotated loop rather than a simple ladder: CAD edit-check is the early rule-fixing lever and causes churn at the validated frontier, build-measure-test converts digital verification to physical validation but risks regression from non-determinism, and calibrated simulation preserves the validated frontier. This is an illustrative 3x3x3 categorical POMDP, not an empirical design-productivity model.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 14, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=unverified design, s[1]=digitally verified design, s[2]=physically validated prototype', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three verification states', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=verification failures, o[1]=digital checks pass, o[2]=physical test confirms', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=AI edit-and-check CAD loop, u[1]=simulation and world models, u[2]=build/measure/test', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.6000000000000001, 0.34, 0.12], [0.32000000000000006, 0.5, 0.28], [0.08000000000000002, 0.16, 0.6]], 'B': [[[0.30000000000000004, 0.68, 0.7400000000000001], [0.14, 0.08, 0.08], [0.1, 0.06, 0.1]], [[0.6200000000000001, 0.24, 0.18000000000000002], [0.68, 0.54, 0.34], [0.52, 0.3, 0.38]], [[0.08000000000000002, 0.08, 0.08000000000000002], [0.18, 0.38, 0.58], [0.38, 0.64, 0.52]]], 'C': [-1.25, 0.05, 1.55], 'D': [0.56, 0.31, 0.13], 'E': [0.44, 0.3, 0.26]}, 'structured_pomdp': {'matrices': {'A': [[0.6, 0.34, 0.12], [0.32, 0.5, 0.28], [0.08, 0.16, 0.6]], 'B': [[[0.3, 0.14, 0.1], [0.62, 0.68, 0.52], [0.08, 0.18, 0.38]], [[0.68, 0.08, 0.06], [0.24, 0.54, 0.3], [0.08, 0.38, 0.64]], [[0.74, 0.08, 0.1], [0.18, 0.34, 0.38], [0.08, 0.58, 0.52]]], 'C': [-1.25, 0.05, 1.55], 'D': [0.56, 0.31, 0.13], 'E': [0.44, 0.3, 0.26]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.6, 0.34, 0.12], [0.32, 0.5, 0.28], [0.08, 0.16, 0.6]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=unverified design, s[1]=digitally verified design, s[2]=physically validated prototype', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three verification states', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=verification failures, o[1]=digital checks pass, o[2]=physical test confirms', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=AI edit-and-check CAD loop, u[1]=simulation and world models, u[2]=build/measure/test', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.6, 0.34, 0.12], [0.32, 0.5, 0.28], [0.08, 0.16, 0.6]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=unverified design, s[1]=digitally verified design, s[2]=physically validated prototype'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three verification states'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=verification failures, o[1]=digital checks pass, o[2]=physical test confirms'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=AI edit-and-check CAD loop, u[1]=simulation and world models, u[2]=build/measure/test'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=14', 'equations': "# Generative model over the physical-design verification loop:\n#   s_t in {s0 unverified, s1 digitally verified, s2 physically validated}\n#   o_t in {o0 verification failures, o1 digital checks pass, o2 physical test confirms}\n#   u_t in {u0 AI CAD edit-check, u1 simulation/world models, u2 build, measure, test}\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o | s) (rows o, columns s) and\n# B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction under action u:\n#    q(s' | u) = B[u] q(s),  q(o | u) = A q(s' | u) = sum_{s'} A[o, s'] q(s' | u).\n#    CAD edit-check u0 resolves rule failures from s0 but churns validated\n#    designs; build-measure-test u2 converts digital verification into physical\n#    validation from s1 but carries non-deterministic regression at s2; simulation\n#    u1 preserves the validated frontier at s2.\n#\n# 2. Bayesian belief update after observing o_t (having taken u_{t-1}):\n#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )\n#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).\n#    A digital pass from s0 is possible through rule gaps, and a physical failure\n#    from s1 is possible through non-determinism, so both readouts require updating.\n#\n# 3. Pragmatic term, expected utility of physical verification with C substituted:\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -1.25 q(o0 | u) + 0.05 q(o1 | u) + 1.55 q(o2 | u).\n#    A design that survives physical test is valued well above one that only passes digital checks.\n#\n# 4. Epistemic term, expected state information gain about verification stage:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ),\n#    with 0 log 0 = 0. Physical build-test outcomes are noisy but can separate\n#    unverified, digitally verified, and physically validated designs.\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):\n#    neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.\n#    With precision gamma = 16, habit E = (0.44, 0.30, 0.26), and u_t sampled\n#    from the policy posterior:\n#    q(pi = u) ∝ E[u] exp( 16 * neg-EFE(u) ).\n#\n# The structure is designed so an unverified belief favors the CAD loop u0, a\n# digitally verified belief favors build-measure-test u2, and a physically\n# validated belief favors calibrated simulation u1. Exact t=0/t=1 worked values\n# are generated from these committed parameters in evidence/worked_examples/M04.json\n# and the manuscript table, not hand-copied here.", 'source_file': 'model.gnn.md'}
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
