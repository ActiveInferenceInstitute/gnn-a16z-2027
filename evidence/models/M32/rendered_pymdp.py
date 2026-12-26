#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Accountable-Cofounder Escalation\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Accountable-Cofounder Escalation\nDescription:  \n\nState Space:\n  - Hidden States: 6\n  - Observations:  6\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.594, 0.32480000000000003, 0.19799999999999998, 0.0192, 0.050399999999999986, 0.0016], [0.06599999999999999, 0.23520000000000002, 0.102, 0.1408, 0.0696, 0.0384], [0.26999999999999996, 0.20879999999999999, 0.39599999999999996, 0.0816, 0.1848, 0.008], [0.029999999999999992, 0.1512, 0.204, 0.5984, 0.2552, 0.192], [0.036, 0.0464, 0.066, 0.0192, 0.1848, 0.0304], [0.003999999999999999, 0.0336, 0.034, 0.1408, 0.2552, 0.7296]]
    B_data = [[[0.6970000000000001, 0.17680000000000004, 0.348], [0.451, 0.061200000000000004, 0.1276], [0.4675, 0.0624, 0.024], [0.30250000000000005, 0.021599999999999998, 0.0088], [0.068, 0.0312, 0.084], [0.044000000000000004, 0.0108, 0.030800000000000004]], [[0.123, 0.16320000000000004, 0.23199999999999998], [0.369, 0.27880000000000005, 0.45239999999999997], [0.0825, 0.0576, 0.016], [0.24750000000000003, 0.09839999999999999, 0.031200000000000002], [0.012, 0.0288, 0.05600000000000001], [0.036000000000000004, 0.0492, 0.10920000000000002]], [[0.12750000000000003, 0.30160000000000003, 0.168], [0.0825, 0.10439999999999999, 0.06160000000000001], [0.3145, 0.3224, 0.144], [0.20350000000000001, 0.11159999999999999, 0.0528], [0.255, 0.1872, 0.312], [0.165, 0.06480000000000001, 0.1144]], [[0.022500000000000003, 0.27840000000000004, 0.11200000000000002], [0.0675, 0.47559999999999997, 0.21840000000000004], [0.0555, 0.2976, 0.096], [0.1665, 0.5084, 0.1872], [0.045, 0.17279999999999998, 0.20800000000000002], [0.135, 0.2952, 0.4056]], [[0.025500000000000002, 0.04160000000000001, 0.084], [0.0165, 0.014400000000000001, 0.030800000000000004], [0.068, 0.13520000000000001, 0.432], [0.044000000000000004, 0.0468, 0.15839999999999999], [0.527, 0.3016, 0.20400000000000001], [0.341, 0.1044, 0.0748]], [[0.0045000000000000005, 0.038400000000000004, 0.05600000000000001], [0.0135, 0.0656, 0.10920000000000002], [0.012, 0.1248, 0.288], [0.036000000000000004, 0.2132, 0.5616], [0.093, 0.2784, 0.136], [0.279, 0.47559999999999997, 0.26520000000000005]]]
    C_data = [-3.4, -1.5999999999999999, -0.6, 1.2000000000000002, 1.0, 2.8]
    D_data = [0.44639999999999996, 0.1736, 0.18, 0.07, 0.0936, 0.0364]
    E_data = [0.58, 0.28, 0.14]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Accountable-Cofounder Escalation', 'model_name': 'Accountable-Cofounder Escalation', 'description': 'An illustrative factored categorical POMDP of the skin-in-the-game argument in “Your agents don’t have skin in the game”, where a solo founder chooses among asking an AI agent (u0), consulting an accountable counterpart (u1), and binding shared stakes (u2). Two state factors track accountability regime s_accountability (Unchecked assumption, Accountable challenge, Shared commitment) and candor/room to disagree s_candor (Guarded/avoidant, Candid/room to disagree), giving six joint states. Two observation modalities separate feedback signal type o_feedback (stake-free agreement/avoidance, trusted objection, shared decision with stakes) from stake visibility o_stake (invisible/agent-only vs real stake visible), giving six joint outcomes. C_feedback=(-2.4, 0.4, 2.0), C_stake=(-1.0, 0.8), D_accountability=(0.62, 0.25, 0.13), D_candor=(0.72, 0.28), and E=(0.58, 0.28, 0.14) encode stakes, starting point, and habit. Agent challenges can imitate objections while hiding stake, consulting builds candor, and binding converts challenge to shared commitment but erodes under repetition; this is an illustrative factored categorical POMDP, not an empirical forecast.', 'gnn_section': 'ActInfFactored', 'model_parameters': {'num_hidden_states': 6, 'num_obs': 6, 'num_actions': 3, 'num_factors': 2, 'num_modalities': 2, 'num_control_factors': 1, 'b_tensor_order_accountability': 'action_next_state_previous_state', 'b_tensor_order_candor': 'action_next_state_previous_state', 'num_timesteps': 10, 'gamma': 16.0, 'b_tensor_order': 'next_state_previous_state_action', 'num_state_factors': 2, 'state_factors': [{'name': 's_accountability', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_candor', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_feedback', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_stake', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.594, 0.32480000000000003, 0.19799999999999998, 0.0192, 0.050399999999999986, 0.0016], [0.06599999999999999, 0.23520000000000002, 0.102, 0.1408, 0.0696, 0.0384], [0.26999999999999996, 0.20879999999999999, 0.39599999999999996, 0.0816, 0.1848, 0.008], [0.029999999999999992, 0.1512, 0.204, 0.5984, 0.2552, 0.192], [0.036, 0.0464, 0.066, 0.0192, 0.1848, 0.0304], [0.003999999999999999, 0.0336, 0.034, 0.1408, 0.2552, 0.7296]], 'B': [[[0.6970000000000001, 0.17680000000000004, 0.348], [0.451, 0.061200000000000004, 0.1276], [0.4675, 0.0624, 0.024], [0.30250000000000005, 0.021599999999999998, 0.0088], [0.068, 0.0312, 0.084], [0.044000000000000004, 0.0108, 0.030800000000000004]], [[0.123, 0.16320000000000004, 0.23199999999999998], [0.369, 0.27880000000000005, 0.45239999999999997], [0.0825, 0.0576, 0.016], [0.24750000000000003, 0.09839999999999999, 0.031200000000000002], [0.012, 0.0288, 0.05600000000000001], [0.036000000000000004, 0.0492, 0.10920000000000002]], [[0.12750000000000003, 0.30160000000000003, 0.168], [0.0825, 0.10439999999999999, 0.06160000000000001], [0.3145, 0.3224, 0.144], [0.20350000000000001, 0.11159999999999999, 0.0528], [0.255, 0.1872, 0.312], [0.165, 0.06480000000000001, 0.1144]], [[0.022500000000000003, 0.27840000000000004, 0.11200000000000002], [0.0675, 0.47559999999999997, 0.21840000000000004], [0.0555, 0.2976, 0.096], [0.1665, 0.5084, 0.1872], [0.045, 0.17279999999999998, 0.20800000000000002], [0.135, 0.2952, 0.4056]], [[0.025500000000000002, 0.04160000000000001, 0.084], [0.0165, 0.014400000000000001, 0.030800000000000004], [0.068, 0.13520000000000001, 0.432], [0.044000000000000004, 0.0468, 0.15839999999999999], [0.527, 0.3016, 0.20400000000000001], [0.341, 0.1044, 0.0748]], [[0.0045000000000000005, 0.038400000000000004, 0.05600000000000001], [0.0135, 0.0656, 0.10920000000000002], [0.012, 0.1248, 0.288], [0.036000000000000004, 0.2132, 0.5616], [0.093, 0.2784, 0.136], [0.279, 0.47559999999999997, 0.26520000000000005]]], 'C': [-3.4, -1.5999999999999999, -0.6, 1.2000000000000002, 1.0, 2.8], 'D': [0.44639999999999996, 0.1736, 0.18, 0.07, 0.0936, 0.0364], 'E': [0.58, 0.28, 0.14]}, 'structured_pomdp': {'matrices': {'A_feedback': [[[0.66, 0.56], [0.3, 0.16], [0.12, 0.04]], [[0.3, 0.36], [0.6, 0.68], [0.44, 0.2]], [[0.04, 0.08], [0.1, 0.16], [0.44, 0.76]]], 'A_stake': [[[0.9, 0.58], [0.66, 0.12], [0.42, 0.04]], [[0.1, 0.42], [0.34, 0.88], [0.58, 0.96]]], 'B_accountability': [[[0.82, 0.55, 0.08], [0.15, 0.37, 0.3], [0.03, 0.08, 0.62]], [[0.34, 0.12, 0.06], [0.58, 0.62, 0.36], [0.08, 0.26, 0.58]], [[0.58, 0.04, 0.14], [0.28, 0.24, 0.52], [0.14, 0.72, 0.34]]], 'B_candor': [[[0.85, 0.55], [0.15, 0.45]], [[0.52, 0.18], [0.48, 0.82]], [[0.6, 0.22], [0.4, 0.78]]], 'C_feedback': [-2.4, 0.4, 2.0], 'C_stake': [-1.0, 0.8], 'D_accountability': [0.62, 0.25, 0.13], 'D_candor': [0.72, 0.28], 'E': [0.58, 0.28, 0.14]}, 'matrix_provenance': {'A_feedback': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_stake': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_accountability': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': True, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_candor': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_feedback': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_stake': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_accountability': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_candor': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_feedback', 'A_stake'], 'shape': [6, 6], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.594, 0.32480000000000003, 0.19799999999999998, 0.0192, 0.0504, 0.0016], [0.06599999999999999, 0.23520000000000002, 0.102, 0.1408, 0.06960000000000001, 0.0384], [0.26999999999999996, 0.20879999999999999, 0.39599999999999996, 0.0816, 0.18480000000000002, 0.008], [0.029999999999999992, 0.1512, 0.204, 0.5984, 0.25520000000000004, 0.192], [0.036, 0.0464, 0.066, 0.0192, 0.18480000000000002, 0.0304], [0.003999999999999999, 0.0336, 0.034, 0.1408, 0.25520000000000004, 0.7296]]}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_accountability', 'B_candor'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_feedback', 'C_stake'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_accountability', 'D_candor'], 'shape': [6], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.44639999999999985, 0.17359999999999998, 0.17999999999999997, 0.06999999999999999, 0.09359999999999999, 0.036399999999999995]}}, 'state_factors': [{'name': 's_accountability', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_candor', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_feedback', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_stake', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'adapter_notes': []}, 'matrix_provenance': {'A_feedback': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_stake': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_accountability': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': True, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_candor': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_feedback': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_stake': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_accountability': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_candor': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_feedback', 'A_stake'], 'shape': [6, 6], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.594, 0.32480000000000003, 0.19799999999999998, 0.0192, 0.0504, 0.0016], [0.06599999999999999, 0.23520000000000002, 0.102, 0.1408, 0.06960000000000001, 0.0384], [0.26999999999999996, 0.20879999999999999, 0.39599999999999996, 0.0816, 0.18480000000000002, 0.008], [0.029999999999999992, 0.1512, 0.204, 0.5984, 0.25520000000000004, 0.192], [0.036, 0.0464, 0.066, 0.0192, 0.18480000000000002, 0.0304], [0.003999999999999999, 0.0336, 0.034, 0.1408, 0.25520000000000004, 0.7296]]}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_accountability', 'B_candor'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_feedback', 'C_stake'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_accountability', 'D_candor'], 'shape': [6], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.44639999999999985, 0.17359999999999998, 0.17999999999999997, 0.06999999999999999, 0.09359999999999999, 0.036399999999999995]}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's_accountability', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 's_candor', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'o_feedback', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 'o_stake', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'u', 'dimensions': [3, 1], 'type': 'float', 'comment': None}], 'connections': [{'source': 'D_accountability', 'relation': '>', 'target': 's_accountability'}, {'source': 'D_candor', 'relation': '>', 'target': 's_candor'}, {'source': '(s_accountability,u)', 'relation': '>', 'target': 'B_accountability'}, {'source': '(s_candor,u)', 'relation': '>', 'target': 'B_candor'}, {'source': '(s_accountability,s_candor)', 'relation': '>', 'target': 'A_feedback'}, {'source': 'A_feedback', 'relation': '>', 'target': 'o_feedback'}, {'source': 'C_feedback', 'relation': '>', 'target': 'o_feedback'}, {'source': '(s_accountability,s_candor)', 'relation': '>', 'target': 'A_stake'}, {'source': 'A_stake', 'relation': '>', 'target': 'o_stake'}, {'source': 'C_stake', 'relation': '>', 'target': 'o_stake'}, {'source': 'B_accountability', 'relation': '>', 'target': 's_accountability'}, {'source': 'B_candor', 'relation': '>', 'target': 's_candor'}], 'ontology_mapping': {'s_accountability': 'HiddenStateFactor0', 's_candor': 'HiddenStateFactor1', 'o_feedback': 'ObservationModality0', 'o_stake': 'ObservationModality1', 'u': 'Action', 'A_feedback': 'LikelihoodMatrixModality0', 'A_stake': 'LikelihoodMatrixModality1', 'B_accountability': 'TransitionMatrixFactor0', 'B_candor': 'TransitionMatrixFactor1', 'C_feedback': 'PreferenceModality0', 'C_stake': 'PreferenceModality1', 'D_accountability': 'PriorFactor0', 'D_candor': 'PriorFactor1', 'E': 'Habit'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=10', 'equations': "# Factored categorical POMDP for Accountable-Cofounder Escalation:\n# Joint hidden state s = (s_accountability, s_candor) with cardinalities 3 x 2 = 6;\n# joint observation o = (o_feedback, o_stake) with cardinalities 3 x 2 = 6.\n# Likelihood factorizes across modalities:\n#   P(o | s) = A_feedback[o_feedback | s_accountability, s_candor] * A_stake[o_stake | s_accountability, s_candor]\n# Transition factorizes across state factors:\n#   P(s' | s, u) = B_accountability[s_accountability' | s_accountability, u] * B_candor[s_candor' | s_candor, u]\n# Preference sums across modalities:\n#   C(o) = C_feedback[o_feedback] + C_stake[o_stake] = (-2.40,0.40,2.00)[feedback] + (-1.00,0.80)[stake].\n# Belief update after observation o_t and previous action u_{t-1}:\n#   q(s_t) propto [prod_m A_m[o_{m,t} | s_t]] * sum_{s_{t-1}} [prod_f B_f[s_{f,t} | s_{f,t-1}, u_{t-1}]] q(s_{t-1}).\n# Expected utility, state information gain, and one-step policy posterior:\n#   EU(u) = sum_o q(o | u) C(o);  IG(u) = I(S'; O | u);\n#   neg-EFE(u) = EU(u) + IG(u);  q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)).\n#\n# Here u0 ask-agent preserves shared commitment (0.62) inside accountability but rationalizes unchecked states (0.82) and erodes candor (0.55); u1 consult surfaces objection (0.58 from unchecked) and builds candor (0.48); u2 bind converts challenge to commitment (0.72) while over-binding erodes commitment (0.52 to challenge) and candor (0.22 to guarded). Because s_candor is separate from s_accountability, formal commitment without room to disagree remains distinguishable from candid shared consequences, and o_stake separates agent-only noise from real skin in the game.\n#\n# Exact t=0 policy values and t=1 belief updates are generated from these committed factorized\n# matrices in evidence/worked_examples/M32.json and the manuscript table; they are\n# not hand-copied here.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 10)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Accountable-Cofounder Escalation'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Accountable-Cofounder Escalation')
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
