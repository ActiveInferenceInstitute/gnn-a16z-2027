#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Scientist-Trace R&D Learner\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Scientist-Trace R&D Learner\nDescription:  \n\nState Space:\n  - Hidden States: 6\n  - Observations:  6\n  - Actions:       4\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.6048, 0.312, 0.1472, 0.0324, 0.144, 0.0064], [0.11520000000000001, 0.288, 0.1728, 0.14759999999999998, 0.216, 0.0736], [0.1512, 0.13520000000000001, 0.23920000000000002, 0.09720000000000001, 0.128, 0.0128], [0.028800000000000003, 0.1248, 0.28080000000000005, 0.4428, 0.192, 0.1472], [0.08400000000000002, 0.0728, 0.0736, 0.0504, 0.128, 0.0608], [0.016000000000000004, 0.06720000000000001, 0.0864, 0.2296, 0.192, 0.6992]]
    B_data = [[[0.6384, 0.11959999999999998, 0.40599999999999997, 0.1584], [0.336, 0.0572, 0.168, 0.066], [0.2584, 0.046000000000000006, 0.0464, 0.024], [0.136, 0.022000000000000002, 0.0192, 0.01], [0.0912, 0.0552, 0.0928, 0.033600000000000005], [0.048, 0.0264, 0.0384, 0.013999999999999999]], [[0.20159999999999997, 0.1404, 0.29400000000000004, 0.5016], [0.504, 0.2028, 0.532, 0.5940000000000001], [0.0816, 0.054000000000000006, 0.0336, 0.07600000000000001], [0.20400000000000001, 0.07800000000000001, 0.0608, 0.09], [0.0288, 0.0648, 0.0672, 0.10640000000000001], [0.072, 0.0936, 0.1216, 0.126]], [[0.08360000000000001, 0.27599999999999997, 0.12760000000000002, 0.0624], [0.044000000000000004, 0.132, 0.05280000000000001, 0.026], [0.3496, 0.276, 0.10439999999999999, 0.1584], [0.18400000000000002, 0.132, 0.043199999999999995, 0.06599999999999999], [0.1976, 0.2116, 0.2668, 0.0768], [0.10400000000000001, 0.1012, 0.1104, 0.031999999999999994]], [[0.0264, 0.32399999999999995, 0.09240000000000001, 0.1976], [0.066, 0.46799999999999997, 0.16720000000000002, 0.23399999999999999], [0.1104, 0.324, 0.0756, 0.5016], [0.276, 0.46799999999999997, 0.1368, 0.594], [0.0624, 0.24840000000000004, 0.1932, 0.2432], [0.156, 0.3588, 0.3496, 0.288]], [[0.038000000000000006, 0.0644, 0.046400000000000004, 0.0192], [0.020000000000000004, 0.030800000000000004, 0.019200000000000002, 0.008], [0.15200000000000002, 0.138, 0.42919999999999997, 0.0576], [0.08000000000000002, 0.066, 0.17759999999999998, 0.023999999999999994], [0.4712, 0.1932, 0.22039999999999998, 0.1296], [0.248, 0.0924, 0.0912, 0.05399999999999999]], [[0.012, 0.0756, 0.033600000000000005, 0.0608], [0.029999999999999995, 0.10920000000000002, 0.060800000000000014, 0.07200000000000001], [0.048, 0.162, 0.31079999999999997, 0.1824], [0.12, 0.23399999999999999, 0.5624, 0.21599999999999994], [0.1488, 0.2268, 0.1596, 0.41040000000000004], [0.372, 0.3276, 0.2888, 0.48599999999999993]]]
    C_data = [-2.9, -1.8499999999999999, -0.35, 0.7, 1.7999999999999998, 2.85]
    D_data = [0.392, 0.168, 0.182, 0.078, 0.126, 0.054]
    E_data = [0.4600000000000001, 0.26000000000000006, 0.18000000000000002, 0.10000000000000002]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Scientist-Trace R&D Learner', 'model_name': 'Scientist-Trace R&D Learner', 'description': "A factored categorical Active Inference model of Lisha Li's 'model the scientist, not just the science' thesis, in which an R&D platform or AI-for-science lead invests across nature modeling, expert traces, closed-loop R&D, and lab instrumentation. State factor s_capability distinguishes nature_only, trace_apprentice, and closed_loop while s_lab_feedback distinguishes bottlenecked_lab from feedback_rich_program, because the same model can perform differently depending on whether experimental outcomes and expert grading feed back. Modalities o_outcome (physical_bottleneck, trace_progress, outcome_gain) and o_instrumentation (sparse_logs, rich_traces) are noisy; outcome gains can be confounded in nature-only states (0.10-0.14) and even closed-loop runners hit physical bottlenecks (0.36) when lab feedback is poor. Actions are u[0] Model nature only, u[1] Collect expert traces, u[2] Run closed-loop R&D, and u[3] Instrument lab and grade traces. Log-preferences C_outcome = (-2.3, 0.25, 2.4) and C_instrumentation = (-0.6, 0.45) rank outcome gains and rich traces over physical bottlenecks, with D_capability = (0.56, 0.26, 0.18), D_lab_feedback = (0.70, 0.30), and habit E = (0.46, 0.26, 0.18, 0.10) favoring nature modeling; this is an illustrative factored categorical POMDP, not an empirical forecast.", 'gnn_section': 'ActInfFactored', 'model_parameters': {'num_hidden_states': 6, 'num_obs': 6, 'num_actions': 4, 'num_factors': 2, 'num_modalities': 2, 'num_control_factors': 1, 'b_tensor_order_capability': 'action_next_state_previous_state', 'b_tensor_order_lab_feedback': 'action_next_state_previous_state', 'num_timesteps': 12, 'gamma': 16.0, 'b_tensor_order': 'next_state_previous_state_action', 'num_state_factors': 2, 'state_factors': [{'name': 's_capability', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_lab_feedback', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_outcome', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_instrumentation', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 4, 'dimensions': [4, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.6048, 0.312, 0.1472, 0.0324, 0.144, 0.0064], [0.11520000000000001, 0.288, 0.1728, 0.14759999999999998, 0.216, 0.0736], [0.1512, 0.13520000000000001, 0.23920000000000002, 0.09720000000000001, 0.128, 0.0128], [0.028800000000000003, 0.1248, 0.28080000000000005, 0.4428, 0.192, 0.1472], [0.08400000000000002, 0.0728, 0.0736, 0.0504, 0.128, 0.0608], [0.016000000000000004, 0.06720000000000001, 0.0864, 0.2296, 0.192, 0.6992]], 'B': [[[0.6384, 0.11959999999999998, 0.40599999999999997, 0.1584], [0.336, 0.0572, 0.168, 0.066], [0.2584, 0.046000000000000006, 0.0464, 0.024], [0.136, 0.022000000000000002, 0.0192, 0.01], [0.0912, 0.0552, 0.0928, 0.033600000000000005], [0.048, 0.0264, 0.0384, 0.013999999999999999]], [[0.20159999999999997, 0.1404, 0.29400000000000004, 0.5016], [0.504, 0.2028, 0.532, 0.5940000000000001], [0.0816, 0.054000000000000006, 0.0336, 0.07600000000000001], [0.20400000000000001, 0.07800000000000001, 0.0608, 0.09], [0.0288, 0.0648, 0.0672, 0.10640000000000001], [0.072, 0.0936, 0.1216, 0.126]], [[0.08360000000000001, 0.27599999999999997, 0.12760000000000002, 0.0624], [0.044000000000000004, 0.132, 0.05280000000000001, 0.026], [0.3496, 0.276, 0.10439999999999999, 0.1584], [0.18400000000000002, 0.132, 0.043199999999999995, 0.06599999999999999], [0.1976, 0.2116, 0.2668, 0.0768], [0.10400000000000001, 0.1012, 0.1104, 0.031999999999999994]], [[0.0264, 0.32399999999999995, 0.09240000000000001, 0.1976], [0.066, 0.46799999999999997, 0.16720000000000002, 0.23399999999999999], [0.1104, 0.324, 0.0756, 0.5016], [0.276, 0.46799999999999997, 0.1368, 0.594], [0.0624, 0.24840000000000004, 0.1932, 0.2432], [0.156, 0.3588, 0.3496, 0.288]], [[0.038000000000000006, 0.0644, 0.046400000000000004, 0.0192], [0.020000000000000004, 0.030800000000000004, 0.019200000000000002, 0.008], [0.15200000000000002, 0.138, 0.42919999999999997, 0.0576], [0.08000000000000002, 0.066, 0.17759999999999998, 0.023999999999999994], [0.4712, 0.1932, 0.22039999999999998, 0.1296], [0.248, 0.0924, 0.0912, 0.05399999999999999]], [[0.012, 0.0756, 0.033600000000000005, 0.0608], [0.029999999999999995, 0.10920000000000002, 0.060800000000000014, 0.07200000000000001], [0.048, 0.162, 0.31079999999999997, 0.1824], [0.12, 0.23399999999999999, 0.5624, 0.21599999999999994], [0.1488, 0.2268, 0.1596, 0.41040000000000004], [0.372, 0.3276, 0.2888, 0.48599999999999993]]], 'C': [-2.9, -1.8499999999999999, -0.35, 0.7, 1.7999999999999998, 2.85], 'D': [0.392, 0.168, 0.182, 0.078, 0.126, 0.054], 'E': [0.4600000000000001, 0.26000000000000006, 0.18000000000000002, 0.10000000000000002]}, 'structured_pomdp': {'matrices': {'A_outcome': [[[0.72, 0.6], [0.32, 0.18], [0.36, 0.08]], [[0.18, 0.26], [0.52, 0.54], [0.32, 0.16]], [[0.1, 0.14], [0.16, 0.28], [0.32, 0.76]]], 'A_instrumentation': [[[0.84, 0.52], [0.46, 0.18], [0.4, 0.08]], [[0.16, 0.48], [0.54, 0.82], [0.6, 0.92]]], 'B_capability': [[[0.84, 0.34, 0.12], [0.11, 0.46, 0.26], [0.05, 0.2, 0.62]], [[0.26, 0.1, 0.12], [0.6, 0.6, 0.46], [0.14, 0.3, 0.42]], [[0.7, 0.08, 0.16], [0.22, 0.18, 0.46], [0.08, 0.74, 0.38]], [[0.66, 0.1, 0.14], [0.26, 0.66, 0.32], [0.08, 0.24, 0.54]]], 'B_lab_feedback': [[[0.76, 0.4], [0.24, 0.6]], [[0.46, 0.22], [0.54, 0.78]], [[0.58, 0.24], [0.42, 0.76]], [[0.24, 0.1], [0.76, 0.9]]], 'C_outcome': [-2.3, 0.25, 2.4], 'C_instrumentation': [-0.6, 0.45], 'D_capability': [0.56, 0.26, 0.18], 'D_lab_feedback': [0.7, 0.3], 'E': [0.46, 0.26, 0.18, 0.1]}, 'matrix_provenance': {'A_outcome': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_instrumentation': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_capability': {'source': 'InitialParameterization', 'shape': [4, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [4, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 4], 'orientation_transformed': True, 'normalized': True, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_lab_feedback': {'source': 'InitialParameterization', 'shape': [4, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [4, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 4], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_outcome': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_instrumentation': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_capability': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_lab_feedback': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [4], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.46, 0.26, 0.18, 0.1]}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_instrumentation', 'A_outcome'], 'shape': [6, 6], 'derived': True}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_capability', 'B_lab_feedback'], 'shape': [6, 6, 4], 'derived': True, 'factor_action_counts': [4, 4], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_instrumentation', 'C_outcome'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_capability', 'D_lab_feedback'], 'shape': [6], 'derived': True}}, 'state_factors': [{'name': 's_capability', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_lab_feedback', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_outcome', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_instrumentation', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 4, 'dimensions': [4, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'adapter_notes': []}, 'matrix_provenance': {'A_outcome': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_instrumentation': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_capability': {'source': 'InitialParameterization', 'shape': [4, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [4, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 4], 'orientation_transformed': True, 'normalized': True, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_lab_feedback': {'source': 'InitialParameterization', 'shape': [4, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [4, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 4], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_outcome': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_instrumentation': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_capability': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_lab_feedback': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [4], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.46, 0.26, 0.18, 0.1]}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_instrumentation', 'A_outcome'], 'shape': [6, 6], 'derived': True}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_capability', 'B_lab_feedback'], 'shape': [6, 6, 4], 'derived': True, 'factor_action_counts': [4, 4], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_instrumentation', 'C_outcome'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_capability', 'D_lab_feedback'], 'shape': [6], 'derived': True}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's_capability', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 's_lab_feedback', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'o_outcome', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 'o_instrumentation', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'u', 'dimensions': [4, 1], 'type': 'float', 'comment': None}], 'connections': [{'source': 'D_capability', 'relation': '>', 'target': 's_capability'}, {'source': '(s_capability,u)', 'relation': '>', 'target': 'B_capability'}, {'source': 'B_capability', 'relation': '>', 'target': 's_capability'}, {'source': 'D_lab_feedback', 'relation': '>', 'target': 's_lab_feedback'}, {'source': '(s_lab_feedback,u)', 'relation': '>', 'target': 'B_lab_feedback'}, {'source': 'B_lab_feedback', 'relation': '>', 'target': 's_lab_feedback'}, {'source': '(s_capability,s_lab_feedback)', 'relation': '>', 'target': 'A_outcome'}, {'source': 'A_outcome', 'relation': '>', 'target': 'o_outcome'}, {'source': 'C_outcome', 'relation': '>', 'target': 'o_outcome'}, {'source': '(s_capability,s_lab_feedback)', 'relation': '>', 'target': 'A_instrumentation'}, {'source': 'A_instrumentation', 'relation': '>', 'target': 'o_instrumentation'}, {'source': 'C_instrumentation', 'relation': '>', 'target': 'o_instrumentation'}], 'ontology_mapping': {'s_capability': 'HiddenStateFactor0', 's_lab_feedback': 'HiddenStateFactor1', 'o_outcome': 'ObservationModality0', 'o_instrumentation': 'ObservationModality1', 'u': 'Action', 'A_outcome': 'LikelihoodMatrixModality0', 'A_instrumentation': 'LikelihoodMatrixModality1', 'B_capability': 'TransitionMatrixFactor0', 'B_lab_feedback': 'TransitionMatrixFactor1', 'C_outcome': 'PreferenceModality0', 'C_instrumentation': 'PreferenceModality1', 'D_capability': 'PriorFactor0', 'D_lab_feedback': 'PriorFactor1', 'E': 'Habit'}, 'time': 'Dynamic\nDiscreteTime=t\nModelTimeHorizon=12', 'equations': "# Factored categorical POMDP with joint hidden state s = (s_capability, s_lab_feedback) and joint observation o = (o_outcome, o_instrumentation).\n# Generative factorization: P(o | s) = A_outcome[o_outcome | s_capability,s_lab_feedback] * A_instrumentation[o_instrumentation | s_capability,s_lab_feedback].\n# Action-conditioned transitions: P(s' | s, u) = B_capability[s_capability' | s_capability, u] * B_lab_feedback[s_lab_feedback' | s_lab_feedback, u].\n# Observation log-preference (additive across modalities): C(o) = C_outcome[o_outcome] + C_instrumentation[o_instrumentation], with C_outcome = {(-2.300, 0.250, 2.400)}; C_instrumentation = {(-0.600, 0.450)}.\n# Joint belief prediction and update: q(s') = sum_s [prod_f B_f[s_f'|s_f,u]] q(s); after observing o_t, q(s_t) is proportional to [prod_m A_m[o_m | s_t]] q(s_t | u_{t-1}).\n# Expected utility (pragmatic value): EU(u) = E_{q(o|u)}[sum_m C_m[o_m]] = sum_m sum_{o_m} q(o_m | u) C_m[o_m].\n# Expected state information gain (epistemic value): IG(u) = I(S'; O) = sum_{s',o} q(s') A(o | s') log( A(o | s') / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention): neg-EFE(u) = EU(u) + IG(u), pragmatic EU plus epistemic IG.\n# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.460, 0.260, 0.180, 0.100)} and gamma = 16.\n# Mechanism: u[1] trace collection opens nature-only capability and u[3] instrumentation builds feedback-rich traces; u[2] closed-loop R&D converts trace_apprentice to closed_loop when feedback is rich but stalls from nature_only and erodes without new modeling; u[0] nature modeling traps early capability but consolidates mechanisms at closed_loop.\n# Exact t=0/t=1 worked values and seed traces are generated in evidence/worked_examples/M14.json and the manuscript table.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Scientist-Trace R&D Learner'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Scientist-Trace R&D Learner')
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
