#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Pre-Intent Proactive Commerce\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Pre-Intent Proactive Commerce\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.7, 0.2, 0.08], [0.25, 0.62, 0.18], [0.05, 0.18, 0.74]]
    B_data = [[[0.43000000000000005, 0.65, 0.7200000000000001], [0.12, 0.12, 0.38], [0.1, 0.15, 0.08]], [[0.47000000000000003, 0.27, 0.20000000000000004], [0.72, 0.3, 0.32], [0.35, 0.4, 0.14]], [[0.10000000000000002, 0.08, 0.08000000000000002], [0.16, 0.58, 0.3], [0.55, 0.45, 0.78]]]
    C_data = [-1.8, 0.25, 2.5]
    D_data = [0.64, 0.24, 0.12]
    E_data = [0.42, 0.34, 0.24]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Pre-Intent Proactive Commerce', 'model_name': 'Pre-Intent Proactive Commerce', 'description': 'A proactive shopping agent acting for a person chooses whether to wait for an explicit request (u[0]), suggest a product from device signals (u[1]), or buy proactively from an inferred need (u[2]), while the sufficiency of its context is hidden. State s[0] is under-informed context, s[1] is signal-rich but ambiguous need, and s[2] is an inferred need confirmed by converging device evidence. Observations o[0] (mismatched or uncertain need), o[1] (plausible product suggestion), and o[2] (well-matched proactive purchase) are noisy because device signals can be sparse, stale, or consistent with several products, and an explicit request itself is a strong context signal. Log-preference C=(-1.8, 0.25, 2.5) ranks a matched proactive purchase above a plausible suggestion and both above a mismatch, D=(0.64, 0.24, 0.12) starts mostly under-informed while allowing some context, and E=(0.42, 0.34, 0.24) mildly favors waiting and suggesting. B gives each action a genuine niche: waiting from s[0] lets an explicit request arrive and establish signal-rich context s[1] (while waiting elsewhere mostly preserves context without buying), suggesting converts ambiguous s[1] toward confirmed s[2] but can stall from sparse s[0], and buying converts confirmed s[2] into matched purchase while mismatching on thin or merely plausible context. The designed policy waits in under-informed beliefs, suggests in the ambiguous middle, and buys once context is confirmed; all three actions are EFE-optimal somewhere on the belief simplex and all three appear on the seed-0 rollout. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of proactive-commerce adoption.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=under-informed, s[1]=ambiguous, s[2]=confirmed need', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=mismatched/uncertain, o[1]=plausible suggestion, o[2]=matched purchase', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=wait, u[1]=suggest, u[2]=buy proactively', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.7, 0.2, 0.08], [0.25, 0.62, 0.18], [0.05, 0.18, 0.74]], 'B': [[[0.43000000000000005, 0.65, 0.7200000000000001], [0.12, 0.12, 0.38], [0.1, 0.15, 0.08]], [[0.47000000000000003, 0.27, 0.20000000000000004], [0.72, 0.3, 0.32], [0.35, 0.4, 0.14]], [[0.10000000000000002, 0.08, 0.08000000000000002], [0.16, 0.58, 0.3], [0.55, 0.45, 0.78]]], 'C': [-1.8, 0.25, 2.5], 'D': [0.64, 0.24, 0.12], 'E': [0.42, 0.34, 0.24]}, 'structured_pomdp': {'matrices': {'A': [[0.7, 0.2, 0.08], [0.25, 0.62, 0.18], [0.05, 0.18, 0.74]], 'B': [[[0.43, 0.12, 0.1], [0.47, 0.72, 0.35], [0.1, 0.16, 0.55]], [[0.65, 0.12, 0.15], [0.27, 0.3, 0.4], [0.08, 0.58, 0.45]], [[0.72, 0.38, 0.08], [0.2, 0.32, 0.14], [0.08, 0.3, 0.78]]], 'C': [-1.8, 0.25, 2.5], 'D': [0.64, 0.24, 0.12], 'E': [0.42, 0.34, 0.24]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=under-informed, s[1]=ambiguous, s[2]=confirmed need', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=mismatched/uncertain, o[1]=plausible suggestion, o[2]=matched purchase', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=wait, u[1]=suggest, u[2]=buy proactively', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=under-informed, s[1]=ambiguous, s[2]=confirmed need'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=mismatched/uncertain, o[1]=plausible suggestion, o[2]=matched purchase'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=wait, u[1]=suggest, u[2]=buy proactively'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction from current belief q(s):\n#    q(s') = B[u] q(s)          for u in {wait u0, suggest u1, buy u2}\n#    q(o)  = A q(s')\n#\n# 2. Bayesian belief update after observing o_t following action u_{t-1}:\n#    q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})\n#    equivalently q(s_t) = sigma(log A[o_t, :] + log(B[u_{t-1}] q(s_{t-1}))).\n#\n# 3. Pragmatic value with C = (-1.80, 0.25, 2.50):\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -1.80 q(o0 | u) + 0.25 q(o1 | u) + 2.50 q(o2 | u).\n#\n# 4. Epistemic value, expected state information gain:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 convention) and policy posterior:\n#    neg-EFE(u) = EU(u) + IG(u),\n#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)),  with E = (0.42, 0.34, 0.24),  u_t ~ q(pi).\n#\n# Worked one-step calculation at the initial prior D = (0.64, 0.24, 0.12), gamma = 16\n# (deterministic from the committed matrices, before the first observation):\n#   action    | q(s')                 | q(o)                   | EU     | IG    | neg-EFE | q(pi=u)\n#   u0 wait   | (0.316, 0.516, 0.168) | (0.338, 0.429, 0.233) |  0.082 | 0.232 |  0.314  | 0.638\n#   u1 sug.   | (0.463, 0.293, 0.244) | (0.402, 0.341, 0.257) |  0.003 | 0.286 |  0.290  | 0.348\n#   u2 buy    | (0.562, 0.222, 0.217) | (0.455, 0.317, 0.228) | -0.168 | 0.276 |  0.108  | 0.013\n# Prior-predictive expected preference sum_o (A D)_o C[o] = -0.417.\n#\n# Interpretation: all three levers are active in the 21x21 belief grid: waiting is\n# EFE-optimal in the under-informed corner (53 of 231 cells; at s0 EU=-0.171, IG=0.210),\n# suggesting is EFE-optimal across the ambiguous middle (105 of 231 cells; at s1\n# EU=0.960, IG=0.237), and buying is EFE-optimal over confirmed beliefs (73 of 231\n# cells; at s2 EU=1.314, IG=0.168). Buying has higher one-step IG than suggesting at\n# pure s1 (0.296 vs 0.237) but risks mismatch and has far lower EU there; suggesting\n# is IG-maximal on 69/231 grid beliefs and buying on 160/231.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Pre-Intent Proactive Commerce'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Pre-Intent Proactive Commerce')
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
