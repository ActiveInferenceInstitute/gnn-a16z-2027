"""Tests for the cross-model interoperability runtime, chains, and CLI.

These tests run without the external GNN CLI. When GNN_HOME or GNN_BIN is
set, one optional test cross-checks M01's parsed A/B/C/D/E against
``gnn extract --json``; it is skipped otherwise.
"""

from __future__ import annotations

import copy
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from gnn_a16z_2027 import gnn, interop  # noqa: E402
from gnn_a16z_2027.active_inference import validate_matrices  # noqa: E402
from gnn_a16z_2027.interop import (  # noqa: E402
    Chain,
    ChainValidationError,
    CoverageError,
    Edge,
    InteropError,
    ModelNotFoundError,
    ModelParseError,
    coverage_report,
    expected_free_energy_components,
    load_chains,
    load_model,
    make_model,
    parse_chains,
    parse_model_file,
    parse_model_text,
    parse_seeds_option,
    policy_from_belief,
    predict_next_belief,
    run_chain,
    run_interop,
    update_belief,
)
from gnn_a16z_2027.paths import (  # noqa: E402
    IDEAS_DIR,
    INTEROP_DIR,
    TEMPLATES_DIR,
    corpus_ideas,
    dump_yaml,
    load_yaml,
)

ALL_CODES = [f"M{n:02d}" for n in range(1, 47)]
M01_MODEL_PATH = IDEAS_DIR / "M01_cost-down-everything" / "model.gnn.md"
M01_SLUG = "cost-down-everything"

# Valid 3x3x3 blocks used by parser mutation tests (the M01/template numbers).
BASE_BLOCKS: dict[str, str] = {
    "A": """A={
  (0.80, 0.15, 0.05),
  (0.15, 0.70, 0.20),
  (0.05, 0.15, 0.75)
}""",
    "B": """B={
  ( (0.80, 0.10, 0.05),
    (0.20, 0.75, 0.15),
    (0.00, 0.15, 0.80) ),
  ( (0.50, 0.05, 0.00),
    (0.45, 0.55, 0.10),
    (0.05, 0.40, 0.90) ),
  ( (0.35, 0.00, 0.00),
    (0.40, 0.45, 0.05),
    (0.25, 0.55, 0.95) )
}""",
    "C": "C={(-2.0, 0.0, 2.0)}",
    "D": "D={(0.70, 0.20, 0.10)}",
    "E": "E={(0.34, 0.33, 0.33)}",
}


def _gnn_text(
    *,
    blocks: dict[str, str] | None = None,
    include: tuple[str, ...] = ("A", "B", "C", "D", "E"),
    tensor_order: str | None = interop.TENSOR_ORDER,
    extra_params: str = "",
) -> str:
    use = dict(BASE_BLOCKS)
    if blocks:
        use.update(blocks)
    initial = "\n\n".join(use[name] for name in include if name in use)
    if tensor_order is None:
        order_line = ""
    else:
        order_line = f"b_tensor_order: {tensor_order}\n"
    return f"""# GNN Model: Parser Fixture

## GNNSection

ActInfPOMDP

## GNNVersionAndFlags

GNN v1

## ModelName

Parser Fixture

## InitialParameterization

{initial}

## Equations

# fixture

## Time

Time=t
Dynamic
Discrete
ModelTimeHorizon=12

## ModelParameters

{order_line}num_hidden_states: 3
num_obs: 3
num_actions: 3
num_timesteps: 12
{extra_params}
## Signature

pending
"""


def _self_edge_chain(
    *,
    chain_id: str = "m01-self-probe",
    mapping: tuple[int, int, int] = (0, 1, 2),
    seeds: tuple[int, ...] = tuple(range(8)),
) -> Chain:
    return Chain(
        id=chain_id,
        title="M01 self-feedback probe",
        kind="spanning_loop",
        rationale="Feeds M01's previous action back to itself as an observation.",
        steps=("M01",),
        seeds=seeds,
        edges=(
            Edge(
                from_code="M01",
                to_code="M01",
                semantic_type="state",
                mapping=mapping,
                rationale="A production commitment read back as a cost-curve observation.",
            ),
        ),
    )


def _raw_chain(**overrides: Any) -> dict[str, Any]:
    chain: dict[str, Any] = {
        "id": "temp-chain",
        "title": "Temporary chain",
        "kind": "spanning_loop",
        "rationale": "A temporary chain used by tests.",
        "steps": ["M01", "M02"],
        "seeds": [0, 1],
        "edges": [
            {
                "from": "M01",
                "to": "M02",
                "semantic_type": "state",
                "mapping": [0, 1, 2],
                "rationale": "M01's action is a meaningful observation for M02.",
            }
        ],
    }
    chain.update(overrides)
    return chain


def _write_temp_models_dir(tmp_path: Path, codes: list[str]) -> Path:
    """Temp models dir with M01's real model copied under each requested code."""
    ideas = {idea["code"]: idea for idea in corpus_ideas()}
    models_dir = tmp_path / "models"
    text = M01_MODEL_PATH.read_text(encoding="utf-8")
    for code in codes:
        idea = ideas[code]
        dest = models_dir / f"{code}_{idea['slug']}" / "model.gnn.md"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text, encoding="utf-8")
    return models_dir


def _flatten(value: Any) -> list[float]:
    if isinstance(value, (list, tuple)):
        out: list[float] = []
        for item in value:
            out.extend(_flatten(item))
        return out
    return [float(value)]


class _FixedRng:
    """Duck-typed RNG that always returns one fixed uniform draw."""

    def __init__(self, draw: float) -> None:
        self.draw = draw

    def random(self) -> float:
        return self.draw


# ---------------------------------------------------------------------------
# Parser tests
# ---------------------------------------------------------------------------


def test_parse_m01_matrices() -> None:
    model = parse_model_file(M01_MODEL_PATH, code="M01")
    assert model.code == "M01"
    assert model.name == "Cost-Down Learning Curve"
    n_states, n_obs, n_actions = model.n_states, model.n_obs, model.n_actions
    assert 2 <= n_states <= 12 and 2 <= n_obs <= 12 and 2 <= n_actions <= 4
    assert len(model.A) == n_obs and all(len(row) == n_states for row in model.A)
    assert len(model.B) == n_actions
    assert all(len(sl) == n_states and all(len(row) == n_states for row in sl) for sl in model.B)
    assert len(model.C) == n_obs and len(model.D) == n_states and len(model.E) == n_actions
    validate_matrices(model.A, model.B, model.C, model.D, model.E)
    assert sum(model.E) == pytest.approx(1.0)
    assert len(set(model.D)) >= 1


def test_parse_template_is_canonical_and_distinct_from_refined_m01() -> None:
    template = parse_model_file(TEMPLATES_DIR / "model_factored.gnn.md")
    m01 = parse_model_file(M01_MODEL_PATH, code="M01")
    assert template.factorized and len(template.factors) == 2
    assert len(template.A) == template.n_obs and len(template.A[0]) == template.n_states
    assert len(template.B) == template.n_actions
    assert all(
        sum(template.B[u][nxt][prev] for nxt in range(template.n_states)) == pytest.approx(1.0)
        for u in range(template.n_actions)
        for prev in range(template.n_states)
    )
    assert len(template.C) == template.n_obs and len(template.D) == template.n_states
    assert len(template.E) == template.n_actions
    validate_matrices(template.A, template.B, template.C, template.D, template.E)
    # The generic template stays illustrative/baseline; refined model matrices are
    # authored per idea and must not be identical to the template.
    assert template.A != m01.A
    assert template.B != m01.B


def test_parser_accepts_inline_comments_and_spacing() -> None:
    blocks = dict(BASE_BLOCKS)
    blocks["A"] = """A = {  # inline header comment
      (0.80, 0.15, 0.05),  # row 0
      (0.15, 0.70, 0.20),
      (0.05, 0.15, 0.75)
    }"""
    blocks["C"] = "C = { -2.0, 0.0, 2.0 }  # flat vector form"
    model = parse_model_text(_gnn_text(blocks=blocks))
    assert model.A == (
        (0.80, 0.15, 0.05),
        (0.15, 0.70, 0.20),
        (0.05, 0.15, 0.75),
    )
    assert model.C == (-2.0, 0.0, 2.0)


def test_parse_model_file_missing_raises(tmp_path: Path) -> None:
    with pytest.raises(ModelNotFoundError):
        parse_model_file(tmp_path / "does_not_exist.gnn.md")
    with pytest.raises(ModelNotFoundError):
        load_model("M01", tmp_path)


@pytest.mark.parametrize(
    ("blocks", "include", "tensor_order", "match"),
    [
        (
            {"A": "A={ (0.8, 0.2), (0.2, 0.8) }"},
            ("A", "B", "C", "D", "E"),
            interop.TENSOR_ORDER,
            "state dimension",
        ),
        (
            {"A": "A={ (0.70, 0.15, 0.05), (0.15, 0.70, 0.20), (0.05, 0.15, 0.75) }"},
            ("A", "B", "C", "D", "E"),
            interop.TENSOR_ORDER,
            "column 0 sums",
        ),
        (
            {"A": "A={ (-0.10, 0.15, 0.05), (0.95, 0.70, 0.20), (0.15, 0.15, 0.75) }"},
            ("A", "B", "C", "D", "E"),
            interop.TENSOR_ORDER,
            "not a probability",
        ),
        (
            {"B": "B={ ((0.8, 0.1, 0.05), (0.2, 0.75, 0.15), (0.0, 0.15, 0.8)) }"},
            ("A", "B", "C", "D", "E"),
            interop.TENSOR_ORDER,
            "E must have",
        ),
        (
            {
                "B": """B={
  ( (0.70, 0.10, 0.05), (0.20, 0.75, 0.15), (0.00, 0.15, 0.80) ),
  ( (0.50, 0.05, 0.00), (0.45, 0.55, 0.10), (0.05, 0.40, 0.90) ),
  ( (0.35, 0.00, 0.00), (0.40, 0.45, 0.05), (0.25, 0.55, 0.95) )
}"""
            },
            ("A", "B", "C", "D", "E"),
            interop.TENSOR_ORDER,
            "action 0 previous-state column 0 sums",
        ),
        (
            {"C": "C={(-2.0, 2.0)}"},
            ("A", "B", "C", "D", "E"),
            interop.TENSOR_ORDER,
            "must have 3 entries",
        ),
        (
            {"D": "D={(0.70, 0.20, 0.20)}"},
            ("A", "B", "C", "D", "E"),
            interop.TENSOR_ORDER,
            "D probabilities sum",
        ),
        (
            {"E": "E={(0.50, 0.50, 0.10)}"},
            ("A", "B", "C", "D", "E"),
            interop.TENSOR_ORDER,
            "E probabilities sum",
        ),
        (
            {"E": "E={(-0.10, 0.60, 0.50)}"},
            ("A", "B", "C", "D", "E"),
            interop.TENSOR_ORDER,
            "must lie in",
        ),
        (
            {},
            ("A", "B", "C", "E"),
            interop.TENSOR_ORDER,
            "missing matrices.*D",
        ),
        (
            {},
            ("A", "B", "C", "D", "E"),
            "previous_state_next_state_action",
            "unsupported b_tensor_order",
        ),
        (
            {},
            ("A", "B", "C", "D", "E"),
            None,
            "must declare b_tensor_order",
        ),
    ],
)
def test_parser_rejects_invalid_shapes_probabilities_and_order(
    blocks: dict[str, str],
    include: tuple[str, ...],
    tensor_order: str | None,
    match: str,
) -> None:
    text = _gnn_text(blocks=blocks, include=include, tensor_order=tensor_order)
    with pytest.raises(ModelParseError, match=match):
        parse_model_text(text)


def test_parser_rejects_malformed_literals() -> None:
    with pytest.raises(ModelParseError):
        parse_model_text(_gnn_text(blocks={"A": "A={ (0.8, 0.2, 0.0) (0.2, 0.8, 0.0), (0.0, 0.0, 1.0) }"}))
    with pytest.raises(ModelParseError):
        parse_model_text(_gnn_text(blocks={"C": "C={(-2.0, 0.0, 2.0)};"}))
    with pytest.raises(ModelParseError):
        parse_model_text(
            "## InitialParameterization\n\nA={}\n\n## ModelParameters\nb_tensor_order: action_next_state_previous_state\n"
        )


# ---------------------------------------------------------------------------
# Agent tests
# ---------------------------------------------------------------------------


def test_belief_update_and_policy_respond_to_observations() -> None:
    model = parse_model_file(M01_MODEL_PATH, code="M01")
    prior = list(model.D)
    n_actions, n_obs = model.n_actions, model.n_obs
    b0 = update_belief(model, prior, 0)
    b_last = update_belief(model, prior, n_obs - 1)
    assert sum(b0) == pytest.approx(1.0)
    assert sum(b_last) == pytest.approx(1.0)
    assert all(0.0 <= x <= 1.0 for x in b0 + b_last)

    p0 = policy_from_belief(model, b0)
    p_last = policy_from_belief(model, b_last)
    assert len(p0) == n_actions and len(p_last) == n_actions
    assert sum(p0) == pytest.approx(1.0)
    assert sum(p_last) == pytest.approx(1.0)
    assert all(0.0 <= x <= 1.0 for x in p0 + p_last)

    comps = expected_free_energy_components(model, b0)
    assert [c["action"] for c in comps] == list(range(n_actions))
    for comp in comps:
        assert sum(comp["predicted_next_state"]) == pytest.approx(1.0)
        assert sum(comp["predicted_observation"]) == pytest.approx(1.0)
        assert comp["state_info_gain"] >= 0.0
        assert comp["expected_free_energy"] == pytest.approx(
            -(comp["expected_utility"] + comp["state_info_gain"] + comp["habit_log"])
        )


def test_belief_prior_propagates_through_b_and_agent_step() -> None:
    model = parse_model_file(M01_MODEL_PATH, code="M01")
    b = update_belief(model, model.D, 0)
    next_priors = [predict_next_belief(model, b, u) for u in range(model.n_actions)]
    for prior in next_priors:
        assert sum(prior) == pytest.approx(1.0)
    assert any(p != next_priors[0] for p in next_priors[1:])

    agent = interop.ActiveInferenceAgent(model, action_rng=interop.random.Random(7))
    step = agent.step(0)
    assert step.observation == 0
    assert 0 <= step.action < model.n_actions
    assert step.belief == pytest.approx(b)
    assert agent.prior == pytest.approx(next_priors[step.action])
    assert agent.steps_taken == 1


def test_habit_prior_zero_masks_action() -> None:
    m01 = parse_model_file(M01_MODEL_PATH, code="M01")
    habit = [1.0] + [0.0] * (m01.n_actions - 1)
    model = make_model(m01.A, m01.B, m01.C, m01.D, tuple(habit))
    b = update_belief(model, model.D, 0)
    expected_policy = [1.0] + [0.0] * (m01.n_actions - 1)
    assert policy_from_belief(model, b) == pytest.approx(expected_policy)
    comps = expected_free_energy_components(model, b)
    assert comps[0]["habit_log"] == pytest.approx(0.0)
    assert all(c["habit_log"] is None for c in comps[1:])
    assert all(c["expected_free_energy"] is None for c in comps[1:])


def test_repo_chains_cover_all_46_once_in_section_narrative_order() -> None:
    chains = load_chains(INTEROP_DIR / "chains.yaml")
    section_loops = [c for c in chains if c.kind == "section_loop"]
    spanning_loops = [c for c in chains if c.kind == "spanning_loop"]
    assert len(section_loops) == 6
    assert len(spanning_loops) >= 3

    # Six section loops partition M01-M46 exactly once in corpus narrative order.
    assert [code for chain in section_loops for code in chain.steps] == ALL_CODES
    expected_groups = [
        [f"M{n:02d}" for n in range(1, 6)],
        [f"M{n:02d}" for n in range(6, 14)],
        [f"M{n:02d}" for n in range(14, 22)],
        [f"M{n:02d}" for n in range(22, 29)],
        [f"M{n:02d}" for n in range(29, 37)],
        [f"M{n:02d}" for n in range(37, 47)],
    ]
    assert [list(chain.steps) for chain in section_loops] == expected_groups

    ideas_by_code = {idea["code"]: idea for idea in corpus_ideas()}
    for chain in chains:
        assert chain.id
        assert chain.title
        assert chain.rationale
        assert len(chain.steps) >= 1
        assert chain.seeds == tuple(range(8))
        assert chain.edges, f"{chain.id} needs edges"
        for edge in chain.edges:
            assert edge.from_code in chain.steps
            assert edge.to_code in chain.steps
            assert edge.semantic_type in interop.SEMANTIC_TYPES
            assert len(edge.mapping) == 3
            assert sorted(edge.mapping) == [0, 1, 2]
            assert all(isinstance(x, int) and x in (0, 1, 2) for x in edge.mapping)
            assert len(edge.rationale) > 30
        if chain.kind == "section_loop":
            # Linear narrative path in section order.
            assert len(chain.edges) == len(chain.steps) - 1
            for i, edge in enumerate(chain.edges):
                assert edge.from_code == chain.steps[i]
                assert edge.to_code == chain.steps[i + 1]
        else:
            assert 4 <= len(chain.steps) <= 8
            sections = {ideas_by_code[code]["section"] for code in chain.steps}
            assert len(sections) >= 2, f"{chain.id} should cut across sections"

    coverage = coverage_report(chains)
    assert coverage == {
        "models_expected": 46,
        "models_covered": ALL_CODES,
        "uncovered": [],
        "chains_covering_all": True,
    }


def test_edge_semantic_types_match_target_consumes_ports() -> None:
    chains = load_chains(INTEROP_DIR / "chains.yaml")
    sections: dict[str, dict[str, Any]] = {}
    for idea in corpus_ideas():
        code = idea["code"]
        section_path = IDEAS_DIR / f"{code}_{idea['slug']}" / "section.yaml"
        sections[code] = load_yaml(section_path)
    for chain in chains:
        for edge in chain.edges:
            consumes = {
                port["semantic_type"]
                for port in sections[edge.to_code]["interoperability"]["consumes"]
            }
            assert edge.semantic_type in consumes, (
                f"{chain.id} {edge.from_code}->{edge.to_code}: "
                f"semantic_type={edge.semantic_type!r} not in target consumes {sorted(consumes)}"
            )


def test_non_identity_mappings_are_documented_permutations() -> None:
    chains = load_chains(INTEROP_DIR / "chains.yaml")
    non_identity = [edge for chain in chains for edge in chain.edges if list(edge.mapping) != [0, 1, 2]]
    assert non_identity, "at least one narratively justified non-identity mapping is expected"
    for edge in non_identity:
        assert sorted(edge.mapping) == [0, 1, 2]
        assert "mapping" in edge.rationale.lower()


def test_parse_chains_rejects_invalid_edges_and_steps() -> None:
    valid = _raw_chain()
    chain = parse_chains({"chains": [valid]})[0]
    assert chain.steps == ("M01", "M02")
    assert chain.edges[0].mapping == (0, 1, 2)

    # A self-edge single-node temp chain is valid.
    self_raw = _raw_chain(
        id="m01-self",
        steps=["M01"],
        edges=[
            {
                "from": "M01",
                "to": "M01",
                "semantic_type": "state",
                "mapping": [0, 1, 2],
                "rationale": "M01's previous action becomes its next observation.",
            }
        ],
    )
    parsed_self = parse_chains({"chains": [self_raw]})
    assert parsed_self[0].edges[0].from_code == "M01"
    assert parsed_self[0].edges[0].to_code == "M01"

    bad_edges = [
        {"semantic_type": "not-a-type"},
        {"mapping": [0, 0, 1]},
        {"mapping": [0, 1]},
        {"mapping": [0, 1, 3]},
        {"rationale": ""},
        {"from": "M02", "to": "M01"},
        {"from": "M99", "to": "M02"},
    ]
    for override in bad_edges:
        edge = dict(valid["edges"][0])
        edge.update(override)
        with pytest.raises(ChainValidationError):
            parse_chains({"chains": [_raw_chain(edges=[edge])]})

    # Duplicate edges, duplicate steps, wrong kind, empty edges, bad seeds.
    with pytest.raises(ChainValidationError):
        parse_chains({"chains": [_raw_chain(edges=[valid["edges"][0], valid["edges"][0]])]})
    with pytest.raises(ChainValidationError):
        parse_chains({"chains": [_raw_chain(steps=["M01", "M01"])]})
    with pytest.raises(ChainValidationError):
        parse_chains({"chains": [_raw_chain(kind="cycle")]})
    with pytest.raises(ChainValidationError):
        parse_chains({"chains": [_raw_chain(edges=[])]})
    with pytest.raises(ChainValidationError):
        parse_chains({"chains": [_raw_chain(seeds=[])]})
    with pytest.raises(ChainValidationError):
        parse_chains({"chains": [_raw_chain(seeds=["zero"])]})
    with pytest.raises(ChainValidationError):
        parse_chains({"chains": [_raw_chain(id="dup"), _raw_chain(id="dup")]})

    # Two incoming edges into one child is rejected.
    two_in = _raw_chain(
        steps=["M01", "M02", "M03"],
        edges=[
            {
                "from": "M01",
                "to": "M03",
                "semantic_type": "state",
                "mapping": [0, 1, 2],
                "rationale": "M01 feeds M03.",
            },
            {
                "from": "M02",
                "to": "M03",
                "semantic_type": "state",
                "mapping": [0, 1, 2],
                "rationale": "M02 also feeds M03.",
            },
        ],
    )
    with pytest.raises(ChainValidationError, match="multiple incoming"):
        parse_chains({"chains": [two_in]})


def test_coverage_failure_when_a_code_is_missing(tmp_path: Path) -> None:
    data = load_yaml(INTEROP_DIR / "chains.yaml")
    trimmed = copy.deepcopy(data)
    last = next(chain for chain in trimmed["chains"] if "M46" in chain["steps"])
    assert last["steps"][-1] == "M46"
    last["steps"] = last["steps"][:-1]
    last["edges"] = [e for e in last["edges"] if e["to"] != "M46" and e["from"] != "M46"]
    chains = parse_chains(trimmed)
    coverage = coverage_report(chains)
    assert coverage["uncovered"] == ["M46"]
    assert coverage["chains_covering_all"] is False

    config_path = tmp_path / "chains_missing_m46.yaml"
    dump_yaml(trimmed, config_path)
    with pytest.raises(CoverageError, match="M46"):
        run_interop(
            chains_path=config_path,
            models_dir=IDEAS_DIR,
            steps=2,
            seeds=[0],
            out=tmp_path / "should_not_exist.json",
        )
    assert not (tmp_path / "should_not_exist.json").exists()


def test_chain_without_46_coverage_fails_in_full_mode(tmp_path: Path) -> None:
    config_path = tmp_path / "partial.yaml"
    dump_yaml({"chains": [_raw_chain()]}, config_path)
    with pytest.raises(CoverageError, match="uncovered"):
        run_interop(chains_path=config_path, models_dir=IDEAS_DIR, steps=2, seeds=[0])


# ---------------------------------------------------------------------------
# Runner tests
# ---------------------------------------------------------------------------


def test_self_edge_chain_with_m01_is_deterministic_and_counts_align(tmp_path: Path) -> None:
    model = load_model("M01", IDEAS_DIR)
    chain = _self_edge_chain()
    first = run_chain(chain, {"M01": model}, steps=24, seeds=list(range(8)))
    second = run_chain(chain, {"M01": model}, steps=24, seeds=list(range(8)))
    assert first == second

    effect = first["per_edge_effects"]["M01->M01"]
    assert effect["n_observations"] == 8 * 24
    assert sum(effect["coupled_action_counts"]) == effect["n_observations"]
    assert sum(effect["baseline_action_counts"]) == effect["n_observations"]
    mismatches = 0
    for seed in map(str, range(8)):
        trace = first["traces"]["M01"][seed]
        assert len(trace["coupled"]) == 24
        assert len(trace["baseline"]) == 24
        mismatches += sum(a != b for a, b in zip(trace["coupled"], trace["baseline"], strict=False))
    assert effect["response_rate"] == pytest.approx(mismatches / (8 * 24), abs=1e-15)
    assert effect["response_rate"] > 0.0
    assert first["mean_response_rate"] == pytest.approx(effect["response_rate"])
    assert first["sequence"] == ["M01"]
    assert first["steps"] == 24
    assert first["seeds"] == list(range(8))

    # A non-identity permutation changes the observation coding and response.
    reversed_chain = _self_edge_chain(mapping=(2, 1, 0))
    reversed_result = run_chain(reversed_chain, {"M01": model}, steps=24, seeds=list(range(8)))
    assert reversed_result["per_edge_effects"]["M01->M01"]["response_rate"] > 0.0
    assert reversed_result["edges"][0]["mapping"] == [2, 1, 0]


def test_self_edge_chain_at_t0_bootstraps_before_feedback() -> None:
    model = load_model("M01", IDEAS_DIR)
    chain = _self_edge_chain(seeds=(0,))
    result = run_chain(chain, {"M01": model}, steps=6, seeds=[0])
    trace = result["traces"]["M01"]["0"]
    # At t=0 the coupled trace is generative, so it must match the baseline action.
    assert trace["coupled"][0] == trace["baseline"][0]
    baseline = run_chain(
        _self_edge_chain(mapping=(0, 1, 2), seeds=(0,)),
        {"M01": model},
        steps=6,
        seeds=[0],
    )
    assert trace["baseline"] == baseline["traces"]["M01"]["0"]["baseline"]


def test_lagged_self_edge_truth_table_tiny_steps() -> None:
    """A one-step self-edge run cannot respond yet; t=0 is purely generative."""
    model = load_model("M01", IDEAS_DIR)
    result = run_chain(_self_edge_chain(seeds=(0, 1)), {"M01": model}, steps=1, seeds=[0, 1])
    assert result["per_edge_effects"]["M01->M01"]["response_rate"] == 0.0


def test_missing_model_reference_fails_cleanly_in_full_mode(tmp_path: Path) -> None:
    models_dir = _write_temp_models_dir(tmp_path, ["M01"])
    out_path = tmp_path / "out.json"
    with pytest.raises(ModelNotFoundError, match="M02"):
        run_interop(
            chains_path=INTEROP_DIR / "chains.yaml",
            models_dir=models_dir,
            steps=2,
            seeds=[0],
            out=out_path,
        )
    assert not out_path.exists()


def test_allow_partial_skips_chains_with_missing_models_and_fails_if_none_run(tmp_path: Path) -> None:
    models_dir = _write_temp_models_dir(tmp_path, ["M01"])
    good_chain = _self_edge_chain(chain_id="m01-self", seeds=(0, 1))
    missing_chain = _raw_chain(id="needs-m02", steps=["M01", "M02"], seeds=[0, 1])
    config = {
        "chains": [
            {
                "id": good_chain.id,
                "title": good_chain.title,
                "kind": good_chain.kind,
                "rationale": good_chain.rationale,
                "steps": list(good_chain.steps),
                "seeds": list(good_chain.seeds),
                "edges": [
                    {
                        "from": e.from_code,
                        "to": e.to_code,
                        "semantic_type": e.semantic_type,
                        "mapping": list(e.mapping),
                        "rationale": e.rationale,
                    }
                    for e in good_chain.edges
                ],
            },
            missing_chain,
        ]
    }
    config_path = tmp_path / "chains.yaml"
    dump_yaml(config, config_path)
    result = run_interop(
        chains_path=config_path,
        models_dir=models_dir,
        steps=4,
        seeds=[0, 1],
        allow_partial=True,
        out=tmp_path / "partial.json",
    )
    assert [c["id"] for c in result["chains"]] == ["m01-self"]
    assert result["method"]["skipped_chains"] == ["needs-m02"]
    assert result["coverage"]["models_covered"] == ["M01"]
    assert result["coverage"]["uncovered"] == ALL_CODES[1:]
    assert result["coverage"]["chains_covering_all"] is False
    assert result["summary"]["n_chains"] == 1
    assert result["summary"]["section_loops"] == 0
    assert result["summary"]["spanning_loops"] == 1
    assert (tmp_path / "partial.json").is_file()

    # With only the missing chain, partial mode fails cleanly and writes nothing.
    only_missing_path = tmp_path / "only_missing.yaml"
    dump_yaml({"chains": [missing_chain]}, only_missing_path)
    with pytest.raises(InteropError, match="no runnable chains"):
        run_interop(
            chains_path=only_missing_path,
            models_dir=models_dir,
            steps=2,
            seeds=[0],
            allow_partial=True,
            out=tmp_path / "never.json",
        )
    assert not (tmp_path / "never.json").exists()


def test_invalid_present_model_fails_even_when_allow_partial(tmp_path: Path) -> None:
    models_dir = tmp_path / "models"
    m01_dir = models_dir / f"M01_{M01_SLUG}"
    m01_dir.mkdir(parents=True)
    (m01_dir / "model.gnn.md").write_text(_gnn_text(blocks={"D": "D={(0.70, 0.20, 0.20)}"}), encoding="utf-8")
    config_path = tmp_path / "chains.yaml"
    # Build a minimally valid self-edge chain.
    self_chain = _raw_chain(
        id="m01-self",
        steps=["M01"],
        edges=[
            {
                "from": "M01",
                "to": "M01",
                "semantic_type": "state",
                "mapping": [0, 1, 2],
                "rationale": "Self-feedback chain for invalid-model failure.",
            }
        ],
    )
    dump_yaml({"chains": [self_chain]}, config_path)
    with pytest.raises(ModelParseError, match="D probabilities sum"):
        run_interop(
            chains_path=config_path,
            models_dir=models_dir,
            steps=2,
            seeds=[0],
            allow_partial=True,
        )


def test_run_interop_full_coverage_with_synthetic_copies(tmp_path: Path) -> None:
    """Exercise full-mode coverage/schema end to end using M01 copies in temp dirs."""
    models_dir = _write_temp_models_dir(tmp_path, ALL_CODES)
    edges = []
    for src, dst in zip(ALL_CODES, ALL_CODES[1:], strict=False):
        edges.append(
            {
                "from": src,
                "to": dst,
                "semantic_type": "information",
                "mapping": [0, 1, 2],
                "rationale": f"Temporary test coupling from {src} to {dst}.",
            }
        )
    config = {
        "chains": [
            {
                "id": "all-46-test-chain",
                "title": "All 46 temp chain",
                "kind": "spanning_loop",
                "rationale": "Synthetic chain covering all 46 codes for runner/schema tests.",
                "steps": ALL_CODES,
                "seeds": [0],
                "edges": edges,
            }
        ]
    }
    config_path = tmp_path / "all46.yaml"
    dump_yaml(config, config_path)
    out_path = tmp_path / "result.json"
    result = run_interop(
        chains_path=config_path,
        models_dir=models_dir,
        steps=2,
        seeds=[0],
        out=out_path,
    )
    assert out_path.is_file()
    disk = json.loads(out_path.read_text(encoding="utf-8"))
    assert disk == result
    assert result["schema_version"] == "1.0"
    assert result["coverage"] == {
        "models_expected": 46,
        "models_covered": ALL_CODES,
        "uncovered": [],
        "chains_covering_all": True,
    }
    assert result["summary"]["n_chains"] == 1
    assert result["summary"]["spanning_loops"] == 1
    assert result["summary"]["section_loops"] == 0
    assert result["summary"]["min_edge_response_rate"] <= result["summary"]["mean_response_rate"]
    assert result["summary"]["mean_response_rate"] <= result["summary"]["max_edge_response_rate"]
    chain_result = result["chains"][0]
    assert chain_result["sequence"] == ALL_CODES
    assert chain_result["steps"] == 2
    assert chain_result["seeds"] == [0]
    assert len(chain_result["edges"]) == 45
    assert len(chain_result["per_edge_effects"]) == 45
    for key, effect in chain_result["per_edge_effects"].items():
        assert key.count("->") == 1
        assert effect["n_observations"] == 2
        assert sum(effect["coupled_action_counts"]) == 2
        assert sum(effect["baseline_action_counts"]) == 2
        assert 0.0 <= effect["response_rate"] <= 1.0
    rates = [e["response_rate"] for e in chain_result["per_edge_effects"].values()]
    assert result["summary"]["mean_response_rate"] == pytest.approx(sum(rates) / len(rates))
    assert chain_result["mean_response_rate"] == pytest.approx(sum(rates) / len(rates))


# ---------------------------------------------------------------------------
# CLI and seeds option tests
# ---------------------------------------------------------------------------


def test_parse_seeds_option() -> None:
    assert parse_seeds_option(None) is None
    assert parse_seeds_option("4") == [4]
    assert parse_seeds_option("0") == [0]
    assert parse_seeds_option("0,2,5") == [0, 2, 5]
    assert parse_seeds_option("0 1 2") == [0, 1, 2]
    with pytest.raises(ValueError):
        parse_seeds_option("")
    with pytest.raises(ValueError):
        parse_seeds_option("a,b")


def test_cli_runs_temp_self_edge_chain_and_writes_json(tmp_path: Path) -> None:
    models_dir = _write_temp_models_dir(tmp_path, ["M01"])
    chain = _self_edge_chain(seeds=(0, 1))
    config = {
        "chains": [
            {
                "id": chain.id,
                "title": chain.title,
                "kind": chain.kind,
                "rationale": chain.rationale,
                "steps": list(chain.steps),
                "seeds": list(chain.seeds),
                "edges": [
                    {
                        "from": e.from_code,
                        "to": e.to_code,
                        "semantic_type": e.semantic_type,
                        "mapping": list(e.mapping),
                        "rationale": e.rationale,
                    }
                    for e in chain.edges
                ],
            }
        ]
    }
    chains_path = tmp_path / "chains.yaml"
    dump_yaml(config, chains_path)
    out_path = tmp_path / "cli_out.json"
    proc = subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts" / "run_interop.py"),
            "--chains",
            str(chains_path),
            "--models-dir",
            str(models_dir),
            "--steps",
            "8",
            "--seeds",
            "0,1",
            "--out",
            str(out_path),
            "--allow-partial",
            "--json-summary",
        ],
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert proc.returncode == 0, proc.stderr
    payload = json.loads(proc.stdout)
    assert payload["ok"] is True
    assert payload["summary"]["n_chains"] == 1
    assert payload["coverage"]["models_covered"] == ["M01"]
    assert payload["coverage"]["chains_covering_all"] is False
    assert out_path.is_file()
    result = json.loads(out_path.read_text(encoding="utf-8"))
    assert result["chains"][0]["id"] == "m01-self-probe"
    assert result["chains"][0]["steps"] == 8
    assert result["chains"][0]["seeds"] == [0, 1]
    assert result["chains"][0]["per_edge_effects"]["M01->M01"]["n_observations"] == 16


def test_cli_missing_model_fails_cleanly_and_writes_nothing(tmp_path: Path) -> None:
    models_dir = _write_temp_models_dir(tmp_path, ["M01"])
    out_path = tmp_path / "missing_out.json"
    proc = subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts" / "run_interop.py"),
            "--chains",
            str(INTEROP_DIR / "chains.yaml"),
            "--models-dir",
            str(models_dir),
            "--steps",
            "2",
            "--seeds",
            "0",
            "--out",
            str(out_path),
            "--json-summary",
        ],
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert proc.returncode == 1
    payload = json.loads(proc.stdout)
    assert payload["ok"] is False
    assert "M02" in payload["error"]
    assert "ERROR:" in proc.stderr
    assert not out_path.exists()


# ---------------------------------------------------------------------------
# Optional GNN pipeline cross-check
# ---------------------------------------------------------------------------


@pytest.mark.skipif(
    not (os.environ.get("GNN_HOME") or os.environ.get("GNN_BIN")),
    reason="GNN_HOME/GNN_BIN not set; external GNN extract cross-check skipped",
)
def test_m01_matrices_match_gnn_extract() -> None:
    if gnn.find_gnn() is None:
        pytest.skip("GNN CLI not found")
    model = parse_model_file(M01_MODEL_PATH, code="M01")
    res = gnn.extract_file(M01_MODEL_PATH)
    assert res.ok, f"gnn extract failed: {res.stderr}\n{res.stdout}"
    payload = res.payload or {}
    data = payload.get("data", payload)
    if not data.get("A_matrix") or not data.get("B_matrix"):
        # Factored GNN extraction reports per-factor/per-modality matrices; joint
        # composition is the repository evidence wrapper's responsibility.
        assert isinstance(data.get("matrices"), dict) and data["matrices"], "factored extract matrices missing"
        assert data.get("num_states") == model.n_states and data.get("num_actions") == model.n_actions
        return
    assert _flatten(model.A) == pytest.approx(_flatten(data["A_matrix"]), abs=1e-9)
    assert _flatten(model.B) == pytest.approx(_flatten(data["B_matrix"]), abs=1e-9)
    assert _flatten(model.C) == pytest.approx(_flatten(data["C_vector"]), abs=1e-9)
    assert _flatten(model.D) == pytest.approx(_flatten(data["D_vector"]), abs=1e-9)
    assert _flatten(model.E) == pytest.approx(_flatten(data["E_vector"]), abs=1e-9)
