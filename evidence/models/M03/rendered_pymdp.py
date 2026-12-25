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
    A_data = [[0.8, 0.18, 0.08], [0.16, 0.64, 0.16], [0.04, 0.18, 0.76]]
    B_data = [[[0.4, 0.8, 0.84], [0.14, 0.08, 0.12], [0.1, 0.12, 0.06]], [[0.52, 0.15, 0.12], [0.58, 0.3, 0.56], [0.48, 0.44, 0.24]], [[0.08, 0.05, 0.04], [0.28, 0.62, 0.32], [0.42, 0.44, 0.7]]]
    C_data = [-1.7, 0.12, 1.45]
    D_data = [0.7200000000000001, 0.20000000000000004, 0.08000000000000002]
    E_data = [0.34, 0.4, 0.26]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Machine-Ergonomic Factory Retrofitter', 'model_name': 'Machine-Ergonomic Factory Retrofitter', 'description': "A factory operations lead chooses which retrofit lever to apply next: instrumenting the plant for machine-readable data collection (u0), redesigning layouts and tools into human-machine teaming cells (u1), or encoding production logic into the factory for model training and fleet management (u2). The hidden state is the plant's machine-ergonomic readiness: s0 a human-ergonomic legacy plant, s1 an instrumented plant whose cells and technician workflows are being rebuilt for teaming, and s2 a cellular, composable machine-ergonomic plant. Observations are noisy plant readouts - human-centric friction (o0), partial instrumentation and teaming (o1), or machine-ergonomic readiness (o2) - and sensor coverage can look good while process knowledge stays tacit, so readiness must be inferred. C = (-1.70, 0.12, 1.45) ranks o2 above o1 above o0, while B encodes the sequencing argument: instrumentation is what first makes a legacy plant legible (s0 to s1 0.52), teaming redesign is what turns an instrumented plant into a cellular machine-ergonomic one (s1 to s2 0.62), and encoded production logic holds readiness once cells exist (0.70 self-loop at s2); redesign at s2 carries real risk of disturbing working cells (slips to s1 0.44), and encoding or redesign before instrumentation mostly leaves the legacy plant unchanged. D = (0.72, 0.20, 0.08) starts mostly in the human-ergonomic legacy state because existing factories and tools were built around human operators, and E = (0.34, 0.40, 0.26) mildly favors the human-machine teaming story. The intended policy is a minimal horizon-1 Active Inference policy that instruments while the plant looks legacy, redesigns cells once instrumentation is believed, and encodes production logic once cellular teaming is believed. This is an illustrative 3x3x3 categorical POMDP formalizing the retrofit decision structure of the essay, not an empirical factory model.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 16, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=legacy plant, s[1]=instrumented teaming plant, s[2]=machine-ergonomic cellular plant', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three readiness stages', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=human-centric friction, o[1]=partial instrumentation, o[2]=machine-ergonomic readiness', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=instrument, u[1]=redesign for teaming, u[2]=encode production logic', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.8, 0.18, 0.08], [0.16, 0.64, 0.16], [0.04, 0.18, 0.76]], 'B': [[[0.4, 0.8, 0.84], [0.14, 0.08, 0.12], [0.1, 0.12, 0.06]], [[0.52, 0.15, 0.12], [0.58, 0.3, 0.56], [0.48, 0.44, 0.24]], [[0.08, 0.05, 0.04], [0.28, 0.62, 0.32], [0.42, 0.44, 0.7]]], 'C': [-1.7, 0.12, 1.45], 'D': [0.7200000000000001, 0.20000000000000004, 0.08000000000000002], 'E': [0.34, 0.4, 0.26]}, 'structured_pomdp': {'matrices': {'A': [[0.8, 0.18, 0.08], [0.16, 0.64, 0.16], [0.04, 0.18, 0.76]], 'B': [[[0.4, 0.14, 0.1], [0.52, 0.58, 0.48], [0.08, 0.28, 0.42]], [[0.8, 0.08, 0.12], [0.15, 0.3, 0.44], [0.05, 0.62, 0.44]], [[0.84, 0.12, 0.06], [0.12, 0.56, 0.24], [0.04, 0.32, 0.7]]], 'C': [-1.7, 0.12, 1.45], 'D': [0.72, 0.2, 0.08], 'E': [0.34, 0.4, 0.26]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.72, 0.2, 0.08]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=legacy plant, s[1]=instrumented teaming plant, s[2]=machine-ergonomic cellular plant', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three readiness stages', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=human-centric friction, o[1]=partial instrumentation, o[2]=machine-ergonomic readiness', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=instrument, u[1]=redesign for teaming, u[2]=encode production logic', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.72, 0.2, 0.08]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=legacy plant, s[1]=instrumented teaming plant, s[2]=machine-ergonomic cellular plant'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three readiness stages'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=human-centric friction, o[1]=partial instrumentation, o[2]=machine-ergonomic readiness'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=instrument, u[1]=redesign for teaming, u[2]=encode production logic'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=16', 'equations': "# Generative model over the factory retrofit:\n#   s_t in {s0 legacy plant, s1 instrumented teaming plant, s2 machine-ergonomic plant}\n#   o_t in {o0 human-centric friction, o1 partial instrumentation, o2 machine-ergonomic readiness}\n#   u_t in {u0 instrument, u1 redesign for teaming, u2 encode production logic}\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o | s) (rows o, columns s) and\n# B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s'), where A[o, :] gives\n#    P(o | s') and every column of A sums to 1.\n#\n# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:\n#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )\n#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).\n#    A technician-productivity readout that still looks human-centric pulls belief\n#    back toward s0 and delays redesign and encoding.\n#\n# 3. Pragmatic term, expected utility of machine-ergonomic readiness, with C substituted:\n#    EU(u) = sum_o q(o | u) C[o] = -1.70 q(o0|u) + 0.12 q(o1|u) + 1.45 q(o2|u).\n#\n# 4. Epistemic term, expected state information gain about plant readiness:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ),\n#    with 0 log 0 = 0. Teaming redesign is the most frequent IG-maximal action\n#    (142 of 231 simplex points) because its outcome separates a merely wired\n#    plant from one whose cells and process knowledge actually changed.\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):\n#    neg-EFE(u) = EU(u) + IG(u), and with precision gamma = 16\n#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), E = (0.34, 0.40, 0.26), u_t ~ q(pi).\n#\n# Worked t=0 check at the seed-0 first observation o0 and posterior\n# q0 = sigma(log A[o0,:] + log D) = (0.9314, 0.0582, 0.0103):\n#   action   q(s'|u)                q(o|u)                EU      IG     neg-EFE  q(pi=u)\n#   u0       (0.382, 0.523, 0.095)  (0.407, 0.411, 0.182)  -0.379  0.273  -0.107   1.000\n#   u1       (0.751, 0.162, 0.087)  (0.637, 0.238, 0.125)  -0.872  0.231  -0.642   0.000\n#   u2       (0.790, 0.147, 0.063)  (0.663, 0.230, 0.106)  -0.947  0.197  -0.750   0.000\n# The policy chooses instrumentation u0 at t=0 because it is both EU-best and\n# IG-best from the legacy corner.\n#\n# Reading: instrument (u0) while s0 is believed, redesign for teaming (u1) while\n# s1 dominates, and encode production logic (u2) while s2 dominates. On a 21x21\n# simplex grid the EFE-optimal counts are u0=82, u1=83, u2=66 (of 231), and the\n# IG-maximal counts are u0=16, u1=142, u2=73. Pure-state margins are sharp:\n# p(u0|s0)=1.000, p(u1|s1)=0.994, p(u2|s2)=0.956; at pure s2 teaming redesign\n# still has the highest raw IG (0.281) but encoded logic wins on EU (0.620 vs 0.294).", 'source_file': 'model.gnn.md'}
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
