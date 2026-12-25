#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Atoms-in-the-Loop Hardware Studio\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Atoms-in-the-Loop Hardware Studio\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    B_data = [[[0.3, 0.84, 0.87], [0.28, 0.05, 0.17], [0.2, 0.12, 0.03]], [[0.66, 0.14, 0.11], [0.2, 0.4, 0.45], [0.48, 0.34, 0.22]], [[0.04, 0.02, 0.02], [0.52, 0.55, 0.38], [0.32, 0.54, 0.75]]]
    C_data = [-1.2, 0.1, 1.1]
    D_data = [0.68, 0.25, 0.07]
    E_data = [0.38, 0.34, 0.28]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Atoms-in-the-Loop Hardware Studio', 'model_name': 'Atoms-in-the-Loop Hardware Studio', 'description': "A hardware studio engineering lead chooses where to invest the next iteration of the design-build-test-iterate loop: better simulation and world models (u0), a physical test pipeline that reads measurements back from atoms (u1), or codified process knowledge and manufacturing capacity (u2). The hidden state s is how tightly the loop is closed: s0 design decoupled from atoms with slow or absent physical feedback, s1 a partially closed loop where simulation and first builds return evidence, s2 a tight atoms-in-the-loop cycle that is fast and repeatable at scale. Observations o are noisy readouts of loop feedback - o0 lossy physical feedback, o1 partial loop closure, o2 tight physical feedback - and the true closure of the loop is never observed, so the lead must infer whether measurement data is actually flowing before paying for capacity. C prefers o2 to o1 to o0, so pragmatic value rewards a loop that is genuinely closed, while expected information gain rewards actions whose outcome discriminates partial from tight closure. B encodes the essay's asymmetry: from s0 simulation is the only cheap lever and it carries the studio into partial closure, whereas building test pipelines or codifying knowledge before there is instrumentation mostly burns budget in place; from s1 the test pipeline is what closes the loop, and at s2 codified process knowledge and supply capacity are what keep it tight. Over-relying on simulation once physical data exists is explicitly penalized, because pure digital iteration drifts away from the atoms. This is an illustrative 3x3x3 categorical POMDP formalizing the decision structure of the essay, not an empirical model of hardware engineering productivity.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 14, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=decoupled, s[1]=partially closed loop, s[2]=tight atoms-in-the-loop', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three loop states', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=lossy feedback, o[1]=partial closure, o[2]=tight physical feedback', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=simulation, u[1]=physical test pipeline, u[2]=codify process knowledge and supply', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.78, 0.11, 0.11], [0.11, 0.78, 0.11], [0.11, 0.11, 0.78]], 'B': [[[0.3, 0.84, 0.87], [0.28, 0.05, 0.17], [0.2, 0.12, 0.03]], [[0.66, 0.14, 0.11], [0.2, 0.4, 0.45], [0.48, 0.34, 0.22]], [[0.04, 0.02, 0.02], [0.52, 0.55, 0.38], [0.32, 0.54, 0.75]]], 'C': [-1.2, 0.1, 1.1], 'D': [0.68, 0.25, 0.07], 'E': [0.38, 0.34, 0.28]}, 'structured_pomdp': {'matrices': {'A': [[0.78, 0.11, 0.11], [0.11, 0.78, 0.11], [0.11, 0.11, 0.78]], 'B': [[[0.3, 0.28, 0.2], [0.66, 0.2, 0.48], [0.04, 0.52, 0.32]], [[0.84, 0.05, 0.12], [0.14, 0.4, 0.34], [0.02, 0.55, 0.54]], [[0.87, 0.17, 0.03], [0.11, 0.45, 0.22], [0.02, 0.38, 0.75]]], 'C': [-1.2, 0.1, 1.1], 'D': [0.68, 0.25, 0.07], 'E': [0.38, 0.34, 0.28]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=decoupled, s[1]=partially closed loop, s[2]=tight atoms-in-the-loop', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three loop states', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=lossy feedback, o[1]=partial closure, o[2]=tight physical feedback', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=simulation, u[1]=physical test pipeline, u[2]=codify process knowledge and supply', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=decoupled, s[1]=partially closed loop, s[2]=tight atoms-in-the-loop'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three loop states'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=lossy feedback, o[1]=partial closure, o[2]=tight physical feedback'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=simulation, u[1]=physical test pipeline, u[2]=codify process knowledge and supply'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=14', 'equations': "# Generative model over the hardware studio loop:\n#   s_t in {s0 decoupled from atoms, s1 partially closed loop, s2 tight cycle}\n#   o_t in {o0 lossy feedback, o1 partial closure, o2 tight physical feedback}\n#   u_t in {u0 simulation, u1 physical test pipeline, u2 codify knowledge/supply}\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o | s) and B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').\n#\n# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:\n#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).\n#    A physical measurement that arrives faster than expected raises belief on s2\n#    and redirects investment from simulation toward codification.\n#\n# 3. Pragmatic term, expected utility of a tighter loop:\n#    EU(u) = sum_o q(o | u) C[o] = -1.20 q(o0|u) + 0.10 q(o1|u) + 1.10 q(o2|u).\n#\n# 4. Epistemic term, expected state information gain about loop closure:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).\n#    Simulating while the loop is decoupled is informative because the outcome\n#    separates a studio that can close the loop digitally from one that cannot.\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):\n#    neg-EFE(u) = EU(u) + IG(u), and with gamma = 16\n#    q(pi = u) ∝ E[u] exp( gamma * neg-EFE(u) ),  u_t ~ q(pi).\n#\n# Reading: simulate while s0 is believed, invest in the physical test pipeline once\n# partial closure is believed, and codify process knowledge / supply capacity once\n# the loop is tight; the tight stage keeps a soft policy because testing and\n# codification remain close in expected free energy.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 14)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Atoms-in-the-Loop Hardware Studio'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Atoms-in-the-Loop Hardware Studio')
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
