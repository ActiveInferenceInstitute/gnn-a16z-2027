"""Tests for the v3 reproducible IMRAD manuscript generator.

Most tests use synthetic 46-model fixtures in ``tmp_path``.  A few checks run
against the repository's committed inputs to verify completeness without
hardcoding repository values.
"""

from __future__ import annotations

import copy
import json
import math
import re
import shutil
import struct
import subprocess
import sys
import zlib
from pathlib import Path
from typing import Any

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from gnn_a16z_2027.formalisms import build_formalism_registry, model_equations_for  # noqa: E402
from gnn_a16z_2027.paper import (  # noqa: E402
    EXPECTED_FIGURES,
    EXPECTED_GRAPHICAL_ABSTRACTS,
    NARRATIVE_FILES,
    PAPER_SLUG,
    SUMMARY_FIGURES,
    SUPPORT_FILES,
    PaperInputError,
    build_paper,
    check_paper,
    collect_data,
    input_problems,
)

M01_DIR = ROOT / "ideas" / "M01_cost-down-everything"
SENS_CONDITIONS = [
    "baseline",
    "c_scale_0.5",
    "c_scale_1.5",
    "b_mix_uniform_0.2",
    "a_mix_uniform_0.2",
    "d_mix_uniform_0.3",
    "gamma_8",
    "gamma_32",
]


def _load_corpus(root: Path) -> list[dict[str, Any]]:
    corpus = yaml.safe_load((root / "corpus" / "ideas.yaml").read_text(encoding="utf-8"))
    return sorted(corpus["ideas"], key=lambda x: int(x["number"]))


def _write_placeholder_png(path: Path, width: int = 280, height: int = 190) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = b"".join(b"\x00" + bytes([240, 244, 248]) * width for _ in range(height))

    def chunk(kind: bytes, data: bytes) -> bytes:
        return (
            struct.pack(">I", len(data))
            + kind
            + data
            + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
        )

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 9))
    png += chunk(b"IEND", b"")
    path.write_bytes(png)


def _write_placeholder_pdf(path: Path, width: int = 446, height: int = 310) -> None:
    """Write a tiny valid one-page PDF without external libraries."""
    path.parent.mkdir(parents=True, exist_ok=True)
    content = b"0.2 0.4 0.8 rg 0 0 446 310 re f\n"
    objs = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {width} {height}] /Resources << >> /Contents 4 0 R >>".encode(),
        b"<< /Length " + str(len(content)).encode() + b" >>\nstream\n" + content + b"endstream",
    ]
    data = b"%PDF-1.4\n"
    offsets = []
    for i, obj in enumerate(objs, 1):
        offsets.append(len(data))
        data += f"{i} 0 obj\n".encode() + obj + b"\nendobj\n"
    xref = len(data)
    data += f"xref\n0 {len(objs) + 1}\n".encode() + b"0000000000 65535 f \n"
    for off in offsets:
        data += f"{off:010d} 00000 n \n".encode()
    data += f"trailer\n<< /Size {len(objs) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode()
    path.write_bytes(data)


def _make_section(base: dict[str, Any], idea: dict[str, Any]) -> dict[str, Any]:
    sec = copy.deepcopy(base)
    for key in (
        "number",
        "slug",
        "part",
        "part_title",
        "section",
        "title",
        "contributors",
        "contributor_team",
        "call_to_builders",
    ):
        sec[key] = copy.deepcopy(idea[key])
    sec["code"] = idea["code"]
    para = re.sub(r"\s+", " ", idea["paragraphs"][0]).strip()
    excerpt = para[:160] if len(para) > 160 else para
    if len(excerpt) < 30:
        excerpt = para
    sec["source"] = {
        "url": idea["source_url"],
        "anchor": idea["source_anchor"],
        "published": idea["published"],
        "heading": idea["source_heading"],
        "excerpt": excerpt,
    }
    sec["gnn_model"]["name"] = idea["planned_model_name"]
    sec["gnn_model"]["horizon"] = 12 if int(idea["number"]) == 1 else 10 + (int(idea["number"]) % 5)
    sec["gnn_model"]["decision_maker"] = f"Fixture decision maker for {idea['code']}: {idea['title']}."
    req = (
        f"Fixture request for {idea['code']} ({idea['title']}): builders should test the idea "
        "with a measurable decision loop."
    )
    if len(req) < 40:
        req += " This sentence keeps the schema minimum length satisfied."
    sec["request_or_prediction"] = req
    sec["thesis"] = f"Fixture thesis for {idea['code']}: {idea['title']} is formalized as an illustrative decision problem."
    active = sec.get("active_inference")
    if not isinstance(active, dict):
        active = {}
    sec["active_inference"] = {
        "inference_problem": active.get(
            "inference_problem",
            f"Fixture inference problem for {idea['code']}: the decision maker cannot observe the latent state directly and must infer it from noisy observations.",
        ),
        "epistemic_value": active.get(
            "epistemic_value",
            f"Fixture epistemic value for {idea['code']}: probing actions resolve state uncertainty before commitment.",
        ),
        "pragmatic_value": active.get(
            "pragmatic_value",
            f"Fixture pragmatic value for {idea['code']}: preferred observations reward actions that move the system toward the favorable state.",
        ),
        "policy_reading": active.get(
            "policy_reading",
            f"Fixture policy reading for {idea['code']}: the policy should switch across actions as beliefs change.",
        ),
    }
    return sec


def _horizon_for(num: int) -> int:
    return 12 if num == 1 else 10 + (num % 5)


def _action_counts_for(num: int, horizon: int, refined: bool) -> list[int]:
    if refined:
        if num <= 20:
            a = horizon // 3
            b = (horizon - a) // 2
            c = horizon - a - b
            return [a, b, c]
        a = max(1, (3 * horizon + 4) // 5)
        return [a, horizon - a, 0]
    if num <= 30:
        return [0, 0, horizon]
    if num <= 37:
        a = max(1, (7 * horizon + 9) // 10)
        if a > horizon:
            a = horizon
        return [a, horizon - a, 0]
    a = max(1, (9 * horizon + 9) // 10)
    if a >= horizon:
        a = horizon - 1
    return [a, horizon - a, 0]


def _normalized_entropy(counts: list[int]) -> float:
    total = sum(counts)
    if total <= 0:
        return 0.0
    h = 0.0
    for c in counts:
        if c > 0:
            p = c / total
            h -= p * math.log(p)
    return h / math.log(3)


def _synthetic_matrices() -> dict[str, Any]:
    return {
        "A": [[0.8, 0.1, 0.05], [0.15, 0.75, 0.15], [0.05, 0.15, 0.8]],
        "B": [
            [[0.7, 0.2, 0.1], [0.2, 0.6, 0.2], [0.1, 0.2, 0.7]],
            [[0.5, 0.3, 0.2], [0.3, 0.4, 0.3], [0.2, 0.3, 0.5]],
            [[0.6, 0.2, 0.1], [0.25, 0.5, 0.25], [0.15, 0.3, 0.65]],
        ],
        "C": [-1.0, 0.2, 1.2],
        "D": [0.6, 0.3, 0.1],
        "E": [0.4, 0.35, 0.25],
    }


def _ai_metrics_for(idea: dict[str, Any], refined: bool) -> dict[str, Any]:
    code = idea["code"]
    num = int(idea["number"])
    horizon = _horizon_for(num)
    counts = _action_counts_for(num, horizon, refined)
    distinct = sum(1 for x in counts if x > 0)
    max_share = max(counts) / horizon
    checks = {
        "distinct_actions": distinct >= 2,
        "max_action_share": max_share <= 0.8,
        "preference_gain": True,
        "efe_recomputed": True,
    }
    thresholds_passed = all(checks.values())
    pref_gain = (0.8 if refined else 1.2) + num / 1000.0
    eu = (0.6 if refined else 1.0) + num / 1000.0
    ig = 0.3 if refined else 0.2
    policy_entropy = 0.3 if refined else 0.4
    belief_initial = 0.2
    belief_final = 0.5 if refined else 0.1
    return {
        "code": code,
        "number": num,
        "model_name": idea["planned_model_name"],
        "title": idea["title"],
        "section": idea["section"],
        "part": idea["part"],
        "contributors": idea["contributors"],
        "idea_kind": idea.get("idea_kind", "prescription"),
        "timesteps": horizon,
        "action_counts": counts,
        "observation_counts": [horizon - 1, 1, 0],
        "distinct_actions": distinct,
        "max_action_share": round(max_share, 6),
        "action_entropy_normalized": round(_normalized_entropy(counts), 6),
        "action_switch_rate": 0.0 if distinct == 1 else 0.5,
        "mean_observed_preference": pref_gain,
        "prior_expected_preference": 0.0,
        "preference_gain": pref_gain,
        "mean_chosen_expected_utility": eu,
        "mean_chosen_info_gain": ig,
        "mean_chosen_neg_efe": eu + ig,
        "policy_entropy_normalized_mean": policy_entropy,
        "max_policy_prob_mean": 0.8,
        "belief_entropy_initial": belief_initial,
        "belief_entropy_final": belief_final,
        "belief_entropy_mean": 0.35,
        "belief_entropy_reduction": belief_initial - belief_final,
        "efe_recomputation_max_abs_error": 5e-7 if refined else 4e-7,
        "gamma": 16.0,
        "checks": checks,
        "thresholds_passed": thresholds_passed,
    }


def _summary_fixture(ideas: list[dict[str, Any]]) -> tuple[dict[str, Any], dict[str, dict[str, Any]]]:
    models: dict[str, Any] = {}
    per_model: dict[str, dict[str, Any]] = {}
    for idea in ideas:
        code = idea["code"]
        num = int(idea["number"])
        horizon = _horizon_for(num)
        actions = _action_counts_for(num, horizon, refined=True)
        obs = [horizon - 1, 1, 0]
        entry = {
            "code": code,
            "model_name": idea["planned_model_name"],
            "gnn_valid": True,
            "variables": 12,
            "connections": 11,
            "parsed_num_states": 3,
            "parsed_num_observations": 3,
            "parsed_num_actions": 3,
            "rendered": True,
            "executed": True,
            "simulation_success": True,
            "num_timesteps": horizon,
            "observation_counts": obs,
            "action_counts": actions,
            "mean_variational_free_energy": round(1.0 + num / 100, 4),
            "mean_neg_efe": round(0.5 + num / 200, 4),
            "all_beliefs_valid": True,
            "runtime_seconds": round(2.0 + num / 100, 2),
        }
        models[code] = entry
        per_model[code] = dict(entry)
    payload = {
        "schema_version": "1.0",
        "generated_at": "2026-12-24T00:00:00Z",
        "gnn_commit": "abc123def4567890",
        "gnn_version": "2026.12.16",
        "pymdp_version": "1.0.5",
        "counts": {"models": 46, "gnn_valid": 46, "rendered": 46, "executed": 46, "simulated": 46},
        "models": models,
    }
    return payload, per_model


def _interop_fixture(ideas: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "schema_version": "1.0",
        "method": {"name": "fixture_horizon1", "steps": 4, "seeds": [3, 4]},
        "chains": [
            {
                "id": "fixture-section-loop",
                "title": "Fixture section loop across the first three models",
                "kind": "section_loop",
                "sequence": ["M01", "M02", "M03"],
                "edges": [
                    {"from": "M01", "to": "M02", "semantic_type": "option", "mapping": [0, 1, 2], "rationale": "Fixture edge."},
                    {"from": "M02", "to": "M03", "semantic_type": "state", "mapping": [0, 1, 2], "rationale": "Fixture edge."},
                ],
                "steps": 4,
                "seeds": [3, 4],
                "per_edge_effects": {
                    "M01->M02": {"response_rate": 0.45, "n_observations": 8},
                    "M02->M03": {"response_rate": 0.40, "n_observations": 8},
                },
                "mean_response_rate": 0.425,
            },
            {
                "id": "fixture-spanning-loop",
                "title": "Fixture spanning loop across later models",
                "kind": "spanning_loop",
                "sequence": ["M04", "M05", "M06"],
                "edges": [
                    {"from": "M04", "to": "M05", "semantic_type": "evidence", "mapping": [0, 1, 2], "rationale": "Fixture edge."},
                    {"from": "M05", "to": "M06", "semantic_type": "outcome", "mapping": [0, 1, 2], "rationale": "Fixture edge."},
                ],
                "steps": 4,
                "seeds": [3, 4],
                "per_edge_effects": {
                    "M04->M05": {"response_rate": 0.40, "n_observations": 8},
                    "M05->M06": {"response_rate": 0.35, "n_observations": 8},
                },
                "mean_response_rate": 0.375,
            },
        ],
        "coverage": {
            "models_expected": 46,
            "models_covered": [idea["code"] for idea in ideas],
            "uncovered": [],
            "chains_covering_all": True,
        },
        "summary": {
            "n_chains": 2,
            "section_loops": 1,
            "spanning_loops": 1,
            "mean_response_rate": 0.400,
            "min_edge_response_rate": 0.123,
            "max_edge_response_rate": 0.701,
        },
    }


def _interop_sensitivity_fixture() -> dict[str, Any]:
    def cond(steps: int, seeds: list[int], mean: float) -> dict[str, Any]:
        return {
            "steps": steps,
            "seeds": seeds,
            "summary": {
                "n_chains": 2,
                "edges": 4,
                "coverage_models": 46,
                "models_expected": 46,
                "mean_response_rate": mean,
                "min_edge_response_rate": 0.12,
                "max_edge_response_rate": 0.70,
                "degenerate_edges": 0,
            },
            "chains": {},
        }

    conditions = {
        "default": cond(24, list(range(8)), 0.400),
        "shifted_seeds": cond(24, list(range(8, 16)), 0.410),
        "short_horizon": cond(12, list(range(8)), 0.401),
        "long_horizon": cond(48, list(range(8)), 0.399),
        "third_seed_block": cond(24, list(range(16, 24)), 0.405),
    }
    deltas = {
        name: {
            "reference": "default",
            "mean_response_rate_delta": 0.0 if name == "default" else conditions[name]["summary"]["mean_response_rate"] - 0.400,
            "min_edge_delta": 0.0,
            "max_edge_delta": 0.0,
            "degenerate_edges": 0,
            "degenerate_edges_delta": 0,
            "strict_between_0_and_1_edges": 4,
            "rank_correlation_vs_default": 1.0 if name in {"default", "short_horizon"} else 0.85,
        }
        for name in conditions
    }
    return {
        "schema_version": "1.0",
        "conditions": conditions,
        "comparison": {
            "condition_deltas": deltas,
            "seed_blocks": {"mean_edge_range": 0.03, "max_edge_range": 0.08, "max_edge_range_key": "fixture:M01->M02"},
            "horizon_effect": {"mean_edge_range": 0.02, "max_edge_range": 0.05, "max_edge_range_key": "fixture:M02->M03"},
        },
        "validation": {"committed_default_matches": True},
    }


def _validation_fixture() -> dict[str, Any]:
    return {
        "ok": True,
        "gnn_validation_ran": True,
        "gnn_validation_requested": True,
        "counts": {"selected": 46, "passed": 46, "failed": 0},
        "global_errors": [],
        "ideas": {f"M{i:02d}": {"ok": True} for i in range(1, 47)},
    }


def _active_summary_fixture(ideas: list[dict[str, Any]], *, label: str, refined: bool) -> dict[str, Any]:
    models: dict[str, Any] = {}
    for idea in ideas:
        code = idea["code"]
        metrics = _ai_metrics_for(idea, refined)
        compact = {k: v for k, v in metrics.items() if k not in {"actions", "observations"}}
        models[code] = compact

    def mean_over(key: str) -> float:
        vals = [float(m[key]) for m in models.values()]
        return sum(vals) / len(vals)

    distinct_counts = {str(k): sum(1 for m in models.values() if m["distinct_actions"] == k) for k in (1, 2, 3)}
    checks_failed = {
        key: sum(1 for m in models.values() if m["checks"][key] is not True)
        for key in ("distinct_actions", "max_action_share", "preference_gain", "efe_recomputed")
    }
    counts = {
        "models": len(models),
        "complete": len(models),
        "thresholds_passed": sum(1 for m in models.values() if m["thresholds_passed"]),
        **{f"distinct_actions_{k}": distinct_counts[str(k)] for k in (1, 2, 3)},
        "mean_distinct_actions": mean_over("distinct_actions"),
        "mean_action_entropy_normalized": mean_over("action_entropy_normalized"),
        "mean_max_action_share": mean_over("max_action_share"),
        "mean_preference_gain": mean_over("preference_gain"),
        "mean_chosen_expected_utility": mean_over("mean_chosen_expected_utility"),
        "mean_chosen_info_gain": mean_over("mean_chosen_info_gain"),
        "mean_belief_entropy_reduction": mean_over("belief_entropy_reduction"),
        "mean_belief_entropy_final": mean_over("belief_entropy_final"),
        "mean_policy_entropy_normalized": mean_over("policy_entropy_normalized_mean"),
        "max_efe_recomputation_error": max(float(m["efe_recomputation_max_abs_error"]) for m in models.values()),
        "checks_failed": checks_failed,
    }
    groups: dict[str, Any] = {}
    for idea in ideas:
        group = str(idea["section"])
        if group in groups:
            continue
        group_ideas = [x for x in ideas if x["section"] == group]
        codes = [x["code"] for x in group_ideas]
        gmodels = [models[c] for c in codes]
        groups[group] = {
            "part": int(idea["part"]),
            "codes": codes,
            "models": len(codes),
            "thresholds_passed": sum(1 for m in gmodels if m["thresholds_passed"]),
            "distinct_actions_counts": {
                str(k): sum(1 for m in gmodels if m["distinct_actions"] == k) for k in (1, 2, 3)
            },
            "mean_distinct_actions": sum(float(m["distinct_actions"]) for m in gmodels) / len(gmodels),
            "mean_action_entropy_normalized": sum(float(m["action_entropy_normalized"]) for m in gmodels) / len(gmodels),
            "mean_preference_gain": sum(float(m["preference_gain"]) for m in gmodels) / len(gmodels),
            "mean_chosen_expected_utility": sum(float(m["mean_chosen_expected_utility"]) for m in gmodels) / len(gmodels),
            "mean_chosen_info_gain": sum(float(m["mean_chosen_info_gain"]) for m in gmodels) / len(gmodels),
            "mean_belief_entropy_reduction": sum(float(m["belief_entropy_reduction"]) for m in gmodels) / len(gmodels),
        }
    return {
        "schema_version": "1.0",
        "generated_at": "2026-12-24T00:00:01Z",
        "label": label,
        "source": {
            "evidence_summary_sha256": "fixture",
            "evidence_generated_at": "2026-12-24T00:00:00Z",
            "gnn_version": "2026.12.16",
            "gnn_commit": "abc123def4567890",
            "pymdp_version": "1.0.5",
        },
        "thresholds": {
            "min_distinct_actions": 2,
            "max_single_action_share": 0.8,
            "min_preference_gain_exclusive": 0.0,
            "max_efe_recomputation_error": 0.01,
        },
        "counts": counts,
        "groups": groups,
        "models": models,
        "rankings": {"by_preference_gain": [], "by_chosen_info_gain": [], "by_action_entropy": []},
    }


def _active_model_file(idea: dict[str, Any]) -> dict[str, Any]:
    metrics = _ai_metrics_for(idea, refined=True)
    metadata = {
        k: metrics[k]
        for k in ("code", "number", "model_name", "title", "section", "part", "contributors", "idea_kind")
    }
    return {
        "schema_version": "1.0",
        "code": idea["code"],
        "metadata": metadata,
        "metrics": {k: v for k, v in metrics.items() if k not in {"title", "section", "part", "contributors", "idea_kind"}},
        "thresholds_passed": metrics["thresholds_passed"],
        "source": {
            "extracted": f"models/{idea['code']}/extracted.json",
            "simulation": f"models/{idea['code']}/simulation.json",
        },
    }


def _worked_fixture(idea: dict[str, Any], section: dict[str, Any]) -> dict[str, Any]:
    code = idea["code"]
    num = int(idea["number"])
    actions = [str(a.get("name", f"u{i}")) for i, a in enumerate(section["gnn_model"]["actions"])]
    states = [str(s.get("name", f"s{i}")) for i, s in enumerate(section["gnn_model"]["hidden_states"])]
    obs = [str(o.get("name", f"o{i}")) for i, o in enumerate(section["gnn_model"]["observations"])]
    base = 0.1 + (num % 7) / 100.0
    rows = []
    policy = [0.25, 0.55, 0.20]
    for i in range(3):
        eu = round(base - 0.01 * i, 6)
        ig = round(0.2 + 0.01 * i, 6)
        neg = round(eu + ig, 6)
        rows.append(
            {
                "index": i,
                "action_label": actions[i],
                "predicted_next_state": [0.45, 0.35, 0.20],
                "predicted_observation": [0.40, 0.35, 0.25],
                "expected_utility": eu,
                "expected_utility_terms": [eu, 0.0, 0.0],
                "info_gain": ig,
                "info_gain_terms": [[ig, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]],
                "info_gain_by_observation": [ig, 0.0, 0.0],
                "neg_efe": neg,
                "policy_probability": policy[i],
                "pymdp_neg_efe": round(neg + 4e-8, 8),
                "pymdp_policy_probability": round(policy[i] + 2e-8, 8),
            }
        )
    sel = max(range(3), key=lambda i: policy[i])
    t0 = {
        "observation_index": 1,
        "observation_label": obs[1],
        "prior_D": [0.6, 0.3, 0.1],
        "posterior_q0": [0.5, 0.3, 0.2],
        "prior_predictive_expected_preference": 0.1,
        "observed_preference_C_o0": 0.2,
        "actions": rows,
        "selected_action_index": sel,
        "selected_action_label": actions[sel],
        "selected_action_is_highest_probability": True,
        "highest_policy_probability_action_index": sel,
        "highest_policy_probability_action_label": actions[sel],
        "max_abs_efe_error": 4e-8,
        "max_abs_policy_probability_error": 2e-8,
        "interpretation": f"Fixture interpretation for {code}.",
    }
    t1 = {
        "action_index": sel,
        "action_label": actions[sel],
        "observation_index": 2,
        "observation_label": obs[2],
        "predicted_next_state": [0.45, 0.35, 0.20],
        "predicted_observation": [0.40, 0.35, 0.25],
        "unnormalized_posterior": [0.45, 0.35, 0.20],
        "posterior_q1": [0.45, 0.35, 0.20],
        "pymdp_q1": [0.45, 0.35, 0.20],
        "max_abs_belief_error": 3e-8,
        "interpretation": f"Fixture t=1 interpretation for {code}; not an empirical forecast.",
    }
    return {
        "schema_version": "1.1",
        "code": code,
        "number": num,
        "model_name": idea["planned_model_name"],
        "section": idea["section"],
        "title": idea["title"],
        "gamma": 16.0,
        "labels": {"states": states, "observations": obs, "actions": actions},
        "t0": t0,
        "t1": t1,
        "check": {
            "pymdp_efe_within_tolerance": True,
            "pymdp_policy_within_tolerance": True,
            "pymdp_t1_belief_within_tolerance": True,
            "tolerance": 1e-5,
            "all_finite": True,
        },
        "sources": {
            "extracted": f"models/{code}/extracted.json",
            "simulation": f"models/{code}/simulation.json",
        },
    }


def _worked_summary_fixture(ideas: list[dict[str, Any]], worked: dict[str, dict[str, Any]]) -> dict[str, Any]:
    per_model = {}
    for idea in ideas:
        code = idea["code"]
        t0 = worked[code]["t0"]
        t1 = worked[code]["t1"]
        per_model[code] = {
            "number": int(idea["number"]),
            "model_name": idea["planned_model_name"],
            "selected_action": t0["selected_action_index"],
            "selected_action_label": t0["selected_action_label"],
            "selected_action_is_highest_probability": True,
            "highest_policy_probability_action": t0["highest_policy_probability_action_index"],
            "highest_policy_probability_action_label": t0["highest_policy_probability_action_label"],
            "max_abs_efe_error": t0["max_abs_efe_error"],
            "max_abs_policy_probability_error": t0["max_abs_policy_probability_error"],
            "t1_action": t1["action_index"],
            "t1_observation": t1["observation_index"],
            "max_abs_t1_belief_error": t1["max_abs_belief_error"],
            "all_checks": True,
        }
    return {
        "schema_version": "1.1",
        "generated_at": "2026-12-24T00:00:02Z",
        "models": len(ideas),
        "all_checks_passed": True,
        "max_abs_efe_error": 4e-8,
        "max_abs_policy_probability_error": 2e-8,
        "max_abs_t1_belief_error": 3e-8,
        "tolerance": 1e-5,
        "per_model": per_model,
    }


def _robustness_fixture(ideas: list[dict[str, Any]], summary: dict[str, Any]) -> dict[str, Any]:
    seeds = [0, 1, 2, 3, 4]
    per_seed: dict[str, Any] = {}
    metrics_base = {
        "distinct_actions": 2.5,
        "max_action_share": 0.5,
        "action_entropy_normalized": 0.8,
        "action_switch_rate": 0.6,
        "mean_observed_preference": 0.4,
        "prior_expected_preference": -0.3,
        "preference_gain": 0.7,
        "mean_chosen_expected_utility": 0.4,
        "mean_chosen_info_gain": 0.3,
        "mean_chosen_neg_efe": 0.7,
        "policy_entropy_normalized_mean": 0.3,
        "max_policy_prob_mean": 0.8,
        "belief_entropy_initial": 0.4,
        "belief_entropy_final": 0.4,
        "belief_entropy_mean": 0.4,
        "belief_entropy_reduction": -0.05,
        "efe_recomputation_max_abs_error": 5e-7,
    }
    for seed in seeds:
        per_seed[str(seed)] = {
            "models": 46,
            "thresholds_passed": 46,
            "pass_rate": 1.0,
            "distinct_actions_histogram": {"1": 0, "2": 20, "3": 26},
            "checks_failed": {"distinct_actions": 0, "max_action_share": 0, "preference_gain": 0, "efe_recomputed": 0},
            "failing_codes": [],
            "mean": dict(metrics_base),
            "std": {k: 0.1 for k in metrics_base},
            "min": {k: 0.0 for k in metrics_base},
            "max": {k: 1.0 for k in metrics_base},
            "seed": seed,
        }
    ms_models: dict[str, Any] = {}
    for idea in ideas:
        code = idea["code"]
        metrics = _ai_metrics_for(idea, refined=True)
        ms_models[code] = {
            "pass_count": 5,
            "pass_rate": 1.0,
            "passes_all_seeds": True,
            "metrics_by_seed": {str(s): metrics for s in seeds},
            "mean": dict(metrics_base),
            "std": {k: 0.1 for k in metrics_base},
            "min": {k: 0.0 for k in metrics_base},
            "max": {k: 1.0 for k in metrics_base},
            "distinct_action_histogram": {str(metrics["distinct_actions"]): 5},
            "distinct_actions_by_seed": {str(s): metrics["distinct_actions"] for s in seeds},
            "gate_failures_by_seed": {str(s): 0 for s in seeds},
            "failing_gates_any_seed": [],
            "worst_seed": {"seed": 0, "gates_failed": 0, "metrics": metrics},
        }
    overall = {
        "models": 46,
        "model_seeds": 230,
        "thresholds_passed": 230,
        "pass_rate": 1.0,
        "models_passing_all_seeds": 46,
        "models_passing_all_seeds_codes": [i["code"] for i in ideas],
        "models_passing_any_seed": 46,
        "models_passing_any_seed_codes": [i["code"] for i in ideas],
        "models_failing_any_gate": 0,
        "models_failing_any_gate_codes": [],
        "distinct_actions_histogram": {"1": 0, "2": 100, "3": 130},
        "checks_failed": {"distinct_actions": 0, "max_action_share": 0, "preference_gain": 0, "efe_recomputed": 0},
        "gate_failure_counts": {"distinct_actions": 0, "max_action_share": 0, "preference_gain": 0, "efe_recomputed": 0},
        "pass_rate_by_seed": {str(s): 1.0 for s in seeds},
        "mean": dict(metrics_base),
        "std": {k: 0.1 for k in metrics_base},
        "min": {k: 0.0 for k in metrics_base},
        "max": {k: 1.0 for k in metrics_base},
    }
    conditions: dict[str, Any] = {}
    summary_comparison: dict[str, Any] = {}
    for name in SENS_CONDITIONS:
        summ = {
            "models": 46,
            "thresholds_passed": 46,
            "pass_rate": 1.0,
            "distinct_actions_histogram": {"1": 0, "2": 20, "3": 26},
            "checks_failed": {"distinct_actions": 0, "max_action_share": 0, "preference_gain": 0, "efe_recomputed": 0},
            "failing_codes": [],
            "mean": dict(metrics_base),
            "std": {k: 0.1 for k in metrics_base},
            "min": {k: 0.0 for k in metrics_base},
            "max": {k: 1.0 for k in metrics_base},
            "gates_passed": 184,
            "gates_available": 184,
            "models_preserving_all_gates": 46,
        }
        conditions[name] = {
            "summary": summ,
            "models": {
                i["code"]: {"gates_passed": 4, "checks_lost": [], "thresholds_passed": True}
                for i in ideas
            },
        }
        summary_comparison[name] = {
            "models": 46,
            "gates_passed": 184,
            "delta_gates_passed": 0,
            "models_preserving_all_gates": 46,
            "mean_distinct_actions": 2.5,
            "mean_action_entropy": 0.8,
            "mean_preference_gain": 0.7,
            "mean_chosen_eu": 0.4,
            "mean_chosen_ig": 0.3,
            "delta_mean_action_entropy": 0.0,
            "delta_mean_preference_gain": 0.0,
        }
    paired_metrics: dict[str, Any] = {}
    for key in (
        "gate_pass",
        "distinct_actions",
        "action_entropy_normalized",
        "max_action_share",
        "preference_gain",
        "mean_chosen_expected_utility",
        "mean_chosen_info_gain",
        "mean_chosen_neg_efe",
        "belief_entropy_reduction",
        "policy_entropy_normalized_mean",
    ):
        paired_metrics[key] = {
            "n": 46,
            "baseline_mean": 0.5,
            "refined_mean": 0.6,
            "mean_diff": 0.1,
            "sd_diff": 0.2,
            "bootstrap_ci_95": [0.05, 0.15],
            "n_positive": 30,
            "n_zero": 0,
            "n_negative": 16,
            "standardized_paired_effect": 0.5,
            "hedges_g": 0.49,
        }
    return {
        "schema_version": "1.0",
        "generated_at": "2026-12-24T00:00:03Z",
        "source": {
            "active_summary_label": "v2_refined",
            "baseline_label": "v1_baseline",
            "active_summary_sha256": "fixture",
            "baseline_summary_sha256": "fixture",
            "gnn_commit": "abc123def4567890",
            "gnn_version": "2026.12.16",
            "pymdp_version": "1.0.5",
            "seeds": seeds,
            "conditions": [c for c in SENS_CONDITIONS if c != "baseline"],
            "bootstrap": {"resamples": 10000, "rng_seed": 20261224},
        },
        "multiseed": {"seeds": seeds, "per_seed": per_seed, "overall": overall, "models": ms_models, "groups": {}},
        "sensitivity": {
            "design": {
                "baseline_condition": "baseline",
                "conditions": [c for c in SENS_CONDITIONS if c != "baseline"],
                "all_conditions": SENS_CONDITIONS,
                "seed": 0,
                "perturbations": {
                    "c_scale_0.5": {"kind": "c_scale", "value": 0.5},
                    "c_scale_1.5": {"kind": "c_scale", "value": 1.5},
                    "b_mix_uniform_0.2": {"kind": "b_mix", "value": 0.2},
                    "a_mix_uniform_0.2": {"kind": "a_mix", "value": 0.2},
                    "d_mix_uniform_0.3": {"kind": "d_mix", "value": 0.3},
                    "gamma_8": {"kind": "gamma", "value": 8.0},
                    "gamma_32": {"kind": "gamma", "value": 32.0},
                },
                "note": "Fixture sensitivity screen.",
            },
            "baseline_condition": "baseline",
            "conditions": conditions,
            "summary_comparison": summary_comparison,
            "fragile_models": [],
            "groups": {},
        },
        "paired_analysis": {
            "n": 46,
            "codes": [i["code"] for i in ideas],
            "missing_baseline_codes": [],
            "missing_refined_codes": [],
            "bootstrap": {"resamples": 10000, "rng_seed": 20261224},
            "metrics": paired_metrics,
            "gate_transitions": {"fail_to_pass": 39, "pass_to_fail": 0, "both_pass": 7, "both_fail": 0},
            "mcnemar_or_binomial_p": 3.6e-12,
            "caveats": ["Fixture descriptive summaries."],
            "units": {"other": "native metric units"},
        },
        "validation": {
            "seed0_matches_official": True,
            "seed0_mismatch_count": 0,
            "total_simulations": 552,
            "matrix_validation_errors": 0,
            "simulation_errors": 0,
        },
    }


def _state_contingency_fixture(ideas: list[dict[str, Any]], active: dict[str, Any]) -> dict[str, Any]:
    models: dict[str, Any] = {}
    activem = active.get("models", {}) if isinstance(active, dict) else {}
    groups_hist: dict[str, Any] = {}
    for idea in ideas:
        code = idea["code"]
        counts = activem.get(code, {}).get("action_counts", [4, 4, 4])
        observed = [i for i, c in enumerate(counts) if c > 0]
        models[code] = {
            "code": code,
            "section": idea["section"],
            "part": idea["part"],
            "gamma": 16.0,
            "timesteps": _horizon_for(int(idea["number"])),
            "grid_points": 231,
            "optimal_action_counts": [77, 77, 77],
            "optimal_action_fractions": [1 / 3, 1 / 3, 1 / 3],
            "n_optimal_actions": 3,
            "simplex_action_entropy_normalized": 1.0,
            "best_ig_action_counts": [80, 80, 71],
            "best_ig_action_fractions": [80 / 231, 80 / 231, 71 / 231],
            "n_best_ig_actions": 3,
            "tie_points": 0,
            "best_ig_tie_points": 0,
            "all_actions_ever_optimal": True,
            "tie_tolerance": 1e-9,
            "observed_action_counts": counts,
            "observed_distinct_actions": len(observed),
            "observed_actions": observed,
            "unused_actions": [i for i in range(3) if i not in observed],
            "grid_optimal_actions": [0, 1, 2],
            "grid_never_optimal_actions": [],
            "never_optimal_on_grid_but_observed": [],
            "never_observed_but_optimal_on_grid": [],
            "observed_and_grid_optimal_actions": observed,
            "observed_grid_optimal_count": len(observed),
            "grid_optimal_observed_fraction": 1.0,
            "observed_actions_grid_optimal_fraction": 1.0,
        }
        group = str(idea["section"])
        groups_hist.setdefault(
            group,
            {
                "part": int(idea["part"]),
                "codes": [],
                "models": 0,
                "optimal_action_count_histogram": {"1": 0, "2": 0, "3": 0},
                "best_ig_action_count_histogram": {"1": 0, "2": 0, "3": 0},
                "observed_distinct_actions_histogram": {"1": 0, "2": 0, "3": 0},
                "mean_n_optimal_actions": 3.0,
                "mean_simplex_action_entropy_normalized": 1.0,
                "mean_n_best_ig_actions": 3.0,
                "mean_observed_distinct_actions": 2.5,
                "mean_grid_optimal_observed_fraction": 1.0,
            },
        )
        g = groups_hist[group]
        g["codes"].append(code)
        g["models"] += 1
        g["optimal_action_count_histogram"]["3"] += 1
        g["best_ig_action_count_histogram"]["3"] += 1
        g["observed_distinct_actions_histogram"][str(len(observed))] += 1
    aggregates = {
        "models": 46,
        "grid_points": 231,
        "optimal_action_count_histogram": {"1": 0, "2": 0, "3": 46},
        "best_ig_action_count_histogram": {"1": 0, "2": 0, "3": 46},
        "mean_n_optimal_actions": 3.0,
        "mean_simplex_action_entropy_normalized": 1.0,
        "mean_n_best_ig_actions": 3.0,
        "mean_tie_points": 0.0,
        "total_tie_points": 0,
        "models_with_tie_points": [],
        "models_with_effectively_single_optimal_action": [],
        "models_with_all_actions_ever_optimal": [i["code"] for i in ideas],
        "models_unexercised_grid_optimal_actions": [],
        "models_with_never_observed_grid_optimal_actions": [],
        "unexercised_grid_optimal_actions_by_model": {},
        "models_with_never_optimal_on_grid_but_observed": [],
        "never_optimal_on_grid_but_observed_by_model": {},
        "models_with_zero_grid_optimal_but_observed": [],
        "observed_distinct_actions_histogram": {"1": 0, "2": 20, "3": 26},
        "observed_unused_actions_histogram": {"0": 26, "1": 20, "2": 0, "3": 0},
        "mean_observed_distinct_actions": 2.5,
        "mean_observed_unused_actions": 0.5,
        "models_with_unused_actions": [],
        "models_with_all_observed_actions_grid_optimal": [i["code"] for i in ideas],
        "mean_grid_optimal_observed_fraction": 1.0,
        "mean_observed_actions_grid_optimal_fraction": 1.0,
    }
    return {
        "schema_version": "1.0",
        "generated_at": "2026-12-24T00:00:04Z",
        "source": {"gnn_version": "2026.12.16", "pymdp_version": "1.0.5"},
        "thresholds_or_definitions": {
            "simplex_step": 0.05,
            "grid_points": 231,
            "gamma_default": 16.0,
            "tie_tolerance": 1e-9,
            "diagnostic_not_gate": "Fixture grid diagnostic.",
        },
        "models": models,
        "aggregates": aggregates,
        "groups": groups_hist,
    }


def _normalized_metrics_fixture(ideas: list[dict[str, Any]], active: dict[str, Any], baseline: dict[str, Any]) -> dict[str, Any]:
    models: dict[str, Any] = {}
    for idea in ideas:
        code = idea["code"]
        m = active["models"][code]
        b = baseline["models"][code]
        models[code] = {
            "v1": {
                "c_min": -2.0,
                "c_max": 2.0,
                "c_range": 4.0,
                "c_mean": 0.0,
                "preference_gain_raw": b["preference_gain"],
                "preference_gain_normalized": b["preference_gain"] / 4.0,
                "chosen_eu_raw": b["mean_chosen_expected_utility"],
                "chosen_eu_quantile": (b["mean_chosen_expected_utility"] + 2.0) / 4.0,
            },
            "v2": {
                "c_min": -1.5,
                "c_max": 1.5,
                "c_range": 3.0,
                "c_mean": 0.0,
                "preference_gain_raw": m["preference_gain"],
                "preference_gain_normalized": m["preference_gain"] / 3.0,
                "chosen_eu_raw": m["mean_chosen_expected_utility"],
                "chosen_eu_quantile": (m["mean_chosen_expected_utility"] + 1.5) / 3.0,
            },
        }

    def paired(block: str) -> dict[str, Any]:
        return {
            "n": 46,
            "baseline_mean": 0.5,
            "refined_mean": 0.4,
            "mean_diff": -0.1,
            "sd_diff": 0.2,
            "bootstrap_ci_95": [-0.15, -0.05],
            "n_positive": 10,
            "n_zero": 0,
            "n_negative": 36,
            "n_up": 10,
            "n_tie": 0,
            "n_down": 36,
            "standardized_paired_effect": -0.5,
            "hedges_g": -0.49,
            "field": block,
        }

    return {
        "schema_version": "1.0",
        "generated_at": "2026-12-24T00:00:05Z",
        "source": {"baseline_label": "v1_baseline", "refined_label": "v2_refined"},
        "models": models,
        "paired": {
            "preference_gain_normalized": paired("preference_gain_normalized"),
            "chosen_eu_quantile": paired("chosen_eu_quantile"),
            "preference_gain_raw": paired("preference_gain_raw"),
            "chosen_eu_raw": paired("chosen_eu_raw"),
            "c_range": paired("c_range"),
        },
        "decomposition": {
            "raw_preference_gain_mean_v1": 1.0,
            "raw_preference_gain_mean_v2": 0.8,
            "raw_preference_gain_drop": -0.2,
            "counterfactual_v2_pg_norm_at_v1_c_range": 0.85,
            "within_model_normalized_contribution_at_v1_scale": -0.15,
            "c_scale_contribution_at_v2_normalized_pg": -0.05,
            "within_model_normalized_share": 0.75,
            "c_scale_share": 0.25,
            "alternative_c_scale_contribution_at_v1_normalized_pg": -0.06,
            "alternative_within_model_normalized_contribution_at_v2_scale": -0.14,
            "shapley_c_scale_contribution": -0.055,
            "shapley_c_scale_share": 0.275,
            "c_scale_compression_forgone_raw_pg": 0.05,
            "formula_c_scale_magnitude_mean_r1_minus_r2_times_pg_norm_v2": 0.05,
            "correlation_delta_pg_raw_vs_delta_c_range": 0.5,
        },
        "v1_c_ranges_fallback": {
            idea["code"]: {"c_min": -2.0, "c_max": 2.0, "c_range": 4.0, "c_mean": 0.0} for idea in ideas
        },
        "notes": ["Fixture descriptive normalized metrics."],
    }


def _make_fixture(
    tmp_path: Path,
    *,
    complete: bool = True,
    with_evidence: bool = True,
    with_interop: bool = True,
    with_active: bool = True,
    with_figures: bool = True,
) -> tuple[Path, list[dict[str, Any]]]:
    root = tmp_path / "repo"
    (root / "corpus").mkdir(parents=True)
    (root / "schema").mkdir()
    (root / "manuscript").mkdir()
    (root / "interop").mkdir()
    shutil.copy2(ROOT / "corpus" / "ideas.yaml", root / "corpus" / "ideas.yaml")
    shutil.copy2(ROOT / "corpus" / "manifest.json", root / "corpus" / "manifest.json")
    shutil.copy2(ROOT / "schema" / "section.schema.json", root / "schema" / "section.schema.json")
    shutil.copy2(ROOT / "interop" / "chains.yaml", root / "interop" / "chains.yaml")
    for name in NARRATIVE_FILES + SUPPORT_FILES:
        shutil.copy2(ROOT / "manuscript" / name, root / "manuscript" / name)
    ideas = _load_corpus(root)
    base = yaml.safe_load((M01_DIR / "section.yaml").read_text(encoding="utf-8"))
    sections: dict[str, dict[str, Any]] = {}
    for idea in ideas:
        code = idea["code"]
        d = root / "ideas" / f"{code}_{idea['slug']}"
        d.mkdir(parents=True)
        if code == "M01":
            shutil.copy2(M01_DIR / "section.yaml", d / "section.yaml")
            sections[code] = yaml.safe_load((d / "section.yaml").read_text(encoding="utf-8"))
        elif complete:
            sec = _make_section(base, idea)
            sections[code] = sec
            (d / "section.yaml").write_text(
                yaml.safe_dump(sec, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8"
            )
        elif code == "M02":
            sec = _make_section(base, idea)
            sec["thesis"] = "TODO: unfinished thesis"
            (d / "section.yaml").write_text(
                yaml.safe_dump(sec, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8"
            )
        (d / "model.gnn.md").write_text(f"ModelName: {idea['planned_model_name']}\n", encoding="utf-8")
    if with_figures:
        figures = root / "manuscript" / "figures"
        for name in SUMMARY_FIGURES:
            _write_placeholder_png(figures / name)
            _write_placeholder_pdf(root / "manuscript" / "figures" / "pdf" / (Path(name).stem + ".pdf"))
        for idea in ideas:
            _write_placeholder_png(figures / "models" / f"{idea['code']}.png")
            _write_placeholder_pdf(root / "manuscript" / "figures" / "models_pdf" / f"{idea['code']}.pdf")
        # Full-page graphical abstract plates: cover + one per idea (PNG + PDF).
        _write_placeholder_png(figures / "graphical_abstract_cover.png")
        _write_placeholder_pdf(figures / "graphical_abstract_cover.pdf")
        for idea in ideas:
            _write_placeholder_png(figures / "abstracts" / f"{idea['code']}.png")
            _write_placeholder_pdf(figures / "abstracts" / f"{idea['code']}.pdf")
    mats = _synthetic_matrices()
    evidence_dir = root / "evidence"
    evidence_dir.mkdir(exist_ok=True)
    summary, per_model_summaries = _summary_fixture(ideas)
    active_summary = _active_summary_fixture(ideas, label="v2_refined", refined=True)
    baseline_summary = _active_summary_fixture(ideas, label="v1_baseline", refined=False)
    worked = {idea["code"]: _worked_fixture(idea, sections.get(idea["code"], base)) for idea in ideas}
    if with_evidence:
        (evidence_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        (evidence_dir / "validation.json").write_text(json.dumps(_validation_fixture(), indent=2) + "\n", encoding="utf-8")
        (evidence_dir / "interop_sensitivity.json").write_text(
            json.dumps(_interop_sensitivity_fixture(), indent=2) + "\n", encoding="utf-8"
        )
        (evidence_dir / "robustness_summary.json").write_text(
            json.dumps(_robustness_fixture(ideas, summary), indent=2) + "\n", encoding="utf-8"
        )
        (evidence_dir / "state_contingency_summary.json").write_text(
            json.dumps(_state_contingency_fixture(ideas, active_summary), indent=2) + "\n", encoding="utf-8"
        )
        (evidence_dir / "normalized_metrics_summary.json").write_text(
            json.dumps(_normalized_metrics_fixture(ideas, active_summary, baseline_summary), indent=2) + "\n",
            encoding="utf-8",
        )
        (evidence_dir / "worked_examples_summary.json").write_text(
            json.dumps(_worked_summary_fixture(ideas, worked), indent=2) + "\n", encoding="utf-8"
        )
    if with_interop:
        (evidence_dir / "interop_results.json").write_text(
            json.dumps(_interop_fixture(ideas), indent=2) + "\n", encoding="utf-8"
        )
    if with_active:
        (evidence_dir / "active_inference_summary.json").write_text(
            json.dumps(active_summary, indent=2) + "\n", encoding="utf-8"
        )
        (evidence_dir / "baseline_v1_active_inference.json").write_text(
            json.dumps(baseline_summary, indent=2) + "\n", encoding="utf-8"
        )
        ai_dir = evidence_dir / "active_inference"
        ai_dir.mkdir(parents=True, exist_ok=True)
        for idea in ideas:
            (ai_dir / f"{idea['code']}.json").write_text(
                json.dumps(_active_model_file(idea), indent=2) + "\n", encoding="utf-8"
            )
    if with_evidence:
        worked_dir = evidence_dir / "worked_examples"
        worked_dir.mkdir(parents=True, exist_ok=True)
        for idea in ideas:
            code = idea["code"]
            (worked_dir / f"{code}.json").write_text(
                json.dumps(worked[code], indent=2) + "\n", encoding="utf-8"
            )
            mdir = evidence_dir / "models" / code
            mdir.mkdir(parents=True, exist_ok=True)
            extracted = {
                "status": "success",
                "data": {
                    "num_states": 3,
                    "num_observations": 3,
                    "num_actions": 3,
                    "model_name": idea["planned_model_name"],
                    "A_matrix": mats["A"],
                    "B_matrix": mats["B"],
                    "C_vector": mats["C"],
                    "D_vector": mats["D"],
                    "E_vector": mats["E"],
                },
                "error": None,
            }
            (mdir / "extracted.json").write_text(json.dumps(extracted, indent=2) + "\n", encoding="utf-8")
            horizon = _horizon_for(int(idea["number"]))
            counts = _action_counts_for(int(idea["number"]), horizon, refined=True)
            actions: list[int] = []
            for idx, count in enumerate(counts):
                actions.extend([idx] * count)
            observations = [i % 3 for i in range(horizon)]
            beliefs = [[0.5, 0.3, 0.2] for _ in range(horizon)]
            policy = []
            for a in actions:
                row = [0.1, 0.1, 0.1]
                row[a] = 0.8
                policy.append(row)
            simulation = {
                "schema_version": "pymdp_simulation_v1",
                "success": True,
                "framework": "PyMDP",
                "pymdp_version": "1.0.5",
                "model_name": idea["planned_model_name"],
                "num_timesteps": horizon,
                "observations": observations,
                "actions": actions,
                "beliefs": beliefs,
                "policy_posterior": policy,
                "expected_free_energy": [[0.1, 0.2, 0.3] for _ in range(horizon)],
                "model_parameters": {"gamma": 16.0},
                "validation": {"all_beliefs_valid": True, "all_valid": True},
            }
            (mdir / "simulation.json").write_text(json.dumps(simulation, indent=2) + "\n", encoding="utf-8")
            (mdir / "summary.json").write_text(
                json.dumps(per_model_summaries[code], indent=2) + "\n", encoding="utf-8"
            )
    return root, ideas


def _run_cli(args: list[str], timeout: int = 300) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "build_paper.py"), *args],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        timeout=timeout,
    )


def _flat(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def _model_sections(md: str) -> list[str]:
    lines = md.splitlines()
    starts = [i for i, line in enumerate(lines) if re.match(r"^## 3\.\d+ Model ", line)]
    discussion = next((i for i, line in enumerate(lines) if line.startswith("# 4 Discussion")), len(lines))
    sections: list[str] = []
    for k, start in enumerate(starts):
        end = starts[k + 1] if k + 1 < len(starts) else discussion
        sections.append("\n".join(lines[start:end]))
    return sections


def test_formalisms_registry_and_model_equations_are_auto_numbered() -> None:
    registry = build_formalism_registry()
    counts = registry.counts()
    assert counts["definition"] == 9
    assert counts["gate"] == 1
    assert counts["protocol"] == 2
    assert counts["equation"] == 23
    eq = registry.find("eq:predicted-state")
    assert eq.number == 5
    assert registry.resolve_ref("eq:predicted-state") == "Equation (5)"
    assert registry.resolve_ref("def:generative-model", fmt="latex") == "\\hyperref[def:generative-model]{Definition 1}"
    # Instantiated equations reflect actual matrix values, not a fixed template string.
    section = yaml.safe_load((M01_DIR / "section.yaml").read_text(encoding="utf-8"))
    mats = _synthetic_matrices()
    eqs1 = model_equations_for(section, mats, gamma=16.0)
    mats2 = copy.deepcopy(mats)
    mats2["C"][0] = -1.234
    eqs2 = model_equations_for(section, mats2, gamma=16.0)
    assert "(-1, 0.2, 1.2)" in eqs1.equations[2].latex_body
    assert "-1.234" in eqs2.equations[2].latex_body
    assert [e.number for e in eqs1.equations] == [f"M01.{i}" for i in range(1, 6)]


def test_strict_build_requires_all_sections_and_evidence(tmp_path: Path) -> None:
    root, _ = _make_fixture(
        tmp_path, complete=False, with_evidence=False, with_interop=False, with_active=False, with_figures=False
    )
    out = tmp_path / "out"
    with pytest.raises(PaperInputError) as excinfo:
        build_paper(root=root, out_dir=out, skip_pdf=True)
    msg = str(excinfo.value)
    assert "incomplete or missing" in msg
    assert "M02" in msg and "M46" in msg
    assert "evidence/summary.json" in msg
    assert "evidence/interop_results.json" in msg
    assert "evidence/active_inference_summary.json" in msg
    assert "evidence/baseline_v1_active_inference.json" in msg
    assert "evidence/active_inference/M01.json" in msg
    assert "manuscript/figures/models/M01.png" in msg
    assert "active_inference" in msg
    proc = _run_cli(["--root", str(root), "--out-dir", str(out), "--skip-pdf"])
    assert proc.returncode != 0
    assert "Missing or incomplete inputs" in proc.stderr
    assert not (out / f"{PAPER_SLUG}.md").exists()


def test_allow_partial_with_m01(tmp_path: Path) -> None:
    root, _ = _make_fixture(tmp_path, complete=False, with_evidence=False, with_interop=False, with_active=False)
    out = tmp_path / "partial-out"
    proc = _run_cli(["--root", str(root), "--out-dir", str(out), "--skip-pdf", "--allow-partial"])
    assert proc.returncode == 0, proc.stderr
    assert "partial development build" in proc.stdout
    md_path = out / f"{PAPER_SLUG}.md"
    tex_path = out / f"{PAPER_SLUG}.tex"
    html_path = out / f"{PAPER_SLUG}.html"
    assert md_path.exists() and tex_path.exists() and html_path.exists()
    assert not (out / f"{PAPER_SLUG}.pdf").exists()
    md = md_path.read_text(encoding="utf-8")
    assert "Partial development build" in md
    assert "## 3.9 Model 1 (M01) — Cost-Down Learning Curve" in md
    assert "## 3.10 Model 2 (M02)" not in md
    for path in (md_path, tex_path, html_path):
        text = path.read_text(encoding="utf-8")
        assert not re.search(r"\{\{[A-Za-z0-9_]+\}\}", text)
        assert "[[" not in text
        assert "TODO" not in text
    manifest = json.loads((out / "generated" / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["partial"] is True
    assert manifest["n_models_included"] == 1


def test_complete_fixture_builds_all_46_models(tmp_path: Path) -> None:
    root, ideas = _make_fixture(tmp_path, complete=True)
    out = tmp_path / "full-out"
    report = build_paper(root=root, out_dir=out, skip_pdf=True)
    assert report["ok"] and not report["partial"]
    assert report["n_models_included"] == 46
    md = (out / f"{PAPER_SLUG}.md").read_text(encoding="utf-8")
    tex = (out / f"{PAPER_SLUG}.tex").read_text(encoding="utf-8")
    html = (out / f"{PAPER_SLUG}.html").read_text(encoding="utf-8")
    flat = _flat(md)

    positions = []
    for idea in ideas:
        number = int(idea["number"])
        heading = f"## 3.{8 + number} Model {number} ({idea['code']}) — {idea['planned_model_name']}"
        assert heading in md, heading
        positions.append(md.index(heading))
    assert positions == sorted(positions)
    assert len(re.findall(r"^## 3\.\d+ Model ", md, flags=re.M)) == 46
    assert "Fixture request for M02" in flat
    assert "Fixture decision maker for M03" in flat
    assert "Fixture request for M46" in flat
    assert "[@" not in md
    assert "\\documentclass" in tex and "\\begin{document}" in tex and "\\end{document}" in tex
    assert "<style>" in html and '<link rel="stylesheet"' not in html
    assert "data:image/png;base64" not in html
    assert 'src="figures/models/M01.png"' in html
    assert 'src="figures/fig_corpus_map.png"' in html
    for name in SUMMARY_FIGURES:
        assert f"](figures/{name})" in md
        assert (out / "figures" / name).exists()
    assert len(re.findall(r"\]\(figures/models/M\d\d\.png\)", md)) == 46
    # Full-page graphical abstracts: cover + 46 idea plates in MD/HTML/TeX.
    assert "# Graphical Abstracts" in md
    assert "](figures/graphical_abstract_cover.png)" in md
    assert len(re.findall(r"\]\(figures/abstracts/M\d\d\.png\)", md)) == 46
    assert 'src="figures/graphical_abstract_cover.png"' in html
    assert 'src="figures/abstracts/M01.png"' in html
    assert 'src="figures/abstracts/M46.png"' in html
    assert len(re.findall(r"<img\b", html)) == EXPECTED_FIGURES + EXPECTED_GRAPHICAL_ABSTRACTS
    assert "figures/graphical_abstract_cover.pdf" in tex
    assert "figures/abstracts/M01.pdf" in tex and "figures/abstracts/M46.pdf" in tex
    assert "\\pdfbookmark[1]{Cover graphical abstract}{ga-cover}" in tex
    assert "\\pdfbookmark[1]{Idea Graphical Abstracts}{ga-section}" in tex
    assert "\\pdfbookmark[2]{M01 - Cost-Down Learning Curve}{ga-M01}" in tex
    assert len(re.findall(r"\\includegraphics", tex)) == EXPECTED_FIGURES + EXPECTED_GRAPHICAL_ABSTRACTS
    assert "hidelinks" not in tex
    assert "B00020" in tex and "linkred" in tex
    assert "geometry" in tex or "left=0.95in" in tex

    # Tables and equations.
    assert len(re.findall(r"^\|(?:\s*:?-{3,}:?\s*\|)+$", md, flags=re.M)) == 60
    assert len(re.findall(r"\\text\{\(M\d\d\.\d\)\}", md)) == 230
    assert len(re.findall(r"\\text\{\(\d+\)\}", md)) == 23
    assert html.count("<table") == 60
    tables = re.findall(r"<table.*?</table>", html, re.S)
    assert all("<caption" in t for t in tables)
    assert len(re.findall(r'<th[^>]*scope="col"', html)) == len(re.findall(r"<th\b", html))
    assert "--link: #B00020" in html
    assert "Default styles provided by pandoc" not in html
    assert "body, a, a:visited, blockquote" not in html
    assert "color: var(--link)" in html

    # Model subsections: calibrated wording, worked table, equations, figures, callouts.
    sections = _model_sections(md)
    assert len(sections) == 46
    for idx, sec in enumerate(sections, start=1):
        flat_sec = _flat(sec)
        assert "Idea and source." in flat_sec
        assert "GNN model." in flat_sec
        assert "Decision maker:" in flat_sec
        assert "Design intent (authored, not observed)." in flat_sec
        assert "Observed run (design seed 0)." in flat_sec
        assert "Active inference reading." not in flat_sec
        assert "PASS" not in flat_sec and "FAIL" not in flat_sec
        assert "gates PASS" not in flat_sec
        assert "Instantiated one-step equations." in flat_sec
        assert "Worked two-step example." in flat_sec
        assert "Ports and evaluation." in flat_sec
        assert "EFE recomputation maximum absolute error" in flat_sec
        assert "Figure " in flat_sec and f"Figure {idx + 3} shows" in flat_sec
        code = f"M{idx:02d}"
        assert f"](figures/models/{code}.png)" in sec
        assert f"**Figure {idx + 3}.** Model {idx} ({code})" in flat_sec
        assert "```" not in sec
        assert re.search(r"e-\d\d", flat_sec)

    cards = sorted((out / "generated" / "models").glob("M*.md"))
    assert len(cards) == 46
    for card in cards:
        code = card.stem
        text = card.read_text(encoding="utf-8")
        assert "## Active inference reading" in text
        assert "## Worked two-step example" in text
        assert "## Instantiated equations" in text
        assert "## Figure" in text
        assert f"](../../figures/models/{code}.png)" in text

    manifest = json.loads((out / "generated" / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["schema_version"] == "2.1"
    assert manifest["paper_version"] == "4.0"
    assert manifest["partial"] is False
    assert manifest["n_models_included"] == 46
    assert manifest["n_models_expected"] == 46
    assert manifest["complete_inputs"] is True
    assert len(manifest["models"]) == 46
    assert manifest["models"][0]["subsection_heading"] == "## 3.9 Model 1 (M01) — Cost-Down Learning Curve"
    assert manifest["models"][0]["figure_number"] == 4
    assert manifest["figures"]["n_available"] == EXPECTED_FIGURES
    ga_manifest = manifest["figures"]["graphical_abstracts"]
    assert ga_manifest["n_expected"] == EXPECTED_GRAPHICAL_ABSTRACTS == 47
    assert ga_manifest["n_available"] == 47
    assert ga_manifest["cover_png"] == "figures/graphical_abstract_cover.png"
    assert ga_manifest["cover_pdf"] == "figures/graphical_abstract_cover.pdf"
    assert len(ga_manifest["ideas"]) == 46 and len(ga_manifest["ideas_pdf"]) == 46
    assert ga_manifest["ideas"]["M01"] == "figures/abstracts/M01.png"
    assert ga_manifest["ideas_pdf"]["M46"] == "figures/abstracts/M46.pdf"
    plist = manifest.get("input_sha256")
    assert isinstance(plist, dict)
    for rel in (
        "corpus/ideas.yaml",
        "corpus/manifest.json",
        "manuscript/00_abstract.md",
        "manuscript/references.bib",
        "manuscript/latex_preamble.tex",
        "manuscript/paper.css",
        "manuscript/publication.json",
        "ideas/M01_cost-down-everything/section.yaml",
        "ideas/M01_cost-down-everything/model.gnn.md",
        "evidence/models/M01/extracted.json",
        "evidence/models/M01/simulation.json",
        "evidence/models/M01/summary.json",
        "evidence/worked_examples/M01.json",
        "evidence/robustness_summary.json",
        "evidence/state_contingency_summary.json",
        "evidence/normalized_metrics_summary.json",
        "evidence/interop_sensitivity.json",
        "manuscript/figures/models/M01.png",
        "manuscript/figures/models_pdf/M01.pdf",
        "manuscript/figures/fig_corpus_map.png",
        "manuscript/figures/pdf/fig_corpus_map.pdf",
        "manuscript/figures/graphical_abstract_cover.png",
        "manuscript/figures/graphical_abstract_cover.pdf",
        "manuscript/figures/abstracts/M01.png",
        "manuscript/figures/abstracts/M01.pdf",
        "manuscript/figures/abstracts/M46.png",
        "manuscript/figures/abstracts/M46.pdf",
    ):
        assert rel in plist, rel
    assert manifest["formalisms"]["counts"]["equation"] == 23
    assert manifest["output_sha256"][f"{PAPER_SLUG}.md"]
    assert manifest["output_sha256"]["generated/models/M01.md"]
    # Worked table values match the JSON source (rounded to 3 decimals).
    worked = json.loads(
        (root / "evidence" / "worked_examples" / "M01.json").read_text(encoding="utf-8")
    )
    t0 = worked["t0"]
    for row in t0["actions"]:
        assert f"{row['expected_utility']:.3f}" in md
        assert f"{row['info_gain']:.3f}" in md
        assert f"{row['neg_efe']:.3f}" in md
    assert f"{t0['max_abs_efe_error']:.2e}" in md

    check = check_paper(root=root, out_dir=out, skip_pdf=True)
    assert check["ok"], check["errors"]


def test_gfm_pipe_tables_parse_as_html_tables(tmp_path: Path) -> None:
    if not shutil.which("pandoc"):
        pytest.skip("pandoc is not installed")
    root, _ = _make_fixture(tmp_path, complete=True)
    out = tmp_path / "gfm-out"
    build_paper(root=root, out_dir=out, skip_pdf=True)
    md = (out / f"{PAPER_SLUG}.md").read_text(encoding="utf-8")
    proc = subprocess.run(
        ["pandoc", "-f", "gfm", "-t", "html"], input=md, capture_output=True, text=True, check=True
    )
    assert proc.stdout.count("<table") >= 60


def test_numbers_reflect_inputs_and_stage_failures(tmp_path: Path) -> None:
    root, _ = _make_fixture(tmp_path, complete=True)
    summary_path = root / "evidence" / "summary.json"
    interop_path = root / "evidence" / "interop_results.json"
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    interop = json.loads(interop_path.read_text(encoding="utf-8"))
    summary["models"]["M01"]["gnn_valid"] = False
    summary["models"]["M01"]["executed"] = False
    summary["counts"]["gnn_valid"] = 45
    summary["counts"]["executed"] = 45
    interop["summary"]["mean_response_rate"] = 0.3333
    interop["summary"]["min_edge_response_rate"] = 0.1111
    interop["summary"]["max_edge_response_rate"] = 0.6666
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    pm_summary_path = root / "evidence" / "models" / "M01" / "summary.json"
    pm_summary = json.loads(pm_summary_path.read_text(encoding="utf-8"))
    pm_summary["gnn_valid"] = False
    pm_summary["executed"] = False
    pm_summary_path.write_text(json.dumps(pm_summary, indent=2), encoding="utf-8")
    interop_path.write_text(json.dumps(interop, indent=2), encoding="utf-8")
    out = tmp_path / "changed-out"
    build_paper(root=root, out_dir=out, skip_pdf=True)
    md = (out / f"{PAPER_SLUG}.md").read_text(encoding="utf-8")
    flat = _flat(md)
    assert re.search(r"`gnn validate --strict` \(`gnn_valid`\)\s*\|\s*45 / 46", md)
    assert "0.333" in flat and "0.111" in flat and "0.667" in flat
    assert "mean edge response rate was 0.333" in flat
    assert "mean edge response rate was 0.400" not in flat
    m01 = _flat(_model_sections(md)[0])
    assert "strict-analyzable/rendered/executed/simulated = no/yes/no/yes" in m01
    abstract = _flat(md.split("# Abstract", 1)[1].split("# 1 Introduction", 1)[0])
    assert "45/46" in abstract


def test_worked_json_and_matrix_changes_propagate(tmp_path: Path) -> None:
    root, _ = _make_fixture(tmp_path, complete=True)
    out = tmp_path / "prop-out"
    build_paper(root=root, out_dir=out, skip_pdf=True)
    md_before = (out / f"{PAPER_SLUG}.md").read_text(encoding="utf-8")
    assert "0.550" in _flat(_model_sections(md_before)[0])
    worked_path = root / "evidence" / "worked_examples" / "M01.json"
    worked = json.loads(worked_path.read_text(encoding="utf-8"))
    worked["t0"]["actions"][1]["action_label"] = "Renamed action XYZ"
    worked["t0"]["actions"][1]["policy_probability"] = 0.777
    worked_path.write_text(json.dumps(worked, indent=2), encoding="utf-8")
    extracted_path = root / "evidence" / "models" / "M01" / "extracted.json"
    extracted = json.loads(extracted_path.read_text(encoding="utf-8"))
    extracted["data"]["C_vector"] = [-1.234, 0.2, 1.2]
    extracted_path.write_text(json.dumps(extracted, indent=2), encoding="utf-8")
    # Cross-check active counts unaffected; worked summary consistency check
    ws_path = root / "evidence" / "worked_examples_summary.json"
    ws = json.loads(ws_path.read_text(encoding="utf-8"))
    ws["per_model"]["M01"]["max_abs_efe_error"] = worked["t0"]["max_abs_efe_error"]
    ws_path.write_text(json.dumps(ws, indent=2), encoding="utf-8")
    build_paper(root=root, out_dir=out, skip_pdf=True)
    md_after = (out / f"{PAPER_SLUG}.md").read_text(encoding="utf-8")
    assert "Renamed action XYZ" in md_after
    assert "0.777" in _flat(_model_sections(md_after)[0])
    assert "-1.234" in md_after
    card = (out / "generated" / "models" / "M01.md").read_text(encoding="utf-8")
    assert "Renamed action XYZ" in card


def test_value_propagation_from_active_inference_inputs(tmp_path: Path) -> None:
    root, _ = _make_fixture(tmp_path, complete=True)
    summary_path = root / "evidence" / "active_inference_summary.json"
    baseline_path = root / "evidence" / "baseline_v1_active_inference.json"
    m01_path = root / "evidence" / "active_inference" / "M01.json"
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    baseline = json.loads(baseline_path.read_text(encoding="utf-8"))
    summary["counts"]["thresholds_passed"] = 44
    summary["counts"]["mean_chosen_info_gain"] = 0.4321
    baseline["counts"]["thresholds_passed"] = 5
    baseline["counts"]["mean_chosen_info_gain"] = 0.1234
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    baseline_path.write_text(json.dumps(baseline, indent=2), encoding="utf-8")
    m01 = json.loads(m01_path.read_text(encoding="utf-8"))
    m01["metrics"]["preference_gain"] = 0.777
    m01_path.write_text(json.dumps(m01, indent=2), encoding="utf-8")
    out = tmp_path / "ai-changed-out"
    build_paper(root=root, out_dir=out, skip_pdf=True)
    md = (out / f"{PAPER_SLUG}.md").read_text(encoding="utf-8")
    flat = _flat(md)
    assert "from 5 to 44" in flat
    assert "0.432" in flat and "0.123" in flat
    m01_section = _flat(_model_sections(md)[0])
    assert "preference gain 0.777" in m01_section


def test_incomplete_evidence_or_coverage_is_rejected(tmp_path: Path) -> None:
    root, _ = _make_fixture(tmp_path, complete=True)
    summary_path = root / "evidence" / "summary.json"
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    del summary["models"]["M46"]
    summary["counts"]["models"] = 45
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    with pytest.raises(PaperInputError) as excinfo:
        build_paper(root=root, out_dir=tmp_path / "out1", skip_pdf=True)
    assert "evidence/summary.json" in str(excinfo.value) and "M46" in str(excinfo.value)

    root2, _ = _make_fixture(tmp_path / "second", complete=True)
    interop_path = root2 / "evidence" / "interop_results.json"
    interop = json.loads(interop_path.read_text(encoding="utf-8"))
    interop["coverage"]["models_covered"] = [c for c in interop["coverage"]["models_covered"] if c != "M46"]
    interop["coverage"]["uncovered"] = ["M46"]
    interop["coverage"]["chains_covering_all"] = False
    interop_path.write_text(json.dumps(interop, indent=2), encoding="utf-8")
    with pytest.raises(PaperInputError) as excinfo2:
        build_paper(root=root2, out_dir=tmp_path / "out2", skip_pdf=True)
    assert "evidence/interop_results.json" in str(excinfo2.value) and "M46" in str(excinfo2.value)
    report = build_paper(root=root2, out_dir=tmp_path / "partial2", allow_partial=True, skip_pdf=True)
    assert report["partial"] is True


def test_missing_v3_inputs_or_figures_are_rejected(tmp_path: Path) -> None:
    cases = [
        ("evidence/active_inference_summary.json", "evidence/active_inference_summary.json"),
        ("evidence/baseline_v1_active_inference.json", "evidence/baseline_v1_active_inference.json"),
        ("evidence/active_inference/M46.json", "evidence/active_inference/M46.json"),
        ("evidence/robustness_summary.json", "evidence/robustness_summary.json"),
        ("evidence/state_contingency_summary.json", "evidence/state_contingency_summary.json"),
        ("evidence/normalized_metrics_summary.json", "evidence/normalized_metrics_summary.json"),
        ("evidence/interop_sensitivity.json", "evidence/interop_sensitivity.json"),
        ("evidence/worked_examples/M46.json", "evidence/worked_examples/M46.json"),
        ("evidence/models/M46/extracted.json", "evidence/models/M46/extracted.json"),
        ("manuscript/figures/models/M46.png", "manuscript/figures/models/M46.png"),
        ("manuscript/figures/models_pdf/M46.pdf", "manuscript/figures/models_pdf/M46.pdf"),
        ("manuscript/figures/fig_corpus_map.png", "manuscript/figures/fig_corpus_map.png"),
        ("manuscript/figures/graphical_abstract_cover.png", "graphical_abstract_cover.png"),
        ("manuscript/figures/graphical_abstract_cover.pdf", "graphical_abstract_cover.pdf"),
        ("manuscript/figures/abstracts/M46.png", "manuscript/figures/abstracts/M46.png"),
        ("manuscript/figures/abstracts/M46.pdf", "manuscript/figures/abstracts/M46.pdf"),
    ]
    for idx, (rel, needle) in enumerate(cases):
        root, _ = _make_fixture(tmp_path / f"case{idx}", complete=True)
        (root / rel).unlink()
        with pytest.raises(PaperInputError) as excinfo:
            build_paper(root=root, out_dir=tmp_path / f"out{idx}", skip_pdf=True)
        assert needle in str(excinfo.value), str(excinfo.value)[:400]
    root, _ = _make_fixture(tmp_path / "case-section", complete=True)
    sec_path = next((root / "ideas").glob("M05_*/section.yaml"))
    sec = yaml.safe_load(sec_path.read_text(encoding="utf-8"))
    del sec["active_inference"]
    sec_path.write_text(yaml.safe_dump(sec, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8")
    with pytest.raises(PaperInputError) as excinfo:
        build_paper(root=root, out_dir=tmp_path / "out-section", skip_pdf=True)
    assert "incomplete or missing" in str(excinfo.value) and "M05" in str(excinfo.value)


def test_strict_json_rejects_non_finite_numbers(tmp_path: Path) -> None:
    root, _ = _make_fixture(tmp_path, complete=True)
    path = root / "evidence" / "summary.json"
    text = path.read_text(encoding="utf-8")
    text = text.replace('"mean_neg_efe": 0.505,', '"mean_neg_efe": NaN,', 1)
    path.write_text(text, encoding="utf-8")
    data = collect_data(root, allow_partial=False)
    assert any("invalid JSON" in e or "non-finite" in e for e in data.evidence_errors)
    with pytest.raises(PaperInputError) as excinfo:
        build_paper(root=root, out_dir=tmp_path / "nan-out", skip_pdf=True)
    assert "evidence/summary.json" in str(excinfo.value)

    root2, _ = _make_fixture(tmp_path / "inf", complete=True)
    rpath = root2 / "evidence" / "robustness_summary.json"
    rtext = rpath.read_text(encoding="utf-8")
    rtext = rtext.replace('"action_entropy_normalized": 0.8', '"action_entropy_normalized": Infinity', 1)
    rpath.write_text(rtext, encoding="utf-8")
    data2 = collect_data(root2, allow_partial=False)
    assert any("robustness_summary.json" in e for e in data2.robustness_errors)


def test_manifest_check_detects_stale_inputs_and_outputs(tmp_path: Path) -> None:
    root, _ = _make_fixture(tmp_path, complete=True)
    out = tmp_path / "check-out"
    before = check_paper(root=root, out_dir=out, skip_pdf=True)
    assert not before["ok"]
    assert any("missing or empty output" in e for e in before["errors"])
    build_paper(root=root, out_dir=out, skip_pdf=True)
    after = check_paper(root=root, out_dir=out, skip_pdf=True)
    assert after["ok"], after["errors"]

    # Mutate an input: check must fail as stale.
    sec_path = next((root / "ideas").glob("M03_*/section.yaml"))
    original = sec_path.read_text(encoding="utf-8")
    sec_path.write_text(original + "\n# tamper\n", encoding="utf-8")
    stale = check_paper(root=root, out_dir=out, skip_pdf=True)
    assert not stale["ok"]
    assert any("stale or tampered inputs" in e for e in stale["errors"])
    sec_path.write_text(original, encoding="utf-8")

    # Mutate a deterministic output: check must fail as stale.
    md_path = out / f"{PAPER_SLUG}.md"
    original_md = md_path.read_text(encoding="utf-8")
    md_path.write_text(original_md + "\n<!-- tampered -->\n", encoding="utf-8")
    stale_out = check_paper(root=root, out_dir=out, skip_pdf=True)
    assert not stale_out["ok"]
    assert any("stale or tampered output" in e for e in stale_out["errors"])
    md_path.write_text(original_md, encoding="utf-8")

    # Remove an output or a copied figure.
    build_paper(root=root, out_dir=out, skip_pdf=True)
    (out / "figures" / "models" / "M01.png").unlink()
    missing_fig = check_paper(root=root, out_dir=out, skip_pdf=True)
    assert not missing_fig["ok"]
    assert any("M01.png" in e for e in missing_fig["errors"])
    proc = _run_cli(["--root", str(root), "--out-dir", str(out), "--skip-pdf", "--check"])
    assert proc.returncode != 0


def test_pdf_compilation_when_tools_available(tmp_path: Path) -> None:
    if not shutil.which("pandoc"):
        pytest.skip("pandoc is not installed")
    engine = next(
        (shutil.which(name) for name in ("tectonic", "xelatex", "pdflatex") if shutil.which(name)),
        None,
    )
    if engine is None:
        pytest.skip("no LaTeX PDF engine (tectonic, xelatex, pdflatex) is installed")
    root, _ = _make_fixture(
        tmp_path, complete=False, with_evidence=False, with_interop=False, with_active=False
    )
    out = tmp_path / "pdf-out"
    report = build_paper(root=root, out_dir=out, skip_pdf=False, allow_partial=True)
    pdf = out / f"{PAPER_SLUG}.pdf"
    assert pdf.exists(), report
    assert pdf.stat().st_size > 20_000
    assert pdf.read_bytes().startswith(b"%PDF-")
    if shutil.which("pdfinfo"):
        info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, check=True).stdout
        pages = re.search(r"^Pages:\s+(\d+)", info, flags=re.M)
        assert pages and int(pages.group(1)) >= 3
        assert "Daniel Ari Friedman" in info
    if shutil.which("pdftotext"):
        bbox = subprocess.run(["pdftotext", "-bbox", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
        xs = []
        for line in bbox.splitlines():
            m = re.search(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)"', line)
            if m:
                xs.append((float(m.group(1)), float(m.group(3))))
        assert xs
        assert min(a for a, _ in xs) >= 68.0
        assert max(b for _, b in xs) <= 544.0
        text = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
        assert "Cost-Down Learning Curve" in text
        assert "References" in text
        assert "TODO" not in text


def test_repository_inputs_are_complete() -> None:
    data = collect_data(ROOT, allow_partial=False)
    assert data.incomplete_codes == []
    assert input_problems(data) == []
    assert len(data.sections) == 46
    assert "M01" in data.sections
    assert len(data.active_models) == 46
    assert len(data.worked_models) == 46
    assert len(data.extracted_models) == 46
    assert len(data.simulation_models) == 46
    assert len(data.figures_available) == EXPECTED_FIGURES
    assert len(data.figures_pdf_available) == EXPECTED_FIGURES
    assert len(data.ga_png_available) == EXPECTED_GRAPHICAL_ABSTRACTS
    assert len(data.ga_pdf_available) == EXPECTED_GRAPHICAL_ABSTRACTS
    assert data.graphical_abstract_errors == []
    assert isinstance(data.active_summary, dict)
    assert isinstance(data.baseline_summary, dict)
    assert isinstance(data.robustness, dict)
    assert isinstance(data.state_contingency, dict)
    assert isinstance(data.normalized_metrics, dict)
    assert isinstance(data.interop_sensitivity, dict)
    assert isinstance(data.worked_summary, dict)
