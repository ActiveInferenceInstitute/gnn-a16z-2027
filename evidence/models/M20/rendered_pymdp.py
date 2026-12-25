#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Model-Formulation Search Loop\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Model-Formulation Search Loop\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.7400000000000001, 0.2, 0.1], [0.18000000000000002, 0.62, 0.16], [0.08000000000000002, 0.18, 0.74]]
    B_data = [[[0.72, 0.26, 0.56], [0.18, 0.2, 0.07], [0.14, 0.24, 0.18]], [[0.22, 0.4, 0.3], [0.46, 0.4, 0.21], [0.14, 0.4, 0.26]], [[0.06, 0.34, 0.14], [0.36, 0.4, 0.72], [0.72, 0.36, 0.56]]]
    C_data = [-2.5, 0.0, 2.5]
    D_data = [0.64, 0.23, 0.13]
    E_data = [0.38, 0.34, 0.28]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Model-Formulation Search Loop', 'model_name': 'Model-Formulation Search Loop', 'description': 'A compact categorical Active Inference model of the AI-assisted mathematical modeling thesis in "AI-assisted mathematical modeling". The decision maker is an applied mathematician or modeling lead choosing among hand-formulating a model from experience (u0), using AI tools to generate alternative formalizations (u1), or stress-testing a candidate against the real-world problem (u2). Hidden state s[0..2] tracks formulation quality: ill-posed or bloated (s0), a promising candidate (s1), or a balanced model that is both tractable and sharp (s2), while noisy observations o[0..2] read out an intractable or uninformative formulation (o0), partial promise (o1), or a tractable and sharp formulation (o2). The vector C=(-2.5, 0.0, 2.5) ranks tractable sharp models above partial promise above intractable bloated ones, and D=(0.64, 0.23, 0.13) starts mostly on the ill-posed state because formulation begins with trial and error. Because formulation quality is not directly observed, the agent must infer it from noisy tractability and sharpness feedback and weigh AI generation\'s broad, informative search against stress-testing\'s pragmatic conversion and hand-formulation\'s consolidation. AI generation is exercised on every seed 0-4 and on the seed-0 rollout (u0=5, u1=4, u2=1), switching as the belief moves from ill-posed toward promising and balanced models. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of AI\'s effect on mathematical modeling productivity.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 10, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=ill-posed or bloated formulation, s[1]=promising candidate formulation, s[2]=balanced model', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=ill-posed, s'[1]=promising candidate, s'[2]=balanced", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=intractable or uninformative, o[1]=partial promise, o[2]=tractable and sharp', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=hand-formulate from experience, u[1]=AI-generate alternatives, u[2]=stress-test against the problem', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.7400000000000001, 0.2, 0.1], [0.18000000000000002, 0.62, 0.16], [0.08000000000000002, 0.18, 0.74]], 'B': [[[0.72, 0.26, 0.56], [0.18, 0.2, 0.07], [0.14, 0.24, 0.18]], [[0.22, 0.4, 0.3], [0.46, 0.4, 0.21], [0.14, 0.4, 0.26]], [[0.06, 0.34, 0.14], [0.36, 0.4, 0.72], [0.72, 0.36, 0.56]]], 'C': [-2.5, 0.0, 2.5], 'D': [0.64, 0.23, 0.13], 'E': [0.38, 0.34, 0.28]}, 'structured_pomdp': {'matrices': {'A': [[0.74, 0.2, 0.1], [0.18, 0.62, 0.16], [0.08, 0.18, 0.74]], 'B': [[[0.72, 0.18, 0.14], [0.22, 0.46, 0.14], [0.06, 0.36, 0.72]], [[0.26, 0.2, 0.24], [0.4, 0.4, 0.4], [0.34, 0.4, 0.36]], [[0.56, 0.07, 0.18], [0.3, 0.21, 0.26], [0.14, 0.72, 0.56]]], 'C': [-2.5, 0.0, 2.5], 'D': [0.64, 0.23, 0.13], 'E': [0.38, 0.34, 0.28]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.74, 0.2, 0.1], [0.18, 0.62, 0.16], [0.08, 0.18, 0.74]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=ill-posed or bloated formulation, s[1]=promising candidate formulation, s[2]=balanced model', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=ill-posed, s'[1]=promising candidate, s'[2]=balanced", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=intractable or uninformative, o[1]=partial promise, o[2]=tractable and sharp', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=hand-formulate from experience, u[1]=AI-generate alternatives, u[2]=stress-test against the problem', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.74, 0.2, 0.1], [0.18, 0.62, 0.16], [0.08, 0.18, 0.74]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=ill-posed or bloated formulation, s[1]=promising candidate formulation, s[2]=balanced model'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=ill-posed, s'[1]=promising candidate, s'[2]=balanced"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=intractable or uninformative, o[1]=partial promise, o[2]=tractable and sharp'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=hand-formulate from experience, u[1]=AI-generate alternatives, u[2]=stress-test against the problem'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=10', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).\n# Prediction under action u: q(s') = B[u] q(s), and predicted observation\n# q(o | u) = sum_{s'} A[o, s'] q(s').\n# Bayesian belief update after observing o_t:\n#   q_t(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q_{t-1}(s_{t-1}),\n#   equivalently q_t(s_t) ∝ A[o_t, s_t] * q_pred(s_t); q_0 is initialized from D.\n# Pragmatic value (explicit C substitution):\n#   EU(u) = sum_o q(o | u) C[o] = -2.5 q(o0 | u) + 0.0 q(o1 | u) + 2.5 q(o2 | u).\n# Epistemic value (expected state information gain):\n#   IG(u) = I(S'; O) = sum_{s', o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 convention):\n#   neg-EFE(u) = EU(u) + IG(u).\n# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0 and\n#   E = (0.38, 0.34, 0.28); action u_t ~ q(pi).\n# Worked one-step check at the prior D = (0.64, 0.23, 0.13):\n#   u0: EU = -0.528, IG = 0.275, neg-EFE = -0.253, q(pi = u0) = 0.000\n#   u1: EU = +0.148, IG = 0.280, neg-EFE = +0.428, q(pi = u1) = 0.989\n#   u2: EU = -0.145, IG = 0.302, neg-EFE = +0.157, q(pi = u2) = 0.011\n# Pure-state policy: s0 -> u1 (p = 1.000); s1 -> u2 (p = 1.000); s2 -> u0 (p = 0.991).\n# Epistemic reading: u1 is IG-maximal at every pure state (0.282 at s0, 0.272 at s1,\n# 0.279 at s2); across the 21x21 simplex grid mean IG is nearly equal across actions\n# (0.278 u0, 0.278 u1, 0.275 u2) and u0 wins the largest number of grid points (101\n# versus 61 for u1 and 69 for u2). At the prior D, u2 has slightly higher IG\n# (0.302 vs 0.280) but much lower expected utility, so u1 is chosen on both terms near\n# s0 and on pragmatics elsewhere.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 10)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Model-Formulation Search Loop'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Model-Formulation Search Loop')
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
