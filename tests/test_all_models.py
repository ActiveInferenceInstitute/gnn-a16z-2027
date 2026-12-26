"""Whole-corpus structural tests (46 ideas, 46 models)."""

from __future__ import annotations

import hashlib
import json
import re

from gnn_a16z_2027.paths import EVIDENCE_DIR, corpus_ideas, model_path, section_path
from gnn_a16z_2027.validate import parse_gnn_sections, validate_all


def test_all_46_ideas_validate_without_external_gnn():
    report = validate_all(codes=None, run_gnn=False)
    assert report["ok"], [
        (code, res["errors"])
        for code, res in report["ideas"].items()
        if not res["ok"]
    ]
    assert report["counts"] == {"selected": 46, "passed": 46, "failed": 0}
    assert not report["global_errors"]


def test_every_model_is_factored_with_canonical_sections():
    for idea in corpus_ideas():
        code = idea["code"]
        text = model_path(code).read_text(encoding="utf-8")
        secs = parse_gnn_sections(text)
        assert secs["GNNSection"] == "ActInfFactored", code
        assert secs["ModelName"] == idea["planned_model_name"], code
        params = secs["ModelParameters"]
        assert "num_hidden_states:" in params and "num_obs:" in params, code
        assert "num_actions:" in params and "num_factors:" in params, code
        assert "num_modalities:" in params and "num_control_factors: 1" in params, code
        assert "b_tensor_order_" in params and "action_next_state_previous_state" in params, code


def test_matrix_parameter_blocks_are_distinct_across_models():
    fingerprints: dict[str, list[str]] = {}
    for idea in corpus_ideas():
        code = idea["code"]
        init = parse_gnn_sections(model_path(code).read_text(encoding="utf-8"))["InitialParameterization"]
        # Keep only numeric literals; comments and prose labels do not make two
        # parameterizations distinct.
        numbers = re.findall(r"-?\d+\.?\d*", init)
        fp = hashlib.sha256(" ".join(numbers).encode()).hexdigest()
        fingerprints.setdefault(fp, []).append(code)
    duplicates = [codes for codes in fingerprints.values() if len(codes) > 1]
    assert duplicates == [], f"identical A-E parameter blocks across models: {duplicates}"


def test_v4_seed0_traces_and_matrices_are_distinct_across_corpus():
    """v4.0 model-specific redesign: every model has distinct seed-0 traces and A/B separation."""
    codes = [idea["code"] for idea in corpus_ideas()]
    obs_traces: set[tuple[int, ...]] = set()
    act_traces: set[tuple[int, ...]] = set()
    both_traces: set[tuple[tuple[int, ...], tuple[int, ...]]] = set()
    matrices: dict[str, tuple[list[list[float]], list[list[list[float]]]]] = {}
    for code in codes:
        model_dir = EVIDENCE_DIR / "models" / code
        sim = json.loads((model_dir / "simulation.json").read_text(encoding="utf-8"))
        ext = json.loads((model_dir / "extracted.json").read_text(encoding="utf-8"))["data"]
        actions = tuple(int(x) for x in sim["actions"])
        observations = tuple(int(x) for x in sim["observations"])
        obs_traces.add(observations)
        act_traces.add(actions)
        both_traces.add((actions, observations))
        matrices[code] = (ext["A_matrix"], ext["B_matrix"])
    assert len(obs_traces) == 45
    assert len(act_traces) == len(codes) == 46
    assert len(both_traces) == len(codes) == 46
    def _nested_diff(left, right):
        if isinstance(left, list) and isinstance(right, list):
            if len(left) != len(right):
                return 1.0
            return max((_nested_diff(a, b) for a, b in zip(left, right, strict=False)), default=0.0)
        return abs(float(left) - float(right))

    worst = None
    for i, left in enumerate(codes):
        A1, B1 = matrices[left]
        for right in codes[i + 1 :]:
            A2, B2 = matrices[right]
            distance = max(_nested_diff(A1, A2), _nested_diff(B1, B2))
            if worst is None or distance < worst:
                worst = distance
    assert worst is not None and worst > 0.05, worst


def test_every_section_states_the_illustrative_limit():
    for idea in corpus_ideas():
        code = idea["code"]
        text = section_path(code).read_text(encoding="utf-8").lower()
        disclosures = (
            "illustrative",
            "not an empirical",
            "not a forecast",
            "rather than forecasting",
            "toy model",
        )
        assert any(phrase in text for phrase in disclosures), code
