# Interoperability chains

This directory holds the declarative cross-model interoperability layer for
`gnn-a16z-2027`. The runtime lives in
[`src/gnn_a16z_2027/interop.py`](../src/gnn_a16z_2027/interop.py), the CLI in
[`scripts/run_interop.py`](../scripts/run_interop.py), the full protocol/equations in
[`docs/interoperability.md`](../docs/interoperability.md), and the robustness/sensitivity
analysis in [`docs/interop_sensitivity.md`](../docs/interop_sensitivity.md).

> **Epistemic status.** Response rates are mechanism demonstrations on illustrative
> factored categorical POMDPs, not empirical evidence for a16z's theses, forecasts, or effect sizes. Legacy three-slot edge mappings are projected deterministically onto factored action and joint-observation ranges by the runtime.

## What is here

- `chains.yaml` — 6 `section_loop` chains that partition `M01`–`M46` exactly once in
  narrative order, plus 5 cross-domain `spanning_loop` chains (5–6 nodes each). Together
  they define 11 chains and 63 typed edges; each edge's `semantic_type` is one of the
  target model's declared `consumes` port types, and non-identity mappings are documented
  in their rationales.
- Results are written to [`../evidence/interop_results.json`](../evidence/interop_results.json)
  by a real full run of `scripts/run_interop.py`; they are never hand-edited. The
  sensitivity conditions are written to
  [`../evidence/interop_sensitivity.json`](../evidence/interop_sensitivity.json) by
  `scripts/run_interop_sensitivity.py`.

## Chain YAML format

```yaml
chains:
  - id: "section-1-intelligence-gets-physical"
    title: "Section 1 — Intelligence Gets Physical: from cost-down volume to bits-to-atoms"
    kind: "section_loop"          # or "spanning_loop"
    rationale: >-                 # why the chain exists as a narrative
      ...
    steps: [M01, M02, M03, M04, M05]
    seeds: [0, 1, 2, 3, 4, 5, 6, 7]
    edges:
      - from: M01
        to: M02
        semantic_type: option     # capability|risk|trust|resource|evidence|coordination|
                                  # market|attention|state|option|outcome|information
        mapping: [0, 1, 2]        # upstream action index -> downstream observation index
        rationale: >-             # 1-2 sentences: why this upstream decision informs downstream
          ...
```

Edge rules: `from`/`to` must be in `steps`; edges must run forward in `steps` order;
each node has at most one incoming edge; `mapping` must be a permutation of `[0,1,2]`
(identity is the default; non-identity permutations need an explicit narrative
justification in the rationale). A single-node chain with a self-edge (`from == to`) is
supported as lagged feedback for temporary tests (at `t = 0` the node bootstraps
generatively, then reads its previous action mapped to an observation).

A minimal temporary self-edge chain using only the complete M01 fixture:

```yaml
chains:
  - id: m01-self-probe
    title: M01 self-feedback probe
    kind: spanning_loop
    rationale: Feeds M01's previous action back to itself as an observation.
    steps: [M01]
    seeds: [0, 1]
    edges:
      - from: M01
        to: M01
        semantic_type: state
        mapping: [0, 1, 2]
        rationale: A production commitment read back as a cost-curve observation.
```

## Port semantics in one paragraph

Each model exposes its chosen action index (`u ∈ {0,1,2}`) and consumes incoming actions
as observation indices (`o ∈ {0,1,2}`) through the edge mapping. Root nodes run
generatively (state from `D`, observation from `A`, action from the active-inference
policy, next state from `B`). A coupled child maps its parent's same-step action to its
observation, updates its belief, chooses its action, and propagates its belief prior
through `B`; it does not sample observations from its own state. Every node is also run as
an uncoupled generative baseline for the same seed/steps, with aligned action-sampling RNG
streams, and each edge reports the fraction of seed-steps where the downstream coupled
action differs from its baseline action.

## Commands

```sh
export GNN_HOME=/path/to/Generalized_Notation_Notation
PY="$GNN_HOME/.venv/bin/python"

# Full real run with defaults: T=24, seeds 0-7, out evidence/interop_results.json
"$PY" scripts/run_interop.py

# Explicit overrides / partial mode (skips chains with missing model files)
"$PY" scripts/run_interop.py --steps 12 --seeds 0,1 --out /tmp/interop_probe.json --json-summary
"$PY" scripts/run_interop.py --allow-partial --out /tmp/interop_partial.json

# Sensitivity evidence and default confirmation
"$PY" scripts/run_interop_sensitivity.py --verbose
"$PY" scripts/run_interop_sensitivity.py --check

# Tests and lint
GNN_HOME="$GNN_HOME" PYTHONPATH=src "$PY" -m pytest tests/test_interop.py tests/test_interop_sensitivity.py -q
uv sync --extra dev
GNN_HOME="$GNN_HOME" uv run pytest tests/test_interop.py tests/test_interop_sensitivity.py -q
uv run ruff check src/gnn_a16z_2027/interop.py scripts/run_interop.py tests/test_interop.py
```

`--seeds` takes a comma- or space-separated integer list (a single integer is one seed).
Full mode requires all 46 codes covered and every referenced model present and valid;
`--allow-partial` skips only chains with missing model files, still fails on present-but-
invalid models, reports uncovered codes, and fails cleanly if no chain is runnable.

See [`docs/interoperability.md`](../docs/interoperability.md) for the exact EFE equations,
chain tables, result schema, checked-in run statistics, and the limits of what response
rates do and do not establish.
