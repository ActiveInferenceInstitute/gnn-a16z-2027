#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Traction-First Seed Screen\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Traction-First Seed Screen\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.58, 0.03, 0.14], [0.24, 0.94, 0.16], [0.18, 0.03, 0.7]]
    B_data = [[[0.8200000000000001, 0.3, 0.62], [0.53, 0.15, 0.01], [0.35, 0.08, 0.17]], [[0.10000000000000002, 0.5, 0.27], [0.33, 0.43, 0.19], [0.45, 0.62, 0.67]], [[0.08000000000000002, 0.2, 0.11], [0.14, 0.42, 0.8], [0.2, 0.3, 0.16]]]
    C_data = [-2.5, 0.6, 2.4]
    D_data = [0.76, 0.17, 0.07]
    E_data = [0.62, 0.24, 0.14]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Traction-First Seed Screen', 'model_name': 'Traction-First Seed Screen', 'description': 'An illustrative 3x3x3 categorical POMDP of the traction-first screening thesis in "Revenue is the new pre-seed", where a seed investor\'s screening agent chooses how to evaluate a company at the first screen. Hidden state s is the basis of the screening relationship: an unverified proxy match built on name, school, last employer, or warm introduction (s0), verified traction measured from billing, bank, cap table, and product usage (s1), or a traction-backed commitment to a meeting or early check (s2); observations o are noisy readouts of proxy signals only (o0), verified traction numbers (o1), and a traction-backed meeting or check (o2). Actions u are screening on proxies (u0, an illustrative dominated foil), verifying traction numbers (u1), and committing to a meeting or early check (u2). C=(-2.5, 0.6, 2.4) orders o0 < o1 < o2, while D=(0.76, 0.17, 0.07) starts mostly on the unverified proxy state with meaningful uncertainty, reflecting today\'s name-, school-, employer-, and intro-driven screen. Because a company cannot be measured without reading its systems, the screening agent must infer whether the relationship is proxy-based, traction-verified, or committed: verifying traction is the most informative action and is selected under early uncertainty, committing converts verified traction into a traction-backed meeting, and re-verifying sustains commitment when repeated commitment would erode it. The seed-0 rollout uses verification (u1) nine times and commitment (u2) five times (max share 0.643) as proxy and traction readouts revise belief, while proxy screening (u0) is never EFE-optimal over the belief simplex and stays as the legacy foil. This is an illustrative model, not an empirical forecasting model or an investment model.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 14, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.58, 0.03, 0.14], [0.24, 0.94, 0.16], [0.18, 0.03, 0.7]], 'B': [[[0.8200000000000001, 0.3, 0.62], [0.53, 0.15, 0.01], [0.35, 0.08, 0.17]], [[0.10000000000000002, 0.5, 0.27], [0.33, 0.43, 0.19], [0.45, 0.62, 0.67]], [[0.08000000000000002, 0.2, 0.11], [0.14, 0.42, 0.8], [0.2, 0.3, 0.16]]], 'C': [-2.5, 0.6, 2.4], 'D': [0.76, 0.17, 0.07], 'E': [0.62, 0.24, 0.14]}, 'structured_pomdp': {'matrices': {'A': [[0.58, 0.03, 0.14], [0.24, 0.94, 0.16], [0.18, 0.03, 0.7]], 'B': [[[0.82, 0.53, 0.35], [0.1, 0.33, 0.45], [0.08, 0.14, 0.2]], [[0.3, 0.15, 0.08], [0.5, 0.43, 0.62], [0.2, 0.42, 0.3]], [[0.62, 0.01, 0.17], [0.27, 0.19, 0.67], [0.11, 0.8, 0.16]]], 'C': [-2.5, 0.6, 2.4], 'D': [0.76, 0.17, 0.07], 'E': [0.62, 0.24, 0.14]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=14', 'equations': "# Generative model for Traction-First Seed Screen:\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with s in {s0=unverified proxy match, s1=verified traction, s2=traction-backed commitment},\n# o in {o0=proxy signals only, o1=verified traction numbers, o2=traction-backed meeting or check},\n# u in {u0=screen on proxies, u1=verify traction numbers, u2=commit to a meeting or early check}.\n# A[o, s] = P(o | s) is the noisy readout of screening basis; B[u, s', s] = P(s' | s, u).\n# 1. Prediction of next state and observation under action u:\n#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).\n# 2. Bayesian belief update after observing o_t following action u_{t-1}:\n#    q(s_t) propto A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})\n#    (equivalently q(s_t) propto A[o_t, :] * B[u_{t-1}] q(s_{t-1}) elementwise).\n# 3. Pragmatic value (expected utility) of action u:\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -2.5 q(o0 | u) + 0.6 q(o1 | u) + 2.4 q(o2 | u), with C = (-2.5, 0.6, 2.4).\n# 4. Epistemic value (expected state information gain) of action u:\n#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).\n# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):\n#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0,\n#    with E = (0.62, 0.24, 0.14).\n# Worked one-step values at the initial prior D = (0.76, 0.17, 0.07):\n#    u0: EU=-0.412, IG=0.215, neg-EFE=-0.197, q(pi)=0.000\n#    u1: EU= 0.401, IG=0.398, neg-EFE= 0.799, q(pi)=0.999\n#    u2: EU= 0.065, IG=0.344, neg-EFE= 0.409, q(pi)=0.001\n# The pragmatic term rewards traction-backed meetings or checks (o2) and verified numbers\n# (o1) while penalizing proxy-only signals (o0); the epistemic term rewards outcomes that\n# separate proxy, verified-traction, and committed states. Over the 21x21 belief simplex u1\n# has the highest mean IG (0.397) and is IG-optimal in 186/231 grid beliefs (u2 41, u0 4);\n# at pure s2 u0 has slightly higher IG (0.386 vs 0.374) but is pragmatically dominated. u0 is\n# never EFE-optimal anywhere on the simplex (0/231) and is a deliberate legacy foil.\n# Action selection: u_t ~ q(pi = u). At high belief in s0 or s2 the policy selects u1 (verify\n# traction); at high belief in s1 it selects u2 (commit). On seed 0 the rollout is\n# [1,1,1,2,1,1,1,2,1,2,2,1,2,1] (counts [0,9,5], max share 0.643), with switches driven by\n# noisy proxy and traction observations rather than fixed cycling.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 14)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Traction-First Seed Screen'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Traction-First Seed Screen')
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
