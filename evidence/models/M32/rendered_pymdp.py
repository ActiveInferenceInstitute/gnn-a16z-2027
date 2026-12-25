#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Accountable-Cofounder Escalation\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Accountable-Cofounder Escalation\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.6000000000000001, 0.22, 0.05], [0.30000000000000004, 0.62, 0.25], [0.10000000000000002, 0.16, 0.7]]
    B_data = [[[0.83, 0.25, 0.6], [0.45, 0.18, 0.01], [0.39, 0.03, 0.01]], [[0.11, 0.53, 0.25], [0.41, 0.41, 0.2], [0.37, 0.36, 0.71]], [[0.06, 0.22, 0.15], [0.14, 0.41, 0.79], [0.24, 0.61, 0.28]]]
    C_data = [-2.6, 0.4, 2.2]
    D_data = [0.7200000000000001, 0.19000000000000003, 0.09000000000000001]
    E_data = [0.55, 0.3, 0.15]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Accountable-Cofounder Escalation', 'model_name': 'Accountable-Cofounder Escalation', 'description': 'An illustrative 3x3x3 categorical POMDP of the accountability argument in "Your agents don’t have skin in the game", where a solo founder chooses how to pressure-test an assumption or avoidant decision that agents can execute but do not share consequences for. Hidden state s tracks the accountability status of the decision: an unchecked assumption or avoidance pattern (s0), an accountable challenge engaged by a trusted human counterpart (s1), or a shared-consequence commitment with real stakes (s2); observations o are noisy readouts of stake-free agreement or avoidance (o0), a trusted objection raised (o1), and a shared decision with stakes (o2). Actions u are asking the agent (u0, an illustrative dominated foil), consulting an accountable counterpart such as an involved investor, founder peer, or early equity-holding hire (u1), and binding that counterpart into the outcome through meaningful equity or shared commitments (u2). C=(-2.6, 0.4, 2.2) orders o0 < o1 < o2, while D=(0.72, 0.19, 0.09) starts mostly on the unchecked-assumption state with meaningful uncertainty because execution agents are the default and no accountable counterpart has yet been engaged. Because accountability status is not directly observed and agent agreement is easy to mistake for judgment, the founder must infer it: consulting a counterpart has the highest mean information gain and is selected under early uncertainty, binding converts an inferred accountable challenge into shared-consequence commitment, and consulting again sustains commitment when repeated binding would erode it. Across the seed-0 horizon the founder alternates between u1 and u2 (6 and 4 choices; max share 0.600) as noisy agent and counterpart signals revise accountability belief, whereas asking the agent (u0) never wins EFE over the belief simplex and serves only as the stake-free foil. This is an illustrative model, not an empirical forecast or evidence that cofounders outperform solo founders.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 10, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.6000000000000001, 0.22, 0.05], [0.30000000000000004, 0.62, 0.25], [0.10000000000000002, 0.16, 0.7]], 'B': [[[0.83, 0.25, 0.6], [0.45, 0.18, 0.01], [0.39, 0.03, 0.01]], [[0.11, 0.53, 0.25], [0.41, 0.41, 0.2], [0.37, 0.36, 0.71]], [[0.06, 0.22, 0.15], [0.14, 0.41, 0.79], [0.24, 0.61, 0.28]]], 'C': [-2.6, 0.4, 2.2], 'D': [0.7200000000000001, 0.19000000000000003, 0.09000000000000001], 'E': [0.55, 0.3, 0.15]}, 'structured_pomdp': {'matrices': {'A': [[0.6, 0.22, 0.05], [0.3, 0.62, 0.25], [0.1, 0.16, 0.7]], 'B': [[[0.83, 0.45, 0.39], [0.11, 0.41, 0.37], [0.06, 0.14, 0.24]], [[0.25, 0.18, 0.03], [0.53, 0.41, 0.36], [0.22, 0.41, 0.61]], [[0.6, 0.01, 0.01], [0.25, 0.2, 0.71], [0.15, 0.79, 0.28]]], 'C': [-2.6, 0.4, 2.2], 'D': [0.72, 0.19, 0.09], 'E': [0.55, 0.3, 0.15]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.6, 0.22, 0.05], [0.3, 0.62, 0.25], [0.1, 0.16, 0.7]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.72, 0.19, 0.09]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.6, 0.22, 0.05], [0.3, 0.62, 0.25], [0.1, 0.16, 0.7]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.72, 0.19, 0.09]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=10', 'equations': "# Generative model for Accountable-Cofounder Escalation:\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with s in {s0=unchecked assumption, s1=accountable challenge engaged, s2=shared-consequence commitment},\n# o in {o0=stake-free agreement or avoidance, o1=trusted objection raised, o2=shared decision with stakes},\n# u in {u0=ask the agent, u1=consult an accountable counterpart, u2=bind a counterpart into the outcome}.\n# A[o, s] = P(o | s) is the noisy readout of accountability status; B[u, s', s] = P(s' | s, u).\n# 1. Prediction of next state and observation under action u:\n#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).\n# 2. Bayesian belief update after observing o_t following action u_{t-1}:\n#    q(s_t) propto A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})\n#    (equivalently q(s_t) propto A[o_t, :] * B[u_{t-1}] q(s_{t-1}) elementwise).\n# 3. Pragmatic value (expected utility) of action u:\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -2.6 q(o0 | u) + 0.4 q(o1 | u) + 2.2 q(o2 | u), with C = (-2.6, 0.4, 2.2).\n# 4. Epistemic value (expected state information gain) of action u:\n#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).\n# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):\n#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0,\n#    with E = (0.55, 0.30, 0.15).\n# Worked one-step values at the initial prior D = (0.72, 0.19, 0.09):\n#    u0: EU=-0.733, IG=0.130, neg-EFE=-0.603, q(pi)=0.000\n#    u1: EU= 0.189, IG=0.205, neg-EFE= 0.393, q(pi)=0.992\n#    u2: EU=-0.095, IG=0.231, neg-EFE= 0.136, q(pi)=0.008\n# The pragmatic term rewards shared decisions with stakes and penalizes stake-free agreement;\n# the epistemic term rewards outcomes that separate avoidance, challenge, and shared commitment.\n# Over the 21x21 belief simplex u1 has the highest mean IG (0.207) and is IG-optimal in 103/231\n# grid beliefs (u2 98, u0 30); u2 is slightly more informative than u1 at the skeptical prior D\n# (0.231 vs 0.205) because it separates stalled, converted, and eroded outcomes, but u1 wins at\n# D on pragmatic EU. u0 is never EFE-optimal anywhere on the simplex (0/231) and is a foil.\n# Action selection: u_t ~ q(pi = u). At high belief in s0 or s2 the policy selects u1 (consult);\n# at high belief in s1 it selects u2 (bind). On seed 0 the rollout is [1,2,1,1,1,2,1,2,1,2]\n# (counts [0,6,4], max share 0.600), with switches driven by observations rather than fixed cycling.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 10)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Accountable-Cofounder Escalation'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Accountable-Cofounder Escalation')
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
