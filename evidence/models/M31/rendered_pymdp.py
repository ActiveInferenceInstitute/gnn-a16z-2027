#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Design-Partner Discovery Loop\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Design-Partner Discovery Loop\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.66, 0.14, 0.05], [0.26, 0.71, 0.23], [0.08, 0.15, 0.72]]
    B_data = [[[0.78, 0.33, 0.7200000000000001], [0.51, 0.22, 0.01], [0.41, 0.12, 0.04]], [[0.13, 0.46, 0.19000000000000003], [0.35, 0.48, 0.23], [0.39, 0.47, 0.71]], [[0.09, 0.21, 0.09000000000000001], [0.14, 0.3, 0.76], [0.2, 0.41, 0.25]]]
    C_data = [-2.4, 0.3, 2.1]
    D_data = [0.68, 0.22, 0.1]
    E_data = [0.45, 0.35, 0.2]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Design-Partner Discovery Loop', 'model_name': 'Design-Partner Discovery Loop', 'description': 'An illustrative 3x3x3 categorical POMDP of the design-partner-first playbook in "Build with them, not for them", where a pre-seed or seed founder chooses the next cycle of the discovery loop. Hidden state s is the product\'s evidence position: speculative whiteboard build (s0), partner-shaped learning with a committed design partner (s1), or validated pull with paid contracts and expansion (s2); observations o are noisy readouts of thin or no sign-up (o0), partner engagement with real documents and fast fixes (o1), and paid pull and expansion (o2). Actions u are whiteboard building (u0, an illustrative dominated foil), co-building with a design partner (u1), and testing paid pull against agreed success metrics (u2). C=(-2.4, 0.3, 2.1) orders o0 < o1 < o2, while D=(0.68, 0.22, 0.10) starts near speculative build with meaningful uncertainty because no committed partner or real workflow evidence exists yet. Because the evidence position is observed only through noisy partner and prospect signals, the founder must infer it: co-building has the highest mean information gain over the belief simplex and is chosen under early uncertainty, paid-pull testing converts inferred partner engagement into validated pull, and co-building sustains validated pull when paid-pull pressure would erode it. The seed-0 run stays between u1 and u2 (7 and 5 choices; max share 0.583) as partner and prospect readouts move belief between speculative/validated and partner-shaped states, while whiteboard building (u0) is EFE-dominated over the belief simplex and appears only as the old-playbook foil. This is an illustrative model, not an empirical forecast of startup or product-discovery outcomes.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.66, 0.14, 0.05], [0.26, 0.71, 0.23], [0.08, 0.15, 0.72]], 'B': [[[0.78, 0.33, 0.7200000000000001], [0.51, 0.22, 0.01], [0.41, 0.12, 0.04]], [[0.13, 0.46, 0.19000000000000003], [0.35, 0.48, 0.23], [0.39, 0.47, 0.71]], [[0.09, 0.21, 0.09000000000000001], [0.14, 0.3, 0.76], [0.2, 0.41, 0.25]]], 'C': [-2.4, 0.3, 2.1], 'D': [0.68, 0.22, 0.1], 'E': [0.45, 0.35, 0.2]}, 'structured_pomdp': {'matrices': {'A': [[0.66, 0.14, 0.05], [0.26, 0.71, 0.23], [0.08, 0.15, 0.72]], 'B': [[[0.78, 0.51, 0.41], [0.13, 0.35, 0.39], [0.09, 0.14, 0.2]], [[0.33, 0.22, 0.12], [0.46, 0.48, 0.47], [0.21, 0.3, 0.41]], [[0.72, 0.01, 0.04], [0.19, 0.23, 0.71], [0.09, 0.76, 0.25]]], 'C': [-2.4, 0.3, 2.1], 'D': [0.68, 0.22, 0.1], 'E': [0.45, 0.35, 0.2]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': None, 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': None, 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model for the Design-Partner Discovery Loop:\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with s in {s0=speculative whiteboard build, s1=partner-shaped learning, s2=validated pull},\n# o in {o0=thin or no sign-up, o1=partner engagement, o2=paid pull and expansion},\n# u in {u0=build from whiteboard, u1=co-build with design partner, u2=test paid pull}.\n# A[o, s] = P(o | s) is the noisy readout of the evidence position; B[u, s', s] = P(s' | s, u).\n# 1. Prediction of next state and observation under action u:\n#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).\n# 2. Bayesian belief update after observing o_t following action u_{t-1}:\n#    q(s_t) propto A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1})\n#    (equivalently q(s_t) propto A[o_t, :] * B[u_{t-1}] q(s_{t-1}) elementwise).\n# 3. Pragmatic value (expected utility) of action u:\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -2.4 q(o0 | u) + 0.3 q(o1 | u) + 2.1 q(o2 | u), with C = (-2.4, 0.3, 2.1).\n# 4. Epistemic value (expected state information gain) of action u:\n#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).\n# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):\n#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0,\n#    with E = (0.45, 0.35, 0.20).\n# Worked one-step values at the initial prior D = (0.68, 0.22, 0.10):\n#    u0: EU=-0.712, IG=0.206, neg-EFE=-0.506, q(pi)=0.000\n#    u1: EU= 0.073, IG=0.273, neg-EFE= 0.346, q(pi)=0.995\n#    u2: EU=-0.245, IG=0.291, neg-EFE= 0.046, q(pi)=0.005\n# The pragmatic term rewards movement toward o2 (paid pull) and away from o0; the epistemic\n# term rewards spread across states that the likelihood distinguishes. Over the 21x21 belief\n# simplex u1 is IG-optimal in 112/231 grid beliefs (highest mean IG 0.270) and u2 in 91/231;\n# u2 is slightly more informative than u1 at the skeptical prior D (0.291 vs 0.273) because it\n# sharply separates stalled, converted, and eroded states, but u1's higher EU wins at D.\n# u0 is never EFE-optimal anywhere on the belief simplex (0/231); it is a deliberate foil.\n# Action selection: u_t ~ q(pi = u). At high belief in s0 or s2 the policy selects u1 (co-build);\n# at high belief in s1 it selects u2 (test paid pull). On seed 0 the rollout is [1,1,2,2,1,1,1,2,1,2,2,1]\n# (counts [0,7,5], max share 0.583), switching as observations revise belief rather than by fixed cycling.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Design-Partner Discovery Loop'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Design-Partner Discovery Loop')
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
