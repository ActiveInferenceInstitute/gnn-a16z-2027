#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Mutual-Consent Introduction Agent\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Mutual-Consent Introduction Agent\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.83, 0.15, 0.05], [0.12, 0.68, 0.17], [0.05, 0.17, 0.78]]
    B_data = [[[0.22, 0.54, 0.68], [0.2, 0.12, 0.32], [0.26, 0.24, 0.16]], [[0.68, 0.38, 0.26], [0.44, 0.36, 0.44], [0.38, 0.42, 0.38]], [[0.1, 0.08, 0.06], [0.36, 0.52, 0.24], [0.36, 0.34, 0.46]]]
    C_data = [-2.3, 0.1, 2.4]
    D_data = [0.68, 0.2, 0.12]
    E_data = [0.4, 0.34, 0.26]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Mutual-Consent Introduction Agent', 'model_name': 'Mutual-Consent Introduction Agent', 'description': 'A compact categorical Active Inference model of the mutual-consent introduction thesis in "Agents close the gap between people who should know each other", in which the decision maker is a personal introduction agent, for one side of a potential match or the brokering layer coordinating both, deciding how to advance a potential introduction. Hidden state s[0] is overlap unsurfaced, s[1] is overlap identified with consent unconfirmed, and s[2] is mutual consent confirmed; observations o[0] are no overlap or a decline, o[1] are a one-sided or uncertain signal, and o[2] are a mutual yes. Actions u[0] run a standing background scan for overlaps, u[1] compare privately agent-to-agent, and u[2] make the introduction. The preference vector C = (-2.3, 0.1, 2.4) orders o[2] > o[1] > o[0], and the prior D = (0.68, 0.20, 0.12) starts mostly in the unsurfaced-overlap state reflecting how most useful connections are left to luck. Because the agent cannot directly observe whether the other person would say yes—only noisy comparison and consent signals arrive—it must infer whether an overlap exists, whether consent is one-sided, or whether both sides agree. In these illustrative transitions scanning is pragmatically favored from s[0], private comparison from s[1], and making the introduction from s[2], while stochastic drift back toward identified or unsurfaced overlap means consent can fray and the agent must keep verifying; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0]=overlap unsurfaced, s[1]=overlap identified/consent unconfirmed, s[2]=mutual consent confirmed', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0]=overlap unsurfaced, s'[1]=overlap identified/consent unconfirmed, s'[2]=mutual consent confirmed", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=no overlap or decline, o[1]=one-sided or uncertain signal, o[2]=mutual yes', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=scan for overlaps, u[1]=compare privately agent-to-agent, u[2]=make the introduction', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.83, 0.15, 0.05], [0.12, 0.68, 0.17], [0.05, 0.17, 0.78]], 'B': [[[0.22, 0.54, 0.68], [0.2, 0.12, 0.32], [0.26, 0.24, 0.16]], [[0.68, 0.38, 0.26], [0.44, 0.36, 0.44], [0.38, 0.42, 0.38]], [[0.1, 0.08, 0.06], [0.36, 0.52, 0.24], [0.36, 0.34, 0.46]]], 'C': [-2.3, 0.1, 2.4], 'D': [0.68, 0.2, 0.12], 'E': [0.4, 0.34, 0.26]}, 'structured_pomdp': {'matrices': {'A': [[0.83, 0.15, 0.05], [0.12, 0.68, 0.17], [0.05, 0.17, 0.78]], 'B': [[[0.22, 0.2, 0.26], [0.68, 0.44, 0.38], [0.1, 0.36, 0.36]], [[0.54, 0.12, 0.24], [0.38, 0.36, 0.42], [0.08, 0.52, 0.34]], [[0.68, 0.32, 0.16], [0.26, 0.44, 0.38], [0.06, 0.24, 0.46]]], 'C': [-2.3, 0.1, 2.4], 'D': [0.68, 0.2, 0.12], 'E': [0.4, 0.34, 0.26]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0]=overlap unsurfaced, s[1]=overlap identified/consent unconfirmed, s[2]=mutual consent confirmed', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0]=overlap unsurfaced, s'[1]=overlap identified/consent unconfirmed, s'[2]=mutual consent confirmed", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=no overlap or decline, o[1]=one-sided or uncertain signal, o[2]=mutual yes', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=scan for overlaps, u[1]=compare privately agent-to-agent, u[2]=make the introduction', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0]=overlap unsurfaced, s[1]=overlap identified/consent unconfirmed, s[2]=mutual consent confirmed'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0]=overlap unsurfaced, s'[1]=overlap identified/consent unconfirmed, s'[2]=mutual consent confirmed"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=no overlap or decline, o[1]=one-sided or uncertain signal, o[2]=mutual yes'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=scan for overlaps, u[1]=compare privately agent-to-agent, u[2]=make the introduction'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s) with o[0]=no overlap or decline, o[1]=one-sided or uncertain signal,\n# o[2]=mutual yes, and s[0]=overlap unsurfaced, s[1]=overlap identified with consent unconfirmed,\n# s[2]=mutual consent confirmed; B[u, s_next, s_prev] = P(s_next | s_prev, u) for\n# u[0]=scan for overlaps, u[1]=compare privately agent-to-agent, u[2]=make the introduction.\n# Prediction: q(s') = B[u] q(s), i.e. q(s') = sum_s B[u, s', s] q(s), and q(o | u) = A q(s') = sum_{s'} A[o, s'] q(s').\n# Bayesian belief update after observation o_t (likelihood row A[o_t, :]):\n#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),\n#   equivalently q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).\n# Expected utility (pragmatic value):\n#   EU(u) = sum_o q(o | u) C[o] = -2.3 q(o0 | u) + 0.1 q(o1 | u) + 2.4 q(o2 | u),\n#   which rewards moves whose predicted observations approach o[2]=mutual yes.\n# Expected state information gain (epistemic value):\n#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention):\n#   neg-EFE(u) = EU(u) + IG(u), where EU(u) is pragmatic and IG(u) is epistemic.\n# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with gamma = 16.\n# Worked t=0 prediction at D=(0.68, 0.20, 0.12) with E=(0.40, 0.34, 0.26):\n#   u0: EU=+0.011, IG=0.315, neg-EFE=+0.326, q(pi=u0)=0.990\n#   u1: EU=-0.343, IG=0.389, neg-EFE=+0.046, q(pi=u1)=0.010\n#   u2: EU=-0.673, IG=0.362, neg-EFE=-0.311, q(pi=u2)=0.000\n# Model-specific reading: at pure s[0] scanning u[0] has the best EU (-0.12 vs -0.77 and -1.07);\n# at s[1] private comparison u[1] has the best EU (+0.76 vs +0.34 for u[0]); at s[2] making the\n# introduction u[2] has the best EU (+0.58 vs +0.23). Over the 21x21 belief simplex the pragmatic\n# regions are 110/92/29 grid beliefs; introducing u[2] is not low-information—it has the widest\n# predicted-state spread and is IG-maximal on most grid beliefs (137/231, mean IG 0.352/0.384/0.386\n# for u0/u1/u2). The reason to withhold the introduction early is pragmatic EU at s[0] and s[1],\n# not a low expected information gain. Because observations are noisy and transitions drift,\n# posterior belief entropy can rise in a rollout; that is an expected side effect of horizon-1\n# inference here, not deliberate option-keeping.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Mutual-Consent Introduction Agent'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Mutual-Consent Introduction Agent')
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
