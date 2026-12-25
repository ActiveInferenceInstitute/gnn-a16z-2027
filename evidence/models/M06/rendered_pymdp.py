#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Self-Improving Harness\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Self-Improving Harness\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.78, 0.11, 0.11], [0.11, 0.78, 0.11], [0.11, 0.11, 0.78]]
    B_data = [[[0.88, 0.32, 0.86], [0.16, 0.27, 0.05], [0.03, 0.2, 0.1]], [[0.1, 0.65, 0.12], [0.46, 0.2, 0.41], [0.21, 0.46, 0.35]], [[0.02, 0.03, 0.02], [0.38, 0.53, 0.54], [0.76, 0.34, 0.55]]]
    C_data = [-1.3, 0.1, 1.15]
    D_data = [0.75, 0.18, 0.07]
    E_data = [0.41, 0.29, 0.3]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Self-Improving Harness', 'model_name': 'Self-Improving Harness', 'description': "An AI application team or harness controller chooses how to handle each workflow execution and its feedback: run the workflow with the current harness (u0), capture failures and successes as regression tests, evals, and reusable methods (u1), or eval-gate and adopt a proposed change (u2). The hidden state s is harness maturity: s0 a fixed-logic application, s1 an eval-gated learning harness, s2 a compounding system of intelligence. Observations o are noisy readouts of improvement - o0 repeated failure and stagnation, o1 eval-gated improvement, o2 compounding improvement - so the controller must infer whether the harness is actually learning or merely executing before spending effort on capture or adoption. C prefers o2 to o1 to o0, so pragmatic value rewards compounding improvement, while expected state information gain rewards feedback capture while maturity is ambiguous because capture is what makes stagnation and learning distinguishable. B encodes the essay's loop: executing fixed logic keeps a fixed-logic application stuck, capturing failures and successes is what moves it into eval-gated learning, eval-gated adoption converts that learning into compounding improvement, and at s2 plain execution is the productive action that harvests the compounding harness. Adopting changes without fresh evals is penalized because it can destabilize a compounding system and send it back to eval-gated learning. This is an illustrative 3x3x3 categorical POMDP formalizing the improvement-loop decision structure of the essay, not an empirical application-performance model.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 20, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=fixed logic, s[1]=eval-gated harness, s[2]=compounding system', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three maturity stages', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=stagnation, o[1]=eval-gated improvement, o[2]=compounding improvement', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=execute current harness, u[1]=capture feedback, u[2]=eval-gate and adopt', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.78, 0.11, 0.11], [0.11, 0.78, 0.11], [0.11, 0.11, 0.78]], 'B': [[[0.88, 0.32, 0.86], [0.16, 0.27, 0.05], [0.03, 0.2, 0.1]], [[0.1, 0.65, 0.12], [0.46, 0.2, 0.41], [0.21, 0.46, 0.35]], [[0.02, 0.03, 0.02], [0.38, 0.53, 0.54], [0.76, 0.34, 0.55]]], 'C': [-1.3, 0.1, 1.15], 'D': [0.75, 0.18, 0.07], 'E': [0.41, 0.29, 0.3]}, 'structured_pomdp': {'matrices': {'A': [[0.78, 0.11, 0.11], [0.11, 0.78, 0.11], [0.11, 0.11, 0.78]], 'B': [[[0.88, 0.16, 0.03], [0.1, 0.46, 0.21], [0.02, 0.38, 0.76]], [[0.32, 0.27, 0.2], [0.65, 0.2, 0.46], [0.03, 0.53, 0.34]], [[0.86, 0.05, 0.1], [0.12, 0.41, 0.35], [0.02, 0.54, 0.55]]], 'C': [-1.3, 0.1, 1.15], 'D': [0.75, 0.18, 0.07], 'E': [0.41, 0.29, 0.3]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=fixed logic, s[1]=eval-gated harness, s[2]=compounding system', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three maturity stages', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=stagnation, o[1]=eval-gated improvement, o[2]=compounding improvement', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=execute current harness, u[1]=capture feedback, u[2]=eval-gate and adopt', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=fixed logic, s[1]=eval-gated harness, s[2]=compounding system'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three maturity stages'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=stagnation, o[1]=eval-gated improvement, o[2]=compounding improvement'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=execute current harness, u[1]=capture feedback, u[2]=eval-gate and adopt'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=20', 'equations': "# Generative model over the self-improving harness:\n#   s_t in {s0 fixed logic, s1 eval-gated harness, s2 compounding system}\n#   o_t in {o0 stagnation, o1 eval-gated improvement, o2 compounding improvement}\n#   u_t in {u0 execute, u1 capture feedback, u2 eval-gate and adopt}\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o | s) and B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').\n#\n# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:\n#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).\n#    A repeated failure after an adopted change moves belief back from s2 toward s1 and\n#    re-opens capture and eval-gating before the next adoption.\n#\n# 3. Pragmatic term, expected utility of compounding improvement:\n#    EU(u) = sum_o q(o | u) C[o] = -1.30 q(o0|u) + 0.10 q(o1|u) + 1.15 q(o2|u).\n#\n# 4. Epistemic term, expected state information gain about harness maturity:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).\n#    Capturing outcomes is informative in a fixed-logic application because its result\n#    separates stagnation from genuine learning, which is what eval-gated adoption needs.\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):\n#    neg-EFE(u) = EU(u) + IG(u), and with gamma = 16\n#    q(pi = u) ∝ E[u] exp( gamma * neg-EFE(u) ),  u_t ~ q(pi).\n#\n# Reading: capture failures and successes while the application is fixed-logic or its\n# maturity is ambiguous, eval-gate and adopt once a live eval harness exists, and simply\n# execute at s2 to harvest a compounding system; adoption keeps a residual share at s2\n# because its expected free energy stays within a small margin of execution.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 20)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Self-Improving Harness'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Self-Improving Harness')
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
