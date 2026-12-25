#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Phase-Infinity Evidence Loop\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Phase-Infinity Evidence Loop\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.9, 0.1, 0.03], [0.07, 0.78, 0.12], [0.03, 0.12, 0.85]]
    B_data = [[[0.86, 0.26, 0.68], [0.52, 0.12, 0.05], [0.5800000000000001, 0.04, 0.28]], [[0.12, 0.66, 0.24], [0.4, 0.68, 0.16], [0.30000000000000004, 0.34, 0.5]], [[0.02, 0.08, 0.08], [0.08, 0.2, 0.79], [0.12000000000000001, 0.62, 0.22]]]
    C_data = [-1.65, 0.35, 1.75]
    D_data = [0.55, 0.29, 0.16]
    E_data = [0.44, 0.31, 0.25]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Phase-Infinity Evidence Loop', 'model_name': 'Phase-Infinity Evidence Loop', 'description': 'This is a compact categorical Active Inference model of the science-services convergence in "Phase ∞: The science + services convergence": the decision maker is a healthcare product or services company leader choosing whether to keep a siloed handoff, mine real-world data, or productize the Phase ∞ bridge between science and services. The hidden state s is the stage of the evidence loop: s[0] a siloed handoff with no visibility into real-world performance, s[1] real-world signal captured from continuous health data and direct-to-patient channels, and s[2] a perpetual evidence-generation machine with research participation built into everyday care. Observations o are noisy evidence readouts: o[0] blind handoff, o[1] real-world signal, and o[2] validated real-world evidence. Actions u are u[0] keep the siloed handoff, u[1] mine real-world data, and u[2] build the Phase ∞ bridge; C prefers validated evidence over real-world signal over blind handoffs, and D starts mostly at the siloed handoff described as today\'s default. B is state-contingent: mining moves s[0] to s[1] and keeps a running s[2] loop fed with fresh signal, building the bridge converts s[1] strongly to s[2] but yields little validated evidence from a siloed start and decays s[2] without fresh data, and keeping the siloed handoff erodes visibility and is a deliberately dominated status-quo foil. Because real-world performance is never directly observed, the leader must infer evidence quality from the stream and change the operating posture as the belief changes. The intended adaptive policy mines data while siloed, builds the bridge once signal is captured, then keeps mining fresh data to sustain validation; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=siloed handoff, s[1]=signal captured, s[2]=perpetual evidence', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0]=siloed handoff, s[1]=signal captured, s[2]=perpetual evidence', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=blind handoff, o[1]=real-world signal, o[2]=validated real-world evidence', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=keep siloed, u[1]=mine data, u[2]=build bridge', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0]=keep siloed, u[1]=mine data, u[2]=build bridge', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.9, 0.1, 0.03], [0.07, 0.78, 0.12], [0.03, 0.12, 0.85]], 'B': [[[0.86, 0.26, 0.68], [0.52, 0.12, 0.05], [0.5800000000000001, 0.04, 0.28]], [[0.12, 0.66, 0.24], [0.4, 0.68, 0.16], [0.30000000000000004, 0.34, 0.5]], [[0.02, 0.08, 0.08], [0.08, 0.2, 0.79], [0.12000000000000001, 0.62, 0.22]]], 'C': [-1.65, 0.35, 1.75], 'D': [0.55, 0.29, 0.16], 'E': [0.44, 0.31, 0.25]}, 'structured_pomdp': {'matrices': {'A': [[0.9, 0.1, 0.03], [0.07, 0.78, 0.12], [0.03, 0.12, 0.85]], 'B': [[[0.86, 0.52, 0.58], [0.12, 0.4, 0.3], [0.02, 0.08, 0.12]], [[0.26, 0.12, 0.04], [0.66, 0.68, 0.34], [0.08, 0.2, 0.62]], [[0.68, 0.05, 0.28], [0.24, 0.16, 0.5], [0.08, 0.79, 0.22]]], 'C': [-1.65, 0.35, 1.75], 'D': [0.55, 0.29, 0.16], 'E': [0.44, 0.31, 0.25]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=siloed handoff, s[1]=signal captured, s[2]=perpetual evidence', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0]=siloed handoff, s[1]=signal captured, s[2]=perpetual evidence', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=blind handoff, o[1]=real-world signal, o[2]=validated real-world evidence', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=keep siloed, u[1]=mine data, u[2]=build bridge', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0]=keep siloed, u[1]=mine data, u[2]=build bridge', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=siloed handoff, s[1]=signal captured, s[2]=perpetual evidence'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0]=siloed handoff, s[1]=signal captured, s[2]=perpetual evidence'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=blind handoff, o[1]=real-world signal, o[2]=validated real-world evidence'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=keep siloed, u[1]=mine data, u[2]=build bridge'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0]=keep siloed, u[1]=mine data, u[2]=build bridge'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model for the Phase ∞ evidence loop:\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s) maps s[0]=siloed handoff, s[1]=signal captured, s[2]=perpetual evidence to\n# o[0]=blind handoff, o[1]=real-world signal, o[2]=validated real-world evidence.\n# B[u, s', s] = P(s' | s, u) for u[0]=keep siloed, u[1]=mine real-world data, u[2]=build the bridge.\n# Prediction: q(s') = B[u] q(s), with q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i);\n# predictive observation q(o | u) = A q(s'), with likelihood A[o, s'] = P(o | s').\n# Bayesian belief update after observing o_t:\n# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),\n# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).\n# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]\n# = -1.65 q(o0 | u) + 0.35 q(o1 | u) + 1.75 q(o2 | u), with C = (-1.65, 0.35, 1.75).\n# Epistemic term (expected state information gain): IG(u) = I(S'; O)\n# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).\n# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).\n# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with E = (0.44, 0.31, 0.25) and gamma = 16.\n# Pragmatic work: mining u1 is the entry action at D (EU 0.234, policy mass 0.943) and sustains s2;\n# building the bridge u2 converts s1 to s2; keeping siloed u0 is a deliberately dominated foil with\n# EFE-optimal points 0/231 on the belief grid and is never selected.\n# Epistemic work: building the bridge u2 is IG-maximal over most of the simplex (210/231 grid points;\n# mean IG 0.531 vs 0.427 for u1 and 0.415 for u0). Mining u1 is never IG-maximal (0/231) and is chosen\n# for pragmatic pathway value, not for information gain; u0 is IG-maximal in 21 mid-loop points but\n# remains pragmatically dominated.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Phase-Infinity Evidence Loop'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Phase-Infinity Evidence Loop')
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
