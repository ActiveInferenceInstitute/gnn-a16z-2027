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
    A_data = [[0.72, 0.24, 0.06], [0.23, 0.58, 0.32], [0.05, 0.18, 0.62]]
    B_data = [[[0.78, 0.24, 0.06], [0.06, 0.68, 0.2], [0.02, 0.14, 0.56]], [[0.18, 0.62, 0.26], [0.76, 0.24, 0.44], [0.16, 0.78, 0.38]], [[0.04, 0.14, 0.68], [0.18, 0.08, 0.36], [0.82, 0.08, 0.06]]]
    C_data = [2.1, 0.75, -1.65]
    D_data = [0.1, 0.16, 0.74]
    E_data = [0.28, 0.32, 0.4]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Frontier-Task Swarm Allocator', 'model_name': 'Frontier-Task Swarm Allocator', 'description': "A categorical Active Inference model of Andrew Tretyakov's frontier-swarm thesis, in which the decision maker is an engineering lead or orchestrator deciding how many agents to assign to a task. Hidden state s[0] is a routine task within reliable single-agent capability, s[1] is a near-frontier task at the edge of a single agent, and s[2] is a frontier task beyond single-agent reach; observations o[0] are clean single-agent success, o[1] are partial progress or small-team gain, and o[2] are repeated single-agent failure. Actions u[0] assign a single agent, u[1] a small coordinated swarm, and u[2] a large coordinated swarm. Frontier difficulty leaves a sharper repeated-failure signature (o[2] 0.62 in s2) while luck and noisy partial progress still blur the boundary with near-frontier work (o[2] 0.18 and o[0] 0.24 in s1). Progress signals are noisy: a capable single agent sometimes solves near-frontier or even frontier work cleanly, while partial progress appears across all difficulty levels and over-provisioning a large swarm on routine work creates coordination churn that makes the task look harder. The log-preference vector C = (2.1, 0.75, -1.65) favors clean resolution over partial progress and penalizes repeated failure, the prior D = (0.10, 0.16, 0.74) weights frontier work heavily because the allocator is invoked when a swarm deployment is under consideration, and the habit prior E = (0.28, 0.32, 0.40) tilts toward the ambitious large swarm; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0]=routine/solved task within reliable single-agent capability, s[1]=near-frontier task at the edge of single-agent ability, s[2]=frontier task beyond single-agent reach, or over-provisioned coordination quagmire', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0..2] with the same state meanings", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=clean single-agent success (can also occur by luck on near-frontier work), o[1]=partial progress or small-team gain (noisy across all task positions), o[2]=repeated single-agent failure (signature of frontier work, but also coordination churn)', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=assign one agent for lowest coordination cost and latency, u[1]=assign a small coordinated team to near-frontier work, u[2]=assign a large coordinated swarm with shared coordination to frontier work', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.72, 0.24, 0.06], [0.23, 0.58, 0.32], [0.05, 0.18, 0.62]], 'B': [[[0.78, 0.24, 0.06], [0.06, 0.68, 0.2], [0.02, 0.14, 0.56]], [[0.18, 0.62, 0.26], [0.76, 0.24, 0.44], [0.16, 0.78, 0.38]], [[0.04, 0.14, 0.68], [0.18, 0.08, 0.36], [0.82, 0.08, 0.06]]], 'C': [2.1, 0.75, -1.65], 'D': [0.1, 0.16, 0.74], 'E': [0.28, 0.32, 0.4]}, 'structured_pomdp': {'matrices': {'A': [[0.72, 0.24, 0.06], [0.23, 0.58, 0.32], [0.05, 0.18, 0.62]], 'B': [[[0.78, 0.06, 0.02], [0.18, 0.76, 0.16], [0.04, 0.18, 0.82]], [[0.24, 0.68, 0.14], [0.62, 0.24, 0.78], [0.14, 0.08, 0.08]], [[0.06, 0.2, 0.56], [0.26, 0.44, 0.38], [0.68, 0.36, 0.06]]], 'C': [2.1, 0.75, -1.65], 'D': [0.1, 0.16, 0.74], 'E': [0.28, 0.32, 0.4]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0]=routine/solved task within reliable single-agent capability, s[1]=near-frontier task at the edge of single-agent ability, s[2]=frontier task beyond single-agent reach, or over-provisioned coordination quagmire', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0..2] with the same state meanings", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=clean single-agent success (can also occur by luck on near-frontier work), o[1]=partial progress or small-team gain (noisy across all task positions), o[2]=repeated single-agent failure (signature of frontier work, but also coordination churn)', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=assign one agent for lowest coordination cost and latency, u[1]=assign a small coordinated team to near-frontier work, u[2]=assign a large coordinated swarm with shared coordination to frontier work', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0]=routine/solved task within reliable single-agent capability, s[1]=near-frontier task at the edge of single-agent ability, s[2]=frontier task beyond single-agent reach, or over-provisioned coordination quagmire'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0..2] with the same state meanings"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=clean single-agent success (can also occur by luck on near-frontier work), o[1]=partial progress or small-team gain (noisy across all task positions), o[2]=repeated single-agent failure (signature of frontier work, but also coordination churn)'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=assign one agent for lowest coordination cost and latency, u[1]=assign a small coordinated team to near-frontier work, u[2]=assign a large coordinated swarm with shared coordination to frontier work'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s) with o[0]=clean single-agent success (can also occur by luck on near-frontier work), o[1]=partial progress or small-team gain (noisy across all task positions),\n# o[2]=repeated single-agent failure (signature of frontier work, but also coordination churn); s[0]=routine/solved task within reliable single-agent capability,\n# s[1]=near-frontier task at the edge of single-agent ability, s[2]=frontier task beyond single-agent reach, or over-provisioned coordination quagmire.\n# B[u, s_next, s_prev] = P(s_next | s_prev, u) for u[0]=assign one agent for lowest coordination cost and latency,\n# u[1]=assign a small coordinated team to near-frontier work, u[2]=assign a large coordinated swarm with shared coordination to frontier work.\n# Prediction: q(s') = B[u] q(s), i.e. q(s') = sum_s B[u, s', s] q(s), and q(o | u) = A q(s') = sum_{s'} A[o, s'] q(s').\n# Bayesian belief update after observation o_t (likelihood row A[o_t, :]):\n#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),\n#   equivalently q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).\n# Expected utility (pragmatic value):\n#   EU(u) = sum_o q(o | u) C[o] = 2.10 q(o0 | u) + 0.75 q(o1 | u) + -1.65 q(o2 | u).\n# Expected state information gain (epistemic value):\n#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention):\n#   neg-EFE(u) = EU(u) + IG(u), where EU(u) is pragmatic and IG(u) is epistemic.\n# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.28, 0.32, 0.40)} and gamma = 16.\n# (Explicit E weighting: log E[u] is added to gamma * neg-EFE(u) before normalizing.)\n# Mechanism: single agent u[0] owns routine s[0]; small swarm u[1] right-sizes near-frontier s[1]\n# and makes partial progress on frontier s[2]; large swarm u[2] owns frontier s[2] but\n# over-provisions routine and near-frontier tasks into coordination churn.\n# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M13.json and the manuscript table.", 'source_file': 'model.gnn.md'}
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
