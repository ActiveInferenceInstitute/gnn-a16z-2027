#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Cost-Down Learning Curve\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Cost-Down Learning Curve\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.78, 0.11, 0.11], [0.11, 0.78, 0.11], [0.11, 0.11, 0.78]]
    B_data = [[[0.32, 0.86, 0.88], [0.26, 0.05, 0.15], [0.18, 0.1, 0.03]], [[0.65, 0.12, 0.1], [0.2, 0.37, 0.47], [0.45, 0.34, 0.2]], [[0.03, 0.02, 0.02], [0.54, 0.58, 0.38], [0.37, 0.56, 0.77]]]
    C_data = [-1.28, 0.02, 1.01]
    D_data = [0.79, 0.16, 0.05]
    E_data = [0.36, 0.36, 0.28]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Cost-Down Learning Curve', 'model_name': 'Cost-Down Learning Curve', 'description': "A hardware program lead decides at each step whether to pilot a small batch (u0), commit production volume (u1), or verticalize and automate (u2) to drive unit cost down. The hidden state s is the program's position on the cost-down learning curve: s0 early and expensive with an unproven learning rate, s1 learning rate proven and volume scaling, s2 mature low-cost equilibrium. Observations o are noisy cost-trajectory readouts - o0 high cost pressure, o1 emerging cost decline, o2 scaled low-cost equilibrium - and the stage itself is never observed, so the lead must infer whether a cost decline is real before spending capital. C prefers o2 to o1 to o0, so pragmatic value rewards genuinely low unit cost, while expected state information gain rewards actions whose outcome separates the stages, which keeps piloting attractive while the learning rate is still uncertain. B encodes the essay's asymmetry: a pilot from s0 usually proves the learning rate and carries the program into volume scaling, whereas committing volume or automating before that proof mostly locks the program into its current expensive configuration, and once production is at scale the pilot becomes low-value while automation is what resolves the remaining cost floor. At maturity the three levers sit within a small expected-free-energy margin, so commit-volume retains real probability there and the policy stays soft instead of freezing on one action. This is an illustrative 3x3x3 categorical POMDP formalizing the decision structure of the essay, not an empirical cost model or a forecast for any hardware category.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=early/expensive, s[1]=proven and scaling, s[2]=mature low cost', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three stages', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=high cost pressure, o[1]=emerging decline, o[2]=low-cost equilibrium', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=pilot, u[1]=commit volume, u[2]=verticalize/automate', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.78, 0.11, 0.11], [0.11, 0.78, 0.11], [0.11, 0.11, 0.78]], 'B': [[[0.32, 0.86, 0.88], [0.26, 0.05, 0.15], [0.18, 0.1, 0.03]], [[0.65, 0.12, 0.1], [0.2, 0.37, 0.47], [0.45, 0.34, 0.2]], [[0.03, 0.02, 0.02], [0.54, 0.58, 0.38], [0.37, 0.56, 0.77]]], 'C': [-1.28, 0.02, 1.01], 'D': [0.79, 0.16, 0.05], 'E': [0.36, 0.36, 0.28]}, 'structured_pomdp': {'matrices': {'A': [[0.78, 0.11, 0.11], [0.11, 0.78, 0.11], [0.11, 0.11, 0.78]], 'B': [[[0.32, 0.26, 0.18], [0.65, 0.2, 0.45], [0.03, 0.54, 0.37]], [[0.86, 0.05, 0.1], [0.12, 0.37, 0.34], [0.02, 0.58, 0.56]], [[0.88, 0.15, 0.03], [0.1, 0.47, 0.2], [0.02, 0.38, 0.77]]], 'C': [-1.28, 0.02, 1.01], 'D': [0.79, 0.16, 0.05], 'E': [0.36, 0.36, 0.28]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=early/expensive, s[1]=proven and scaling, s[2]=mature low cost', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three stages', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=high cost pressure, o[1]=emerging decline, o[2]=low-cost equilibrium', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=pilot, u[1]=commit volume, u[2]=verticalize/automate', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=early/expensive, s[1]=proven and scaling, s[2]=mature low cost'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three stages'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=high cost pressure, o[1]=emerging decline, o[2]=low-cost equilibrium'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=pilot, u[1]=commit volume, u[2]=verticalize/automate'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model over the cost-down program:\n#   s_t in {s0 early/expensive, s1 proven and scaling, s2 mature low cost}\n#   o_t in {o0 high cost pressure, o1 emerging decline, o2 low-cost equilibrium}\n#   u_t in {u0 pilot, u1 commit volume, u2 verticalize/automate}\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o | s) and B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s'), where q(o0|u) is the\n#    predicted cost-pressure probability of action u.\n#\n# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:\n#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).\n#    A surprising o0 after a pilot pulls belief back toward s0 and suppresses\n#    further volume commitment until the decline is re-confirmed.\n#\n# 3. Pragmatic term, expected utility of lower unit cost:\n#    EU(u) = sum_o q(o | u) C[o] = -1.28 q(o0|u) + 0.02 q(o1|u) + 1.01 q(o2|u).\n#\n# 4. Epistemic term, expected state information gain about the learning stage:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ),\n#    largest for actions whose outcome is still uncertain between stages - the\n#    pilot while the learning rate is unproven.\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):\n#    neg-EFE(u) = EU(u) + IG(u), and with precision gamma = 16\n#    q(pi = u) ∝ E[u] exp( gamma * neg-EFE(u) ),  u_t ~ q(pi).\n#\n# Reading: pilot while s0 is plausible because it both proves the learning rate\n# (epistemic) and is the action most likely to leave s0; commit volume once s1\n# dominates the belief; at s2 verticalizing resolves the cost floor while\n# commit-volume stays within a small margin, so the mature policy is soft.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Cost-Down Learning Curve'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Cost-Down Learning Curve')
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
