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
    A_data = [[0.78, 0.16, 0.06], [0.17, 0.54, 0.18], [0.05, 0.3, 0.76]]
    B_data = [[[0.84, 0.34, 0.82], [0.14, 0.1, 0.08], [0.06, 0.08, 0.12]], [[0.12, 0.6, 0.14], [0.54, 0.56, 0.32], [0.22, 0.28, 0.36]], [[0.04, 0.06, 0.04], [0.32, 0.34, 0.6], [0.72, 0.64, 0.52]]]
    C_data = [-1.35, 0.12, 1.18]
    D_data = [0.7200000000000001, 0.20000000000000004, 0.08000000000000002]
    E_data = [0.38, 0.32, 0.3]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Self-Improving Harness', 'model_name': 'Self-Improving Harness', 'description': "An AI application team or harness controller chooses how to handle each workflow execution and its feedback: execute the workflow with the current harness (u0), capture failures and successes as regression tests, evals, and reusable methods (u1), or eval-gate and adopt a proposed change (u2). The hidden state is harness maturity: s0 a fixed-logic application where mistakes repeat, s1 an eval-gated learning harness, and s2 a compounding system of intelligence. Observations are noisy workflow outcomes - repeated failure and stagnation (o0), eval-gated improvement (o1), or compounding improvement (o2) - so the controller cannot directly see whether feedback is actually compounding. C = (-1.35, 0.12, 1.18) ranks o2 above o1 above o0; B encodes the essay's loop: plain execution locks stagnation in at s0 (0.84) but harvests a compounding harness at s2 (0.72), capture converts failures into regression tests and successes into reusable methods from s0 (0.60 to s1), and eval-gated adoption is tested against the live eval set before adoption so it converts s1 into s2 (0.60) while adoption at s2 without fresh evidence carries regression risk (slips to s1 0.36, s0 0.12). D = (0.72, 0.20, 0.08) starts mostly fixed-logic because most current AI applications rely on prompts, skill files, and fixed logic, and E = (0.38, 0.32, 0.30) is slightly tilted toward plain execution. The intended policy is a minimal horizon-1 Active Inference policy that captures feedback while fixed-logic, eval-gates and adopts once a live eval harness is believed, and executes to harvest a compounding system at maturity. This is an illustrative 3x3x3 categorical POMDP formalizing the improvement-loop decision structure of the essay, not an empirical application-performance model.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 20, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=fixed logic, s[1]=eval-gated harness, s[2]=compounding system', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three maturity stages', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=stagnation, o[1]=eval-gated improvement, o[2]=compounding improvement', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=execute current harness, u[1]=capture feedback, u[2]=eval-gate and adopt', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.78, 0.16, 0.06], [0.17, 0.54, 0.18], [0.05, 0.3, 0.76]], 'B': [[[0.84, 0.34, 0.82], [0.14, 0.1, 0.08], [0.06, 0.08, 0.12]], [[0.12, 0.6, 0.14], [0.54, 0.56, 0.32], [0.22, 0.28, 0.36]], [[0.04, 0.06, 0.04], [0.32, 0.34, 0.6], [0.72, 0.64, 0.52]]], 'C': [-1.35, 0.12, 1.18], 'D': [0.7200000000000001, 0.20000000000000004, 0.08000000000000002], 'E': [0.38, 0.32, 0.3]}, 'structured_pomdp': {'matrices': {'A': [[0.78, 0.16, 0.06], [0.17, 0.54, 0.18], [0.05, 0.3, 0.76]], 'B': [[[0.84, 0.14, 0.06], [0.12, 0.54, 0.22], [0.04, 0.32, 0.72]], [[0.34, 0.1, 0.08], [0.6, 0.56, 0.28], [0.06, 0.34, 0.64]], [[0.82, 0.08, 0.12], [0.14, 0.32, 0.36], [0.04, 0.6, 0.52]]], 'C': [-1.35, 0.12, 1.18], 'D': [0.72, 0.2, 0.08], 'E': [0.38, 0.32, 0.3]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.72, 0.2, 0.08]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=fixed logic, s[1]=eval-gated harness, s[2]=compounding system', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three maturity stages', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=stagnation, o[1]=eval-gated improvement, o[2]=compounding improvement', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=execute current harness, u[1]=capture feedback, u[2]=eval-gate and adopt', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.72, 0.2, 0.08]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=fixed logic, s[1]=eval-gated harness, s[2]=compounding system'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three maturity stages'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=stagnation, o[1]=eval-gated improvement, o[2]=compounding improvement'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=execute current harness, u[1]=capture feedback, u[2]=eval-gate and adopt'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=20', 'equations': "# Generative model over the self-improving harness:\n#   s_t in {s0 fixed logic, s1 eval-gated harness, s2 compounding system}\n#   o_t in {o0 stagnation, o1 eval-gated improvement, o2 compounding improvement}\n#   u_t in {u0 execute, u1 capture feedback, u2 eval-gate and adopt}\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o | s) (rows o, columns s) and\n# B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s'), with A[o, :] giving\n#    the likelihood over hidden states and every column of A summing to 1.\n#\n# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:\n#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )\n#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).\n#    A repeated failure after an adopted change moves belief back from s2 toward\n#    s1 and re-opens capture and eval-gating before the next adoption.\n#\n# 3. Pragmatic term, expected utility of compounding improvement, with C substituted:\n#    EU(u) = sum_o q(o | u) C[o] = -1.35 q(o0|u) + 0.12 q(o1|u) + 1.18 q(o2|u).\n#\n# 4. Epistemic term, expected state information gain about harness maturity:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ),\n#    with 0 log 0 = 0. At pure s0 capture is IG-best (0.226 vs 0.158 for u2 and\n#    0.148 for execution); across the simplex adoption is IG-maximal on 143 of\n#    231 points and execution on 82, because transitions from uncertain beliefs\n#    separate stagnation, eval-gated improvement, and compounding.\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):\n#    neg-EFE(u) = EU(u) + IG(u), and with precision gamma = 16\n#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), E = (0.38, 0.32, 0.30), u_t ~ q(pi).\n#\n# Worked t=0 check at the seed-0 first observation o0 and posterior\n# q0 = sigma(log A[o0,:] + log D) = (0.9385, 0.0535, 0.0080):\n#   action   q(s'|u)                q(o|u)                EU      IG     neg-EFE  q(pi=u)\n#   u0       (0.796, 0.143, 0.060)  (0.648, 0.224, 0.129)  -0.696  0.184  -0.512   0.000\n#   u1       (0.325, 0.595, 0.080)  (0.354, 0.391, 0.255)  -0.129  0.231   0.102   1.000\n#   u2       (0.775, 0.151, 0.074)  (0.633, 0.227, 0.140)  -0.662  0.202  -0.460   0.000\n# The policy chooses capture u1 at t=0 because it is both EU-best and IG-best\n# from a fixed-logic belief.\n#\n# Reading: capture failures and successes (u1) while s0 is believed, eval-gate\n# and adopt (u2) while s1 dominates, and execute the compounding harness (u0)\n# while s2 dominates. On the 21x21 simplex the EFE-optimal counts are u0=30,\n# u1=140, u2=61 (of 231), and IG-maximal counts are u0=82, u1=6, u2=143.\n# Pure-state policy is sharp: p(u1|s0)=1.000, p(u2|s1)=0.915, p(u0|s2)=0.660\n# vs 0.273 for capture; at s2 adoption has the highest raw IG (0.227) but\n# execution wins on EU (0.589 vs 0.515 for capture and 0.392 for adoption).", 'source_file': 'model.gnn.md'}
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
