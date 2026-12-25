#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Experience-Seeking Consumer Choice\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Experience-Seeking Consumer Choice\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.74, 0.22, 0.18], [0.21, 0.6, 0.24], [0.05, 0.18, 0.58]]
    B_data = [[[0.84, 0.36, 0.56], [0.4, 0.16, 0.14], [0.3, 0.16, 0.32]], [[0.12, 0.56, 0.38], [0.46, 0.68, 0.3], [0.52, 0.7, 0.24]], [[0.04, 0.08, 0.06], [0.14, 0.16, 0.56], [0.18, 0.14, 0.44]]]
    C_data = [-1.8, 0.35, 2.2]
    D_data = [0.76, 0.18, 0.06]
    E_data = [0.4, 0.35, 0.25]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Experience-Seeking Consumer Choice', 'model_name': 'Experience-Seeking Consumer Choice', 'description': 'An attention-allocating consumer chooses between efficient utility work (u[0]), a solo AI experience (u[1]), and inviting friends to co-create a shared AI experience (u[2]), while the depth of the current experience is hidden. Hidden state s[0] is a shallow single-player or utilitarian session, s[1] is a responsive solo experience that adapts to choices and remembers prior interactions, and s[2] is a shared immersive experience in which friends co-create and persist. Observations o[0] (flat or utilitarian outcome), o[1] (engaging adaptive experience), and o[2] (shared story worth remembering) are noisy readouts because a responsive solo session can still look flat and a shared session can return an ambiguous signal. Log-preference C=(-1.8, 0.35, 2.2) values shared stories most and flat utility least, prior D=(0.76, 0.18, 0.06) starts shallow while allowing some responsiveness or social depth, and habit E=(0.40, 0.35, 0.25) leans toward utility and solo use. B is state-contingent: solo engagement (u[1]) moves a shallow session toward responsive solo play and slips a shared session back toward solo, inviting friends (u[2]) converts a responsive solo session into a shared one and sustains it with lapses back to shallow or solo, and efficient utility (u[0]) keeps or drags the session shallow. The designed policy probes with solo engagement while s[0] is plausible, shifts to inviting friends once responsive or shared depth is believed, and returns to solo after a flat signal or social lapse; u[0] is a deliberately dominated incumbent outcomemaxxing foil that is never selected on the seed-0 rollout. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of consumer entertainment demand.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=shallow, s[1]=responsive solo, s[2]=shared immersive', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=flat/utilitarian, o[1]=engaging adaptive, o[2]=shared story', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=use utility, u[1]=engage solo, u[2]=invite friends', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.74, 0.22, 0.18], [0.21, 0.6, 0.24], [0.05, 0.18, 0.58]], 'B': [[[0.84, 0.36, 0.56], [0.4, 0.16, 0.14], [0.3, 0.16, 0.32]], [[0.12, 0.56, 0.38], [0.46, 0.68, 0.3], [0.52, 0.7, 0.24]], [[0.04, 0.08, 0.06], [0.14, 0.16, 0.56], [0.18, 0.14, 0.44]]], 'C': [-1.8, 0.35, 2.2], 'D': [0.76, 0.18, 0.06], 'E': [0.4, 0.35, 0.25]}, 'structured_pomdp': {'matrices': {'A': [[0.74, 0.22, 0.18], [0.21, 0.6, 0.24], [0.05, 0.18, 0.58]], 'B': [[[0.84, 0.4, 0.3], [0.12, 0.46, 0.52], [0.04, 0.14, 0.18]], [[0.36, 0.16, 0.16], [0.56, 0.68, 0.7], [0.08, 0.16, 0.14]], [[0.56, 0.14, 0.32], [0.38, 0.3, 0.24], [0.06, 0.56, 0.44]]], 'C': [-1.8, 0.35, 2.2], 'D': [0.76, 0.18, 0.06], 'E': [0.4, 0.35, 0.25]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=shallow, s[1]=responsive solo, s[2]=shared immersive', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=flat/utilitarian, o[1]=engaging adaptive, o[2]=shared story', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=use utility, u[1]=engage solo, u[2]=invite friends', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s); s[0]=shallow, s[1]=responsive solo, s[2]=shared immersive'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation o[0]=flat/utilitarian, o[1]=engaging adaptive, o[2]=shared story'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action u[0]=use utility, u[1]=engage solo, u[2]=invite friends'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0], u[1], u[2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).\n#\n# 1. Prediction from the current belief q(s):\n#    q(s') = B[u] q(s)          for u in {utility u0, solo u1, invite u2}\n#    q(o)  = A q(s') = sum_s' A[o, s'] q(s')\n#\n# 2. Bayesian belief update after observing o_t following action u_{t-1}:\n#    q(s_t) ∝ A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})\n#    equivalently q(s_t) = sigma(log A[o_t, :] + log(B[u_{t-1}] q(s_{t-1}))).\n#\n# 3. Pragmatic value with C = (-1.80, 0.35, 2.20):\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -1.80 q(o0 | u) + 0.35 q(o1 | u) + 2.20 q(o2 | u).\n#\n# 4. Epistemic value, expected state information gain:\n#    IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).\n#\n# 5. One-step negative expected free energy (PyMDP 1.0 convention) and policy posterior:\n#    neg-EFE(u) = EU(u) + IG(u),\n#    q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)),  with E = (0.40, 0.35, 0.25),  u_t ~ q(pi).\n#\n# Worked one-step calculation at the initial prior D = (0.76, 0.18, 0.06), gamma = 16\n# (deterministic from the committed matrices, before the first observation):\n#   action  | q(s')                 | q(o)                   | EU     | IG    | neg-EFE | q(pi=u)\n#   u0 util | (0.728, 0.205, 0.066) | (0.596, 0.292, 0.112) | -0.725 | 0.144 | -0.581  | 0.000\n#   u1 solo | (0.312, 0.590, 0.098) | (0.378, 0.443, 0.179) | -0.133 | 0.163 |  0.030  | 0.893\n#   u2 inv. | (0.470, 0.357, 0.173) | (0.457, 0.354, 0.188) | -0.286 | 0.205 | -0.081  | 0.107\n# Prior-predictive expected preference sum_o (A D)_o C[o] = -0.773.\n#\n# Interpretation: pragmatic C makes a shared story (o2) the target, so solo engagement\n# is the EFE-optimal entry move near shallow beliefs (59 of 231 grid beliefs) while\n# inviting friends is EFE-optimal over responsive/shared beliefs (172 of 231 grid\n# beliefs; utility u0 is 0/231). Inviting friends is also the IG-maximal action across\n# most of the belief simplex (212 of 231 grid beliefs; IG 0.168 versus 0.166 for solo\n# and 0.098 for utility at pure s0, and 0.219 versus 0.130 at s2); solo engagement is\n# never an IG-grid maximizer and is chosen from shallow beliefs for its pragmatic entry\n# value. Utility u0 is never EFE-optimal and is a deliberately dominated incumbent foil.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Experience-Seeking Consumer Choice'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Experience-Seeking Consumer Choice')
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
