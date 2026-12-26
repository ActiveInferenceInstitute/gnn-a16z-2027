#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Specification-First Software Rebuild\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Specification-First Software Rebuild\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.7, 0.08, 0.21], [0.23, 0.16, 0.6], [0.07, 0.76, 0.19]]
    B_data = [[[0.7, 0.28, 0.36], [0.18000000000000002, 0.32, 0.16], [0.54, 0.52, 0.14]], [[0.12, 0.6, 0.1], [0.7400000000000001, 0.56, 0.66], [0.1, 0.14, 0.12]], [[0.18, 0.12, 0.54], [0.08000000000000002, 0.12, 0.18], [0.36, 0.34, 0.74]]]
    C_data = [-2.5, 0.4, 2.3]
    D_data = [0.64, 0.12, 0.24]
    E_data = [0.46, 0.3, 0.24]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Specification-First Software Rebuild', 'model_name': 'Specification-First Software Rebuild', 'description': 'This illustrative decision model formalizes the rebuild thesis in "The models that broke our software will rebuild it". A security engineering lead chooses how to remediate a component whose hidden posture is vulnerable legacy code (s[0]), a formal-specification rebuild with machine-checked proofs (s[1]), or isolated un-patchable critical infrastructure (s[2]). Observations are vulnerability or attack exposure (o[0]), a containment boundary holding (o[1]), and a passing security proof (o[2]); the likelihood encodes false containment from segmented legacy (0.23), wrapper-only proofs from isolated systems (0.19), and residual attack exposure even under isolation (0.21). With C = (-2.5, 0.4, 2.3), proof above containment above exposure, the actions are patch vulnerabilities (u[0]), rebuild from a formal specification with proofs (u[1]), and design an isolation mechanism (u[2]); patching sustains proof best (s1->s1 = 0.74) but churns it (s1->s0 = 0.18) and erodes isolation on un-patchable systems (s2->s0 = 0.54), rebuilding converts legacy to proof (s0->s1 = 0.60) but collapses isolated systems (s2->s0 = 0.52), and isolation wraps legacy (s0->s2 = 0.54) and sustains isolation (s2->s2 = 0.74). The prior D = (0.64, 0.12, 0.24) starts mostly in vulnerable legacy code with aging isolated infrastructure, while E = (0.46, 0.30, 0.24) reflects a patch-first security habit; the model is a coarse 3x3x3 illustration, not an empirical forecast.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0..2]", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index o[0]=exposure, o[1]=containment, o[2]=proof', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index u[0]=patch, u[1]=rebuild from spec, u[2]=design isolation', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.7, 0.08, 0.21], [0.23, 0.16, 0.6], [0.07, 0.76, 0.19]], 'B': [[[0.7, 0.28, 0.36], [0.18000000000000002, 0.32, 0.16], [0.54, 0.52, 0.14]], [[0.12, 0.6, 0.1], [0.7400000000000001, 0.56, 0.66], [0.1, 0.14, 0.12]], [[0.18, 0.12, 0.54], [0.08000000000000002, 0.12, 0.18], [0.36, 0.34, 0.74]]], 'C': [-2.5, 0.4, 2.3], 'D': [0.64, 0.12, 0.24], 'E': [0.46, 0.3, 0.24]}, 'structured_pomdp': {'matrices': {'A': [[0.7, 0.08, 0.21], [0.23, 0.16, 0.6], [0.07, 0.76, 0.19]], 'B': [[[0.7, 0.18, 0.54], [0.12, 0.74, 0.1], [0.18, 0.08, 0.36]], [[0.28, 0.32, 0.52], [0.6, 0.56, 0.14], [0.12, 0.12, 0.34]], [[0.36, 0.16, 0.14], [0.1, 0.66, 0.12], [0.54, 0.18, 0.74]]], 'C': [-2.5, 0.4, 2.3], 'D': [0.64, 0.12, 0.24], 'E': [0.46, 0.3, 0.24]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0..2]", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index o[0]=exposure, o[1]=containment, o[2]=proof', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index u[0]=patch, u[1]=rebuild from spec, u[2]=design isolation', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0..2]"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index o[0]=exposure, o[1]=containment, o[2]=proof'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index u[0]=patch, u[1]=rebuild from spec, u[2]=design isolation'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o|s), B[u,s',s] = P(s'|s,u), and C[o] log-preference over\n# observations [o0=exposure, o1=containment holding, o2=proof passes]\n# for hidden states [s0=vulnerable legacy code, s1=spec-proven rebuild, s2=isolated legacy infrastructure].\n# Prediction: q(s') = B[u] q(s), i.e. q(s')_s' = sum_s B[u,s',s] q(s), and\n# q(o|u) = sum_s' A[o,s'] q(s'|u).\n# Likelihood of hidden state s_t after observing o_t is the row A[o_t, s_t].\n# Bayesian belief update after observing o_t:\n#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),\n#   equivalently q(s_t) proportional to A[o_t, :] elementwise_times (B[u_{t-1}] q(s_{t-1})).\n# Pragmatic value with C = (-2.5, 0.4, 2.3) substituted:\n#   EU(u) = -2.5 q(o0|u) + 0.4 q(o1|u) + 2.3 q(o2|u).\n# Epistemic value (expected state information gain):\n#   IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention):\n#   neg-EFE(u) = EU(u) + IG(u).\n# Policy posterior with gamma = 16 and E = (0.46, 0.3, 0.24):\n#   q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)), and u_t ~ q(pi).\n# Mechanism: patching is the sustaining move on a proven component but cannot\n# escape legacy and erodes isolation on un-patchable systems; rebuilding is the\n# route from legacy to proof but churns proven code and risks collapsing\n# isolated infrastructure; isolation is the alternative terminal posture for\n# un-upgradable systems.\n# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M25.json\n# and the manuscript table.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Specification-First Software Rebuild'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Specification-First Software Rebuild')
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
