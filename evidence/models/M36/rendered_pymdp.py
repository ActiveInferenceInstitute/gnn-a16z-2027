#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Revision-History Talent Signal\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Revision-History Talent Signal\nDescription:  \n\nState Space:\n  - Hidden States: 6\n  - Observations:  6\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.5808, 0.24359999999999998, 0.2736, 0.033600000000000005, 0.1584, 0.0032], [0.0792, 0.33640000000000003, 0.08639999999999999, 0.10640000000000001, 0.0816, 0.0368], [0.2376, 0.14280000000000004, 0.3952, 0.1584, 0.2772, 0.0144], [0.0324, 0.19720000000000001, 0.1248, 0.5016, 0.1428, 0.1656], [0.06160000000000001, 0.033600000000000005, 0.0912, 0.048, 0.22440000000000002, 0.062400000000000004], [0.008400000000000001, 0.046400000000000004, 0.0288, 0.15200000000000002, 0.11560000000000002, 0.7176]]
    B_data = [[[0.6888, 0.084, 0.28080000000000005], [0.41, 0.03200000000000001, 0.1144], [0.42, 0.0336, 0.0216], [0.25, 0.0128, 0.0088], [0.2856, 0.042, 0.0432], [0.17, 0.016, 0.0176]], [[0.13119999999999998, 0.11599999999999999, 0.23920000000000002], [0.41, 0.16800000000000004, 0.4056], [0.08, 0.0464, 0.0184], [0.25, 0.0672, 0.031200000000000002], [0.054400000000000004, 0.057999999999999996, 0.0368], [0.17, 0.084, 0.062400000000000004]], [[0.1092, 0.2688, 0.1728], [0.065, 0.10240000000000002, 0.0704], [0.3024, 0.1848, 0.09720000000000001], [0.18, 0.0704, 0.039599999999999996], [0.3696, 0.17639999999999997, 0.27], [0.22, 0.0672, 0.11]], [[0.020800000000000003, 0.3712, 0.1472], [0.065, 0.5376000000000001, 0.24960000000000002], [0.0576, 0.2552, 0.0828], [0.18, 0.3696, 0.1404], [0.0704, 0.24359999999999998, 0.23], [0.22, 0.35279999999999995, 0.39]], [[0.042, 0.0672, 0.0864], [0.025, 0.025600000000000005, 0.0352], [0.11760000000000001, 0.20159999999999997, 0.4212], [0.07, 0.0768, 0.1716], [0.1848, 0.20159999999999997, 0.2268], [0.11, 0.0768, 0.0924]], [[0.008, 0.0928, 0.0736], [0.025, 0.13440000000000002, 0.12480000000000001], [0.022400000000000003, 0.2784, 0.3588], [0.07, 0.40319999999999995, 0.6084], [0.0352, 0.2784, 0.1932], [0.11, 0.40319999999999995, 0.3276]]]
    C_data = [-3.4, -1.2, -0.6, 1.6, 1.6, 3.8]
    D_data = [0.5327999999999999, 0.1872, 0.148, 0.052, 0.059199999999999996, 0.020800000000000003]
    E_data = [0.56, 0.31, 0.13]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Revision-History Talent Signal', 'model_name': 'Revision-History Talent Signal', 'description': 'An illustrative factored categorical POMDP of the revision-history thesis in “The hiring signal is in the edit history”, where a recruiter or hiring manager chooses finished-artifact judging (u0), a revision interview (u1), or centering revision history in hiring (u2). State factors separate process visibility s_process (Opaque polished artifact, Revision behavior observed, Verified intervention judgment) from explanation depth s_explanation (Surface rationale vs Tradeoff + disconfirming evidence), giving six joint states. Observation modalities separate process evidence o_evidence (finished product only, revision moves/rationale, confirmed intervention judgment) from rationale quality o_rationale (vague justification vs tradeoff and disconfirming test stated), giving six joint observations. C_evidence=(-2.4, 0.4, 2.6), C_rationale=(-1.0, 1.2), D_process=(0.72, 0.20, 0.08), D_explanation=(0.74, 0.26), and E=(0.56, 0.31, 0.13) encode stakes, start, and habit. Polished artifacts can mimic rationale while hiding process, revision interviews surface behavior and tradeoff reasoning, and repeated centering without fresh interviews calcifies; this is an illustrative factored categorical POMDP, not a validated selection instrument or empirical forecast.', 'gnn_section': 'ActInfFactored', 'model_parameters': {'num_hidden_states': 6, 'num_obs': 6, 'num_actions': 3, 'num_factors': 2, 'num_modalities': 2, 'num_control_factors': 1, 'b_tensor_order_process': 'action_next_state_previous_state', 'b_tensor_order_explanation': 'action_next_state_previous_state', 'num_timesteps': 12, 'gamma': 16.0, 'b_tensor_order': 'next_state_previous_state_action', 'num_state_factors': 2, 'state_factors': [{'name': 's_process', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_explanation', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_evidence', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_rationale', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.5808, 0.24359999999999998, 0.2736, 0.033600000000000005, 0.1584, 0.0032], [0.0792, 0.33640000000000003, 0.08639999999999999, 0.10640000000000001, 0.0816, 0.0368], [0.2376, 0.14280000000000004, 0.3952, 0.1584, 0.2772, 0.0144], [0.0324, 0.19720000000000001, 0.1248, 0.5016, 0.1428, 0.1656], [0.06160000000000001, 0.033600000000000005, 0.0912, 0.048, 0.22440000000000002, 0.062400000000000004], [0.008400000000000001, 0.046400000000000004, 0.0288, 0.15200000000000002, 0.11560000000000002, 0.7176]], 'B': [[[0.6888, 0.084, 0.28080000000000005], [0.41, 0.03200000000000001, 0.1144], [0.42, 0.0336, 0.0216], [0.25, 0.0128, 0.0088], [0.2856, 0.042, 0.0432], [0.17, 0.016, 0.0176]], [[0.13119999999999998, 0.11599999999999999, 0.23920000000000002], [0.41, 0.16800000000000004, 0.4056], [0.08, 0.0464, 0.0184], [0.25, 0.0672, 0.031200000000000002], [0.054400000000000004, 0.057999999999999996, 0.0368], [0.17, 0.084, 0.062400000000000004]], [[0.1092, 0.2688, 0.1728], [0.065, 0.10240000000000002, 0.0704], [0.3024, 0.1848, 0.09720000000000001], [0.18, 0.0704, 0.039599999999999996], [0.3696, 0.17639999999999997, 0.27], [0.22, 0.0672, 0.11]], [[0.020800000000000003, 0.3712, 0.1472], [0.065, 0.5376000000000001, 0.24960000000000002], [0.0576, 0.2552, 0.0828], [0.18, 0.3696, 0.1404], [0.0704, 0.24359999999999998, 0.23], [0.22, 0.35279999999999995, 0.39]], [[0.042, 0.0672, 0.0864], [0.025, 0.025600000000000005, 0.0352], [0.11760000000000001, 0.20159999999999997, 0.4212], [0.07, 0.0768, 0.1716], [0.1848, 0.20159999999999997, 0.2268], [0.11, 0.0768, 0.0924]], [[0.008, 0.0928, 0.0736], [0.025, 0.13440000000000002, 0.12480000000000001], [0.022400000000000003, 0.2784, 0.3588], [0.07, 0.40319999999999995, 0.6084], [0.0352, 0.2784, 0.1932], [0.11, 0.40319999999999995, 0.3276]]], 'C': [-3.4, -1.2, -0.6, 1.6, 1.6, 3.8], 'D': [0.5327999999999999, 0.1872, 0.148, 0.052, 0.059199999999999996, 0.020800000000000003], 'E': [0.56, 0.31, 0.13]}, 'structured_pomdp': {'matrices': {'A_evidence': [[[0.66, 0.58], [0.36, 0.14], [0.24, 0.04]], [[0.27, 0.34], [0.52, 0.66], [0.42, 0.18]], [[0.07, 0.08], [0.12, 0.2], [0.34, 0.78]]], 'A_rationale': [[[0.88, 0.42], [0.76, 0.24], [0.66, 0.08]], [[0.12, 0.58], [0.24, 0.76], [0.34, 0.92]]], 'B_process': [[[0.82, 0.5, 0.34], [0.13, 0.36, 0.44], [0.05, 0.14, 0.22]], [[0.2, 0.08, 0.1], [0.64, 0.44, 0.42], [0.16, 0.48, 0.48]], [[0.52, 0.04, 0.08], [0.32, 0.18, 0.5], [0.16, 0.78, 0.42]]], 'B_explanation': [[[0.84, 0.5], [0.16, 0.5]], [[0.42, 0.16], [0.58, 0.84]], [[0.54, 0.22], [0.46, 0.78]]], 'C_evidence': [-2.4, 0.4, 2.6], 'C_rationale': [-1.0, 1.2], 'D_process': [0.72, 0.2, 0.08], 'D_explanation': [0.74, 0.26], 'E': [0.56, 0.31, 0.13]}, 'matrix_provenance': {'A_evidence': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_rationale': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_process': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_explanation': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_evidence': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_rationale': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_process': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_explanation': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_evidence', 'A_rationale'], 'shape': [6, 6], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.5808, 0.24359999999999996, 0.2736, 0.033600000000000005, 0.1584, 0.0032], [0.0792, 0.3364, 0.08639999999999999, 0.10640000000000001, 0.0816, 0.0368], [0.2376, 0.1428, 0.3952, 0.1584, 0.2772, 0.0144], [0.0324, 0.1972, 0.1248, 0.5016, 0.1428, 0.1656], [0.06160000000000001, 0.0336, 0.0912, 0.048, 0.22440000000000002, 0.062400000000000004], [0.008400000000000001, 0.0464, 0.0288, 0.15200000000000002, 0.11560000000000002, 0.7176]]}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_explanation', 'B_process'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': False}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_evidence', 'C_rationale'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_explanation', 'D_process'], 'shape': [6], 'derived': True}}, 'state_factors': [{'name': 's_process', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_explanation', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_evidence', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_rationale', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'adapter_notes': []}, 'matrix_provenance': {'A_evidence': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_rationale': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_process': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_explanation': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_evidence': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_rationale': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_process': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_explanation': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_evidence', 'A_rationale'], 'shape': [6, 6], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.5808, 0.24359999999999996, 0.2736, 0.033600000000000005, 0.1584, 0.0032], [0.0792, 0.3364, 0.08639999999999999, 0.10640000000000001, 0.0816, 0.0368], [0.2376, 0.1428, 0.3952, 0.1584, 0.2772, 0.0144], [0.0324, 0.1972, 0.1248, 0.5016, 0.1428, 0.1656], [0.06160000000000001, 0.0336, 0.0912, 0.048, 0.22440000000000002, 0.062400000000000004], [0.008400000000000001, 0.0464, 0.0288, 0.15200000000000002, 0.11560000000000002, 0.7176]]}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_explanation', 'B_process'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': False}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_evidence', 'C_rationale'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_explanation', 'D_process'], 'shape': [6], 'derived': True}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's_process', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 's_explanation', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'o_evidence', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 'o_rationale', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'u', 'dimensions': [3, 1], 'type': 'float', 'comment': None}], 'connections': [{'source': 'D_process', 'relation': '>', 'target': 's_process'}, {'source': 'D_explanation', 'relation': '>', 'target': 's_explanation'}, {'source': '(s_process,u)', 'relation': '>', 'target': 'B_process'}, {'source': '(s_explanation,u)', 'relation': '>', 'target': 'B_explanation'}, {'source': '(s_process,s_explanation)', 'relation': '>', 'target': 'A_evidence'}, {'source': 'A_evidence', 'relation': '>', 'target': 'o_evidence'}, {'source': 'C_evidence', 'relation': '>', 'target': 'o_evidence'}, {'source': '(s_process,s_explanation)', 'relation': '>', 'target': 'A_rationale'}, {'source': 'A_rationale', 'relation': '>', 'target': 'o_rationale'}, {'source': 'C_rationale', 'relation': '>', 'target': 'o_rationale'}, {'source': 'B_process', 'relation': '>', 'target': 's_process'}, {'source': 'B_explanation', 'relation': '>', 'target': 's_explanation'}], 'ontology_mapping': {'s_process': 'HiddenStateFactor0', 's_explanation': 'HiddenStateFactor1', 'o_evidence': 'ObservationModality0', 'o_rationale': 'ObservationModality1', 'u': 'Action', 'A_evidence': 'LikelihoodMatrixModality0', 'A_rationale': 'LikelihoodMatrixModality1', 'B_process': 'TransitionMatrixFactor0', 'B_explanation': 'TransitionMatrixFactor1', 'C_evidence': 'PreferenceModality0', 'C_rationale': 'PreferenceModality1', 'D_process': 'PriorFactor0', 'D_explanation': 'PriorFactor1', 'E': 'Habit'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Factored categorical POMDP for Revision-History Talent Signal:\n# Joint hidden state s = (s_process, s_explanation) with cardinalities 3 x 2 = 6;\n# joint observation o = (o_evidence, o_rationale) with cardinalities 3 x 2 = 6.\n# Likelihood factorizes across modalities:\n#   P(o | s) = A_evidence[o_evidence | s_process, s_explanation] * A_rationale[o_rationale | s_process, s_explanation]\n# Transition factorizes across state factors:\n#   P(s' | s, u) = B_process[s_process' | s_process, u] * B_explanation[s_explanation' | s_explanation, u]\n# Preference sums across modalities:\n#   C(o) = C_evidence[o_evidence] + C_rationale[o_rationale] = (-2.40,0.40,2.60)[evidence] + (-1.00,1.20)[rationale].\n# Belief update after observation o_t and previous action u_{t-1}:\n#   q(s_t) propto [prod_m A_m[o_{m,t} | s_t]] * sum_{s_{t-1}} [prod_f B_f[s_{f,t} | s_{f,t-1}, u_{t-1}]] q(s_{t-1}).\n# Expected utility, state information gain, and one-step policy posterior:\n#   EU(u) = sum_o q(o | u) C(o);  IG(u) = I(S'; O | u);\n#   neg-EFE(u) = EU(u) + IG(u);  q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)).\n#\n# Artifact judging (u0) keeps process opaque (0.82) and explanation shallow (0.84); revision interviews (u1) surface process from opaque (0.64 to observed) and deepen explanation (0.58 shallow→deep) but may leave judgment observed (0.44 observed, 0.48 verified). Centering revision history (u2) converts observed process into verified judgment (0.78) and deepens explanation (0.46), but repeated centering from verified erodes back to observed 0.50 with only 0.42 staying verified and calcifies explanation (deep→shallow 0.22). Two modalities keep process evidence separate from rationale quality; polished artifacts emit rationale 0.27–0.34 while opaque and shallow explanations read vague 0.66–0.88.\n#\n# Exact t=0 policy values and t=1 belief updates are generated from these committed factorized\n# matrices in evidence/worked_examples/M36.json and the manuscript table; they are\n# not hand-copied here.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Revision-History Talent Signal'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Revision-History Talent Signal')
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
