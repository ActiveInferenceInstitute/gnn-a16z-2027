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
    A_data = [[0.8, 0.12, 0.04], [0.15, 0.76, 0.14], [0.05, 0.12, 0.82]]
    B_data = [[[0.38, 0.76, 0.84], [0.46, 0.08, 0.14], [0.3, 0.08, 0.06]], [[0.56, 0.2, 0.13], [0.4, 0.46, 0.42], [0.48, 0.36, 0.3]], [[0.06, 0.04, 0.03], [0.14, 0.46, 0.44], [0.22, 0.56, 0.64]]]
    C_data = [-2.0, 0.14, 1.65]
    D_data = [0.62, 0.26, 0.12]
    E_data = [0.36, 0.36, 0.28]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Cost-Down Learning Curve', 'model_name': 'Cost-Down Learning Curve', 'description': "A hardware program lead chooses each step among piloting a small batch (u0), committing production volume (u1), and verticalizing plus automating production (u2) to drive unit cost down. The hidden state is the program's position on the cost-down curve: s0 is early and expensive with an unproven learning rate, s1 has a proven learning rate and is scaling with committed volume, and s2 is a mature low-cost equilibrium. The lead sees only noisy cost-trajectory readouts - high cost pressure (o0), an emerging cost decline (o1), or a low-cost equilibrium (o2) - and an apparent decline can be a transient supplier or mix effect, so the state must be inferred before capital is committed. C = (-2.00, 0.14, 1.65) ranks o2 above o1 above o0, while B encodes the essay's asymmetry: piloting is the cheap way to prove a learning rate from s0, committing volume converts a proven rate into scaling and has a real chance to hold s2, and verticalizing/automating resolves the remaining cost floor best once mature; premature commitment or automation mostly strands the program in s0. D = (0.62, 0.26, 0.12) starts mostly early but leaves meaningful uncertainty about whether learning is already proven, and E = (0.36, 0.36, 0.28) mildly favors the two volume-side levers. The design intent is a minimal horizon-1 Active Inference policy that pilots while s0 dominates, commits volume while s1 dominates, and automates while s2 dominates, switching as cost readouts change the belief rather than on a fixed schedule. This is an illustrative 3x3x3 categorical POMDP formalizing the decision structure of the essay, not an empirical cost model or a forecast for any hardware category.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=early/expensive, s[1]=proven and scaling, s[2]=mature low cost', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three stages', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=high cost pressure, o[1]=emerging decline, o[2]=low-cost equilibrium', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=pilot small batch, u[1]=commit volume, u[2]=verticalize/automate', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.8, 0.12, 0.04], [0.15, 0.76, 0.14], [0.05, 0.12, 0.82]], 'B': [[[0.38, 0.76, 0.84], [0.46, 0.08, 0.14], [0.3, 0.08, 0.06]], [[0.56, 0.2, 0.13], [0.4, 0.46, 0.42], [0.48, 0.36, 0.3]], [[0.06, 0.04, 0.03], [0.14, 0.46, 0.44], [0.22, 0.56, 0.64]]], 'C': [-2.0, 0.14, 1.65], 'D': [0.62, 0.26, 0.12], 'E': [0.36, 0.36, 0.28]}, 'structured_pomdp': {'matrices': {'A': [[0.8, 0.12, 0.04], [0.15, 0.76, 0.14], [0.05, 0.12, 0.82]], 'B': [[[0.38, 0.46, 0.3], [0.56, 0.4, 0.48], [0.06, 0.14, 0.22]], [[0.76, 0.08, 0.08], [0.2, 0.46, 0.36], [0.04, 0.46, 0.56]], [[0.84, 0.14, 0.06], [0.13, 0.42, 0.3], [0.03, 0.44, 0.64]]], 'C': [-2.0, 0.14, 1.65], 'D': [0.62, 0.26, 0.12], 'E': [0.36, 0.36, 0.28]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=early/expensive, s[1]=proven and scaling, s[2]=mature low cost', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three stages', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=high cost pressure, o[1]=emerging decline, o[2]=low-cost equilibrium', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=pilot small batch, u[1]=commit volume, u[2]=verticalize/automate', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Belief over s[0]=early/expensive, s[1]=proven and scaling, s[2]=mature low cost'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Predicted next-state belief over the same three stages'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=high cost pressure, o[1]=emerging decline, o[2]=low-cost equilibrium'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=pilot small batch, u[1]=commit volume, u[2]=verticalize/automate'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model over the cost-down program:\n#   s_t in {s0 early/expensive, s1 proven and scaling, s2 mature low cost}\n#   o_t in {o0 high cost pressure, o1 emerging decline, o2 low-cost equilibrium}\n#   u_t in {u0 pilot, u1 commit volume, u2 verticalize/automate}\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o | s) (rows o, columns s) and\n# B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction: q(s') = B[u] q(s) and q(o | u) = A q(s'), where the row A[o, :]\n#    gives P(o | s') over hidden states and q(o0 | u) is the predicted\n#    high-cost-pressure probability for action u.\n#\n# 2. Bayesian belief update after observing o_t, having taken u_{t-1}:\n#    q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) )\n#    equivalently q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).\n#    A surprising o0 after a pilot pulls belief back toward s0 and delays further\n#    volume commitment until the decline is re-confirmed.\n#\n# 3. Pragmatic term, expected utility of lower unit cost, with C substituted:\n#    EU(u) = sum_o q(o | u) C[o] = -2.00 q(o0|u) + 0.14 q(o1|u) + 1.65 q(o2|u).\n#\n# 4. Epistemic term, expected state information gain about the learning stage:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ),\n#    with 0 log 0 = 0. The pilot is IG-maximal at pure s0 (0.319 vs 0.235 and\n#    0.175), where its cheap outcome separates an unproven from a proven rate.\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 sign convention):\n#    neg-EFE(u) = EU(u) + IG(u), and with precision gamma = 16\n#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), E = (0.36, 0.36, 0.28), u_t ~ q(pi).\n#\n# Worked t=0 check at the seed-0 first observation o1 and posterior\n# q0 = sigma(log A[o1,:] + log D) = (0.3025, 0.6428, 0.0547):\n#   action   q(s'|u)                q(o|u)                EU      IG     neg-EFE  q(pi=u)\n#   u0       (0.427, 0.453, 0.120)  (0.401, 0.425, 0.174)  -0.455  0.380  -0.075   0.000\n#   u1       (0.286, 0.376, 0.338)  (0.287, 0.376, 0.337)   0.034  0.456   0.490   0.864\n#   u2       (0.347, 0.326, 0.327)  (0.330, 0.345, 0.325)  -0.076  0.466   0.390   0.136\n# The policy chooses u1 at t=0 because its expected utility advantage outweighs\n# u2's small information-gain lead; at pure s0, u0 is both EU-best and IG-best.\n#\n# Reading: pilot (u0) while s0 is believed, commit volume (u1) while s1 dominates,\n# and verticalize/automate (u2) while s2 dominates. On a 21x21 simplex grid the\n# EFE-optimal counts are u0=35, u1=125, u2=71 (of 231), and the IG-maximal counts\n# are u0=45, u1=64, u2=122: automation is the most frequent information source\n# across mixed beliefs, while the pilot is the early-stage learner. Policy\n# margins are sharp at pure s0 (p(u0)=1.000) and moderate at s1/s2\n# (p(u1)=0.807, p(u2)=0.775), so switching follows the inferred stage.", 'source_file': 'model.gnn.md'}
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
