#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Engineered Serendipity Broker\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Engineered Serendipity Broker\nDescription:  \n\nState Space:\n  - Hidden States: 6\n  - Observations:  6\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.6396000000000001, 0.372, 0.1836, 0.048, 0.084, 0.012], [0.14040000000000002, 0.248, 0.1564, 0.11199999999999999, 0.11599999999999999, 0.048], [0.1476, 0.18, 0.2916, 0.186, 0.1932, 0.072], [0.032400000000000005, 0.12, 0.24840000000000004, 0.434, 0.2668, 0.288], [0.0328, 0.047999999999999994, 0.0648, 0.066, 0.1428, 0.11599999999999999], [0.007200000000000001, 0.032, 0.0552, 0.154, 0.19720000000000001, 0.46399999999999997]]
    B_data = [[[0.672, 0.1248, 0.21280000000000002], [0.32000000000000006, 0.078, 0.0608], [0.3864, 0.048, 0.022400000000000003], [0.18400000000000002, 0.03, 0.0064], [0.084, 0.0576, 0.06160000000000001], [0.04000000000000001, 0.036, 0.0176]], [[0.128, 0.13520000000000001, 0.5472], [0.48, 0.182, 0.6992], [0.0736, 0.052000000000000005, 0.0576], [0.276, 0.06999999999999999, 0.0736], [0.016, 0.0624, 0.15839999999999999], [0.06, 0.08399999999999999, 0.2024]], [[0.11760000000000001, 0.288, 0.0504], [0.05600000000000001, 0.18, 0.0144], [0.2856, 0.24, 0.0728], [0.136, 0.15, 0.020800000000000003], [0.252, 0.26880000000000004, 0.1736], [0.12, 0.168, 0.0496]], [[0.022400000000000003, 0.312, 0.1296], [0.084, 0.42, 0.1656], [0.054400000000000004, 0.26, 0.1872], [0.20400000000000001, 0.35, 0.23920000000000002], [0.047999999999999994, 0.2912, 0.44639999999999996], [0.18, 0.392, 0.5704]], [[0.05039999999999999, 0.06720000000000001, 0.016800000000000002], [0.024, 0.042, 0.0048], [0.168, 0.192, 0.18480000000000002], [0.08000000000000002, 0.12, 0.05280000000000001], [0.504, 0.1536, 0.044800000000000006], [0.24, 0.096, 0.0128]], [[0.0096, 0.0728, 0.043199999999999995], [0.036, 0.098, 0.0552], [0.032, 0.20800000000000002, 0.4752], [0.12, 0.27999999999999997, 0.6072000000000001], [0.09599999999999999, 0.16640000000000002, 0.1152], [0.36, 0.22399999999999998, 0.1472]]]
    C_data = [-2.05, -1.6500000000000001, 0.04999999999999999, 0.44999999999999996, 1.85, 2.25]
    D_data = [0.44880000000000003, 0.21120000000000003, 0.1632, 0.0768, 0.068, 0.032]
    E_data = [0.56, 0.28, 0.16]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Engineered Serendipity Broker', 'model_name': 'Engineered Serendipity Broker', 'description': "A factored categorical Active Inference model of Maggie Hsu's engineered serendipity thesis, in which an agentic serendipity broker routes an agent request toward adjacent information and shared watercooler spaces. State factor s_retrieval has levels narrow_loop, loose_exposure, and fruitful_thread while s_shared_space distinguishes private_stack from shared_space, because loose sharing and shared-membership exposure jointly shape whether unexpected context can connect. Modalities o_match (exact_echo, adjacent_signal, fruitful_match) and o_context (same_context, cross_context) report noisy match and novelty readouts across all state combinations; adjacent signals dominate loose exposure (0.62 shared) and still compete with fruitful matches even when fruitfulness is real. Actions are u[0] Precision retrieval, u[1] Fuzzy adjacent search, and u[2] Watercooler release. Log-preferences C_match = (-1.8, 0.3, 2.1) and C_context = (-0.25, 0.15) reward fruitful matches and mildly prefer cross-context discovery, with D_retrieval = (0.66, 0.24, 0.10), D_shared_space = (0.68, 0.32), and habit E = (0.56, 0.28, 0.16) starting mostly narrow/private with a precision-retrieval habit; this is an illustrative factored categorical POMDP, not an empirical forecast.", 'gnn_section': 'ActInfFactored', 'model_parameters': {'num_hidden_states': 6, 'num_obs': 6, 'num_actions': 3, 'num_factors': 2, 'num_modalities': 2, 'num_control_factors': 1, 'b_tensor_order_retrieval': 'action_next_state_previous_state', 'b_tensor_order_shared_space': 'action_next_state_previous_state', 'num_timesteps': 12, 'gamma': 16.0, 'b_tensor_order': 'next_state_previous_state_action', 'num_state_factors': 2, 'state_factors': [{'name': 's_retrieval', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_shared_space', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_match', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_context', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.6396000000000001, 0.372, 0.1836, 0.048, 0.084, 0.012], [0.14040000000000002, 0.248, 0.1564, 0.11199999999999999, 0.11599999999999999, 0.048], [0.1476, 0.18, 0.2916, 0.186, 0.1932, 0.072], [0.032400000000000005, 0.12, 0.24840000000000004, 0.434, 0.2668, 0.288], [0.0328, 0.047999999999999994, 0.0648, 0.066, 0.1428, 0.11599999999999999], [0.007200000000000001, 0.032, 0.0552, 0.154, 0.19720000000000001, 0.46399999999999997]], 'B': [[[0.672, 0.1248, 0.21280000000000002], [0.32000000000000006, 0.078, 0.0608], [0.3864, 0.048, 0.022400000000000003], [0.18400000000000002, 0.03, 0.0064], [0.084, 0.0576, 0.06160000000000001], [0.04000000000000001, 0.036, 0.0176]], [[0.128, 0.13520000000000001, 0.5472], [0.48, 0.182, 0.6992], [0.0736, 0.052000000000000005, 0.0576], [0.276, 0.06999999999999999, 0.0736], [0.016, 0.0624, 0.15839999999999999], [0.06, 0.08399999999999999, 0.2024]], [[0.11760000000000001, 0.288, 0.0504], [0.05600000000000001, 0.18, 0.0144], [0.2856, 0.24, 0.0728], [0.136, 0.15, 0.020800000000000003], [0.252, 0.26880000000000004, 0.1736], [0.12, 0.168, 0.0496]], [[0.022400000000000003, 0.312, 0.1296], [0.084, 0.42, 0.1656], [0.054400000000000004, 0.26, 0.1872], [0.20400000000000001, 0.35, 0.23920000000000002], [0.047999999999999994, 0.2912, 0.44639999999999996], [0.18, 0.392, 0.5704]], [[0.05039999999999999, 0.06720000000000001, 0.016800000000000002], [0.024, 0.042, 0.0048], [0.168, 0.192, 0.18480000000000002], [0.08000000000000002, 0.12, 0.05280000000000001], [0.504, 0.1536, 0.044800000000000006], [0.24, 0.096, 0.0128]], [[0.0096, 0.0728, 0.043199999999999995], [0.036, 0.098, 0.0552], [0.032, 0.20800000000000002, 0.4752], [0.12, 0.27999999999999997, 0.6072000000000001], [0.09599999999999999, 0.16640000000000002, 0.1152], [0.36, 0.22399999999999998, 0.1472]]], 'C': [-2.05, -1.6500000000000001, 0.04999999999999999, 0.44999999999999996, 1.85, 2.25], 'D': [0.44880000000000003, 0.21120000000000003, 0.1632, 0.0768, 0.068, 0.032], 'E': [0.56, 0.28, 0.16]}, 'structured_pomdp': {'matrices': {'A_match': [[[0.78, 0.62], [0.34, 0.16], [0.2, 0.06]], [[0.18, 0.3], [0.54, 0.62], [0.46, 0.36]], [[0.04, 0.08], [0.12, 0.22], [0.34, 0.58]]], 'A_context': [[[0.82, 0.6], [0.54, 0.3], [0.42, 0.2]], [[0.18, 0.4], [0.46, 0.7], [0.58, 0.8]]], 'B_retrieval': [[[0.8, 0.46, 0.1], [0.14, 0.34, 0.3], [0.06, 0.2, 0.6]], [[0.26, 0.1, 0.12], [0.6, 0.5, 0.56], [0.14, 0.4, 0.32]], [[0.76, 0.08, 0.22], [0.18, 0.26, 0.62], [0.06, 0.66, 0.16]]], 'B_shared_space': [[[0.84, 0.4], [0.16, 0.6]], [[0.48, 0.3], [0.52, 0.7]], [[0.28, 0.08], [0.72, 0.92]]], 'C_match': [-1.8, 0.3, 2.1], 'C_context': [-0.25, 0.15], 'D_retrieval': [0.66, 0.24, 0.1], 'D_shared_space': [0.68, 0.32], 'E': [0.56, 0.28, 0.16]}, 'matrix_provenance': {'A_match': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_context': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_retrieval': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_shared_space': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_match': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_context': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_retrieval': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_shared_space': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_context', 'A_match'], 'shape': [6, 6], 'derived': True}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_retrieval', 'B_shared_space'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_context', 'C_match'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_retrieval', 'D_shared_space'], 'shape': [6], 'derived': True}}, 'state_factors': [{'name': 's_retrieval', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_shared_space', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_match', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_context', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'adapter_notes': []}, 'matrix_provenance': {'A_match': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_context': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_retrieval': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_shared_space': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_match': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_context': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_retrieval': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_shared_space': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_context', 'A_match'], 'shape': [6, 6], 'derived': True}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_retrieval', 'B_shared_space'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_context', 'C_match'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_retrieval', 'D_shared_space'], 'shape': [6], 'derived': True}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's_retrieval', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 's_shared_space', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'o_match', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 'o_context', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'u', 'dimensions': [3, 1], 'type': 'float', 'comment': None}], 'connections': [{'source': 'D_retrieval', 'relation': '>', 'target': 's_retrieval'}, {'source': '(s_retrieval,u)', 'relation': '>', 'target': 'B_retrieval'}, {'source': 'B_retrieval', 'relation': '>', 'target': 's_retrieval'}, {'source': 'D_shared_space', 'relation': '>', 'target': 's_shared_space'}, {'source': '(s_shared_space,u)', 'relation': '>', 'target': 'B_shared_space'}, {'source': 'B_shared_space', 'relation': '>', 'target': 's_shared_space'}, {'source': '(s_retrieval,s_shared_space)', 'relation': '>', 'target': 'A_match'}, {'source': 'A_match', 'relation': '>', 'target': 'o_match'}, {'source': 'C_match', 'relation': '>', 'target': 'o_match'}, {'source': '(s_retrieval,s_shared_space)', 'relation': '>', 'target': 'A_context'}, {'source': 'A_context', 'relation': '>', 'target': 'o_context'}, {'source': 'C_context', 'relation': '>', 'target': 'o_context'}], 'ontology_mapping': {'s_retrieval': 'HiddenStateFactor0', 's_shared_space': 'HiddenStateFactor1', 'o_match': 'ObservationModality0', 'o_context': 'ObservationModality1', 'u': 'Action', 'A_match': 'LikelihoodMatrixModality0', 'A_context': 'LikelihoodMatrixModality1', 'B_retrieval': 'TransitionMatrixFactor0', 'B_shared_space': 'TransitionMatrixFactor1', 'C_match': 'PreferenceModality0', 'C_context': 'PreferenceModality1', 'D_retrieval': 'PriorFactor0', 'D_shared_space': 'PriorFactor1', 'E': 'Habit'}, 'time': 'Dynamic\nDiscreteTime=t\nModelTimeHorizon=12', 'equations': "# Factored categorical POMDP with joint hidden state s = (s_retrieval, s_shared_space) and joint observation o = (o_match, o_context).\n# Generative factorization: P(o | s) = A_match[o_match | s_retrieval,s_shared_space] * A_context[o_context | s_retrieval,s_shared_space].\n# Action-conditioned transitions: P(s' | s, u) = B_retrieval[s_retrieval' | s_retrieval, u] * B_shared_space[s_shared_space' | s_shared_space, u].\n# Observation log-preference (additive across modalities): C(o) = C_match[o_match] + C_context[o_context], with C_match = {(-1.800, 0.300, 2.100)}; C_context = {(-0.250, 0.150)}.\n# Joint belief prediction and update: q(s') = sum_s [prod_f B_f[s_f'|s_f,u]] q(s); after observing o_t, q(s_t) is proportional to [prod_m A_m[o_m | s_t]] q(s_t | u_{t-1}).\n# Expected utility (pragmatic value): EU(u) = E_{q(o|u)}[sum_m C_m[o_m]] = sum_m sum_{o_m} q(o_m | u) C_m[o_m].\n# Expected state information gain (epistemic value): IG(u) = I(S'; O) = sum_{s',o} q(s') A(o | s') log( A(o | s') / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention): neg-EFE(u) = EU(u) + IG(u), pragmatic EU plus epistemic IG.\n# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.560, 0.280, 0.160)} and gamma = 16.\n# Mechanism: u[1] fuzzy search opens loose exposure from narrow/private work; u[2] watercooler release converts loose exposure plus shared membership into fruitful_thread but is noisy from a narrow private stack; u[0] precision retrieval verifies and consolidates fruitful threads while withdrawing from loose shared context.\n# Exact t=0/t=1 worked values and seed traces are generated in evidence/worked_examples/M11.json and the manuscript table.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Engineered Serendipity Broker'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Engineered Serendipity Broker')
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
