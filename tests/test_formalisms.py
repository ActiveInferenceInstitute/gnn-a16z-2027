"""Tests for the auto-numbered formalism registry and worked-example builder.

The registry tests are pure.  The worked-example tests build synthetic evidence
in ``tmp_path`` and recompute every number independently before comparing; a
small integration section checks that the committed M01-and-all-model evidence
matches a fresh recomputation.
"""

from __future__ import annotations

import importlib.util
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from gnn_a16z_2027.formalisms import (  # noqa: E402
    FormalismError,
    build_formalism_registry,
    md_inline_to_latex,
    model_equations_for,
    render_entry_latex,
    render_entry_markdown,
    render_formalisms_latex,
    render_formalisms_markdown,
    resolve_placeholders,
    resolve_ref,
)


def load_builder():
    path = ROOT / "scripts" / "build_worked_examples.py"
    spec = importlib.util.spec_from_file_location("build_worked_examples", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# ---------------------------------------------------------------------------
# Synthetic evidence fixture (used by worked-example tests)
# ---------------------------------------------------------------------------

A_BASE = [
    [0.70, 0.20, 0.10],
    [0.20, 0.60, 0.20],
    [0.10, 0.20, 0.70],
]
A_ALT = [
    [0.60, 0.20, 0.10],
    [0.30, 0.60, 0.20],
    [0.10, 0.20, 0.70],
]
B_BASE = [
    [
        [0.60, 0.20, 0.10],
        [0.30, 0.60, 0.20],
        [0.10, 0.20, 0.70],
    ],
    [
        [0.20, 0.10, 0.10],
        [0.50, 0.60, 0.20],
        [0.30, 0.30, 0.70],
    ],
    [
        [0.10, 0.10, 0.10],
        [0.20, 0.20, 0.20],
        [0.70, 0.70, 0.70],
    ],
]
C_BASE = [-1.0, 0.0, 1.0]
D_BASE = [0.4, 0.4, 0.2]
E_BASE = [0.5, 0.3, 0.2]
Q0 = [0.5, 0.3, 0.2]
GAMMA = 8.0
OBS0 = 1
OBS1 = 2
SELECTED = 2


def hand_eval(
    A: list[list[float]],
    B: list[list[list[float]]],
    C: list[float],
    E: list[float],
    q: list[float],
    gamma: float,
) -> dict[str, Any]:
    """Independent one-step implementation used only by the tests."""
    rows: list[dict[str, float]] = []
    scores: list[float] = []
    for u in range(3):
        q_next = [sum(B[u][nxt][prev] * q[prev] for prev in range(3)) for nxt in range(3)]
        q_obs = [sum(A[o][s] * q_next[s] for s in range(3)) for o in range(3)]
        eu = sum(q_obs[o] * C[o] for o in range(3))
        ig = 0.0
        for s in range(3):
            for o in range(3):
                joint = q_next[s] * A[o][s]
                if joint > 0.0 and q_obs[o] > 0.0:
                    ig += joint * math.log(A[o][s] / q_obs[o])
        neg = eu + ig
        rows.append(
            {
                "q_next": q_next,
                "q_obs": q_obs,
                "eu": eu,
                "ig": ig,
                "neg": neg,
            }
        )
        scores.append(gamma * neg + math.log(E[u]))
    maximum = max(scores)
    exps = [math.exp(score - maximum) for score in scores]
    total = sum(exps)
    for u, row in enumerate(rows):
        row["policy"] = exps[u] / total
    return {"rows": rows, "prior_predictive": sum(
        sum(A[o][s] * D_BASE[s] for s in range(3)) * C[o] for o in range(3)
    )}


def _write_fixture(
    tmp_path: Path,
    *,
    A: list[list[float]] | None = None,
    gamma: float = GAMMA,
    efe_perturb: float = 0.0,
    t1_perturb: float = 0.0,
) -> tuple[Path, Path]:
    A = A or A_BASE
    evaluator = hand_eval(A, B_BASE, C_BASE, E_BASE, Q0, gamma)
    efe = [row["neg"] for row in evaluator["rows"]]
    efe[0] += efe_perturb
    policy = [row["policy"] for row in evaluator["rows"]]
    p1 = [sum(B_BASE[SELECTED][nxt][prev] * Q0[prev] for prev in range(3)) for nxt in range(3)]
    unnormalized = [A[OBS1][state] * p1[state] for state in range(3)]
    q1 = [value / sum(unnormalized) for value in unnormalized]
    q1 = list(q1)
    q1[0] += t1_perturb
    q1[1] -= t1_perturb
    evidence = tmp_path / "evidence"
    ideas = tmp_path / "ideas"
    model_dir = evidence / "models" / "M01"
    model_dir.mkdir(parents=True)
    extracted = {
        "status": "success",
        "data": {
            "A_matrix": A,
            "B_matrix": B_BASE,
            "C_vector": C_BASE,
            "D_vector": D_BASE,
            "E_vector": E_BASE,
        },
    }
    simulation = {
        "success": True,
        "model_parameters": {"gamma": gamma},
        "observations": [OBS0, OBS1],
        "actions": [SELECTED],
        "beliefs": [Q0, q1],
        "expected_free_energy": [efe],
        "policy_posterior": [policy],
    }
    (model_dir / "extracted.json").write_text(json.dumps(extracted), encoding="utf-8")
    (model_dir / "simulation.json").write_text(json.dumps(simulation), encoding="utf-8")
    section = {
        "schema_version": "1.0",
        "code": "M01",
        "number": 1,
        "title": "Synthetic worked example",
        "section": "Synthetic section",
        "gnn_model": {
            "name": "Synthetic Model",
            "hidden_states": [
                {"index": 0, "name": "early"},
                {"index": 1, "name": "middle"},
                {"index": 2, "name": "late"},
            ],
            "observations": [
                {"index": 0, "name": "noise"},
                {"index": 1, "name": "signal"},
                {"index": 2, "name": "strong signal"},
            ],
            "actions": [
                {"index": 0, "name": "wait"},
                {"index": 1, "name": "probe"},
                {"index": 2, "name": "commit"},
            ],
        },
    }
    section_dir = ideas / "M01_synthetic"
    section_dir.mkdir(parents=True)
    (section_dir / "section.yaml").write_text(yaml.safe_dump(section), encoding="utf-8")
    return evidence, ideas


# ---------------------------------------------------------------------------
# Registry tests
# ---------------------------------------------------------------------------


def test_registry_numbering_is_sequential_and_unique():
    registry = build_formalism_registry()
    assert registry.counts() == {
        "definition": 9,
        "gate": 1,
        "protocol": 2,
        "equation": 23,
        "table": 1,
    }
    assert [entry.number for entry in registry.of_kind("definition")] == list(range(1, 10))
    assert [entry.number for entry in registry.of_kind("protocol")] == [1, 2]
    assert [entry.number for entry in registry.of_kind("gate")] == [1]
    assert [entry.number for entry in registry.of_kind("table")] == [1]
    assert [equation.number for equation in registry.equations] == list(range(1, 24))
    assert registry.find("def:two-step-verification").tag == "Definition 9"
    assert registry.find("eq:t1-prediction").number == 22
    assert registry.find("eq:t1-posterior").number == 23
    assert registry.resolve_ref("eq:t1-posterior") == "Equation (23)"
    labels = [entry.label for entry in registry.entries] + [
        equation.label for equation in registry.equations
    ]
    assert len(labels) == len(set(labels))


def test_registry_resolves_long_short_and_latex_references():
    registry = build_formalism_registry()
    assert registry.resolve_ref("def:generative-model") == "Definition 1"
    assert registry.resolve_ref("eq:predicted-state") == "Equation (5)"
    assert registry.resolve_ref("eq:predicted-state", style="short") == "(5)"
    assert registry.resolve_ref("eq:predicted-state", fmt="latex") == "\\eqref{eq:predicted-state}"
    assert (
        registry.resolve_ref("def:generative-model", fmt="latex")
        == "\\hyperref[def:generative-model]{Definition 1}"
    )
    with pytest.raises(KeyError):
        registry.resolve_ref("eq:no-such-equation")
    with pytest.raises(KeyError):
        registry.resolve_ref("bogus:thing")


def test_placeholders_and_unknown_prefixes():
    text = "See [[def:generative-model]] and [[eq:predicted-state]]."
    registry = build_formalism_registry()
    expected = (
        f"See {registry.resolve_ref('def:generative-model')} and "
        f"{registry.resolve_ref('eq:predicted-state')}."
    )
    assert resolve_placeholders(text, registry) == expected
    assert "\\eqref{eq:predicted-state}" in resolve_placeholders(text, registry, fmt="latex")
    assert resolve_ref("eq:predicted-state") == "Equation (5)"
    with pytest.raises(KeyError):
        resolve_placeholders("[[unknown:thing]]", registry)


def test_markdown_rendering_has_numbered_headings_equations_and_no_placeholders():
    registry = build_formalism_registry()
    text = render_formalisms_markdown(registry)
    for heading in (
        "### Table 1:",
        "### Definition 1:",
        "### Definition 8:",
        "### Definition 9:",
        "### Gate 1:",
        "### Protocol 1:",
        "### Protocol 2:",
    ):
        assert heading in text
    assert "[[ " not in text and "[[" not in text
    assert "\\text{(1)}" in text
    assert "\\text{(21)}" in text
    assert "\\text{(23)}" in text
    assert "| Symbol | Meaning |" in text
    assert "| $A[o,s] = P(o \\mid s)$ |" in text


def test_latex_rendering_has_native_equation_labels_and_refs():
    registry = build_formalism_registry()
    text = render_formalisms_latex(registry, kinds=("definition",))
    assert "\\begin{equation}" in text
    assert "\\tag{1}\\label{eq:sample-path}" in text
    assert "\\label{def:generative-model}" in text
    assert "\\eqref{eq:predicted-state}" in text
    assert "[[ " not in text and "[[" not in text
    assert "\\textbackslash{}in" not in text
    gate = render_formalisms_latex(registry, kinds=("gate",))
    assert "\\hyperref[def:preference-gain]{Definition 6}" in gate


def test_filtered_rendering_preserves_canonical_numbers():
    registry = build_formalism_registry()
    only_gate = render_formalisms_markdown(registry, kinds=("gate",))
    assert "Gate 1:" in only_gate
    assert "Definition 1:" not in only_gate
    only_equations = render_formalisms_markdown(registry, kinds=("equation",))
    assert "\\text{(1)}" in only_equations
    assert "\\text{(21)}" in only_equations
    assert "\\text{(23)}" in only_equations
    assert "Gate 1:" not in only_equations
    assert registry.equations[4].number == 5
    with pytest.raises(FormalismError):
        render_formalisms_markdown(registry, kinds=("nonsense",))


def test_single_entry_renderers_and_inline_latex_conversion():
    registry = build_formalism_registry()
    entry = registry.find("gate:quality")
    assert isinstance(entry.label, str)
    markdown = render_entry_markdown(entry, registry)
    assert "### Gate 1:" in markdown
    latex = render_entry_latex(entry, registry)
    assert "\\begin{enumerate}" in latex
    assert "\\hyperref[def:preference-gain]{Definition 6}" in latex
    assert md_inline_to_latex("Use `q_t` and $x \\le 1$.") == (
        "Use \\texttt{q\\_t} and $x \\le 1$."
    )


def test_model_equations_are_auto_numbered_and_referenceable():
    section = yaml.safe_load(
        (ROOT / "ideas" / "M01_cost-down-everything" / "section.yaml").read_text(encoding="utf-8")
    )
    extracted = json.loads(
        (ROOT / "evidence" / "models" / "M01" / "extracted.json").read_text(encoding="utf-8")
    )["data"]
    matrices = {
        "A": extracted["A_matrix"],
        "B": extracted["B_matrix"],
        "C": extracted["C_vector"],
        "D": extracted["D_vector"],
        "E": extracted["E_vector"],
    }
    equations = model_equations_for(section, matrices, gamma=16.0, q0=extracted["D_vector"])
    assert [equation.number for equation in equations.equations] == [
        "M01.1",
        "M01.2",
        "M01.3",
        "M01.4",
        "M01.5",
    ]
    assert equations.resolve_ref("eq:M01.3") == "Equation (M01.3)"
    assert equations.resolve_ref("3", style="short") == "(M01.3)"
    assert equations.resolve_ref("eq:M01.2", fmt="latex") == "\\eqref{eq:M01.2}"
    markdown = equations.as_markdown()
    assert "\\text{(M01.1)}" in markdown
    assert "\\text{(M01.5)}" in markdown
    assert "s_cost_stage" in markdown and "Cost-down stage" in markdown
    assert "$\\gamma = 16$" in markdown
    latex = equations.as_latex()
    assert "\\tag{M01.1}\\label{eq:M01.1}" in latex
    assert "\\tag{M01.5}\\label{eq:M01.5}" in latex
    with pytest.raises(KeyError):
        equations.resolve_ref("eq:M01.9")


def test_model_equations_reject_invalid_matrices():
    section = {
        "code": "M01",
        "gnn_model": {
            "name": "x",
            "hidden_states": [{"name": "a"}, {"name": "b"}, {"name": "c"}],
            "observations": [{"name": "a"}, {"name": "b"}, {"name": "c"}],
            "actions": [{"name": "a"}, {"name": "b"}, {"name": "c"}],
        },
    }
    bad = {
        "A": [[0.9, 0.1, 0.1], [0.1, 0.8, 0.1], [0.1, 0.1, 0.8]],
        "B": B_BASE,
        "C": C_BASE,
        "D": D_BASE,
        "E": E_BASE,
    }
    with pytest.raises(ValueError):
        model_equations_for(section, bad)


# ---------------------------------------------------------------------------
# Worked-example math
# ---------------------------------------------------------------------------


def test_synthetic_worked_example_matches_independent_calculation(tmp_path: Path):
    builder = load_builder()
    evidence, ideas = _write_fixture(tmp_path)
    document = builder.build_model_worked_example(
        "M01", evidence_dir=evidence, ideas_dir=ideas
    )
    evaluator = hand_eval(A_BASE, B_BASE, C_BASE, E_BASE, Q0, GAMMA)
    t0 = document["t0"]
    t1 = document["t1"]
    assert document["schema_version"] == "1.1"
    assert document["gamma"] == GAMMA
    assert t0["observation_index"] == OBS0
    assert t0["observation_label"] == "signal"
    assert t0["prior_D"] == D_BASE
    assert t0["posterior_q0"] == Q0
    assert math.isclose(
        t0["prior_predictive_expected_preference"], evaluator["prior_predictive"], abs_tol=1e-12
    )
    assert t0["observed_preference_C_o0"] == C_BASE[OBS0]
    assert len(t0["actions"]) == 3
    for u, action in enumerate(t0["actions"]):
        expected = evaluator["rows"][u]
        assert action["index"] == u
        for key_doc, key_expected in (
            ("predicted_next_state", "q_next"),
            ("predicted_observation", "q_obs"),
        ):
            for got, want in zip(action[key_doc], expected[key_expected], strict=True):
                assert math.isclose(got, want, abs_tol=1e-12)
        assert math.isclose(action["expected_utility"], expected["eu"], abs_tol=1e-12)
        assert math.isclose(action["info_gain"], expected["ig"], abs_tol=1e-12)
        assert math.isclose(action["neg_efe"], expected["neg"], abs_tol=1e-12)
        assert math.isclose(action["policy_probability"], expected["policy"], abs_tol=1e-12)
        assert len(action["expected_utility_terms"]) == 3
        assert math.isclose(sum(action["expected_utility_terms"]), expected["eu"], abs_tol=1e-12)
        assert len(action["info_gain_terms"]) == 3
        assert all(len(row) == 3 for row in action["info_gain_terms"])
        assert math.isclose(
            sum(sum(row) for row in action["info_gain_terms"]), expected["ig"], abs_tol=1e-12
        )
        assert math.isclose(
            sum(action["info_gain_by_observation"]), expected["ig"], abs_tol=1e-12
        )
    # t=1 independent hand calculation.
    p1 = [sum(B_BASE[SELECTED][nxt][prev] * Q0[prev] for prev in range(3)) for nxt in range(3)]
    unnorm = [A_BASE[OBS1][state] * p1[state] for state in range(3)]
    q1_expected = [value / sum(unnorm) for value in unnorm]
    assert t1["action_index"] == SELECTED
    assert t1["observation_index"] == OBS1
    for got, want in zip(t1["predicted_next_state"], p1, strict=True):
        assert math.isclose(got, want, abs_tol=1e-12)
    assert math.isclose(sum(t1["unnormalized_posterior"]), sum(unnorm), abs_tol=1e-12)
    assert math.isclose(sum(t1["posterior_q1"]), 1.0, abs_tol=1e-12)
    for got, want in zip(t1["posterior_q1"], q1_expected, strict=True):
        assert math.isclose(got, want, abs_tol=1e-12)
    assert t1["pymdp_q1"] == q1_expected or all(
        math.isclose(a, b, abs_tol=1e-12) for a, b in zip(t1["pymdp_q1"], q1_expected, strict=True)
    )
    assert t1["max_abs_belief_error"] <= 1e-12
    assert "not an empirical forecast" in t1["interpretation"]
    assert math.isclose(sum(row["policy_probability"] for row in t0["actions"]), 1.0, abs_tol=1e-12)
    assert t0["selected_action_index"] == SELECTED
    assert t0["selected_action_label"] == "commit"
    assert t0["highest_policy_probability_action_index"] == max(
        range(3), key=lambda u: t0["actions"][u]["policy_probability"]
    )
    assert t0["max_abs_efe_error"] <= 1e-12
    assert t0["max_abs_policy_probability_error"] <= 1e-12
    assert document["check"]["pymdp_efe_within_tolerance"] is True
    assert document["check"]["pymdp_policy_within_tolerance"] is True
    assert document["check"]["pymdp_t1_belief_within_tolerance"] is True
    assert document["check"]["all_finite"] is True
    assert "signal" in t0["interpretation"]
    assert "not an empirical forecast" in t0["interpretation"]
    assert document["sources"] == {
        "extracted": "models/M01/extracted.json",
        "simulation": "models/M01/simulation.json",
    }


def test_worked_example_fails_loudly_on_pymdp_mismatch(tmp_path: Path):
    builder = load_builder()
    evidence, ideas = _write_fixture(tmp_path, efe_perturb=1.0)
    with pytest.raises(builder.WorkedExampleError, match="neg-EFE"):
        builder.build_model_worked_example("M01", evidence_dir=evidence, ideas_dir=ideas)


def test_worked_example_fails_loudly_on_t1_prior_mismatch(tmp_path: Path):
    builder = load_builder()
    evidence, ideas = _write_fixture(tmp_path, t1_perturb=0.05)
    with pytest.raises(builder.WorkedExampleError, match="t=1"):
        builder.build_model_worked_example("M01", evidence_dir=evidence, ideas_dir=ideas)


def test_changing_a_matrix_changes_the_worked_numbers(tmp_path: Path):
    builder = load_builder()
    base_evidence, base_ideas = _write_fixture(tmp_path / "base", A=A_BASE)
    alt_evidence, alt_ideas = _write_fixture(tmp_path / "alt", A=A_ALT)
    base = builder.build_model_worked_example(
        "M01", evidence_dir=base_evidence, ideas_dir=base_ideas
    )
    alt = builder.build_model_worked_example(
        "M01", evidence_dir=alt_evidence, ideas_dir=alt_ideas
    )
    assert base["t0"]["prior_predictive_expected_preference"] != alt["t0"][
        "prior_predictive_expected_preference"
    ]
    assert [row["info_gain"] for row in base["t0"]["actions"]] != [
        row["info_gain"] for row in alt["t0"]["actions"]
    ]
    assert [row["policy_probability"] for row in base["t0"]["actions"]] != [
        row["policy_probability"] for row in alt["t0"]["actions"]
    ]


def test_worked_example_documents_are_deterministic(tmp_path: Path):
    builder = load_builder()
    evidence, ideas = _write_fixture(tmp_path)
    first = builder.build_model_worked_example("M01", evidence_dir=evidence, ideas_dir=ideas)
    second = builder.build_model_worked_example("M01", evidence_dir=evidence, ideas_dir=ideas)
    assert first == second
    out_one = tmp_path / "out-one"
    out_two = tmp_path / "out-two"
    builder.write_worked_examples(
        ["M01"],
        evidence_dir=evidence,
        ideas_dir=ideas,
        out_dir=out_one,
        summary_out=out_one / "summary.json",
    )
    builder.write_worked_examples(
        ["M01"],
        evidence_dir=evidence,
        ideas_dir=ideas,
        out_dir=out_two,
        summary_out=out_two / "summary.json",
    )
    assert (out_one / "M01.json").read_bytes() == (out_two / "M01.json").read_bytes()


# ---------------------------------------------------------------------------
# Real-repository integration
# ---------------------------------------------------------------------------


def test_real_m01_worked_example_passes_and_summary_fields_exist():
    builder = load_builder()
    codes = [str(idea["code"]) for idea in builder.corpus_ideas()]
    assert codes == [f"M{index:02d}" for index in range(1, 47)]
    documents = builder.build_all_worked_examples(
        codes,
        evidence_dir=ROOT / "evidence",
        ideas_dir=ROOT / "ideas",
    )
    assert len(documents) == 46
    summary = builder.build_summary(documents)
    assert summary["schema_version"] == "1.1"
    assert summary["models"] == 46
    assert summary["all_checks_passed"] is True
    assert summary["max_abs_efe_error"] <= builder.TOLERANCE
    assert summary["max_abs_policy_probability_error"] <= builder.TOLERANCE
    assert summary["max_abs_t1_belief_error"] <= builder.TOLERANCE
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", summary["generated_at"])
    assert set(summary["per_model"]) == set(codes)
    for code in codes:
        document = documents[code]
        assert document["code"] == code
        assert document["check"]["pymdp_efe_within_tolerance"] is True
        assert document["check"]["pymdp_policy_within_tolerance"] is True
        assert document["check"]["pymdp_t1_belief_within_tolerance"] is True
        assert document["check"]["all_finite"] is True
        for action in document["t0"]["actions"]:
            assert math.isclose(
                sum(action["predicted_next_state"]), 1.0, abs_tol=1e-6
            )
            assert math.isclose(
                sum(action["predicted_observation"]), 1.0, abs_tol=1e-6
            )
            assert math.isclose(
                sum(action["expected_utility_terms"]), action["expected_utility"], abs_tol=1e-9
            )
            assert math.isclose(
                sum(sum(row) for row in action["info_gain_terms"]),
                action["info_gain"],
                abs_tol=1e-9,
            )
        assert math.isclose(
            sum(action["policy_probability"] for action in document["t0"]["actions"]),
            1.0,
            abs_tol=1e-9,
        )
        assert math.isclose(sum(document["t1"]["posterior_q1"]), 1.0, abs_tol=1e-9)
        assert document["t1"]["max_abs_belief_error"] <= builder.TOLERANCE


def test_committed_worked_example_evidence_matches_recomputation():
    builder = load_builder()
    out_dir = ROOT / "evidence" / "worked_examples"
    summary_out = ROOT / "evidence" / "worked_examples_summary.json"
    if not out_dir.exists() or not summary_out.exists():
        pytest.skip("committed worked-example evidence has not been generated yet")
    codes = [str(idea["code"]) for idea in builder.corpus_ideas()]
    errors = builder.check_worked_examples(
        codes,
        evidence_dir=ROOT / "evidence",
        ideas_dir=ROOT / "ideas",
        out_dir=out_dir,
        summary_out=summary_out,
    )
    assert errors == []
    summary = json.loads(summary_out.read_text(encoding="utf-8"))
    assert summary["models"] == 46
    assert summary["all_checks_passed"] is True
    m01 = json.loads((out_dir / "M01.json").read_text(encoding="utf-8"))
    assert m01["schema_version"] == "1.1"
    assert m01["check"]["pymdp_efe_within_tolerance"] is True
    assert m01["check"]["pymdp_t1_belief_within_tolerance"] is True
    selected_idx = m01["t0"]["selected_action_index"]
    assert m01["t0"]["selected_action_label"] == m01["t0"]["actions"][selected_idx]["action_label"]
    assert math.isclose(sum(m01["t0"]["actions"][0]["expected_utility_terms"]), m01["t0"]["actions"][0]["expected_utility"], abs_tol=1e-9)
    assert math.isclose(sum(m01["t1"]["posterior_q1"]), 1.0, abs_tol=1e-9)
    assert summary["max_abs_t1_belief_error"] <= builder.TOLERANCE


def test_recomputation_limits_roundoff_to_finite_floats():
    matches = load_builder()._matches_recomputation
    saved = {"values": [0.25, 1, True]}
    assert matches(saved, {"values": [math.nextafter(0.25, 1.0), 1, True]})
    for changed in (
        [0.250000000001, 1, True],
        [math.inf, 1, True],
        [math.nan, 1, True],
        [0.25, True, True],
        [0.25, 1, 1],
        [0.25, 1],
    ):
        assert not matches(saved, {"values": changed})
    assert not matches(saved, {**saved, "extra": 0})
    assert not matches(math.inf, math.inf)
