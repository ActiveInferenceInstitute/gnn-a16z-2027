#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Spec-Led Verification Workflow\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Spec-Led Verification Workflow\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.76, 0.14, 0.06], [0.17, 0.62, 0.24], [0.07, 0.24, 0.7]]
    B_data = [[[0.5800000000000001, 0.14, 0.62], [0.16, 0.24, 0.36], [0.32, 0.3, 0.28]], [[0.32000000000000006, 0.74, 0.18], [0.62, 0.56, 0.26], [0.42, 0.48, 0.32]], [[0.10000000000000002, 0.12, 0.2], [0.22, 0.2, 0.38], [0.26, 0.22, 0.4]]]
    C_data = [-2.6, 0.3, 2.2]
    D_data = [0.64, 0.22, 0.14]
    E_data = [0.34, 0.36, 0.3]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Spec-Led Verification Workflow', 'model_name': 'Spec-Led Verification Workflow', 'description': 'This workflow model formalizes the verification thesis in "AI-native programming changes how we design and verify software (but leave more room for human programmers)". A software team lead chooses how a component is specified, implemented, and verified in an AI-native workflow whose posture is hidden: unverified AI-generated code (s[0]), a machine-checked implementation (s[1]), or a reviewed reusable specification serving as ground truth (s[2]). Observations are a bug or spec gap (o[0]), a proof check succeeding (o[1]), or a spec adopted and reviewed (o[2]), with C = (-2.6, 0.3, 2.2) ranking a reviewed spec above a passing proof above a bug or gap. The actions are reuse and prove open-source fragments (u[0]), generate an implementation and machine-checkable proof (u[1]), and author and gatekeep a reusable specification (u[2]); u[0] is the essay\'s reuse-and-prove-fragments lever, retained alongside fresh code-plus-proof generation and human spec review. The prior D = (0.64, 0.22, 0.14) starts mostly in unverified AI slop under code-volume pressure, and the lead must infer posture because bug reports, proof checks, and spec-adoption signals are noisy and can bleed across postures. The designed policy generates implementation-plus-proof when unverified code is believed, reuses and proves fragments to retain a checked implementation, and authors or gatekeeps a reusable spec when that ground truth is credible; all three actions are genuine levers and appear in the seed-0 rollout. The model is hand-authored and illustrative, not a forecast.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 10, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0..2]", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index o[0]=bug/spec gap, o[1]=proof check succeeds, o[2]=spec adopted and reviewed', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index u[0]=reuse/prove fragments, u[1]=generate implementation+proof, u[2]=author/gatekeep spec', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.76, 0.14, 0.06], [0.17, 0.62, 0.24], [0.07, 0.24, 0.7]], 'B': [[[0.5800000000000001, 0.14, 0.62], [0.16, 0.24, 0.36], [0.32, 0.3, 0.28]], [[0.32000000000000006, 0.74, 0.18], [0.62, 0.56, 0.26], [0.42, 0.48, 0.32]], [[0.10000000000000002, 0.12, 0.2], [0.22, 0.2, 0.38], [0.26, 0.22, 0.4]]], 'C': [-2.6, 0.3, 2.2], 'D': [0.64, 0.22, 0.14], 'E': [0.34, 0.36, 0.3]}, 'structured_pomdp': {'matrices': {'A': [[0.76, 0.14, 0.06], [0.17, 0.62, 0.24], [0.07, 0.24, 0.7]], 'B': [[[0.58, 0.16, 0.32], [0.32, 0.62, 0.42], [0.1, 0.22, 0.26]], [[0.14, 0.24, 0.3], [0.74, 0.56, 0.48], [0.12, 0.2, 0.22]], [[0.62, 0.36, 0.28], [0.18, 0.26, 0.32], [0.2, 0.38, 0.4]]], 'C': [-2.6, 0.3, 2.2], 'D': [0.64, 0.22, 0.14], 'E': [0.34, 0.36, 0.3]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0..2]", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index o[0]=bug/spec gap, o[1]=proof check succeeds, o[2]=spec adopted and reviewed', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index u[0]=reuse/prove fragments, u[1]=generate implementation+proof, u[2]=author/gatekeep spec', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0..2]"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index o[0]=bug/spec gap, o[1]=proof check succeeds, o[2]=spec adopted and reviewed'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index u[0]=reuse/prove fragments, u[1]=generate implementation+proof, u[2]=author/gatekeep spec'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=10', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o|s), B[u,s',s] = P(s'|s,u), and C[o] log-preference over\n# o[0]=bug or spec gap, o[1]=proof check succeeds, o[2]=spec adopted and\n# reviewed, for s[0]=unverified AI code, s[1]=machine-checked implementation,\n# s[2]=reviewed reusable specification.\n# Prediction: q(s') = B[u] q(s), i.e. q(s')_s' = sum_s B[u,s',s] q(s), and\n# q(o|u) = sum_s' A[o,s'] q(s'|u).\n# Likelihood of hidden state s_t after observing o_t is the row A[o_t, s_t].\n# Bayesian belief update after observing o_t:\n#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),\n#   equivalently q(s_t) proportional to A[o_t, :] elementwise_times (B[u_{t-1}] q(s_{t-1})).\n# Pragmatic value with C = (-2.6, 0.3, 2.2) substituted:\n#   EU(u) = -2.6 q(o0|u) + 0.3 q(o1|u) + 2.2 q(o2|u).\n# Epistemic value (expected state information gain):\n#   IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention):\n#   neg-EFE(u) = EU(u) + IG(u).\n# Policy posterior with gamma = 16 and E = (0.34, 0.36, 0.30):\n#   q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)), and u_t ~ q(pi).\n# Worked seed-0 t=0 step after observing o[0]=bug/spec gap and\n# q(s)=(0.925, 0.059, 0.016):\n#   u0 reuse+prove:  EU=-0.698, IG=0.263, neg-EFE=-0.435, q(pi)=~0.000\n#   u1 generate+proof: EU=0.175, IG=0.171, neg-EFE=0.346, q(pi)=1.000\n#   u2 author spec:  EU=-0.685, IG=0.292, neg-EFE=-0.393, q(pi)=~0.000\n# Across a 21x21 belief-simplex grid, u0 reuse+prove is neg-EFE-optimal on\n# 26/231 points, u1 generate+proof on 149/231, and u2 author/gatekeep spec on\n# 56/231; u2 is IG-maximal on all 231 grid beliefs (mean IG 0.316 vs 0.272 for\n# u0 and 0.231 for u1) because spec review is the decisive probe.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 10)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Spec-Led Verification Workflow'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Spec-Led Verification Workflow')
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
