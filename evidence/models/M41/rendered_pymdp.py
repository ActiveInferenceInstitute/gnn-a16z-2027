#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Tiny-Network Trust Filter\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Tiny-Network Trust Filter\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.1, 0.62, 0.03], [0.8, 0.32, 0.17], [0.1, 0.06, 0.8]]
    B_data = [[[0.68, 0.54, 0.78], [0.5800000000000001, 0.62, 0.37], [0.44, 0.24, 0.12]], [[0.24, 0.38, 0.17], [0.3400000000000001, 0.28, 0.54], [0.42, 0.56, 0.36]], [[0.08, 0.08, 0.05], [0.08000000000000002, 0.1, 0.09], [0.14, 0.2, 0.52]]]
    C_data = [-1.9, 0.5, 2.4]
    D_data = [0.13, 0.86, 0.01]
    E_data = [0.42, 0.36, 0.22]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Tiny-Network Trust Filter', 'model_name': 'Tiny-Network Trust Filter', 'description': "A person, or a tiny-network social product acting for them, chooses whether to expand reach and broadcast (u[0]), scroll the global feed (u[1]), or share within a small trusted circle (u[2]) while the relationship context behind content is hidden. Hidden states follow the essay's barbell: stranger or broadcast context s[0], the sprawling ambiguous acquaintance middle s[1], and trusted-circle context s[2] of a few close friends who know taste, history, and humor; observations o[0] attention-grabbing noise, o[1] useful information, and o[2] decisive trusted signal are asymmetrically noisy. In this v5 refinement A makes as AI-polished content becomes abundant the middle more clearly noise-dominated (o0 0.62, o1 0.32, o2 0.06) while a stranger's recommendation in global context remains reliably useful information (o1 0.80, o2 0.10), and a trusted friend still emits decisive signal o2 0.80. C=(-1.9, 0.5, 2.4) ranks decisive trusted signal over useful information over noise, D=(0.13, 0.86, 0.01) concentrates on the ambiguous acquaintance middle left by fifteen years of reach rewards, and E=(0.42, 0.36, 0.22) carries broadcast and global-feed habits. B is barbell-shaped and state-contingent: broadcasting consolidates stranger/broadcast context and converts the middle into broad audience, scrolling the global feed moves acquaintances back toward stranger/broadcast context, and tiny-circle sharing is ignored from strangers, deepens shared history slowly from s[1] (s2 0.09), and sustains trust from s[2] (0.52) with attention drift. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of social-product adoption.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s): s[0]=stranger or broadcast context (global-feed creators, weak-tie audience, no relationship context); s[1]=ambiguous acquaintance context (sprawling middle; taste, intent, and shared history unclear); s[2]=trusted-circle context (few close friends who know taste, history, and humor)', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=attention-grabbing noise (polished content competes for attention or feels irrelevant); o[1]=useful information (stranger/global recommendation or event listing; informative but not decisive); o[2]=decisive trusted signal (friend recommendation, invitation, or inside joke that settles plans)', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action: u[0]=expand reach and broadcast (home posture in stranger/broadcast context; thins middle ties); u[1]=scroll the global feed (useful information in global context; pulls acquaintances back to broadcast); u[2]=share within tiny circle (deepens trusted context once shared history exists; cold and ignored from strangers)', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over actions u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.1, 0.62, 0.03], [0.8, 0.32, 0.17], [0.1, 0.06, 0.8]], 'B': [[[0.68, 0.54, 0.78], [0.5800000000000001, 0.62, 0.37], [0.44, 0.24, 0.12]], [[0.24, 0.38, 0.17], [0.3400000000000001, 0.28, 0.54], [0.42, 0.56, 0.36]], [[0.08, 0.08, 0.05], [0.08000000000000002, 0.1, 0.09], [0.14, 0.2, 0.52]]], 'C': [-1.9, 0.5, 2.4], 'D': [0.13, 0.86, 0.01], 'E': [0.42, 0.36, 0.22]}, 'structured_pomdp': {'matrices': {'A': [[0.1, 0.62, 0.03], [0.8, 0.32, 0.17], [0.1, 0.06, 0.8]], 'B': [[[0.68, 0.58, 0.44], [0.24, 0.34, 0.42], [0.08, 0.08, 0.14]], [[0.54, 0.62, 0.24], [0.38, 0.28, 0.56], [0.08, 0.1, 0.2]], [[0.78, 0.37, 0.12], [0.17, 0.54, 0.36], [0.05, 0.09, 0.52]]], 'C': [-1.9, 0.5, 2.4], 'D': [0.13, 0.86, 0.01], 'E': [0.42, 0.36, 0.22]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s): s[0]=stranger or broadcast context (global-feed creators, weak-tie audience, no relationship context); s[1]=ambiguous acquaintance context (sprawling middle; taste, intent, and shared history unclear); s[2]=trusted-circle context (few close friends who know taste, history, and humor)', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=attention-grabbing noise (polished content competes for attention or feels irrelevant); o[1]=useful information (stranger/global recommendation or event listing; informative but not decisive); o[2]=decisive trusted signal (friend recommendation, invitation, or inside joke that settles plans)', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action: u[0]=expand reach and broadcast (home posture in stranger/broadcast context; thins middle ties); u[1]=scroll the global feed (useful information in global context; pulls acquaintances back to broadcast); u[2]=share within tiny circle (deepens trusted context once shared history exists; cold and ignored from strangers)', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over actions u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s): s[0]=stranger or broadcast context (global-feed creators, weak-tie audience, no relationship context); s[1]=ambiguous acquaintance context (sprawling middle; taste, intent, and shared history unclear); s[2]=trusted-circle context (few close friends who know taste, history, and humor)'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=attention-grabbing noise (polished content competes for attention or feels irrelevant); o[1]=useful information (stranger/global recommendation or event listing; informative but not decisive); o[2]=decisive trusted signal (friend recommendation, invitation, or inside joke that settles plans)'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action: u[0]=expand reach and broadcast (home posture in stranger/broadcast context; thins middle ties); u[1]=scroll the global feed (useful information in global context; pulls acquaintances back to broadcast); u[2]=share within tiny circle (deepens trusted context once shared history exists; cold and ignored from strangers)'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over actions u[0], u[1], u[2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# where A[o,s] = P(o | s) maps hidden states s[0..2] to observations o[0..2] and B[u,s',s] =\n# P(s_next | s_prev, u) for action slices u[0..2] in action_next_state_previous_state order.\n# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).\n# Bayesian belief update after observing o_t following previous action u_{t-1}:\n#   q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})), normalized to sum to 1,\n# where A[o_t, :] is the likelihood row for o_t and ⊙ is elementwise multiplication.\n# Pragmatic value with C=(-1.90, 0.50, 2.40), D=(0.13, 0.86, 0.01), E=(0.42, 0.36, 0.22):\n#   EU(u) = sum_o q(o | u) C[o] = -1.9 q(o0|u) + 0.5 q(o1|u) + 2.4 q(o2|u).\n# Epistemic value, expected state information gain:\n#   IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o,s'] log( A[o,s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention) and policy posterior:\n#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic,\n#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)), u_t ~ q(pi).\n# Mechanism: global context supplies useful information but rarely decisive trusted signals; abundant polished content makes the ambiguous acquaintance middle noise-dominated; broadcast converts the middle back into broad audience while scrolling keeps global useful information, and tiny-circle sharing only slowly deepens or sustains trust when shared history exists.\n# Exact t=0 and t=1 worked numeric values are generated in evidence/worked_examples/M41.json\n# and the manuscript table; they are not hand-copied into this model file.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Tiny-Network Trust Filter'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Tiny-Network Trust Filter')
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
