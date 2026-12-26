#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Experience-Seeking Consumer Choice\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Experience-Seeking Consumer Choice\nDescription:  \n\nState Space:\n  - Hidden States: 6\n  - Observations:  6\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.6020000000000001, 0.24640000000000004, 0.21599999999999997, 0.0256, 0.0928, 0.0024], [0.09800000000000002, 0.31360000000000005, 0.084, 0.1344, 0.0672, 0.0376], [0.20640000000000003, 0.1408, 0.43199999999999994, 0.1024, 0.19720000000000001, 0.010799999999999999], [0.03360000000000001, 0.17920000000000003, 0.168, 0.5376, 0.1428, 0.1692], [0.05160000000000001, 0.0528, 0.072, 0.032, 0.29, 0.0468], [0.008400000000000003, 0.06720000000000001, 0.028, 0.168, 0.21, 0.7332]]
    B_data = [[[0.7395999999999999, 0.17920000000000003, 0.22], [0.4472, 0.05760000000000001, 0.12000000000000001], [0.4472, 0.06720000000000001, 0.022000000000000002], [0.27040000000000003, 0.0216, 0.012], [0.3096, 0.05600000000000001, 0.07919999999999999], [0.1872, 0.018, 0.043199999999999995]], [[0.1204, 0.1408, 0.28], [0.4128, 0.2624, 0.38000000000000006], [0.0728, 0.0528, 0.028000000000000004], [0.2496, 0.0984, 0.038000000000000006], [0.0504, 0.044000000000000004, 0.1008], [0.17279999999999998, 0.082, 0.1368]], [[0.08600000000000001, 0.31360000000000005, 0.1848], [0.052000000000000005, 0.10080000000000003, 0.10079999999999999], [0.3268, 0.35840000000000005, 0.1012], [0.1976, 0.11520000000000001, 0.0552], [0.3956, 0.30240000000000006, 0.2376], [0.23920000000000002, 0.09720000000000001, 0.1296]], [[0.014, 0.2464, 0.2352], [0.048, 0.4592000000000001, 0.31920000000000004], [0.053200000000000004, 0.2816, 0.12880000000000003], [0.1824, 0.5248, 0.1748], [0.06440000000000001, 0.2376, 0.30240000000000006], [0.2208, 0.4428, 0.41040000000000004]], [[0.0344, 0.06720000000000001, 0.0352], [0.020800000000000003, 0.0216, 0.019200000000000002], [0.08600000000000001, 0.13440000000000002, 0.31679999999999997], [0.052000000000000005, 0.0432, 0.17279999999999998], [0.1548, 0.2016, 0.12320000000000002], [0.0936, 0.0648, 0.06720000000000001]], [[0.005600000000000001, 0.05279999999999999, 0.044800000000000006], [0.0192, 0.09840000000000002, 0.06080000000000001], [0.014000000000000002, 0.1056, 0.4032], [0.048, 0.1968, 0.5472], [0.0252, 0.15839999999999999, 0.15680000000000002], [0.08639999999999999, 0.29519999999999996, 0.21280000000000002]]]
    C_data = [-2.4, -0.3999999999999999, -0.09999999999999998, 1.9000000000000001, 1.2000000000000002, 3.2]
    D_data = [0.4752, 0.18480000000000002, 0.1656, 0.06440000000000001, 0.07919999999999999, 0.030800000000000004]
    E_data = [0.52, 0.32, 0.16]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Experience-Seeking Consumer Choice', 'model_name': 'Experience-Seeking Consumer Choice', 'description': 'An illustrative factored categorical POMDP of the experiencemaxxing thesis in “Experiencemaxxing”, where a consumer allocates sessions among efficient utility work (u0), a solo AI experience (u1), and inviting friends to co-create (u2). State factors separate experience depth s_depth (Shallow/utilitarian, Responsive solo, Shared immersive) from memory persistence s_persistence (Stateless novelty vs Persistent memory/world), giving six joint states. Observation modalities separate experience outcome o_experience (flat/utilitarian, engaging adaptive, shared story worth remembering) from continuity o_continuity (one-off/forgettable vs memorable/return-worthy), giving six joint observations. C_experience=(-1.5, 0.8, 2.1), C_continuity=(-0.9, 1.1), D_depth=(0.66, 0.23, 0.11), D_persistence=(0.72, 0.28), and E=(0.52, 0.32, 0.16) encode hedonic stakes, starting point, and habit. Solo engagement builds responsive experiences and persistence, inviting friends converts responsive solo into shared co-creation but lapses without solo engagement, and utility keeps or drags sessions shallow; this is an illustrative factored categorical POMDP, not an empirical forecast of entertainment demand.', 'gnn_section': 'ActInfFactored', 'model_parameters': {'num_hidden_states': 6, 'num_obs': 6, 'num_actions': 3, 'num_factors': 2, 'num_modalities': 2, 'num_control_factors': 1, 'b_tensor_order_depth': 'action_next_state_previous_state', 'b_tensor_order_persistence': 'action_next_state_previous_state', 'num_timesteps': 12, 'gamma': 16.0, 'b_tensor_order': 'next_state_previous_state_action', 'num_state_factors': 2, 'state_factors': [{'name': 's_depth', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_persistence', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_experience', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_continuity', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.6020000000000001, 0.24640000000000004, 0.21599999999999997, 0.0256, 0.0928, 0.0024], [0.09800000000000002, 0.31360000000000005, 0.084, 0.1344, 0.0672, 0.0376], [0.20640000000000003, 0.1408, 0.43199999999999994, 0.1024, 0.19720000000000001, 0.010799999999999999], [0.03360000000000001, 0.17920000000000003, 0.168, 0.5376, 0.1428, 0.1692], [0.05160000000000001, 0.0528, 0.072, 0.032, 0.29, 0.0468], [0.008400000000000003, 0.06720000000000001, 0.028, 0.168, 0.21, 0.7332]], 'B': [[[0.7395999999999999, 0.17920000000000003, 0.22], [0.4472, 0.05760000000000001, 0.12000000000000001], [0.4472, 0.06720000000000001, 0.022000000000000002], [0.27040000000000003, 0.0216, 0.012], [0.3096, 0.05600000000000001, 0.07919999999999999], [0.1872, 0.018, 0.043199999999999995]], [[0.1204, 0.1408, 0.28], [0.4128, 0.2624, 0.38000000000000006], [0.0728, 0.0528, 0.028000000000000004], [0.2496, 0.0984, 0.038000000000000006], [0.0504, 0.044000000000000004, 0.1008], [0.17279999999999998, 0.082, 0.1368]], [[0.08600000000000001, 0.31360000000000005, 0.1848], [0.052000000000000005, 0.10080000000000003, 0.10079999999999999], [0.3268, 0.35840000000000005, 0.1012], [0.1976, 0.11520000000000001, 0.0552], [0.3956, 0.30240000000000006, 0.2376], [0.23920000000000002, 0.09720000000000001, 0.1296]], [[0.014, 0.2464, 0.2352], [0.048, 0.4592000000000001, 0.31920000000000004], [0.053200000000000004, 0.2816, 0.12880000000000003], [0.1824, 0.5248, 0.1748], [0.06440000000000001, 0.2376, 0.30240000000000006], [0.2208, 0.4428, 0.41040000000000004]], [[0.0344, 0.06720000000000001, 0.0352], [0.020800000000000003, 0.0216, 0.019200000000000002], [0.08600000000000001, 0.13440000000000002, 0.31679999999999997], [0.052000000000000005, 0.0432, 0.17279999999999998], [0.1548, 0.2016, 0.12320000000000002], [0.0936, 0.0648, 0.06720000000000001]], [[0.005600000000000001, 0.05279999999999999, 0.044800000000000006], [0.0192, 0.09840000000000002, 0.06080000000000001], [0.014000000000000002, 0.1056, 0.4032], [0.048, 0.1968, 0.5472], [0.0252, 0.15839999999999999, 0.15680000000000002], [0.08639999999999999, 0.29519999999999996, 0.21280000000000002]]], 'C': [-2.4, -0.3999999999999999, -0.09999999999999998, 1.9000000000000001, 1.2000000000000002, 3.2], 'D': [0.4752, 0.18480000000000002, 0.1656, 0.06440000000000001, 0.07919999999999999, 0.030800000000000004], 'E': [0.52, 0.32, 0.16]}, 'structured_pomdp': {'matrices': {'A_experience': [[[0.7, 0.56], [0.3, 0.16], [0.16, 0.04]], [[0.24, 0.32], [0.6, 0.64], [0.34, 0.18]], [[0.06, 0.12], [0.1, 0.2], [0.5, 0.78]]], 'A_continuity': [[[0.86, 0.44], [0.72, 0.16], [0.58, 0.06]], [[0.14, 0.56], [0.28, 0.84], [0.42, 0.94]]], 'B_depth': [[[0.86, 0.52, 0.36], [0.1, 0.38, 0.46], [0.04, 0.1, 0.18]], [[0.32, 0.12, 0.1], [0.56, 0.64, 0.54], [0.12, 0.24, 0.36]], [[0.5, 0.05, 0.18], [0.42, 0.23, 0.54], [0.08, 0.72, 0.28]]], 'B_persistence': [[[0.86, 0.52], [0.14, 0.48]], [[0.56, 0.18], [0.44, 0.82]], [[0.44, 0.24], [0.56, 0.76]]], 'C_experience': [-1.5, 0.8, 2.1], 'C_continuity': [-0.9, 1.1], 'D_depth': [0.66, 0.23, 0.11], 'D_persistence': [0.72, 0.28], 'E': [0.52, 0.32, 0.16]}, 'matrix_provenance': {'A_experience': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_continuity': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_depth': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': True, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_persistence': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_experience': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_continuity': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_depth': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_persistence': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_continuity', 'A_experience'], 'shape': [6, 6], 'derived': True}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_depth', 'B_persistence'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_continuity', 'C_experience'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_depth', 'D_persistence'], 'shape': [6], 'derived': True}}, 'state_factors': [{'name': 's_depth', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_persistence', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_experience', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_continuity', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'adapter_notes': []}, 'matrix_provenance': {'A_experience': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_continuity': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_depth': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': True, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_persistence': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_experience': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_continuity': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_depth': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_persistence': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_continuity', 'A_experience'], 'shape': [6, 6], 'derived': True}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_depth', 'B_persistence'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_continuity', 'C_experience'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_depth', 'D_persistence'], 'shape': [6], 'derived': True}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's_depth', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 's_persistence', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'o_experience', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 'o_continuity', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'u', 'dimensions': [3, 1], 'type': 'float', 'comment': None}], 'connections': [{'source': 'D_depth', 'relation': '>', 'target': 's_depth'}, {'source': 'D_persistence', 'relation': '>', 'target': 's_persistence'}, {'source': '(s_depth,u)', 'relation': '>', 'target': 'B_depth'}, {'source': '(s_persistence,u)', 'relation': '>', 'target': 'B_persistence'}, {'source': '(s_depth,s_persistence)', 'relation': '>', 'target': 'A_experience'}, {'source': 'A_experience', 'relation': '>', 'target': 'o_experience'}, {'source': 'C_experience', 'relation': '>', 'target': 'o_experience'}, {'source': '(s_depth,s_persistence)', 'relation': '>', 'target': 'A_continuity'}, {'source': 'A_continuity', 'relation': '>', 'target': 'o_continuity'}, {'source': 'C_continuity', 'relation': '>', 'target': 'o_continuity'}, {'source': 'B_depth', 'relation': '>', 'target': 's_depth'}, {'source': 'B_persistence', 'relation': '>', 'target': 's_persistence'}], 'ontology_mapping': {'s_depth': 'HiddenStateFactor0', 's_persistence': 'HiddenStateFactor1', 'o_experience': 'ObservationModality0', 'o_continuity': 'ObservationModality1', 'u': 'Action', 'A_experience': 'LikelihoodMatrixModality0', 'A_continuity': 'LikelihoodMatrixModality1', 'B_depth': 'TransitionMatrixFactor0', 'B_persistence': 'TransitionMatrixFactor1', 'C_experience': 'PreferenceModality0', 'C_continuity': 'PreferenceModality1', 'D_depth': 'PriorFactor0', 'D_persistence': 'PriorFactor1', 'E': 'Habit'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Factored categorical POMDP for Experience-Seeking Consumer Choice:\n# Joint hidden state s = (s_depth, s_persistence) with cardinalities 3 x 2 = 6;\n# joint observation o = (o_experience, o_continuity) with cardinalities 3 x 2 = 6.\n# Likelihood factorizes across modalities:\n#   P(o | s) = A_experience[o_experience | s_depth, s_persistence] * A_continuity[o_continuity | s_depth, s_persistence]\n# Transition factorizes across state factors:\n#   P(s' | s, u) = B_depth[s_depth' | s_depth, u] * B_persistence[s_persistence' | s_persistence, u]\n# Preference sums across modalities:\n#   C(o) = C_experience[o_experience] + C_continuity[o_continuity] = (-1.50,0.80,2.10)[experience] + (-0.90,1.10)[continuity].\n# Belief update after observation o_t and previous action u_{t-1}:\n#   q(s_t) propto [prod_m A_m[o_{m,t} | s_t]] * sum_{s_{t-1}} [prod_f B_f[s_{f,t} | s_{f,t-1}, u_{t-1}]] q(s_{t-1}).\n# Expected utility, state information gain, and one-step policy posterior:\n#   EU(u) = sum_o q(o | u) C(o);  IG(u) = I(S'; O | u);\n#   neg-EFE(u) = EU(u) + IG(u);  q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)).\n#\n# Utility (u0) keeps shallow sessions shallow (0.86) and erodes persistence (persistent→stateless 0.52); solo engagement (u1) lifts shallow into responsive 0.56, builds persistence 0.44, and sustains shared sessions only as responsive fallback 0.54; inviting friends (u2) converts responsive solo into shared co-creation 0.72 and builds persistence 0.56, but is premature from shallow 0.50 and lapses under repetition (shared→responsive 0.54, shared→shallow 0.18). Two modalities separate experience outcome from continuity, and novelty sheen lets shallow states look adaptive 0.24/0.32 while reading forgettable 0.86/0.44.\n#\n# Exact t=0 policy values and t=1 belief updates are generated from these committed factorized\n# matrices in evidence/worked_examples/M37.json and the manuscript table; they are\n# not hand-copied here.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Experience-Seeking Consumer Choice'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Experience-Seeking Consumer Choice')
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
