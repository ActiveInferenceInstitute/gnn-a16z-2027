#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Bio-Computing Validation Gate\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Bio-Computing Validation Gate\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.86, 0.08, 0.03], [0.11, 0.8, 0.12], [0.03, 0.12, 0.85]]
    B_data = [[[0.14, 0.74, 0.68], [0.18, 0.14, 0.06], [0.18, 0.08, 0.14]], [[0.76, 0.2, 0.24], [0.68, 0.64, 0.22], [0.54, 0.34, 0.46]], [[0.1, 0.06, 0.08], [0.14, 0.22, 0.72], [0.28, 0.58, 0.4]]]
    C_data = [-2.1, 0.25, 2.3]
    D_data = [0.52, 0.31, 0.17]
    E_data = [0.38, 0.33, 0.29]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Bio-Computing Validation Gate', 'model_name': 'Bio-Computing Validation Gate', 'description': 'This is a compact categorical Active Inference model of the bio-computing thesis in "We’ll see early commercial applications of bio-computing": the decision maker is a bio-computing platform or venture lead choosing whether to sustain and stabilize cultures, validate in drug discovery, or scale toward a new computing architecture. The hidden state s is the maturity of the neuron-on-chip platform: s[0] a fragile tissue demo whose cultures die and whose microfluidics and bio-manufacturing are immature, s[1] a viable large-scale assay above 100M neurons that can serve drug discovery and testing, and s[2] a commercial bio-computing architecture with traction and a credible path beyond silicon. Observations o are noisy viability and traction readouts: o[0] viability failure, o[1] a validation signal from useful assays, and o[2] commercial traction; actions u are u[0] sustain and stabilize cultures, u[1] validate in drug discovery and testing, and u[2] scale toward a new architecture. C ranks commercial traction above validation signal above viability failure, and D starts mostly in the fragile tissue-demo state because living things die and commercial traction is only now becoming plausible. B is state-contingent: sustaining cultures matures s[0] into s[1] but cannot hold s[2]; validating is premature from s[0], sustains s[1], and keeps s[2] alive through contracts and revenue; scaling converts s[1] to s[2] but fails from s[0] and erodes s[2] when repeated without maintenance. Because maturity is not directly observed, the platform must infer it from failures, validation signals, and traction and switch investment as the belief shifts. The intended adaptive policy sustains cultures while fragile, scales once a viable assay is evident, then validates to hold commercial traction; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=fragile demo, s[1]=viable assay, s[2]=commercial architecture', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0]=fragile demo, s[1]=viable assay, s[2]=commercial architecture', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=viability failure, o[1]=validation signal, o[2]=commercial traction', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=sustain cultures, u[1]=validate, u[2]=scale', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0]=sustain cultures, u[1]=validate, u[2]=scale', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.86, 0.08, 0.03], [0.11, 0.8, 0.12], [0.03, 0.12, 0.85]], 'B': [[[0.14, 0.74, 0.68], [0.18, 0.14, 0.06], [0.18, 0.08, 0.14]], [[0.76, 0.2, 0.24], [0.68, 0.64, 0.22], [0.54, 0.34, 0.46]], [[0.1, 0.06, 0.08], [0.14, 0.22, 0.72], [0.28, 0.58, 0.4]]], 'C': [-2.1, 0.25, 2.3], 'D': [0.52, 0.31, 0.17], 'E': [0.38, 0.33, 0.29]}, 'structured_pomdp': {'matrices': {'A': [[0.86, 0.08, 0.03], [0.11, 0.8, 0.12], [0.03, 0.12, 0.85]], 'B': [[[0.14, 0.18, 0.18], [0.76, 0.68, 0.54], [0.1, 0.14, 0.28]], [[0.74, 0.14, 0.08], [0.2, 0.64, 0.34], [0.06, 0.22, 0.58]], [[0.68, 0.06, 0.14], [0.24, 0.22, 0.46], [0.08, 0.72, 0.4]]], 'C': [-2.1, 0.25, 2.3], 'D': [0.52, 0.31, 0.17], 'E': [0.38, 0.33, 0.29]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=fragile demo, s[1]=viable assay, s[2]=commercial architecture', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0]=fragile demo, s[1]=viable assay, s[2]=commercial architecture', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=viability failure, o[1]=validation signal, o[2]=commercial traction', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=sustain cultures, u[1]=validate, u[2]=scale', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0]=sustain cultures, u[1]=validate, u[2]=scale', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=fragile demo, s[1]=viable assay, s[2]=commercial architecture'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0]=fragile demo, s[1]=viable assay, s[2]=commercial architecture'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=viability failure, o[1]=validation signal, o[2]=commercial traction'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=sustain cultures, u[1]=validate, u[2]=scale'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0]=sustain cultures, u[1]=validate, u[2]=scale'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model for the bio-computing validation gate:\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s) maps s[0]=fragile tissue demo, s[1]=viable assay, s[2]=commercial architecture to\n# o[0]=viability failure, o[1]=validation signal, o[2]=commercial traction.\n# B[u, s', s] = P(s' | s, u) for u[0]=sustain cultures, u[1]=validate in drug discovery, u[2]=scale.\n# Prediction: q(s') = B[u] q(s), with q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i);\n# predictive observation q(o | u) = A q(s'), with likelihood A[o, s'] = P(o | s').\n# Bayesian belief update after observing o_t:\n# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),\n# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).\n# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]\n# = -2.1 q(o0 | u) + 0.25 q(o1 | u) + 2.3 q(o2 | u), with C = (-2.1, 0.25, 2.3).\n# Epistemic term (expected state information gain): IG(u) = I(S'; O)\n# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).\n# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).\n# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with E = (0.38, 0.33, 0.29) and gamma = 16.\n# Pragmatic work: sustaining s0 is the pragmatic move from a fragile demo (pure s0 EU 0.187 vs -1.088 for\n# u1 and -0.935 for u2); scaling is optimal at s1 (EU 1.349); validation sustains s2 (EU 1.083 at\n# pure s2). At D, u0 (0.451) and u2 (0.546) are near-tied pragmatically and opening observations resolve it.\n# Epistemic work: scaling u2 is IG-maximal over 160/231 grid points (mean IG 0.512); validation u1 is\n# IG-maximal at 71 points including pure s1 (IG 0.405 vs 0.383 for u0 and 0.330 for u2); sustaining u0\n# is never IG-maximal (0/231) yet remains pragmatically required at fragile s0.", 'source_file': 'model.gnn.md'}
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
