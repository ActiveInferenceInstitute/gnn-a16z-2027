#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Verifiable Cross-Enterprise Delegation\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Verifiable Cross-Enterprise Delegation\nDescription:  \n\nState Space:\n  - Hidden States: 6\n  - Observations:  6\n  - Actions:       4\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.44639999999999996, 0.05039999999999999, 0.1404, 0.033600000000000005, 0.1716, 0.008], [0.1736, 0.7896, 0.039599999999999996, 0.2064, 0.0884, 0.09200000000000001], [0.08639999999999999, 0.006, 0.4212, 0.0868, 0.10560000000000001, 0.0096], [0.033600000000000005, 0.094, 0.1188, 0.5332, 0.054400000000000004, 0.1104], [0.1872, 0.0036, 0.21840000000000004, 0.019600000000000003, 0.3828, 0.062400000000000004], [0.0728, 0.05639999999999999, 0.06160000000000001, 0.12040000000000001, 0.19720000000000001, 0.7176]]
    B_data = [[[0.3472, 0.3116, 0.63, 0.1404], [0.1344, 0.1312, 0.12600000000000003, 0.0468], [0.0744, 0.0228, 0.055999999999999994, 0.018], [0.0288, 0.0096, 0.011200000000000002, 0.006], [0.09919999999999998, 0.0304, 0.041999999999999996, 0.0108], [0.0384, 0.0128, 0.008400000000000001, 0.0036]], [[0.21280000000000002, 0.5084, 0.27, 0.6396], [0.4255999999999999, 0.6888000000000001, 0.774, 0.7332], [0.0456, 0.0372, 0.024, 0.082], [0.0912, 0.05039999999999999, 0.0688, 0.094], [0.06079999999999999, 0.0496, 0.018, 0.0492], [0.1216, 0.0672, 0.0516, 0.05639999999999999]], [[0.21080000000000002, 0.053200000000000004, 0.055999999999999994, 0.0288], [0.08159999999999999, 0.022400000000000007, 0.011200000000000002, 0.0096], [0.2728, 0.0988, 0.322, 0.0756], [0.1056, 0.041600000000000005, 0.06440000000000001, 0.025199999999999997], [0.31, 0.1444, 0.154, 0.028800000000000003], [0.12, 0.0608, 0.030800000000000004, 0.0096]], [[0.1292, 0.0868, 0.024, 0.13119999999999998], [0.25839999999999996, 0.11760000000000002, 0.0688, 0.1504], [0.16720000000000002, 0.1612, 0.138, 0.3444], [0.33440000000000003, 0.2184, 0.3956, 0.3948], [0.18999999999999997, 0.2356, 0.066, 0.1312], [0.38, 0.3192, 0.1892, 0.1504]], [[0.06199999999999999, 0.0152, 0.013999999999999999, 0.010799999999999999], [0.02399999999999999, 0.006400000000000001, 0.0028000000000000004, 0.0036], [0.2728, 0.2584, 0.322, 0.08639999999999999], [0.1056, 0.10880000000000001, 0.06440000000000001, 0.0288], [0.2108, 0.20520000000000002, 0.504, 0.14040000000000002], [0.0816, 0.0864, 0.1008, 0.0468]], [[0.038, 0.0248, 0.006, 0.049199999999999994], [0.07599999999999998, 0.033600000000000005, 0.0172, 0.05639999999999999], [0.16720000000000002, 0.42160000000000003, 0.138, 0.39359999999999995], [0.33440000000000003, 0.5712, 0.3956, 0.45119999999999993], [0.1292, 0.33480000000000004, 0.216, 0.6396000000000001], [0.2584, 0.4536, 0.6192, 0.7332]]]
    C_data = [-3.1, -2.25, -0.7, 0.14999999999999997, 2.0, 2.85]
    D_data = [0.4588, 0.1612, 0.17759999999999998, 0.0624, 0.10360000000000001, 0.0364]
    E_data = [0.4600000000000001, 0.26000000000000006, 0.18000000000000002, 0.10000000000000002]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Verifiable Cross-Enterprise Delegation', 'model_name': 'Verifiable Cross-Enterprise Delegation', 'description': "A factored categorical Active Inference model of Christian Crowley's verifiable cross-enterprise delegation thesis, in which the receiving enterprise's authorization gate enforces customer-granted policy on an inbound provider-agent request. State factor s_authority distinguishes revoked, ambiguous, and verified authority while s_revocation distinguishes stale_record from fresh_revocation_record, because revocation lag can make invalid authority look valid and valid authority look failed. Modalities o_credential (verification_fail, partial_credential, valid_delegation) and o_record (revocation_unclear, revocation_clear) report noisy cross-company evidence across all state combinations; stale revoked credentials can appear valid (0.26) and valid credentials can false-fail under stale records. Actions are u[0] Deny or manual approval, u[1] Challenge fresh proof, u[2] Verify and enforce, and u[3] Refresh revocation registry. Log-preferences C_credential = (-2.6, -0.2, 2.5) and C_record = (-0.5, 0.35) reward valid delegation and clear revocation while penalizing failures, with priors D_authority = (0.62, 0.24, 0.14), D_revocation = (0.74, 0.26), and habit E = (0.46, 0.26, 0.18, 0.10) favoring manual containment; this is an illustrative factored categorical POMDP, not an empirical forecast.", 'gnn_section': 'ActInfFactored', 'model_parameters': {'num_hidden_states': 6, 'num_obs': 6, 'num_actions': 4, 'num_factors': 2, 'num_modalities': 2, 'num_control_factors': 1, 'b_tensor_order_authority': 'action_next_state_previous_state', 'b_tensor_order_revocation': 'action_next_state_previous_state', 'num_timesteps': 12, 'gamma': 16.0, 'b_tensor_order': 'next_state_previous_state_action', 'num_state_factors': 2, 'state_factors': [{'name': 's_authority', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_revocation', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_credential', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_record', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 4, 'dimensions': [4, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.44639999999999996, 0.05039999999999999, 0.1404, 0.033600000000000005, 0.1716, 0.008], [0.1736, 0.7896, 0.039599999999999996, 0.2064, 0.0884, 0.09200000000000001], [0.08639999999999999, 0.006, 0.4212, 0.0868, 0.10560000000000001, 0.0096], [0.033600000000000005, 0.094, 0.1188, 0.5332, 0.054400000000000004, 0.1104], [0.1872, 0.0036, 0.21840000000000004, 0.019600000000000003, 0.3828, 0.062400000000000004], [0.0728, 0.05639999999999999, 0.06160000000000001, 0.12040000000000001, 0.19720000000000001, 0.7176]], 'B': [[[0.3472, 0.3116, 0.63, 0.1404], [0.1344, 0.1312, 0.12600000000000003, 0.0468], [0.0744, 0.0228, 0.055999999999999994, 0.018], [0.0288, 0.0096, 0.011200000000000002, 0.006], [0.09919999999999998, 0.0304, 0.041999999999999996, 0.0108], [0.0384, 0.0128, 0.008400000000000001, 0.0036]], [[0.21280000000000002, 0.5084, 0.27, 0.6396], [0.4255999999999999, 0.6888000000000001, 0.774, 0.7332], [0.0456, 0.0372, 0.024, 0.082], [0.0912, 0.05039999999999999, 0.0688, 0.094], [0.06079999999999999, 0.0496, 0.018, 0.0492], [0.1216, 0.0672, 0.0516, 0.05639999999999999]], [[0.21080000000000002, 0.053200000000000004, 0.055999999999999994, 0.0288], [0.08159999999999999, 0.022400000000000007, 0.011200000000000002, 0.0096], [0.2728, 0.0988, 0.322, 0.0756], [0.1056, 0.041600000000000005, 0.06440000000000001, 0.025199999999999997], [0.31, 0.1444, 0.154, 0.028800000000000003], [0.12, 0.0608, 0.030800000000000004, 0.0096]], [[0.1292, 0.0868, 0.024, 0.13119999999999998], [0.25839999999999996, 0.11760000000000002, 0.0688, 0.1504], [0.16720000000000002, 0.1612, 0.138, 0.3444], [0.33440000000000003, 0.2184, 0.3956, 0.3948], [0.18999999999999997, 0.2356, 0.066, 0.1312], [0.38, 0.3192, 0.1892, 0.1504]], [[0.06199999999999999, 0.0152, 0.013999999999999999, 0.010799999999999999], [0.02399999999999999, 0.006400000000000001, 0.0028000000000000004, 0.0036], [0.2728, 0.2584, 0.322, 0.08639999999999999], [0.1056, 0.10880000000000001, 0.06440000000000001, 0.0288], [0.2108, 0.20520000000000002, 0.504, 0.14040000000000002], [0.0816, 0.0864, 0.1008, 0.0468]], [[0.038, 0.0248, 0.006, 0.049199999999999994], [0.07599999999999998, 0.033600000000000005, 0.0172, 0.05639999999999999], [0.16720000000000002, 0.42160000000000003, 0.138, 0.39359999999999995], [0.33440000000000003, 0.5712, 0.3956, 0.45119999999999993], [0.1292, 0.33480000000000004, 0.216, 0.6396000000000001], [0.2584, 0.4536, 0.6192, 0.7332]]], 'C': [-3.1, -2.25, -0.7, 0.14999999999999997, 2.0, 2.85], 'D': [0.4588, 0.1612, 0.17759999999999998, 0.0624, 0.10360000000000001, 0.0364], 'E': [0.4600000000000001, 0.26000000000000006, 0.18000000000000002, 0.10000000000000002]}, 'structured_pomdp': {'matrices': {'A_credential': [[[0.62, 0.84], [0.18, 0.24], [0.26, 0.1]], [[0.12, 0.1], [0.54, 0.62], [0.16, 0.12]], [[0.26, 0.06], [0.28, 0.14], [0.58, 0.78]]], 'A_record': [[[0.72, 0.06], [0.78, 0.14], [0.66, 0.08]], [[0.28, 0.94], [0.22, 0.86], [0.34, 0.92]]], 'B_authority': [[[0.56, 0.12, 0.16], [0.34, 0.44, 0.5], [0.1, 0.44, 0.34]], [[0.82, 0.06, 0.08], [0.14, 0.26, 0.38], [0.04, 0.68, 0.54]], [[0.9, 0.08, 0.06], [0.08, 0.46, 0.22], [0.02, 0.46, 0.72]], [[0.78, 0.1, 0.06], [0.16, 0.42, 0.16], [0.06, 0.48, 0.78]]], 'B_revocation': [[[0.62, 0.24], [0.38, 0.76]], [[0.38, 0.16], [0.62, 0.84]], [[0.7, 0.14], [0.3, 0.86]], [[0.18, 0.06], [0.82, 0.94]]], 'C_credential': [-2.6, -0.2, 2.5], 'C_record': [-0.5, 0.35], 'D_authority': [0.62, 0.24, 0.14], 'D_revocation': [0.74, 0.26], 'E': [0.46, 0.26, 0.18, 0.1]}, 'matrix_provenance': {'A_credential': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_record': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_authority': {'source': 'InitialParameterization', 'shape': [4, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [4, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 4], 'orientation_transformed': True, 'normalized': True, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_revocation': {'source': 'InitialParameterization', 'shape': [4, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [4, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 4], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_credential': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_record': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_authority': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_revocation': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [4], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.46, 0.26, 0.18, 0.1]}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_credential', 'A_record'], 'shape': [6, 6], 'derived': True}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_authority', 'B_revocation'], 'shape': [6, 6, 4], 'derived': True, 'factor_action_counts': [4, 4], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_credential', 'C_record'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_authority', 'D_revocation'], 'shape': [6], 'derived': True}}, 'state_factors': [{'name': 's_authority', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_revocation', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_credential', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_record', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 4, 'dimensions': [4, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'adapter_notes': []}, 'matrix_provenance': {'A_credential': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_record': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_authority': {'source': 'InitialParameterization', 'shape': [4, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [4, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 4], 'orientation_transformed': True, 'normalized': True, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_revocation': {'source': 'InitialParameterization', 'shape': [4, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [4, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 4], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_credential': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_record': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_authority': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_revocation': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [4], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.46, 0.26, 0.18, 0.1]}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_credential', 'A_record'], 'shape': [6, 6], 'derived': True}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_authority', 'B_revocation'], 'shape': [6, 6, 4], 'derived': True, 'factor_action_counts': [4, 4], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_credential', 'C_record'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_authority', 'D_revocation'], 'shape': [6], 'derived': True}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's_authority', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 's_revocation', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'o_credential', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 'o_record', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'u', 'dimensions': [4, 1], 'type': 'float', 'comment': None}], 'connections': [{'source': 'D_authority', 'relation': '>', 'target': 's_authority'}, {'source': '(s_authority,u)', 'relation': '>', 'target': 'B_authority'}, {'source': 'B_authority', 'relation': '>', 'target': 's_authority'}, {'source': 'D_revocation', 'relation': '>', 'target': 's_revocation'}, {'source': '(s_revocation,u)', 'relation': '>', 'target': 'B_revocation'}, {'source': 'B_revocation', 'relation': '>', 'target': 's_revocation'}, {'source': '(s_authority,s_revocation)', 'relation': '>', 'target': 'A_credential'}, {'source': 'A_credential', 'relation': '>', 'target': 'o_credential'}, {'source': 'C_credential', 'relation': '>', 'target': 'o_credential'}, {'source': '(s_authority,s_revocation)', 'relation': '>', 'target': 'A_record'}, {'source': 'A_record', 'relation': '>', 'target': 'o_record'}, {'source': 'C_record', 'relation': '>', 'target': 'o_record'}], 'ontology_mapping': {'s_authority': 'HiddenStateFactor0', 's_revocation': 'HiddenStateFactor1', 'o_credential': 'ObservationModality0', 'o_record': 'ObservationModality1', 'u': 'Action', 'A_credential': 'LikelihoodMatrixModality0', 'A_record': 'LikelihoodMatrixModality1', 'B_authority': 'TransitionMatrixFactor0', 'B_revocation': 'TransitionMatrixFactor1', 'C_credential': 'PreferenceModality0', 'C_record': 'PreferenceModality1', 'D_authority': 'PriorFactor0', 'D_revocation': 'PriorFactor1', 'E': 'Habit'}, 'time': 'Dynamic\nDiscreteTime=t\nModelTimeHorizon=12', 'equations': "# Factored categorical POMDP with joint hidden state s = (s_authority, s_revocation) and joint observation o = (o_credential, o_record).\n# Generative factorization: P(o | s) = A_credential[o_credential | s_authority,s_revocation] * A_record[o_record | s_authority,s_revocation].\n# Action-conditioned transitions: P(s' | s, u) = B_authority[s_authority' | s_authority, u] * B_revocation[s_revocation' | s_revocation, u].\n# Observation log-preference (additive across modalities): C(o) = C_credential[o_credential] + C_record[o_record], with C_credential = {(-2.600, -0.200, 2.500)}; C_record = {(-0.500, 0.350)}.\n# Joint belief prediction and update: q(s') = sum_s [prod_f B_f[s_f'|s_f,u]] q(s); after observing o_t, q(s_t) is proportional to [prod_m A_m[o_m | s_t]] q(s_t | u_{t-1}).\n# Expected utility (pragmatic value): EU(u) = E_{q(o|u)}[sum_m C_m[o_m]] = sum_m sum_{o_m} q(o_m | u) C_m[o_m].\n# Expected state information gain (epistemic value): IG(u) = I(S'; O) = sum_{s',o} q(s') A(o | s') log( A(o | s') / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention): neg-EFE(u) = EU(u) + IG(u), pragmatic EU plus epistemic IG.\n# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.460, 0.260, 0.180, 0.100)} and gamma = 16.\n# Mechanism: u[0] manual approval and u[2] automated enforcement act on s_authority with different speed/containment profiles, u[1] challenge pulls fresh proof across both factors, and u[3] refresh directly repairs s_revocation so later checks are more informative.\n# Exact t=0/t=1 worked values and seed traces are generated in evidence/worked_examples/M10.json and the manuscript table.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Verifiable Cross-Enterprise Delegation'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Verifiable Cross-Enterprise Delegation')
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
