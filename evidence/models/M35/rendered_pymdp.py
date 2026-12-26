#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Hiring-Manager Honeypot\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Hiring-Manager Honeypot\nDescription:  \n\nState Space:\n  - Hidden States: 6\n  - Observations:  6\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.7223999999999999, 0.26520000000000005, 0.22199999999999998, 0.033600000000000005, 0.0744, 0.0036000000000000003], [0.11760000000000001, 0.5148, 0.078, 0.2064, 0.0456, 0.0564], [0.1032, 0.054400000000000004, 0.4588, 0.07560000000000001, 0.186, 0.0108], [0.016800000000000002, 0.10560000000000001, 0.1612, 0.46440000000000003, 0.11399999999999999, 0.16920000000000002], [0.0344, 0.0204, 0.059199999999999996, 0.030800000000000004, 0.3596, 0.04560000000000001], [0.005600000000000001, 0.0396, 0.020800000000000003, 0.1892, 0.22039999999999998, 0.7144]]
    B_data = [[[0.7392, 0.1628, 0.2432], [0.40319999999999995, 0.0484, 0.0768], [0.4048, 0.074, 0.0152], [0.2208, 0.022000000000000002, 0.0048], [0.264, 0.0592, 0.053200000000000004], [0.144, 0.0176, 0.016800000000000002]], [[0.10079999999999999, 0.057199999999999994, 0.3968], [0.4368, 0.1716, 0.5632], [0.0552, 0.026000000000000002, 0.0248], [0.23920000000000002, 0.07800000000000001, 0.0352], [0.036, 0.020800000000000003, 0.0868], [0.156, 0.062400000000000004, 0.12320000000000002]], [[0.1056, 0.45879999999999993, 0.10260000000000001], [0.0576, 0.1364, 0.0324], [0.33440000000000003, 0.444, 0.07600000000000001], [0.1824, 0.132, 0.024], [0.44, 0.35519999999999996, 0.22039999999999998], [0.24, 0.1056, 0.0696]], [[0.0144, 0.1612, 0.16740000000000002], [0.0624, 0.48360000000000003, 0.2376], [0.0456, 0.156, 0.124], [0.1976, 0.46799999999999997, 0.17600000000000002], [0.06, 0.1248, 0.3596], [0.26, 0.3744, 0.5104]], [[0.0352, 0.11839999999999999, 0.0342], [0.0192, 0.0352, 0.010799999999999999], [0.1408, 0.222, 0.2888], [0.0768, 0.066, 0.0912], [0.17600000000000002, 0.3256, 0.10640000000000001], [0.096, 0.0968, 0.033600000000000005]], [[0.0048, 0.041600000000000005, 0.055799999999999995], [0.020800000000000003, 0.12480000000000001, 0.07919999999999999], [0.0192, 0.078, 0.4712], [0.08320000000000001, 0.23399999999999999, 0.6688000000000001], [0.024, 0.1144, 0.1736], [0.10400000000000001, 0.3432, 0.24640000000000004]]]
    C_data = [-2.8, -1.0, 0.0, 1.8, 1.7, 3.5]
    D_data = [0.5700000000000001, 0.18, 0.1368, 0.043199999999999995, 0.053200000000000004, 0.016800000000000002]
    E_data = [0.6, 0.27, 0.13]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Hiring-Manager Honeypot', 'model_name': 'Hiring-Manager Honeypot', 'description': 'An illustrative factored categorical POMDP of the public-hiring-manager thesis in “2027 will be the year of ‘DMing the hiring manager’”, where a hiring manager chooses conventional JD publishing (u0), becoming a public honeypot (u1), or running upside-down DM hiring (u2). State factors separate attention-funnel stage s_funnel (Unseen behind JD, Honeypot attention, Upside-down conversations) from role design orientation s_role_fit (Fixed opening/process-first vs Shaped around candidate/people-first), giving six joint states. Observation modalities separate candidate signal o_candidate (AI slop/silence, top-talent attention, direct top-candidate DM) from role format o_role (fixed job spec vs shaped-around-candidate role), giving six joint observations. C_candidate=(-2.0, 0.8, 2.5), C_role=(-0.8, 1.0), D_funnel=(0.75, 0.18, 0.07), D_role_fit=(0.76, 0.24), and E=(0.60, 0.27, 0.13) encode stakes, start, and habit. Honeypot posts draw slop alongside attention, attention converts to DMs only when reach is replenished, and upside-down hiring shapes roles around people; this is an illustrative factored categorical POMDP, not an empirical forecast of hiring outcomes.', 'gnn_section': 'ActInfFactored', 'model_parameters': {'num_hidden_states': 6, 'num_obs': 6, 'num_actions': 3, 'num_factors': 2, 'num_modalities': 2, 'num_control_factors': 1, 'b_tensor_order_funnel': 'action_next_state_previous_state', 'b_tensor_order_role_fit': 'action_next_state_previous_state', 'num_timesteps': 16, 'gamma': 16.0, 'b_tensor_order': 'next_state_previous_state_action', 'num_state_factors': 2, 'state_factors': [{'name': 's_funnel', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_role_fit', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_candidate', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_role', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.7223999999999999, 0.26520000000000005, 0.22199999999999998, 0.033600000000000005, 0.0744, 0.0036000000000000003], [0.11760000000000001, 0.5148, 0.078, 0.2064, 0.0456, 0.0564], [0.1032, 0.054400000000000004, 0.4588, 0.07560000000000001, 0.186, 0.0108], [0.016800000000000002, 0.10560000000000001, 0.1612, 0.46440000000000003, 0.11399999999999999, 0.16920000000000002], [0.0344, 0.0204, 0.059199999999999996, 0.030800000000000004, 0.3596, 0.04560000000000001], [0.005600000000000001, 0.0396, 0.020800000000000003, 0.1892, 0.22039999999999998, 0.7144]], 'B': [[[0.7392, 0.1628, 0.2432], [0.40319999999999995, 0.0484, 0.0768], [0.4048, 0.074, 0.0152], [0.2208, 0.022000000000000002, 0.0048], [0.264, 0.0592, 0.053200000000000004], [0.144, 0.0176, 0.016800000000000002]], [[0.10079999999999999, 0.057199999999999994, 0.3968], [0.4368, 0.1716, 0.5632], [0.0552, 0.026000000000000002, 0.0248], [0.23920000000000002, 0.07800000000000001, 0.0352], [0.036, 0.020800000000000003, 0.0868], [0.156, 0.062400000000000004, 0.12320000000000002]], [[0.1056, 0.45879999999999993, 0.10260000000000001], [0.0576, 0.1364, 0.0324], [0.33440000000000003, 0.444, 0.07600000000000001], [0.1824, 0.132, 0.024], [0.44, 0.35519999999999996, 0.22039999999999998], [0.24, 0.1056, 0.0696]], [[0.0144, 0.1612, 0.16740000000000002], [0.0624, 0.48360000000000003, 0.2376], [0.0456, 0.156, 0.124], [0.1976, 0.46799999999999997, 0.17600000000000002], [0.06, 0.1248, 0.3596], [0.26, 0.3744, 0.5104]], [[0.0352, 0.11839999999999999, 0.0342], [0.0192, 0.0352, 0.010799999999999999], [0.1408, 0.222, 0.2888], [0.0768, 0.066, 0.0912], [0.17600000000000002, 0.3256, 0.10640000000000001], [0.096, 0.0968, 0.033600000000000005]], [[0.0048, 0.041600000000000005, 0.055799999999999995], [0.020800000000000003, 0.12480000000000001, 0.07919999999999999], [0.0192, 0.078, 0.4712], [0.08320000000000001, 0.23399999999999999, 0.6688000000000001], [0.024, 0.1144, 0.1736], [0.10400000000000001, 0.3432, 0.24640000000000004]]], 'C': [-2.8, -1.0, 0.0, 1.8, 1.7, 3.5], 'D': [0.5700000000000001, 0.18, 0.1368, 0.043199999999999995, 0.053200000000000004, 0.016800000000000002], 'E': [0.6, 0.27, 0.13]}, 'structured_pomdp': {'matrices': {'A_candidate': [[[0.84, 0.78], [0.3, 0.24], [0.12, 0.06]], [[0.12, 0.16], [0.62, 0.54], [0.3, 0.18]], [[0.04, 0.06], [0.08, 0.22], [0.58, 0.76]]], 'A_role': [[[0.86, 0.34], [0.74, 0.14], [0.62, 0.06]], [[0.14, 0.66], [0.26, 0.86], [0.38, 0.94]]], 'B_funnel': [[[0.84, 0.46, 0.3], [0.12, 0.38, 0.5], [0.04, 0.16, 0.2]], [[0.22, 0.1, 0.08], [0.62, 0.6, 0.48], [0.16, 0.3, 0.44]], [[0.64, 0.04, 0.14], [0.27, 0.2, 0.58], [0.09, 0.76, 0.28]]], 'B_role_fit': [[[0.88, 0.48], [0.12, 0.52]], [[0.74, 0.22], [0.26, 0.78]], [[0.38, 0.12], [0.62, 0.88]]], 'C_candidate': [-2.0, 0.8, 2.5], 'C_role': [-0.8, 1.0], 'D_funnel': [0.75, 0.18, 0.07], 'D_role_fit': [0.76, 0.24], 'E': [0.6, 0.27, 0.13]}, 'matrix_provenance': {'A_candidate': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_role': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_funnel': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_role_fit': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_candidate': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_role': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_funnel': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_role_fit': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_candidate', 'A_role'], 'shape': [6, 6], 'derived': True}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_funnel', 'B_role_fit'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_candidate', 'C_role'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_funnel', 'D_role_fit'], 'shape': [6], 'derived': True}}, 'state_factors': [{'name': 's_funnel', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_role_fit', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_candidate', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_role', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'adapter_notes': []}, 'matrix_provenance': {'A_candidate': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_role': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_funnel': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_role_fit': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_candidate': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_role': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_funnel': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_role_fit': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_candidate', 'A_role'], 'shape': [6, 6], 'derived': True}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_funnel', 'B_role_fit'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_candidate', 'C_role'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_funnel', 'D_role_fit'], 'shape': [6], 'derived': True}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's_funnel', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 's_role_fit', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'o_candidate', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 'o_role', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'u', 'dimensions': [3, 1], 'type': 'float', 'comment': None}], 'connections': [{'source': 'D_funnel', 'relation': '>', 'target': 's_funnel'}, {'source': 'D_role_fit', 'relation': '>', 'target': 's_role_fit'}, {'source': '(s_funnel,u)', 'relation': '>', 'target': 'B_funnel'}, {'source': '(s_role_fit,u)', 'relation': '>', 'target': 'B_role_fit'}, {'source': '(s_funnel,s_role_fit)', 'relation': '>', 'target': 'A_candidate'}, {'source': 'A_candidate', 'relation': '>', 'target': 'o_candidate'}, {'source': 'C_candidate', 'relation': '>', 'target': 'o_candidate'}, {'source': '(s_funnel,s_role_fit)', 'relation': '>', 'target': 'A_role'}, {'source': 'A_role', 'relation': '>', 'target': 'o_role'}, {'source': 'C_role', 'relation': '>', 'target': 'o_role'}, {'source': 'B_funnel', 'relation': '>', 'target': 's_funnel'}, {'source': 'B_role_fit', 'relation': '>', 'target': 's_role_fit'}], 'ontology_mapping': {'s_funnel': 'HiddenStateFactor0', 's_role_fit': 'HiddenStateFactor1', 'o_candidate': 'ObservationModality0', 'o_role': 'ObservationModality1', 'u': 'Action', 'A_candidate': 'LikelihoodMatrixModality0', 'A_role': 'LikelihoodMatrixModality1', 'B_funnel': 'TransitionMatrixFactor0', 'B_role_fit': 'TransitionMatrixFactor1', 'C_candidate': 'PreferenceModality0', 'C_role': 'PreferenceModality1', 'D_funnel': 'PriorFactor0', 'D_role_fit': 'PriorFactor1', 'E': 'Habit'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=16', 'equations': "# Factored categorical POMDP for Hiring-Manager Honeypot:\n# Joint hidden state s = (s_funnel, s_role_fit) with cardinalities 3 x 2 = 6;\n# joint observation o = (o_candidate, o_role) with cardinalities 3 x 2 = 6.\n# Likelihood factorizes across modalities:\n#   P(o | s) = A_candidate[o_candidate | s_funnel, s_role_fit] * A_role[o_role | s_funnel, s_role_fit]\n# Transition factorizes across state factors:\n#   P(s' | s, u) = B_funnel[s_funnel' | s_funnel, u] * B_role_fit[s_role_fit' | s_role_fit, u]\n# Preference sums across modalities:\n#   C(o) = C_candidate[o_candidate] + C_role[o_role] = (-2.00,0.80,2.50)[candidate] + (-0.80,1.00)[role].\n# Belief update after observation o_t and previous action u_{t-1}:\n#   q(s_t) propto [prod_m A_m[o_{m,t} | s_t]] * sum_{s_{t-1}} [prod_f B_f[s_{f,t} | s_{f,t-1}, u_{t-1}]] q(s_{t-1}).\n# Expected utility, state information gain, and one-step policy posterior:\n#   EU(u) = sum_o q(o | u) C(o);  IG(u) = I(S'; O | u);\n#   neg-EFE(u) = EU(u) + IG(u);  q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)).\n#\n# Conventional JD publishing (u0) keeps unseen 0.84 and submerges attention 0.46 while keeping roles fixed (0.88); public honeypot reach (u1) turns unseen into attention 0.62, sustains attention 0.60, replenishes from conversations 0.48, and slowly shifts role format toward shaped (0.26 fixed→shaped, 0.78 shaped retention); upside-down DM hiring (u2) converts attention into direct conversations 0.76 and shapes roles strongly (0.62 fixed→shaped, 0.88 shaped retention), fails cold from unseen 0.64, and erodes conversations back to attention 0.58 when repeated without fresh reach. Two modalities keep candidate attention separate from role format, and honeypot reach emits slop 0.24–0.30 alongside attention.\n#\n# Exact t=0 policy values and t=1 belief updates are generated from these committed factorized\n# matrices in evidence/worked_examples/M35.json and the manuscript table; they are\n# not hand-copied here.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 16)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Hiring-Manager Honeypot'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Hiring-Manager Honeypot')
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
