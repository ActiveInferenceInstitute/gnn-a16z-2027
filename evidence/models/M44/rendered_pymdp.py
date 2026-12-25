#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Media-Cycle Position Tracker\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Media-Cycle Position Tracker\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.7400000000000001, 0.08, 0.06], [0.18000000000000002, 0.86, 0.14], [0.08000000000000002, 0.06, 0.8]]
    B_data = [[[0.20000000000000004, 0.68, 0.78], [0.060000000000000005, 0.05, 0.22], [0.06, 0.06, 0.22]], [[0.7200000000000001, 0.24, 0.16], [0.8200000000000001, 0.25, 0.48], [0.4, 0.54, 0.12]], [[0.08000000000000002, 0.08, 0.06], [0.12000000000000001, 0.7, 0.3], [0.54, 0.4, 0.66]]]
    C_data = [-1.6, -1.2, 2.8]
    D_data = [0.16, 0.74, 0.1]
    E_data = [0.36, 0.34, 0.3]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Media-Cycle Position Tracker', 'model_name': 'Media-Cycle Position Tracker', 'description': 'A compact categorical Active Inference model of the media-cycle thesis in "New media gets old (and that\'s a good thing)". The essay is a prediction about media cycles and names no individual actor, so the decision maker is an illustrative media creator or programming lead standing in for the creators the essay describes, choosing how to position a format: ride the current format (u0), explain and democratize it (u1), or recycle and pioneer (u2). Hidden states track the unobserved cycle position — emerging format (s0), cycle apex (s1), and democratized and renewed (s2) — inferred from noisy novelty (o0), apex-saturation (o1), and democratization-and-renewal (o2) signals. C = (-1.6, -1.2, 2.8) strongly prefers democratized renewal over apex saturation and scarcity, while D = (0.16, 0.74, 0.10) concentrates on the apex because the essay predicts 2027 is the apex of the current new-media cycle. The stage-matched transition tensor makes riding grow an emerging format toward the apex, explaining and democratizing convert apex saturation into renewed accessibility, and recycling and pioneering sustain renewal while sometimes seeding a new emerging cycle; observations lag the cycle and are noisy, so the operator must infer whether the turn has already happened. On the seed-0 rollout the policy uses all three actions (counts u0/u1/u2 = 1/8/3), opening with explain-and-democratize from the apex prior, switching to recycle-and-pioneer when renewal signals dominate, briefly riding after a cycle turn, and returning to explaining; preference gain stays comfortably positive across seeds 0-4. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief: s[0]=emerging format, s[1]=cycle apex, s[2]=democratized and renewed', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=novelty signal, o[1]=apex saturation, o[2]=democratization and renewal', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=ride current format, u[1]=explain and democratize, u[2]=recycle and pioneer', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.7400000000000001, 0.08, 0.06], [0.18000000000000002, 0.86, 0.14], [0.08000000000000002, 0.06, 0.8]], 'B': [[[0.20000000000000004, 0.68, 0.78], [0.060000000000000005, 0.05, 0.22], [0.06, 0.06, 0.22]], [[0.7200000000000001, 0.24, 0.16], [0.8200000000000001, 0.25, 0.48], [0.4, 0.54, 0.12]], [[0.08000000000000002, 0.08, 0.06], [0.12000000000000001, 0.7, 0.3], [0.54, 0.4, 0.66]]], 'C': [-1.6, -1.2, 2.8], 'D': [0.16, 0.74, 0.1], 'E': [0.36, 0.34, 0.3]}, 'structured_pomdp': {'matrices': {'A': [[0.74, 0.08, 0.06], [0.18, 0.86, 0.14], [0.08, 0.06, 0.8]], 'B': [[[0.2, 0.06, 0.06], [0.72, 0.82, 0.4], [0.08, 0.12, 0.54]], [[0.68, 0.05, 0.06], [0.24, 0.25, 0.54], [0.08, 0.7, 0.4]], [[0.78, 0.22, 0.22], [0.16, 0.48, 0.12], [0.06, 0.3, 0.66]]], 'C': [-1.6, -1.2, 2.8], 'D': [0.16, 0.74, 0.1], 'E': [0.36, 0.34, 0.3]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.74, 0.08, 0.06], [0.18, 0.86, 0.14], [0.08, 0.06, 0.8]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief: s[0]=emerging format, s[1]=cycle apex, s[2]=democratized and renewed', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=novelty signal, o[1]=apex saturation, o[2]=democratization and renewal', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=ride current format, u[1]=explain and democratize, u[2]=recycle and pioneer', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.74, 0.08, 0.06], [0.18, 0.86, 0.14], [0.08, 0.06, 0.8]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief: s[0]=emerging format, s[1]=cycle apex, s[2]=democratized and renewed'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=novelty signal, o[1]=apex saturation, o[2]=democratization and renewal'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=ride current format, u[1]=explain and democratize, u[2]=recycle and pioneer'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# where A[o,s] = P(o | s) maps s[0]=emerging, s[1]=apex, s[2]=democratized/renewed to\n# o[0]=novelty, o[1]=apex saturation, o[2]=democratization and renewal, and B[u,s',s] =\n# P(s_next | s_prev, u) for u[0]=ride, u[1]=explain/democratize, u[2]=recycle/pioneer.\n# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).\n# Bayesian belief update after observing o_t at time t (with u_{t-1} the previous action):\n#   q(s_t) = [ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})) ] / Z,\n# where A[o_t, :] = (A[o_t, s_0], A[o_t, s_1], A[o_t, s_2]) is the likelihood row for observation o_t\n# and ⊙ is elementwise multiplication with the predicted next-state belief.\n# Pragmatic value (expected utility over cycle signals), substituting C=(-1.6, -1.2, 2.8):\n#   EU(u) = sum_o q(o | u) C[o] = -1.6 q(o0|u) - 1.2 q(o1|u) + 2.8 q(o2|u).\n# Epistemic value (expected state information gain):\n#   IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log( A[o,s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention):\n#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.\n# Policy posterior with policy precision gamma = 16 and E=(0.36, 0.34, 0.30):\n#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)).\n# Worked evaluation at the prior D=(0.16, 0.74, 0.10) (before the first sampled observation):\n#   u0 ride:       EU=-0.545, IG=0.289, neg-EFE=-0.256, q(pi=u0)<0.001\n#   u1 explain:    EU=0.674,  IG=0.413, neg-EFE=1.087,  q(pi=u1)>0.999\n#   u2 recycle:    EU=-0.166, IG=0.467, neg-EFE=0.301,  q(pi=u2)<0.001\n# At pure hidden states the neg-EFE argmax matches the cycle stage: u0 at s0 (-0.49 vs -0.58/-0.72),\n# u1 at s1 (1.39 vs -0.41/0.31), and u2 at s2 (1.29 vs 0.98/0.57).\n# Reading: EU dominates the policy because renewal is strongly preferred; IG reinforces u1 on most\n# mixed beliefs (IG-maximal on 136 of 231 simplex-grid points, u2 on 95, and u0 on none; mean IG\n# 0.43 for u1 and u2 versus 0.35 for u0). The ride action u0 is still EU-optimal near pure s0 and\n# is exercised during the seed-0 cycle turn; explaining is not an exploration detour but the\n# pragmatic move at the apex, while information gain keeps renewal-side beliefs distinguishable.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Media-Cycle Position Tracker'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Media-Cycle Position Tracker')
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
