#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Revision-History Talent Signal\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Revision-History Talent Signal\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.5800000000000001, 0.28, 0.02], [0.3400000000000001, 0.58, 0.12], [0.08000000000000002, 0.14, 0.86]]
    B_data = [[[0.8, 0.22, 0.52], [0.5, 0.08, 0.04], [0.34, 0.1, 0.12]], [[0.13, 0.62, 0.32], [0.36, 0.46, 0.2], [0.44, 0.44, 0.56]], [[0.07, 0.16, 0.16], [0.14, 0.46, 0.76], [0.22, 0.46, 0.32]]]
    C_data = [-2.6, 0.5, 2.9]
    D_data = [0.7200000000000001, 0.20000000000000004, 0.08000000000000002]
    E_data = [0.5800000000000001, 0.30000000000000004, 0.12000000000000001]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Revision-History Talent Signal', 'model_name': 'Revision-History Talent Signal', 'description': 'An illustrative 3x3x3 categorical POMDP of the revision-history thesis in “The hiring signal is in the edit history”, where a recruiter or hiring manager chooses how to evaluate a candidate when AI can produce a polished memo or prototype for anyone. Hidden state s tracks what evaluation has revealed about process: a polished output with opaque process (s0), revision behavior observed under a flawed-answer exercise (s1), or verified intervention judgment (s2); observations o are noisy readouts of the finished product only (o0), revision moves and rationale (o1), and confirmed intervention judgment (o2). Actions u are judging the finished artifact (u0), running a revision interview with a plausible AI-generated answer containing a consequential flaw (u1), and centering revision history in the hiring decision (u2); C=(-2.6, 0.5, 2.9) ranks o0 < o1 < o2, D=(0.72, 0.20, 0.08) starts mostly opaque, and E=(0.58, 0.30, 0.12) tilts toward artifact judging. Polished artifacts can mimic fluent revision rationale (A[o1|s0]=0.34), observed revisions can still read like a finished product (A[o0|s1]=0.28), and verified judgment reads sharply as confirmed judgment (A[o2|s2]=0.86) with some visible process (A[o1|s2]=0.12) and rare artifact-only misreading (A[o0|s2]=0.02); the interview surfaces behavior, centering converts it into verified judgment while repeated centering without fresh interviews calcifies, and artifact judging regresses; this is illustrative, not a validated selection instrument or empirical forecast.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.5800000000000001, 0.28, 0.02], [0.3400000000000001, 0.58, 0.12], [0.08000000000000002, 0.14, 0.86]], 'B': [[[0.8, 0.22, 0.52], [0.5, 0.08, 0.04], [0.34, 0.1, 0.12]], [[0.13, 0.62, 0.32], [0.36, 0.46, 0.2], [0.44, 0.44, 0.56]], [[0.07, 0.16, 0.16], [0.14, 0.46, 0.76], [0.22, 0.46, 0.32]]], 'C': [-2.6, 0.5, 2.9], 'D': [0.7200000000000001, 0.20000000000000004, 0.08000000000000002], 'E': [0.5800000000000001, 0.30000000000000004, 0.12000000000000001]}, 'structured_pomdp': {'matrices': {'A': [[0.58, 0.28, 0.02], [0.34, 0.58, 0.12], [0.08, 0.14, 0.86]], 'B': [[[0.8, 0.5, 0.34], [0.13, 0.36, 0.44], [0.07, 0.14, 0.22]], [[0.22, 0.08, 0.1], [0.62, 0.46, 0.44], [0.16, 0.46, 0.46]], [[0.52, 0.04, 0.12], [0.32, 0.2, 0.56], [0.16, 0.76, 0.32]]], 'C': [-2.6, 0.5, 2.9], 'D': [0.72, 0.2, 0.08], 'E': [0.58, 0.3, 0.12]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.58, 0.28, 0.02], [0.34, 0.58, 0.12], [0.08, 0.14, 0.86]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.72, 0.2, 0.08]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.58, 0.3, 0.12]}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.58, 0.28, 0.02], [0.34, 0.58, 0.12], [0.08, 0.14, 0.86]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.72, 0.2, 0.08]}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [0.58, 0.3, 0.12]}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current hidden-state belief over s[0..2]'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Next hidden-state belief over s[0..2]'}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation index over o[0..2]'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action index over u[0..2]'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy over the three actions u[0..2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model for Revision-History Talent Signal:\n# P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t).\n# A[o, s] = P(o | s); B[u, s_next, s_prev] = P(s_next | s_prev, u).\n# 1. Prediction of next state and observation under action u:\n#    q(s' | u) = B[u] q(s),   q(o | u) = sum_{s'} A[o, s'] q(s' | u).\n# 2. Bayesian belief update after observing o_t following action u_{t-1}:\n#    q(s_t) propto A[o_t, s_t] * sum_{s_{t-1}} B[u_{t-1}, s_t, s_{t-1}] q(s_{t-1}).\n# 3. Pragmatic value (expected utility) of action u:\n#    EU(u) = sum_o q(o | u) C[o]\n#          = -2.60 q(o0 | u) +0.50 q(o1 | u) +2.90 q(o2 | u), with C = (-2.60, 0.50, 2.90).\n# 4. Epistemic value (expected state information gain) of action u:\n#    IG(u) = I(S'; O | u) = sum_{s', o} q(s' | u) A[o, s'] log(A[o, s'] / q(o | u)).\n# 5. One-step negative expected free energy and policy posterior (PyMDP 1.0 convention):\n#    neg-EFE(u) = EU(u) + IG(u);  q(pi = u) propto E[u] exp(gamma * neg-EFE(u)), gamma = 16.0,\n#    with E = (0.58, 0.30, 0.12).\n#\n# Judging the finished artifact (u0) is the legacy habit: it keeps process opaque from s0\n# (0.80), regresses observed revisions to artifact-only (0.50 to s0 from s1), and erodes\n# verified judgment (0.34 s0, 0.44 s1 from s2). A revision interview (u1) surfaces revisions\n# from s0 (0.62 to s1, only 0.22 left opaque), keeps mass across observed revisions and\n# verified judgment from s1 (0.46 s1, 0.46 s2), and refreshes verification from s2 (0.44 s1,\n# 0.46 s2). Centering revision history (u2) converts observed revision behavior into verified\n# intervention judgment (0.76 to s2 from s1), stalls less from opaque process (0.52 s0, 0.32 s1,\n# 0.16 s2), and\n# calcifies/erodes from s2 under repeated centering without a fresh interview (0.56 to s1).\n# Polished artifacts can mimic fluent rationale (A[o1|s0]=0.34), while verified judgment reads\n# sharply as confirmed judgment (A[o2|s2]=0.86) with rare artifact-only misreading (A[o0|s2]=0.02).\n#\n# Exact t=0 policy values and t=1 belief updates are generated from these committed matrices\n# in evidence/worked_examples/M36.json and the manuscript worked-example table; they\n# are not hand-copied here.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Revision-History Talent Signal'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Revision-History Talent Signal')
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
