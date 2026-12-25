#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Conversational Offline Marketplace\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Conversational Offline Marketplace\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.74, 0.28, 0.18], [0.21, 0.58, 0.24], [0.05, 0.14, 0.58]]
    B_data = [[[0.86, 0.32000000000000006, 0.7], [0.42, 0.18, 0.14], [0.34, 0.26, 0.38]], [[0.1, 0.6000000000000001, 0.24], [0.42, 0.54, 0.32], [0.48, 0.54, 0.24]], [[0.04, 0.08000000000000002, 0.06], [0.16, 0.28, 0.54], [0.18, 0.2, 0.38]]]
    C_data = [-1.9, 0.45, 2.2]
    D_data = [0.78, 0.16, 0.06]
    E_data = [0.44, 0.34, 0.22]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Conversational Offline Marketplace', 'model_name': 'Conversational Offline Marketplace', 'description': 'An AI procurement agent acting for a customer chooses whether to require formal vendor onboarding (u[0]), contact vendors on their existing email/SMS/phone channels (u[1]), or coordinate a purchase (u[2]), while transaction progress with the offline vendor is hidden. State s[0] is offline unlisted supply whose prices and availability live in conversations, s[1] is a conversational quote in progress across channels, and s[2] is a coordinated offline purchase using the tools the vendor already has. Observations o[0] (unlisted or stalled response), o[1] (quote and availability gathered), and o[2] (purchase completed with an offline vendor) are noisy because a slow vendor can look unwilling, a promising quote can still stall, and a completed purchase can look delayed during follow-up. Log-preference C=(-1.9, 0.45, 2.2) ranks a completed purchase above a gathered quote and both above a stall, D=(0.78, 0.16, 0.06) starts mostly unlisted because much of the economy never onboarded, and E=(0.44, 0.34, 0.22) reflects a habit of requiring formal onboarding. B is state-contingent: requiring onboarding (u[0]) keeps unlisted vendors stalled and degrades active conversations; contacting existing channels (u[1]) pulls unlisted supply into conversational quoting s[1], clarifies quotes, and reopens follow-up after a completed purchase; coordinating (u[2]) stalls from unlisted s[0], converts a quote s[1] into a completed purchase s[2] with follow-up risk, and sustains completion amid new-request resets from s[2]. The designed policy contacts vendors while supply is unlisted or a quote is incomplete, coordinates once a quote is credible, and returns to contacting after a stall or new request; u[0] is a deliberately dominated onboarding-incumbent foil that is never selected on the seed-0 rollout. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of offline-commerce adoption.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 14, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=unlisted, s[1]=quote in progress, s[2]=coordinated purchase', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=unlisted/stalled, o[1]=quote gathered, o[2]=purchase completed', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=require onboarding, u[1]=contact, u[2]=coordinate', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.74, 0.28, 0.18], [0.21, 0.58, 0.24], [0.05, 0.14, 0.58]], 'B': [[[0.86, 0.32000000000000006, 0.7], [0.42, 0.18, 0.14], [0.34, 0.26, 0.38]], [[0.1, 0.6000000000000001, 0.24], [0.42, 0.54, 0.32], [0.48, 0.54, 0.24]], [[0.04, 0.08000000000000002, 0.06], [0.16, 0.28, 0.54], [0.18, 0.2, 0.38]]], 'C': [-1.9, 0.45, 2.2], 'D': [0.78, 0.16, 0.06], 'E': [0.44, 0.34, 0.22]}, 'structured_pomdp': {'matrices': {'A': [[0.74, 0.28, 0.18], [0.21, 0.58, 0.24], [0.05, 0.14, 0.58]], 'B': [[[0.86, 0.42, 0.34], [0.1, 0.42, 0.48], [0.04, 0.16, 0.18]], [[0.32, 0.18, 0.26], [0.6, 0.54, 0.54], [0.08, 0.28, 0.2]], [[0.7, 0.14, 0.38], [0.24, 0.32, 0.24], [0.06, 0.54, 0.38]]], 'C': [-1.9, 0.45, 2.2], 'D': [0.78, 0.16, 0.06], 'E': [0.44, 0.34, 0.22]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=unlisted, s[1]=quote in progress, s[2]=coordinated purchase', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=unlisted/stalled, o[1]=quote gathered, o[2]=purchase completed', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=require onboarding, u[1]=contact, u[2]=coordinate', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=unlisted, s[1]=quote in progress, s[2]=coordinated purchase'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=unlisted/stalled, o[1]=quote gathered, o[2]=purchase completed'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=require onboarding, u[1]=contact, u[2]=coordinate'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=14', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction from current belief q(s):\n#    q(s') = B[u] q(s)          for u in {onboarding u0, contact u1, coordinate u2}\n#    q(o)  = A q(s')\n#\n# 2. Bayesian belief update after observing o_t following action u_{t-1}:\n#    q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})\n#    equivalently q(s_t) = sigma(log A[o_t, :] + log(B[u_{t-1}] q(s_{t-1}))).\n#\n# 3. Pragmatic value with C = (-1.90, 0.45, 2.20):\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -1.90 q(o0 | u) + 0.45 q(o1 | u) + 2.20 q(o2 | u).\n#\n# 4. Epistemic value, expected state information gain:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 convention) and policy posterior:\n#    neg-EFE(u) = EU(u) + IG(u),\n#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)),  with E = (0.44, 0.34, 0.22),  u_t ~ q(pi).\n#\n# Worked one-step calculation at the initial prior D = (0.78, 0.16, 0.06), gamma = 16\n# (deterministic from the committed matrices, before the first observation):\n#   action    | q(s')                 | q(o)                   | EU     | IG    | neg-EFE | q(pi=u)\n#   u0 onb.   | (0.758, 0.174, 0.068) | (0.622, 0.276, 0.101) | -0.834 | 0.121 | -0.713  | 0.000\n#   u1 contact| (0.294, 0.587, 0.119) | (0.403, 0.431, 0.166) | -0.207 | 0.150 | -0.057  | 0.995\n#   u2 coord. | (0.591, 0.253, 0.156) | (0.536, 0.308, 0.155) | -0.538 | 0.182 | -0.357  | 0.005\n# Prior-predictive expected preference sum_o (A D)_o C[o] = -0.869.\n#\n# Interpretation: contacting vendors on existing channels is EFE-optimal over\n# unlisted/missing-quote beliefs (105 of 231 grid cells; at s0 EU=-0.279, IG=0.138),\n# while coordinating the purchase is EFE-optimal over gathered-quote and completed\n# beliefs (126 of 231 cells; at s1 EU=0.406, IG=0.171 and at s2 EU=-0.052, IG=0.221).\n# Coordinating is the IG-maximal action across most of the simplex (225 of 231 grid\n# beliefs; contacting 2, onboarding 4); contacting is only slightly more informative\n# at the pure unlisted corner (IG 0.138 versus 0.129 at s0). Requiring onboarding\n# u0 is never EFE- or EU-optimal on the grid and is a deliberately dominated foil.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 14)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Conversational Offline Marketplace'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Conversational Offline Marketplace')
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
