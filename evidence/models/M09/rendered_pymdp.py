#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Coordination-Aware Change Agent\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Coordination-Aware Change Agent\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.78, 0.2, 0.06], [0.15, 0.62, 0.22], [0.07, 0.18, 0.72]]
    B_data = [[[0.22, 0.54, 0.6], [0.24, 0.1, 0.16], [0.26, 0.22, 0.22]], [[0.68, 0.38, 0.34], [0.44, 0.3, 0.36], [0.38, 0.42, 0.32]], [[0.1, 0.08, 0.06], [0.32, 0.6, 0.48], [0.36, 0.36, 0.46]]]
    C_data = [-2.1, 0.1, 2.4]
    D_data = [0.58, 0.27, 0.15]
    E_data = [0.34, 0.38, 0.28]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Coordination-Aware Change Agent', 'model_name': 'Coordination-Aware Change Agent', 'description': 'A compact categorical Active Inference model of the coordination capability thesis in "Human coordination becomes a model capability", in which the decision maker is an enterprise change agent—a model pursuing a long-horizon reorganization or diffusion objective—choosing how to handle an organizational coordination bottleneck. Hidden state s[0] is coordination blocked, s[1] is human coordination in progress, and s[2] is coordination unlocked and diffusing; observations o[0] are stalled and misaligned, o[1] is responsive engagement, and o[2] is aligned adoption. Actions u[0] phone the human with authority who can change incentives, comp, or access, u[1] request access and set up meetings with stakeholders, and u[2] parallelize outreach as a tireless swarm across teams. The preference vector C = (-2.1, 0.1, 2.4) orders o[2] > o[1] > o[0], and the prior D = (0.58, 0.27, 0.15) starts mostly in the coordination-blocked state with residual uncertainty. Because the agent cannot directly observe whether stakeholders are actually aligned or merely responsive—only noisy signals of refusal, engagement, or adoption arrive—it must infer the coordination state. In these illustrative transitions calling the right human is pragmatically favored from s[0], negotiating access from s[1], and parallel swarm outreach from s[2], while drift out of s[2] represents attention fading or credit disputes reopening; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0]=blocked, s[1]=coordination in progress, s[2]=unlocked and diffusing', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0]=blocked, s'[1]=coordination in progress, s'[2]=unlocked and diffusing", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=stalled and misaligned, o[1]=responsive engagement, o[2]=aligned adoption', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=phone the human with authority, u[1]=request access and set up meetings, u[2]=parallelize outreach as a swarm', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.78, 0.2, 0.06], [0.15, 0.62, 0.22], [0.07, 0.18, 0.72]], 'B': [[[0.22, 0.54, 0.6], [0.24, 0.1, 0.16], [0.26, 0.22, 0.22]], [[0.68, 0.38, 0.34], [0.44, 0.3, 0.36], [0.38, 0.42, 0.32]], [[0.1, 0.08, 0.06], [0.32, 0.6, 0.48], [0.36, 0.36, 0.46]]], 'C': [-2.1, 0.1, 2.4], 'D': [0.58, 0.27, 0.15], 'E': [0.34, 0.38, 0.28]}, 'structured_pomdp': {'matrices': {'A': [[0.78, 0.2, 0.06], [0.15, 0.62, 0.22], [0.07, 0.18, 0.72]], 'B': [[[0.22, 0.24, 0.26], [0.68, 0.44, 0.38], [0.1, 0.32, 0.36]], [[0.54, 0.1, 0.22], [0.38, 0.3, 0.42], [0.08, 0.6, 0.36]], [[0.6, 0.16, 0.22], [0.34, 0.36, 0.32], [0.06, 0.48, 0.46]]], 'C': [-2.1, 0.1, 2.4], 'D': [0.58, 0.27, 0.15], 'E': [0.34, 0.38, 0.28]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0]=blocked, s[1]=coordination in progress, s[2]=unlocked and diffusing', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0]=blocked, s'[1]=coordination in progress, s'[2]=unlocked and diffusing", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=stalled and misaligned, o[1]=responsive engagement, o[2]=aligned adoption', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=phone the human with authority, u[1]=request access and set up meetings, u[2]=parallelize outreach as a swarm', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0]=blocked, s[1]=coordination in progress, s[2]=unlocked and diffusing'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0]=blocked, s'[1]=coordination in progress, s'[2]=unlocked and diffusing"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=stalled and misaligned, o[1]=responsive engagement, o[2]=aligned adoption'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=phone the human with authority, u[1]=request access and set up meetings, u[2]=parallelize outreach as a swarm'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s) with o[0]=stalled and misaligned, o[1]=responsive engagement, o[2]=aligned adoption,\n# and s[0]=coordination blocked, s[1]=human coordination in progress, s[2]=coordination unlocked\n# and diffusing; B[u, s_next, s_prev] = P(s_next | s_prev, u) for u[0]=phone the human with authority,\n# u[1]=request access and set up meetings, u[2]=parallelize outreach as a swarm.\n# Prediction: q(s') = B[u] q(s), i.e. q(s') = sum_s B[u, s', s] q(s), and q(o | u) = A q(s') = sum_{s'} A[o, s'] q(s').\n# Bayesian belief update after observation o_t (likelihood row A[o_t, :]):\n#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),\n#   equivalently q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).\n# Expected utility (pragmatic value):\n#   EU(u) = sum_o q(o | u) C[o] = -2.1 q(o0 | u) + 0.1 q(o1 | u) + 2.4 q(o2 | u),\n#   which rewards actions whose predicted observations move toward o[2]=aligned adoption.\n# Expected state information gain (epistemic value):\n#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention):\n#   neg-EFE(u) = EU(u) + IG(u), where EU(u) is pragmatic and IG(u) is epistemic.\n# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with gamma = 16.\n# Worked t=0 prediction at D=(0.58, 0.27, 0.15) with E=(0.34, 0.38, 0.28):\n#   u0: EU=+0.028, IG=0.247, neg-EFE=+0.275, q(pi=u0)=0.656\n#   u1: EU=-0.090, IG=0.312, neg-EFE=+0.222, q(pi=u1)=0.313\n#   u2: EU=-0.213, IG=0.309, neg-EFE=+0.096, q(pi=u2)=0.031\n# Model-specific reading: at pure s[0] phoning the right human u[0] has the best EU (-0.11 vs -0.63\n# and -0.75); at s[1] access requests and meetings u[1] have the best EU (+0.85 vs +0.57 for u[2])\n# even though u[2] has higher IG there (0.27 vs 0.23); at s[2] parallel swarm u[2] has the best EU\n# (+0.45). Over the 21x21 belief simplex u[2] is IG-maximal on most grid beliefs (164/231, mean IG\n# 0.270/0.295/0.304 for u0/u1/u2), so parallel outreach carries the widest predicted-state spread\n# while the early human-call choice is pragmatic, not information-maximizing.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Coordination-Aware Change Agent'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Coordination-Aware Change Agent')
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
