#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Taste-Details Craft Loop\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Taste-Details Craft Loop\nDescription:  \n\nState Space:\n  - Hidden States: 6\n  - Observations:  6\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.6192, 0.336, 0.238, 0.0512, 0.08320000000000001, 0.0016], [0.1008, 0.22400000000000003, 0.10200000000000001, 0.10880000000000001, 0.0768, 0.0184], [0.1892, 0.168, 0.378, 0.192, 0.1872, 0.0096], [0.030800000000000004, 0.11200000000000002, 0.162, 0.40800000000000003, 0.17279999999999998, 0.1104], [0.0516, 0.096, 0.08399999999999999, 0.0768, 0.2496, 0.0688], [0.008400000000000001, 0.064, 0.036, 0.1632, 0.2304, 0.7912]]
    B_data = [[[0.6084, 0.2016, 0.30360000000000004], [0.26520000000000005, 0.07919999999999999, 0.10560000000000001], [0.3276, 0.17920000000000003, 0.0552], [0.1428, 0.0704, 0.0192], [0.1872, 0.07840000000000001, 0.0736], [0.0816, 0.030800000000000004, 0.0256]], [[0.1716, 0.15839999999999999, 0.35640000000000005], [0.5148, 0.2808, 0.5544], [0.0924, 0.1408, 0.0648], [0.2772, 0.24960000000000002, 0.10079999999999999], [0.0528, 0.06160000000000001, 0.0864], [0.1584, 0.10920000000000002, 0.1344]], [[0.10920000000000002, 0.30240000000000006, 0.1104], [0.04760000000000001, 0.1188, 0.0384], [0.3276, 0.26880000000000004, 0.1656], [0.1428, 0.1056, 0.0576], [0.062400000000000004, 0.28, 0.2944], [0.027200000000000002, 0.11, 0.1024]], [[0.030800000000000004, 0.2376, 0.1296], [0.09240000000000001, 0.4212, 0.20159999999999997], [0.0924, 0.2112, 0.19440000000000002], [0.2772, 0.3744, 0.3024], [0.0176, 0.22, 0.3456], [0.05280000000000001, 0.39, 0.5376]], [[0.062400000000000004, 0.05600000000000001, 0.046000000000000006], [0.027200000000000002, 0.022000000000000002, 0.016], [0.12480000000000001, 0.11200000000000002, 0.23920000000000002], [0.054400000000000004, 0.044000000000000004, 0.08320000000000001], [0.5304000000000001, 0.2016, 0.09200000000000001], [0.23120000000000004, 0.07919999999999999, 0.032]], [[0.0176, 0.044000000000000004, 0.054000000000000006], [0.05280000000000001, 0.07800000000000001, 0.084], [0.0352, 0.08800000000000001, 0.28080000000000005], [0.10560000000000001, 0.15600000000000003, 0.4368], [0.1496, 0.15839999999999999, 0.10800000000000001], [0.44880000000000003, 0.2808, 0.168]]]
    C_data = [-3.2, -0.6000000000000001, -0.8, 1.8, 1.4, 4.0]
    D_data = [0.35960000000000003, 0.2604, 0.15080000000000002, 0.10920000000000002, 0.06960000000000001, 0.0504]
    E_data = [0.46, 0.3, 0.24]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Taste-Details Craft Loop', 'model_name': 'Taste-Details Craft Loop', 'description': "An illustrative AI-assisted maker pushes, carves, and ships a draft toward crafted personal work. The model is an illustrative factored categorical POMDP with exactly two state factors: s_draft_stage (Draft stage, size 3: default_register/details_in_progress/crafted_finish) and s_taste_signature (Taste signature, size 2: generic_machine_register/personal_discernment), giving 6 joint states. Two observation modalities separate o_craft_readout (Craft readout, size 3: slop_signal/iteration_signal/finished_craft_signal) and o_tell_clue (Tell clue, size 2: machine_tell_or_sameness/quirks_and_discernment). One control factor chooses among 3 actions (u0 Accept and ship current draft, u1 Push model out of default, u2 Carve and finish details); preference is C_craft_readout=(-2.1, 0.3, 2.5) ranks finished_craft_signal over iteration_signal over slop_signal; C_tell_clue=(-1.1, 1.5) ranks quirks_and_discernment over machine_tell_or_sameness. Prior is D_draft_stage=(0.62, 0.26, 0.12) starts mostly in the default register because AI-assisted making begins with the model's averaged-out voice; D_taste_signature=(0.58, 0.42) starts mostly generic, making joint prior concentrate on default/generic slop. Habit is E=(0.46, 0.30, 0.24) carries the easy vibe-coding habit of accepting and shipping current drafts over pushing or carving. This is an illustrative factored categorical POMDP, not an empirical forecast; matrix values are authored illustrative priors, not fitted estimates.", 'gnn_section': 'ActInfFactored', 'model_parameters': {'num_hidden_states': 6, 'num_obs': 6, 'num_actions': 3, 'num_factors': 2, 'num_modalities': 2, 'num_control_factors': 1, 'b_tensor_order_draft_stage': 'action_next_state_previous_state', 'b_tensor_order_taste_signature': 'action_next_state_previous_state', 'num_hidden_states_draft_stage': 3, 'num_hidden_states_taste_signature': 2, 'num_obs_craft_readout': 3, 'num_obs_tell_clue': 2, 'num_timesteps': 12, 'gamma': 16.0, 'b_tensor_order': 'next_state_previous_state_action', 'num_state_factors': 2, 'state_factors': [{'name': 's_draft_stage', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_taste_signature', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_craft_readout', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_tell_clue', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.6192, 0.336, 0.238, 0.0512, 0.08320000000000001, 0.0016], [0.1008, 0.22400000000000003, 0.10200000000000001, 0.10880000000000001, 0.0768, 0.0184], [0.1892, 0.168, 0.378, 0.192, 0.1872, 0.0096], [0.030800000000000004, 0.11200000000000002, 0.162, 0.40800000000000003, 0.17279999999999998, 0.1104], [0.0516, 0.096, 0.08399999999999999, 0.0768, 0.2496, 0.0688], [0.008400000000000001, 0.064, 0.036, 0.1632, 0.2304, 0.7912]], 'B': [[[0.6084, 0.2016, 0.30360000000000004], [0.26520000000000005, 0.07919999999999999, 0.10560000000000001], [0.3276, 0.17920000000000003, 0.0552], [0.1428, 0.0704, 0.0192], [0.1872, 0.07840000000000001, 0.0736], [0.0816, 0.030800000000000004, 0.0256]], [[0.1716, 0.15839999999999999, 0.35640000000000005], [0.5148, 0.2808, 0.5544], [0.0924, 0.1408, 0.0648], [0.2772, 0.24960000000000002, 0.10079999999999999], [0.0528, 0.06160000000000001, 0.0864], [0.1584, 0.10920000000000002, 0.1344]], [[0.10920000000000002, 0.30240000000000006, 0.1104], [0.04760000000000001, 0.1188, 0.0384], [0.3276, 0.26880000000000004, 0.1656], [0.1428, 0.1056, 0.0576], [0.062400000000000004, 0.28, 0.2944], [0.027200000000000002, 0.11, 0.1024]], [[0.030800000000000004, 0.2376, 0.1296], [0.09240000000000001, 0.4212, 0.20159999999999997], [0.0924, 0.2112, 0.19440000000000002], [0.2772, 0.3744, 0.3024], [0.0176, 0.22, 0.3456], [0.05280000000000001, 0.39, 0.5376]], [[0.062400000000000004, 0.05600000000000001, 0.046000000000000006], [0.027200000000000002, 0.022000000000000002, 0.016], [0.12480000000000001, 0.11200000000000002, 0.23920000000000002], [0.054400000000000004, 0.044000000000000004, 0.08320000000000001], [0.5304000000000001, 0.2016, 0.09200000000000001], [0.23120000000000004, 0.07919999999999999, 0.032]], [[0.0176, 0.044000000000000004, 0.054000000000000006], [0.05280000000000001, 0.07800000000000001, 0.084], [0.0352, 0.08800000000000001, 0.28080000000000005], [0.10560000000000001, 0.15600000000000003, 0.4368], [0.1496, 0.15839999999999999, 0.10800000000000001], [0.44880000000000003, 0.2808, 0.168]]], 'C': [-3.2, -0.6000000000000001, -0.8, 1.8, 1.4, 4.0], 'D': [0.35960000000000003, 0.2604, 0.15080000000000002, 0.10920000000000002, 0.06960000000000001, 0.0504], 'E': [0.46, 0.3, 0.24]}, 'structured_pomdp': {'matrices': {'A_craft_readout': [[[0.72, 0.56], [0.34, 0.16], [0.16, 0.02]], [[0.22, 0.28], [0.54, 0.6], [0.36, 0.12]], [[0.06, 0.16], [0.12, 0.24], [0.48, 0.86]]], 'A_tell_clue': [[[0.86, 0.6], [0.7, 0.32], [0.52, 0.08]], [[0.14, 0.4], [0.3, 0.68], [0.48, 0.92]]], 'B_draft_stage': [[[0.78, 0.42, 0.24], [0.14, 0.42, 0.08], [0.08, 0.16, 0.68]], [[0.36, 0.32, 0.14], [0.54, 0.48, 0.5], [0.1, 0.2, 0.36]], [[0.66, 0.12, 0.16], [0.24, 0.36, 0.64], [0.1, 0.52, 0.2]]], 'B_taste_signature': [[[0.78, 0.34], [0.22, 0.66]], [[0.56, 0.22], [0.44, 0.78]], [[0.46, 0.16], [0.54, 0.84]]], 'C_craft_readout': [-2.1, 0.3, 2.5], 'C_tell_clue': [-1.1, 1.5], 'D_draft_stage': [0.62, 0.26, 0.12], 'D_taste_signature': [0.58, 0.42], 'E': [0.46, 0.3, 0.24]}, 'matrix_provenance': {'A_craft_readout': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_tell_clue': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_draft_stage': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_taste_signature': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_craft_readout': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_tell_clue': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_draft_stage': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_taste_signature': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_craft_readout', 'A_tell_clue'], 'shape': [6, 6], 'derived': True}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_draft_stage', 'B_taste_signature'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_craft_readout', 'C_tell_clue'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_draft_stage', 'D_taste_signature'], 'shape': [6], 'derived': True}}, 'state_factors': [{'name': 's_draft_stage', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_taste_signature', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_craft_readout', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_tell_clue', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'adapter_notes': []}, 'matrix_provenance': {'A_craft_readout': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_tell_clue': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_draft_stage': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_taste_signature': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_craft_readout': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_tell_clue': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_draft_stage': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_taste_signature': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_craft_readout', 'A_tell_clue'], 'shape': [6, 6], 'derived': True}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_draft_stage', 'B_taste_signature'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_craft_readout', 'C_tell_clue'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_draft_stage', 'D_taste_signature'], 'shape': [6], 'derived': True}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's_draft_stage', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 's_taste_signature', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'o_craft_readout', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 'o_tell_clue', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'u', 'dimensions': [3, 1], 'type': 'float', 'comment': None}], 'connections': [{'source': 'D_draft_stage', 'relation': '>', 'target': 's_draft_stage'}, {'source': 'B_draft_stage', 'relation': '>', 'target': 's_draft_stage'}, {'source': '(s_draft_stage,u)', 'relation': '>', 'target': 'B_draft_stage'}, {'source': 'D_taste_signature', 'relation': '>', 'target': 's_taste_signature'}, {'source': 'B_taste_signature', 'relation': '>', 'target': 's_taste_signature'}, {'source': '(s_taste_signature,u)', 'relation': '>', 'target': 'B_taste_signature'}, {'source': '(s_draft_stage,s_taste_signature)', 'relation': '>', 'target': 'A_craft_readout'}, {'source': 'A_craft_readout', 'relation': '>', 'target': 'o_craft_readout'}, {'source': 'C_craft_readout', 'relation': '>', 'target': 'o_craft_readout'}, {'source': '(s_draft_stage,s_taste_signature)', 'relation': '>', 'target': 'A_tell_clue'}, {'source': 'A_tell_clue', 'relation': '>', 'target': 'o_tell_clue'}, {'source': 'C_tell_clue', 'relation': '>', 'target': 'o_tell_clue'}], 'ontology_mapping': {'s_draft_stage': 'HiddenStateFactor0', 's_taste_signature': 'HiddenStateFactor1', 'o_craft_readout': 'ObservationModality0', 'o_tell_clue': 'ObservationModality1', 'u': 'Action', 'A_craft_readout': 'LikelihoodMatrixModality0', 'A_tell_clue': 'LikelihoodMatrixModality1', 'B_draft_stage': 'TransitionMatrixFactor0', 'B_taste_signature': 'TransitionMatrixFactor1', 'C_craft_readout': 'PreferenceModality0', 'C_tell_clue': 'PreferenceModality1', 'D_draft_stage': 'PriorFactor0', 'D_taste_signature': 'PriorFactor1', 'E': 'Habit'}, 'time': 'Dynamic\nDiscreteTime=t\nModelTimeHorizon=12', 'equations': "# Factored categorical POMDP over two state factors and two observation modalities:\n# P(o_craft_readout, o_tell_clue | s_draft_stage, s_taste_signature) = A_craft_readout[o | s] * A_tell_clue[o | s]\n# P(s_draft_stage', s_taste_signature' | s_draft_stage, s_taste_signature, u) = B_draft_stage[u] * B_taste_signature[u]\n# Joint preference C(o) = C_craft_readout[o_craft_readout] + C_tell_clue[o_tell_clue]; joint prior D = D_draft_stage x D_taste_signature.\n# q(s_t) is the joint belief over the Cartesian product of state factors; prediction q(s') = (B_f0[u] x B_f1[u]) q(s), q(o|u) = A q(s').\n# Bayesian update: q(s_t) proportional to A(o_t | s) * predicted q(s_t).\n# EU(u) = sum_o q(o|u) C(o); IG(u) = I(S'; O) under predictive joint; neg-EFE(u) = EU(u) + IG(u).\n# Policy posterior: q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)); E=E=(0.46, 0.30, 0.24) carries the easy vibe-coding habit of accepting and shipping current drafts over pushing or carving. encoded numerically above.\n# Mechanism: B_draft_stage (size 3): ship u0 locks default 0.78, freezes progress to slop 0.42 and ships crafted while starting next draft (crafted holds 0.68, next default 0.24); push u1 moves default to progress 0.54 but thrashes progress (progress 0.48, default 0.32) and over-pushes crafted (progress 0.50, crafted 0.36); carve u2 stalls default 0.66, converts progress to crafted 0.52 and over-carves crafted to progress 0.64. B_taste_signature (size 2): ship mostly preserves generic or dilutes personal (generic 0.78/0.34), push adds personal discernment from generic 0.44 and strengthens personal 0.78, carve adds personal 0.54 from generic and strengthens personal 0.84.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Taste-Details Craft Loop'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Taste-Details Craft Loop')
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
