#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Deception-Defense Cost Raiser\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Deception-Defense Cost Raiser\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.78, 0.1, 0.08], [0.14, 0.72, 0.16], [0.08, 0.18, 0.76]]
    B_data = [[[0.8, 0.12, 0.3], [0.18, 0.08, 0.05], [0.06, 0.03, 0.08]], [[0.14, 0.78, 0.46], [0.68, 0.58, 0.16], [0.3, 0.24, 0.36]], [[0.06, 0.1, 0.24], [0.14, 0.34, 0.79], [0.64, 0.73, 0.56]]]
    C_data = [-2.4, 0.4, 2.0]
    D_data = [0.68, 0.2, 0.12]
    E_data = [0.36, 0.34, 0.3]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Deception-Defense Cost Raiser', 'model_name': 'Deception-Defense Cost Raiser', 'description': 'A compact categorical Active Inference model of the active-defense thesis in "Making agentic hacking more costly". The decision maker is a security operations lead choosing countermeasures against automated agentic intrusions whose progress is only partially observable. Hidden state s tracks the defensive equilibrium: a cheap automated intrusion advancing at machine speed (s[0]), an attacker entangled in deception (s[1]), and a tenable equilibrium restored (s[2]). Observations o are noisy readouts of the engagement: an intrusion progressing cheaply (o[0]), an agent entangled or breaking rules (o[1]), and attack cost raised (o[2]). Actions u are passive controls (u[0]), deploy decoys and traps (u[1]), and deploy agent challenges (u[2]). The preference vector C ranks a restored tenable equilibrium above an entangled agent above cheap intrusion (o[0] < o[1] < o[2]), and the prior D starts mostly in cheap automated intrusion because agentic hacking has pushed attacking cost toward zero. Inference is needed because cheap progress, flailing, and raised cost are noisy signals of whether the attacker is still advancing or has actually been entangled. The designed adaptive policy deploys decoys and traps against an intruding agent, escalates to targeted challenges once the agent is entangled, and sustains deception that keeps the equilibrium restored when new entanglement is observed. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 10, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0..2]", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index o[0..2]', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index u[0..2]', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.78, 0.1, 0.08], [0.14, 0.72, 0.16], [0.08, 0.18, 0.76]], 'B': [[[0.8, 0.12, 0.3], [0.18, 0.08, 0.05], [0.06, 0.03, 0.08]], [[0.14, 0.78, 0.46], [0.68, 0.58, 0.16], [0.3, 0.24, 0.36]], [[0.06, 0.1, 0.24], [0.14, 0.34, 0.79], [0.64, 0.73, 0.56]]], 'C': [-2.4, 0.4, 2.0], 'D': [0.68, 0.2, 0.12], 'E': [0.36, 0.34, 0.3]}, 'structured_pomdp': {'matrices': {'A': [[0.78, 0.1, 0.08], [0.14, 0.72, 0.16], [0.08, 0.18, 0.76]], 'B': [[[0.8, 0.18, 0.06], [0.14, 0.68, 0.3], [0.06, 0.14, 0.64]], [[0.12, 0.08, 0.03], [0.78, 0.58, 0.24], [0.1, 0.34, 0.73]], [[0.3, 0.05, 0.08], [0.46, 0.16, 0.36], [0.24, 0.79, 0.56]]], 'C': [-2.4, 0.4, 2.0], 'D': [0.68, 0.2, 0.12], 'E': [0.36, 0.34, 0.3]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0..2]", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index o[0..2]', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index u[0..2]', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0..2]"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index o[0..2]'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index u[0..2]'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=10', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o|s), B[u,s',s] = P(s'|s,u), C[o] log-preference over\n# o[0]=intrusion progressing cheaply, o[1]=agent entangled or breaking rules,\n# o[2]=attack cost raised, and s[0]=cheap automated intrusion,\n# s[1]=attacker entangled in deception, s[2]=tenable equilibrium restored.\n# Prediction: q(s') = B[u] q(s) for u in {passive controls, decoys and traps,\n# agent challenges}; q(o) = A q(s').\n# Bayesian belief update after observing o_t:\n#   q(s_t) proportional to A[:, s_t] * o_t * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).\n# Pragmatic value of action u (expected utility of observed engagement status):\n#   EU(u) = sum_o q(o | u) C[o], where q(o | u) = A B[u] q(s).\n# Epistemic value of action u (expected state information gain about equilibrium s'):\n#   IG(u) = I(S'; O) = sum_{s',o} q(s') A[o,s'] log( A[o,s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 convention):\n#   neg-EFE(u) = EU(u) + IG(u).\n# Policy posterior with gamma = 16:\n#   q(π = u) proportional to E[u] exp(gamma * neg-EFE(u)).\n# Action selection: u_t ~ q(π). Decoys and traps are pragmatic against cheap\n# intrusion, agent challenges are pragmatic against an entangled agent, and decoys\n# sustain a restored equilibrium; IG rewards probes that reveal whether an agent is\n# actually entangled or simply advancing.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 10)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Deception-Defense Cost Raiser'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Deception-Defense Cost Raiser')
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
