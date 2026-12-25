#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Sovereign Enterprise Reward Model\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Sovereign Enterprise Reward Model\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.87, 0.22, 0.04], [0.1, 0.63, 0.13], [0.03, 0.15, 0.83]]
    B_data = [[[0.24, 0.56, 0.66], [0.18, 0.12, 0.16], [0.26, 0.22, 0.18]], [[0.66, 0.36, 0.28], [0.52, 0.38, 0.42], [0.38, 0.42, 0.36]], [[0.1, 0.08, 0.06], [0.3, 0.5, 0.42], [0.36, 0.36, 0.46]]]
    C_data = [-2.4, -0.3, 2.5]
    D_data = [0.64, 0.22, 0.14]
    E_data = [0.36, 0.36, 0.28]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Sovereign Enterprise Reward Model', 'model_name': 'Sovereign Enterprise Reward Model', 'description': 'A compact categorical Active Inference model of the enterprise-ownership thesis in "In 2027, enterprises will take back ownership of their intelligence", in which the decision maker is an enterprise AI lead working with a vertical AI partner to turn proprietary data and employee judgment into sovereign specialized intelligence. Hidden state s[0] is generic and moat-exposed, s[1] is proprietary data and rubrics AI-ready with a reward model in calibration, and s[2] is sovereign specialized intelligence; observations o[0] are a data and rubric gap, o[1] are specialization gains emerging, and o[2] is defensible performance. Actions u[0] make proprietary data and rubrics AI-ready, u[1] train the proprietary reward model, and u[2] deploy and refine the model in production. The preference vector C = (-2.4, -0.3, 2.5) orders o[2] > o[1] > o[0], and the prior D = (0.64, 0.22, 0.14) starts heavily on generic s[0] with residual uncertainty. Because the enterprise cannot directly observe whether its model is genuinely defensible on its own book of business—only noisy evaluation and rubric signals arrive—it must infer whether it is generic, calibrating, or sovereign. In these illustrative transitions data preparation is pragmatically favored from s[0], training from s[1], and production refinement from s[2], while drift out of s[2] represents stale data and rubric review that keep the flywheel moving; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0]=generic/moat-exposed, s[1]=data-ready reward model calibrating, s[2]=sovereign specialized intelligence', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0]=generic/moat-exposed, s'[1]=data-ready reward model calibrating, s'[2]=sovereign specialized intelligence", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=data and rubric gap, o[1]=specialization gains emerging, o[2]=defensible performance', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=make data and rubrics AI-ready, u[1]=train proprietary reward model, u[2]=deploy and refine in production', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.87, 0.22, 0.04], [0.1, 0.63, 0.13], [0.03, 0.15, 0.83]], 'B': [[[0.24, 0.56, 0.66], [0.18, 0.12, 0.16], [0.26, 0.22, 0.18]], [[0.66, 0.36, 0.28], [0.52, 0.38, 0.42], [0.38, 0.42, 0.36]], [[0.1, 0.08, 0.06], [0.3, 0.5, 0.42], [0.36, 0.36, 0.46]]], 'C': [-2.4, -0.3, 2.5], 'D': [0.64, 0.22, 0.14], 'E': [0.36, 0.36, 0.28]}, 'structured_pomdp': {'matrices': {'A': [[0.87, 0.22, 0.04], [0.1, 0.63, 0.13], [0.03, 0.15, 0.83]], 'B': [[[0.24, 0.18, 0.26], [0.66, 0.52, 0.38], [0.1, 0.3, 0.36]], [[0.56, 0.12, 0.22], [0.36, 0.38, 0.42], [0.08, 0.5, 0.36]], [[0.66, 0.16, 0.18], [0.28, 0.42, 0.36], [0.06, 0.42, 0.46]]], 'C': [-2.4, -0.3, 2.5], 'D': [0.64, 0.22, 0.14], 'E': [0.36, 0.36, 0.28]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0]=generic/moat-exposed, s[1]=data-ready reward model calibrating, s[2]=sovereign specialized intelligence', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0]=generic/moat-exposed, s'[1]=data-ready reward model calibrating, s'[2]=sovereign specialized intelligence", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=data and rubric gap, o[1]=specialization gains emerging, o[2]=defensible performance', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=make data and rubrics AI-ready, u[1]=train proprietary reward model, u[2]=deploy and refine in production', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0]=generic/moat-exposed, s[1]=data-ready reward model calibrating, s[2]=sovereign specialized intelligence'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0]=generic/moat-exposed, s'[1]=data-ready reward model calibrating, s'[2]=sovereign specialized intelligence"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=data and rubric gap, o[1]=specialization gains emerging, o[2]=defensible performance'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=make data and rubrics AI-ready, u[1]=train proprietary reward model, u[2]=deploy and refine in production'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s) with o[0]=data and rubric gap, o[1]=specialization gains emerging,\n# o[2]=defensible performance, and s[0]=generic/moat-exposed, s[1]=data and rubrics AI-ready\n# with reward model calibrating, s[2]=sovereign specialized intelligence;\n# B[u, s_next, s_prev] = P(s_next | s_prev, u) for u[0]=make data and rubrics AI-ready,\n# u[1]=train proprietary reward model, u[2]=deploy and refine in production.\n# Prediction: q(s') = B[u] q(s), i.e. q(s') = sum_s B[u, s', s] q(s), and q(o | u) = A q(s') = sum_{s'} A[o, s'] q(s').\n# Bayesian belief update after observation o_t (likelihood row A[o_t, :]):\n#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),\n#   equivalently q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).\n# Expected utility (pragmatic value):\n#   EU(u) = sum_o q(o | u) C[o] = -2.4 q(o0 | u) - 0.3 q(o1 | u) + 2.5 q(o2 | u),\n#   which rewards moves whose predicted observations approach o[2]=defensible performance.\n# Expected state information gain (epistemic value):\n#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention):\n#   neg-EFE(u) = EU(u) + IG(u), where EU(u) is pragmatic and IG(u) is epistemic.\n# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with gamma = 16.\n# Worked t=0 prediction at D=(0.64, 0.22, 0.14) with E=(0.36, 0.36, 0.28):\n#   u0: EU=-0.321, IG=0.336, neg-EFE=+0.015, q(pi=u0)=0.924\n#   u1: EU=-0.566, IG=0.420, neg-EFE=-0.146, q(pi=u1)=0.071\n#   u2: EU=-0.718, IG=0.418, neg-EFE=-0.300, q(pi=u2)=0.005\n# Model-specific reading: at pure s[0] data preparation u[0] has the best EU (-0.52 vs -1.11 and -1.33);\n# at s[1] training u[1] has the best EU (+0.59 vs +0.34 for u[2]); at s[2] production refinement u[2]\n# has the best EU (+0.40). Over the 21x21 belief simplex all three actions are optimal on some\n# region (74/90/67 grid beliefs), and deployment/refinement u[2] is IG-maximal on most grid beliefs\n# (174/231; mean IG 0.373/0.418/0.424 for u0/u1/u2), while data preparation u[0] has the lowest mean\n# IG. The policy is driven by pragmatic EU; the higher information gain of deployment is not the\n# reason early data preparation is chosen.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Sovereign Enterprise Reward Model'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Sovereign Enterprise Reward Model')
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
