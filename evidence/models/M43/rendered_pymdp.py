#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Lab-to-Media Distribution Funnel\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Lab-to-Media Distribution Funnel\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.78, 0.14, 0.05], [0.16, 0.72, 0.14], [0.06, 0.14, 0.81]]
    B_data = [[[0.34, 0.56, 0.78], [0.08, 0.07, 0.12], [0.08, 0.05, 0.04]], [[0.6, 0.38, 0.16], [0.74, 0.31, 0.48], [0.32, 0.18, 0.1]], [[0.06, 0.06, 0.06], [0.18, 0.62, 0.4], [0.6, 0.77, 0.86]]]
    C_data = [-2.0, 0.2, 1.8]
    D_data = [0.62, 0.24, 0.14]
    E_data = [0.32, 0.38, 0.3]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Lab-to-Media Distribution Funnel', 'model_name': 'Lab-to-Media Distribution Funnel', 'description': 'A compact categorical Active Inference model of the research-media-as-access proposal in "Research media as access". The decision maker is an illustrative research-media editor or platform lead at an a16z-style media arm choosing how to give a lab a distribution platform: pitch the lab directly (u0), extend the originals format (u1), or collaborate with MTS (u2). Hidden states s[0..2] record the lab\'s unobserved funnel stage — unmediated research (s0), access in progress (s1), or distribution access realized (s2) — inferred from noisy demand signals o0 weak demand, o1 early engagement, and o2 strong demand proof. C = (-2.0, 0.2, 1.8) ranks strong proof above early engagement above weak demand, while D = (0.62, 0.24, 0.14) starts with most mass on unmediated research. The transition tensor is stage-matched and asymmetric: pitching moves s0 toward s1, originals packaging converts s1 to s2, and MTS collaboration sustains s2 with occasional drift back to s1; because the stage is not directly observed, the editor must infer when to switch moves from noisy signals rather than follow a fixed funnel script. On the seed-0 rollout the policy exercises all three actions (counts u0/u1/u2 = 2/6/4), choosing originals packaging initially because the early-engagement signal puts mass on s1 and falling back to direct pitching when ambiguous weak-demand signals pull belief back toward s0; belief entropy is not monotonically reduced on every seed because noisy demand readouts and drift can widen the posterior late in a run. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief: s[0]=unmediated research, s[1]=access in progress, s[2]=distribution access realized', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=weak demand, o[1]=early engagement, o[2]=strong demand proof', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=pitch labs directly, u[1]=extend originals format, u[2]=collaborate with MTS', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.78, 0.14, 0.05], [0.16, 0.72, 0.14], [0.06, 0.14, 0.81]], 'B': [[[0.34, 0.56, 0.78], [0.08, 0.07, 0.12], [0.08, 0.05, 0.04]], [[0.6, 0.38, 0.16], [0.74, 0.31, 0.48], [0.32, 0.18, 0.1]], [[0.06, 0.06, 0.06], [0.18, 0.62, 0.4], [0.6, 0.77, 0.86]]], 'C': [-2.0, 0.2, 1.8], 'D': [0.62, 0.24, 0.14], 'E': [0.32, 0.38, 0.3]}, 'structured_pomdp': {'matrices': {'A': [[0.78, 0.14, 0.05], [0.16, 0.72, 0.14], [0.06, 0.14, 0.81]], 'B': [[[0.34, 0.08, 0.08], [0.6, 0.74, 0.32], [0.06, 0.18, 0.6]], [[0.56, 0.07, 0.05], [0.38, 0.31, 0.18], [0.06, 0.62, 0.77]], [[0.78, 0.12, 0.04], [0.16, 0.48, 0.1], [0.06, 0.4, 0.86]]], 'C': [-2.0, 0.2, 1.8], 'D': [0.62, 0.24, 0.14], 'E': [0.32, 0.38, 0.3]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief: s[0]=unmediated research, s[1]=access in progress, s[2]=distribution access realized', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=weak demand, o[1]=early engagement, o[2]=strong demand proof', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=pitch labs directly, u[1]=extend originals format, u[2]=collaborate with MTS', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief: s[0]=unmediated research, s[1]=access in progress, s[2]=distribution access realized'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=weak demand, o[1]=early engagement, o[2]=strong demand proof'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Action: u[0]=pitch labs directly, u[1]=extend originals format, u[2]=collaborate with MTS'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# where A[o,s] = P(o | s) maps s[0]=unmediated, s[1]=in progress, s[2]=realized access to\n# o[0]=weak demand, o[1]=early engagement, o[2]=strong proof, and B[u,s',s] = P(s_next | s_prev, u)\n# for u[0]=direct pitch, u[1]=originals extension, u[2]=MTS collaboration.\n# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).\n# Bayesian belief update after observing o_t at time t (with u_{t-1} the previous action):\n#   q(s_t) = [ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})) ] / Z,\n# where A[o_t, :] = (A[o_t, s_0], A[o_t, s_1], A[o_t, s_2]) is the likelihood row for observation o_t\n# and ⊙ is elementwise multiplication with the predicted next-state belief.\n# Pragmatic value (expected utility over demand observations), substituting C=(-2.0, 0.2, 1.8):\n#   EU(u) = sum_o q(o | u) C[o] = -2.0 q(o0|u) + 0.2 q(o1|u) + 1.8 q(o2|u).\n# Epistemic value (expected state information gain):\n#   IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log( A[o,s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention):\n#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic.\n# Policy posterior with policy precision gamma = 16 and E=(0.32, 0.38, 0.30):\n#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)).\n# Worked evaluation at the prior D=(0.62, 0.24, 0.14) (before the first sampled observation):\n#   u0 pitch:      EU=-0.046, IG=0.320, neg-EFE=0.275, q(pi=u0)=0.244\n#   u1 originals:  EU=-0.081, IG=0.415, neg-EFE=0.334, q(pi=u1)=0.750\n#   u2 MTS:        EU=-0.358, IG=0.399, neg-EFE=0.042, q(pi=u2)=0.006\n# At pure hidden states the neg-EFE argmax is stage-matched: u0 at s0 (-0.06 vs -0.38/-0.79),\n# u1 at s1 (1.09 vs 0.45/0.79), and u2 at s2 (1.31 vs 1.07/1.24).\n# Reading: EU drives the stage-matched funnel moves, while IG is a modest secondary term (mean IG\n# around 0.32-0.37 nats across the belief simplex; u2 is IG-maximal on 128 of 231 grid beliefs,\n# u1 on 68, u0 on 35, and at the prior D u1's IG 0.415 slightly exceeds u0's 0.320). Direct\n# pitching from s0 is chosen for its pragmatic gain despite lower IG, so the model is primarily\n# pragmatic with information-based tie-breaking; on seed 0 it pitches u0 twice, packages u1 six\n# times, and collaborates u2 four times as demand signals move belief between s0, s1, and s2.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Lab-to-Media Distribution Funnel'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Lab-to-Media Distribution Funnel')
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
