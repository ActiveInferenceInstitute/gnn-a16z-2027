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
    A_data = [[0.74, 0.17, 0.05], [0.21, 0.68, 0.17], [0.05, 0.15, 0.78]]
    B_data = [[[0.78, 0.12, 0.3], [0.25, 0.1, 0.05], [0.05, 0.15, 0.05]], [[0.18, 0.68, 0.55], [0.6, 0.55, 0.15], [0.2, 0.45, 0.25]], [[0.04, 0.2, 0.15], [0.15, 0.35, 0.8], [0.75, 0.4, 0.7]]]
    C_data = [-2.5, 0.0, 2.5]
    D_data = [0.55, 0.3, 0.15]
    E_data = [0.4, 0.35, 0.25]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Model-Formulation Search Loop', 'model_name': 'Model-Formulation Search Loop', 'description': 'A compact categorical Active Inference model of the AI-assisted mathematical modeling thesis in "AI-assisted mathematical modeling". The decision maker is an applied mathematician or modeling lead choosing among hand-formulating a model from experience (u0), using AI tools to generate alternative formalizations (u1), or stress-testing a candidate against the real-world problem (u2). Hidden state s[0..2] tracks the quality of the current formulation: ill-posed or bloated (s0), a promising candidate (s1), or a balanced model that is both tractable and sharp (s2), and noisy observations o[0..2] read out an intractable or uninformative formulation (o0), partial promise (o1), or a tractable and sharp formulation (o2). The log-preference vector C ranks tractable sharp models above partial promise above intractable bloated ones, and the prior D starts mostly on the ill-posed state because formulation begins with trial and error. The formulation\'s true quality is not directly observed, so the agent must infer it from tractability and sharpness feedback and decide whether the next iterate should explore or commit. The intended adaptive policy is to generate alternatives when the formulation looks ill-posed, stress-test once a promising candidate emerges, and consolidate with human experience when a balanced model is already in hand. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of AI\'s effect on mathematical modeling productivity.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 10, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=ill-posed or bloated formulation, s[1]=promising candidate formulation, s[2]=balanced model', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=ill-posed, s'[1]=promising candidate, s'[2]=balanced", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=intractable or uninformative, o[1]=partial promise, o[2]=tractable and sharp', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=hand-formulate from experience, u[1]=AI-generate alternatives, u[2]=stress-test against the problem', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.74, 0.17, 0.05], [0.21, 0.68, 0.17], [0.05, 0.15, 0.78]], 'B': [[[0.78, 0.12, 0.3], [0.25, 0.1, 0.05], [0.05, 0.15, 0.05]], [[0.18, 0.68, 0.55], [0.6, 0.55, 0.15], [0.2, 0.45, 0.25]], [[0.04, 0.2, 0.15], [0.15, 0.35, 0.8], [0.75, 0.4, 0.7]]], 'C': [-2.5, 0.0, 2.5], 'D': [0.55, 0.3, 0.15], 'E': [0.4, 0.35, 0.25]}, 'structured_pomdp': {'matrices': {'A': [[0.74, 0.17, 0.05], [0.21, 0.68, 0.17], [0.05, 0.15, 0.78]], 'B': [[[0.78, 0.25, 0.05], [0.18, 0.6, 0.2], [0.04, 0.15, 0.75]], [[0.12, 0.1, 0.15], [0.68, 0.55, 0.45], [0.2, 0.35, 0.4]], [[0.3, 0.05, 0.05], [0.55, 0.15, 0.25], [0.15, 0.8, 0.7]]], 'C': [-2.5, 0.0, 2.5], 'D': [0.55, 0.3, 0.15], 'E': [0.4, 0.35, 0.25]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=ill-posed or bloated formulation, s[1]=promising candidate formulation, s[2]=balanced model', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=ill-posed, s'[1]=promising candidate, s'[2]=balanced", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=intractable or uninformative, o[1]=partial promise, o[2]=tractable and sharp', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=hand-formulate from experience, u[1]=AI-generate alternatives, u[2]=stress-test against the problem', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=ill-posed or bloated formulation, s[1]=promising candidate formulation, s[2]=balanced model'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=ill-posed, s'[1]=promising candidate, s'[2]=balanced"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=intractable or uninformative, o[1]=partial promise, o[2]=tractable and sharp'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=hand-formulate from experience, u[1]=AI-generate alternatives, u[2]=stress-test against the problem'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=10', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).\n# Prediction under action u: q(s') = B[u] q(s), and predicted observation q(o | u) = A q(s').\n# Bayesian belief update after observing o_t:\n#   q(s_t) ∝ exp( log A[o_t, s_t] + log sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}) ),\n#   with q(s_0) initialized from D.\n# Pragmatic value (expected utility): EU(u) = sum_o q(o | u) C[o].\n# Epistemic value (expected state information gain): IG(u) = I(S'; O)\n#   = sum_{s', o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 convention):\n#   neg-EFE(u) = EU(u) + IG(u).\n# Policy posterior: q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) with gamma = 16.0; action u_t ~ q(pi).\n# The pragmatic term drives toward tractable, sharp formulations (o2); the epistemic\n# term rewards iterations that make the next tractability/sharpness feedback diagnostic.", 'source_file': 'model.gnn.md'}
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
