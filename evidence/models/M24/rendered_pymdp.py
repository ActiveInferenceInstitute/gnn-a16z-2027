#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Trust-Moat Investment Game\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Trust-Moat Investment Game\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.52, 0.16, 0.08], [0.34, 0.54, 0.24], [0.14, 0.3, 0.68]]
    B_data = [[[0.78, 0.24, 0.64], [0.5599999999999999, 0.08, 0.26], [0.4, 0.1, 0.06]], [[0.14, 0.6, 0.24], [0.33999999999999997, 0.32, 0.46], [0.42, 0.34, 0.22]], [[0.08, 0.16, 0.12], [0.09999999999999998, 0.6, 0.28], [0.18, 0.56, 0.72]]]
    C_data = [-2.5, 0.15, 2.75]
    D_data = [0.62, 0.24, 0.14]
    E_data = [0.42, 0.25, 0.33]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Trust-Moat Investment Game', 'model_name': 'Trust-Moat Investment Game', 'description': 'This is a compact categorical Active Inference model of the security-as-moat thesis in "Security is the New Moat": the decision maker is an enterprise software vendor\'s CEO or leadership team allocating effort among security investment, feature competition, and obscurity as AI-enabled attacks make vulnerabilities cheaply exploitable. Hidden states track trust position: s[0] exposed and distrusted, s[1] investing in security with visible but unproven hardening, and s[2] trust moat established as customers rely on the vendor to protect assets and data. Observations are noisy market-and-security signals: o[0] a breach or trust loss, o[1] hardening visible but unproven, and o[2] a trusted protector, where exposed vendors can loudly announce security hardening and investing vendors still suffer occasional incidents. Actions differ in mechanism: u[0] relying on obscurity collapses trust under cheap AI attacks, u[1] investing in security hardening builds a track record and can only reach the trust moat after an investing period, and u[2] competing on features stalls or distracts before trust exists but leverages an established trust moat to grow once customers trust the vendor. C=(-2.5, 0.15, 2.75) ranks a trusted protector above visible but unproven hardening above a breach or trust loss, D=(0.62, 0.24, 0.14) starts mostly exposed because most systems were historically protected by obscurity, E=(0.42, 0.25, 0.33) reflects obscurity and feature bias over security investment, and the intended policy invests while exposed or hardening, then competes on features once the trust moat is established; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of the security market.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 16, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=exposed and distrusted, s[1]=investing in security, s[2]=trust moat established', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=exposed and distrusted, s'[1]=investing in security, s'[2]=trust moat established", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=breach or trust loss, o[1]=hardening visible but unproven, o[2]=trusted protector', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=rely on obscurity, u[1]=invest in security hardening, u[2]=compete on features', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.52, 0.16, 0.08], [0.34, 0.54, 0.24], [0.14, 0.3, 0.68]], 'B': [[[0.78, 0.24, 0.64], [0.5599999999999999, 0.08, 0.26], [0.4, 0.1, 0.06]], [[0.14, 0.6, 0.24], [0.33999999999999997, 0.32, 0.46], [0.42, 0.34, 0.22]], [[0.08, 0.16, 0.12], [0.09999999999999998, 0.6, 0.28], [0.18, 0.56, 0.72]]], 'C': [-2.5, 0.15, 2.75], 'D': [0.62, 0.24, 0.14], 'E': [0.42, 0.25, 0.33]}, 'structured_pomdp': {'matrices': {'A': [[0.52, 0.16, 0.08], [0.34, 0.54, 0.24], [0.14, 0.3, 0.68]], 'B': [[[0.78, 0.56, 0.4], [0.14, 0.34, 0.42], [0.08, 0.1, 0.18]], [[0.24, 0.08, 0.1], [0.6, 0.32, 0.34], [0.16, 0.6, 0.56]], [[0.64, 0.26, 0.06], [0.24, 0.46, 0.22], [0.12, 0.28, 0.72]]], 'C': [-2.5, 0.15, 2.75], 'D': [0.62, 0.24, 0.14], 'E': [0.42, 0.25, 0.33]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=exposed and distrusted, s[1]=investing in security, s[2]=trust moat established', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=exposed and distrusted, s'[1]=investing in security, s'[2]=trust moat established", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=breach or trust loss, o[1]=hardening visible but unproven, o[2]=trusted protector', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=rely on obscurity, u[1]=invest in security hardening, u[2]=compete on features', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=exposed and distrusted, s[1]=investing in security, s[2]=trust moat established'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Next hidden-state belief: s'[0]=exposed and distrusted, s'[1]=investing in security, s'[2]=trust moat established"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=breach or trust loss, o[1]=hardening visible but unproven, o[2]=trusted protector'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=rely on obscurity, u[1]=invest in security hardening, u[2]=compete on features'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions (u0, u1, u2)'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=16', 'equations': "# Generative model for the trust-moat investment game:\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s) maps s[0]=exposed/distrusted, s[1]=investing in security,\n# s[2]=trust moat established to o[0]=breach/trust loss, o[1]=hardening visible but\n# unproven, o[2]=trusted protector.\n# B[u, s', s] = P(s' | s, u) for u[0]=rely on obscurity, u[1]=invest in security\n# hardening, u[2]=compete on features.\n# Prediction under action u: q(s') = B[u] q(s), with\n# q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i); predicted observation q(o | u) = A q(s').\n# Bayesian belief update after observing o_t:\n# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),\n# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).\n# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]\n# = -2.5 q(o0 | u) + 0.15 q(o1 | u) + 2.75 q(o2 | u), with C = (-2.5, 0.15, 2.75).\n# Epistemic term (expected state information gain): IG(u) = I(S'; O)\n# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).\n# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).\n# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with\n# E = (0.42, 0.25, 0.33) and gamma = 16.\n# Mechanism reading: pragmatic value rewards a trusted protector; epistemic value\n# rewards security investment, whose track record spreads predicted trust across\n# exposed, investing, and moat positions and reveals whether hardening converts\n# into customer trust. Feature competition leverages an existing moat but distracts\n# before trust exists; relying on obscurity erodes trust under cheap AI attacks.\n# Exact t=0 and t=1 worked values for this parameterization are generated in\n# evidence/worked_examples/M24.json and the manuscript table; no hand-copied\n# numerics are asserted here.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 16)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Trust-Moat Investment Game'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Trust-Moat Investment Game')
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
