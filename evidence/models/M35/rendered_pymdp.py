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
    A_data = [[0.84, 0.28, 0.08], [0.11, 0.65, 0.26], [0.05, 0.07, 0.66]]
    B_data = [[[0.82, 0.26, 0.64], [0.44, 0.12, 0.04], [0.3, 0.1, 0.14]], [[0.13, 0.6, 0.27], [0.4, 0.6, 0.2], [0.49, 0.44, 0.58]], [[0.05, 0.14, 0.09], [0.16, 0.28, 0.76], [0.21, 0.46, 0.28]]]
    C_data = [-2.0, 0.9, 2.7]
    D_data = [0.77, 0.17, 0.06]
    E_data = [0.64, 0.26, 0.1]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Hiring-Manager Honeypot', 'model_name': 'Hiring-Manager Honeypot', 'description': 'An illustrative 3x3x3 categorical POMDP of the public-hiring-manager thesis in “2027 will be the year of ‘DMing the hiring manager’”, where a hiring manager chooses how to show up to attract top talent. Hidden state s is the attention funnel: the role is unseen behind a conventional job description (s0), the hiring manager has become a public honeypot drawing attention on socials (s1), or upside-down hiring is underway through direct DMs and conversations (s2). Observations o are noisy readouts of AI slop and silence (o0), top-talent attention (o1), and a direct DM from a top candidate (o2); public posts draw slop alongside attention (A[o0|s1]=0.28) and unseen postings can show vanity attention (A[o1|s0]=0.11). Actions u are publishing a conventional JD (u0), becoming the public honeypot on socials (u1), and running upside-down hiring through DMs, group chats, and threads (u2); C=(-2.0, 0.9, 2.7) ranks o0 < o1 < o2 with attention itself positively valued, D=(0.77, 0.17, 0.06) starts mostly unseen, and E=(0.64, 0.26, 0.10) reflects the conventional JD habit. Public honeypot reach converts to direct DMs, repeated DM hiring without replenishing attention erodes conversations back to attention, and conventional JD publishing keeps or regresses the funnel toward slop and silence; this is illustrative, not an empirical forecast of hiring outcomes.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 16, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.84, 0.28, 0.08], [0.11, 0.65, 0.26], [0.05, 0.07, 0.66]], 'B': [[[0.82, 0.26, 0.64], [0.44, 0.12, 0.04], [0.3, 0.1, 0.14]], [[0.13, 0.6, 0.27], [0.4, 0.6, 0.2], [0.49, 0.44, 0.58]], [[0.05, 0.14, 0.09], [0.16, 0.28, 0.76], [0.21, 0.46, 0.28]]], 'C': [-2.0, 0.9, 2.7], 'D': [0.77, 0.17, 0.06], 'E': [0.64, 0.26, 0.1]}, 'structured_pomdp': {'matrices': {'A': [[0.84, 0.28, 0.08], [0.11, 0.65, 0.26], [0.05, 0.07, 0.66]], 'B': [[[0.82, 0.44, 0.3], [0.13, 0.4, 0.49], [0.05, 0.16, 0.21]], [[0.26, 0.12, 0.1], [0.6, 0.6, 0.44], [0.14, 0.28, 0.46]], [[0.64, 0.04, 0.14], [0.27, 0.2, 0.58], [0.09, 0.76, 0.28]]], 'C': [-2.0, 0.9, 2.7], 'D': [0.77, 0.17, 0.06], 'E': [0.64, 0.26, 0.1]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=16', 'equations': "# Generative model for Hiring-Manager Honeypot:\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).\n# 1. Prediction of next state and observation under action u:\n#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).\n# 2. Bayesian belief update after observing o_t following action u_{t-1}:\n#    q(s_t) propto A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).\n# 3. Pragmatic value (expected utility) of action u:\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -2.00 q(o0 | u) +0.90 q(o1 | u) +2.70 q(o2 | u), with C = (-2.00, 0.90, 2.70).\n# 4. Epistemic value (expected state information gain) of action u:\n#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).\n# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):\n#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0,\n#    with E = (0.64, 0.26, 0.10).\n#\n# Publishing a conventional JD (u0) is the legacy process habit: it keeps the role unseen from\n# s0 (0.82), submerges honeypot attention from s1 (0.44 to s0), and pulls conversations back\n# toward process/attention from s2 (0.30 s0, 0.49 s1). Becoming the public honeypot (u1) turns\n# an unseen role into attention (0.60 to s1 from s0), sustains attention (0.60 s1 from s1),\n# and replenishes public presence from conversations (0.46 s2, 0.44 s1 from s2). Upside-down\n# DM hiring (u2) converts honeypot attention into direct DMs (0.76 to s2 from s1, 0.20 s1,\n# 0.04 s0), fails cold\n# from s0 (0.64 s0), and erodes conversations back to attention when repeated without fresh\n# reach (0.58 s1 from s2). Public posts draw slop alongside attention (A[o0|s1]=0.28) and\n# unseen postings show vanity attention (A[o1|s0]=0.11).\n#\n# Exact t=0 policy values and t=1 belief updates are generated from these committed matrices\n# in evidence/worked_examples/M35.json and the manuscript worked-example table; they\n# are not hand-copied here.", 'source_file': 'model.gnn.md'}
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
