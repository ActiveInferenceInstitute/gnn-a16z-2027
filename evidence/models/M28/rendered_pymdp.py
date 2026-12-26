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
    A_data = [[0.5, 0.12, 0.04], [0.38, 0.68, 0.2], [0.12, 0.2, 0.76]]
    B_data = [[[0.88, 0.1, 0.8], [0.68, 0.06, 0.06], [0.04, 0.16, 0.2]], [[0.08, 0.8, 0.14], [0.24, 0.76, 0.18], [0.14, 0.4, 0.46]], [[0.04, 0.1, 0.06], [0.08, 0.18, 0.76], [0.82, 0.44, 0.34]]]
    C_data = [-2.6, 0.5, 2.2]
    D_data = [0.7200000000000001, 0.18000000000000002, 0.10000000000000002]
    E_data = [0.5, 0.32, 0.18]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Deception-Defense Cost Raiser', 'model_name': 'Deception-Defense Cost Raiser', 'description': 'This adversarial model represents the active-defense thesis in "Making agentic hacking more costly". A security operations lead chooses countermeasures against automated agentic intrusions whose engagement state is hidden: a cheap automated intrusion advancing at machine speed (s[0]), an attacker entangled in deception (s[1]), or a tenable equilibrium restored (s[2]). Observations are cheap intrusion progress (o[0]), an agent entangled or breaking rules (o[1]), and attack cost raised (o[2]); because hacking agents are chaotic and break rules even when unobstructed, rule-breaking appears strongly in cheap intrusion (0.38) as well as entanglement, and entangled agents stumble into costly dead ends that mimic raised cost (0.20). With C = (-2.6, 0.5, 2.2), raised attacker cost above entanglement above cheap progress, the actions are passive controls (u[0]), deploy decoys and traps (u[1]), and deploy agent challenges (u[2]); decoys strongly entangle cheap intrusion (0.80), challenges convert entanglement into raised cost (0.76) but backfire sharply against un-decoyed intrusion because obstruction provokes forbidden shortcuts (s0->s0 = 0.80), and passive controls lock in a restored equilibrium (s2->s2 = 0.82) while failing against cheap or entangled attackers. The prior D = (0.72, 0.18, 0.10) starts mostly in cheap automated intrusion, and the habit prior E = (0.50, 0.32, 0.18) reflects a conventional SOC\'s reliance on passive controls; the model is illustrative only, not a forecast.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 10, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0..2]", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index o[0]=cheap progress, o[1]=entangled/rule-breaking, o[2]=cost raised', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index u[0]=passive controls, u[1]=decoys and traps, u[2]=agent challenges', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.5, 0.12, 0.04], [0.38, 0.68, 0.2], [0.12, 0.2, 0.76]], 'B': [[[0.88, 0.1, 0.8], [0.68, 0.06, 0.06], [0.04, 0.16, 0.2]], [[0.08, 0.8, 0.14], [0.24, 0.76, 0.18], [0.14, 0.4, 0.46]], [[0.04, 0.1, 0.06], [0.08, 0.18, 0.76], [0.82, 0.44, 0.34]]], 'C': [-2.6, 0.5, 2.2], 'D': [0.7200000000000001, 0.18000000000000002, 0.10000000000000002], 'E': [0.5, 0.32, 0.18]}, 'structured_pomdp': {'matrices': {'A': [[0.5, 0.12, 0.04], [0.38, 0.68, 0.2], [0.12, 0.2, 0.76]], 'B': [[[0.88, 0.68, 0.04], [0.08, 0.24, 0.14], [0.04, 0.08, 0.82]], [[0.1, 0.06, 0.16], [0.8, 0.76, 0.4], [0.1, 0.18, 0.44]], [[0.8, 0.06, 0.2], [0.14, 0.18, 0.46], [0.06, 0.76, 0.34]]], 'C': [-2.6, 0.5, 2.2], 'D': [0.72, 0.18, 0.1], 'E': [0.5, 0.32, 0.18]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.72, 0.18, 0.1]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0..2]", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index o[0]=cheap progress, o[1]=entangled/rule-breaking, o[2]=cost raised', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index u[0]=passive controls, u[1]=decoys and traps, u[2]=agent challenges', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.72, 0.18, 0.1]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0..2]"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index o[0]=cheap progress, o[1]=entangled/rule-breaking, o[2]=cost raised'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index u[0]=passive controls, u[1]=decoys and traps, u[2]=agent challenges'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=10', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# with A[o,s] = P(o|s), B[u,s',s] = P(s'|s,u), and C[o] log-preference over\n# o[0]=cheap progress, o[1]=agent entangled or breaking rules, o[2]=attack cost\n# raised, for s[0]=cheap automated intrusion, s[1]=attacker entangled in\n# deception, s[2]=tenable equilibrium restored.\n# Prediction: q(s') = B[u] q(s), i.e. q(s')_s' = sum_s B[u,s',s] q(s), and\n# q(o|u) = sum_s' A[o,s'] q(s'|u).\n# Likelihood of hidden state s_t after observing o_t is the row A[o_t, s_t].\n# Bayesian belief update after observing o_t:\n#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),\n#   equivalently q(s_t) proportional to A[o_t, :] elementwise_times (B[u_{t-1}] q(s_{t-1})).\n# Pragmatic value with C = (-2.6, 0.5, 2.2) substituted:\n#   EU(u) = -2.6 q(o0|u) + 0.5 q(o1|u) + 2.2 q(o2|u).\n# Epistemic value (expected state information gain):\n#   IG(u) = I(S'; O) = sum_{s',o} q(s'|u) A[o,s'] log( A[o,s'] / q(o|u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention):\n#   neg-EFE(u) = EU(u) + IG(u).\n# Policy posterior with gamma = 16 and E = (0.50, 0.32, 0.18):\n#   q(pi = u) proportional to E[u] exp(16 * neg-EFE(u)), and u_t ~ q(pi).\n# Mechanism: decoys strongly entangle cheap intrusion, challenges convert\n# entanglement into raised cost but backfire sharply against un-decoyed\n# intrusion, and passive controls lock in a restored equilibrium once active\n# defense has raised cost. Exact t=0/t=1 worked values are generated in\n# evidence/worked_examples/M28.json and the manuscript table.", 'source_file': 'model.gnn.md'}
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
