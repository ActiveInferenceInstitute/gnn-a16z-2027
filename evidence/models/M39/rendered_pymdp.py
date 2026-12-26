#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Pre-Intent Proactive Commerce\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Pre-Intent Proactive Commerce\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.72, 0.18000000000000002, 0.02], [0.22, 0.7400000000000001, 0.11], [0.06, 0.08000000000000002, 0.87]]
    B_data = [[[0.38, 0.58, 0.76], [0.44, 0.18, 0.31], [0.18, 0.26, 0.12]], [[0.54, 0.35, 0.18], [0.42, 0.38, 0.37], [0.4, 0.48, 0.36]], [[0.08, 0.07, 0.06], [0.14, 0.44, 0.32], [0.42, 0.26, 0.52]]]
    C_data = [-2.2, 0.6, 2.6]
    D_data = [0.58, 0.28, 0.14]
    E_data = [0.46, 0.32, 0.22]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Pre-Intent Proactive Commerce', 'model_name': 'Pre-Intent Proactive Commerce', 'description': 'A proactive shopping agent acting for a person chooses whether to wait for an explicit request (u[0]), suggest a product from device signals (u[1]), or buy proactively from an inferred need (u[2]) while the sufficiency of its context is hidden. Hidden states are under-informed context s[0], signal-rich but ambiguous need s[1] from conflicting wearables, fridges, cameras, mirrors, or wardrobe cues, and need confirmed by converging device evidence s[2]; observations o[0] mismatched/uncertain need, o[1] plausible suggestion, and o[2] well-matched proactive purchase are asymmetrically confused because sparse telemetry can fake a plausible suggestion, conflicting modalities mostly read plausible with occasional misfires, and confirmed need emits a clean matched-purchase signal with rare delivery ambiguity. C=(-2.2, 0.6, 2.6) ranks matched purchase over plausible suggestion over mismatch, D=(0.58, 0.28, 0.14) starts mostly under-informed because the essay says agents are only as good as their context, and E=(0.46, 0.32, 0.22) carries the chat-window habit of waiting. In this v5 refinement, repeated suggestions from confirmed s[2] become more clearly redundant (eroding to s1 0.48 and s0 0.26 while holding s2 only 0.26), and proactive buying from sparse s[0] or ambiguous s[1] triggers a stronger privacy/trust retreat (s0 stays s0 0.76; s1 retreats to s0 0.31 with only 0.32 reaching s2). This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of proactive-commerce adoption.', 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s): s[0]=under-informed context (sparse, stale, or absent device telemetry); s[1]=signal-rich ambiguous need (conflicting sleep, skin, fridge, room, or wardrobe cues); s[2]=need confirmed by converging device evidence before an explicit request', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=mismatched or uncertain need (thin context produces an unhelpful readout); o[1]=plausible product suggestion (candidate product or reorder that may fit); o[2]=well-matched proactive purchase (purchase starts from inferred need and fits)', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action: u[0]=wait for explicit request (safe from sparse context, but lets rich context go stale); u[1]=suggest from device signals (elicits feedback; redundant or nagging once need is confirmed); u[2]=buy proactively (executes matched purchase from confirmed need; backlash risk on thin context)', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over actions u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.72, 0.18000000000000002, 0.02], [0.22, 0.7400000000000001, 0.11], [0.06, 0.08000000000000002, 0.87]], 'B': [[[0.38, 0.58, 0.76], [0.44, 0.18, 0.31], [0.18, 0.26, 0.12]], [[0.54, 0.35, 0.18], [0.42, 0.38, 0.37], [0.4, 0.48, 0.36]], [[0.08, 0.07, 0.06], [0.14, 0.44, 0.32], [0.42, 0.26, 0.52]]], 'C': [-2.2, 0.6, 2.6], 'D': [0.58, 0.28, 0.14], 'E': [0.46, 0.32, 0.22]}, 'structured_pomdp': {'matrices': {'A': [[0.72, 0.18, 0.02], [0.22, 0.74, 0.11], [0.06, 0.08, 0.87]], 'B': [[[0.38, 0.44, 0.18], [0.54, 0.42, 0.4], [0.08, 0.14, 0.42]], [[0.58, 0.18, 0.26], [0.35, 0.38, 0.48], [0.07, 0.44, 0.26]], [[0.76, 0.31, 0.12], [0.18, 0.37, 0.36], [0.06, 0.32, 0.52]]], 'C': [-2.2, 0.6, 2.6], 'D': [0.58, 0.28, 0.14], 'E': [0.46, 0.32, 0.22]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.72, 0.18, 0.02], [0.22, 0.74, 0.11], [0.06, 0.08, 0.87]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s): s[0]=under-informed context (sparse, stale, or absent device telemetry); s[1]=signal-rich ambiguous need (conflicting sleep, skin, fridge, room, or wardrobe cues); s[2]=need confirmed by converging device evidence before an explicit request', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=mismatched or uncertain need (thin context produces an unhelpful readout); o[1]=plausible product suggestion (candidate product or reorder that may fit); o[2]=well-matched proactive purchase (purchase starts from inferred need and fits)', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action: u[0]=wait for explicit request (safe from sparse context, but lets rich context go stale); u[1]=suggest from device signals (elicits feedback; redundant or nagging once need is confirmed); u[2]=buy proactively (executes matched purchase from confirmed need; backlash risk on thin context)', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over actions u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.72, 0.18, 0.02], [0.22, 0.74, 0.11], [0.06, 0.08, 0.87]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s): s[0]=under-informed context (sparse, stale, or absent device telemetry); s[1]=signal-rich ambiguous need (conflicting sleep, skin, fridge, room, or wardrobe cues); s[2]=need confirmed by converging device evidence before an explicit request'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=mismatched or uncertain need (thin context produces an unhelpful readout); o[1]=plausible product suggestion (candidate product or reorder that may fit); o[2]=well-matched proactive purchase (purchase starts from inferred need and fits)'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action: u[0]=wait for explicit request (safe from sparse context, but lets rich context go stale); u[1]=suggest from device signals (elicits feedback; redundant or nagging once need is confirmed); u[2]=buy proactively (executes matched purchase from confirmed need; backlash risk on thin context)'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over actions u[0], u[1], u[2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# where A[o,s] = P(o | s) maps hidden states s[0..2] to observations o[0..2] and B[u,s',s] =\n# P(s_next | s_prev, u) for action slices u[0..2] in action_next_state_previous_state order.\n# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).\n# Bayesian belief update after observing o_t following previous action u_{t-1}:\n#   q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})), normalized to sum to 1,\n# where A[o_t, :] is the likelihood row for o_t and ⊙ is elementwise multiplication.\n# Pragmatic value with C=(-2.20, 0.60, 2.60), D=(0.58, 0.28, 0.14), E=(0.46, 0.32, 0.22):\n#   EU(u) = sum_o q(o | u) C[o] = -2.2 q(o0|u) + 0.6 q(o1|u) + 2.6 q(o2|u).\n# Epistemic value, expected state information gain:\n#   IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o,s'] log( A[o,s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention) and policy posterior:\n#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic,\n#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)), u_t ~ q(pi).\n# Mechanism: waiting clarifies sparse context but loses rich-context timing; suggestion elicits confirming feedback in ambiguity yet fatigues confirmed need; proactive buying executes from confirmed need but triggers stronger privacy/trust retreat from thin or ambiguous context.\n# Exact t=0 and t=1 worked numeric values are generated in evidence/worked_examples/M39.json\n# and the manuscript table; they are not hand-copied into this model file.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Pre-Intent Proactive Commerce'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Pre-Intent Proactive Commerce')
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
