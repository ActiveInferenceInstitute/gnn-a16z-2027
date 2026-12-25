#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Lab-to-Media Distribution Funnel\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Lab-to-Media Distribution Funnel\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.78, 0.14, 0.08], [0.14, 0.7, 0.16], [0.08, 0.16, 0.76]]
    B_data = [[[0.47, 0.65, 0.7], [0.05, 0.04, 0.05], [0.04, 0.03, 0.03]], [[0.48, 0.3, 0.25], [0.85, 0.44, 0.68], [0.31, 0.42, 0.15]], [[0.05, 0.05, 0.05], [0.1, 0.52, 0.27], [0.65, 0.55, 0.82]]]
    C_data = [-2.1, 0.4, 1.7]
    D_data = [0.65, 0.25, 0.1]
    E_data = [0.35, 0.35, 0.3]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Lab-to-Media Distribution Funnel', 'model_name': 'Lab-to-Media Distribution Funnel', 'description': 'A compact categorical Active Inference model of the research-media-as-access proposal in "Research media as access". The decision maker is a research-media editor or platform lead choosing whether to pitch a lab directly (u0), extend the originals format to package the lab\'s research (u1), or collaborate with MTS to sustain distribution (u2). Hidden states s[0..2] track whether a lab\'s research is unmediated (s0), has access in progress (s1), or has realized distribution access (s2); these states are not directly observed, so the editor must infer them from noisy demand signals o[0..2]: weak demand (o0), early engagement (o1), and strong proof (o2). Preference C favors o2 over o1 over o0, and prior D starts with most mass on unmediated research. The matrices are designed so action suitability is state-contingent: a direct pitch is best from s0, originals-format packaging from s1, and MTS collaboration from s2, while information gain rewards actions that resolve which funnel stage the lab is actually in. The resulting adaptive policy should pitch, then package, then sustain with MTS, falling back to earlier actions when access drifts. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief: s[0]=unmediated research, s[1]=access in progress, s[2]=distribution access realized', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=weak demand, o[1]=early engagement, o[2]=strong demand proof', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=pitch labs directly, u[1]=extend originals format, u[2]=collaborate with MTS', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.78, 0.14, 0.08], [0.14, 0.7, 0.16], [0.08, 0.16, 0.76]], 'B': [[[0.47, 0.65, 0.7], [0.05, 0.04, 0.05], [0.04, 0.03, 0.03]], [[0.48, 0.3, 0.25], [0.85, 0.44, 0.68], [0.31, 0.42, 0.15]], [[0.05, 0.05, 0.05], [0.1, 0.52, 0.27], [0.65, 0.55, 0.82]]], 'C': [-2.1, 0.4, 1.7], 'D': [0.65, 0.25, 0.1], 'E': [0.35, 0.35, 0.3]}, 'structured_pomdp': {'matrices': {'A': [[0.78, 0.14, 0.08], [0.14, 0.7, 0.16], [0.08, 0.16, 0.76]], 'B': [[[0.47, 0.05, 0.04], [0.48, 0.85, 0.31], [0.05, 0.1, 0.65]], [[0.65, 0.04, 0.03], [0.3, 0.44, 0.42], [0.05, 0.52, 0.55]], [[0.7, 0.05, 0.03], [0.25, 0.68, 0.15], [0.05, 0.27, 0.82]]], 'C': [-2.1, 0.4, 1.7], 'D': [0.65, 0.25, 0.1], 'E': [0.35, 0.35, 0.3]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief: s[0]=unmediated research, s[1]=access in progress, s[2]=distribution access realized', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=weak demand, o[1]=early engagement, o[2]=strong demand proof', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=pitch labs directly, u[1]=extend originals format, u[2]=collaborate with MTS', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief: s[0]=unmediated research, s[1]=access in progress, s[2]=distribution access realized'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=weak demand, o[1]=early engagement, o[2]=strong demand proof'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=pitch labs directly, u[1]=extend originals format, u[2]=collaborate with MTS'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# where A[o,s] = P(o | s) maps s[0]=unmediated, s[1]=in progress, s[2]=realized access to\n# o[0]=weak demand, o[1]=early engagement, o[2]=strong proof, and B[u,s',s] = P(s_next | s_prev, u)\n# for u[0]=direct pitch, u[1]=originals extension, u[2]=MTS collaboration.\n# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).\n# Bayesian belief update after observing o_t at time t (with u_{t-1} the previous action):\n#   q(s_t) ∝ exp( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).\n# Pragmatic value (expected utility over demand observations):\n#   EU(u) = sum_o q(o | u) C[o], with C ordering o[2] > o[1] > o[0].\n# Epistemic value (expected state information gain):\n#   IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log( A[o,s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention):\n#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.\n# Policy posterior with policy precision gamma = 16:\n#   q(pi = u) ∝ E[u] exp(gamma * neg-EFE(u)) / sum_v E[v] exp(gamma * neg-EFE(v)).\n# Reading: EU pulls the editor toward realized distribution access (s2, o2), while IG makes\n# probing actions attractive when the lab's funnel stage is uncertain, so the selected policy\n# should pitch directly when s0 is believed, extend originals when s1 is believed, and use MTS\n# when s2 is believed, switching when demand signals move the belief.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Lab-to-Media Distribution Funnel'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Lab-to-Media Distribution Funnel')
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
