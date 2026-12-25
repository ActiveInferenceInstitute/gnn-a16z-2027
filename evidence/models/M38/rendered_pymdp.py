#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Imagine-to-Make Custom Product\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Imagine-to-Make Custom Product\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.72, 0.24, 0.14], [0.24, 0.66, 0.2], [0.04, 0.1, 0.66]]
    B_data = [[[0.84, 0.38, 0.66], [0.36, 0.1, 0.2], [0.7000000000000001, 0.26, 0.52]], [[0.12, 0.56, 0.28], [0.5, 0.84, 0.25], [0.22000000000000003, 0.58, 0.06]], [[0.04, 0.06, 0.06], [0.14, 0.06, 0.55], [0.08000000000000002, 0.16, 0.42]]]
    C_data = [-2.3, 0.4, 2.4]
    D_data = [0.7000000000000001, 0.21000000000000002, 0.09000000000000001]
    E_data = [0.46, 0.33, 0.21]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Imagine-to-Make Custom Product', 'model_name': 'Imagine-to-Make Custom Product', 'description': 'A shopper-creator decides whether to pick an in-stock mass-produced item (u[0]), visualize and customize a design with AI (u[1]), or order a custom make (u[2]), while the true state of the imagined product is hidden. State s[0] is a vague or generic product, s[1] is a refined custom design close to a buildable specification, and s[2] is a realized one-of-a-kind product that has been made and shipped. Observations o[0] (generic or stalled outcome), o[1] (fitting design preview), and o[2] (custom product delivered) are noisy because a preview can look right before production is feasible, an order can stall or misroute, and a delivered product can briefly look delayed. Log-preference C=(-2.3, 0.40, 2.4) rewards delivery most and generic outcomes least, D=(0.70, 0.21, 0.09) starts mostly vague while keeping some design progress uncertain, and E=(0.46, 0.33, 0.21) reflects a habit of buying in stock. B is state-contingent: customization (u[1]) turns a vague idea into a refined design, iterates on a refined design, and starts a fresh iteration after delivery; ordering (u[2]) converts a refined design into a realized product with remake resets, sustains delivery while returning part of the pipeline to vague/refined states for the next item, and mostly stalls from vague s[0]; picking in stock (u[0]) keeps the product generic. The designed policy customizes while design readiness is vague, orders once a refined preview is credible, and returns to customization after a stall or when a new iteration begins; u[0] is a deliberately dominated incumbent foil that is never selected on the seed-0 rollout. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of custom manufacturing adoption.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 10, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=vague, s[1]=refined design, s[2]=realized product', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=generic/stalled, o[1]=fitting preview, o[2]=custom delivered', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=in-stock, u[1]=customize, u[2]=order custom', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.72, 0.24, 0.14], [0.24, 0.66, 0.2], [0.04, 0.1, 0.66]], 'B': [[[0.84, 0.38, 0.66], [0.36, 0.1, 0.2], [0.7000000000000001, 0.26, 0.52]], [[0.12, 0.56, 0.28], [0.5, 0.84, 0.25], [0.22000000000000003, 0.58, 0.06]], [[0.04, 0.06, 0.06], [0.14, 0.06, 0.55], [0.08000000000000002, 0.16, 0.42]]], 'C': [-2.3, 0.4, 2.4], 'D': [0.7000000000000001, 0.21000000000000002, 0.09000000000000001], 'E': [0.46, 0.33, 0.21]}, 'structured_pomdp': {'matrices': {'A': [[0.72, 0.24, 0.14], [0.24, 0.66, 0.2], [0.04, 0.1, 0.66]], 'B': [[[0.84, 0.36, 0.7], [0.12, 0.5, 0.22], [0.04, 0.14, 0.08]], [[0.38, 0.1, 0.26], [0.56, 0.84, 0.58], [0.06, 0.06, 0.16]], [[0.66, 0.2, 0.52], [0.28, 0.25, 0.06], [0.06, 0.55, 0.42]]], 'C': [-2.3, 0.4, 2.4], 'D': [0.7, 0.21, 0.09], 'E': [0.46, 0.33, 0.21]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.7, 0.21, 0.09]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=vague, s[1]=refined design, s[2]=realized product', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=generic/stalled, o[1]=fitting preview, o[2]=custom delivered', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=in-stock, u[1]=customize, u[2]=order custom', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.7, 0.21, 0.09]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=vague, s[1]=refined design, s[2]=realized product'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=generic/stalled, o[1]=fitting preview, o[2]=custom delivered'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=in-stock, u[1]=customize, u[2]=order custom'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=10', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction from current belief q(s):\n#    q(s') = B[u] q(s)          for u in {in-stock u0, customize u1, order u2}\n#    q(o)  = A q(s')\n#\n# 2. Bayesian belief update after observing o_t following action u_{t-1}:\n#    q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})\n#    equivalently q(s_t) = sigma(log A[o_t, :] + log(B[u_{t-1}] q(s_{t-1}))).\n#\n# 3. Pragmatic value with C = (-2.30, 0.40, 2.40):\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -2.30 q(o0 | u) + 0.40 q(o1 | u) + 2.40 q(o2 | u).\n#\n# 4. Epistemic value, expected state information gain:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 convention) and policy posterior:\n#    neg-EFE(u) = EU(u) + IG(u),\n#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)),  with E = (0.46, 0.33, 0.21),  u_t ~ q(pi).\n#\n# Worked one-step calculation at the initial prior D = (0.70, 0.21, 0.09), gamma = 16\n# (deterministic from the committed matrices, before the first observation):\n#   action   | q(s')                 | q(o)                   | EU     | IG    | neg-EFE | q(pi=u)\n#   u0 stock | (0.727, 0.209, 0.065) | (0.582, 0.325, 0.093) | -0.987 | 0.153 | -0.834  | 0.000\n#   u1 cust. | (0.310, 0.621, 0.069) | (0.382, 0.498, 0.120) | -0.392 | 0.164 | -0.228  | 0.850\n#   u2 order | (0.551, 0.254, 0.195) | (0.485, 0.339, 0.176) | -0.556 | 0.249 | -0.308  | 0.150\n# Prior-predictive expected preference sum_o (A D)_o C[o] = -0.914.\n#\n# Interpretation: customization is the EFE-optimal entry action over vague design\n# beliefs (63 of 231 grid beliefs; IG=0.167 versus 0.162 for ordering at pure s0),\n# while ordering is EFE-optimal over refined/realized beliefs (168 of 231 grid beliefs)\n# and is the IG-maximal action across almost the whole simplex (230 of 231 grid\n# beliefs; IG=0.256 at s1 and 0.283 at s2). Because another order or variant can\n# re-enter the design pipeline, ordering and customizing sit within 0.066 neg-EFE at\n# one-hot s2 (policy 0.647 versus 0.353), making the post-delivery policy soft rather\n# than locked. In-stock u0 is never EFE-optimal and is a deliberately dominated foil.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 10)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Imagine-to-Make Custom Product'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Imagine-to-Make Custom Product')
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
