#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Conversational Offline Marketplace\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Conversational Offline Marketplace\nDescription:  \n\nState Space:\n  - Hidden States: 6\n  - Observations:  6\n  - Actions:       4\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.7568000000000001, 0.3456, 0.2688, 0.0252, 0.1, 0.0016], [0.10320000000000001, 0.2944, 0.1512, 0.1148, 0.1, 0.0184], [0.10560000000000001, 0.162, 0.33280000000000004, 0.1368, 0.19, 0.016], [0.014400000000000001, 0.138, 0.1872, 0.6232, 0.19, 0.18400000000000002], [0.017600000000000005, 0.0324, 0.0384, 0.018, 0.21, 0.062400000000000004], [0.0024000000000000002, 0.0276, 0.021599999999999998, 0.082, 0.21, 0.7176]]
    B_data = [[[0.6216, 0.1344, 0.22, 0.36], [0.35279999999999995, 0.064, 0.08800000000000001, 0.1872], [0.3552, 0.058800000000000005, 0.04, 0.06], [0.2016, 0.028000000000000004, 0.016, 0.0312], [0.1184, 0.07560000000000001, 0.08000000000000002, 0.08], [0.0672, 0.036, 0.032, 0.041600000000000005]], [[0.21840000000000004, 0.1856, 0.22, 0.36], [0.4871999999999999, 0.256, 0.35200000000000004, 0.5327999999999999], [0.1248, 0.08120000000000001, 0.04, 0.06], [0.2784, 0.11200000000000002, 0.064, 0.08879999999999999], [0.041600000000000005, 0.1044, 0.08000000000000002, 0.08], [0.0928, 0.144, 0.128, 0.11839999999999999]], [[0.0888, 0.26039999999999996, 0.23, 0.11], [0.050399999999999986, 0.124, 0.09200000000000001, 0.057199999999999994], [0.3108, 0.26039999999999996, 0.3, 0.17], [0.1764, 0.124, 0.12, 0.0884], [0.35519999999999996, 0.21000000000000002, 0.21000000000000002, 0.24], [0.20159999999999995, 0.1, 0.084, 0.12479999999999998]], [[0.031200000000000002, 0.3596, 0.23, 0.11], [0.0696, 0.496, 0.36800000000000005, 0.1628], [0.1092, 0.3596, 0.3, 0.17], [0.2436, 0.496, 0.48, 0.2516], [0.1248, 0.29000000000000004, 0.21000000000000002, 0.24], [0.2784, 0.4, 0.336, 0.35519999999999996]], [[0.029600000000000005, 0.025199999999999997, 0.05, 0.03], [0.0168, 0.012, 0.020000000000000004, 0.015599999999999998], [0.07400000000000001, 0.10079999999999999, 0.16, 0.27], [0.04200000000000001, 0.048, 0.064, 0.14040000000000002], [0.26639999999999997, 0.13440000000000002, 0.21000000000000002, 0.18], [0.1512, 0.064, 0.084, 0.0936]], [[0.010400000000000003, 0.0348, 0.05, 0.03], [0.0232, 0.048, 0.08000000000000002, 0.044399999999999995], [0.026000000000000002, 0.1392, 0.16, 0.27], [0.05800000000000001, 0.192, 0.256, 0.3996], [0.0936, 0.18560000000000001, 0.21000000000000002, 0.18], [0.20879999999999996, 0.256, 0.336, 0.26639999999999997]]]
    C_data = [-2.6, -0.3999999999999999, -0.4, 1.8, 1.3000000000000003, 3.5]
    D_data = [0.4588, 0.2812, 0.124, 0.07600000000000001, 0.0372, 0.0228]
    E_data = [0.34, 0.3, 0.2, 0.16]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Conversational Offline Marketplace', 'model_name': 'Conversational Offline Marketplace', 'description': 'An AI procurement agent acting for a customer decides how to onboard, contact, question, and coordinate offline vendors. The model is an illustrative factored categorical POMDP with exactly two state factors: s_supply_state (Supply state, size 3: unlisted_supply/conversational_quote/coordinated_purchase) and s_thread_health (Thread health, size 2: stalled_ghosting/responsive_thread), giving 6 joint states. Two observation modalities separate o_transaction_readout (Transaction readout, size 3: unlisted_or_stalled/quote_gathered/purchase_completed) and o_vendor_cue (Vendor cue, size 2: auto_reply_or_silence/prompt_vendor_confirmation). One control factor chooses among 4 actions (u0 Require formal onboarding, u1 Contact existing channels, u2 Clarify and compare quotes, u3 Coordinate purchase); preference is C_transaction_readout=(-1.7, 0.5, 2.2) ranks purchase_completed over quote_gathered over unlisted_or_stalled; C_vendor_cue=(-0.9, 1.3) prefers prompt_vendor_confirmation over auto_reply_or_silence. Prior is D_supply_state=(0.74, 0.20, 0.06) reflects an economy mostly unlisted and never onboarded; D_thread_health=(0.62, 0.38) starts mostly stalled/ghosted, making joint prior concentrate on unlisted/stalled supply. Habit is E=(0.34, 0.30, 0.20, 0.16) reflects habits of requiring onboarding and contacting existing channels, with lower habit for systematic quote clarification and final coordination. This is an illustrative factored categorical POMDP, not an empirical forecast; matrix values are authored illustrative priors, not fitted estimates.', 'gnn_section': 'ActInfFactored', 'model_parameters': {'num_hidden_states': 6, 'num_obs': 6, 'num_actions': 4, 'num_factors': 2, 'num_modalities': 2, 'num_control_factors': 1, 'b_tensor_order_supply_state': 'action_next_state_previous_state', 'b_tensor_order_thread_health': 'action_next_state_previous_state', 'num_hidden_states_supply_state': 3, 'num_hidden_states_thread_health': 2, 'num_obs_transaction_readout': 3, 'num_obs_vendor_cue': 2, 'num_timesteps': 14, 'gamma': 16.0, 'b_tensor_order': 'next_state_previous_state_action', 'num_state_factors': 2, 'state_factors': [{'name': 's_supply_state', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_thread_health', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_transaction_readout', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_vendor_cue', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 4, 'dimensions': [4, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.7568000000000001, 0.3456, 0.2688, 0.0252, 0.1, 0.0016], [0.10320000000000001, 0.2944, 0.1512, 0.1148, 0.1, 0.0184], [0.10560000000000001, 0.162, 0.33280000000000004, 0.1368, 0.19, 0.016], [0.014400000000000001, 0.138, 0.1872, 0.6232, 0.19, 0.18400000000000002], [0.017600000000000005, 0.0324, 0.0384, 0.018, 0.21, 0.062400000000000004], [0.0024000000000000002, 0.0276, 0.021599999999999998, 0.082, 0.21, 0.7176]], 'B': [[[0.6216, 0.1344, 0.22, 0.36], [0.35279999999999995, 0.064, 0.08800000000000001, 0.1872], [0.3552, 0.058800000000000005, 0.04, 0.06], [0.2016, 0.028000000000000004, 0.016, 0.0312], [0.1184, 0.07560000000000001, 0.08000000000000002, 0.08], [0.0672, 0.036, 0.032, 0.041600000000000005]], [[0.21840000000000004, 0.1856, 0.22, 0.36], [0.4871999999999999, 0.256, 0.35200000000000004, 0.5327999999999999], [0.1248, 0.08120000000000001, 0.04, 0.06], [0.2784, 0.11200000000000002, 0.064, 0.08879999999999999], [0.041600000000000005, 0.1044, 0.08000000000000002, 0.08], [0.0928, 0.144, 0.128, 0.11839999999999999]], [[0.0888, 0.26039999999999996, 0.23, 0.11], [0.050399999999999986, 0.124, 0.09200000000000001, 0.057199999999999994], [0.3108, 0.26039999999999996, 0.3, 0.17], [0.1764, 0.124, 0.12, 0.0884], [0.35519999999999996, 0.21000000000000002, 0.21000000000000002, 0.24], [0.20159999999999995, 0.1, 0.084, 0.12479999999999998]], [[0.031200000000000002, 0.3596, 0.23, 0.11], [0.0696, 0.496, 0.36800000000000005, 0.1628], [0.1092, 0.3596, 0.3, 0.17], [0.2436, 0.496, 0.48, 0.2516], [0.1248, 0.29000000000000004, 0.21000000000000002, 0.24], [0.2784, 0.4, 0.336, 0.35519999999999996]], [[0.029600000000000005, 0.025199999999999997, 0.05, 0.03], [0.0168, 0.012, 0.020000000000000004, 0.015599999999999998], [0.07400000000000001, 0.10079999999999999, 0.16, 0.27], [0.04200000000000001, 0.048, 0.064, 0.14040000000000002], [0.26639999999999997, 0.13440000000000002, 0.21000000000000002, 0.18], [0.1512, 0.064, 0.084, 0.0936]], [[0.010400000000000003, 0.0348, 0.05, 0.03], [0.0232, 0.048, 0.08000000000000002, 0.044399999999999995], [0.026000000000000002, 0.1392, 0.16, 0.27], [0.05800000000000001, 0.192, 0.256, 0.3996], [0.0936, 0.18560000000000001, 0.21000000000000002, 0.18], [0.20879999999999996, 0.256, 0.336, 0.26639999999999997]]], 'C': [-2.6, -0.3999999999999999, -0.4, 1.8, 1.3000000000000003, 3.5], 'D': [0.4588, 0.2812, 0.124, 0.07600000000000001, 0.0372, 0.0228], 'E': [0.34, 0.3, 0.2, 0.16]}, 'structured_pomdp': {'matrices': {'A_transaction_readout': [[[0.86, 0.64], [0.42, 0.14], [0.2, 0.02]], [[0.12, 0.3], [0.52, 0.76], [0.38, 0.2]], [[0.02, 0.06], [0.06, 0.1], [0.42, 0.78]]], 'A_vendor_cue': [[[0.88, 0.54], [0.64, 0.18], [0.5, 0.08]], [[0.12, 0.46], [0.36, 0.82], [0.5, 0.92]]], 'B_supply_state': [[[0.84, 0.48, 0.16], [0.12, 0.42, 0.48], [0.04, 0.1, 0.36]], [[0.32, 0.14, 0.18], [0.62, 0.62, 0.5], [0.06, 0.24, 0.32]], [[0.44, 0.08, 0.16], [0.46, 0.6, 0.42], [0.1, 0.32, 0.42]], [[0.72, 0.12, 0.16], [0.22, 0.34, 0.48], [0.06, 0.54, 0.36]]], 'B_thread_health': [[[0.74, 0.42], [0.26, 0.58]], [[0.42, 0.2], [0.58, 0.8]], [[0.5, 0.2], [0.5, 0.8]], [[0.5, 0.26], [0.5, 0.74]]], 'C_transaction_readout': [-1.7, 0.5, 2.2], 'C_vendor_cue': [-0.9, 1.3], 'D_supply_state': [0.74, 0.2, 0.06], 'D_thread_health': [0.62, 0.38], 'E': [0.34, 0.3, 0.2, 0.16]}, 'matrix_provenance': {'A_transaction_readout': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_vendor_cue': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_supply_state': {'source': 'InitialParameterization', 'shape': [4, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [4, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 4], 'orientation_transformed': True, 'normalized': True, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_thread_health': {'source': 'InitialParameterization', 'shape': [4, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [4, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 4], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_transaction_readout': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_vendor_cue': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_supply_state': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_thread_health': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [4], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_transaction_readout', 'A_vendor_cue'], 'shape': [6, 6], 'derived': True}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_supply_state', 'B_thread_health'], 'shape': [6, 6, 4], 'derived': True, 'factor_action_counts': [4, 4], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_transaction_readout', 'C_vendor_cue'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_supply_state', 'D_thread_health'], 'shape': [6], 'derived': True}}, 'state_factors': [{'name': 's_supply_state', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_thread_health', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_transaction_readout', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_vendor_cue', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 4, 'dimensions': [4, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'adapter_notes': []}, 'matrix_provenance': {'A_transaction_readout': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_vendor_cue': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_supply_state': {'source': 'InitialParameterization', 'shape': [4, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [4, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 4], 'orientation_transformed': True, 'normalized': True, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_thread_health': {'source': 'InitialParameterization', 'shape': [4, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [4, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 4], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_transaction_readout': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_vendor_cue': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_supply_state': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_thread_health': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [4], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_transaction_readout', 'A_vendor_cue'], 'shape': [6, 6], 'derived': True}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_supply_state', 'B_thread_health'], 'shape': [6, 6, 4], 'derived': True, 'factor_action_counts': [4, 4], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_transaction_readout', 'C_vendor_cue'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_supply_state', 'D_thread_health'], 'shape': [6], 'derived': True}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's_supply_state', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 's_thread_health', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'o_transaction_readout', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 'o_vendor_cue', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'u', 'dimensions': [4, 1], 'type': 'float', 'comment': None}], 'connections': [{'source': 'D_supply_state', 'relation': '>', 'target': 's_supply_state'}, {'source': 'B_supply_state', 'relation': '>', 'target': 's_supply_state'}, {'source': '(s_supply_state,u)', 'relation': '>', 'target': 'B_supply_state'}, {'source': 'D_thread_health', 'relation': '>', 'target': 's_thread_health'}, {'source': 'B_thread_health', 'relation': '>', 'target': 's_thread_health'}, {'source': '(s_thread_health,u)', 'relation': '>', 'target': 'B_thread_health'}, {'source': '(s_supply_state,s_thread_health)', 'relation': '>', 'target': 'A_transaction_readout'}, {'source': 'A_transaction_readout', 'relation': '>', 'target': 'o_transaction_readout'}, {'source': 'C_transaction_readout', 'relation': '>', 'target': 'o_transaction_readout'}, {'source': '(s_supply_state,s_thread_health)', 'relation': '>', 'target': 'A_vendor_cue'}, {'source': 'A_vendor_cue', 'relation': '>', 'target': 'o_vendor_cue'}, {'source': 'C_vendor_cue', 'relation': '>', 'target': 'o_vendor_cue'}], 'ontology_mapping': {'s_supply_state': 'HiddenStateFactor0', 's_thread_health': 'HiddenStateFactor1', 'o_transaction_readout': 'ObservationModality0', 'o_vendor_cue': 'ObservationModality1', 'u': 'Action', 'A_transaction_readout': 'LikelihoodMatrixModality0', 'A_vendor_cue': 'LikelihoodMatrixModality1', 'B_supply_state': 'TransitionMatrixFactor0', 'B_thread_health': 'TransitionMatrixFactor1', 'C_transaction_readout': 'PreferenceModality0', 'C_vendor_cue': 'PreferenceModality1', 'D_supply_state': 'PriorFactor0', 'D_thread_health': 'PriorFactor1', 'E': 'Habit'}, 'time': 'Dynamic\nDiscreteTime=t\nModelTimeHorizon=14', 'equations': "# Factored categorical POMDP over two state factors and two observation modalities:\n# P(o_transaction_readout, o_vendor_cue | s_supply_state, s_thread_health) = A_transaction_readout[o | s] * A_vendor_cue[o | s]\n# P(s_supply_state', s_thread_health' | s_supply_state, s_thread_health, u) = B_supply_state[u] * B_thread_health[u]\n# Joint preference C(o) = C_transaction_readout[o_transaction_readout] + C_vendor_cue[o_vendor_cue]; joint prior D = D_supply_state x D_thread_health.\n# q(s_t) is the joint belief over the Cartesian product of state factors; prediction q(s') = (B_f0[u] x B_f1[u]) q(s), q(o|u) = A q(s').\n# Bayesian update: q(s_t) proportional to A(o_t | s) * predicted q(s_t).\n# EU(u) = sum_o q(o|u) C(o); IG(u) = I(S'; O) under predictive joint; neg-EFE(u) = EU(u) + IG(u).\n# Policy posterior: q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)); E=E=(0.34, 0.30, 0.20, 0.16) reflects habits of requiring onboarding and contacting existing channels, with lower habit for systematic quote clarification and final coordination. encoded numerically above.\n# Mechanism: B_supply_state (size 3): onboarding u0 stalls unlisted 0.84, pushes quotes back to unlisted 0.48 and degrades coordinated 0.36; contact u1 turns unlisted into quote 0.62 and reopens follow-up; clarify u2 moves quote to quote 0.60 with some completion 0.32; coordinate u3 stalls unlisted 0.72, converts quote to purchase 0.54 and resets completed 0.36 with follow-up quote 0.48. B_thread_health (size 2): contact/clarify sustain responsive threads strongly (0.80 responsive), onboarding stalls them (responsive holds only 0.58), and coordinate leaves threads partially quiet (responsive 0.74).", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 14)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Conversational Offline Marketplace'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Conversational Offline Marketplace')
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
