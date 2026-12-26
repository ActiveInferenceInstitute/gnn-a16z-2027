#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Mutual-Consent Introduction Agent\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Mutual-Consent Introduction Agent\nDescription:  \n\nState Space:\n  - Hidden States: 6\n  - Observations:  6\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.5903999999999999, 0.42160000000000003, 0.1508, 0.04760000000000001, 0.048, 0.0048], [0.1296, 0.1984, 0.1092, 0.09240000000000001, 0.072, 0.0352], [0.19679999999999995, 0.21760000000000002, 0.3828, 0.22440000000000002, 0.11200000000000002, 0.0192], [0.043199999999999995, 0.1024, 0.2772, 0.43560000000000004, 0.168, 0.1408], [0.032799999999999996, 0.0408, 0.0464, 0.068, 0.24, 0.096], [0.007199999999999999, 0.0192, 0.0336, 0.132, 0.36, 0.7040000000000001]]
    B_data = [[[0.2516, 0.29119999999999996, 0.528], [0.0884, 0.0896, 0.176], [0.19240000000000002, 0.041600000000000005, 0.3036], [0.06760000000000001, 0.0128, 0.10119999999999998], [0.10360000000000001, 0.052000000000000005, 0.0396], [0.0364, 0.016000000000000004, 0.0132]], [[0.0884, 0.2688, 0.272], [0.2516, 0.4703999999999999, 0.624], [0.06760000000000001, 0.0384, 0.15639999999999998], [0.19240000000000002, 0.0672, 0.3588], [0.0364, 0.048, 0.0204], [0.10360000000000001, 0.08400000000000002, 0.0468]], [[0.4291999999999999, 0.17679999999999998, 0.10560000000000001], [0.1508, 0.05439999999999999, 0.035199999999999995], [0.444, 0.156, 0.26399999999999996], [0.156, 0.048, 0.08800000000000001], [0.3256, 0.16640000000000002, 0.1056], [0.1144, 0.05120000000000001, 0.0352]], [[0.1508, 0.16319999999999998, 0.054400000000000004], [0.4291999999999999, 0.28559999999999997, 0.12479999999999998], [0.156, 0.144, 0.13599999999999998], [0.444, 0.252, 0.31200000000000006], [0.1144, 0.1536, 0.0544], [0.3256, 0.26880000000000004, 0.12480000000000001]], [[0.059199999999999996, 0.05199999999999999, 0.026400000000000003], [0.020800000000000003, 0.015999999999999997, 0.008799999999999999], [0.10360000000000001, 0.3224, 0.0924], [0.0364, 0.0992, 0.0308], [0.31079999999999997, 0.3016, 0.5148], [0.1092, 0.09280000000000001, 0.1716]], [[0.020800000000000003, 0.04799999999999999, 0.013600000000000001], [0.059199999999999996, 0.08399999999999998, 0.031199999999999995], [0.0364, 0.2976, 0.047599999999999996], [0.10360000000000001, 0.5207999999999999, 0.1092], [0.1092, 0.2784, 0.26520000000000005], [0.31079999999999997, 0.4872, 0.6084]]]
    C_data = [-2.9, -2.0, -0.45, 0.45, 2.0, 2.9]
    D_data = [0.4608, 0.17920000000000003, 0.17279999999999998, 0.06720000000000001, 0.08639999999999999, 0.033600000000000005]
    E_data = [0.42, 0.24, 0.34]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Mutual-Consent Introduction Agent', 'model_name': 'Mutual-Consent Introduction Agent', 'description': "A factored categorical Active Inference model of Erik Torenberg's agent-mediated introduction thesis, in which a personal introduction agent advances potential connections under scarce attention. State factor s_consent has levels unsurfaced, identified, and mutual_yes while s_trust tracks fragile_attention versus earned_trust; consent and trust can vary independently because a promising overlap can appear before either side's agent has compared preferences. Modalities o_signal (no_or_decline, one_sided, mutual_yes_signal) and o_attention (cold_or_unread, warm_reply) provide noisy interest and attention readouts across all state combinations; one-sided signals dominate identified overlap (0.66) and mutual yes is rare before confirmation (0.08/0.20). Actions are u[0] Scan overlaps, u[1] Private agent comparison, and u[2] Make introduction. Log-preferences C_signal = (-2.4, 0.05, 2.5) and C_attention = (-0.5, 0.4) penalize decline/cold outreach and reward mutual yes and warm replies, while D_consent = (0.64, 0.24, 0.12), D_trust = (0.72, 0.28), and E = (0.42, 0.24, 0.34) start mostly unsurfaced and attention-fragile with habit toward scanning/direct intros; this is an illustrative factored categorical POMDP, not an empirical forecast.", 'gnn_section': 'ActInfFactored', 'model_parameters': {'num_hidden_states': 6, 'num_obs': 6, 'num_actions': 3, 'num_factors': 2, 'num_modalities': 2, 'num_control_factors': 1, 'b_tensor_order_consent': 'action_next_state_previous_state', 'b_tensor_order_trust': 'action_next_state_previous_state', 'num_timesteps': 12, 'gamma': 16.0, 'b_tensor_order': 'next_state_previous_state_action', 'num_state_factors': 2, 'state_factors': [{'name': 's_consent', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_trust', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_signal', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_attention', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.5903999999999999, 0.42160000000000003, 0.1508, 0.04760000000000001, 0.048, 0.0048], [0.1296, 0.1984, 0.1092, 0.09240000000000001, 0.072, 0.0352], [0.19679999999999995, 0.21760000000000002, 0.3828, 0.22440000000000002, 0.11200000000000002, 0.0192], [0.043199999999999995, 0.1024, 0.2772, 0.43560000000000004, 0.168, 0.1408], [0.032799999999999996, 0.0408, 0.0464, 0.068, 0.24, 0.096], [0.007199999999999999, 0.0192, 0.0336, 0.132, 0.36, 0.7040000000000001]], 'B': [[[0.2516, 0.29119999999999996, 0.528], [0.0884, 0.0896, 0.176], [0.19240000000000002, 0.041600000000000005, 0.3036], [0.06760000000000001, 0.0128, 0.10119999999999998], [0.10360000000000001, 0.052000000000000005, 0.0396], [0.0364, 0.016000000000000004, 0.0132]], [[0.0884, 0.2688, 0.272], [0.2516, 0.4703999999999999, 0.624], [0.06760000000000001, 0.0384, 0.15639999999999998], [0.19240000000000002, 0.0672, 0.3588], [0.0364, 0.048, 0.0204], [0.10360000000000001, 0.08400000000000002, 0.0468]], [[0.4291999999999999, 0.17679999999999998, 0.10560000000000001], [0.1508, 0.05439999999999999, 0.035199999999999995], [0.444, 0.156, 0.26399999999999996], [0.156, 0.048, 0.08800000000000001], [0.3256, 0.16640000000000002, 0.1056], [0.1144, 0.05120000000000001, 0.0352]], [[0.1508, 0.16319999999999998, 0.054400000000000004], [0.4291999999999999, 0.28559999999999997, 0.12479999999999998], [0.156, 0.144, 0.13599999999999998], [0.444, 0.252, 0.31200000000000006], [0.1144, 0.1536, 0.0544], [0.3256, 0.26880000000000004, 0.12480000000000001]], [[0.059199999999999996, 0.05199999999999999, 0.026400000000000003], [0.020800000000000003, 0.015999999999999997, 0.008799999999999999], [0.10360000000000001, 0.3224, 0.0924], [0.0364, 0.0992, 0.0308], [0.31079999999999997, 0.3016, 0.5148], [0.1092, 0.09280000000000001, 0.1716]], [[0.020800000000000003, 0.04799999999999999, 0.013600000000000001], [0.059199999999999996, 0.08399999999999998, 0.031199999999999995], [0.0364, 0.2976, 0.047599999999999996], [0.10360000000000001, 0.5207999999999999, 0.1092], [0.1092, 0.2784, 0.26520000000000005], [0.31079999999999997, 0.4872, 0.6084]]], 'C': [-2.9, -2.0, -0.45, 0.45, 2.0, 2.9], 'D': [0.4608, 0.17920000000000003, 0.17279999999999998, 0.06720000000000001, 0.08639999999999999, 0.033600000000000005], 'E': [0.42, 0.24, 0.34]}, 'structured_pomdp': {'matrices': {'A_signal': [[[0.72, 0.62], [0.26, 0.14], [0.12, 0.04]], [[0.24, 0.32], [0.66, 0.66], [0.28, 0.16]], [[0.04, 0.06], [0.08, 0.2], [0.6, 0.8]]], 'A_attention': [[[0.82, 0.68], [0.58, 0.34], [0.4, 0.12]], [[0.18, 0.32], [0.42, 0.66], [0.6, 0.88]]], 'B_consent': [[[0.34, 0.26, 0.14], [0.58, 0.6, 0.44], [0.08, 0.14, 0.42]], [[0.56, 0.08, 0.1], [0.34, 0.3, 0.32], [0.1, 0.62, 0.58]], [[0.8, 0.46, 0.06], [0.16, 0.4, 0.16], [0.04, 0.14, 0.78]]], 'B_trust': [[[0.74, 0.26], [0.26, 0.74]], [[0.52, 0.16], [0.48, 0.84]], [[0.66, 0.22], [0.34, 0.78]]], 'C_signal': [-2.4, 0.05, 2.5], 'C_attention': [-0.5, 0.4], 'D_consent': [0.64, 0.24, 0.12], 'D_trust': [0.72, 0.28], 'E': [0.42, 0.24, 0.34]}, 'matrix_provenance': {'A_signal': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_attention': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_consent': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': True, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_trust': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_signal': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_attention': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_consent': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_trust': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_attention', 'A_signal'], 'shape': [6, 6], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.5904, 0.4215999999999999, 0.1508, 0.04760000000000001, 0.048, 0.0048], [0.12960000000000002, 0.19839999999999994, 0.1092, 0.09240000000000001, 0.072, 0.0352], [0.1968, 0.21759999999999996, 0.3828, 0.22440000000000002, 0.11200000000000002, 0.0192], [0.0432, 0.10239999999999998, 0.2772, 0.43560000000000004, 0.168, 0.1408], [0.0328, 0.040799999999999996, 0.0464, 0.068, 0.24, 0.096], [0.007200000000000001, 0.019199999999999995, 0.0336, 0.132, 0.36, 0.7040000000000001]]}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_consent', 'B_trust'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_attention', 'C_signal'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_consent', 'D_trust'], 'shape': [6], 'derived': True}}, 'state_factors': [{'name': 's_consent', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_trust', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_signal', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_attention', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'adapter_notes': []}, 'matrix_provenance': {'A_signal': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_attention': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_consent': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': True, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_trust': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_signal': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_attention': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_consent': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_trust': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_attention', 'A_signal'], 'shape': [6, 6], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.5904, 0.4215999999999999, 0.1508, 0.04760000000000001, 0.048, 0.0048], [0.12960000000000002, 0.19839999999999994, 0.1092, 0.09240000000000001, 0.072, 0.0352], [0.1968, 0.21759999999999996, 0.3828, 0.22440000000000002, 0.11200000000000002, 0.0192], [0.0432, 0.10239999999999998, 0.2772, 0.43560000000000004, 0.168, 0.1408], [0.0328, 0.040799999999999996, 0.0464, 0.068, 0.24, 0.096], [0.007200000000000001, 0.019199999999999995, 0.0336, 0.132, 0.36, 0.7040000000000001]]}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_consent', 'B_trust'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_attention', 'C_signal'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_consent', 'D_trust'], 'shape': [6], 'derived': True}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's_consent', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 's_trust', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'o_signal', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 'o_attention', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'u', 'dimensions': [3, 1], 'type': 'float', 'comment': None}], 'connections': [{'source': 'D_consent', 'relation': '>', 'target': 's_consent'}, {'source': '(s_consent,u)', 'relation': '>', 'target': 'B_consent'}, {'source': 'B_consent', 'relation': '>', 'target': 's_consent'}, {'source': 'D_trust', 'relation': '>', 'target': 's_trust'}, {'source': '(s_trust,u)', 'relation': '>', 'target': 'B_trust'}, {'source': 'B_trust', 'relation': '>', 'target': 's_trust'}, {'source': '(s_consent,s_trust)', 'relation': '>', 'target': 'A_signal'}, {'source': 'A_signal', 'relation': '>', 'target': 'o_signal'}, {'source': 'C_signal', 'relation': '>', 'target': 'o_signal'}, {'source': '(s_consent,s_trust)', 'relation': '>', 'target': 'A_attention'}, {'source': 'A_attention', 'relation': '>', 'target': 'o_attention'}, {'source': 'C_attention', 'relation': '>', 'target': 'o_attention'}], 'ontology_mapping': {'s_consent': 'HiddenStateFactor0', 's_trust': 'HiddenStateFactor1', 'o_signal': 'ObservationModality0', 'o_attention': 'ObservationModality1', 'u': 'Action', 'A_signal': 'LikelihoodMatrixModality0', 'A_attention': 'LikelihoodMatrixModality1', 'B_consent': 'TransitionMatrixFactor0', 'B_trust': 'TransitionMatrixFactor1', 'C_signal': 'PreferenceModality0', 'C_attention': 'PreferenceModality1', 'D_consent': 'PriorFactor0', 'D_trust': 'PriorFactor1', 'E': 'Habit'}, 'time': 'Dynamic\nDiscreteTime=t\nModelTimeHorizon=12', 'equations': "# Factored categorical POMDP with joint hidden state s = (s_consent, s_trust) and joint observation o = (o_signal, o_attention).\n# Generative factorization: P(o | s) = A_signal[o_signal | s_consent,s_trust] * A_attention[o_attention | s_consent,s_trust].\n# Action-conditioned transitions: P(s' | s, u) = B_consent[s_consent' | s_consent, u] * B_trust[s_trust' | s_trust, u].\n# Observation log-preference (additive across modalities): C(o) = C_signal[o_signal] + C_attention[o_attention], with C_signal = {(-2.400, 0.050, 2.500)}; C_attention = {(-0.500, 0.400)}.\n# Joint belief prediction and update: q(s') = sum_s [prod_f B_f[s_f'|s_f,u]] q(s); after observing o_t, q(s_t) is proportional to [prod_m A_m[o_m | s_t]] q(s_t | u_{t-1}).\n# Expected utility (pragmatic value): EU(u) = E_{q(o|u)}[sum_m C_m[o_m]] = sum_m sum_{o_m} q(o_m | u) C_m[o_m].\n# Expected state information gain (epistemic value): IG(u) = I(S'; O) = sum_{s',o} q(s') A(o | s') log( A(o | s') / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention): neg-EFE(u) = EU(u) + IG(u), pragmatic EU plus epistemic IG.\n# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.420, 0.240, 0.340)} and gamma = 16.\n# Mechanism: u[0] scanning surfaces candidate overlaps; u[1] private agent comparison confirms mutual consent while building earned trust; u[2] introduction risks decline and trust damage when consent or trust is fragile but converts confirmed mutual consent into a durable connection.\n# Exact t=0/t=1 worked values and seed traces are generated in evidence/worked_examples/M12.json and the manuscript table.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Mutual-Consent Introduction Agent'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Mutual-Consent Introduction Agent')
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
