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
    A_data = [[0.7, 0.24, 0.08], [0.25, 0.6, 0.26], [0.05, 0.16, 0.66]]
    B_data = [[[0.82, 0.22, 0.78], [0.48000000000000004, 0.16, 0.18], [0.54, 0.3, 0.46]], [[0.14, 0.64, 0.18], [0.42000000000000004, 0.64, 0.4], [0.34, 0.54, 0.22]], [[0.04, 0.14, 0.04], [0.10000000000000002, 0.2, 0.42], [0.12, 0.16, 0.32]]]
    C_data = [-1.8, 0.3, 2.0]
    D_data = [0.68, 0.27, 0.05]
    E_data = [0.4, 0.35, 0.25]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Tiny-Network Trust Filter', 'model_name': 'Tiny-Network Trust Filter', 'description': "A person, or a tiny-network product acting for them, chooses among expanding reach and broadcasting (u[0]), scrolling the global feed (u[1]), and sharing within a small trusted circle (u[2]), while the relationship context behind content is hidden. State s[0] is a stranger or broadcast context, s[1] is an ambiguous acquaintance context, and s[2] is a trusted-circle context of close friends who know the person's taste, history, and humor. Observations o[0] (attention-grabbing noise), o[1] (useful information), and o[2] (decisive trusted signal) are noisy because polished content can look useful without trust and a terse message from a close friend can look ordinary. Log-preference C=(-1.8, 0.30, 2.0) ranks a decisive trusted signal above useful information and both above noise, D=(0.68, 0.27, 0.05) starts mostly in stranger/acquaintance contexts after years of reach rewards, and E=(0.40, 0.35, 0.25) leans toward broadcast and feed scrolling. B is barbell-shaped rather than a smooth ladder: scrolling (u[1]) lifts stranger context s[0] into acquaintance s[1] and scatters a trusted circle back toward the middle, tiny-circle sharing (u[2]) consolidates trusted context s[2] from s[1] but often lets a trusted thread cool back toward stranger or acquaintance context when attention moves on, and broadcasting (u[0]) pulls any context toward stranger/broadcast s[0]. The designed policy scrolls while relationship context is stranger or ambiguous and switches to tiny-circle sharing once trusted context is believed; broadcasting is a deliberately dominated reach-maximizing incumbent foil that is never selected on the seed-0 rollout. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of social-product adoption.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=stranger, s[1]=acquaintance, s[2]=trusted circle', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=attention noise, o[1]=useful information, o[2]=decisive trusted signal', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=broadcast, u[1]=scroll, u[2]=tiny circle', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.7, 0.24, 0.08], [0.25, 0.6, 0.26], [0.05, 0.16, 0.66]], 'B': [[[0.82, 0.22, 0.78], [0.48000000000000004, 0.16, 0.18], [0.54, 0.3, 0.46]], [[0.14, 0.64, 0.18], [0.42000000000000004, 0.64, 0.4], [0.34, 0.54, 0.22]], [[0.04, 0.14, 0.04], [0.10000000000000002, 0.2, 0.42], [0.12, 0.16, 0.32]]], 'C': [-1.8, 0.3, 2.0], 'D': [0.68, 0.27, 0.05], 'E': [0.4, 0.35, 0.25]}, 'structured_pomdp': {'matrices': {'A': [[0.7, 0.24, 0.08], [0.25, 0.6, 0.26], [0.05, 0.16, 0.66]], 'B': [[[0.82, 0.48, 0.54], [0.14, 0.42, 0.34], [0.04, 0.1, 0.12]], [[0.22, 0.16, 0.3], [0.64, 0.64, 0.54], [0.14, 0.2, 0.16]], [[0.78, 0.18, 0.46], [0.18, 0.4, 0.22], [0.04, 0.42, 0.32]]], 'C': [-1.8, 0.3, 2.0], 'D': [0.68, 0.27, 0.05], 'E': [0.4, 0.35, 0.25]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=stranger, s[1]=acquaintance, s[2]=trusted circle', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=attention noise, o[1]=useful information, o[2]=decisive trusted signal', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=broadcast, u[1]=scroll, u[2]=tiny circle', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=stranger, s[1]=acquaintance, s[2]=trusted circle'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=attention noise, o[1]=useful information, o[2]=decisive trusted signal'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=broadcast, u[1]=scroll, u[2]=tiny circle'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction from current belief q(s):\n#    q(s') = B[u] q(s)          for u in {broadcast u0, scroll u1, tiny circle u2}\n#    q(o)  = A q(s')\n#\n# 2. Bayesian belief update after observing o_t following action u_{t-1}:\n#    q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})\n#    equivalently q(s_t) = sigma(log A[o_t, :] + log(B[u_{t-1}] q(s_{t-1}))).\n#\n# 3. Pragmatic value with C = (-1.80, 0.30, 2.00):\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -1.80 q(o0 | u) + 0.30 q(o1 | u) + 2.00 q(o2 | u).\n#\n# 4. Epistemic value, expected state information gain:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 convention) and policy posterior:\n#    neg-EFE(u) = EU(u) + IG(u),\n#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)),  with E = (0.40, 0.35, 0.25),  u_t ~ q(pi).\n#\n# Worked one-step calculation at the initial prior D = (0.68, 0.27, 0.05), gamma = 16\n# (deterministic from the committed matrices, before the first observation):\n#   action   | q(s')                 | q(o)                   | EU     | IG    | neg-EFE | q(pi=u)\n#   u0 broad | (0.714, 0.226, 0.060) | (0.559, 0.330, 0.112) | -0.684 | 0.140 | -0.544  | 0.000\n#   u1 scroll| (0.208, 0.635, 0.157) | (0.310, 0.474, 0.216) |  0.015 | 0.165 |  0.180  | 0.999\n#   u2 tiny  | (0.602, 0.241, 0.157) | (0.492, 0.336, 0.172) | -0.440 | 0.212 | -0.228  | 0.001\n# Prior-predictive expected preference sum_o (A D)_o C[o] = -0.657.\n#\n# Interpretation: scrolling the global feed is EFE-optimal over stranger/ambiguous\n# beliefs (135 of 231 grid cells; at s0 EU=-0.020, IG=0.160), while tiny-circle\n# sharing is EFE-optimal over trusted beliefs (96 of 231 cells; at s2 EU=-0.083,\n# IG=0.271 versus scroll EU=-0.088, IG=0.190). Tiny-circle sharing is the\n# IG-maximal action across most of the simplex (222 of 231 grid beliefs; scroll 9,\n# broadcast 0); scroll is only slightly more informative near the pure stranger\n# corner (IG 0.160 versus 0.112 at s0). Broadcasting u0 is never EFE-, EU-, or\n# IG-optimal on the grid and is a deliberately dominated incumbent foil.", 'source_file': 'model.gnn.md'}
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
