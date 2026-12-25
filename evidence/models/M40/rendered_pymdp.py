#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Agentic Marketplace Mechanism\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Agentic Marketplace Mechanism\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.68, 0.22, 0.13], [0.27, 0.58, 0.24], [0.05, 0.2, 0.63]]
    B_data = [[[0.30000000000000004, 0.86, 0.68], [0.14, 0.6200000000000001, 0.16], [0.5, 0.5599999999999999, 0.54]], [[0.6000000000000001, 0.1, 0.28], [0.72, 0.30000000000000004, 0.3], [0.38, 0.33999999999999997, 0.2]], [[0.10000000000000002, 0.04, 0.04], [0.14, 0.08000000000000002, 0.54], [0.12, 0.09999999999999998, 0.26]]]
    C_data = [-2.0, 0.35, 2.2]
    D_data = [0.7200000000000001, 0.19000000000000003, 0.09000000000000001]
    E_data = [0.42, 0.3, 0.28]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Agentic Marketplace Mechanism', 'model_name': 'Agentic Marketplace Mechanism', 'description': "A two-sided marketplace platform designer chooses whether to treat agents like human users (u[0]), block or restrict agents (u[1]), or design an agent-native mechanism (u[2]), while the true quality of the market's agent channel is hidden. State s[0] is a legacy or blocked agent channel with thin interfaces, s[1] is a rich interface without shared offer visibility, and s[2] is an agent-native mechanism in which buyer and seller agents negotiate with rich context and shared offers. Observations o[0] (strained agent interaction), o[1] (partial agent fit), and o[2] (well-run agent market) are noisy because friction can look like agent misbehavior, a richer interface can still lack the shared offer board, and an experimental mechanism can churn into strained or partial states. Log-preference C=(-2.0, 0.35, 2.2) ranks a well-run agent market above partial fit and both above strain, D=(0.72, 0.19, 0.09) starts mostly legacy while allowing some interface work, and E=(0.42, 0.30, 0.28) leans toward human-style treatment and blocking. B is state-contingent: treating agents as humans opens a partial interface from legacy s[0] and consolidates s[1] but erodes a native mechanism s[2], designing native mostly stalls from legacy s[0], adds shared offer visibility from partial fit s[1] toward s[2], and sustains s[2] through experimental churn that returns part of the market to legacy/partial states, while blocking (u[1]) preserves or pushes the platform back to legacy s[0]. The designed policy uses human-style treatment to escape legacy and build partial fit, then shifts to agent-native mechanism design once partial fit is believed; blocking remains a deliberately dominated incumbent containment foil that is never selected on the seed-0 rollout. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of agentic marketplace design.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 15, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=legacy/blocked, s[1]=rich interface, s[2]=agent-native', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=strained, o[1]=partial fit, o[2]=well-run market', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=treat as humans, u[1]=block, u[2]=design native', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.68, 0.22, 0.13], [0.27, 0.58, 0.24], [0.05, 0.2, 0.63]], 'B': [[[0.30000000000000004, 0.86, 0.68], [0.14, 0.6200000000000001, 0.16], [0.5, 0.5599999999999999, 0.54]], [[0.6000000000000001, 0.1, 0.28], [0.72, 0.30000000000000004, 0.3], [0.38, 0.33999999999999997, 0.2]], [[0.10000000000000002, 0.04, 0.04], [0.14, 0.08000000000000002, 0.54], [0.12, 0.09999999999999998, 0.26]]], 'C': [-2.0, 0.35, 2.2], 'D': [0.7200000000000001, 0.19000000000000003, 0.09000000000000001], 'E': [0.42, 0.3, 0.28]}, 'structured_pomdp': {'matrices': {'A': [[0.68, 0.22, 0.13], [0.27, 0.58, 0.24], [0.05, 0.2, 0.63]], 'B': [[[0.3, 0.14, 0.5], [0.6, 0.72, 0.38], [0.1, 0.14, 0.12]], [[0.86, 0.62, 0.56], [0.1, 0.3, 0.34], [0.04, 0.08, 0.1]], [[0.68, 0.16, 0.54], [0.28, 0.3, 0.2], [0.04, 0.54, 0.26]]], 'C': [-2.0, 0.35, 2.2], 'D': [0.72, 0.19, 0.09], 'E': [0.42, 0.3, 0.28]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.72, 0.19, 0.09]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=legacy/blocked, s[1]=rich interface, s[2]=agent-native', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=strained, o[1]=partial fit, o[2]=well-run market', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=treat as humans, u[1]=block, u[2]=design native', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.72, 0.19, 0.09]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=legacy/blocked, s[1]=rich interface, s[2]=agent-native'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=strained, o[1]=partial fit, o[2]=well-run market'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=treat as humans, u[1]=block, u[2]=design native'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=15', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction from current belief q(s):\n#    q(s') = B[u] q(s)          for u in {humans u0, block u1, native u2}\n#    q(o)  = A q(s')\n#\n# 2. Bayesian belief update after observing o_t following action u_{t-1}:\n#    q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})\n#    equivalently q(s_t) = sigma(log A[o_t, :] + log(B[u_{t-1}] q(s_{t-1}))).\n#\n# 3. Pragmatic value with C = (-2.00, 0.35, 2.20):\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -2.00 q(o0 | u) + 0.35 q(o1 | u) + 2.20 q(o2 | u).\n#\n# 4. Epistemic value, expected state information gain:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 convention) and policy posterior:\n#    neg-EFE(u) = EU(u) + IG(u),\n#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)),  with E = (0.42, 0.30, 0.28),  u_t ~ q(pi).\n#\n# Worked one-step calculation at the initial prior D = (0.72, 0.19, 0.09), gamma = 16\n# (deterministic from the committed matrices, before the first observation):\n#   action   | q(s')                 | q(o)                   | EU     | IG    | neg-EFE | q(pi=u)\n#   u0 human | (0.288, 0.603, 0.109) | (0.342, 0.454, 0.204) | -0.078 | 0.146 |  0.068  | 0.994\n#   u1 block | (0.787, 0.160, 0.053) | (0.577, 0.318, 0.105) | -0.813 | 0.112 | -0.701  | 0.000\n#   u2 nativ | (0.569, 0.277, 0.155) | (0.468, 0.351, 0.181) | -0.414 | 0.190 | -0.224  | 0.006\n# Prior-predictive expected preference sum_o (A D)_o C[o] = -0.684.\n#\n# Interpretation: treating agents as humans is the diagnostic opening move from\n# legacy beliefs (EFE-optimal in 97 of 231 grid cells; at s0 EU=-0.104, IG=0.145),\n# while designing agent-native mechanisms is EFE-optimal across partial/native\n# beliefs (134 of 231 cells; at s1 EU=0.529, IG=0.178) and is the IG-maximal action\n# in 225 of 231 cells (one-hot IG 0.223 at s2 versus 0.176 for human-style treatment\n# and 0.167 for blocking; 0.178 at s1 versus 0.114 and 0.154). Blocking u1 is never\n# EFE-, EU-, or IG-optimal anywhere on the grid and is a deliberately dominated\n# containment foil.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 15)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Agentic Marketplace Mechanism'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Agentic Marketplace Mechanism')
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
