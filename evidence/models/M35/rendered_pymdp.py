#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Hiring-Manager Honeypot\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Hiring-Manager Honeypot\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.7200000000000001, 0.04, 0.1], [0.20000000000000004, 0.92, 0.2], [0.08000000000000002, 0.04, 0.7]]
    B_data = [[[0.82, 0.32, 0.66], [0.5, 0.13, 0.01], [0.37, 0.09, 0.14]], [[0.11, 0.52, 0.32], [0.36, 0.43, 0.16], [0.38, 0.6, 0.62]], [[0.07, 0.16, 0.02], [0.14, 0.44, 0.83], [0.25, 0.31, 0.24]]]
    C_data = [-2.3, 0.2, 2.6]
    D_data = [0.7400000000000001, 0.18000000000000002, 0.08000000000000002]
    E_data = [0.6, 0.28, 0.12]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Hiring-Manager Honeypot', 'model_name': 'Hiring-Manager Honeypot', 'description': 'An illustrative 3x3x3 categorical POMDP of the public-hiring-manager thesis in "2027 will be the year of “DMing the hiring manager"", where a hiring manager chooses how to show up to attract top talent. Hidden state s is the attention funnel: the role is unseen by top talent behind a conventional job description (s0), the hiring manager has become a public honeypot drawing attention on socials (s1), or upside-down hiring is underway through direct DMs and conversations (s2); observations o are noisy readouts of AI slop and silence (o0), top-talent attention (o1), and a direct DM from a top candidate (o2). Actions u are publishing a conventional JD (u0, an illustrative dominated foil), becoming the public honeypot on socials (u1), and running upside-down hiring through DMs, group chats, and threads (u2). C=(-2.3, 0.2, 2.6) orders o0 < o1 < o2, while D=(0.74, 0.18, 0.08) starts mostly unseen with meaningful uncertainty, reflecting companies writing JDs and updating careers pages while struggling to get top talent\'s attention. Because the funnel state is not directly observed and conventional applications are mostly AI slop, the hiring manager must infer whether the role is unseen, drawing attention, or in direct conversations: becoming the public honeypot has the highest mean information gain and is selected under early uncertainty, upside-down DM hiring converts inferred attention into direct candidate conversations, and public presence sustains those conversations when repeated DM outreach would erode them. On seed 0 the manager alternates between public honeypot presence (u1, 9 times) and upside-down DM hiring (u2, 7 times) with max share 0.562 as attention and DM signals shift belief; conventional JD publishing (u0) is never EFE-optimal over the belief simplex and remains the old-pipeline foil. This is an illustrative model, not an empirical forecast of hiring outcomes.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 16, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.7200000000000001, 0.04, 0.1], [0.20000000000000004, 0.92, 0.2], [0.08000000000000002, 0.04, 0.7]], 'B': [[[0.82, 0.32, 0.66], [0.5, 0.13, 0.01], [0.37, 0.09, 0.14]], [[0.11, 0.52, 0.32], [0.36, 0.43, 0.16], [0.38, 0.6, 0.62]], [[0.07, 0.16, 0.02], [0.14, 0.44, 0.83], [0.25, 0.31, 0.24]]], 'C': [-2.3, 0.2, 2.6], 'D': [0.7400000000000001, 0.18000000000000002, 0.08000000000000002], 'E': [0.6, 0.28, 0.12]}, 'structured_pomdp': {'matrices': {'A': [[0.72, 0.04, 0.1], [0.2, 0.92, 0.2], [0.08, 0.04, 0.7]], 'B': [[[0.82, 0.5, 0.37], [0.11, 0.36, 0.38], [0.07, 0.14, 0.25]], [[0.32, 0.13, 0.09], [0.52, 0.43, 0.6], [0.16, 0.44, 0.31]], [[0.66, 0.01, 0.14], [0.32, 0.16, 0.62], [0.02, 0.83, 0.24]]], 'C': [-2.3, 0.2, 2.6], 'D': [0.74, 0.18, 0.08], 'E': [0.6, 0.28, 0.12]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.72, 0.04, 0.1], [0.2, 0.92, 0.2], [0.08, 0.04, 0.7]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.74, 0.18, 0.08]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.72, 0.04, 0.1], [0.2, 0.92, 0.2], [0.08, 0.04, 0.7]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.74, 0.18, 0.08]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=16', 'equations': "# Generative model for Hiring-Manager Honeypot:\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with s in {s0=unseen by top talent, s1=honeypot attention, s2=upside-down hiring in progress},\n# o in {o0=AI slop and silence, o1=top-talent attention, o2=direct DM from a top candidate},\n# u in {u0=publish a conventional JD, u1=become the public honeypot, u2=run upside-down DM hiring}.\n# A[o, s] = P(o | s) is the noisy readout of the attention funnel; B[u, s', s] = P(s' | s, u).\n# 1. Prediction of next state and observation under action u:\n#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).\n# 2. Bayesian belief update after observing o_t following action u_{t-1}:\n#    q(s_t) propto A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})\n#    (equivalently q(s_t) propto A[o_t, :] * B[u_{t-1}] q(s_{t-1}) elementwise).\n# 3. Pragmatic value (expected utility) of action u:\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -2.3 q(o0 | u) + 0.2 q(o1 | u) + 2.6 q(o2 | u), with C = (-2.3, 0.2, 2.6).\n# 4. Epistemic value (expected state information gain) of action u:\n#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).\n# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):\n#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0,\n#    with E = (0.60, 0.28, 0.12).\n# Worked one-step values at the initial prior D = (0.74, 0.18, 0.08):\n#    u0: EU=-0.830, IG=0.278, neg-EFE=-0.552, q(pi)=0.000\n#    u1: EU= 0.086, IG=0.430, neg-EFE= 0.516, q(pi)=1.000\n#    u2: EU=-0.345, IG=0.406, neg-EFE= 0.061, q(pi)=0.000\n# The pragmatic term rewards a direct DM from a top candidate (o2) and penalizes AI slop and\n# silence (o0); the epistemic term rewards outcomes that separate unseen, attention, and\n# conversation states. Over the 21x21 belief simplex u1 has the highest mean IG (0.415) and is\n# IG-optimal in 103/231 grid beliefs (u2 78, u0 50); u0 has the highest IG at pure s2 (0.441)\n# because it spreads states, but it is pragmatically dominated. u0 is never EFE-optimal\n# anywhere on the simplex (0/231) and is a deliberate old-pipeline foil.\n# Action selection: u_t ~ q(pi = u). At high belief in s0 or s2 the policy selects u1 (public\n# honeypot); at high belief in s1 it selects u2 (upside-down DM hiring). On seed 0 the rollout\n# is [1,1,2,1,2,1,1,2,1,2,2,1,2,1,2,1] (counts [0,9,7], max share 0.562), switching as noisy\n# attention/DM observations revise belief rather than by fixed cycling.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 16)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Hiring-Manager Honeypot'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Hiring-Manager Honeypot')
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
