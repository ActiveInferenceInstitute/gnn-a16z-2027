#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Traction-First Seed Screen\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Traction-First Seed Screen\nDescription:  \n\nState Space:\n  - Hidden States: 6\n  - Observations:  6\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.57, 0.44, 0.17200000000000001, 0.0432, 0.048, 0.004], [0.03, 0.06, 0.028000000000000004, 0.016800000000000002, 0.11199999999999999, 0.046000000000000006], [0.323, 0.3696, 0.5676, 0.6048, 0.10200000000000001, 0.0152], [0.017, 0.050399999999999986, 0.09240000000000001, 0.23520000000000005, 0.238, 0.1748], [0.056999999999999995, 0.0704, 0.12040000000000001, 0.07200000000000001, 0.15, 0.0608], [0.003, 0.0096, 0.019600000000000003, 0.028000000000000008, 0.35, 0.6992]]
    B_data = [[[0.7051999999999999, 0.068, 0.4759999999999999], [0.39559999999999995, 0.028000000000000004, 0.2856], [0.44279999999999997, 0.0204, 0.034999999999999996], [0.24840000000000004, 0.008400000000000001, 0.021], [0.2788, 0.027200000000000002, 0.055999999999999994], [0.1564, 0.011200000000000002, 0.0336]], [[0.1548, 0.132, 0.204], [0.4644, 0.17200000000000001, 0.3944], [0.0972, 0.0396, 0.015], [0.2916, 0.05159999999999999, 0.028999999999999998], [0.061200000000000004, 0.05280000000000001, 0.024], [0.1836, 0.0688, 0.0464]], [[0.09019999999999999, 0.21760000000000002, 0.154], [0.05059999999999999, 0.08960000000000001, 0.0924], [0.29519999999999996, 0.19720000000000004, 0.154], [0.1656, 0.08120000000000002, 0.0924], [0.3772, 0.1496, 0.322], [0.2116, 0.06160000000000001, 0.1932]], [[0.019799999999999998, 0.42240000000000005, 0.066], [0.059399999999999994, 0.5504, 0.1276], [0.0648, 0.3828000000000001, 0.066], [0.19440000000000002, 0.4988, 0.1276], [0.0828, 0.2904, 0.138], [0.24840000000000004, 0.3784, 0.2668]], [[0.024599999999999997, 0.054400000000000004, 0.06999999999999999], [0.013799999999999998, 0.022400000000000003, 0.042], [0.082, 0.12240000000000002, 0.511], [0.046000000000000006, 0.0504, 0.3066], [0.164, 0.1632, 0.322], [0.09200000000000001, 0.06720000000000001, 0.1932]], [[0.005399999999999999, 0.10560000000000001, 0.029999999999999995], [0.0162, 0.1376, 0.05799999999999999], [0.018, 0.23760000000000003, 0.219], [0.054000000000000006, 0.30960000000000004, 0.42339999999999994], [0.036, 0.3168, 0.138], [0.10800000000000001, 0.4128, 0.2668]]]
    C_data = [-2.7, -1.1, -0.19999999999999996, 1.4, 1.7, 3.3]
    D_data = [0.5928, 0.16720000000000002, 0.12480000000000001, 0.0352, 0.062400000000000004, 0.0176]
    E_data = [0.64, 0.24, 0.12]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Traction-First Seed Screen', 'model_name': 'Traction-First Seed Screen', 'description': 'An illustrative factored categorical POMDP of the traction-first screening thesis in “Revenue is the new pre-seed”, where a seed investor’s screening agent chooses proxy screening (u0), traction verification (u1), or commitment to a meeting or early check (u2). State factors separate screening basis s_screen (Unverified proxy match, Verified traction, Traction-backed commitment) from diligence depth s_diligence (Thin diligence, Deep system-level diligence), giving six joint states. Observation modalities separate screening signal o_signal (proxy-only, verified traction numbers, traction-backed meeting/check) from founder identity visibility o_identity (anonymous vs founder name revealed), giving six joint observations. C_signal=(-2.0, 0.5, 2.4), C_identity=(-0.7, 0.9), D_screen=(0.76, 0.16, 0.08), D_diligence=(0.78, 0.22), and E=(0.64, 0.24, 0.12) encode stakes, start, and habit. Proxy matches can fake traction and hide founder names, verification dips into systems to deepen diligence, and repeated commitments erode without fresh verification; this is an illustrative factored categorical POMDP, not an empirical forecast or investment model.', 'gnn_section': 'ActInfFactored', 'model_parameters': {'num_hidden_states': 6, 'num_obs': 6, 'num_actions': 3, 'num_factors': 2, 'num_modalities': 2, 'num_control_factors': 1, 'b_tensor_order_screen': 'action_next_state_previous_state', 'b_tensor_order_diligence': 'action_next_state_previous_state', 'num_timesteps': 14, 'gamma': 16.0, 'b_tensor_order': 'next_state_previous_state_action', 'num_state_factors': 2, 'state_factors': [{'name': 's_screen', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_diligence', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_signal', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_identity', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.57, 0.44, 0.17200000000000001, 0.0432, 0.048, 0.004], [0.03, 0.06, 0.028000000000000004, 0.016800000000000002, 0.11199999999999999, 0.046000000000000006], [0.323, 0.3696, 0.5676, 0.6048, 0.10200000000000001, 0.0152], [0.017, 0.050399999999999986, 0.09240000000000001, 0.23520000000000005, 0.238, 0.1748], [0.056999999999999995, 0.0704, 0.12040000000000001, 0.07200000000000001, 0.15, 0.0608], [0.003, 0.0096, 0.019600000000000003, 0.028000000000000008, 0.35, 0.6992]], 'B': [[[0.7051999999999999, 0.068, 0.4759999999999999], [0.39559999999999995, 0.028000000000000004, 0.2856], [0.44279999999999997, 0.0204, 0.034999999999999996], [0.24840000000000004, 0.008400000000000001, 0.021], [0.2788, 0.027200000000000002, 0.055999999999999994], [0.1564, 0.011200000000000002, 0.0336]], [[0.1548, 0.132, 0.204], [0.4644, 0.17200000000000001, 0.3944], [0.0972, 0.0396, 0.015], [0.2916, 0.05159999999999999, 0.028999999999999998], [0.061200000000000004, 0.05280000000000001, 0.024], [0.1836, 0.0688, 0.0464]], [[0.09019999999999999, 0.21760000000000002, 0.154], [0.05059999999999999, 0.08960000000000001, 0.0924], [0.29519999999999996, 0.19720000000000004, 0.154], [0.1656, 0.08120000000000002, 0.0924], [0.3772, 0.1496, 0.322], [0.2116, 0.06160000000000001, 0.1932]], [[0.019799999999999998, 0.42240000000000005, 0.066], [0.059399999999999994, 0.5504, 0.1276], [0.0648, 0.3828000000000001, 0.066], [0.19440000000000002, 0.4988, 0.1276], [0.0828, 0.2904, 0.138], [0.24840000000000004, 0.3784, 0.2668]], [[0.024599999999999997, 0.054400000000000004, 0.06999999999999999], [0.013799999999999998, 0.022400000000000003, 0.042], [0.082, 0.12240000000000002, 0.511], [0.046000000000000006, 0.0504, 0.3066], [0.164, 0.1632, 0.322], [0.09200000000000001, 0.06720000000000001, 0.1932]], [[0.005399999999999999, 0.10560000000000001, 0.029999999999999995], [0.0162, 0.1376, 0.05799999999999999], [0.018, 0.23760000000000003, 0.219], [0.054000000000000006, 0.30960000000000004, 0.42339999999999994], [0.036, 0.3168, 0.138], [0.10800000000000001, 0.4128, 0.2668]]], 'C': [-2.7, -1.1, -0.19999999999999996, 1.4, 1.7, 3.3], 'D': [0.5928, 0.16720000000000002, 0.12480000000000001, 0.0352, 0.062400000000000004, 0.0176], 'E': [0.64, 0.24, 0.12]}, 'structured_pomdp': {'matrices': {'A_signal': [[[0.6, 0.5], [0.2, 0.06], [0.16, 0.05]], [[0.34, 0.42], [0.66, 0.84], [0.34, 0.19]], [[0.06, 0.08], [0.14, 0.1], [0.5, 0.76]]], 'A_identity': [[[0.95, 0.88], [0.86, 0.72], [0.3, 0.08]], [[0.05, 0.12], [0.14, 0.28], [0.7, 0.92]]], 'B_screen': [[[0.86, 0.54, 0.34], [0.11, 0.36, 0.46], [0.03, 0.1, 0.2]], [[0.2, 0.06, 0.08], [0.64, 0.58, 0.44], [0.16, 0.36, 0.48]], [[0.68, 0.05, 0.08], [0.22, 0.22, 0.46], [0.1, 0.73, 0.46]]], 'B_diligence': [[[0.82, 0.46], [0.18, 0.54]], [[0.34, 0.14], [0.66, 0.86]], [[0.7, 0.42], [0.3, 0.58]]], 'C_signal': [-2.0, 0.5, 2.4], 'C_identity': [-0.7, 0.9], 'D_screen': [0.76, 0.16, 0.08], 'D_diligence': [0.78, 0.22], 'E': [0.64, 0.24, 0.12]}, 'matrix_provenance': {'A_signal': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_identity': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_screen': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': True, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_diligence': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_signal': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_identity': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_screen': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_diligence': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_identity', 'A_signal'], 'shape': [6, 6], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.57, 0.44, 0.172, 0.043199999999999995, 0.048, 0.004], [0.03, 0.06, 0.027999999999999997, 0.0168, 0.11199999999999999, 0.046000000000000006], [0.323, 0.3696, 0.5675999999999999, 0.6047999999999999, 0.10200000000000001, 0.0152], [0.017, 0.050399999999999986, 0.0924, 0.2352, 0.238, 0.1748], [0.056999999999999995, 0.0704, 0.12039999999999998, 0.072, 0.15, 0.0608], [0.003, 0.0096, 0.0196, 0.028, 0.35, 0.6992]]}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_diligence', 'B_screen'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_identity', 'C_signal'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_diligence', 'D_screen'], 'shape': [6], 'derived': True}}, 'state_factors': [{'name': 's_screen', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_diligence', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_signal', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_identity', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'adapter_notes': []}, 'matrix_provenance': {'A_signal': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_identity': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_screen': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': True, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_diligence': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_signal': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_identity': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_screen': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_diligence': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_identity', 'A_signal'], 'shape': [6, 6], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.57, 0.44, 0.172, 0.043199999999999995, 0.048, 0.004], [0.03, 0.06, 0.027999999999999997, 0.0168, 0.11199999999999999, 0.046000000000000006], [0.323, 0.3696, 0.5675999999999999, 0.6047999999999999, 0.10200000000000001, 0.0152], [0.017, 0.050399999999999986, 0.0924, 0.2352, 0.238, 0.1748], [0.056999999999999995, 0.0704, 0.12039999999999998, 0.072, 0.15, 0.0608], [0.003, 0.0096, 0.0196, 0.028, 0.35, 0.6992]]}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_diligence', 'B_screen'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_identity', 'C_signal'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_diligence', 'D_screen'], 'shape': [6], 'derived': True}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's_screen', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 's_diligence', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'o_signal', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 'o_identity', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'u', 'dimensions': [3, 1], 'type': 'float', 'comment': None}], 'connections': [{'source': 'D_screen', 'relation': '>', 'target': 's_screen'}, {'source': 'D_diligence', 'relation': '>', 'target': 's_diligence'}, {'source': '(s_screen,u)', 'relation': '>', 'target': 'B_screen'}, {'source': '(s_diligence,u)', 'relation': '>', 'target': 'B_diligence'}, {'source': '(s_screen,s_diligence)', 'relation': '>', 'target': 'A_signal'}, {'source': 'A_signal', 'relation': '>', 'target': 'o_signal'}, {'source': 'C_signal', 'relation': '>', 'target': 'o_signal'}, {'source': '(s_screen,s_diligence)', 'relation': '>', 'target': 'A_identity'}, {'source': 'A_identity', 'relation': '>', 'target': 'o_identity'}, {'source': 'C_identity', 'relation': '>', 'target': 'o_identity'}, {'source': 'B_screen', 'relation': '>', 'target': 's_screen'}, {'source': 'B_diligence', 'relation': '>', 'target': 's_diligence'}], 'ontology_mapping': {'s_screen': 'HiddenStateFactor0', 's_diligence': 'HiddenStateFactor1', 'o_signal': 'ObservationModality0', 'o_identity': 'ObservationModality1', 'u': 'Action', 'A_signal': 'LikelihoodMatrixModality0', 'A_identity': 'LikelihoodMatrixModality1', 'B_screen': 'TransitionMatrixFactor0', 'B_diligence': 'TransitionMatrixFactor1', 'C_signal': 'PreferenceModality0', 'C_identity': 'PreferenceModality1', 'D_screen': 'PriorFactor0', 'D_diligence': 'PriorFactor1', 'E': 'Habit'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=14', 'equations': "# Factored categorical POMDP for Traction-First Seed Screen:\n# Joint hidden state s = (s_screen, s_diligence) with cardinalities 3 x 2 = 6;\n# joint observation o = (o_signal, o_identity) with cardinalities 3 x 2 = 6.\n# Likelihood factorizes across modalities:\n#   P(o | s) = A_signal[o_signal | s_screen, s_diligence] * A_identity[o_identity | s_screen, s_diligence]\n# Transition factorizes across state factors:\n#   P(s' | s, u) = B_screen[s_screen' | s_screen, u] * B_diligence[s_diligence' | s_diligence, u]\n# Preference sums across modalities:\n#   C(o) = C_signal[o_signal] + C_identity[o_identity] = (-2.00,0.50,2.40)[signal] + (-0.70,0.90)[identity].\n# Belief update after observation o_t and previous action u_{t-1}:\n#   q(s_t) propto [prod_m A_m[o_{m,t} | s_t]] * sum_{s_{t-1}} [prod_f B_f[s_{f,t} | s_{f,t-1}, u_{t-1}]] q(s_{t-1}).\n# Expected utility, state information gain, and one-step policy posterior:\n#   EU(u) = sum_o q(o | u) C(o);  IG(u) = I(S'; O | u);\n#   neg-EFE(u) = EU(u) + IG(u);  q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)).\n#\n# Proxy screening (u0) is legacy opacity: it keeps proxy matches unverified (0.86) and regresses traction and commitment while keeping diligence thin (0.82). Verifying traction (u1) converts proxy matches (0.64 to traction) and connects systems (0.66 thin→deep), making verified traction read sharply (A_signal 0.84 at traction+deep) while commitment still retains some commitment (0.48). Committing (u2) converts verified traction to commitment (0.73) and reveals founder identity (A_identity 0.70/0.92) but stalls from proxies (0.68), erodes under repetition, and decays diligence. Proxy matches emit pseudo-traction noise 0.34/0.42 and stay anonymous, so screening basis and diligence depth must be inferred jointly.\n#\n# Exact t=0 policy values and t=1 belief updates are generated from these committed factorized\n# matrices in evidence/worked_examples/M34.json and the manuscript table; they are\n# not hand-copied here.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 14)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Traction-First Seed Screen'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Traction-First Seed Screen')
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
