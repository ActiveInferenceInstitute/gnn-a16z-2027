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
    A_data = [[0.58, 0.3, 0.06], [0.36, 0.52, 0.26], [0.06, 0.18, 0.68]]
    B_data = [[[0.42000000000000004, 0.5800000000000001, 0.8], [0.22, 0.12, 0.2], [0.06, 0.06, 0.04]], [[0.48000000000000004, 0.3400000000000001, 0.14], [0.52, 0.36, 0.46], [0.38, 0.26, 0.18]], [[0.10000000000000002, 0.08000000000000002, 0.06], [0.26, 0.52, 0.34], [0.56, 0.68, 0.78]]]
    C_data = [-2.3, -0.15, 2.2]
    D_data = [0.58, 0.28, 0.14]
    E_data = [0.34, 0.42, 0.24]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Cost-Down Learning Curve', 'model_name': 'Cost-Down Learning Curve', 'description': "A hardware program lead chooses the next industrialization move in a cost-down program: pilot a small batch (u0), commit production volume (u1), or verticalize and automate (u2). Hidden states are s0 early-and-expensive with an unproven learning rate, s1 learning-rate-proven volume scaling, and s2 a mature low-cost equilibrium. Observations are noisy cost-trajectory readouts where o0 signals high cost pressure, o1 an emerging cost decline, and o2 a low-cost equilibrium; o1 is deliberately ambiguous because supplier or product-mix effects can mimic a decline at s0 and pricing noise can produce o1 at s2. Preferences C = (-2.30, -0.15, 2.20) rank o2 above o1 above o0; prior D = (0.58, 0.28, 0.14) starts mostly early-and-expensive, and habit E = (0.34, 0.42, 0.24) tilts toward committing volume. Transitions encode the essay's asymmetry: a cheap pilot proves the learning rate from s0, repeated pilots without volume commitment erode scaling and mature equilibrium, volume commitment carries s1 into s2 while failing expensively if locked into an unproven design at s0, and automation resolves the cost floor at s2 while premature automation strands capital at s0. This is an illustrative 3x3x3 categorical POMDP, not an empirical cost model or forecast for any hardware category.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=early/expensive unproven learning rate, s[1]=learning rate proven/volume scaling, s[2]=mature low-cost equilibrium', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three cost-down regimes', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=high cost pressure, o[1]=ambiguous emerging decline, o[2]=low-cost equilibrium', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=pilot small batch, u[1]=commit production volume, u[2]=verticalize and automate', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.58, 0.3, 0.06], [0.36, 0.52, 0.26], [0.06, 0.18, 0.68]], 'B': [[[0.42000000000000004, 0.5800000000000001, 0.8], [0.22, 0.12, 0.2], [0.06, 0.06, 0.04]], [[0.48000000000000004, 0.3400000000000001, 0.14], [0.52, 0.36, 0.46], [0.38, 0.26, 0.18]], [[0.10000000000000002, 0.08000000000000002, 0.06], [0.26, 0.52, 0.34], [0.56, 0.68, 0.78]]], 'C': [-2.3, -0.15, 2.2], 'D': [0.58, 0.28, 0.14], 'E': [0.34, 0.42, 0.24]}, 'structured_pomdp': {'matrices': {'A': [[0.58, 0.3, 0.06], [0.36, 0.52, 0.26], [0.06, 0.18, 0.68]], 'B': [[[0.42, 0.22, 0.06], [0.48, 0.52, 0.38], [0.1, 0.26, 0.56]], [[0.58, 0.12, 0.06], [0.34, 0.36, 0.26], [0.08, 0.52, 0.68]], [[0.8, 0.2, 0.04], [0.14, 0.46, 0.18], [0.06, 0.34, 0.78]]], 'C': [-2.3, -0.15, 2.2], 'D': [0.58, 0.28, 0.14], 'E': [0.34, 0.42, 0.24]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=early/expensive unproven learning rate, s[1]=learning rate proven/volume scaling, s[2]=mature low-cost equilibrium', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three cost-down regimes', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=high cost pressure, o[1]=ambiguous emerging decline, o[2]=low-cost equilibrium', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=pilot small batch, u[1]=commit production volume, u[2]=verticalize and automate', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief: s[0]=early/expensive unproven learning rate, s[1]=learning rate proven/volume scaling, s[2]=mature low-cost equilibrium'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three cost-down regimes'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=high cost pressure, o[1]=ambiguous emerging decline, o[2]=low-cost equilibrium'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=pilot small batch, u[1]=commit production volume, u[2]=verticalize and automate'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model over the cost-down program:\n#   s_t in {s0 early/expensive, s1 learning rate proven and scaling, s2 mature low cost}\n#   o_t in {o0 high cost pressure, o1 ambiguous emerging decline, o2 low-cost equilibrium}\n#   u_t in {u0 pilot small batch, u1 commit volume, u2 verticalize and automate}\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o | s) (rows o, columns s) and\n# B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction under action u:\n#    q(s' | u) = B[u] q(s),  q(o | u) = A q(s' | u) = sum_{s'} A[o, s'] q(s' | u).\n#    B makes the pilot a cheap proof step out of s0 but erodes scale when repeated\n#    without volume commitment, volume commitment the scaling engine from s1, and\n#    automation the consolidation lever at s2, with premature commitment or\n#    automation locking capital in s0 and a visible o1 decline requiring\n#    confirmation because A lets s0/s1/s2 all emit it.\n#\n# 2. Bayesian belief update after observing o_t (having taken u_{t-1}):\n#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )\n#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).\n#    An o1 readout could be a transient supplier or mix effect, so o0 or o2\n#    readouts are needed to move belief decisively between s0, s1, and s2.\n#\n# 3. Pragmatic term, expected utility of cost-down progress with C substituted:\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -2.30 q(o0 | u) - 0.15 q(o1 | u) + 2.20 q(o2 | u).\n#    High cost pressure is penalized; genuinely low unit cost dominates the payoff.\n#\n# 4. Epistemic term, expected state information gain about the learning stage:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log( A[o, s'] / q(o | u) ),\n#    with 0 log 0 = 0. The ambiguous o1 readout makes distinguishing proven\n#    scaling from an early cost artifact and from mature pricing informative.\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):\n#    neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.\n#    With precision gamma = 16, habit E = (0.34, 0.42, 0.24), and u_t sampled\n#    from the policy posterior:\n#    q(pi = u) ∝ E[u] exp( 16 * neg-EFE(u) ).\n#\n# The structure is designed so a strong s0 belief favors piloting (u0), a strong\n# s1 belief favors committing volume (u1), and a strong s2 belief favors\n# automation (u2); the pilot's optimal region is narrow and the mixed prior with\n# its volume-commitment habit favors u1 or u2 early. Exact t=0/t=1 worked values\n# are generated from these committed parameters in evidence/worked_examples/M01.json\n# and the manuscript table, not hand-copied here.", 'source_file': 'model.gnn.md'}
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
