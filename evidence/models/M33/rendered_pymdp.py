#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Permissioned Seed-Round Matching\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Permissioned Seed-Round Matching\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.6, 0.18, 0.05], [0.28, 0.64, 0.25], [0.12, 0.18, 0.7]]
    B_data = [[[0.28, 0.32, 0.5599999999999999], [0.13, 0.11, 0.4], [0.19, 0.37, 0.52]], [[0.52, 0.56, 0.32999999999999996], [0.56, 0.31, 0.44], [0.42, 0.35, 0.42]], [[0.2, 0.12, 0.10999999999999997], [0.31, 0.58, 0.16], [0.39, 0.28, 0.06]]]
    C_data = [-2.6, 0.4, 2.2]
    D_data = [0.74, 0.19, 0.07]
    E_data = [0.58, 0.27, 0.15]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Permissioned Seed-Round Matching', 'model_name': 'Permissioned Seed-Round Matching', 'description': 'An illustrative 3x3x3 categorical POMDP of the function-call fundraise in "The fundraise becomes a function call", where a seed-stage founder chooses how to bring her round to market. Hidden state s is the round\'s stage: unmatched and invisible to matching capital (s0), in a private verified permissioned match (s1), or answered by capital at a milestone with terms and bidders (s2); observations o are noisy readouts of silence or a slow pipeline (o0), qualified investor engagement (o1), and terms and bidders (o2). Actions u are working the manual list and close follow-through (u0), invoking the private verified permissioned call (u1), and listing publicly for sale (u2, an illustrative dominated foil because the essay treats being visibly for sale as a bad signal). C=(-2.6, 0.4, 2.2) orders o0 < o1 < o2, while D=(0.74, 0.19, 0.07) starts mostly unmatched with meaningful uncertainty before verified data or a matching call exists. Because the round\'s stage is only visible through delayed, noisy market responses, the founder must infer it: manual list-building is the pragmatic first step from an unmatched round and sustains cleared terms, the permissioned call converts an inferred private match into terms and renews staging for the next milestone, and public listing is never EFE-optimal because its leakage erodes matched and cleared states. The seed-0 run uses manual outreach (u0) seven times and the permissioned call (u1) five times (max share 0.583) across the 12-step cycle, while public listing (u2) is never chosen and never optimal over the belief simplex. This is an illustrative model, not an empirical forecast of fundraising outcomes.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.6, 0.18, 0.05], [0.28, 0.64, 0.25], [0.12, 0.18, 0.7]], 'B': [[[0.28, 0.32, 0.5599999999999999], [0.13, 0.11, 0.4], [0.19, 0.37, 0.52]], [[0.52, 0.56, 0.32999999999999996], [0.56, 0.31, 0.44], [0.42, 0.35, 0.42]], [[0.2, 0.12, 0.10999999999999997], [0.31, 0.58, 0.16], [0.39, 0.28, 0.06]]], 'C': [-2.6, 0.4, 2.2], 'D': [0.74, 0.19, 0.07], 'E': [0.58, 0.27, 0.15]}, 'structured_pomdp': {'matrices': {'A': [[0.6, 0.18, 0.05], [0.28, 0.64, 0.25], [0.12, 0.18, 0.7]], 'B': [[[0.28, 0.13, 0.19], [0.52, 0.56, 0.42], [0.2, 0.31, 0.39]], [[0.32, 0.11, 0.37], [0.56, 0.31, 0.35], [0.12, 0.58, 0.28]], [[0.56, 0.4, 0.52], [0.33, 0.44, 0.42], [0.11, 0.16, 0.06]]], 'C': [-2.6, 0.4, 2.2], 'D': [0.74, 0.19, 0.07], 'E': [0.58, 0.27, 0.15]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model for Permissioned Seed-Round Matching:\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with s in {s0=unmatched round, s1=permissioned match in progress, s2=capital answers at the milestone},\n# o in {o0=silence or slow pipeline, o1=qualified investor engagement, o2=terms and bidders},\n# u in {u0=work the manual list, u1=invoke the permissioned call, u2=list publicly for sale}.\n# A[o, s] = P(o | s) is the noisy readout of round stage; B[u, s', s] = P(s' | s, u).\n# 1. Prediction of next state and observation under action u:\n#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).\n# 2. Bayesian belief update after observing o_t following action u_{t-1}:\n#    q(s_t) propto A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})\n#    (equivalently q(s_t) propto A[o_t, :] * B[u_{t-1}] q(s_{t-1}) elementwise).\n# 3. Pragmatic value (expected utility) of action u:\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -2.6 q(o0 | u) + 0.4 q(o1 | u) + 2.2 q(o2 | u), with C = (-2.6, 0.4, 2.2).\n# 4. Epistemic value (expected state information gain) of action u:\n#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).\n# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):\n#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0,\n#    with E = (0.58, 0.27, 0.15).\n# Worked one-step values at the initial prior D = (0.74, 0.19, 0.07):\n#    u0: EU= 0.159, IG=0.193, neg-EFE= 0.352, q(pi)=0.870\n#    u1: EU= 0.086, IG=0.195, neg-EFE= 0.281, q(pi)=0.130\n#    u2: EU=-0.383, IG=0.168, neg-EFE=-0.215, q(pi)=0.000\n# The pragmatic term rewards terms and bidders (o2) and penalizes silence (o0); the epistemic\n# term rewards outcomes that separate unmatched, matched, and cleared stages. Over the 21x21\n# belief simplex u1 is IG-optimal in 190/231 grid beliefs (highest mean IG 0.214), u0 in 41,\n# and u2 in 0; u2 is also EFE-optimal in 0/231 grid beliefs and is a deliberate dominated foil\n# reflecting the essay's warning that being visibly for sale is a bad signal.\n# Action selection: u_t ~ q(pi = u). At high belief in s0 or s2 the policy selects u0 (manual\n# list/follow-through); at high belief in s1 it selects u1 (permissioned call). On seed 0 the\n# rollout is [0,0,0,1,0,0,1,1,0,1,0,1] (counts [7,5,0], max share 0.583), with switches following\n# observations across the discover-verify-stage-close cycle.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Permissioned Seed-Round Matching'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Permissioned Seed-Round Matching')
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
