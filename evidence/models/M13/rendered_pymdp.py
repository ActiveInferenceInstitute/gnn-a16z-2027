#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Frontier-Task Swarm Allocator\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Frontier-Task Swarm Allocator\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.94, 0.05, 0.02], [0.04, 0.9, 0.05], [0.02, 0.05, 0.93]]
    B_data = [[[0.67, 0.30000000000000004, 0.03], [0.12, 0.66, 0.1], [0.02, 0.04, 0.88]], [[0.32, 0.6200000000000001, 0.37], [0.86, 0.18, 0.5], [0.06, 0.84, 0.11]], [[0.01, 0.08000000000000002, 0.6], [0.02, 0.16, 0.4], [0.92, 0.12, 0.01]]]
    C_data = [1.9, 0.85, -1.55]
    D_data = [0.32, 0.31, 0.37]
    E_data = [0.36, 0.34, 0.3]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Frontier-Task Swarm Allocator', 'model_name': 'Frontier-Task Swarm Allocator', 'description': 'This is a compact categorical Active Inference model of the frontier-swarm thesis in "A swarm will be useful only at the frontier". The decision maker is an engineering lead or orchestrator choosing how many agents to assign to a task in hand, and the hidden state s is the task\'s residual position on the capability frontier: s[0] routine work a single agent can resolve cleanly, s[1] near-frontier work where a small coordinated team helps, and s[2] frontier work (formal proofs, open research problems) that needs a large coordinated swarm. Observations o are noisy progress readouts: o[0] clean single-agent success, o[1] partial progress or small-team gain, and o[2] repeated single-agent failure. Actions u are u[0] assign a single agent, u[1] assign a small coordinated swarm, and u[2] assign a large coordinated swarm; C prefers clean resolution over partial progress over repeated failure, and the prior D places largest weight on the frontier because the allocator is called when a swarm deployment is being considered while still leaving routine and near-frontier work uncertain. B encodes right-sizing with over-provisioning churn: a single agent sustains routine work but stalls near-frontier and frontier work, a small swarm cracks near-frontier work and makes partial progress on the frontier, and a large swarm cracks frontier work but churns routine and near-frontier work. Because the task\'s position is never observed directly, the orchestrator must infer it from progress signals and resize the allocation as belief changes. The intended adaptive policy uses a small swarm at broad prior uncertainty, a single agent when clean routine progress is inferred, and a large swarm when repeated failure marks frontier work; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=routine, s[1]=near-frontier, s[2]=frontier', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0]=routine, s[1]=near-frontier, s[2]=frontier', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=clean single-agent success, o[1]=partial progress, o[2]=repeated failure', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=single agent, u[1]=small swarm, u[2]=large swarm', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0]=single agent, u[1]=small swarm, u[2]=large swarm', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.94, 0.05, 0.02], [0.04, 0.9, 0.05], [0.02, 0.05, 0.93]], 'B': [[[0.67, 0.30000000000000004, 0.03], [0.12, 0.66, 0.1], [0.02, 0.04, 0.88]], [[0.32, 0.6200000000000001, 0.37], [0.86, 0.18, 0.5], [0.06, 0.84, 0.11]], [[0.01, 0.08000000000000002, 0.6], [0.02, 0.16, 0.4], [0.92, 0.12, 0.01]]], 'C': [1.9, 0.85, -1.55], 'D': [0.32, 0.31, 0.37], 'E': [0.36, 0.34, 0.3]}, 'structured_pomdp': {'matrices': {'A': [[0.94, 0.05, 0.02], [0.04, 0.9, 0.05], [0.02, 0.05, 0.93]], 'B': [[[0.67, 0.12, 0.02], [0.32, 0.86, 0.06], [0.01, 0.02, 0.92]], [[0.3, 0.66, 0.04], [0.62, 0.18, 0.84], [0.08, 0.16, 0.12]], [[0.03, 0.1, 0.88], [0.37, 0.5, 0.11], [0.6, 0.4, 0.01]]], 'C': [1.9, 0.85, -1.55], 'D': [0.32, 0.31, 0.37], 'E': [0.36, 0.34, 0.3]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=routine, s[1]=near-frontier, s[2]=frontier', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0]=routine, s[1]=near-frontier, s[2]=frontier', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=clean single-agent success, o[1]=partial progress, o[2]=repeated failure', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=single agent, u[1]=small swarm, u[2]=large swarm', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0]=single agent, u[1]=small swarm, u[2]=large swarm', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=routine, s[1]=near-frontier, s[2]=frontier'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0]=routine, s[1]=near-frontier, s[2]=frontier'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=clean single-agent success, o[1]=partial progress, o[2]=repeated failure'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=single agent, u[1]=small swarm, u[2]=large swarm'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0]=single agent, u[1]=small swarm, u[2]=large swarm'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model for the frontier-task swarm allocator:\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s) maps s[0]=routine, s[1]=near-frontier, s[2]=frontier to\n# o[0]=clean single-agent success, o[1]=partial progress, o[2]=repeated single-agent failure.\n# B[u, s', s] = P(s' | s, u) encodes allocation outcomes for u[0]=single agent, u[1]=small swarm,\n# u[2]=large swarm, with columns as previous states and rows as next states.\n# Prediction: q(s') = B[u] q(s), with q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i);\n# predictive observation q(o | u) = A q(s'), with likelihood A[o, s'] = P(o | s').\n# Bayesian belief update after observing o_t:\n# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),\n# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).\n# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]\n# = 1.9 q(o0 | u) + 0.85 q(o1 | u) - 1.55 q(o2 | u), with C = (1.9, 0.85, -1.55).\n# Epistemic term (expected state information gain): IG(u) = I(S'; O)\n# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).\n# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).\n# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with E = (0.36, 0.34, 0.30) and gamma = 16.\n# Pragmatic work: expected utility matches allocation size to the inferred task position; at the broad\n# prior D it is u1 (EU 0.844 vs u2 0.466 and u0 0.293) that carries policy mass 0.98.\n# Epistemic work: on the 21x21 belief grid the large swarm u2 is IG-maximal at 192/231 points\n# (mean IG 0.695 vs 0.628 for u0 and 0.612 for u1), because its outcomes spread across all three\n# progress readouts; u1 is IG-maximal only near pure corners (37 grid points; 0.579 at pure s0),\n# so u1's broad-prior selection is pragmatic, not informational.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Frontier-Task Swarm Allocator'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Frontier-Task Swarm Allocator')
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
