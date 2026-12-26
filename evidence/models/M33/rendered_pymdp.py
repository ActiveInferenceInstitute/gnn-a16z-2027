#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Permissioned Seed-Round Matching\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Permissioned Seed-Round Matching\nDescription:  \n\nState Space:\n  - Hidden States: 6\n  - Observations:  6\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.5984, 0.05799999999999999, 0.3528, 0.0176, 0.06999999999999999, 0.0016], [0.0816, 0.522, 0.06720000000000001, 0.20239999999999997, 0.03, 0.0384], [0.2288, 0.034, 0.4032, 0.0528, 0.21, 0.0072], [0.0312, 0.30600000000000005, 0.07680000000000001, 0.6072000000000001, 0.09, 0.17279999999999998], [0.0528, 0.008, 0.08400000000000002, 0.0096, 0.42, 0.031200000000000002], [0.0072, 0.07200000000000001, 0.016000000000000004, 0.11039999999999998, 0.18, 0.7488]]
    B_data = [[[0.384, 0.06720000000000001, 0.3268], [0.12479999999999998, 0.0288, 0.1596], [0.064, 0.022400000000000003, 0.41279999999999994], [0.020800000000000003, 0.0096, 0.20159999999999997], [0.048, 0.06160000000000001, 0.258], [0.0156, 0.0264, 0.126]], [[0.096, 0.17279999999999998, 0.053200000000000004], [0.35519999999999996, 0.2112, 0.22039999999999998], [0.016, 0.0576, 0.06720000000000001], [0.0592, 0.0704, 0.2784], [0.012, 0.15839999999999999, 0.042], [0.044399999999999995, 0.1936, 0.174]], [[0.32000000000000006, 0.168, 0.3096], [0.104, 0.072, 0.1512], [0.32000000000000006, 0.11200000000000002, 0.2924], [0.10400000000000001, 0.048, 0.1428], [0.24, 0.11200000000000002, 0.3956], [0.078, 0.048, 0.1932]], [[0.08000000000000002, 0.432, 0.0504], [0.296, 0.528, 0.20879999999999999], [0.08000000000000002, 0.288, 0.0476], [0.296, 0.35200000000000004, 0.19720000000000001], [0.06, 0.288, 0.06440000000000001], [0.222, 0.35200000000000004, 0.2668]], [[0.096, 0.044800000000000006, 0.2236], [0.031199999999999995, 0.0192, 0.1092], [0.416, 0.1456, 0.1548], [0.13520000000000001, 0.0624, 0.0756], [0.512, 0.10640000000000001, 0.2064], [0.16640000000000002, 0.0456, 0.10079999999999999]], [[0.024, 0.1152, 0.0364], [0.08879999999999999, 0.1408, 0.1508], [0.104, 0.3744, 0.025199999999999997], [0.38480000000000003, 0.4576, 0.10439999999999999], [0.128, 0.2736, 0.033600000000000005], [0.4736, 0.33440000000000003, 0.1392]]]
    C_data = [-3.1, -1.3000000000000003, -0.20000000000000007, 1.6, 1.2000000000000002, 3.0]
    D_data = [0.5616, 0.15839999999999999, 0.1482, 0.0418, 0.0702, 0.019799999999999998]
    E_data = [0.6, 0.28, 0.12]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Permissioned Seed-Round Matching', 'model_name': 'Permissioned Seed-Round Matching', 'description': 'An illustrative factored categorical POMDP of the function-call fundraise in “The fundraise becomes a function call”, where a seed-stage founder chooses manual list and close work (u0), the private verified permissioned call (u1), or public listing for sale (u2). State factor s_round tracks round stage (Unmatched/invisible, Permissioned match staging, Cleared terms/bidders) and s_verification tracks data verification depth (Unverified profile, System-verified data), giving six joint states. Observation modalities separate delayed market response o_market (silence, qualified engagement, terms and bidders) from evidence provenance o_evidence (proxy/résumé claims vs connected-system verification), giving six joint observations. C_market=(-2.2, 0.7, 2.1), C_evidence=(-0.9, 0.9), D_round=(0.72, 0.19, 0.09), D_verification=(0.78, 0.22), and E=(0.60, 0.28, 0.12) encode stakes, starting point, and habit. Privacy makes staging look silent, manual close and permissioned staging both need a signer, and public listing leaks and erodes stage and verification; this is an illustrative factored categorical POMDP, not an empirical forecast.', 'gnn_section': 'ActInfFactored', 'model_parameters': {'num_hidden_states': 6, 'num_obs': 6, 'num_actions': 3, 'num_factors': 2, 'num_modalities': 2, 'num_control_factors': 1, 'b_tensor_order_round': 'action_next_state_previous_state', 'b_tensor_order_verification': 'action_next_state_previous_state', 'num_timesteps': 12, 'gamma': 16.0, 'b_tensor_order': 'next_state_previous_state_action', 'num_state_factors': 2, 'state_factors': [{'name': 's_round', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_verification', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_market', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_evidence', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.5984, 0.05799999999999999, 0.3528, 0.0176, 0.06999999999999999, 0.0016], [0.0816, 0.522, 0.06720000000000001, 0.20239999999999997, 0.03, 0.0384], [0.2288, 0.034, 0.4032, 0.0528, 0.21, 0.0072], [0.0312, 0.30600000000000005, 0.07680000000000001, 0.6072000000000001, 0.09, 0.17279999999999998], [0.0528, 0.008, 0.08400000000000002, 0.0096, 0.42, 0.031200000000000002], [0.0072, 0.07200000000000001, 0.016000000000000004, 0.11039999999999998, 0.18, 0.7488]], 'B': [[[0.384, 0.06720000000000001, 0.3268], [0.12479999999999998, 0.0288, 0.1596], [0.064, 0.022400000000000003, 0.41279999999999994], [0.020800000000000003, 0.0096, 0.20159999999999997], [0.048, 0.06160000000000001, 0.258], [0.0156, 0.0264, 0.126]], [[0.096, 0.17279999999999998, 0.053200000000000004], [0.35519999999999996, 0.2112, 0.22039999999999998], [0.016, 0.0576, 0.06720000000000001], [0.0592, 0.0704, 0.2784], [0.012, 0.15839999999999999, 0.042], [0.044399999999999995, 0.1936, 0.174]], [[0.32000000000000006, 0.168, 0.3096], [0.104, 0.072, 0.1512], [0.32000000000000006, 0.11200000000000002, 0.2924], [0.10400000000000001, 0.048, 0.1428], [0.24, 0.11200000000000002, 0.3956], [0.078, 0.048, 0.1932]], [[0.08000000000000002, 0.432, 0.0504], [0.296, 0.528, 0.20879999999999999], [0.08000000000000002, 0.288, 0.0476], [0.296, 0.35200000000000004, 0.19720000000000001], [0.06, 0.288, 0.06440000000000001], [0.222, 0.35200000000000004, 0.2668]], [[0.096, 0.044800000000000006, 0.2236], [0.031199999999999995, 0.0192, 0.1092], [0.416, 0.1456, 0.1548], [0.13520000000000001, 0.0624, 0.0756], [0.512, 0.10640000000000001, 0.2064], [0.16640000000000002, 0.0456, 0.10079999999999999]], [[0.024, 0.1152, 0.0364], [0.08879999999999999, 0.1408, 0.1508], [0.104, 0.3744, 0.025199999999999997], [0.38480000000000003, 0.4576, 0.10439999999999999], [0.128, 0.2736, 0.033600000000000005], [0.4736, 0.33440000000000003, 0.1392]]], 'C': [-3.1, -1.3000000000000003, -0.20000000000000007, 1.6, 1.2000000000000002, 3.0], 'D': [0.5616, 0.15839999999999999, 0.1482, 0.0418, 0.0702, 0.019799999999999998], 'E': [0.6, 0.28, 0.12]}, 'structured_pomdp': {'matrices': {'A_market': [[[0.68, 0.58], [0.42, 0.22], [0.1, 0.04]], [[0.26, 0.34], [0.48, 0.66], [0.3, 0.18]], [[0.06, 0.08], [0.1, 0.12], [0.6, 0.78]]], 'A_evidence': [[[0.88, 0.1], [0.84, 0.08], [0.7, 0.04]], [[0.12, 0.9], [0.16, 0.92], [0.3, 0.96]]], 'B_round': [[[0.48, 0.08, 0.06], [0.4, 0.4, 0.3], [0.12, 0.52, 0.64]], [[0.24, 0.08, 0.22], [0.6, 0.4, 0.4], [0.16, 0.52, 0.38]], [[0.38, 0.48, 0.3], [0.36, 0.34, 0.46], [0.26, 0.18, 0.24]]], 'B_verification': [[[0.8, 0.26], [0.2, 0.74]], [[0.28, 0.12], [0.72, 0.88]], [[0.86, 0.42], [0.14, 0.58]]], 'C_market': [-2.2, 0.7, 2.1], 'C_evidence': [-0.9, 0.9], 'D_round': [0.72, 0.19, 0.09], 'D_verification': [0.78, 0.22], 'E': [0.6, 0.28, 0.12]}, 'matrix_provenance': {'A_market': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_evidence': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_round': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_verification': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_market': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_evidence': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_round': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_verification': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_evidence', 'A_market'], 'shape': [6, 6], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.5984, 0.05799999999999998, 0.3528, 0.017599999999999998, 0.06999999999999999, 0.0016], [0.0816, 0.5219999999999999, 0.06720000000000001, 0.20239999999999994, 0.03, 0.0384], [0.2288, 0.033999999999999996, 0.4032, 0.05279999999999999, 0.21, 0.0072], [0.0312, 0.306, 0.07680000000000001, 0.6072, 0.09, 0.17279999999999998], [0.0528, 0.007999999999999998, 0.08400000000000002, 0.009599999999999997, 0.42, 0.031200000000000002], [0.0072, 0.072, 0.016000000000000004, 0.11039999999999997, 0.18, 0.7488]]}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_round', 'B_verification'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_evidence', 'C_market'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_round', 'D_verification'], 'shape': [6], 'derived': True}}, 'state_factors': [{'name': 's_round', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_verification', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_market', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_evidence', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'adapter_notes': []}, 'matrix_provenance': {'A_market': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_evidence': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_round': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_verification': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_market': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_evidence': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_round': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_verification': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_evidence', 'A_market'], 'shape': [6, 6], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.5984, 0.05799999999999998, 0.3528, 0.017599999999999998, 0.06999999999999999, 0.0016], [0.0816, 0.5219999999999999, 0.06720000000000001, 0.20239999999999994, 0.03, 0.0384], [0.2288, 0.033999999999999996, 0.4032, 0.05279999999999999, 0.21, 0.0072], [0.0312, 0.306, 0.07680000000000001, 0.6072, 0.09, 0.17279999999999998], [0.0528, 0.007999999999999998, 0.08400000000000002, 0.009599999999999997, 0.42, 0.031200000000000002], [0.0072, 0.072, 0.016000000000000004, 0.11039999999999997, 0.18, 0.7488]]}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_round', 'B_verification'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_evidence', 'C_market'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_round', 'D_verification'], 'shape': [6], 'derived': True}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's_round', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 's_verification', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'o_market', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 'o_evidence', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'u', 'dimensions': [3, 1], 'type': 'float', 'comment': None}], 'connections': [{'source': 'D_round', 'relation': '>', 'target': 's_round'}, {'source': 'D_verification', 'relation': '>', 'target': 's_verification'}, {'source': '(s_round,u)', 'relation': '>', 'target': 'B_round'}, {'source': '(s_verification,u)', 'relation': '>', 'target': 'B_verification'}, {'source': '(s_round,s_verification)', 'relation': '>', 'target': 'A_market'}, {'source': 'A_market', 'relation': '>', 'target': 'o_market'}, {'source': 'C_market', 'relation': '>', 'target': 'o_market'}, {'source': '(s_round,s_verification)', 'relation': '>', 'target': 'A_evidence'}, {'source': 'A_evidence', 'relation': '>', 'target': 'o_evidence'}, {'source': 'C_evidence', 'relation': '>', 'target': 'o_evidence'}, {'source': 'B_round', 'relation': '>', 'target': 's_round'}, {'source': 'B_verification', 'relation': '>', 'target': 's_verification'}], 'ontology_mapping': {'s_round': 'HiddenStateFactor0', 's_verification': 'HiddenStateFactor1', 'o_market': 'ObservationModality0', 'o_evidence': 'ObservationModality1', 'u': 'Action', 'A_market': 'LikelihoodMatrixModality0', 'A_evidence': 'LikelihoodMatrixModality1', 'B_round': 'TransitionMatrixFactor0', 'B_verification': 'TransitionMatrixFactor1', 'C_market': 'PreferenceModality0', 'C_evidence': 'PreferenceModality1', 'D_round': 'PriorFactor0', 'D_verification': 'PriorFactor1', 'E': 'Habit'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Factored categorical POMDP for Permissioned Seed-Round Matching:\n# Joint hidden state s = (s_round, s_verification) with cardinalities 3 x 2 = 6;\n# joint observation o = (o_market, o_evidence) with cardinalities 3 x 2 = 6.\n# Likelihood factorizes across modalities:\n#   P(o | s) = A_market[o_market | s_round, s_verification] * A_evidence[o_evidence | s_round, s_verification]\n# Transition factorizes across state factors:\n#   P(s' | s, u) = B_round[s_round' | s_round, u] * B_verification[s_verification' | s_verification, u]\n# Preference sums across modalities:\n#   C(o) = C_market[o_market] + C_evidence[o_evidence] = (-2.20,0.70,2.10)[market] + (-0.90,0.90)[evidence].\n# Belief update after observation o_t and previous action u_{t-1}:\n#   q(s_t) propto [prod_m A_m[o_{m,t} | s_t]] * sum_{s_{t-1}} [prod_f B_f[s_{f,t} | s_{f,t-1}, u_{t-1}]] q(s_{t-1}).\n# Expected utility, state information gain, and one-step policy posterior:\n#   EU(u) = sum_o q(o | u) C(o);  IG(u) = I(S'; O | u);\n#   neg-EFE(u) = EU(u) + IG(u);  q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)).\n#\n# Manual list work (u0) is slow from unmatched (0.48 stays unmatched) but closes staging at 0.52 and sustains cleared terms at 0.64 through a person who signs; the permissioned call (u1) verifies unverified data (0.72), moves unmatched to staging (0.60) and staging to cleared (0.52), refreshes the next milestone from cleared (0.40 staging, 0.22 unmatched), and is invisible enough that staging often reads silent (A_market silence 0.22/0.42). Public listing (u2) broadcasts but leaks: staging to unmatched 0.48, cleared to unmatched 0.30, and verified data degrades to unverified 0.42. The o_evidence modality separates connected-system verification from proxy/résumé claims so stage and verification depth are inferred jointly.\n#\n# Exact t=0 policy values and t=1 belief updates are generated from these committed factorized\n# matrices in evidence/worked_examples/M33.json and the manuscript table; they are\n# not hand-copied here.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Permissioned Seed-Round Matching'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Permissioned Seed-Round Matching')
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
