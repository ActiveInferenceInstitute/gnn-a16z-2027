#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Media-Cycle Position Tracker\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Media-Cycle Position Tracker\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.72, 0.08000000000000002, 0.24], [0.12, 0.8200000000000001, 0.16], [0.16, 0.10000000000000002, 0.6]]
    B_data = [[[0.24, 0.2, 0.56], [0.12, 0.08, 0.3], [0.1, 0.1, 0.28]], [[0.64, 0.5, 0.18], [0.78, 0.28, 0.44], [0.56, 0.5, 0.14]], [[0.12, 0.3, 0.26], [0.1, 0.64, 0.26], [0.34, 0.4, 0.58]]]
    C_data = [-1.2, -2.0, 2.8]
    D_data = [0.14, 0.7, 0.16]
    E_data = [0.46, 0.28, 0.26]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Media-Cycle Position Tracker', 'model_name': 'Media-Cycle Position Tracker', 'description': "A media creator or programming lead standing in for the actors in the essay's media-cycle prediction chooses how to position a format: ride the current format (u[0]), explain and democratize it (u[1]), or recycle an old form and pioneer the next cycle (u[2]) while the cycle position is hidden. Hidden states are an emerging format s[0], the cycle apex s[1] of saturation and explainers, and democratized-and-renewed media s[2] where dead mythologies make the format accessible and old forms become new again; observations o[0] novelty, o[1] apex saturation, and o[2] democratization-and-renewal are noisy because a renewed format looks novel again, familiarity can read as saturation, and a recycled form emits mixed novelty/renewal cues. In this v5 refinement C=(-1.2, -2.0, 2.8) sharpens stakes so apex saturation is clearly worst while democratized renewal is strongly preferred, and explaining an emerging format accelerates saturation (s1 0.50, s2 0.30, s0 0.20) while over-explaining renewal pushes back to saturation (s1 0.50, s2 0.40, s0 0.10). D=(0.14, 0.70, 0.16) puts most mass on the apex because the essay predicts 2027 marks the apex of the current cycle, and E=(0.46, 0.28, 0.26) reflects the herd habit of riding the current format. B gives each move a cycle-specific side effect: riding grows emerging formats to apex, locks in saturation, and re-saturates renewal; explaining converts apex saturation into renewal but accelerates saturation when applied too early or too late; recycling/pioneering sustains renewal and seeds a new emerging cycle but is early from emerging or apex states. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s): s[0]=emerging format (new, scarce, mythologized, not yet explained or imitated); s[1]=cycle apex (saturated, timeline-ever-present, explainers and how-to guides everywhere); s[2]=democratized and renewed (mythologies dead, accessible; old forms recycled or next cycle)', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=novelty signal (format feels scarce, sacred, ivory-tower, or newly revived); o[1]=apex saturation signal (format everywhere on timeline, hackneyed, explained to death); o[2]=democratization and renewal signal (familiar accessible format; old forms feel new again)', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action: u[0]=ride current format (grows emerging to apex; lock-in at apex; re-saturates renewed); u[1]=explain and democratize (converts apex to renewal; accelerates saturation from emerging; over-explains renewed); u[2]=recycle and pioneer (sustains renewal and seeds next cycle; too early from emerging or apex)', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over actions u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.72, 0.08000000000000002, 0.24], [0.12, 0.8200000000000001, 0.16], [0.16, 0.10000000000000002, 0.6]], 'B': [[[0.24, 0.2, 0.56], [0.12, 0.08, 0.3], [0.1, 0.1, 0.28]], [[0.64, 0.5, 0.18], [0.78, 0.28, 0.44], [0.56, 0.5, 0.14]], [[0.12, 0.3, 0.26], [0.1, 0.64, 0.26], [0.34, 0.4, 0.58]]], 'C': [-1.2, -2.0, 2.8], 'D': [0.14, 0.7, 0.16], 'E': [0.46, 0.28, 0.26]}, 'structured_pomdp': {'matrices': {'A': [[0.72, 0.08, 0.24], [0.12, 0.82, 0.16], [0.16, 0.1, 0.6]], 'B': [[[0.24, 0.12, 0.1], [0.64, 0.78, 0.56], [0.12, 0.1, 0.34]], [[0.2, 0.08, 0.1], [0.5, 0.28, 0.5], [0.3, 0.64, 0.4]], [[0.56, 0.3, 0.28], [0.18, 0.44, 0.14], [0.26, 0.26, 0.58]]], 'C': [-1.2, -2.0, 2.8], 'D': [0.14, 0.7, 0.16], 'E': [0.46, 0.28, 0.26]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.72, 0.08, 0.24], [0.12, 0.82, 0.16], [0.16, 0.1, 0.6]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s): s[0]=emerging format (new, scarce, mythologized, not yet explained or imitated); s[1]=cycle apex (saturated, timeline-ever-present, explainers and how-to guides everywhere); s[2]=democratized and renewed (mythologies dead, accessible; old forms recycled or next cycle)', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=novelty signal (format feels scarce, sacred, ivory-tower, or newly revived); o[1]=apex saturation signal (format everywhere on timeline, hackneyed, explained to death); o[2]=democratization and renewal signal (familiar accessible format; old forms feel new again)', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action: u[0]=ride current format (grows emerging to apex; lock-in at apex; re-saturates renewed); u[1]=explain and democratize (converts apex to renewal; accelerates saturation from emerging; over-explains renewed); u[2]=recycle and pioneer (sustains renewal and seeds next cycle; too early from emerging or apex)', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over actions u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.72, 0.08, 0.24], [0.12, 0.82, 0.16], [0.16, 0.1, 0.6]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s): s[0]=emerging format (new, scarce, mythologized, not yet explained or imitated); s[1]=cycle apex (saturated, timeline-ever-present, explainers and how-to guides everywhere); s[2]=democratized and renewed (mythologies dead, accessible; old forms recycled or next cycle)'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=novelty signal (format feels scarce, sacred, ivory-tower, or newly revived); o[1]=apex saturation signal (format everywhere on timeline, hackneyed, explained to death); o[2]=democratization and renewal signal (familiar accessible format; old forms feel new again)'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action: u[0]=ride current format (grows emerging to apex; lock-in at apex; re-saturates renewed); u[1]=explain and democratize (converts apex to renewal; accelerates saturation from emerging; over-explains renewed); u[2]=recycle and pioneer (sustains renewal and seeds next cycle; too early from emerging or apex)'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over actions u[0], u[1], u[2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# where A[o,s] = P(o | s) maps hidden states s[0..2] to observations o[0..2] and B[u,s',s] =\n# P(s_next | s_prev, u) for action slices u[0..2] in action_next_state_previous_state order.\n# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).\n# Bayesian belief update after observing o_t following previous action u_{t-1}:\n#   q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})), normalized to sum to 1,\n# where A[o_t, :] is the likelihood row for o_t and ⊙ is elementwise multiplication.\n# Pragmatic value with C=(-1.20, -2.00, 2.80), D=(0.14, 0.70, 0.16), E=(0.46, 0.28, 0.26):\n#   EU(u) = sum_o q(o | u) C[o] = -1.2 q(o0|u) - 2.0 q(o1|u) + 2.8 q(o2|u).\n# Epistemic value, expected state information gain:\n#   IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o,s'] log( A[o,s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention) and policy posterior:\n#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic,\n#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)), u_t ~ q(pi).\n# Mechanism: riding the current format turns emerging novelty into saturation and re-saturates renewed work; explaining and democratizing converts apex saturation into accessible renewal but accelerates saturation when used on emerging or already renewed formats; recycling and pioneering sustains renewal and seeds the next emerging cycle but is too early while a format is emerging or at apex.\n# Exact t=0 and t=1 worked numeric values are generated in evidence/worked_examples/M44.json\n# and the manuscript table; they are not hand-copied into this model file.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Media-Cycle Position Tracker'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Media-Cycle Position Tracker')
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
