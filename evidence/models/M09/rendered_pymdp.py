#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Coordination-Aware Change Agent\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Coordination-Aware Change Agent\nDescription:  \n\nState Space:\n  - Hidden States: 6\n  - Observations:  6\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.6192, 0.3808000000000001, 0.17, 0.0468, 0.1092, 0.0072], [0.1008, 0.17920000000000003, 0.17, 0.13319999999999999, 0.1508, 0.0528], [0.2064, 0.24480000000000002, 0.26, 0.11960000000000001, 0.1512, 0.024], [0.033600000000000005, 0.1152, 0.26, 0.34040000000000004, 0.20879999999999999, 0.17600000000000002], [0.0344, 0.054400000000000004, 0.07, 0.0936, 0.1596, 0.08879999999999999], [0.005600000000000001, 0.0256, 0.07, 0.26639999999999997, 0.22039999999999998, 0.6512]]
    B_data = [[[0.08639999999999999, 0.2808, 0.33640000000000003], [0.0528, 0.0624, 0.174], [0.036, 0.0432, 0.0696], [0.022000000000000002, 0.0096, 0.036], [0.0504, 0.09720000000000001, 0.0464], [0.030800000000000004, 0.021599999999999998, 0.024]], [[0.1536, 0.23919999999999997, 0.2436], [0.1872, 0.4576, 0.4059999999999999], [0.064, 0.0368, 0.05039999999999999], [0.07800000000000001, 0.0704, 0.08399999999999999], [0.08960000000000001, 0.0828, 0.0336], [0.10920000000000002, 0.15839999999999999, 0.055999999999999994]], [[0.19440000000000002, 0.20519999999999997, 0.15080000000000002], [0.1188, 0.0456, 0.078], [0.1512, 0.1836, 0.1856], [0.0924, 0.0408, 0.096], [0.1368, 0.19440000000000002, 0.11599999999999999], [0.08360000000000001, 0.043199999999999995, 0.06]], [[0.3456, 0.17479999999999998, 0.10920000000000002], [0.4212, 0.33440000000000003, 0.182], [0.2688, 0.1564, 0.1344], [0.3276, 0.2992, 0.22399999999999998], [0.2432, 0.1656, 0.084], [0.2964, 0.31679999999999997, 0.13999999999999999]], [[0.07919999999999999, 0.05399999999999999, 0.09280000000000001], [0.0484, 0.012, 0.047999999999999994], [0.17279999999999998, 0.3132, 0.32480000000000003], [0.1056, 0.0696, 0.168], [0.17279999999999998, 0.24840000000000004, 0.41759999999999997], [0.1056, 0.0552, 0.216]], [[0.1408, 0.046, 0.06720000000000001], [0.1716, 0.08800000000000001, 0.11199999999999997], [0.3072, 0.2668, 0.23520000000000002], [0.3744, 0.5104, 0.392], [0.3072, 0.2116, 0.3024], [0.3744, 0.4048, 0.504]]]
    C_data = [-2.7, -1.8000000000000003, -0.35, 0.55, 1.85, 2.75]
    D_data = [0.432, 0.168, 0.1872, 0.0728, 0.1008, 0.039200000000000006]
    E_data = [0.38, 0.42, 0.2]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Coordination-Aware Change Agent', 'model_name': 'Coordination-Aware Change Agent', 'description': "A factored categorical Active Inference model of Anish Acharya's thesis that human coordination becomes a model capability, in which the decision maker is an enterprise change agent pursuing a long-horizon reorganization. State factor s_coordination has levels blocked, human_brokered, and diffusing, coupled with incentive factor s_incentive (misaligned/aligned) so adoption can fail even when meetings happen. Observation modality o_progress reports stalled, responsive, or adopting signals while o_access reports denied or granted authority/access across all state combinations; responsive meetings are deliberately weak evidence and diffusing organizations can still produce stalled readouts when credit disputes reopen. Actions are u[0] Phone authority (comp-plan and access escalation), u[1] Build coalition (access requests and meetings), and u[2] Swarm diffusion (parallel outreach). Log-preferences C_progress = (-2.2, 0.15, 2.35) and C_access = (-0.5, 0.4) reward aligned adoption plus granted access, while prior D_coordination = (0.60, 0.26, 0.14), D_incentive = (0.72, 0.28), and habit E = (0.38, 0.42, 0.20) start mostly blocked and misaligned with a preference for familiar coalition meetings; this is an illustrative factored categorical POMDP, not an empirical forecast.", 'gnn_section': 'ActInfFactored', 'model_parameters': {'num_hidden_states': 6, 'num_obs': 6, 'num_actions': 3, 'num_factors': 2, 'num_modalities': 2, 'num_control_factors': 1, 'b_tensor_order_coordination': 'action_next_state_previous_state', 'b_tensor_order_incentive': 'action_next_state_previous_state', 'num_timesteps': 12, 'gamma': 16.0, 'b_tensor_order': 'next_state_previous_state_action', 'num_state_factors': 2, 'state_factors': [{'name': 's_coordination', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_incentive', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_progress', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_access', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.6192, 0.3808000000000001, 0.17, 0.0468, 0.1092, 0.0072], [0.1008, 0.17920000000000003, 0.17, 0.13319999999999999, 0.1508, 0.0528], [0.2064, 0.24480000000000002, 0.26, 0.11960000000000001, 0.1512, 0.024], [0.033600000000000005, 0.1152, 0.26, 0.34040000000000004, 0.20879999999999999, 0.17600000000000002], [0.0344, 0.054400000000000004, 0.07, 0.0936, 0.1596, 0.08879999999999999], [0.005600000000000001, 0.0256, 0.07, 0.26639999999999997, 0.22039999999999998, 0.6512]], 'B': [[[0.08639999999999999, 0.2808, 0.33640000000000003], [0.0528, 0.0624, 0.174], [0.036, 0.0432, 0.0696], [0.022000000000000002, 0.0096, 0.036], [0.0504, 0.09720000000000001, 0.0464], [0.030800000000000004, 0.021599999999999998, 0.024]], [[0.1536, 0.23919999999999997, 0.2436], [0.1872, 0.4576, 0.4059999999999999], [0.064, 0.0368, 0.05039999999999999], [0.07800000000000001, 0.0704, 0.08399999999999999], [0.08960000000000001, 0.0828, 0.0336], [0.10920000000000002, 0.15839999999999999, 0.055999999999999994]], [[0.19440000000000002, 0.20519999999999997, 0.15080000000000002], [0.1188, 0.0456, 0.078], [0.1512, 0.1836, 0.1856], [0.0924, 0.0408, 0.096], [0.1368, 0.19440000000000002, 0.11599999999999999], [0.08360000000000001, 0.043199999999999995, 0.06]], [[0.3456, 0.17479999999999998, 0.10920000000000002], [0.4212, 0.33440000000000003, 0.182], [0.2688, 0.1564, 0.1344], [0.3276, 0.2992, 0.22399999999999998], [0.2432, 0.1656, 0.084], [0.2964, 0.31679999999999997, 0.13999999999999999]], [[0.07919999999999999, 0.05399999999999999, 0.09280000000000001], [0.0484, 0.012, 0.047999999999999994], [0.17279999999999998, 0.3132, 0.32480000000000003], [0.1056, 0.0696, 0.168], [0.17279999999999998, 0.24840000000000004, 0.41759999999999997], [0.1056, 0.0552, 0.216]], [[0.1408, 0.046, 0.06720000000000001], [0.1716, 0.08800000000000001, 0.11199999999999997], [0.3072, 0.2668, 0.23520000000000002], [0.3744, 0.5104, 0.392], [0.3072, 0.2116, 0.3024], [0.3744, 0.4048, 0.504]]], 'C': [-2.7, -1.8000000000000003, -0.35, 0.55, 1.85, 2.75], 'D': [0.432, 0.168, 0.1872, 0.0728, 0.1008, 0.039200000000000006], 'E': [0.38, 0.42, 0.2]}, 'structured_pomdp': {'matrices': {'A_progress': [[[0.72, 0.56], [0.34, 0.18], [0.26, 0.06]], [[0.24, 0.36], [0.52, 0.46], [0.36, 0.2]], [[0.04, 0.08], [0.14, 0.36], [0.38, 0.74]]], 'A_access': [[[0.86, 0.68], [0.5, 0.26], [0.42, 0.12]], [[0.14, 0.32], [0.5, 0.74], [0.58, 0.88]]], 'B_coordination': [[[0.24, 0.1, 0.14], [0.54, 0.42, 0.38], [0.22, 0.48, 0.48]], [[0.52, 0.08, 0.18], [0.38, 0.34, 0.36], [0.1, 0.58, 0.46]], [[0.58, 0.12, 0.08], [0.26, 0.32, 0.2], [0.16, 0.56, 0.72]]], 'B_incentive': [[[0.36, 0.22], [0.64, 0.78]], [[0.54, 0.12], [0.46, 0.88]], [[0.58, 0.3], [0.42, 0.7]]], 'C_progress': [-2.2, 0.15, 2.35], 'C_access': [-0.5, 0.4], 'D_coordination': [0.6, 0.26, 0.14], 'D_incentive': [0.72, 0.28], 'E': [0.38, 0.42, 0.2]}, 'matrix_provenance': {'A_progress': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_access': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_coordination': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_incentive': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_progress': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_access': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_coordination': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_incentive': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_access', 'A_progress'], 'shape': [6, 6], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.6192, 0.3808000000000001, 0.16999999999999998, 0.0468, 0.1092, 0.0072], [0.1008, 0.17920000000000003, 0.16999999999999998, 0.13319999999999999, 0.1508, 0.0528], [0.2064, 0.24480000000000002, 0.25999999999999995, 0.11960000000000001, 0.1512, 0.024], [0.033600000000000005, 0.1152, 0.25999999999999995, 0.34040000000000004, 0.20879999999999999, 0.17600000000000002], [0.0344, 0.054400000000000004, 0.06999999999999999, 0.0936, 0.1596, 0.08879999999999999], [0.005600000000000001, 0.0256, 0.06999999999999999, 0.26639999999999997, 0.22039999999999998, 0.6512]]}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_coordination', 'B_incentive'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_access', 'C_progress'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_coordination', 'D_incentive'], 'shape': [6], 'derived': True}}, 'state_factors': [{'name': 's_coordination', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_incentive', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_progress', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_access', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'adapter_notes': []}, 'matrix_provenance': {'A_progress': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_access': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_coordination': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_incentive': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_progress': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_access': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_coordination': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_incentive': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_access', 'A_progress'], 'shape': [6, 6], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.6192, 0.3808000000000001, 0.16999999999999998, 0.0468, 0.1092, 0.0072], [0.1008, 0.17920000000000003, 0.16999999999999998, 0.13319999999999999, 0.1508, 0.0528], [0.2064, 0.24480000000000002, 0.25999999999999995, 0.11960000000000001, 0.1512, 0.024], [0.033600000000000005, 0.1152, 0.25999999999999995, 0.34040000000000004, 0.20879999999999999, 0.17600000000000002], [0.0344, 0.054400000000000004, 0.06999999999999999, 0.0936, 0.1596, 0.08879999999999999], [0.005600000000000001, 0.0256, 0.06999999999999999, 0.26639999999999997, 0.22039999999999998, 0.6512]]}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_coordination', 'B_incentive'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_access', 'C_progress'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_coordination', 'D_incentive'], 'shape': [6], 'derived': True}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's_coordination', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 's_incentive', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'o_progress', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 'o_access', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'u', 'dimensions': [3, 1], 'type': 'float', 'comment': None}], 'connections': [{'source': 'D_coordination', 'relation': '>', 'target': 's_coordination'}, {'source': '(s_coordination,u)', 'relation': '>', 'target': 'B_coordination'}, {'source': 'B_coordination', 'relation': '>', 'target': 's_coordination'}, {'source': 'D_incentive', 'relation': '>', 'target': 's_incentive'}, {'source': '(s_incentive,u)', 'relation': '>', 'target': 'B_incentive'}, {'source': 'B_incentive', 'relation': '>', 'target': 's_incentive'}, {'source': '(s_coordination,s_incentive)', 'relation': '>', 'target': 'A_progress'}, {'source': 'A_progress', 'relation': '>', 'target': 'o_progress'}, {'source': 'C_progress', 'relation': '>', 'target': 'o_progress'}, {'source': '(s_coordination,s_incentive)', 'relation': '>', 'target': 'A_access'}, {'source': 'A_access', 'relation': '>', 'target': 'o_access'}, {'source': 'C_access', 'relation': '>', 'target': 'o_access'}], 'ontology_mapping': {'s_coordination': 'HiddenStateFactor0', 's_incentive': 'HiddenStateFactor1', 'o_progress': 'ObservationModality0', 'o_access': 'ObservationModality1', 'u': 'Action', 'A_progress': 'LikelihoodMatrixModality0', 'A_access': 'LikelihoodMatrixModality1', 'B_coordination': 'TransitionMatrixFactor0', 'B_incentive': 'TransitionMatrixFactor1', 'C_progress': 'PreferenceModality0', 'C_access': 'PreferenceModality1', 'D_coordination': 'PriorFactor0', 'D_incentive': 'PriorFactor1', 'E': 'Habit'}, 'time': 'Dynamic\nDiscreteTime=t\nModelTimeHorizon=12', 'equations': "# Factored categorical POMDP with joint hidden state s = (s_coordination, s_incentive) and joint observation o = (o_progress, o_access).\n# Generative factorization: P(o | s) = A_progress[o_progress | s_coordination,s_incentive] * A_access[o_access | s_coordination,s_incentive].\n# Action-conditioned transitions: P(s' | s, u) = B_coordination[s_coordination' | s_coordination, u] * B_incentive[s_incentive' | s_incentive, u].\n# Observation log-preference (additive across modalities): C(o) = C_progress[o_progress] + C_access[o_access], with C_progress = {(-2.200, 0.150, 2.350)}; C_access = {(-0.500, 0.400)}.\n# Joint belief prediction and update: q(s') = sum_s [prod_f B_f[s_f'|s_f,u]] q(s); after observing o_t, q(s_t) is proportional to [prod_m A_m[o_m | s_t]] q(s_t | u_{t-1}).\n# Expected utility (pragmatic value): EU(u) = E_{q(o|u)}[sum_m C_m[o_m]] = sum_m sum_{o_m} q(o_m | u) C_m[o_m].\n# Expected state information gain (epistemic value): IG(u) = I(S'; O) = sum_{s',o} q(s') A(o | s') log( A(o | s') / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention): neg-EFE(u) = EU(u) + IG(u), pragmatic EU plus epistemic IG.\n# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.380, 0.420, 0.200)} and gamma = 16.\n# Mechanism: u[0] authority escalation and u[1] coalition building jointly move s_coordination and s_incentive with side effects (calls interrupt diffusion; meetings stall from blocked starts), while u[2] swarm diffusion pays off only from brokered/aligned states and backfires against blocked/misaligned states.\n# Exact t=0/t=1 worked values and seed traces are generated in evidence/worked_examples/M09.json and the manuscript table.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Coordination-Aware Change Agent'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Coordination-Aware Change Agent')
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
