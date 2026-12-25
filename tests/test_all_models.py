"""Whole-corpus structural tests (46 ideas, 46 models)."""

from __future__ import annotations

import hashlib
import re

from gnn_a16z_2027.paths import corpus_ideas, model_path, section_path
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


def test_every_model_is_3x3x3_with_canonical_sections():
    for idea in corpus_ideas():
        code = idea["code"]
        text = model_path(code).read_text(encoding="utf-8")
        secs = parse_gnn_sections(text)
        assert secs["GNNSection"] == "ActInfPOMDP", code
        assert secs["ModelName"] == idea["planned_model_name"], code
        assert "num_hidden_states: 3" in secs["ModelParameters"], code
        assert "num_obs: 3" in secs["ModelParameters"], code
        assert "num_actions: 3" in secs["ModelParameters"], code
        assert "b_tensor_order: action_next_state_previous_state" in secs["ModelParameters"], code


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
