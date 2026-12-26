#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Imagine-to-Make Custom Product\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Imagine-to-Make Custom Product\nDescription:  \n\nState Space:\n  - Hidden States: 6\n  - Observations:  6\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.648, 0.2668, 0.288, 0.018, 0.1488, 0.003], [0.072, 0.3132, 0.072, 0.082, 0.0912, 0.047], [0.198, 0.1472, 0.44800000000000006, 0.12240000000000001, 0.2852, 0.009], [0.022000000000000002, 0.1728, 0.11200000000000002, 0.5576, 0.1748, 0.141], [0.054, 0.046000000000000006, 0.064, 0.039599999999999996, 0.186, 0.048], [0.006, 0.054, 0.016, 0.18039999999999998, 0.11399999999999998, 0.752]]
    B_data = [[[0.7744, 0.156, 0.5772], [0.49280000000000007, 0.052000000000000005, 0.11839999999999999], [0.4752, 0.06, 0.12480000000000001], [0.30240000000000006, 0.020000000000000004, 0.0256], [0.3344000000000001, 0.132, 0.2028], [0.21280000000000002, 0.044000000000000004, 0.041600000000000005]], [[0.1056, 0.10400000000000001, 0.16280000000000003], [0.3872, 0.20800000000000002, 0.6215999999999999], [0.0648, 0.04000000000000001, 0.0352], [0.23759999999999998, 0.08000000000000002, 0.1344], [0.04560000000000001, 0.08800000000000001, 0.0572], [0.16720000000000002, 0.17600000000000002, 0.2184]], [[0.0704, 0.372, 0.14040000000000002], [0.044800000000000006, 0.124, 0.028799999999999996], [0.2992, 0.40800000000000003, 0.2028], [0.1904, 0.136, 0.041600000000000005], [0.38720000000000004, 0.348, 0.46799999999999997], [0.24640000000000004, 0.11599999999999999, 0.096]], [[0.0096, 0.248, 0.0396], [0.0352, 0.496, 0.15119999999999997], [0.0408, 0.272, 0.0572], [0.1496, 0.544, 0.2184], [0.05280000000000001, 0.23199999999999998, 0.132], [0.1936, 0.46399999999999997, 0.504]], [[0.0352, 0.072, 0.06240000000000001], [0.022400000000000003, 0.024, 0.012799999999999999], [0.1056, 0.132, 0.45239999999999997], [0.06720000000000001, 0.044000000000000004, 0.0928], [0.1584, 0.12, 0.10920000000000002], [0.1008, 0.04000000000000001, 0.022400000000000003]], [[0.0048, 0.048, 0.017600000000000005], [0.0176, 0.096, 0.0672], [0.0144, 0.08800000000000001, 0.1276], [0.05279999999999999, 0.17600000000000002, 0.48719999999999997], [0.0216, 0.08000000000000002, 0.030800000000000004], [0.07919999999999999, 0.16000000000000003, 0.11760000000000001]]]
    C_data = [-2.6, -0.6000000000000001, -0.30000000000000004, 1.7, 1.8, 3.8]
    D_data = [0.5396000000000001, 0.17040000000000002, 0.15960000000000002, 0.05039999999999999, 0.06080000000000001, 0.019200000000000002]
    E_data = [0.6, 0.27, 0.13]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Imagine-to-Make Custom Product', 'model_name': 'Imagine-to-Make Custom Product', 'description': 'An illustrative factored categorical POMDP of the imagination-to-product thesis in “From your imagination to real products almost instantly with AI”, where a shopper-creator chooses an in-stock mass-produced item (u0), AI visualization and customization (u1), or ordering a custom make (u2). State factors separate production readiness s_readiness (Vague idea/generic item, Refined custom design, Realized one-of-a-kind product) from factory/supply routing s_route (Infeasible/unrouted vs Factory and supplies routed), giving six joint states. Observation modalities separate item signal o_item (generic/stalled, fitting design preview, custom product delivered) from feasibility o_feasibility (speculative/not buildable vs patterns and factory route confirmed), giving six joint observations. C_item=(-1.8, 0.5, 2.6), C_feasibility=(-0.8, 1.2), D_readiness=(0.71, 0.21, 0.08), D_route=(0.76, 0.24), and E=(0.60, 0.27, 0.13) encode stakes, starting point, and in-stock habit. Renders can fake previews before production is feasible, customization refines designs and improves routing, and repeated ordering remake-resets without a new design; this is an illustrative factored categorical POMDP, not an empirical forecast of custom manufacturing adoption.', 'gnn_section': 'ActInfFactored', 'model_parameters': {'num_hidden_states': 6, 'num_obs': 6, 'num_actions': 3, 'num_factors': 2, 'num_modalities': 2, 'num_control_factors': 1, 'b_tensor_order_readiness': 'action_next_state_previous_state', 'b_tensor_order_route': 'action_next_state_previous_state', 'num_timesteps': 10, 'gamma': 16.0, 'b_tensor_order': 'next_state_previous_state_action', 'num_state_factors': 2, 'state_factors': [{'name': 's_readiness', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_route', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_item', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_feasibility', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.648, 0.2668, 0.288, 0.018, 0.1488, 0.003], [0.072, 0.3132, 0.072, 0.082, 0.0912, 0.047], [0.198, 0.1472, 0.44800000000000006, 0.12240000000000001, 0.2852, 0.009], [0.022000000000000002, 0.1728, 0.11200000000000002, 0.5576, 0.1748, 0.141], [0.054, 0.046000000000000006, 0.064, 0.039599999999999996, 0.186, 0.048], [0.006, 0.054, 0.016, 0.18039999999999998, 0.11399999999999998, 0.752]], 'B': [[[0.7744, 0.156, 0.5772], [0.49280000000000007, 0.052000000000000005, 0.11839999999999999], [0.4752, 0.06, 0.12480000000000001], [0.30240000000000006, 0.020000000000000004, 0.0256], [0.3344000000000001, 0.132, 0.2028], [0.21280000000000002, 0.044000000000000004, 0.041600000000000005]], [[0.1056, 0.10400000000000001, 0.16280000000000003], [0.3872, 0.20800000000000002, 0.6215999999999999], [0.0648, 0.04000000000000001, 0.0352], [0.23759999999999998, 0.08000000000000002, 0.1344], [0.04560000000000001, 0.08800000000000001, 0.0572], [0.16720000000000002, 0.17600000000000002, 0.2184]], [[0.0704, 0.372, 0.14040000000000002], [0.044800000000000006, 0.124, 0.028799999999999996], [0.2992, 0.40800000000000003, 0.2028], [0.1904, 0.136, 0.041600000000000005], [0.38720000000000004, 0.348, 0.46799999999999997], [0.24640000000000004, 0.11599999999999999, 0.096]], [[0.0096, 0.248, 0.0396], [0.0352, 0.496, 0.15119999999999997], [0.0408, 0.272, 0.0572], [0.1496, 0.544, 0.2184], [0.05280000000000001, 0.23199999999999998, 0.132], [0.1936, 0.46399999999999997, 0.504]], [[0.0352, 0.072, 0.06240000000000001], [0.022400000000000003, 0.024, 0.012799999999999999], [0.1056, 0.132, 0.45239999999999997], [0.06720000000000001, 0.044000000000000004, 0.0928], [0.1584, 0.12, 0.10920000000000002], [0.1008, 0.04000000000000001, 0.022400000000000003]], [[0.0048, 0.048, 0.017600000000000005], [0.0176, 0.096, 0.0672], [0.0144, 0.08800000000000001, 0.1276], [0.05279999999999999, 0.17600000000000002, 0.48719999999999997], [0.0216, 0.08000000000000002, 0.030800000000000004], [0.07919999999999999, 0.16000000000000003, 0.11760000000000001]]], 'C': [-2.6, -0.6000000000000001, -0.30000000000000004, 1.7, 1.8, 3.8], 'D': [0.5396000000000001, 0.17040000000000002, 0.15960000000000002, 0.05039999999999999, 0.06080000000000001, 0.019200000000000002], 'E': [0.6, 0.27, 0.13]}, 'structured_pomdp': {'matrices': {'A_item': [[[0.72, 0.58], [0.36, 0.1], [0.24, 0.05]], [[0.22, 0.32], [0.56, 0.68], [0.46, 0.15]], [[0.06, 0.1], [0.08, 0.22], [0.3, 0.8]]], 'A_feasibility': [[[0.9, 0.46], [0.8, 0.18], [0.62, 0.06]], [[0.1, 0.54], [0.2, 0.82], [0.38, 0.94]]], 'B_readiness': [[[0.88, 0.54, 0.38], [0.08, 0.34, 0.44], [0.04, 0.12, 0.18]], [[0.26, 0.1, 0.22], [0.62, 0.68, 0.58], [0.12, 0.22, 0.2]], [[0.74, 0.16, 0.26], [0.18, 0.26, 0.6], [0.08, 0.58, 0.14]]], 'B_route': [[[0.88, 0.56], [0.12, 0.44]], [[0.6, 0.2], [0.4, 0.8]], [[0.78, 0.16], [0.22, 0.84]]], 'C_item': [-1.8, 0.5, 2.6], 'C_feasibility': [-0.8, 1.2], 'D_readiness': [0.71, 0.21, 0.08], 'D_route': [0.76, 0.24], 'E': [0.6, 0.27, 0.13]}, 'matrix_provenance': {'A_item': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_feasibility': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_readiness': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': True, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_route': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_item': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_feasibility': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_readiness': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_route': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_feasibility', 'A_item'], 'shape': [6, 6], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.648, 0.2668, 0.288, 0.018, 0.14880000000000002, 0.003], [0.072, 0.3132, 0.072, 0.082, 0.09120000000000002, 0.047], [0.198, 0.1472, 0.44800000000000006, 0.12240000000000001, 0.28520000000000006, 0.009], [0.022000000000000002, 0.1728, 0.11200000000000002, 0.5576, 0.17480000000000004, 0.141], [0.054, 0.046000000000000006, 0.064, 0.039599999999999996, 0.18600000000000003, 0.048], [0.006, 0.054, 0.016, 0.18039999999999998, 0.114, 0.752]]}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_readiness', 'B_route'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_feasibility', 'C_item'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_readiness', 'D_route'], 'shape': [6], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.5396, 0.1704, 0.1596, 0.050399999999999986, 0.0608, 0.0192]}}, 'state_factors': [{'name': 's_readiness', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_route', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_item', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_feasibility', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'adapter_notes': []}, 'matrix_provenance': {'A_item': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_feasibility': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_readiness': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': True, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_route': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_item': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_feasibility': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_readiness': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_route': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_feasibility', 'A_item'], 'shape': [6, 6], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.648, 0.2668, 0.288, 0.018, 0.14880000000000002, 0.003], [0.072, 0.3132, 0.072, 0.082, 0.09120000000000002, 0.047], [0.198, 0.1472, 0.44800000000000006, 0.12240000000000001, 0.28520000000000006, 0.009], [0.022000000000000002, 0.1728, 0.11200000000000002, 0.5576, 0.17480000000000004, 0.141], [0.054, 0.046000000000000006, 0.064, 0.039599999999999996, 0.18600000000000003, 0.048], [0.006, 0.054, 0.016, 0.18039999999999998, 0.114, 0.752]]}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_readiness', 'B_route'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_feasibility', 'C_item'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_readiness', 'D_route'], 'shape': [6], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.5396, 0.1704, 0.1596, 0.050399999999999986, 0.0608, 0.0192]}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's_readiness', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 's_route', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'o_item', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 'o_feasibility', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'u', 'dimensions': [3, 1], 'type': 'float', 'comment': None}], 'connections': [{'source': 'D_readiness', 'relation': '>', 'target': 's_readiness'}, {'source': 'D_route', 'relation': '>', 'target': 's_route'}, {'source': '(s_readiness,u)', 'relation': '>', 'target': 'B_readiness'}, {'source': '(s_route,u)', 'relation': '>', 'target': 'B_route'}, {'source': '(s_readiness,s_route)', 'relation': '>', 'target': 'A_item'}, {'source': 'A_item', 'relation': '>', 'target': 'o_item'}, {'source': 'C_item', 'relation': '>', 'target': 'o_item'}, {'source': '(s_readiness,s_route)', 'relation': '>', 'target': 'A_feasibility'}, {'source': 'A_feasibility', 'relation': '>', 'target': 'o_feasibility'}, {'source': 'C_feasibility', 'relation': '>', 'target': 'o_feasibility'}, {'source': 'B_readiness', 'relation': '>', 'target': 's_readiness'}, {'source': 'B_route', 'relation': '>', 'target': 's_route'}], 'ontology_mapping': {'s_readiness': 'HiddenStateFactor0', 's_route': 'HiddenStateFactor1', 'o_item': 'ObservationModality0', 'o_feasibility': 'ObservationModality1', 'u': 'Action', 'A_item': 'LikelihoodMatrixModality0', 'A_feasibility': 'LikelihoodMatrixModality1', 'B_readiness': 'TransitionMatrixFactor0', 'B_route': 'TransitionMatrixFactor1', 'C_item': 'PreferenceModality0', 'C_feasibility': 'PreferenceModality1', 'D_readiness': 'PriorFactor0', 'D_route': 'PriorFactor1', 'E': 'Habit'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=10', 'equations': "# Factored categorical POMDP for Imagine-to-Make Custom Product:\n# Joint hidden state s = (s_readiness, s_route) with cardinalities 3 x 2 = 6;\n# joint observation o = (o_item, o_feasibility) with cardinalities 3 x 2 = 6.\n# Likelihood factorizes across modalities:\n#   P(o | s) = A_item[o_item | s_readiness, s_route] * A_feasibility[o_feasibility | s_readiness, s_route]\n# Transition factorizes across state factors:\n#   P(s' | s, u) = B_readiness[s_readiness' | s_readiness, u] * B_route[s_route' | s_route, u]\n# Preference sums across modalities:\n#   C(o) = C_item[o_item] + C_feasibility[o_feasibility] = (-1.80,0.50,2.60)[item] + (-0.80,1.20)[feasibility].\n# Belief update after observation o_t and previous action u_{t-1}:\n#   q(s_t) propto [prod_m A_m[o_{m,t} | s_t]] * sum_{s_{t-1}} [prod_f B_f[s_{f,t} | s_{f,t-1}, u_{t-1}]] q(s_{t-1}).\n# Expected utility, state information gain, and one-step policy posterior:\n#   EU(u) = sum_o q(o | u) C(o);  IG(u) = I(S'; O | u);\n#   neg-EFE(u) = EU(u) + IG(u);  q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)).\n#\n# Picking in stock (u0) keeps generic readiness 0.88 and unrouted production 0.88; customization with AI (u1) moves vague to refined 0.62, iterates refined 0.68, improves routing 0.40, and starts a fresh iteration after delivery (realized→refined 0.58); ordering (u2) converts refined to realized 0.60 and executes routed production (routed retention 0.84) but stalls from vague 0.74 and remake-resets realized products to refined 0.58 with only 0.14 staying realized. Two modalities keep item outcome separate from feasibility, and slick renders emit preview 0.22–0.32 from vague states while production stalls read generic 0.36.\n#\n# Exact t=0 policy values and t=1 belief updates are generated from these committed factorized\n# matrices in evidence/worked_examples/M38.json and the manuscript table; they are\n# not hand-copied here.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 10)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Imagine-to-Make Custom Product'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Imagine-to-Make Custom Product')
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
