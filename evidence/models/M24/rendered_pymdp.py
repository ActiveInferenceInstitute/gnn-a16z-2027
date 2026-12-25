#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Trust-Moat Investment Game\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Trust-Moat Investment Game\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.7000000000000001, 0.22, 0.06], [0.22000000000000003, 0.64, 0.14], [0.08000000000000002, 0.14, 0.8]]
    B_data = [[[0.88, 0.28, 0.78], [0.62, 0.22, 0.44], [0.54, 0.16, 0.05]], [[0.09, 0.38, 0.18], [0.28, 0.4, 0.44], [0.34, 0.4, 0.26]], [[0.03, 0.34, 0.04], [0.1, 0.38, 0.12], [0.12, 0.44, 0.69]]]
    C_data = [-2.4, 0.2, 2.4]
    D_data = [0.58, 0.26, 0.16]
    E_data = [0.4, 0.32, 0.28]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Trust-Moat Investment Game', 'model_name': 'Trust-Moat Investment Game', 'description': 'A compact categorical Active Inference model of the security-as-moat thesis in "Security is the New Moat". The decision maker is an enterprise software vendor\'s CEO or leadership team choosing among relying on obscurity (u0), investing in security hardening (u1), or competing on features (u2). Hidden state s[0..2] tracks the vendor\'s position: exposed and distrusted (s0), investing in security (s1), or trust moat established (s2), while noisy market and security signals o[0..2] read out a breach or trust loss (o0), hardening visible but unproven (o1), or a trusted protector (o2). The vector C=(-2.4, 0.2, 2.4) ranks a trusted protector above visible but unproven hardening above a breach or trust loss, and D=(0.58, 0.26, 0.16) starts mostly on the exposed state because most systems were historically protected by obscurity. Because customer trust is only inferred indirectly from noisy market signals and attack outcomes, the agent must update its belief about its position and weigh security investment\'s broad informative hardening against feature competition\'s pragmatic leverage of an established moat. Relying on obscurity (u0) is a deliberately dominated illustrative status-quo foil; investment and feature competition are exercised on every seed 0-4 and on the seed-0 rollout (u1=7, u2=9). This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of the security market.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 16, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=exposed and distrusted, s[1]=investing in security, s[2]=trust moat established', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=exposed and distrusted, s'[1]=investing in security, s'[2]=trust moat established", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=breach or trust loss, o[1]=hardening visible but unproven, o[2]=trusted protector', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=rely on obscurity, u[1]=invest in security hardening, u[2]=compete on features', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.7000000000000001, 0.22, 0.06], [0.22000000000000003, 0.64, 0.14], [0.08000000000000002, 0.14, 0.8]], 'B': [[[0.88, 0.28, 0.78], [0.62, 0.22, 0.44], [0.54, 0.16, 0.05]], [[0.09, 0.38, 0.18], [0.28, 0.4, 0.44], [0.34, 0.4, 0.26]], [[0.03, 0.34, 0.04], [0.1, 0.38, 0.12], [0.12, 0.44, 0.69]]], 'C': [-2.4, 0.2, 2.4], 'D': [0.58, 0.26, 0.16], 'E': [0.4, 0.32, 0.28]}, 'structured_pomdp': {'matrices': {'A': [[0.7, 0.22, 0.06], [0.22, 0.64, 0.14], [0.08, 0.14, 0.8]], 'B': [[[0.88, 0.62, 0.54], [0.09, 0.28, 0.34], [0.03, 0.1, 0.12]], [[0.28, 0.22, 0.16], [0.38, 0.4, 0.4], [0.34, 0.38, 0.44]], [[0.78, 0.44, 0.05], [0.18, 0.44, 0.26], [0.04, 0.12, 0.69]]], 'C': [-2.4, 0.2, 2.4], 'D': [0.58, 0.26, 0.16], 'E': [0.4, 0.32, 0.28]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.7, 0.22, 0.06], [0.22, 0.64, 0.14], [0.08, 0.14, 0.8]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=exposed and distrusted, s[1]=investing in security, s[2]=trust moat established', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=exposed and distrusted, s'[1]=investing in security, s'[2]=trust moat established", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=breach or trust loss, o[1]=hardening visible but unproven, o[2]=trusted protector', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=rely on obscurity, u[1]=invest in security hardening, u[2]=compete on features', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.7, 0.22, 0.06], [0.22, 0.64, 0.14], [0.08, 0.14, 0.8]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=exposed and distrusted, s[1]=investing in security, s[2]=trust moat established'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=exposed and distrusted, s'[1]=investing in security, s'[2]=trust moat established"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=breach or trust loss, o[1]=hardening visible but unproven, o[2]=trusted protector'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=rely on obscurity, u[1]=invest in security hardening, u[2]=compete on features'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=16', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).\n# Prediction under action u: q(s') = B[u] q(s), and predicted observation\n# q(o | u) = sum_{s'} A[o, s'] q(s').\n# Bayesian belief update after observing o_t:\n#   q_t(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q_{t-1}(s_{t-1}),\n#   equivalently q_t(s_t) ∝ A[o_t, s_t] * q_pred(s_t); q_0 is initialized from D.\n# Pragmatic value (explicit C substitution):\n#   EU(u) = sum_o q(o | u) C[o] = -2.4 q(o0 | u) + 0.2 q(o1 | u) + 2.4 q(o2 | u).\n# Epistemic value (expected state information gain):\n#   IG(u) = I(S'; O) = sum_{s', o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 convention):\n#   neg-EFE(u) = EU(u) + IG(u).\n# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0 and\n#   E = (0.40, 0.32, 0.28); action u_t ~ q(pi).\n# Worked one-step check at the prior D = (0.58, 0.26, 0.16):\n#   u0: EU = -0.993, IG = 0.155, neg-EFE = -0.838, q(pi = u0) = 0.000\n#   u1: EU = +0.282, IG = 0.324, neg-EFE = +0.606, q(pi = u1) = 1.000\n#   u2: EU = -0.549, IG = 0.263, neg-EFE = -0.287, q(pi = u2) = 0.000\n# Pure-state policy: s0 -> u1 (p = 1.000); s1 -> u1 (p = 1.000); s2 -> u2 (p = 0.9998).\n# Epistemic reading: security investment u1 is IG-maximal at every pure state\n# (0.325 at s0, 0.321 at s1, 0.311 at s2), wins IG on 147/231 simplex-grid beliefs,\n# and has the highest mean IG (0.321 versus 0.288 for u2 and 0.187 for u0). At the\n# prior D its IG (0.324) also exceeds u2 (0.263) and u0 (0.155), so both the\n# pragmatic and epistemic terms favor investment while exposed or hardening.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 16)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Trust-Moat Investment Game'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Trust-Moat Investment Game')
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
