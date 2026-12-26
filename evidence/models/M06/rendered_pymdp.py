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
    A_data = [[0.66, 0.14, 0.1], [0.28, 0.44, 0.22], [0.06, 0.42, 0.68]]
    B_data = [[[0.8, 0.3400000000000001, 0.76], [0.14, 0.08, 0.06], [0.08, 0.08, 0.14]], [[0.14, 0.5800000000000001, 0.18], [0.58, 0.54, 0.32], [0.3, 0.4, 0.44]], [[0.06, 0.08000000000000002, 0.06], [0.28, 0.38, 0.62], [0.62, 0.52, 0.42]]]
    C_data = [-1.6, 0.05, 1.45]
    D_data = [0.44, 0.36, 0.2]
    E_data = [0.4, 0.32, 0.28]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Self-Improving Harness', 'model_name': 'Self-Improving Harness', 'description': "An AI application team or harness controller chooses how to handle each workflow execution and its feedback: execute the workflow with the current harness (u0), capture failures and successes as regression tests, evals, and reusable methods (u1), or eval-gate and adopt a proposed change (u2). Hidden states are s0 a fixed-logic application where mistakes repeat, s1 an eval-gated learning harness, and s2 a compounding system of intelligence. Observations are noisy workflow outcomes: o0 repeated failure and stagnation, o1 eval-gated improvement, and o2 compounding improvement, where manual patches at s0 mimic o1 and eval-gated gains at s1 can look like compounding o2. Preferences C = (-1.60, 0.05, 1.45) rank o2 above o1 above o0; prior D = (0.44, 0.36, 0.20) is deliberately mixed because manual patching and informal learning coexist with fixed logic, and habit E = (0.40, 0.32, 0.28) slightly favors simply executing the current harness. Transitions encode the essay's loop: plain execution locks in stagnation at s0 but harvests compounding reliability at s2, capturing outcomes builds evals and reusable methods but alone is less sticky at s2, and eval-gated adoption converts an eval harness strongly into compounding improvement while carrying regression risk when adopted with stale evals at s2. This is an illustrative 3x3x3 categorical POMDP, not an empirical application-performance model.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 20, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=fixed-logic application, s[1]=eval-gated learning harness, s[2]=compounding system', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three maturity states', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=repeated failure and stagnation, o[1]=eval-gated improvement, o[2]=compounding improvement', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=execute current harness, u[1]=capture failures and successes, u[2]=eval-gate and adopt a change', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.66, 0.14, 0.1], [0.28, 0.44, 0.22], [0.06, 0.42, 0.68]], 'B': [[[0.8, 0.3400000000000001, 0.76], [0.14, 0.08, 0.06], [0.08, 0.08, 0.14]], [[0.14, 0.5800000000000001, 0.18], [0.58, 0.54, 0.32], [0.3, 0.4, 0.44]], [[0.06, 0.08000000000000002, 0.06], [0.28, 0.38, 0.62], [0.62, 0.52, 0.42]]], 'C': [-1.6, 0.05, 1.45], 'D': [0.44, 0.36, 0.2], 'E': [0.4, 0.32, 0.28]}, 'structured_pomdp': {'matrices': {'A': [[0.66, 0.14, 0.1], [0.28, 0.44, 0.22], [0.06, 0.42, 0.68]], 'B': [[[0.8, 0.14, 0.08], [0.14, 0.58, 0.3], [0.06, 0.28, 0.62]], [[0.34, 0.08, 0.08], [0.58, 0.54, 0.4], [0.08, 0.38, 0.52]], [[0.76, 0.06, 0.14], [0.18, 0.32, 0.44], [0.06, 0.62, 0.42]]], 'C': [-1.6, 0.05, 1.45], 'D': [0.44, 0.36, 0.2], 'E': [0.4, 0.32, 0.28]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=fixed-logic application, s[1]=eval-gated learning harness, s[2]=compounding system', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three maturity states', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=repeated failure and stagnation, o[1]=eval-gated improvement, o[2]=compounding improvement', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=execute current harness, u[1]=capture failures and successes, u[2]=eval-gate and adopt a change', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=fixed-logic application, s[1]=eval-gated learning harness, s[2]=compounding system'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three maturity states'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=repeated failure and stagnation, o[1]=eval-gated improvement, o[2]=compounding improvement'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=execute current harness, u[1]=capture failures and successes, u[2]=eval-gate and adopt a change'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=20', 'equations': "# Generative model over the self-improving harness:\n#   s_t in {s0 fixed logic, s1 eval-gated harness, s2 compounding system}\n#   o_t in {o0 stagnation, o1 eval-gated improvement, o2 compounding improvement}\n#   u_t in {u0 execute current harness, u1 capture failures/successes, u2 eval-gate and adopt}\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o | s) (rows o, columns s) and\n# B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction under action u:\n#    q(s' | u) = B[u] q(s),  q(o | u) = A q(s' | u) = sum_{s'} A[o, s'] q(s' | u).\n#    Capturing outcomes u1 builds evals and methods out of fixed logic but does not\n#    itself adopt changes; eval-gated adoption u2 converts an eval harness strongly\n#    into compounding improvement (s2 0.62) but risks regression at s2 with stale\n#    evals; execution u0 harvests s2 but locks in s0.\n#\n# 2. Bayesian belief update after observing o_t (having taken u_{t-1}):\n#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )\n#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).\n#    Manual patches can produce o1 at s0 and selective eval-gated gains can\n#    produce o2 at s1, so compounding maturity must be inferred over time.\n#\n# 3. Pragmatic term, expected utility of compounding improvement with C substituted:\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -1.60 q(o0 | u) + 0.05 q(o1 | u) + 1.45 q(o2 | u).\n#    Repeated stagnation is costly; durable compounding improvement is most valued.\n#\n# 4. Epistemic term, expected state information gain about harness maturity:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ),\n#    with 0 log 0 = 0. Transitions that spread probability across fixed,\n#    eval-gated, and compounding states yield information about true maturity.\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):\n#    neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.\n#    With precision gamma = 16, habit E = (0.40, 0.32, 0.28), and u_t sampled\n#    from the policy posterior:\n#    q(pi = u) ∝ E[u] exp( 16 * neg-EFE(u) ).\n#\n# The structure is designed so a fixed-logic belief favors capturing feedback u1,\n# an eval-gated belief favors eval-gated adoption u2, and a compounding belief\n# favors executing the harness u0; adoption carries regression risk at s2.\n# Exact t=0/t=1 worked values are generated from these committed parameters in\n# evidence/worked_examples/M06.json and the manuscript table, not hand-copied here.", 'source_file': 'model.gnn.md'}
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
