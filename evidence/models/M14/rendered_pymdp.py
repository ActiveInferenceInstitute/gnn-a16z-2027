#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Scientist-Trace R&D Learner\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Scientist-Trace R&D Learner\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.9, 0.14, 0.04], [0.08, 0.74, 0.16], [0.02, 0.12, 0.8]]
    B_data = [[[0.86, 0.28, 0.76], [0.28, 0.1, 0.04], [0.03, 0.06, 0.18]], [[0.12, 0.62, 0.2], [0.6, 0.72, 0.18], [0.16, 0.42, 0.48]], [[0.02, 0.1, 0.04], [0.12, 0.18, 0.78], [0.81, 0.52, 0.34]]]
    C_data = [-2.0, 0.15, 2.25]
    D_data = [0.5, 0.32, 0.18]
    E_data = [0.4, 0.34, 0.26]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Scientist-Trace R&D Learner', 'model_name': 'Scientist-Trace R&D Learner', 'description': 'This is a compact categorical Active Inference model of the "model the scientist" thesis in "Model the scientist, not just the science: AI learns to do R&D". The decision maker is an R&D platform lead choosing how to invest the next unit of effort, and the hidden state s is the platform\'s R&D capability stage: s[0] nature-only modeling that remains bottlenecked by physical experiments, s[1] a trace-trained apprentice that has learned expert R&D judgment, and s[2] a closed-loop R&D runner whose experimental and expert-grading feedback feed the model. Observations o are noisy capability readouts: o[0] physical-experiment bottleneck, o[1] trace-trained progress, and o[2] R&D outcome gains such as higher fab yields or shorter drug cycles. Actions u are u[0] model nature only, u[1] collect and train on expert traces, and u[2] run closed-loop R&D; C prefers outcome gains over trace-trained progress over physical bottlenecks, and D starts mostly in nature-only modeling with a substantial trace tail. B embeds a reversal: modeling nature is a trap at s[0] but consolidates s[2] by turning fresh loop outcomes into better physical-world models, trace collection is the probe and pathway from s[0] to s[1], and closed-loop R&D converts s[1] to s[2] but stalls from s[0] and erodes s[2] without new modeling. Because capability stage is never directly observed, the platform must infer it from progress signals and change the investment mix as belief updates. The intended adaptive policy collects traces at the broad low-capability prior, shifts to closed-loop runs once trace-trained capability is evident, and consolidates with nature modeling at the closed-loop state; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=nature-only, s[1]=trace-trained apprentice, s[2]=closed-loop runner', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0]=nature-only, s[1]=trace-trained apprentice, s[2]=closed-loop runner', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=physical bottleneck, o[1]=trace-trained progress, o[2]=R&D outcome gains', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=model nature, u[1]=collect traces, u[2]=closed-loop R&D', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0]=model nature, u[1]=collect traces, u[2]=closed-loop R&D', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.9, 0.14, 0.04], [0.08, 0.74, 0.16], [0.02, 0.12, 0.8]], 'B': [[[0.86, 0.28, 0.76], [0.28, 0.1, 0.04], [0.03, 0.06, 0.18]], [[0.12, 0.62, 0.2], [0.6, 0.72, 0.18], [0.16, 0.42, 0.48]], [[0.02, 0.1, 0.04], [0.12, 0.18, 0.78], [0.81, 0.52, 0.34]]], 'C': [-2.0, 0.15, 2.25], 'D': [0.5, 0.32, 0.18], 'E': [0.4, 0.34, 0.26]}, 'structured_pomdp': {'matrices': {'A': [[0.9, 0.14, 0.04], [0.08, 0.74, 0.16], [0.02, 0.12, 0.8]], 'B': [[[0.86, 0.28, 0.03], [0.12, 0.6, 0.16], [0.02, 0.12, 0.81]], [[0.28, 0.1, 0.06], [0.62, 0.72, 0.42], [0.1, 0.18, 0.52]], [[0.76, 0.04, 0.18], [0.2, 0.18, 0.48], [0.04, 0.78, 0.34]]], 'C': [-2.0, 0.15, 2.25], 'D': [0.5, 0.32, 0.18], 'E': [0.4, 0.34, 0.26]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=nature-only, s[1]=trace-trained apprentice, s[2]=closed-loop runner', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0]=nature-only, s[1]=trace-trained apprentice, s[2]=closed-loop runner', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=physical bottleneck, o[1]=trace-trained progress, o[2]=R&D outcome gains', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=model nature, u[1]=collect traces, u[2]=closed-loop R&D', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0]=model nature, u[1]=collect traces, u[2]=closed-loop R&D', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=nature-only, s[1]=trace-trained apprentice, s[2]=closed-loop runner'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0]=nature-only, s[1]=trace-trained apprentice, s[2]=closed-loop runner'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=physical bottleneck, o[1]=trace-trained progress, o[2]=R&D outcome gains'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=model nature, u[1]=collect traces, u[2]=closed-loop R&D'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0]=model nature, u[1]=collect traces, u[2]=closed-loop R&D'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model for the scientist-trace R&D learner:\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s) maps s[0]=nature-only, s[1]=trace-trained apprentice, s[2]=closed-loop runner to\n# o[0]=physical bottleneck, o[1]=trace-trained progress, o[2]=R&D outcome gains.\n# B[u, s', s] = P(s' | s, u) for u[0]=model nature, u[1]=collect traces, u[2]=closed-loop R&D.\n# Prediction: q(s') = B[u] q(s), with q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i);\n# predictive observation q(o | u) = A q(s'), with likelihood A[o, s'] = P(o | s').\n# Bayesian belief update after observing o_t:\n# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),\n# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).\n# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]\n# = -2.0 q(o0 | u) + 0.15 q(o1 | u) + 2.25 q(o2 | u), with C = (-2.0, 0.15, 2.25).\n# Epistemic term (expected state information gain): IG(u) = I(S'; O)\n# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).\n# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).\n# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with E = (0.40, 0.34, 0.26) and gamma = 16.\n# Pragmatic work: trace collection is the entry investment at the low-capability prior D (EU 0.094, neg-EFE\n# 0.479, policy mass 0.831 vs 0.168 for u2 and 0.00 for u0); closed-loop R&D converts s1 to s2, and\n# nature modeling consolidates s2.\n# Epistemic work: trace collection is IG-maximal only at pure s0 (IG 0.376 vs 0.300 for u2 and 0.199 for\n# u0) and 6/231 nearby grid points; over most of the simplex u2 (115 grid points, mean IG 0.469) and u0\n# (110 points, mean IG 0.455) are higher-IG because their outcome spreads separate more states. Trace\n# collection is selected at D for pragmatic entry value, not because it leads on IG there.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Scientist-Trace R&D Learner'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Scientist-Trace R&D Learner')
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
