#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Bio-Computing Validation Gate\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Bio-Computing Validation Gate\nDescription:  \n\nState Space:\n  - Hidden States: 6\n  - Observations:  6\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.6864, 0.29, 0.2304, 0.0352, 0.16240000000000002, 0.0096], [0.0936, 0.29, 0.1296, 0.12480000000000001, 0.11760000000000001, 0.0704], [0.15839999999999999, 0.17, 0.35840000000000005, 0.1628, 0.1508, 0.0192], [0.021599999999999998, 0.17, 0.2016, 0.5772, 0.1092, 0.1408], [0.0352, 0.04, 0.0512, 0.022000000000000002, 0.2668, 0.0912], [0.0048, 0.04, 0.0288, 0.07800000000000001, 0.1932, 0.6688000000000001]]
    B_data = [[[0.11399999999999999, 0.3248, 0.5032000000000001], [0.053200000000000004, 0.19039999999999996, 0.22200000000000003], [0.054, 0.0464, 0.054400000000000004], [0.0252, 0.027200000000000002, 0.024], [0.054, 0.0696, 0.1632], [0.0252, 0.0408, 0.072]], [[0.26599999999999996, 0.2352, 0.2368], [0.3268, 0.3696, 0.518], [0.126, 0.0336, 0.0256], [0.1548, 0.05280000000000001, 0.055999999999999994], [0.126, 0.05039999999999999, 0.0768], [0.1548, 0.0792, 0.16799999999999998]], [[0.162, 0.19719999999999996, 0.12240000000000001], [0.07560000000000001, 0.11559999999999998, 0.054000000000000006], [0.198, 0.23199999999999998, 0.1632], [0.09240000000000001, 0.136, 0.072], [0.126, 0.3132, 0.2992], [0.058800000000000005, 0.1836, 0.132]], [[0.378, 0.1428, 0.0576], [0.46440000000000003, 0.22439999999999996, 0.126], [0.46199999999999997, 0.168, 0.0768], [0.5676, 0.264, 0.16799999999999998], [0.294, 0.2268, 0.1408], [0.36119999999999997, 0.35640000000000005, 0.308]], [[0.024, 0.05799999999999999, 0.05440000000000001], [0.011200000000000002, 0.033999999999999996, 0.024000000000000004], [0.048, 0.3016, 0.4624000000000001], [0.022400000000000003, 0.1768, 0.20400000000000001], [0.12, 0.19720000000000001, 0.21760000000000002], [0.05600000000000001, 0.11560000000000001, 0.09599999999999999]], [[0.055999999999999994, 0.041999999999999996, 0.0256], [0.0688, 0.06599999999999999, 0.05600000000000001], [0.11199999999999999, 0.2184, 0.21760000000000002], [0.1376, 0.3432, 0.476], [0.27999999999999997, 0.1428, 0.1024], [0.34400000000000003, 0.2244, 0.22399999999999995]]]
    C_data = [-2.7, -1.8000000000000003, -0.2, 0.7, 1.7999999999999998, 2.6999999999999997]
    D_data = [0.4588, 0.1612, 0.17759999999999998, 0.0624, 0.10360000000000001, 0.0364]
    E_data = [0.46, 0.24, 0.3]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Bio-Computing Validation Gate', 'model_name': 'Bio-Computing Validation Gate', 'description': "A factored categorical Active Inference model of Guy Wuollet's bio-computing commercialization thesis, in which a platform or venture lead decides whether to stabilize cultures, validate in drug discovery, or scale toward a new architecture. State factor s_maturity distinguishes fragile_demo, viable_assay, and commercial_architecture while s_culture_health distinguishes oxidation_prone from microfluidic_stable, because living tissue viability and commercial stage vary semi-independently and can fail at any scale. Modalities o_commercial (viability_failure, validation_signal, commercial_traction) and o_culture (culture_unstable, culture_stable) are noisy: commercial scale still crashes 0.28 under oxidation-prone health, and viable assays rarely trace to traction (0.08-0.10). Actions are u[0] Stabilize cultures, u[1] Validate in drug discovery, and u[2] Scale toward new architecture. Log-preferences C_commercial = (-2.2, 0.3, 2.3) and C_culture = (-0.5, 0.4) reward commercial traction and stable cultures while penalizing viability failure; D_maturity = (0.62, 0.24, 0.14), D_culture_health = (0.74, 0.26), and E = (0.46, 0.24, 0.30) start mostly fragile/oxidation-prone with a maintenance habit; this is an illustrative factored categorical POMDP, not an empirical forecast.", 'gnn_section': 'ActInfFactored', 'model_parameters': {'num_hidden_states': 6, 'num_obs': 6, 'num_actions': 3, 'num_factors': 2, 'num_modalities': 2, 'num_control_factors': 1, 'b_tensor_order_maturity': 'action_next_state_previous_state', 'b_tensor_order_culture_health': 'action_next_state_previous_state', 'num_timesteps': 12, 'gamma': 16.0, 'b_tensor_order': 'next_state_previous_state_action', 'num_state_factors': 2, 'state_factors': [{'name': 's_maturity', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_culture_health', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_commercial', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_culture', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.6864, 0.29, 0.2304, 0.0352, 0.16240000000000002, 0.0096], [0.0936, 0.29, 0.1296, 0.12480000000000001, 0.11760000000000001, 0.0704], [0.15839999999999999, 0.17, 0.35840000000000005, 0.1628, 0.1508, 0.0192], [0.021599999999999998, 0.17, 0.2016, 0.5772, 0.1092, 0.1408], [0.0352, 0.04, 0.0512, 0.022000000000000002, 0.2668, 0.0912], [0.0048, 0.04, 0.0288, 0.07800000000000001, 0.1932, 0.6688000000000001]], 'B': [[[0.11399999999999999, 0.3248, 0.5032000000000001], [0.053200000000000004, 0.19039999999999996, 0.22200000000000003], [0.054, 0.0464, 0.054400000000000004], [0.0252, 0.027200000000000002, 0.024], [0.054, 0.0696, 0.1632], [0.0252, 0.0408, 0.072]], [[0.26599999999999996, 0.2352, 0.2368], [0.3268, 0.3696, 0.518], [0.126, 0.0336, 0.0256], [0.1548, 0.05280000000000001, 0.055999999999999994], [0.126, 0.05039999999999999, 0.0768], [0.1548, 0.0792, 0.16799999999999998]], [[0.162, 0.19719999999999996, 0.12240000000000001], [0.07560000000000001, 0.11559999999999998, 0.054000000000000006], [0.198, 0.23199999999999998, 0.1632], [0.09240000000000001, 0.136, 0.072], [0.126, 0.3132, 0.2992], [0.058800000000000005, 0.1836, 0.132]], [[0.378, 0.1428, 0.0576], [0.46440000000000003, 0.22439999999999996, 0.126], [0.46199999999999997, 0.168, 0.0768], [0.5676, 0.264, 0.16799999999999998], [0.294, 0.2268, 0.1408], [0.36119999999999997, 0.35640000000000005, 0.308]], [[0.024, 0.05799999999999999, 0.05440000000000001], [0.011200000000000002, 0.033999999999999996, 0.024000000000000004], [0.048, 0.3016, 0.4624000000000001], [0.022400000000000003, 0.1768, 0.20400000000000001], [0.12, 0.19720000000000001, 0.21760000000000002], [0.05600000000000001, 0.11560000000000001, 0.09599999999999999]], [[0.055999999999999994, 0.041999999999999996, 0.0256], [0.0688, 0.06599999999999999, 0.05600000000000001], [0.11199999999999999, 0.2184, 0.21760000000000002], [0.1376, 0.3432, 0.476], [0.27999999999999997, 0.1428, 0.1024], [0.34400000000000003, 0.2244, 0.22399999999999995]]], 'C': [-2.7, -1.8000000000000003, -0.2, 0.7, 1.7999999999999998, 2.6999999999999997], 'D': [0.4588, 0.1612, 0.17759999999999998, 0.0624, 0.10360000000000001, 0.0364], 'E': [0.46, 0.24, 0.3]}, 'structured_pomdp': {'matrices': {'A_commercial': [[[0.78, 0.58], [0.36, 0.16], [0.28, 0.08]], [[0.18, 0.34], [0.56, 0.74], [0.26, 0.16]], [[0.04, 0.08], [0.08, 0.1], [0.46, 0.76]]], 'A_culture': [[[0.88, 0.5], [0.64, 0.22], [0.58, 0.12]], [[0.12, 0.5], [0.36, 0.78], [0.42, 0.88]]], 'B_maturity': [[[0.38, 0.18, 0.18], [0.54, 0.66, 0.42], [0.08, 0.16, 0.4]], [[0.56, 0.08, 0.12], [0.34, 0.4, 0.54], [0.1, 0.52, 0.34]], [[0.74, 0.08, 0.24], [0.18, 0.24, 0.44], [0.08, 0.68, 0.32]]], 'B_culture_health': [[[0.3, 0.14], [0.7, 0.86]], [[0.58, 0.34], [0.42, 0.66]], [[0.68, 0.3], [0.32, 0.7]]], 'C_commercial': [-2.2, 0.3, 2.3], 'C_culture': [-0.5, 0.4], 'D_maturity': [0.62, 0.24, 0.14], 'D_culture_health': [0.74, 0.26], 'E': [0.46, 0.24, 0.3]}, 'matrix_provenance': {'A_commercial': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_culture': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_maturity': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': True, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_culture_health': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_commercial': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_culture': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_maturity': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_culture_health': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_commercial', 'A_culture'], 'shape': [6, 6], 'derived': True}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_culture_health', 'B_maturity'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_commercial', 'C_culture'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_culture_health', 'D_maturity'], 'shape': [6], 'derived': True}}, 'state_factors': [{'name': 's_maturity', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 's_culture_health', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'observation_modalities': [{'name': 'o_commercial', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}, {'name': 'o_culture', 'size': 2, 'dimensions': [2, 1], 'type': 'float', 'comment': None, 'index': 1, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': None, 'index': 0, 'role': 'factor'}], 'adapter_notes': []}, 'matrix_provenance': {'A_commercial': {'source': 'InitialParameterization', 'shape': [3, 3, 2], 'derived': False}, 'A_culture': {'source': 'InitialParameterization', 'shape': [2, 3, 2], 'derived': False}, 'B_maturity': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 3, 3], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [3, 3, 3], 'orientation_transformed': True, 'normalized': True, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'B_culture_health': {'source': 'InitialParameterization', 'shape': [3, 2, 2], 'derived': False, 'source_order': 'action_next_state_previous_state', 'source_shape': [3, 2, 2], 'declared_order_explicit': True, 'canonicalization': {'source_order': 'action_next_state_previous_state', 'canonical_order': 'next_state_previous_state_action', 'shape': [2, 2, 3], 'orientation_transformed': True, 'normalized': False, 'orientation_resolution': 'declared_model_parameter', 'declared_order_explicit': True}}, 'C_commercial': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'C_culture': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'D_maturity': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D_culture_health': {'source': 'InitialParameterization', 'shape': [2], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'A': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['A_commercial', 'A_culture'], 'shape': [6, 6], 'derived': True}, 'B': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['B_culture_health', 'B_maturity'], 'shape': [6, 6, 3], 'derived': True, 'factor_action_counts': [3, 3], 'kronecker_factorized': False, 'source_order': 'next_state_previous_state_action', 'canonical_order': 'next_state_previous_state_action', 'orientation_transformed': False, 'normalized': True}, 'C': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['C_commercial', 'C_culture'], 'shape': [6], 'derived': True}, 'D': {'source': 'factored_joint_composition', 'normalization_scope': 'derived_product_of_validated_source_conditionals', 'source_keys': ['D_culture_health', 'D_maturity'], 'shape': [6], 'derived': True}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's_maturity', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 's_culture_health', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'o_commercial', 'dimensions': [3, 1], 'type': 'float', 'comment': None}, {'name': 'o_culture', 'dimensions': [2, 1], 'type': 'float', 'comment': None}, {'name': 'u', 'dimensions': [3, 1], 'type': 'float', 'comment': None}], 'connections': [{'source': 'D_maturity', 'relation': '>', 'target': 's_maturity'}, {'source': '(s_maturity,u)', 'relation': '>', 'target': 'B_maturity'}, {'source': 'B_maturity', 'relation': '>', 'target': 's_maturity'}, {'source': 'D_culture_health', 'relation': '>', 'target': 's_culture_health'}, {'source': '(s_culture_health,u)', 'relation': '>', 'target': 'B_culture_health'}, {'source': 'B_culture_health', 'relation': '>', 'target': 's_culture_health'}, {'source': '(s_maturity,s_culture_health)', 'relation': '>', 'target': 'A_commercial'}, {'source': 'A_commercial', 'relation': '>', 'target': 'o_commercial'}, {'source': 'C_commercial', 'relation': '>', 'target': 'o_commercial'}, {'source': '(s_maturity,s_culture_health)', 'relation': '>', 'target': 'A_culture'}, {'source': 'A_culture', 'relation': '>', 'target': 'o_culture'}, {'source': 'C_culture', 'relation': '>', 'target': 'o_culture'}], 'ontology_mapping': {'s_maturity': 'HiddenStateFactor0', 's_culture_health': 'HiddenStateFactor1', 'o_commercial': 'ObservationModality0', 'o_culture': 'ObservationModality1', 'u': 'Action', 'A_commercial': 'LikelihoodMatrixModality0', 'A_culture': 'LikelihoodMatrixModality1', 'B_maturity': 'TransitionMatrixFactor0', 'B_culture_health': 'TransitionMatrixFactor1', 'C_commercial': 'PreferenceModality0', 'C_culture': 'PreferenceModality1', 'D_maturity': 'PriorFactor0', 'D_culture_health': 'PriorFactor1', 'E': 'Habit'}, 'time': 'Dynamic\nDiscreteTime=t\nModelTimeHorizon=12', 'equations': "# Factored categorical POMDP with joint hidden state s = (s_maturity, s_culture_health) and joint observation o = (o_commercial, o_culture).\n# Generative factorization: P(o | s) = A_commercial[o_commercial | s_maturity,s_culture_health] * A_culture[o_culture | s_maturity,s_culture_health].\n# Action-conditioned transitions: P(s' | s, u) = B_maturity[s_maturity' | s_maturity, u] * B_culture_health[s_culture_health' | s_culture_health, u].\n# Observation log-preference (additive across modalities): C(o) = C_commercial[o_commercial] + C_culture[o_culture], with C_commercial = {(-2.200, 0.300, 2.300)}; C_culture = {(-0.500, 0.400)}.\n# Joint belief prediction and update: q(s') = sum_s [prod_f B_f[s_f'|s_f,u]] q(s); after observing o_t, q(s_t) is proportional to [prod_m A_m[o_m | s_t]] q(s_t | u_{t-1}).\n# Expected utility (pragmatic value): EU(u) = E_{q(o|u)}[sum_m C_m[o_m]] = sum_m sum_{o_m} q(o_m | u) C_m[o_m].\n# Expected state information gain (epistemic value): IG(u) = I(S'; O) = sum_{s',o} q(s') A(o | s') log( A(o | s') / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention): neg-EFE(u) = EU(u) + IG(u), pragmatic EU plus epistemic IG.\n# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.460, 0.240, 0.300)} and gamma = 16.\n# Mechanism: u[0] stabilization improves s_culture_health and matures fragile demos but cannot create traction alone; u[1] validation converts viable assays to commercial traction while relying on existing culture stability; u[2] scaling converts viable assays best but backfires on fragile/oxidation-prone states and erodes commercial architecture without maintenance.\n# Exact t=0/t=1 worked values and seed traces are generated in evidence/worked_examples/M15.json and the manuscript table.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Bio-Computing Validation Gate'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Bio-Computing Validation Gate')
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
