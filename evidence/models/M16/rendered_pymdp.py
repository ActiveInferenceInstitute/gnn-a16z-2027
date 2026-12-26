#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Phase-Infinity Evidence Loop\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Phase-Infinity Evidence Loop\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.68, 0.22, 0.2], [0.24, 0.71, 0.18], [0.08, 0.07, 0.62]]
    B_data = [[[0.5000000000000001, 0.58, 0.7000000000000001], [0.46, 0.14, 0.1], [0.3, 0.06, 0.16]], [[0.42000000000000004, 0.36, 0.22000000000000003], [0.34, 0.34, 0.18], [0.56, 0.44, 0.3]], [[0.08000000000000002, 0.06, 0.08000000000000002], [0.2, 0.52, 0.72], [0.14, 0.5, 0.54]]]
    C_data = [-1.7, 0.35, 1.75]
    D_data = [0.68, 0.2, 0.12]
    E_data = [0.5, 0.24, 0.26]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Phase-Infinity Evidence Loop', 'model_name': 'Phase-Infinity Evidence Loop', 'description': "A categorical Active Inference model of Julie Yoo's Phase ∞ science-plus-services convergence idea, in which the decision maker is a healthcare product or services company leader deciding whether to keep a siloed product handoff, mine real-world health data, or build the Phase ∞ evidence bridge. Hidden state s[0] is a siloed handoff, s[1] is real-world signal captured, and s[2] is a perpetual evidence-generation machine; observations o[0] are a blind handoff, o[1] is a real-world signal, and o[2] is validated real-world evidence. Actions u[0] keep siloed handoff (preserving the approved product-to-care handoff and existing direct-to-patient channels without new evidence infrastructure), u[1] mine real-world data with consent, security, and privacy, and u[2] build the Phase ∞ bridge embedding research in everyday care; premature bridge-building from a siloed start mostly stalls (u[2] s[0]->s[0] 0.70), but once real-world signal is captured it converts strongly into a perpetual evidence loop (u[2] s[1]->s[2] 0.72). Readouts are noisy: real-world signals can appear in a siloed state through existing direct-to-patient channels (o[1] 0.24 in s[0]), validated evidence is rare even after signal capture until endpoints are embedded (o[2] 0.07 in s[1]), and even a perpetual evidence machine can look blind when consent or endpoints fail (o[0] 0.20 in s[2]) while still often showing real-world signal (o[1] 0.18). The log-preference vector C = (-1.7, 0.35, 1.75) favors validated real-world evidence over real-world signal over blind handoff, the prior D = (0.68, 0.20, 0.12) starts mostly siloed, and the habit prior E = (0.50, 0.24, 0.26) tilts toward the familiar siloed handoff; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0]=siloed handoff: product handed to care delivery with no visibility into real-world performance, s[1]=real-world signal captured: continuous health data and direct-to-patient channels surface hypotheses and performance, s[2]=perpetual evidence-generation machine: research participation built into everyday care with validated measures and endpoints', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0..2] with the same state meanings", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=blind handoff: real-world performance invisible and real-world data points unexploited, o[1]=real-world signal: continuous health data or direct-to-patient channels surface novel insights or hypotheses, o[2]=validated real-world evidence: validated measures and clear endpoints produce durable evidence (can appear early and be confounded)', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=keep siloed handoff: preserve approved product-to-care delivery and existing direct-to-patient channels without building evidence infrastructure, u[1]=mine real-world data with appropriate consent, security, and privacy, testing product hypotheses in real-world streams, u[2]=build the Phase ∞ bridge: productize the science-services bridge by embedding research participation in everyday care', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.68, 0.22, 0.2], [0.24, 0.71, 0.18], [0.08, 0.07, 0.62]], 'B': [[[0.5000000000000001, 0.58, 0.7000000000000001], [0.46, 0.14, 0.1], [0.3, 0.06, 0.16]], [[0.42000000000000004, 0.36, 0.22000000000000003], [0.34, 0.34, 0.18], [0.56, 0.44, 0.3]], [[0.08000000000000002, 0.06, 0.08000000000000002], [0.2, 0.52, 0.72], [0.14, 0.5, 0.54]]], 'C': [-1.7, 0.35, 1.75], 'D': [0.68, 0.2, 0.12], 'E': [0.5, 0.24, 0.26]}, 'structured_pomdp': {'matrices': {'A': [[0.68, 0.22, 0.2], [0.24, 0.71, 0.18], [0.08, 0.07, 0.62]], 'B': [[[0.5, 0.46, 0.3], [0.42, 0.34, 0.56], [0.08, 0.2, 0.14]], [[0.58, 0.14, 0.06], [0.36, 0.34, 0.44], [0.06, 0.52, 0.5]], [[0.7, 0.1, 0.16], [0.22, 0.18, 0.3], [0.08, 0.72, 0.54]]], 'C': [-1.7, 0.35, 1.75], 'D': [0.68, 0.2, 0.12], 'E': [0.5, 0.24, 0.26]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0]=siloed handoff: product handed to care delivery with no visibility into real-world performance, s[1]=real-world signal captured: continuous health data and direct-to-patient channels surface hypotheses and performance, s[2]=perpetual evidence-generation machine: research participation built into everyday care with validated measures and endpoints', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0..2] with the same state meanings", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=blind handoff: real-world performance invisible and real-world data points unexploited, o[1]=real-world signal: continuous health data or direct-to-patient channels surface novel insights or hypotheses, o[2]=validated real-world evidence: validated measures and clear endpoints produce durable evidence (can appear early and be confounded)', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=keep siloed handoff: preserve approved product-to-care delivery and existing direct-to-patient channels without building evidence infrastructure, u[1]=mine real-world data with appropriate consent, security, and privacy, testing product hypotheses in real-world streams, u[2]=build the Phase ∞ bridge: productize the science-services bridge by embedding research participation in everyday care', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0]=siloed handoff: product handed to care delivery with no visibility into real-world performance, s[1]=real-world signal captured: continuous health data and direct-to-patient channels surface hypotheses and performance, s[2]=perpetual evidence-generation machine: research participation built into everyday care with validated measures and endpoints'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief over s'[0..2] with the same state meanings"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=blind handoff: real-world performance invisible and real-world data points unexploited, o[1]=real-world signal: continuous health data or direct-to-patient channels surface novel insights or hypotheses, o[2]=validated real-world evidence: validated measures and clear endpoints produce durable evidence (can appear early and be confounded)'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=keep siloed handoff: preserve approved product-to-care delivery and existing direct-to-patient channels without building evidence infrastructure, u[1]=mine real-world data with appropriate consent, security, and privacy, testing product hypotheses in real-world streams, u[2]=build the Phase ∞ bridge: productize the science-services bridge by embedding research participation in everyday care'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s) with o[0]=blind handoff: real-world performance invisible and real-world data points unexploited, o[1]=real-world signal: continuous health data or direct-to-patient channels surface novel insights or hypotheses,\n# o[2]=validated real-world evidence: validated measures and clear endpoints produce durable evidence (can appear early and be confounded); s[0]=siloed handoff: product handed to care delivery with no visibility into real-world performance,\n# s[1]=real-world signal captured: continuous health data and direct-to-patient channels surface hypotheses and performance, s[2]=perpetual evidence-generation machine: research participation built into everyday care with validated measures and endpoints.\n# B[u, s_next, s_prev] = P(s_next | s_prev, u) for u[0]=keep siloed handoff: preserve approved product-to-care delivery and existing direct-to-patient channels without building evidence infrastructure,\n# u[1]=mine real-world data with appropriate consent, security, and privacy, testing product hypotheses in real-world streams, u[2]=build the Phase ∞ bridge: productize the science-services bridge by embedding research participation in everyday care.\n# Prediction: q(s') = B[u] q(s), i.e. q(s') = sum_s B[u, s', s] q(s), and q(o | u) = A q(s') = sum_{s'} A[o, s'] q(s').\n# Bayesian belief update after observation o_t (likelihood row A[o_t, :]):\n#   q(s_t) proportional to A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}),\n#   equivalently q(s_t) = sigma( log A[o_t, :] + log( B[u_{t-1}] q(s_{t-1}) ) ).\n# Expected utility (pragmatic value):\n#   EU(u) = sum_o q(o | u) C[o] = -1.70 q(o0 | u) + 0.35 q(o1 | u) + 1.75 q(o2 | u).\n# Expected state information gain (epistemic value):\n#   IG(u) = I(S'; O) = sum_{s', o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention):\n#   neg-EFE(u) = EU(u) + IG(u), where EU(u) is pragmatic and IG(u) is epistemic.\n# Policy posterior: q(pi = u) proportional to E[u] exp(gamma * neg-EFE(u)), with E = {(0.50, 0.24, 0.26)} and gamma = 16.\n# (Explicit E weighting: log E[u] is added to gamma * neg-EFE(u) before normalizing.)\n# Mechanism: keeping the siloed handoff u[0] is a low-cost baseline with existing direct-to-patient\n# channels when belief is strongly s[0]; building the Phase ∞ bridge u[2] converts captured signal\n# s[1] into a perpetual evidence loop s[2]; mining real-world data u[1] keeps the loop fed with\n# fresh data and new hypotheses from s[2].\n# Exact t=0/t=1 worked values are generated in evidence/worked_examples/M16.json and the manuscript table.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Phase-Infinity Evidence Loop'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Phase-Infinity Evidence Loop')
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
