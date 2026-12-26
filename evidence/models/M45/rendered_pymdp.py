#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Taste-Details Craft Loop\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Taste-Details Craft Loop\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.6, 0.22, 0.04], [0.28, 0.56, 0.16], [0.12, 0.22, 0.8]]
    B_data = [[[0.78, 0.36, 0.66], [0.42, 0.34, 0.08], [0.32, 0.14, 0.12]], [[0.14, 0.52, 0.24], [0.4, 0.46, 0.3], [0.12, 0.48, 0.58]], [[0.08, 0.12, 0.1], [0.18, 0.2, 0.62], [0.56, 0.38, 0.3]]]
    C_data = [-2.15, 0.3, 2.55]
    D_data = [0.62, 0.26, 0.12]
    E_data = [0.48, 0.3, 0.22]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Taste-Details Craft Loop', 'model_name': 'Taste-Details Craft Loop', 'description': "An AI-assisted maker chooses whether to accept and ship the current draft (u[0]), push the model out of its averaged-out default register (u[1]), or carve and finish details (u[2]) while the draft's craft stage is hidden. Hidden states are default AI output s[0] in the model's averaged-out register, details in progress s[1] as the maker sweats specific choices and personal quirks, and crafted work s[2] with lapidary finish and discernment; observations o[0] slop signal, o[1] iteration signal, and o[2] finished craft signal are asymmetrically noisy because polished default output can look iterated or even finished at first glance, mid-push drafts can look like slop, and finished craft can still carry a stray machine tell. In this v5 refinement C=(-2.15, 0.30, 2.55) sharpens the stakes: slop is more costly, finished craft more valuable, and visible iteration carries a small positive value, matching the essay's claim that 2027 works will be judged extraordinary and tasteful rather than merely adequate. D=(0.62, 0.26, 0.12) starts mostly in the default register because AI-assisted making begins with the model's averaged-out voice, and E=(0.48, 0.30, 0.22) carries the easy vibe-coding habit of accepting output. B encodes specific craft-loop mechanics: shipping locks default output or freezes a half-finished draft and starts a new default draft after crafted work; pushing converts default output to details in progress but thrashes mid-drafts and over-pushes finished pieces; carving converts progress into crafted work but merely polishes a generic base or over-carves a finished piece. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 12, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s): s[0]=default AI output (averaged-out register, generic roboticized sheen, slop or slick slop); s[1]=details in progress (creator pushing out of default, adding specific choices and quirks); s[2]=crafted work (lapidary finish, deliberate details and personal quirks reading as discernment)', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=slop signal (machine tells, aesthetic sameness, generic default choices, or awkward mid-push draft); o[1]=iteration signal (emerging deliberate choices and partial refinement, not yet finished craft); o[2]=finished craft signal (tasteful, intentional, professional work with personal quirks)', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action: u[0]=accept and ship current draft (ships crafted work and starts next draft; locks generic slop or half-finished draft); u[1]=push model out of default (moves default to details in progress; repeated pushing thrashes, over-pushes finished work); u[2]=carve and finish details (converts progress to crafted work; ineffective on default base, over-carving degrades finish)', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over actions u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.6, 0.22, 0.04], [0.28, 0.56, 0.16], [0.12, 0.22, 0.8]], 'B': [[[0.78, 0.36, 0.66], [0.42, 0.34, 0.08], [0.32, 0.14, 0.12]], [[0.14, 0.52, 0.24], [0.4, 0.46, 0.3], [0.12, 0.48, 0.58]], [[0.08, 0.12, 0.1], [0.18, 0.2, 0.62], [0.56, 0.38, 0.3]]], 'C': [-2.15, 0.3, 2.55], 'D': [0.62, 0.26, 0.12], 'E': [0.48, 0.3, 0.22]}, 'structured_pomdp': {'matrices': {'A': [[0.6, 0.22, 0.04], [0.28, 0.56, 0.16], [0.12, 0.22, 0.8]], 'B': [[[0.78, 0.42, 0.32], [0.14, 0.4, 0.12], [0.08, 0.18, 0.56]], [[0.36, 0.34, 0.14], [0.52, 0.46, 0.48], [0.12, 0.2, 0.38]], [[0.66, 0.08, 0.12], [0.24, 0.3, 0.58], [0.1, 0.62, 0.3]]], 'C': [-2.15, 0.3, 2.55], 'D': [0.62, 0.26, 0.12], 'E': [0.48, 0.3, 0.22]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s): s[0]=default AI output (averaged-out register, generic roboticized sheen, slop or slick slop); s[1]=details in progress (creator pushing out of default, adding specific choices and quirks); s[2]=crafted work (lapidary finish, deliberate details and personal quirks reading as discernment)', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=slop signal (machine tells, aesthetic sameness, generic default choices, or awkward mid-push draft); o[1]=iteration signal (emerging deliberate choices and partial refinement, not yet finished craft); o[2]=finished craft signal (tasteful, intentional, professional work with personal quirks)', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action: u[0]=accept and ship current draft (ships crafted work and starts next draft; locks generic slop or half-finished draft); u[1]=push model out of default (moves default to details in progress; repeated pushing thrashes, over-pushes finished work); u[2]=carve and finish details (converts progress to crafted work; ineffective on default base, over-carving degrades finish)', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over actions u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': False}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': False, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': False}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s): s[0]=default AI output (averaged-out register, generic roboticized sheen, slop or slick slop); s[1]=details in progress (creator pushing out of default, adding specific choices and quirks); s[2]=crafted work (lapidary finish, deliberate details and personal quirks reading as discernment)'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=slop signal (machine tells, aesthetic sameness, generic default choices, or awkward mid-push draft); o[1]=iteration signal (emerging deliberate choices and partial refinement, not yet finished craft); o[2]=finished craft signal (tasteful, intentional, professional work with personal quirks)'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action: u[0]=accept and ship current draft (ships crafted work and starts next draft; locks generic slop or half-finished draft); u[1]=push model out of default (moves default to details in progress; repeated pushing thrashes, over-pushes finished work); u[2]=carve and finish details (converts progress to crafted work; ineffective on default base, over-carving degrades finish)'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over actions u[0], u[1], u[2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=12', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# where A[o,s] = P(o | s) maps hidden states s[0..2] to observations o[0..2] and B[u,s',s] =\n# P(s_next | s_prev, u) for action slices u[0..2] in action_next_state_previous_state order.\n# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).\n# Bayesian belief update after observing o_t following previous action u_{t-1}:\n#   q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})), normalized to sum to 1,\n# where A[o_t, :] is the likelihood row for o_t and ⊙ is elementwise multiplication.\n# Pragmatic value with C=(-2.15, 0.30, 2.55), D=(0.62, 0.26, 0.12), E=(0.48, 0.30, 0.22):\n#   EU(u) = sum_o q(o | u) C[o] = -2.15 q(o0|u) + 0.3 q(o1|u) + 2.55 q(o2|u).\n# Epistemic value, expected state information gain:\n#   IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o,s'] log( A[o,s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention) and policy posterior:\n#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic,\n#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)), u_t ~ q(pi).\n# Mechanism: pushing the model out of its default register is needed to escape generic slop, carving details converts a pushed draft into crafted work, and accepting/shipping is right only once the work is crafted; pushing a finished piece or carving a generic base backfires, while accepting too early locks in slop.\n# Exact t=0 and t=1 worked numeric values are generated in evidence/worked_examples/M45.json\n# and the manuscript table; they are not hand-copied into this model file.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 12)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Taste-Details Craft Loop'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Taste-Details Craft Loop')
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
