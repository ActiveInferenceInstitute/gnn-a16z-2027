#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Brain-Interface Translation Cycle\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Brain-Interface Translation Cycle\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.88, 0.1, 0.02], [0.09, 0.66, 0.18], [0.03, 0.24, 0.8]]
    B_data = [[[0.16, 0.68, 0.46], [0.08, 0.04, 0.1], [0.22, 0.12, 0.06]], [[0.74, 0.26, 0.46], [0.48, 0.18, 0.42], [0.56, 0.4, 0.3]], [[0.1, 0.06, 0.08], [0.44, 0.78, 0.48], [0.22, 0.48, 0.64]]]
    C_data = [-2.0, 0.5, 2.2]
    D_data = [0.64, 0.22, 0.14]
    E_data = [0.37, 0.35, 0.28]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Brain-Interface Translation Cycle', 'model_name': 'Brain-Interface Translation Cycle', 'description': 'This is a compact categorical Active Inference model of the brain-interface thesis in "The brain’s breakout year". The decision maker is a neurotechnology company or brain-interface developer choosing which modality to advance, and the hidden state s is the stage of the brain translation cycle: s[0] fortress closed, where access is risky and noninvasive decoding is doubted, s[1] early human evidence from target engagement, chronic implants in human studies, or better AI decoding, and s[2] scaled translation where a growing wave of products and high-volume brain data unlock discoveries and restored function. Observations o are noisy progress readouts: o[0] an access barrier, o[1] early human evidence, and o[2] scaled translation. Actions u are u[0] advance brain-delivery medicine, u[1] advance invasive BCI implants, and u[2] advance noninvasive interfaces; C prefers scaled translation over early human evidence over access barriers, and D starts mostly at the closed fortress. B is state-contingent: delivery medicine opens s[0] toward s[1] but cannot hold scaled translation, invasive implants convert early human evidence strongly to s[2] but are risky from a closed start and only partly sustain scaling, and noninvasive interfaces are slower from a closed start, competitive from s[1], and sustain s[2] through consumer adoption and better AI decoding. Because translation maturity is never directly observed, the developer must infer it from access, evidence, and adoption signals and change modality as the belief shifts. The intended adaptive policy advances delivery medicine while the fortress is closed, shifts to invasive implants once human evidence appears, then scales through noninvasive interfaces while returning to earlier modalities when the cycle decays; this is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=fortress closed, s[1]=early human evidence, s[2]=scaled translation', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0]=fortress closed, s[1]=early human evidence, s[2]=scaled translation', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=access barrier, o[1]=early human evidence, o[2]=scaled translation', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=delivery medicine, u[1]=invasive implants, u[2]=noninvasive interfaces', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0]=delivery medicine, u[1]=invasive implants, u[2]=noninvasive interfaces', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.88, 0.1, 0.02], [0.09, 0.66, 0.18], [0.03, 0.24, 0.8]], 'B': [[[0.16, 0.68, 0.46], [0.08, 0.04, 0.1], [0.22, 0.12, 0.06]], [[0.74, 0.26, 0.46], [0.48, 0.18, 0.42], [0.56, 0.4, 0.3]], [[0.1, 0.06, 0.08], [0.44, 0.78, 0.48], [0.22, 0.48, 0.64]]], 'C': [-2.0, 0.5, 2.2], 'D': [0.64, 0.22, 0.14], 'E': [0.37, 0.35, 0.28]}, 'structured_pomdp': {'matrices': {'A': [[0.88, 0.1, 0.02], [0.09, 0.66, 0.18], [0.03, 0.24, 0.8]], 'B': [[[0.16, 0.08, 0.22], [0.74, 0.48, 0.56], [0.1, 0.44, 0.22]], [[0.68, 0.04, 0.12], [0.26, 0.18, 0.4], [0.06, 0.78, 0.48]], [[0.46, 0.1, 0.06], [0.46, 0.42, 0.3], [0.08, 0.48, 0.64]]], 'C': [-2.0, 0.5, 2.2], 'D': [0.64, 0.22, 0.14], 'E': [0.37, 0.35, 0.28]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=fortress closed, s[1]=early human evidence, s[2]=scaled translation', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0]=fortress closed, s[1]=early human evidence, s[2]=scaled translation', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=access barrier, o[1]=early human evidence, o[2]=scaled translation', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=delivery medicine, u[1]=invasive implants, u[2]=noninvasive interfaces', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0]=delivery medicine, u[1]=invasive implants, u[2]=noninvasive interfaces', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief: s[0]=fortress closed, s[1]=early human evidence, s[2]=scaled translation'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0]=fortress closed, s[1]=early human evidence, s[2]=scaled translation'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=access barrier, o[1]=early human evidence, o[2]=scaled translation'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index: u[0]=delivery medicine, u[1]=invasive implants, u[2]=noninvasive interfaces'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over u[0]=delivery medicine, u[1]=invasive implants, u[2]=noninvasive interfaces'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model for the brain-interface translation cycle:\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s) maps s[0]=fortress closed, s[1]=early human evidence, s[2]=scaled translation to\n# o[0]=access barrier, o[1]=early human evidence, o[2]=scaled translation.\n# B[u, s', s] = P(s' | s, u) for u[0]=delivery medicine, u[1]=invasive implants, u[2]=noninvasive interfaces.\n# Prediction: q(s') = B[u] q(s), with q(s'_j) = sum_i B[u, s'_j, s_i] q(s_i);\n# predictive observation q(o | u) = A q(s'), with likelihood A[o, s'] = P(o | s').\n# Bayesian belief update after observing o_t:\n# q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})),\n# i.e. q(s_t = j) ∝ A[o_t, j] sum_i B[u_{t-1}, j, i] q(s_{t-1} = i).\n# Pragmatic term (expected utility): EU(u) = sum_o q(o | u) C[o]\n# = -2.0 q(o0 | u) + 0.50 q(o1 | u) + 2.2 q(o2 | u), with C = (-2.0, 0.50, 2.2).\n# Epistemic term (expected state information gain): IG(u) = I(S'; O)\n# = sum_{s',o} q(s') A[o, s'] log( A[o, s'] / q(o | u) ).\n# One-step negative expected free energy: neg-EFE(u) = EU(u) + IG(u) (PyMDP 1.0 sign convention).\n# Policy posterior: q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)), with E = (0.37, 0.35, 0.28) and gamma = 16.\n# Pragmatic work: delivery medicine u0 is best at pure s0 (EU 0.404, policy 1.0); invasive implants u1\n# are best at pure s1 (EU 1.464); noninvasive interfaces u2 are best at pure s2 (EU 1.257). At D policy\n# mass is 0.966 on u0, opening the fortress before later modality shifts.\n# Epistemic work: invasive implants u1 are IG-maximal over most of the simplex (167/231 grid points;\n# mean IG 0.422 vs 0.394 for u2 and 0.330 for u0) because their transition straddles early-evidence and\n# scaled readouts; at pure s0, noninvasive decoding u2 has the largest immediate IG (0.406 vs 0.354 for\n# u1 and 0.269 for u0) yet lower EU, and at pure s2 delivery u0 has the largest IG (0.381) despite\n# lower EU, so the policy is mostly pragmatic with a clear epistemic contribution at s0.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Brain-Interface Translation Cycle'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Brain-Interface Translation Cycle')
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
