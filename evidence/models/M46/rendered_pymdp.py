#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Voice-to-Writing Thought Loop\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Voice-to-Writing Thought Loop\nDescription:  \n\nState Space:\n  - Hidden States: 6\n  - Observations:  6\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.5148, 0.26, 0.216, 0.066, 0.07919999999999999, 0.0016], [0.1452, 0.24, 0.144, 0.154, 0.1008, 0.0184], [0.2028, 0.1768, 0.336, 0.192, 0.132, 0.0096], [0.0572, 0.1632, 0.22400000000000003, 0.44799999999999995, 0.168, 0.1104], [0.062400000000000004, 0.08320000000000001, 0.048, 0.042, 0.2288, 0.0688], [0.0176, 0.0768, 0.032, 0.098, 0.2912, 0.7912]]
    B_data = [[[0.5472, 0.1392, 0.28], [0.15839999999999999, 0.1056, 0.1008], [0.2584, 0.0928, 0.04], [0.0748, 0.0704, 0.014400000000000001], [0.0608, 0.058, 0.04], [0.0176, 0.044000000000000004, 0.0144]], [[0.1728, 0.10079999999999999, 0.28], [0.5616, 0.13440000000000002, 0.4592], [0.0816, 0.0672, 0.04], [0.26520000000000005, 0.08960000000000001, 0.0656], [0.0192, 0.04200000000000001, 0.04], [0.062400000000000004, 0.05600000000000001, 0.06559999999999999]], [[0.15200000000000002, 0.348, 0.16], [0.044000000000000004, 0.264, 0.0576], [0.38, 0.3364, 0.17], [0.11, 0.2552, 0.06120000000000001], [0.1216, 0.27840000000000004, 0.21], [0.0352, 0.2112, 0.0756]], [[0.04800000000000001, 0.252, 0.16], [0.156, 0.336, 0.26239999999999997], [0.12, 0.24359999999999998, 0.17], [0.39, 0.32480000000000003, 0.27880000000000005], [0.0384, 0.2016, 0.21], [0.12480000000000001, 0.26880000000000004, 0.3444]], [[0.060800000000000014, 0.0928, 0.06], [0.0176, 0.0704, 0.021599999999999998], [0.1216, 0.1508, 0.29], [0.0352, 0.1144, 0.1044], [0.5776, 0.2436, 0.25], [0.16720000000000002, 0.1848, 0.09]], [[0.019200000000000002, 0.0672, 0.06], [0.0624, 0.08960000000000001, 0.09839999999999999], [0.0384, 0.1092, 0.29], [0.12480000000000001, 0.1456, 0.47559999999999997], [0.1824, 0.1764, 0.25], [0.5928, 0.23520000000000002, 0.41]]]
    C_data = [-2.6, -0.10000000000000009, -0.6, 1.9, 1.2999999999999998, 3.8]
    D_data = [0.39440000000000003, 0.2856, 0.11599999999999999, 0.084, 0.0696, 0.05039999999999999]
    E_data = [0.42, 0.36, 0.22]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Voice-to-Writing Thought Loop', 'model_name': 'Voice-to-Writing Thought Loop', 'description': 'An illustrative voice-first writer or thinker chooses how to dictate, compose with the machine, or step back and edit. The model is an illustrative factored categorical POMDP with exactly two state factors: s_thought_form (Thought form, size 3: spoken_thought/machine_mediated_writing/analytically_distanced_writing) and s_literate_discipline (Literate discipline, size 2: oral_additive_habit/literate_stepback_habit), giving 6 joint states. Two observation modalities separate o_form_signal (Form signal, size 3: oral_signal/machine_mediated_signal/analytical_signal) and o_literacy_clue (Literacy clue, size 2: redundant_looping_cue/structured_distance_cue). One control factor chooses among 3 actions (u0 Dictate freely, u1 Let the machine compose, u2 Step back and edit); preference is C_form_signal=(-1.6, 0.4, 2.3) ranks analytical_signal over machine_mediated_signal over oral_signal; C_literacy_clue=(-1.0, 1.5) ranks structured_distance_cue over redundant_looping_cue. Prior is D_thought_form=(0.68, 0.20, 0.12) starts mostly in spoken thought because more prompting and writing happen by voice; D_literate_discipline=(0.58, 0.42) starts mostly oral habit but keeps substantial literate potential, yielding joint prior concentrated on spoken/oral states. Habit is E=(0.42, 0.36, 0.22) favors dictating freely and letting the machine compose over stepping back to edit, reflecting voice-first habits. This is an illustrative factored categorical POMDP, not an empirical forecast; matrix values are authored illustrative priors, not fitted estimates.', 'gnn_section': 'ActInfFactored', 'model_parameters': {'num_hidden_states': 6, 'num_obs': 6, 'num_actions': 3, 'num_factors': 2, 'num_modalities': 2, 'num_control_factors': 1, 'b_tensor_order_thought_form': 'action_next_state_previous_state', 'b_tensor_order_literate_discipline': 'action_next_state_previous_state', 'num_hidden_states_thought_form': 3, 'num_hidden_states_literate_discipline': 2, 'num_obs_form_signal': 3, 'num_obs_literacy_clue': 2, 'num_timesteps': 12, 'gamma': 16.0, 'b_tensor_order': 'next_state_previous_state_action', 'num_state_factors': 2, 'state_factors': [{'name': 's_thought_form', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_literate_discipline', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_form_signal', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_literacy_clue', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.5148, 0.26, 0.216, 0.066, 0.07919999999999999, 0.0016], [0.1452, 0.24, 0.144, 0.154, 0.1008, 0.0184], [0.2028, 0.1768, 0.336, 0.192, 0.132, 0.0096], [0.0572, 0.1632, 0.22400000000000003, 0.44799999999999995, 0.168, 0.1104], [0.062400000000000004, 0.08320000000000001, 0.048, 0.042, 0.2288, 0.0688], [0.0176, 0.0768, 0.032, 0.098, 0.2912, 0.7912]], 'B': [[[0.5472, 0.1392, 0.28], [0.15839999999999999, 0.1056, 0.1008], [0.2584, 0.0928, 0.04], [0.0748, 0.0704, 0.014400000000000001], [0.0608, 0.058, 0.04], [0.0176, 0.044000000000000004, 0.0144]], [[0.1728, 0.10079999999999999, 0.28], [0.5616, 0.13440000000000002, 0.4592], [0.0816, 0.0672, 0.04], [0.26520000000000005, 0.08960000000000001, 0.0656], [0.0192, 0.04200000000000001, 0.04], [0.062400000000000004, 0.05600000000000001, 0.06559999999999999]], [[0.15200000000000002, 0.348, 0.16], [0.044000000000000004, 0.264, 0.0576], [0.38, 0.3364, 0.17], [0.11, 0.2552, 0.06120000000000001], [0.1216, 0.27840000000000004, 0.21], [0.0352, 0.2112, 0.0756]], [[0.04800000000000001, 0.252, 0.16], [0.156, 0.336, 0.26239999999999997], [0.12, 0.24359999999999998, 0.17], [0.39, 0.32480000000000003, 0.27880000000000005], [0.0384, 0.2016, 0.21], [0.12480000000000001, 0.26880000000000004, 0.3444]], [[0.060800000000000014, 0.0928, 0.06], [0.0176, 0.0704, 0.021599999999999998], [0.1216, 0.1508, 0.29], [0.0352, 0.1144, 0.1044], [0.5776, 0.2436, 0.25], [0.16720000000000002, 0.1848, 0.09]], [[0.019200000000000002, 0.0672, 0.06], [0.0624, 0.08960000000000001, 0.09839999999999999], [0.0384, 0.1092, 0.29], [0.12480000000000001, 0.1456, 0.47559999999999997], [0.1824, 0.1764, 0.25], [0.5928, 0.23520000000000002, 0.41]]], 'C': [-2.6, -0.10000000000000009, -0.6, 1.9, 1.2999999999999998, 3.8], 'D': [0.39440000000000003, 0.2856, 0.11599999999999999, 0.084, 0.0696, 0.05039999999999999], 'E': [0.42, 0.36, 0.22]}, 'structured_pomdp': {'matrices': {'A_form_signal': [[[0.66, 0.5], [0.36, 0.22], [0.18, 0.02]], [[0.26, 0.34], [0.56, 0.64], [0.3, 0.12]], [[0.08, 0.16], [0.08, 0.14], [0.52, 0.86]]], 'A_literacy_clue': [[[0.78, 0.52], [0.6, 0.3], [0.44, 0.08]], [[0.22, 0.48], [0.4, 0.7], [0.56, 0.92]]], 'B_thought_form': [[[0.72, 0.34, 0.08], [0.2, 0.5, 0.16], [0.08, 0.16, 0.76]], [[0.24, 0.16, 0.1], [0.6, 0.58, 0.48], [0.16, 0.26, 0.42]], [[0.56, 0.08, 0.08], [0.32, 0.34, 0.42], [0.12, 0.58, 0.5]]], 'B_literate_discipline': [[[0.76, 0.22], [0.24, 0.78]], [[0.58, 0.44], [0.42, 0.56]], [[0.5, 0.18], [0.5, 0.82]]], 'C_form_signal': [-1.6, 0.4, 2.3], 'C_literacy_clue': [-1.0, 1.5], 'D_thought_form': [0.68, 0.2, 0.12], 'D_literate_discipline': [0.58, 0.42], 'E': [0.42, 0.36, 0.22]}, 'matrix_provenance': {'A_form_signal': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_literacy_clue': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_thought_form': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': True, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_literate_discipline': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_form_signal': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_literacy_clue': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_thought_form': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_literate_discipline': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_form_signal', 'A_literacy_clue'], 'shape': [6, 6], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.5148, 0.25999999999999995, 0.216, 0.066, 0.07919999999999999, 0.0016], [0.1452, 0.23999999999999994, 0.144, 0.154, 0.1008, 0.0184], [0.2028, 0.17679999999999998, 0.336, 0.192, 0.132, 0.0096], [0.0572, 0.16319999999999998, 0.22400000000000003, 0.44799999999999995, 0.168, 0.1104], [0.062400000000000004, 0.0832, 0.048, 0.042, 0.2288, 0.0688], [0.0176, 0.07679999999999998, 0.032, 0.098, 0.2912, 0.7912]]}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_literate_discipline', 'B_thought_form'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_form_signal', 'C_literacy_clue'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_literate_discipline', 'D_thought_form'], 'shape': [6], 'derived': True}}, 'state_factors': [{'name': 's_thought_form', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_literate_discipline', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_form_signal', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_literacy_clue', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'adapter_notes': []}, 'matrix_provenance': {'A_form_signal': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_literacy_clue': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_thought_form': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': True, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_literate_discipline': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_form_signal': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_literacy_clue': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_thought_form': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_literate_discipline': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_form_signal', 'A_literacy_clue'], 'shape': [6, 6], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.5148, 0.25999999999999995, 0.216, 0.066, 0.07919999999999999, 0.0016], [0.1452, 0.23999999999999994, 0.144, 0.154, 0.1008, 0.0184], [0.2028, 0.17679999999999998, 0.336, 0.192, 0.132, 0.0096], [0.0572, 0.16319999999999998, 0.22400000000000003, 0.44799999999999995, 0.168, 0.1104], [0.062400000000000004, 0.0832, 0.048, 0.042, 0.2288, 0.0688], [0.0176, 0.07679999999999998, 0.032, 0.098, 0.2912, 0.7912]]}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_literate_discipline', 'B_thought_form'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_form_signal', 'C_literacy_clue'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_literate_discipline', 'D_thought_form'], 'shape': [6], 'derived': True}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's_thought_form', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 's_literate_discipline', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'o_form_signal', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 'o_literacy_clue', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'u', 'dimensions': [3, 1], 'type': 'float', 'comment': None}], 'connections': [{'source': 'D_thought_form', 'relation': '>', 'target': 's_thought_form'}, {'source': 'B_thought_form', 'relation': '>', 'target': 's_thought_form'}, {'source': '(s_thought_form,u)', 'relation': '>', 'target': 'B_thought_form'}, {'source': 'D_literate_discipline', 'relation': '>', 'target': 's_literate_discipline'}, {'source': 'B_literate_discipline', 'relation': '>', 'target': 's_literate_discipline'}, {'source': '(s_literate_discipline,u)', 'relation': '>', 'target': 'B_literate_discipline'}, {'source': '(s_thought_form,s_literate_discipline)', 'relation': '>', 'target': 'A_form_signal'}, {'source': 'A_form_signal', 'relation': '>', 'target': 'o_form_signal'}, {'source': 'C_form_signal', 'relation': '>', 'target': 'o_form_signal'}, {'source': '(s_thought_form,s_literate_discipline)', 'relation': '>', 'target': 'A_literacy_clue'}, {'source': 'A_literacy_clue', 'relation': '>', 'target': 'o_literacy_clue'}, {'source': 'C_literacy_clue', 'relation': '>', 'target': 'o_literacy_clue'}], 'ontology_mapping': {'s_thought_form': 'HiddenStateFactor0', 's_literate_discipline': 'HiddenStateFactor1', 'o_form_signal': 'ObservationModality0', 'o_literacy_clue': 'ObservationModality1', 'u': 'Action', 'A_form_signal': 'LikelihoodMatrixModality0', 'A_literacy_clue': 'LikelihoodMatrixModality1', 'B_thought_form': 'TransitionMatrixFactor0', 'B_literate_discipline': 'TransitionMatrixFactor1', 'C_form_signal': 'PreferenceModality0', 'C_literacy_clue': 'PreferenceModality1', 'D_thought_form': 'PriorFactor0', 'D_literate_discipline': 'PriorFactor1', 'E': 'Habit'}, 'time': 'Dynamic\nDiscreteTime=t\nModelTimeHorizon=12', 'equations': "# Factored categorical POMDP over two state factors and two observation modalities:\n# P(o_form_signal, o_literacy_clue | s_thought_form, s_literate_discipline) = A_form_signal[o | s] * A_literacy_clue[o | s]\n# P(s_thought_form', s_literate_discipline' | s_thought_form, s_literate_discipline, u) = B_thought_form[u] * B_literate_discipline[u]\n# Joint preference C(o) = C_form_signal[o_form_signal] + C_literacy_clue[o_literacy_clue]; joint prior D = D_thought_form x D_literate_discipline.\n# q(s_t) is the joint belief over the Cartesian product of state factors; prediction q(s') = (B_f0[u] x B_f1[u]) q(s), q(o|u) = A q(s').\n# Bayesian update: q(s_t) proportional to A(o_t | s) * predicted q(s_t).\n# EU(u) = sum_o q(o|u) C(o); IG(u) = I(S'; O) under predictive joint; neg-EFE(u) = EU(u) + IG(u).\n# Policy posterior: q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)); E=E=(0.42, 0.36, 0.22) favors dictating freely and letting the machine compose over stepping back to edit, reflecting voice-first habits. encoded numerically above.\n# Mechanism: B_thought_form (size 3): dictate u0 loops spoken thought 0.72, re-oralizes machine-mediated writing toward spoken 0.34/mediated 0.50 and sustains analytical distance 0.76 (Milton); compose u1 converts spoken to machine-mediated 0.60, sustains mediation 0.58 with some structure 0.26, and flattens analytical to mediation 0.48 (analytical holds 0.42); edit u2 stalls raw speech 0.56, converts mediation to analytical 0.58 and over-edits analytical toward mediation 0.42 (analytical holds 0.50). B_literate_discipline (size 2): dictate preserves literate habit from literate 0.78 and adds some 0.24 from oral; compose sustains both with 0.56 literate hold and adds 0.42; edit consolidates literate habit 0.82 from literate and adds 0.50 from oral.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Voice-to-Writing Thought Loop'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Voice-to-Writing Thought Loop')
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
