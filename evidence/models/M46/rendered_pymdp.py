#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Voice-to-Writing Thought Loop\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Voice-to-Writing Thought Loop\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.7, 0.22, 0.04], [0.26, 0.56, 0.16], [0.04, 0.22, 0.8]]
    B_data = [[[0.78, 0.30000000000000004, 0.68], [0.30000000000000004, 0.08, 0.06], [0.05, 0.1, 0.06]], [[0.16, 0.6200000000000001, 0.24], [0.5800000000000001, 0.66, 0.36], [0.15, 0.42, 0.32]], [[0.06, 0.08000000000000002, 0.08], [0.12000000000000001, 0.26, 0.58], [0.8, 0.48, 0.62]]]
    C_data = [-1.9, 0.1, 1.9]
    D_data = [0.66, 0.22, 0.12]
    E_data = [0.4, 0.36, 0.24]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Voice-to-Writing Thought Loop', 'model_name': 'Voice-to-Writing Thought Loop', 'description': 'A compact categorical Active Inference model of the fourth age of orality in "We\'re entering the fourth age of orality". The essay is a cultural prediction about "we" rather than a named individual, so the decision maker is an illustrative voice-first writer or thinker standing in for the people who think out loud through the machine, choosing to dictate freely (u0), let the machine compose (u1), or step back and edit (u2). Hidden states track whether thought is raw spoken thought (s0), machine-mediated writing (s1), or analytically distanced writing (s2), inferred from noisy oral (o0), machine-mediated (o1), and analytical (o2) signals. C = (-1.9, 0.1, 1.9) prefers analytical distance over machine mediation over raw oral looping, and D = (0.66, 0.22, 0.12) starts mostly in spoken thought as voice-first writing spreads. The transition tensor is stage-matched: letting the machine compose turns spoken thought into machine-mediated writing, stepping back and editing converts machine-mediated writing into analytical distance (while over-editing slips back toward mediation), and dictating freely sustains analytical distance once a literate mind has it, as the essay notes Milton did, while looping orally when thought is still raw. On the seed-0 rollout the policy uses all three actions (counts u0/u1/u2 = 4/3/5, trace u1,u2,u0,u2,u0,u2,u1,u2,u0,u0,u2,u1), opening by composing from spoken thought and switching between editing, free dictation, and composition as oral, machine-mediated, and analytical signals arrive; the rollout is distinct from the craft-loop model\'s trace. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief: s[0]=spoken thought, s[1]=machine-mediated writing, s[2]=analytically distanced writing', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=oral signal, o[1]=machine-mediated signal, o[2]=analytical signal', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=dictate freely, u[1]=let the machine compose, u[2]=step back and edit', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.7, 0.22, 0.04], [0.26, 0.56, 0.16], [0.04, 0.22, 0.8]], 'B': [[[0.78, 0.30000000000000004, 0.68], [0.30000000000000004, 0.08, 0.06], [0.05, 0.1, 0.06]], [[0.16, 0.6200000000000001, 0.24], [0.5800000000000001, 0.66, 0.36], [0.15, 0.42, 0.32]], [[0.06, 0.08000000000000002, 0.08], [0.12000000000000001, 0.26, 0.58], [0.8, 0.48, 0.62]]], 'C': [-1.9, 0.1, 1.9], 'D': [0.66, 0.22, 0.12], 'E': [0.4, 0.36, 0.24]}, 'structured_pomdp': {'matrices': {'A': [[0.7, 0.22, 0.04], [0.26, 0.56, 0.16], [0.04, 0.22, 0.8]], 'B': [[[0.78, 0.3, 0.05], [0.16, 0.58, 0.15], [0.06, 0.12, 0.8]], [[0.3, 0.08, 0.1], [0.62, 0.66, 0.42], [0.08, 0.26, 0.48]], [[0.68, 0.06, 0.06], [0.24, 0.36, 0.32], [0.08, 0.58, 0.62]]], 'C': [-1.9, 0.1, 1.9], 'D': [0.66, 0.22, 0.12], 'E': [0.4, 0.36, 0.24]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief: s[0]=spoken thought, s[1]=machine-mediated writing, s[2]=analytically distanced writing', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=oral signal, o[1]=machine-mediated signal, o[2]=analytical signal', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=dictate freely, u[1]=let the machine compose, u[2]=step back and edit', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief: s[0]=spoken thought, s[1]=machine-mediated writing, s[2]=analytically distanced writing'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=oral signal, o[1]=machine-mediated signal, o[2]=analytical signal'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=dictate freely, u[1]=let the machine compose, u[2]=step back and edit'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# where A[o,s] = P(o | s) maps s[0]=spoken thought, s[1]=machine-mediated writing, s[2]=analytically\n# distanced writing to o[0]=oral, o[1]=machine-mediated, o[2]=analytical signals, and B[u,s',s] =\n# P(s_next | s_prev, u) for u[0]=dictate freely, u[1]=let the machine compose, u[2]=step back and edit.\n# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).\n# Bayesian belief update after observing o_t at time t (with u_{t-1} the previous action):\n#   q(s_t) = [ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})) ] / Z,\n# where A[o_t, :] = (A[o_t, s_0], A[o_t, s_1], A[o_t, s_2]) is the likelihood row for observation o_t\n# and ⊙ is elementwise multiplication with the predicted next-state belief.\n# Pragmatic value (expected utility over thought-form signals), substituting C=(-1.9, 0.1, 1.9):\n#   EU(u) = sum_o q(o | u) C[o] = -1.9 q(o0|u) + 0.1 q(o1|u) + 1.9 q(o2|u).\n# Epistemic value (expected state information gain):\n#   IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log( A[o,s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention):\n#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.\n# Policy posterior with policy precision gamma = 16 and E=(0.40, 0.36, 0.24):\n#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)).\n# Worked evaluation at the prior D=(0.66, 0.22, 0.12) (before the first sampled observation):\n#   u0 dictate:   EU=-0.470, IG=0.272, neg-EFE=-0.198, q(pi=u0)=0.001\n#   u1 compose:   EU=-0.001, IG=0.214, neg-EFE=0.213,  q(pi=u1)=0.847\n#   u2 edit:      EU=-0.189, IG=0.320, neg-EFE=0.131,  q(pi=u2)=0.151\n# At pure hidden states the neg-EFE argmax is stage-matched: u1 at s0 (-0.04 vs -0.51/-0.70),\n# u2 at s1 (1.02 vs 0.05/0.51), and u0 at s2 (1.28 vs 1.07/0.85).\n# Reading: composing is selected from spoken thought for pragmatic EU gain, not because it is the\n# global information maximizer. On the 21x21 simplex grid u0 is IG-maximal at 126 points, u2 at\n# 97, and u1 at only 8 (mean IG 0.23 for u1 versus 0.29 for u0 and 0.30 for u2); at the prior D\n# u2 has higher IG (0.320) than u0 (0.272) and u1 (0.214), yet composing has the best neg-EFE\n# because its EU is near zero rather than negative. Information gain is a modest secondary term\n# that keeps editing attractive (q(pi=u2)=0.151 at D) while EU drives compose-to-edit-to-dictate.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Voice-to-Writing Thought Loop'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Voice-to-Writing Thought Loop')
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
