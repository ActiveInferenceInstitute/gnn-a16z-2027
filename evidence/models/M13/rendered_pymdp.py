#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Frontier-Task Swarm Allocator\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Frontier-Task Swarm Allocator\nDescription:  \n\nState Space:\n  - Hidden States: 6\n  - Observations:  6\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.504, 0.6552, 0.1, 0.189, 0.017, 0.044800000000000006], [0.216, 0.12480000000000001, 0.1, 0.081, 0.033, 0.0352], [0.147, 0.1344, 0.28, 0.385, 0.09860000000000001, 0.20720000000000002], [0.063, 0.0256, 0.28, 0.165, 0.1914, 0.1628], [0.049, 0.05039999999999999, 0.12, 0.126, 0.22440000000000002, 0.30800000000000005], [0.021, 0.0096, 0.12, 0.054, 0.43560000000000004, 0.24200000000000002]]
    B_data = [[[0.5848, 0.2436, 0.0768], [0.48960000000000004, 0.126, 0.016800000000000002], [0.1548, 0.4175999999999999, 0.08960000000000001], [0.1296, 0.216, 0.019600000000000003], [0.0344, 0.057999999999999996, 0.3456], [0.0288, 0.03, 0.07560000000000001]], [[0.09520000000000002, 0.1764, 0.043199999999999995], [0.19040000000000004, 0.294, 0.1032], [0.025199999999999997, 0.3024, 0.0504], [0.0504, 0.504, 0.12040000000000001], [0.005600000000000001, 0.042, 0.19440000000000002], [0.011200000000000002, 0.06999999999999999, 0.46440000000000003]], [[0.1892, 0.26680000000000004, 0.16640000000000002], [0.15839999999999999, 0.138, 0.0364], [0.5848, 0.1276, 0.2304], [0.48960000000000004, 0.066, 0.0504], [0.1376, 0.3828, 0.21760000000000002], [0.1152, 0.198, 0.04760000000000001]], [[0.030800000000000004, 0.19320000000000004, 0.0936], [0.06160000000000001, 0.322, 0.2236], [0.0952, 0.0924, 0.1296], [0.19040000000000004, 0.154, 0.3096], [0.022400000000000003, 0.2772, 0.12240000000000001], [0.044800000000000006, 0.46199999999999997, 0.2924]], [[0.08600000000000001, 0.06960000000000001, 0.39679999999999993], [0.072, 0.036, 0.0868], [0.1204, 0.0348, 0.32], [0.1008, 0.018, 0.07], [0.6880000000000001, 0.1392, 0.0768], [0.576, 0.072, 0.016800000000000002]], [[0.014000000000000002, 0.0504, 0.22319999999999995], [0.028000000000000004, 0.08399999999999999, 0.5332], [0.019600000000000003, 0.025199999999999993, 0.18], [0.039200000000000006, 0.041999999999999996, 0.43], [0.112, 0.10079999999999999, 0.043199999999999995], [0.22400000000000003, 0.16799999999999998, 0.1032]]]
    C_data = [1.6, 2.6, 0.25, 1.25, -2.15, -1.15]
    D_data = [0.072, 0.028000000000000004, 0.1152, 0.044800000000000006, 0.5327999999999999, 0.20720000000000002]
    E_data = [0.28, 0.32, 0.4]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Frontier-Task Swarm Allocator', 'model_name': 'Frontier-Task Swarm Allocator', 'description': "A factored categorical Active Inference model of Andrew Tretyakov's frontier-swarm thesis, in which an engineering lead or orchestrator chooses how many agents to assign to a task. State factor s_difficulty distinguishes routine, near_frontier, and frontier work while s_coordination distinguishes ad_hoc teams from a shared_substrate such as a common blackboard or database; coordination and task difficulty evolve semi-independently and over-provisioning can turn routine work into frontier-like churn. Modalities o_progress (clean_success, partial_progress, repeated_failure) and o_overhead (low_churn, high_churn) provide noisy progress and coordination-overhead readouts; clean success can occur by luck near the frontier and high churn can appear even from routine ad hoc work. Actions are u[0] Single agent, u[1] Small swarm, and u[2] Large swarm. Log-preferences C_progress = (2.1, 0.75, -1.65) and C_overhead = (-0.5, 0.5) reward clean low-churn resolution and penalize repeated failure or high churn, with D_difficulty = (0.10, 0.16, 0.74), D_coordination = (0.72, 0.28), and habit E = (0.28, 0.32, 0.40) weighting frontier work and tilting toward large swarms; this is an illustrative factored categorical POMDP, not an empirical forecast.", 'gnn_section': 'ActInfFactored', 'model_parameters': {'num_hidden_states': 6, 'num_obs': 6, 'num_actions': 3, 'num_factors': 2, 'num_modalities': 2, 'num_control_factors': 1, 'b_tensor_order_difficulty': 'action_next_state_previous_state', 'b_tensor_order_coordination': 'action_next_state_previous_state', 'num_timesteps': 12, 'gamma': 16.0, 'b_tensor_order': 'next_state_previous_state_action', 'num_state_factors': 2, 'state_factors': [{'name': 's_difficulty', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_coordination', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_progress', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_overhead', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.504, 0.6552, 0.1, 0.189, 0.017, 0.044800000000000006], [0.216, 0.12480000000000001, 0.1, 0.081, 0.033, 0.0352], [0.147, 0.1344, 0.28, 0.385, 0.09860000000000001, 0.20720000000000002], [0.063, 0.0256, 0.28, 0.165, 0.1914, 0.1628], [0.049, 0.05039999999999999, 0.12, 0.126, 0.22440000000000002, 0.30800000000000005], [0.021, 0.0096, 0.12, 0.054, 0.43560000000000004, 0.24200000000000002]], 'B': [[[0.5848, 0.2436, 0.0768], [0.48960000000000004, 0.126, 0.016800000000000002], [0.1548, 0.4175999999999999, 0.08960000000000001], [0.1296, 0.216, 0.019600000000000003], [0.0344, 0.057999999999999996, 0.3456], [0.0288, 0.03, 0.07560000000000001]], [[0.09520000000000002, 0.1764, 0.043199999999999995], [0.19040000000000004, 0.294, 0.1032], [0.025199999999999997, 0.3024, 0.0504], [0.0504, 0.504, 0.12040000000000001], [0.005600000000000001, 0.042, 0.19440000000000002], [0.011200000000000002, 0.06999999999999999, 0.46440000000000003]], [[0.1892, 0.26680000000000004, 0.16640000000000002], [0.15839999999999999, 0.138, 0.0364], [0.5848, 0.1276, 0.2304], [0.48960000000000004, 0.066, 0.0504], [0.1376, 0.3828, 0.21760000000000002], [0.1152, 0.198, 0.04760000000000001]], [[0.030800000000000004, 0.19320000000000004, 0.0936], [0.06160000000000001, 0.322, 0.2236], [0.0952, 0.0924, 0.1296], [0.19040000000000004, 0.154, 0.3096], [0.022400000000000003, 0.2772, 0.12240000000000001], [0.044800000000000006, 0.46199999999999997, 0.2924]], [[0.08600000000000001, 0.06960000000000001, 0.39679999999999993], [0.072, 0.036, 0.0868], [0.1204, 0.0348, 0.32], [0.1008, 0.018, 0.07], [0.6880000000000001, 0.1392, 0.0768], [0.576, 0.072, 0.016800000000000002]], [[0.014000000000000002, 0.0504, 0.22319999999999995], [0.028000000000000004, 0.08399999999999999, 0.5332], [0.019600000000000003, 0.025199999999999993, 0.18], [0.039200000000000006, 0.041999999999999996, 0.43], [0.112, 0.10079999999999999, 0.043199999999999995], [0.22400000000000003, 0.16799999999999998, 0.1032]]], 'C': [1.6, 2.6, 0.25, 1.25, -2.15, -1.15], 'D': [0.072, 0.028000000000000004, 0.1152, 0.044800000000000006, 0.5327999999999999, 0.20720000000000002], 'E': [0.28, 0.32, 0.4]}, 'structured_pomdp': {'matrices': {'A_progress': [[[0.72, 0.78], [0.2, 0.27], [0.05, 0.08]], [[0.21, 0.16], [0.56, 0.55], [0.29, 0.37]], [[0.07, 0.06], [0.24, 0.18], [0.66, 0.55]]], 'A_overhead': [[[0.7, 0.84], [0.5, 0.7], [0.34, 0.56]], [[0.3, 0.16], [0.5, 0.3], [0.66, 0.44]]], 'B_difficulty': [[[0.68, 0.18, 0.04], [0.22, 0.68, 0.16], [0.1, 0.14, 0.8]], [[0.42, 0.72, 0.1], [0.46, 0.22, 0.66], [0.12, 0.06, 0.24]], [[0.12, 0.14, 0.54], [0.26, 0.36, 0.34], [0.62, 0.5, 0.12]]], 'B_coordination': [[[0.86, 0.72], [0.14, 0.28]], [[0.58, 0.3], [0.42, 0.7]], [[0.64, 0.14], [0.36, 0.86]]], 'C_progress': [2.1, 0.75, -1.65], 'C_overhead': [-0.5, 0.5], 'D_difficulty': [0.1, 0.16, 0.74], 'D_coordination': [0.72, 0.28], 'E': [0.28, 0.32, 0.4]}, 'matrix_provenance': {'A_progress': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_overhead': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_difficulty': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_coordination': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_progress': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_overhead': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_difficulty': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_coordination': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_overhead', 'A_progress'], 'shape': [6, 6], 'derived': True}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_coordination', 'B_difficulty'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_overhead', 'C_progress'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_coordination', 'D_difficulty'], 'shape': [6], 'derived': True}}, 'state_factors': [{'name': 's_difficulty', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_coordination', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_progress', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_overhead', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'adapter_notes': []}, 'matrix_provenance': {'A_progress': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_overhead': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_difficulty': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_coordination': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_progress': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_overhead': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_difficulty': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_coordination': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_overhead', 'A_progress'], 'shape': [6, 6], 'derived': True}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_coordination', 'B_difficulty'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_overhead', 'C_progress'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_coordination', 'D_difficulty'], 'shape': [6], 'derived': True}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's_difficulty', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 's_coordination', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'o_progress', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 'o_overhead', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'u', 'dimensions': [3, 1], 'type': 'float', 'comment': None}], 'connections': [{'source': 'D_difficulty', 'relation': '>', 'target': 's_difficulty'}, {'source': '(s_difficulty,u)', 'relation': '>', 'target': 'B_difficulty'}, {'source': 'B_difficulty', 'relation': '>', 'target': 's_difficulty'}, {'source': 'D_coordination', 'relation': '>', 'target': 's_coordination'}, {'source': '(s_coordination,u)', 'relation': '>', 'target': 'B_coordination'}, {'source': 'B_coordination', 'relation': '>', 'target': 's_coordination'}, {'source': '(s_difficulty,s_coordination)', 'relation': '>', 'target': 'A_progress'}, {'source': 'A_progress', 'relation': '>', 'target': 'o_progress'}, {'source': 'C_progress', 'relation': '>', 'target': 'o_progress'}, {'source': '(s_difficulty,s_coordination)', 'relation': '>', 'target': 'A_overhead'}, {'source': 'A_overhead', 'relation': '>', 'target': 'o_overhead'}, {'source': 'C_overhead', 'relation': '>', 'target': 'o_overhead'}], 'ontology_mapping': {'s_difficulty': 'HiddenStateFactor0', 's_coordination': 'HiddenStateFactor1', 'o_progress': 'ObservationModality0', 'o_overhead': 'ObservationModality1', 'u': 'Action', 'A_progress': 'LikelihoodMatrixModality0', 'A_overhead': 'LikelihoodMatrixModality1', 'B_difficulty': 'TransitionMatrixFactor0', 'B_coordination': 'TransitionMatrixFactor1', 'C_progress': 'PreferenceModality0', 'C_overhead': 'PreferenceModality1', 'D_difficulty': 'PriorFactor0', 'D_coordination': 'PriorFactor1', 'E': 'Habit'}, 'time': 'Dynamic\nDiscreteTime=t\nModelTimeHorizon=12', 'equations': "# Factored categorical POMDP with joint hidden state s = (s_difficulty, s_coordination) and joint observation o = (o_progress, o_overhead).\n# Generative factorization: P(o | s) = A_progress[o_progress | s_difficulty,s_coordination] * A_overhead[o_overhead | s_difficulty,s_coordination].\n# Action-conditioned transitions: P(s' | s, u) = B_difficulty[s_difficulty' | s_difficulty, u] * B_coordination[s_coordination' | s_coordination, u].\n# Observation log-preference (additive across modalities): C(o) = C_progress[o_progress] + C_overhead[o_overhead], with C_progress = {(2.100, 0.750, -1.650)}; C_overhead = {(-0.500, 0.500)}.\n# Joint belief prediction and update: q(s') = sum_s [prod_f B_f[s_f'|s_f,u]] q(s); after observing o_t, q(s_t) is proportional to [prod_m A_m[o_m | s_t]] q(s_t | u_{t-1}).\n# Expected utility (pragmatic value): EU(u) = E_{q(o|u)}[sum_m C_m[o_m]] = sum_m sum_{o_m} q(o_m | u) C_m[o_m].\n# Expected state information gain (epistemic value): IG(u) = I(S'; O) = sum_{s',o} q(s') A(o | s') log( A(o | s') / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention): neg-EFE(u) = EU(u) + IG(u), pragmatic EU plus epistemic IG.\n# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.280, 0.320, 0.400)} and gamma = 16.\n# Mechanism: u[0] single agent owns routine work but stalls near-frontier/frontier work; u[1] small swarm cracks near-frontier and makes partial progress on frontier; u[2] large swarm cracks coordinated frontier work but over-provisions routine/near-frontier work into churn, with shared_substrate modulating overhead observations and persistence.\n# Exact t=0/t=1 worked values and seed traces are generated in evidence/worked_examples/M13.json and the manuscript table.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Frontier-Task Swarm Allocator'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Frontier-Task Swarm Allocator')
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
