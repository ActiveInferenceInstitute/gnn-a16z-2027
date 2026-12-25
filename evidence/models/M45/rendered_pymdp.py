#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Taste-Details Craft Loop\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Taste-Details Craft Loop\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.76, 0.14, 0.04], [0.17, 0.64, 0.25], [0.07, 0.22, 0.71]]
    B_data = [[[0.84, 0.30000000000000004, 0.7400000000000001], [0.3, 0.16, 0.06], [0.2, 0.14, 0.08]], [[0.1, 0.5800000000000001, 0.18000000000000002], [0.5, 0.48, 0.3], [0.06, 0.46, 0.42]], [[0.06, 0.12000000000000001, 0.08000000000000002], [0.2, 0.36, 0.64], [0.74, 0.4, 0.5]]]
    C_data = [-1.8, -0.1, 1.9]
    D_data = [0.7000000000000001, 0.20000000000000004, 0.10000000000000002]
    E_data = [0.42, 0.32, 0.26]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Taste-Details Craft Loop', 'model_name': 'Taste-Details Craft Loop', 'description': 'A compact categorical Active Inference model of the shift from vibe-coding to vibe-crafting in "We move from vibe-coding to vibe-crafting". The decision maker is an AI-assisted maker choosing among accepting and shipping the current draft (u0), pushing the model out of its default register (u1), and carving and finishing details (u2). Hidden states track the draft\'s unobserved position in the craft loop: default AI output (s0), details in progress (s1), and crafted work (s2), inferred from noisy slop (o0), iteration (o1), and finished-craft (o2) signals. C = (-1.8, -0.1, 1.9) prefers finished craft over iteration over slop, and D = (0.70, 0.20, 0.10) starts mostly in the default output register. The transition tensor is stage-matched: pushing from default output moves the draft into details in progress and spreads it across craft stages when belief is uncertain, carving converts details into crafted work (or degrades crafted work if over-carved), and accepting and shipping sustains crafted work while often starting the next default draft. On the seed-0 rollout the policy uses all three actions (counts u0/u1/u2 = 4/5/3, trace u1,u1,u2,u0,u0,u1,u1,u2,u0,u0,u1,u2), opening with pushes from the prior default register and switching between carving, shipping, and pushing as observations change the inferred craft stage; the rollout is distinct from the voice-to-writing model\'s trace. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief: s[0]=default AI output, s[1]=details in progress, s[2]=crafted work', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=slop signal, o[1]=iteration signal, o[2]=finished craft signal', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=accept and ship current draft, u[1]=push model out of default, u[2]=carve and finish details', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.76, 0.14, 0.04], [0.17, 0.64, 0.25], [0.07, 0.22, 0.71]], 'B': [[[0.84, 0.30000000000000004, 0.7400000000000001], [0.3, 0.16, 0.06], [0.2, 0.14, 0.08]], [[0.1, 0.5800000000000001, 0.18000000000000002], [0.5, 0.48, 0.3], [0.06, 0.46, 0.42]], [[0.06, 0.12000000000000001, 0.08000000000000002], [0.2, 0.36, 0.64], [0.74, 0.4, 0.5]]], 'C': [-1.8, -0.1, 1.9], 'D': [0.7000000000000001, 0.20000000000000004, 0.10000000000000002], 'E': [0.42, 0.32, 0.26]}, 'structured_pomdp': {'matrices': {'A': [[0.76, 0.14, 0.04], [0.17, 0.64, 0.25], [0.07, 0.22, 0.71]], 'B': [[[0.84, 0.3, 0.2], [0.1, 0.5, 0.06], [0.06, 0.2, 0.74]], [[0.3, 0.16, 0.14], [0.58, 0.48, 0.46], [0.12, 0.36, 0.4]], [[0.74, 0.06, 0.08], [0.18, 0.3, 0.42], [0.08, 0.64, 0.5]]], 'C': [-1.8, -0.1, 1.9], 'D': [0.7, 0.2, 0.1], 'E': [0.42, 0.32, 0.26]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.7, 0.2, 0.1]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief: s[0]=default AI output, s[1]=details in progress, s[2]=crafted work', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=slop signal, o[1]=iteration signal, o[2]=finished craft signal', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=accept and ship current draft, u[1]=push model out of default, u[2]=carve and finish details', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.7, 0.2, 0.1]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief: s[0]=default AI output, s[1]=details in progress, s[2]=crafted work'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=slop signal, o[1]=iteration signal, o[2]=finished craft signal'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=accept and ship current draft, u[1]=push model out of default, u[2]=carve and finish details'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# where A[o,s] = P(o | s) maps s[0]=default output, s[1]=details in progress, s[2]=crafted work\n# to o[0]=slop, o[1]=iteration, o[2]=finished craft, and B[u,s',s] = P(s_next | s_prev, u)\n# for u[0]=accept and ship, u[1]=push out of default, u[2]=carve and finish details.\n# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).\n# Bayesian belief update after observing o_t at time t (with u_{t-1} the previous action):\n#   q(s_t) = [ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})) ] / Z,\n# where A[o_t, :] = (A[o_t, s_0], A[o_t, s_1], A[o_t, s_2]) is the likelihood row for observation o_t\n# and ⊙ is elementwise multiplication with the predicted next-state belief.\n# Pragmatic value (expected utility over craft signals), substituting C=(-1.8, -0.1, 1.9):\n#   EU(u) = sum_o q(o | u) C[o] = -1.8 q(o0|u) - 0.1 q(o1|u) + 1.9 q(o2|u).\n# Epistemic value (expected state information gain):\n#   IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log( A[o,s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention):\n#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.\n# Policy posterior with policy precision gamma = 16 and E=(0.42, 0.32, 0.26):\n#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)).\n# Worked evaluation at the prior D=(0.70, 0.20, 0.10) (before the first sampled observation):\n#   u0 ship:      EU=-0.623, IG=0.271, neg-EFE=-0.353, q(pi=u0)<0.001\n#   u1 push:      EU=-0.019, IG=0.264, neg-EFE=0.244,  q(pi=u1)=0.991\n#   u2 carve:     EU=-0.357, IG=0.321, neg-EFE=-0.036, q(pi=u2)=0.009\n# At pure hidden states the neg-EFE argmax is stage-matched: u1 at s0 (0.08 vs -0.60/-0.81),\n# u2 at s1 (0.94 vs 0.21/0.56), and u0 at s2 (0.95 vs 0.62/0.78).\n# Reading: the policy is primarily pragmatic. Pushing out of default is EU-best at s0 and at the\n# prior D (q(pi=u1)=0.991), but it is not the global information-gain maximizer: on the 21x21\n# simplex grid u0 is IG-maximal at 153 points, u2 at 74, and u1 at only 4 (mean IG 0.26 for u1\n# versus 0.29 for u2 and 0.31 for u0); u1 is IG-maximal at pure s0, where pushing has spread in\n# its outcome. Information gain is a modest secondary term that helps separate ambiguous craft\n# stages; the push-first pattern comes from EU moving a default draft toward iteration.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Taste-Details Craft Loop'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Taste-Details Craft Loop')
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
