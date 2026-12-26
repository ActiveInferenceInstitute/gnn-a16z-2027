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
    assert len(obs_traces) == len(codes) == 46
    assert len(act_traces) == len(codes) == 46
    assert len(both_traces) == len(codes) == 46
    worst = None
    for i, left in enumerate(codes):
        A1, B1 = matrices[left]
        for right in codes[i + 1 :]:
            A2, B2 = matrices[right]
            d_a = max(abs(A1[r][c] - A2[r][c]) for r in range(3) for c in range(3))
            d_b = max(
                abs(B1[u][r][c] - B2[u][r][c])
                for u in range(3)
                for r in range(3)
                for c in range(3)
            )
            distance = max(d_a, d_b)
            if worst is None or distance < worst:
                worst = distance
    assert worst is not None and worst > 0.15, worst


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
