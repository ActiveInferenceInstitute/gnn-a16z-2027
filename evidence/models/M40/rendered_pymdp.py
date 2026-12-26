#!/usr/bin/env python3
"\npymdp 1.0.0 runner for Agentic Marketplace Mechanism\n\nThis file was generated from a GNN specification by\n``render/pymdp/pymdp_renderer.py``. It delegates the actual rollout\nto the GNN pipeline's tested execution module\n(``execute.pymdp.run_pymdp_simulation``), which in turn calls\nreal pymdp 1.0.0 (JAX-first) under the hood.\n\nModel:        Agentic Marketplace Mechanism\nDescription:  \n\nState Space:\n  - Hidden States: 3\n  - Observations:  3\n  - Actions:       3\n\nInitial matrices present in GNN spec:\n  - A (likelihood):   Present\n  - B (transitions):  Present\n  - C (preferences):  Present\n  - D (state prior):  Present\n  - E (policy prior): Present\n"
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
    A_data = [[0.5800000000000001, 0.36, 0.09], [0.3400000000000001, 0.48, 0.25], [0.08000000000000002, 0.16, 0.66]]
    B_data = [[[0.54, 0.32000000000000006, 0.68], [0.16, 0.5, 0.3], [0.18, 0.48, 0.16]], [[0.38, 0.6000000000000001, 0.24], [0.62, 0.4, 0.44], [0.5, 0.36, 0.32]], [[0.08, 0.08000000000000002, 0.08], [0.22, 0.1, 0.26], [0.32, 0.16, 0.52]]]
    C_data = [-2.1, 0.55, 2.4]
    D_data = [0.78, 0.16, 0.06]
    E_data = [0.38, 0.34, 0.28]

    # Full parsed spec, with matrices merged into initialparameterization.
    gnn_spec = {'name': 'Agentic Marketplace Mechanism', 'model_name': 'Agentic Marketplace Mechanism', 'description': "A two-sided marketplace platform designer chooses whether to treat agents like human users (u[0]), block or restrict agents into a gated lane (u[1]), or design an agent-native mechanism with richer interfaces and shared offer visibility (u[2]) while market quality of the agent channel is hidden. Hidden states are a legacy or blocked channel s[0], a rich interface without shared offers s[1] where agents can disclose selectively but cannot see each other's offers, and an agent-native mechanism s[2] with shared offer boards; observations o[0] strained interaction, o[1] partial agent fit, and o[2] well-run market are noisy because legacy friction can look strained, selective disclosure without offer visibility creates hold-ups, and experimental churn contradicts a clean native market. In this v5 refinement A sharpens that distortion: legacy s[0] reads strained 0.58 and partial 0.34; rich-without-offers s[1] reads strained 0.36 and partial 0.48 because hidden-offer races are visible, while native s[2] reads well-run 0.66. C=(-2.1, 0.55, 2.4) ranks a well-run agent market above partial fit above strain, D=(0.78, 0.16, 0.06) starts mostly legacy because platforms so far treated agents as humans or blocked them, and E=(0.38, 0.34, 0.28) carries incumbent human-style and blocking habits. B gives distinct mechanisms: human-style treatment slowly reaches partial fit and consolidates it but erodes native mechanisms; restricted gating restores order only from chaotic legacy and breaks richer channels; native design stalls from legacy, converts partial fit only modestly (s2 0.26) amid experimental churn, and sustains s2 (0.52) imperfectly. This is an illustrative 3x3x3 categorical POMDP, not an empirical forecast of agentic marketplace design.", 'gnn_section': 'ActInfPOMDP', 'model_parameters': {'b_tensor_order': 'next_state_previous_state_action', 'num_hidden_states': 3, 'num_obs': 3, 'num_actions': 3, 'num_timesteps': 15, 'gamma': 16.0, 'num_state_factors': 2, 'num_modalities': 1, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s): s[0]=legacy or blocked agent channel (agents forced through human UI or blocked; thin interface); s[1]=rich interface without shared offers (selective disclosure possible, no global offer visibility); s[2]=agent-native mechanism (rich interface plus shared offer board for agent-to-agent negotiation)', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=strained agent interaction (failed, blocked, or adversarial flows); o[1]=partial agent fit (agents act and disclose selectively but cannot easily compare offers); o[2]=well-run agent market (buyer and seller agents negotiate terms smoothly)', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action: u[0]=treat agents as humans (safe human-style baseline; opens partial fit from legacy, erodes native mechanism); u[1]=block or restrict agents (gated lane restores order from chaotic legacy but severs richer channels); u[2]=design agent-native mechanism (adds shared offer visibility; experimental churn from partial and native states)', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over actions u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'passive_model': False, 'simulation_params': {}}, 'initialparameterization': {'A': [[0.5800000000000001, 0.36, 0.09], [0.3400000000000001, 0.48, 0.25], [0.08000000000000002, 0.16, 0.66]], 'B': [[[0.54, 0.32000000000000006, 0.68], [0.16, 0.5, 0.3], [0.18, 0.48, 0.16]], [[0.38, 0.6000000000000001, 0.24], [0.62, 0.4, 0.44], [0.5, 0.36, 0.32]], [[0.08, 0.08000000000000002, 0.08], [0.22, 0.1, 0.26], [0.32, 0.16, 0.52]]], 'C': [-2.1, 0.55, 2.4], 'D': [0.78, 0.16, 0.06], 'E': [0.38, 0.34, 0.28]}, 'structured_pomdp': {'matrices': {'A': [[0.58, 0.36, 0.09], [0.34, 0.48, 0.25], [0.08, 0.16, 0.66]], 'B': [[[0.54, 0.16, 0.18], [0.38, 0.62, 0.5], [0.08, 0.22, 0.32]], [[0.32, 0.5, 0.48], [0.6, 0.4, 0.36], [0.08, 0.1, 0.16]], [[0.68, 0.3, 0.16], [0.24, 0.44, 0.32], [0.08, 0.26, 0.52]]], 'C': [-2.1, 0.55, 2.4], 'D': [0.78, 0.16, 0.06], 'E': [0.38, 0.34, 0.28]}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.58, 0.36, 0.09], [0.34, 0.48, 0.25], [0.08, 0.16, 0.66]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'state_factors': [{'name': 's', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s): s[0]=legacy or blocked agent channel (agents forced through human UI or blocked; thin interface); s[1]=rich interface without shared offers (selective disclosure possible, no global offer visibility); s[2]=agent-native mechanism (rich interface plus shared offer board for agent-to-agent negotiation)', 'index': 0, 'role': 'factor'}, {'name': 's_prime', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')", 'index': 1, 'role': 'bookkeeping'}], 'observation_modalities': [{'name': 'o', 'size': 3, 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=strained agent interaction (failed, blocked, or adversarial flows); o[1]=partial agent fit (agents act and disclose selectively but cannot easily compare offers); o[2]=well-run agent market (buyer and seller agents negotiate terms smoothly)', 'index': 0, 'role': 'factor'}], 'control_factors': [{'name': 'u', 'size': 1, 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action: u[0]=treat agents as humans (safe human-style baseline; opens partial fit from legacy, erodes native mechanism); u[1]=block or restrict agents (gated lane restores order from chaotic legacy but severs richer channels); u[2]=design agent-native mechanism (adds shared offer visibility; experimental churn from partial and native states)', 'index': 0, 'role': 'factor'}, {'name': 'π', 'size': 3, 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over actions u[0], u[1], u[2]', 'index': 1, 'role': 'bookkeeping'}], 'adapter_notes': []}, 'matrix_provenance': {'A': {'source': 'InitialParameterization', 'shape': [3, 3], 'derived': True, 'normalization': 'declared_precision_mass_correction', 'source_values': [[0.58, 0.36, 0.09], [0.34, 0.48, 0.25], [0.08, 0.16, 0.66]]}, 'B': {'source': 'InitialParameterization', 'shape': [3, 3, 3], 'derived': True, 'declared_order': ['action', 'next_state', 'previous_state'], 'declared_order_explicit': True, 'claimed_slice_convention': 'rows_next_columns_previous', 'detected_order': ['action', 'next_state', 'previous_state'], 'canonical_order': 'next_state_previous_state_action', 'contradiction': False, 'reason': None, 'source_order': 'action_next_state_previous_state', 'orientation_transformed': True, 'normalized': True}, 'C': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'D': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}, 'E': {'source': 'InitialParameterization', 'shape': [3], 'derived': False}}, 'canonical_pomdp_schema': 'canonical_pomdp_v1', 'variables': [{'name': 's', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Current belief q(s): s[0]=legacy or blocked agent channel (agents forced through human UI or blocked; thin interface); s[1]=rich interface without shared offers (selective disclosure possible, no global offer visibility); s[2]=agent-native mechanism (rich interface plus shared offer board for agent-to-agent negotiation)'}, {'name': 's_prime', 'dimensions': [3, 1], 'type': 'float', 'comment': "Predicted next-state belief q(s')"}, {'name': 't', 'dimensions': [1], 'type': 'float', 'comment': 'Discrete time step'}, {'name': 'o', 'dimensions': [3, 1], 'type': 'float', 'comment': 'Observation: o[0]=strained agent interaction (failed, blocked, or adversarial flows); o[1]=partial agent fit (agents act and disclose selectively but cannot easily compare offers); o[2]=well-run agent market (buyer and seller agents negotiate terms smoothly)'}, {'name': 'u', 'dimensions': [1], 'type': 'float', 'comment': 'Chosen action: u[0]=treat agents as humans (safe human-style baseline; opens partial fit from legacy, erodes native mechanism); u[1]=block or restrict agents (gated lane restores order from chaotic legacy but severs richer channels); u[2]=design agent-native mechanism (adds shared offer visibility; experimental churn from partial and native states)'}, {'name': 'π', 'dimensions': [3], 'type': 'float', 'comment': 'Policy posterior over actions u[0], u[1], u[2]'}], 'connections': [{'source': 'D', 'relation': '>', 'target': 's'}, {'source': 's', 'relation': '-', 'target': 'A'}, {'source': 'A', 'relation': '-', 'target': 'o'}, {'source': 's', 'relation': '>', 'target': 's_prime'}, {'source': 's', 'relation': '-', 'target': 'B'}, {'source': 'C', 'relation': '>', 'target': 'G'}, {'source': 'E', 'relation': '>', 'target': 'π'}, {'source': 'G', 'relation': '>', 'target': 'π'}, {'source': 'π', 'relation': '>', 'target': 'u'}, {'source': 'B', 'relation': '>', 'target': 'u'}, {'source': 'u', 'relation': '>', 'target': 's_prime'}], 'ontology_mapping': {'A': 'LikelihoodMatrix', 'B': 'TransitionMatrix', 'C': 'LogPreferenceVector', 'D': 'PriorOverHiddenStates', 'E': 'Habit', 'G': 'ExpectedFreeEnergy', 's': 'HiddenState', 's_prime': 'NextHiddenState', 'o': 'Observation', 'π': 'PolicyVector', 'u': 'Action', 't': 'Time'}, 'time': 'Time=t\nDynamic\nDiscrete\nModelTimeHorizon=15', 'equations': "# Generative model: P(o_t, s_t, u_t) = P(s_0) prod_t P(s_t | s_{t-1}, u_{t-1}) P(o_t | s_t),\n# where A[o,s] = P(o | s) maps hidden states s[0..2] to observations o[0..2] and B[u,s',s] =\n# P(s_next | s_prev, u) for action slices u[0..2] in action_next_state_previous_state order.\n# Prediction after action u: q(s') = B[u] q(s), and q(o | u) = A q(s') = A B[u] q(s).\n# Bayesian belief update after observing o_t following previous action u_{t-1}:\n#   q(s_t) ∝ A[o_t, :] ⊙ (B[u_{t-1}] q(s_{t-1})), normalized to sum to 1,\n# where A[o_t, :] is the likelihood row for o_t and ⊙ is elementwise multiplication.\n# Pragmatic value with C=(-2.10, 0.55, 2.40), D=(0.78, 0.16, 0.06), E=(0.38, 0.34, 0.28):\n#   EU(u) = sum_o q(o | u) C[o] = -2.1 q(o0|u) + 0.55 q(o1|u) + 2.4 q(o2|u).\n# Epistemic value, expected state information gain:\n#   IG(u) = I(S'; O) = sum_{s',o} q(s' | u) A[o,s'] log( A[o,s'] / q(o | u) ).\n# One-step negative expected free energy (PyMDP 1.0 sign convention) and policy posterior:\n#   neg-EFE(u) = EU(u) + IG(u), where EU is pragmatic and IG is epistemic,\n#   q(pi = u) ∝ E[u] exp(16 * neg-EFE(u)) / sum_v E[v] exp(16 * neg-EFE(v)), u_t ~ q(pi).\n# Mechanism: human-style treatment is a slow safe path to partial fit that erodes native mechanisms; restricted gating is legacy-only containment that backfires on richer channels; agent-native design is the only route to shared-offer markets but stalls from legacy and carries experimental churn from partial and native states.\n# Exact t=0 and t=1 worked numeric values are generated in evidence/worked_examples/M40.json\n# and the manuscript table; they are not hand-copied into this model file.", 'source_file': 'model.gnn.md'}
    gnn_spec.setdefault("initialparameterization", {})
    if A_data is not None: gnn_spec["initialparameterization"]["A"] = A_data
    if B_data is not None: gnn_spec["initialparameterization"]["B"] = B_data
    if C_data is not None: gnn_spec["initialparameterization"]["C"] = C_data
    if D_data is not None: gnn_spec["initialparameterization"]["D"] = D_data
    if E_data is not None: gnn_spec["initialparameterization"]["E"] = E_data
    gnn_spec.setdefault("model_parameters", {})
    gnn_spec["model_parameters"].setdefault("num_timesteps", 15)

    output_dir = Path(os.environ.get("PYMDP_OUTPUT_DIR", 'output/pymdp_simulations/Agentic Marketplace Mechanism'))
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info('Running pymdp 1.0.0 rollout for Agentic Marketplace Mechanism')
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
