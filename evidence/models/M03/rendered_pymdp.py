#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Machine-Ergonomic Factory Retrofitter\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Machine-Ergonomic Factory Retrofitter\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.76, 0.12, 0.12], [0.12, 0.76, 0.12], [0.12, 0.12, 0.76]]
    B_data = [[[0.34, 0.85, 0.88], [0.27, 0.05, 0.14], [0.19, 0.11, 0.03]], [[0.63, 0.13, 0.1], [0.2, 0.42, 0.48], [0.46, 0.36, 0.19]], [[0.03, 0.02, 0.02], [0.53, 0.53, 0.38], [0.35, 0.53, 0.78]]]
    C_data = [-1.2, 0.08, 1.08]
    D_data = [0.75, 0.19, 0.06]
    E_data = [0.34, 0.4, 0.26]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Machine-Ergonomic Factory Retrofitter', 'model_name': 'Machine-Ergonomic Factory Retrofitter', 'description': "A factory operations lead chooses which retrofit lever to apply next: instrument the plant for machine-readable data collection (u0), redesign layouts and tools into human-machine teaming cells (u1), or encode production logic into the factory for model training and fleet management (u2). The hidden state s is the plant's machine-ergonomic readiness: s0 a human-ergonomic legacy plant, s1 an instrumented plant whose cells and technician workflows are being rebuilt for teaming, s2 a machine-ergonomic cellular plant. Observations o are noisy readiness readouts - o0 human-centric friction, o1 partial instrumentation and teaming, o2 machine-ergonomic readiness - so the lead must infer how much of the retrofit has actually landed before funding the next phase. C prefers o2 to o1 to o0, so pragmatic value rewards a plant that machines can actually work in, while expected information gain rewards instrumentation while the plant's data readiness is still uncertain. B encodes the sequencing argument of the essay: from s0 instrumentation is the lever that makes the plant legible, whereas redesigning cells or encoding production logic before data exists mostly leaves the plant as it was; teaming redesign is what carries an instrumented plant into a cellular machine-ergonomic state, and encoded production logic is what holds that state while fleet and training infrastructure mature. At s2 redesign still carries meaningful risk of disturbing working cells, so the mature policy keeps sampling it alongside teaming and instrumentation. This is an illustrative 3x3x3 categorical POMDP formalizing the retrofit decision structure of the essay, not an empirical factory model.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 16, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=legacy plant, s[1]=instrumented teaming plant, s[2]=machine-ergonomic cellular plant', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three readiness stages', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=human-centric friction, o[1]=partial instrumentation, o[2]=machine-ergonomic readiness', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=instrument, u[1]=redesign for teaming, u[2]=encode production logic', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.76, 0.12, 0.12], [0.12, 0.76, 0.12], [0.12, 0.12, 0.76]], 'B': [[[0.34, 0.85, 0.88], [0.27, 0.05, 0.14], [0.19, 0.11, 0.03]], [[0.63, 0.13, 0.1], [0.2, 0.42, 0.48], [0.46, 0.36, 0.19]], [[0.03, 0.02, 0.02], [0.53, 0.53, 0.38], [0.35, 0.53, 0.78]]], 'C': [-1.2, 0.08, 1.08], 'D': [0.75, 0.19, 0.06], 'E': [0.34, 0.4, 0.26]}, 'structured_pomdp': {'matrices': {'A': [[0.76, 0.12, 0.12], [0.12, 0.76, 0.12], [0.12, 0.12, 0.76]], 'B': [[[0.34, 0.27, 0.19], [0.63, 0.2, 0.46], [0.03, 0.53, 0.35]], [[0.85, 0.05, 0.11], [0.13, 0.42, 0.36], [0.02, 0.53, 0.53]], [[0.88, 0.14, 0.03], [0.1, 0.48, 0.19], [0.02, 0.38, 0.78]]], 'C': [-1.2, 0.08, 1.08], 'D': [0.75, 0.19, 0.06], 'E': [0.34, 0.4, 0.26]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=legacy plant, s[1]=instrumented teaming plant, s[2]=machine-ergonomic cellular plant', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three readiness stages', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=human-centric friction, o[1]=partial instrumentation, o[2]=machine-ergonomic readiness', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=instrument, u[1]=redesign for teaming, u[2]=encode production logic', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=legacy plant, s[1]=instrumented teaming plant, s[2]=machine-ergonomic cellular plant'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three readiness stages'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=human-centric friction, o[1]=partial instrumentation, o[2]=machine-ergonomic readiness'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=instrument, u[1]=redesign for teaming, u[2]=encode production logic'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=16', 'equations': "# Generative model over the factory retrofit:\n#   s_t in {s0 legacy plant, s1 instrumented teaming plant, s2 machine-ergonomic plant}\n#   o_t in {o0 human-centric friction, o1 partial instrumentation, o2 machine-ergonomic readiness}\n#   u_t in {u0 instrument, u1 redesign for teaming, u2 encode production logic}\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o | s) and B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s').\n#\n# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:\n#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).\n#    A technician-productivity readout that still looks human-centric pulls belief\n#    back toward s0 and delays the redesign and encoding phases.\n#\n# 3. Pragmatic term, expected utility of machine-ergonomic readiness:\n#    EU(u) = sum_o q(o | u) C[o] = -1.20 q(o0|u) + 0.08 q(o1|u) + 1.08 q(o2|u).\n#\n# 4. Epistemic term, expected state information gain about plant readiness:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).\n#    Instrumentation is informative in a legacy plant because its outcome reveals how\n#    much of the process is already machine-readable.\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):\n#    neg-EFE(u) = EU(u) + IG(u), and with gamma = 16\n#    q(pi = u) ∝ E[u] exp( gamma * neg-EFE(u) ),  u_t ~ q(pi).\n#\n# Reading: instrument while the plant looks legacy, redesign cells once data exists,\n# encode production logic once cells are cellular and teaming is established; at the\n# machine-ergonomic stage teaming redesign and encoding stay within a small margin,\n# so the retrofit policy keeps both levers in play.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 16)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Machine-Ergonomic Factory Retrofitter'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Machine-Ergonomic Factory Retrofitter')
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
