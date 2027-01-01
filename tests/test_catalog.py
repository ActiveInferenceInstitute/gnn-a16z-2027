"""Hermetic tests for the deterministic v3 catalog/README generator."""

from __future__ import annotations

import copy
import json
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

from gnn_a16z_2027 import catalog
from gnn_a16z_2027.catalog import (
    GENERATED_MARKER,
    CatalogError,
    build_repo,
    check_repo,
    format_build_result,
    load_active_inference_evidence,
    load_v3_evidence,
    render_idea_readme,
    render_ideas_index,
    section_incompleteness,
)

REPO_ROOT = Path(__file__).resolve().parents[1]

SECTION_GROUPS = [
    (1, 1, 5, "Intelligence Gets Physical"),
    (1, 6, 13, "The Company That Learns"),
    (1, 14, 21, "Life, Reengineered"),
    (2, 22, 28, "Trust Under Fire"),
    (2, 29, 36, "The New Founder Class"),
    (2, 37, 46, "What We Buy, Watch, and Play"),
]

SUMMARY_FIGURES = (
    "fig_corpus_map.png",
    "fig_active_inference_dashboard.png",
    "fig_interop_chains.png",
)

SENSITIVITY_CONDITIONS = (
    "c_scale_0.5",
    "c_scale_1.5",
    "b_mix_uniform_0.2",
    "a_mix_uniform_0.2",
    "d_mix_uniform_0.3",
    "gamma_8",
    "gamma_32",
)


def _group_for(number: int) -> tuple[int, str]:
    for part, low, high, name in SECTION_GROUPS:
        if low <= number <= high:
            return part, name
    raise ValueError(f"no section group for {number}")


def _model_name(number: int) -> str:
    return f"Synthetic Model {number:02d}"


def _make_meta(number: int) -> dict:
    part, section = _group_for(number)
    return {
        "code": f"M{number:02d}",
        "number": number,
        "slug": f"synthetic-idea-{number:02d}",
        "part": part,
        "part_title": f"Big Ideas 2027: Part {part}",
        "section": section,
        "title": f"Synthetic idea {number:02d}",
        "contributors": [f"Author {number:02d}"],
        "contributor_team": f"Team {part}",
        "source": {
            "url": f"https://example.test/big-ideas-2027-part-{part}",
            "anchor": f"https://example.test/big-ideas-2027-part-{part}#m{number:02d}",
            "published": "2026-12-16",
            "heading": f"Author {number:02d}, Team {part}: Synthetic idea {number:02d}",
            "excerpt": f"Verbatim synthetic source sentence for idea {number:02d}.",
        },
        "idea_kind": "thesis",
        "call_to_builders": number % 2 == 0,
    }


def _make_active_reading(number: int) -> dict:
    return {
        "inference_problem": (
            f"The synthetic decision maker for idea {number:02d} cannot observe its hidden "
            "state directly and must infer it from noisy observations before acting."
        ),
        "epistemic_value": (
            f"Exploratory actions for idea {number:02d} resolve uncertainty about the hidden "
            "state and raise expected state information gain."
        ),
        "pragmatic_value": (
            f"The synthetic preference ordering for idea {number:02d} rewards observations that "
            "signal progress toward the preferred outcome."
        ),
        "policy_reading": (
            f"A well-formed synthetic policy for idea {number:02d} should switch actions as "
            "beliefs change rather than repeat one action regardless of state."
        ),
    }


def _make_section(number: int, **overrides: object) -> dict:
    section: dict = {
        "schema_version": "2.0",
        **_make_meta(number),
        "thesis": f"Thesis for synthetic idea {number:02d} stated in enough words.",
        "request_or_prediction": f"Request or prediction for synthetic idea {number:02d} with enough detail.",
        "mechanism": [
            f"First synthetic causal step for idea {number:02d} with adequate detail.",
            f"Second synthetic causal step for idea {number:02d} with adequate detail.",
            f"Third synthetic causal step for idea {number:02d} with adequate detail.",
        ],
        "bottleneck": f"Synthetic bottleneck for idea {number:02d} described in enough words.",
        "active_inference": _make_active_reading(number),
        "scholarship": {
            "source_grounding": (
                f"Fixture source grounding for synthetic idea {number:02d}: the formal model "
                "isolates a measurable decision situation from the synthetic source while "
                "explicitly leaving aside broader empirical and institutional questions."
            ),
            "modeling_choices": [
                f"Fixture modeling choice one for idea {number:02d} with sufficient detail.",
                f"Fixture modeling choice two for idea {number:02d} with sufficient detail.",
                f"Fixture modeling choice three for idea {number:02d} with sufficient detail.",
                f"Fixture modeling choice four for idea {number:02d} with sufficient detail.",
            ],
            "parameter_rationale": [
                f"Fixture parameter rationale one for idea {number:02d}; illustrative only and not an estimate.",
                f"Fixture parameter rationale two for idea {number:02d}; illustrative only and not an estimate.",
                f"Fixture parameter rationale three for idea {number:02d}; illustrative only and not an estimate.",
            ],
            "empirical_anchors": [
                f"Fixture empirical anchor one for synthetic idea {number:02d} with detail.",
                f"Fixture empirical anchor two for synthetic idea {number:02d} with detail.",
                f"Fixture empirical anchor three for synthetic idea {number:02d} with detail.",
            ],
            "rival_explanations": [
                f"Fixture rival explanation one for synthetic idea {number:02d} with detail.",
                f"Fixture rival explanation two for synthetic idea {number:02d} with detail.",
            ],
            "policy_reading": (
                f"Fixture policy reading for synthetic idea {number:02d}: the formal model suggests "
                "how a decision maker might adapt actions to inferred state, while remaining an "
                "illustrative toy rather than a warrant for real-world policy."
            ),
            "revision_conditions": [
                f"Fixture revision condition one for synthetic idea {number:02d} with detail.",
                f"Fixture revision condition two for synthetic idea {number:02d} with detail.",
            ],
        },
        "gnn_model": {
            "name": _model_name(number),
            "model_class": "factored_categorical_pomdp",
            "decision_maker": f"Synthetic decision maker for idea {number:02d}.",
            "hidden_states": [
                {
                    "index": 0,
                    "gnn_name": "s_factor_a",
                    "name": "Factor A",
                    "size": 2,
                    "levels": ["low", "high"],
                    "meaning": f"Meaning of state factor A for idea {number:02d}.",
                },
                {
                    "index": 1,
                    "gnn_name": "s_factor_b",
                    "name": "Factor B",
                    "size": 2,
                    "levels": ["early", "late"],
                    "meaning": f"Meaning of state factor B for idea {number:02d}.",
                },
            ],
            "observations": [
                {
                    "index": 0,
                    "gnn_name": "o_mode_a",
                    "name": "Mode A",
                    "size": 2,
                    "levels": ["weak", "strong"],
                    "meaning": f"Meaning of observation modality A for idea {number:02d}.",
                },
                {
                    "index": 1,
                    "gnn_name": "o_mode_b",
                    "name": "Mode B",
                    "size": 2,
                    "levels": ["absent", "present"],
                    "meaning": f"Meaning of observation modality B for idea {number:02d}.",
                },
            ],
            "actions": [
                {
                    "index": index,
                    "name": f"Action {index}",
                    "meaning": f"Meaning of action {index} for idea {number:02d}.",
                }
                for index in range(3)
            ],
            "preference": f"Preference ordering over modality outcomes for idea {number:02d}.",
            "dynamics": f"Factor transition dynamics description for idea {number:02d} with enough detail.",
            "prior": f"Factor prior description for idea {number:02d}.",
            "habit": f"Action habit prior description for idea {number:02d} with enough detail.",
            "key_tradeoff": f"Key tradeoff description for idea {number:02d}.",
            "horizon": 12,
            "custom_elements": [
                {
                    "name": f"Fixture element {index} for idea {number:02d}",
                    "kind": kind,
                    "description": f"Fixture custom element {index} for synthetic idea {number:02d}.",
                    "gnn_mapping": "Maps to s_factor_a and o_mode_a likelihood entries.",
                }
                for index, kind in enumerate(("state_mechanism", "observation_signal", "action_lever", "threshold"))
            ],
        },
        "interoperability": {
            "consumes": [
                {
                    "port": "upstream_signal",
                    "semantic_type": "state",
                    "description": f"Upstream signal consumed by idea {number:02d}.",
                }
            ],
            "exposes": [
                {
                    "port": "downstream_signal",
                    "semantic_type": "option",
                    "description": f"Downstream signal exposed by idea {number:02d}.",
                }
            ],
        },
        "evaluation": {
            "success_signal": f"Success signal for synthetic idea {number:02d} if tested.",
            "failure_signal": f"Failure signal for synthetic idea {number:02d} if tested.",
            "observable_metrics": [f"Metric A for idea {number:02d}", f"Metric B for idea {number:02d}"],
        },
        "assumptions_and_limits": [
            f"Coarse 3x3x3 synthetic illustration for idea {number:02d}, not an empirical forecast.",
            f"Second synthetic limit for idea {number:02d} with enough detail.",
        ],
    }
    section.update(overrides)
    return section


def _make_corpus_idea(number: int) -> dict:
    meta = _make_meta(number)
    return {
        "code": meta["code"],
        "number": number,
        "slug": meta["slug"],
        "batch": "A",
        "planned_model_name": _model_name(number),
        "part": meta["part"],
        "part_title": meta["part_title"],
        "published": "2026-12-16",
        "retrieved": "2026-12-24",
        "section": meta["section"],
        "title": meta["title"],
        "contributors": meta["contributors"],
        "contributor_team": meta["contributor_team"],
        "paragraphs": [meta["source"]["excerpt"]],
        "source_url": meta["source"]["url"],
        "source_anchor": meta["source"]["anchor"],
        "source_heading": meta["source"]["heading"],
        "call_to_builders": meta["call_to_builders"],
        "word_count": 7,
    }


def _write_corpus(root: Path, ideas: list[dict] | None = None) -> list[dict]:
    ideas = ideas if ideas is not None else [_make_corpus_idea(number) for number in range(1, 47)]
    path = root / "corpus" / "ideas.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {"manifest": {"schema_version": "1.0", "total_ideas": 46}, "ideas": ideas}
    path.write_text(yaml.safe_dump(payload, sort_keys=False, allow_unicode=True), encoding="utf-8")
    return ideas


def _opt(number: int, ideas: list[dict] | None = None) -> dict:
    if ideas is None:
        return _make_corpus_idea(number)
    return next(idea for idea in ideas if int(idea["number"]) == number)


def _write_section(root: Path, idea: dict, section: dict) -> Path:
    directory = root / "ideas" / f"{idea['code']}_{idea['slug']}"
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / "section.yaml"
    path.write_text(yaml.safe_dump(section, sort_keys=False, allow_unicode=True), encoding="utf-8")
    return path


def _normalized_entropy(counts: list[int]) -> float:
    total = sum(counts)
    if total <= 0:
        return 0.0
    parts = [count / total for count in counts if count > 0]
    if len(parts) <= 1:
        return 0.0
    entropy = -sum(item * math.log(item) for item in parts)
    return entropy / math.log(3.0)


def _trace_for(number: int) -> tuple[list[int], list[int]]:
    actions = [(number // (3**index)) % 3 for index in range(4)]
    actions += [((number + index) % 3) for index in range(8)]
    observations = [((value + 1 + number) % 3) for value in actions]
    return actions, observations


def _make_metrics(number: int, distinct: int, passed: bool, *, include_traces: bool = False) -> dict:
    counts = {1: [12, 0, 0], 2: [6, 6, 0], 3: [4, 4, 4]}[distinct]
    if not passed and distinct == 2:
        counts = [10, 2, 0]
    checks = {
        "distinct_actions": distinct >= 2,
        "max_action_share": max(counts) / 12 <= 0.8,
        "preference_gain": True,
        "efe_recomputed": True,
    }
    if not passed:
        checks["max_action_share"] = False
    thresholds_passed = all(checks.values())
    if passed:
        thresholds_passed = True
    metrics = {
        "timesteps": 12,
        "action_counts": counts,
        "distinct_actions": distinct,
        "max_action_share": max(counts) / 12,
        "action_entropy_normalized": _normalized_entropy(counts),
        "preference_gain": 0.25 + number / 1000,
        "mean_chosen_expected_utility": number / 100,
        "mean_chosen_info_gain": 0.2 + number / 1000,
        "mean_chosen_neg_efe": 0.45 + number / 1000,
        "policy_entropy_normalized_mean": 0.3,
        "belief_entropy_initial": 0.2,
        "belief_entropy_final": 0.1,
        "belief_entropy_reduction": 0.1,
        "efe_recomputation_max_abs_error": 1.25e-07,
        "checks": checks,
        "thresholds_passed": thresholds_passed,
        "gamma": 16.0,
    }
    if include_traces:
        actions, observations = _trace_for(number)
        metrics["actions"] = actions
        metrics["observations"] = observations
        metrics["observation_counts"] = [observations.count(index) for index in range(3)]
    return metrics


def _make_active_model(number: int, distinct: int, passed: bool) -> dict:
    meta = _make_meta(number)
    metrics = _make_metrics(number, distinct, passed, include_traces=True)
    return {
        "schema_version": "1.1",
        "code": meta["code"],
        "metadata": {
            "code": meta["code"],
            "number": number,
            "model_name": _model_name(number),
            "title": meta["title"],
            "section": meta["section"],
            "part": meta["part"],
            "contributors": meta["contributors"],
            "idea_kind": meta["idea_kind"],
        },
        "metrics": metrics,
        "thresholds_passed": metrics["thresholds_passed"],
        "source": {
            "extracted": f"models/{meta['code']}/extracted.json",
            "simulation": f"models/{meta['code']}/simulation.json",
        },
    }


def _make_baseline_model(number: int) -> dict:
    meta = _make_meta(number)
    passed = number % 7 == 0
    if passed:
        distinct = 2
    else:
        distinct = 1 if number % 2 else 2
    metrics = _make_metrics(number, distinct, passed)
    return {
        "schema_version": "1.1",
        "code": meta["code"],
        "metadata": {
            "code": meta["code"],
            "number": number,
            "model_name": _model_name(number),
            "title": meta["title"],
            "section": meta["section"],
            "part": meta["part"],
            "contributors": meta["contributors"],
            "idea_kind": meta["idea_kind"],
        },
        "metrics": metrics,
        "thresholds_passed": metrics["thresholds_passed"],
        "source": {
            "extracted": f"models/{meta['code']}/extracted.json",
            "simulation": f"models/{meta['code']}/simulation.json",
        },
    }


def _compact(active: dict) -> dict:
    metrics = active["metrics"]
    entry = {
        key: value
        for key, value in active["metadata"].items()
        if key not in {"code", "number"}
    }
    entry.update(
        {
            key: value
            for key, value in metrics.items()
            if key not in {"actions", "observations"}
        }
    )
    entry["code"] = active["code"]
    entry["number"] = active["metadata"]["number"]
    entry["thresholds_passed"] = active["thresholds_passed"]
    return entry


def _build_summary(label: str, compacts: dict[str, dict]) -> dict:
    values = list(compacts.values())
    count = len(values)

    def mean(key: str) -> float:
        return sum(float(value[key]) for value in values) / count

    checks = ("distinct_actions", "max_action_share", "preference_gain", "efe_recomputed")
    counts = {
        "models": count,
        "complete": count,
        "thresholds_passed": sum(1 for value in values if value["thresholds_passed"]),
        "distinct_actions_1": sum(1 for value in values if value["distinct_actions"] == 1),
        "distinct_actions_2": sum(1 for value in values if value["distinct_actions"] == 2),
        "distinct_actions_3": sum(1 for value in values if value["distinct_actions"] == 3),
        "mean_distinct_actions": mean("distinct_actions"),
        "mean_action_entropy_normalized": mean("action_entropy_normalized"),
        "mean_max_action_share": mean("max_action_share"),
        "mean_preference_gain": mean("preference_gain"),
        "mean_chosen_expected_utility": mean("mean_chosen_expected_utility"),
        "mean_chosen_info_gain": mean("mean_chosen_info_gain"),
        "mean_belief_entropy_reduction": mean("belief_entropy_reduction"),
        "max_efe_recomputation_error": max(
            float(value["efe_recomputation_max_abs_error"]) for value in values
        ),
        "checks_failed": {
            key: sum(1 for value in values if not value["checks"][key]) for key in checks
        },
    }
    return {
        "schema_version": "1.0",
        "label": label,
        "thresholds": {
            "min_distinct_actions": 2,
            "max_single_action_share": 0.8,
            "min_preference_gain_exclusive": 0.0,
            "max_efe_recomputation_error": 0.01,
        },
        "counts": counts,
        "models": compacts,
    }


def _stochastic_matrix(number: int, salt: int) -> list[list[float]]:
    raw = [
        [
            0.5 + ((number * 17 + salt * 31 + row * 7 + col * 11) % 23) / 100.0
            for col in range(3)
        ]
        for row in range(3)
    ]
    for col in range(3):
        total = sum(raw[row][col] for row in range(3))
        for row in range(3):
            raw[row][col] = raw[row][col] / total
    return raw


def _make_matrices(number: int) -> dict:
    d_raw = [2.0 + number % 3, 1.0 + number % 2, 1.0]
    d_total = sum(d_raw)
    return {
        "A": _stochastic_matrix(number, 1),
        "B": [_stochastic_matrix(number, 10 + action) for action in range(3)],
        "C": [-1.0 - (number % 5) * 0.1, 0.1, 1.0 + (number % 4) * 0.1],
        "D": [value / d_total for value in d_raw],
        "E": [0.4, 0.35, 0.25],
    }


def _make_worked_example(number: int, matrices: dict) -> dict:
    meta = _make_meta(number)
    actions = [
        {
            "index": 0,
            "action_label": "Action 0",
            "predicted_next_state": [0.4, 0.35, 0.25],
            "predicted_observation": [0.5, 0.3, 0.2],
            "expected_utility": -0.1234,
            "info_gain": 0.2345,
            "neg_efe": 0.1111,
            "policy_probability": 0.15,
            "pymdp_neg_efe": 0.1111001,
            "pymdp_policy_probability": 0.1500002,
        },
        {
            "index": 1,
            "action_label": "Action 1",
            "predicted_next_state": [0.3, 0.4, 0.3],
            "predicted_observation": [0.4, 0.35, 0.25],
            "expected_utility": 0.2345,
            "info_gain": 0.3456,
            "neg_efe": 0.5801,
            "policy_probability": 0.8,
            "pymdp_neg_efe": 0.5801003,
            "pymdp_policy_probability": 0.8000004,
        },
        {
            "index": 2,
            "action_label": "Action 2",
            "predicted_next_state": [0.35, 0.3, 0.35],
            "predicted_observation": [0.45, 0.3, 0.25],
            "expected_utility": -0.05,
            "info_gain": 0.25,
            "neg_efe": 0.2,
            "policy_probability": 0.05,
            "pymdp_neg_efe": 0.2000005,
            "pymdp_policy_probability": 0.0500006,
        },
    ]
    return {
        "schema_version": "1.1",
        "code": meta["code"],
        "number": number,
        "model_name": _model_name(number),
        "section": meta["section"],
        "title": meta["title"],
        "gamma": 16.0,
        "labels": {
            "states": [f"Hidden state {index}" for index in range(3)],
            "observations": [f"Observation {index}" for index in range(3)],
            "actions": [f"Action {index}" for index in range(3)],
        },
        "t0": {
            "observation_index": number % 3,
            "observation_label": f"Observation {number % 3}",
            "prior_D": matrices["D"],
            "posterior_q0": [0.5, 0.3, 0.2],
            "prior_predictive_expected_preference": -0.1,
            "observed_preference_C_o0": 0.25,
            "actions": actions,
            "selected_action_index": 1,
            "selected_action_label": "Action 1",
            "selected_action_is_highest_probability": True,
            "highest_policy_probability_action_index": 1,
            "highest_policy_probability_action_label": "Action 1",
            "max_abs_efe_error": 1.23e-07,
            "max_abs_policy_probability_error": 2.34e-07,
            "interpretation": "Synthetic worked-example interpretation.",
        },
        "t1": {
            "action_index": 1,
            "action_label": "Action 1",
            "observation_index": 2,
            "observation_label": "Observation 2",
            "predicted_next_state": [0.4, 0.35, 0.25],
            "predicted_observation": [0.45, 0.35, 0.2],
            "unnormalized_posterior": [0.4, 0.35, 0.25],
            "posterior_q1": [0.4, 0.35, 0.25],
            "pymdp_q1": [0.4000001, 0.35, 0.25],
            "max_abs_belief_error": 1.0e-7,
            "interpretation": "Synthetic t=1 worked-example interpretation.",
        },
        "check": {
            "all_finite": True,
            "pymdp_efe_within_tolerance": True,
            "pymdp_policy_within_tolerance": True,
            "pymdp_t1_belief_within_tolerance": True,
            "tolerance": 1e-5,
        },
        "sources": {
            "extracted": f"models/{meta['code']}/extracted.json",
            "simulation": f"models/{meta['code']}/simulation.json",
        },
    }


def _write_model_evidence(root: Path, idea: dict, active: dict) -> None:
    number = int(idea["number"])
    code = str(idea["code"])
    model_dir = root / "evidence" / "models" / code
    model_dir.mkdir(parents=True, exist_ok=True)
    matrices = _make_matrices(number)
    extracted = {
        "status": "success",
        "meta": {"version": "2026.12.16", "command": "extract"},
        "data": {"matrices": matrices, "model_name": _model_name(number)},
    }
    actions_trace, observations_trace = _trace_for(number)
    simulation = {
        "schema_version": "1.0",
        "success": True,
        "pymdp_version": "1.0.5",
        "model_name": _model_name(number),
        "observations": observations_trace,
        "actions": actions_trace,
        "beliefs": [[0.5, 0.3, 0.2] for _ in range(12)],
        "model_parameters": {"gamma": 16.0, "num_timesteps": 12},
        "validation": {"all_valid": True, "all_beliefs_valid": True},
    }
    summary = {
        "code": code,
        "model_name": _model_name(number),
        "gnn_valid": True,
        "variables": 12,
        "connections": 11,
        "rendered": True,
        "executed": True,
        "simulation_success": True,
        "num_timesteps": 12,
        "all_beliefs_valid": True,
    }
    (model_dir / "extracted.json").write_text(json.dumps(extracted, indent=2) + "\n", encoding="utf-8")
    (model_dir / "simulation.json").write_text(json.dumps(simulation, indent=2) + "\n", encoding="utf-8")
    (model_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    worked_dir = root / "evidence" / "worked_examples"
    worked_dir.mkdir(parents=True, exist_ok=True)
    worked = _make_worked_example(number, matrices)
    (worked_dir / f"{code}.json").write_text(json.dumps(worked, indent=2) + "\n", encoding="utf-8")


def _write_v3_evidence(root: Path, ideas: list[dict], compacts: dict[str, dict]) -> None:
    evidence_dir = root / "evidence"
    evidence_dir.mkdir(parents=True, exist_ok=True)
    codes = [str(idea["code"]) for idea in ideas]
    model_entries: dict[str, dict] = {}
    for idea in ideas:
        number = int(idea["number"])
        code = str(idea["code"])
        active = _make_active_model(number, 3 if number % 2 else 2, True)
        _write_model_evidence(root, idea, active)
        compact = _compact(active)
        metrics_by_seed = {}
        for seed in range(5):
            block = copy.deepcopy(compact)
            block["code"] = code
            metrics_by_seed[str(seed)] = block
        mean_values = {
            key: float(compact[key])
            for key in (
                "distinct_actions",
                "action_entropy_normalized",
                "max_action_share",
                "preference_gain",
            )
        }
        model_entries[code] = {
            "pass_count": 5,
            "pass_rate": 1.0,
            "passes_all_seeds": True,
            "metrics_by_seed": metrics_by_seed,
            "mean": mean_values,
            "min": dict(mean_values),
            "max": dict(mean_values),
            "distinct_action_histogram": {
                "1": 0,
                "2": 1 if compact["distinct_actions"] == 2 else 0,
                "3": 1 if compact["distinct_actions"] == 3 else 0,
            },
            "distinct_actions_by_seed": {str(seed): compact["distinct_actions"] for seed in range(5)},
            "gate_failures_by_seed": {
                str(seed): {
                    "distinct_actions": False,
                    "max_action_share": False,
                    "preference_gain": False,
                    "efe_recomputed": False,
                }
                for seed in range(5)
            },
            "failing_gates_any_seed": [],
            "worst_seed": "0",
        }

    overall_compacts = [compacts[code] for code in codes]
    total_models = len(codes)
    model_seeds = total_models * 5
    hist = {"1": 0, "2": 0, "3": 0}
    for code in codes:
        hist[str(compacts[code]["distinct_actions"])] += 5

    def mean_compact(key: str) -> float:
        return sum(float(value[key]) for value in overall_compacts) / total_models

    per_seed = {}
    for seed in range(5):
        per_seed[str(seed)] = {
            "models": total_models,
            "thresholds_passed": total_models,
            "pass_rate": 1.0,
            "distinct_actions_histogram": hist,
            "checks_failed": {
                "distinct_actions": 0,
                "max_action_share": 0,
                "preference_gain": 0,
                "efe_recomputed": 0,
            },
            "failing_codes": [],
            "mean": {
                "distinct_actions": mean_compact("distinct_actions"),
                "action_entropy_normalized": mean_compact("action_entropy_normalized"),
                "max_action_share": mean_compact("max_action_share"),
                "preference_gain": mean_compact("preference_gain"),
            },
        }

    baseline_pass = sum(1 for code in codes if compacts[code]["thresholds_passed"])
    robustness = {
        "schema_version": "1.0",
        "multiseed": {
            "seeds": [0, 1, 2, 3, 4],
            "seed_override": "models",
            "horizon": "model",
            "gamma": "model",
            "per_seed": per_seed,
            "overall": {
                "models": total_models,
                "model_seeds": model_seeds,
                "thresholds_passed": model_seeds,
                "pass_rate": 1.0,
                "models_passing_all_seeds": total_models,
                "models_passing_all_seeds_codes": codes,
                "models_passing_any_seed": total_models,
                "models_failing_any_gate": 0,
                "models_failing_any_gate_codes": [],
                "distinct_actions_histogram": hist,
                "checks_failed": {
                    "distinct_actions": 0,
                    "max_action_share": 0,
                    "preference_gain": 0,
                    "efe_recomputed": 0,
                },
                "gate_failure_counts": {
                    "distinct_actions": 0,
                    "max_action_share": 0,
                    "preference_gain": 0,
                    "efe_recomputed": 0,
                },
                "models_failing_gate_any_seed": {
                    "distinct_actions": [],
                    "max_action_share": [],
                    "preference_gain": [],
                    "efe_recomputed": [],
                },
                "pass_rate_by_seed": {str(seed): 1.0 for seed in range(5)},
                "mean": {key: mean_compact(key) for key in (
                    "distinct_actions",
                    "action_entropy_normalized",
                    "max_action_share",
                    "preference_gain",
                )},
            },
            "models": model_entries,
            "groups": {},
        },
        "sensitivity": {
            "design": {
                "baseline_condition": "baseline",
                "conditions": list(SENSITIVITY_CONDITIONS),
                "seed": 0,
            },
            "baseline_condition": "baseline",
            "conditions": {},
            "summary_comparison": {},
            "fragile_models": [],
        },
        "paired_analysis": {
            "n": total_models,
            "gate_transitions": {
                "fail_to_pass": total_models - baseline_pass,
                "pass_to_fail": 0,
                "both_pass": baseline_pass,
                "both_fail": 0,
            },
            "mcnemar_or_binomial_p": 1e-12,
        },
        "validation": {
            "seed0_matches_official": True,
            "max_seed0_abs_difference": 0.0,
            "seed0_tolerance": 1e-5,
            "seed0_mismatch_count": 0,
            "seed0_models_compared": total_models,
            "matrix_validation_errors": 0,
            "simulation_errors": 0,
            "total_simulations": total_models * 12,
        },
    }

    for condition in ("baseline", *SENSITIVITY_CONDITIONS):
        condition_models: dict[str, dict] = {}
        for idea in ideas:
            code = str(idea["code"])
            entry = copy.deepcopy(compacts[code])
            entry["checks_lost"] = []
            entry["gates_passed"] = 4
            entry["thresholds_passed"] = True
            entry["delta_vs_baseline"] = {
                "distinct_actions": 0.0,
                "action_entropy_normalized": 0.0,
                "max_action_share": 0.0,
                "preference_gain": 0.0,
            }
            condition_models[code] = entry
        summary = {
            "models": total_models,
            "attempted_models": total_models,
            "thresholds_passed": total_models,
            "pass_rate": 1.0,
            "distinct_actions_histogram": hist,
            "checks_failed": {
                "distinct_actions": 0,
                "max_action_share": 0,
                "preference_gain": 0,
                "efe_recomputed": 0,
            },
            "failing_codes": [],
            "gates_passed": total_models * 4,
            "gates_available": total_models * 4,
            "models_preserving_all_gates": total_models,
            "mean": {
                "action_entropy_normalized": mean_compact("action_entropy_normalized"),
                "preference_gain": mean_compact("preference_gain"),
            },
        }
        robustness["sensitivity"]["conditions"][condition] = {
            "summary": summary,
            "models": condition_models,
        }
        robustness["sensitivity"]["summary_comparison"][condition] = {
            "models": total_models,
            "gates_passed": total_models * 4,
            "models_preserving_all_gates": total_models,
            "delta_mean_preference_gain": 0.0,
        }
    (evidence_dir / "robustness_summary.json").write_text(
        json.dumps(robustness, indent=2) + "\n", encoding="utf-8"
    )

    state_models: dict[str, dict] = {}
    for idea in ideas:
        number = int(idea["number"])
        code = str(idea["code"])
        active = _make_active_model(number, 3 if number % 2 else 2, True)
        counts = active["metrics"]["action_counts"]
        if number % 2:
            optimal = [100, 70, 61]
            best_ig = [80, 70, 81]
            observed = [0, 1, 2]
            unused: list[int] = []
            grid_optimal = [0, 1, 2]
            grid_never: list[int] = []
        else:
            optimal = [110, 121, 0]
            best_ig = [80, 90, 61]
            observed = [0, 1]
            unused = [2]
            grid_optimal = [0, 1]
            grid_never = [2]
        state_models[code] = {
            "code": code,
            "section": idea["section"],
            "part": idea["part"],
            "gamma": 16.0,
            "timesteps": 12,
            "grid_points": 231,
            "optimal_action_counts": optimal,
            "optimal_action_fractions": [value / 231.0 for value in optimal],
            "n_optimal_actions": len(grid_optimal),
            "simplex_action_entropy_normalized": _normalized_entropy(optimal),
            "best_ig_action_counts": best_ig,
            "best_ig_action_fractions": [value / 231.0 for value in best_ig],
            "n_best_ig_actions": sum(1 for value in best_ig if value > 0),
            "tie_points": 0,
            "best_ig_tie_points": 0,
            "all_actions_ever_optimal": len(grid_optimal) == 3,
            "tie_tolerance": 1e-9,
            "observed_action_counts": counts,
            "observed_distinct_actions": len(observed),
            "observed_actions": observed,
            "unused_actions": unused,
            "grid_optimal_actions": grid_optimal,
            "grid_never_optimal_actions": grid_never,
            "never_optimal_on_grid_but_observed": [],
            "never_observed_but_optimal_on_grid": [],
            "observed_and_grid_optimal_actions": observed,
            "observed_grid_optimal_count": len(observed),
            "grid_optimal_observed_fraction": 1.0,
            "observed_actions_grid_optimal_fraction": 1.0,
        }
    opt_hist = {"1": 0, "2": 0, "3": 0}
    ig_hist = {"1": 0, "2": 0, "3": 0}
    obs_hist = {"1": 0, "2": 0, "3": 0}
    unused_codes = [code for code, entry in state_models.items() if entry["unused_actions"]]
    all_three_codes = [code for code, entry in state_models.items() if entry["all_actions_ever_optimal"]]
    for entry in state_models.values():
        opt_hist[str(entry["n_optimal_actions"])] += 1
        ig_hist[str(entry["n_best_ig_actions"])] += 1
        obs_hist[str(entry["observed_distinct_actions"])] += 1
    state_contingency = {
        "schema_version": "1.0",
        "source": {},
        "thresholds_or_definitions": {
            "simplex_step": 0.05,
            "grid_points": 231,
            "gamma_default": 16.0,
            "diagnostic_not_gate": "Grid-optimal action counts are a diagnostic.",
        },
        "models": state_models,
        "aggregates": {
            "models": total_models,
            "grid_points": 231,
            "optimal_action_count_histogram": opt_hist,
            "best_ig_action_count_histogram": ig_hist,
            "mean_n_optimal_actions": sum(entry["n_optimal_actions"] for entry in state_models.values()) / total_models,
            "mean_simplex_action_entropy_normalized": sum(
                entry["simplex_action_entropy_normalized"] for entry in state_models.values()
            ) / total_models,
            "mean_n_best_ig_actions": sum(entry["n_best_ig_actions"] for entry in state_models.values()) / total_models,
            "mean_tie_points": 0.0,
            "total_tie_points": 0,
            "models_with_tie_points": [],
            "models_with_effectively_single_optimal_action": [],
            "models_with_all_actions_ever_optimal": all_three_codes,
            "models_unexercised_grid_optimal_actions": [],
            "models_with_never_observed_grid_optimal_actions": [],
            "unexercised_grid_optimal_actions_by_model": {},
            "models_with_never_optimal_on_grid_but_observed": [],
            "never_optimal_on_grid_but_observed_by_model": {},
            "models_with_zero_grid_optimal_but_observed": [],
            "observed_distinct_actions_histogram": obs_hist,
            "observed_unused_actions_histogram": {
                "0": total_models - len(unused_codes),
                "1": len(unused_codes),
                "2": 0,
                "3": 0,
            },
            "mean_observed_distinct_actions": sum(
                entry["observed_distinct_actions"] for entry in state_models.values()
            ) / total_models,
            "mean_observed_unused_actions": len(unused_codes) / total_models,
            "models_with_unused_actions": unused_codes,
            "models_with_all_observed_actions_grid_optimal": codes,
            "mean_grid_optimal_observed_fraction": 1.0,
            "mean_observed_actions_grid_optimal_fraction": 1.0,
        },
        "groups": {},
    }
    (evidence_dir / "state_contingency_summary.json").write_text(
        json.dumps(state_contingency, indent=2) + "\n", encoding="utf-8"
    )

    normalized_models: dict[str, dict] = {}
    for idea in ideas:
        number = int(idea["number"])
        code = str(idea["code"])
        c_range_v1 = 4.0 + (number % 5) * 0.1
        c_range_v2 = 3.9 + (number % 4) * 0.1
        pg_raw_v1 = 1.0 + number / 100.0
        pg_raw_v2 = 0.8 + number / 200.0
        eu_raw_v1 = 0.5 + number / 100.0
        eu_raw_v2 = 0.4 + number / 200.0
        normalized_models[code] = {
            "v1": {
                "c_min": -c_range_v1 / 2,
                "c_max": c_range_v1 / 2,
                "c_range": c_range_v1,
                "c_mean": 0.0,
                "preference_gain_raw": pg_raw_v1,
                "preference_gain_normalized": pg_raw_v1 / c_range_v1,
                "chosen_eu_raw": eu_raw_v1,
                "chosen_eu_quantile": 0.75,
            },
            "v2": {
                "c_min": -c_range_v2 / 2,
                "c_max": c_range_v2 / 2,
                "c_range": c_range_v2,
                "c_mean": 0.05,
                "preference_gain_raw": pg_raw_v2,
                "preference_gain_normalized": pg_raw_v2 / c_range_v2,
                "chosen_eu_raw": eu_raw_v2,
                "chosen_eu_quantile": 0.6,
            },
        }

    def paired_block(key: str, getter) -> dict:
        baseline_values = [getter(normalized_models[code]["v1"]) for code in codes]
        refined_values = [getter(normalized_models[code]["v2"]) for code in codes]
        diffs = [
            refined - baseline
            for baseline, refined in zip(baseline_values, refined_values, strict=True)
        ]
        mean_diff = sum(diffs) / total_models
        return {
            "n": total_models,
            "baseline_mean": sum(baseline_values) / total_models,
            "refined_mean": sum(refined_values) / total_models,
            "mean_diff": mean_diff,
            "bootstrap_ci_95": [mean_diff - 0.01, mean_diff + 0.01],
            "n_up": sum(1 for diff in diffs if diff > 1e-15),
            "n_down": sum(1 for diff in diffs if diff < -1e-15),
            "n_tie": sum(1 for diff in diffs if abs(diff) <= 1e-15),
            "hedges_g": -0.5,
        }

    paired = {
        "preference_gain_normalized": paired_block(
            "preference_gain_normalized", lambda item: item["preference_gain_normalized"]
        ),
        "chosen_eu_quantile": paired_block(
            "chosen_eu_quantile", lambda item: item["chosen_eu_quantile"]
        ),
        "preference_gain_raw": paired_block(
            "preference_gain_raw", lambda item: item["preference_gain_raw"]
        ),
        "chosen_eu_raw": paired_block("chosen_eu_raw", lambda item: item["chosen_eu_raw"]),
        "c_range": paired_block("c_range", lambda item: item["c_range"]),
    }
    raw_drop = paired["preference_gain_raw"]["mean_diff"]
    normalized = {
        "schema_version": "1.0",
        "models": normalized_models,
        "paired": paired,
        "decomposition": {
            "raw_preference_gain_mean_v1": paired["preference_gain_raw"]["baseline_mean"],
            "raw_preference_gain_mean_v2": paired["preference_gain_raw"]["refined_mean"],
            "raw_preference_gain_drop": raw_drop,
            "within_model_normalized_contribution_at_v1_scale": raw_drop * 0.8,
            "within_model_normalized_share": 0.8,
            "c_scale_contribution_at_v2_normalized_pg": raw_drop * 0.2,
            "c_scale_share": 0.2,
            "shapley_c_scale_share": 0.25,
            "correlation_delta_pg_raw_vs_delta_c_range": 0.5,
        },
        "notes": ["Synthetic fixture."],
    }
    (evidence_dir / "normalized_metrics_summary.json").write_text(
        json.dumps(normalized, indent=2) + "\n", encoding="utf-8"
    )

    worked_summary = {
        "schema_version": "1.1",
        "models": total_models,
        "all_checks_passed": True,
        "max_abs_efe_error": 1.23e-07,
        "max_abs_policy_probability_error": 2.34e-07,
        "max_abs_t1_belief_error": 1.0e-07,
        "tolerance": 1e-5,
        "per_model": {},
    }
    (evidence_dir / "worked_examples_summary.json").write_text(
        json.dumps(worked_summary, indent=2) + "\n", encoding="utf-8"
    )

    chain_means = [0.08, 0.10, 0.12, 0.09, 0.11, 0.13, 0.07, 0.10, 0.12, 0.09, 0.11]
    chains = [
        {
            "id": f"chain-{index + 1}",
            "title": f"Chain {index + 1}",
            "kind": "section_loop" if index < 6 else "spanning_loop",
            "sequence": codes[:2],
            "edges": [],
            "mean_response_rate": chain_means[index],
        }
        for index in range(11)
    ]
    interop = {
        "schema_version": "1.0",
        "summary": {
            "n_chains": 11,
            "section_loops": 6,
            "spanning_loops": 5,
            "mean_response_rate": 0.1,
            "min_edge_response_rate": 0.02,
            "max_edge_response_rate": 0.3,
        },
        "coverage": {
            "models_expected": total_models,
            "models_covered": codes,
            "uncovered": [],
            "chains_covering_all": True,
        },
        "chains": chains,
    }
    (evidence_dir / "interop_results.json").write_text(
        json.dumps(interop, indent=2) + "\n", encoding="utf-8"
    )

    condition_specs = {
        "default": ("2026-12-24", 24, list(range(8)), 0.10),
        "shifted_seeds": ("2026-12-24", 24, list(range(8, 16)), 0.11),
        "short_horizon": ("2026-12-24", 12, list(range(8)), 0.099),
        "long_horizon": ("2026-12-24", 48, list(range(8)), 0.101),
        "third_seed_block": ("2026-12-24", 24, list(range(16, 24)), 0.105),
    }
    conditions = {}
    deltas = {}
    for name, (_, steps, seeds, mean_rate) in condition_specs.items():
        conditions[name] = {
            "steps": steps,
            "seeds": seeds,
            "summary": {
                "n_chains": 11,
                "edges": 63,
                "coverage_models": total_models,
                "models_expected": total_models,
                "uncovered": [],
                "mean_response_rate": mean_rate,
                "min_edge_response_rate": 0.02,
                "max_edge_response_rate": 0.30,
                "degenerate_edges": 0,
                "strict_between_0_and_1_edges": 63,
            },
        }
        deltas[name] = {
            "mean_response_rate_delta": mean_rate - 0.10,
            "rank_correlation_vs_default": 1.0 if name == "default" else (0.95 if "horizon" in name else 0.86),
        }
    interop_sensitivity = {
        "schema_version": "1.0",
        "validation": {
            "committed_default_matches": True,
            "conditions_run": list(condition_specs),
            "coverage_all_conditions": True,
            "chains_all_conditions": True,
            "edges_all_conditions": True,
        },
        "conditions": conditions,
        "comparison": {
            "condition_deltas": deltas,
            "seed_blocks": {
                "blocks": ["default", "shifted_seeds", "third_seed_block"],
                "mean_edge_range": 0.04,
                "max_edge_range": 0.09,
                "max_edge_range_key": "chain-1:M01->M02",
                "max_edge_sd": 0.04,
                "max_edge_sd_key": "chain-1:M01->M02",
                "max_chain_mean_range": 0.03,
                "max_chain_mean_range_chain": "chain-1",
                "overall_range": [0.02, 0.3],
            },
            "horizon_effect": {
                "conditions": ["short_horizon", "default", "long_horizon"],
                "mean_response_rate_by_condition": {
                    "short_horizon": 0.099,
                    "default": 0.10,
                    "long_horizon": 0.101,
                },
                "rank_correlation_vs_default": {"short_horizon": 0.99, "long_horizon": 0.95},
                "mean_edge_range": 0.02,
                "max_edge_range": 0.05,
                "max_edge_range_key": "chain-2:M02->M03",
                "max_chain_mean_range": 0.02,
                "max_chain_mean_range_chain": "chain-2",
                "overall_range": [0.02, 0.31],
            },
        },
    }
    (evidence_dir / "interop_sensitivity.json").write_text(
        json.dumps(interop_sensitivity, indent=2) + "\n", encoding="utf-8"
    )
    (evidence_dir / "summary.json").write_text(
        json.dumps(
            {
                "schema_version": "1.0",
                "gnn_version": "2026.12.16",
                "pymdp_version": "1.0.5",
                "counts": {"models": total_models},
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )


def _write_evidence(root: Path, ideas: list[dict]) -> tuple[dict, dict]:
    evidence_dir = root / "evidence"
    per_model_dir = evidence_dir / "active_inference"
    per_model_dir.mkdir(parents=True, exist_ok=True)
    refined: dict[str, dict] = {}
    baseline: dict[str, dict] = {}
    for idea in ideas:
        number = int(idea["number"])
        code = str(idea["code"])
        active = _make_active_model(number, 3 if number % 2 else 2, True)
        (per_model_dir / f"{code}.json").write_text(
            json.dumps(active, indent=2) + "\n", encoding="utf-8"
        )
        refined[code] = _compact(active)
        baseline_active = _make_baseline_model(number)
        baseline[code] = _compact(baseline_active)
    refined_summary = _build_summary("v2_refined", refined)
    baseline_summary = _build_summary("v1_baseline", baseline)
    (evidence_dir / "active_inference_summary.json").write_text(
        json.dumps(refined_summary, indent=2) + "\n", encoding="utf-8"
    )
    (evidence_dir / "baseline_v1_active_inference.json").write_text(
        json.dumps(baseline_summary, indent=2) + "\n", encoding="utf-8"
    )
    _write_v3_evidence(root, ideas, refined)
    return refined_summary, baseline_summary


_DEFAULT_FIGURES = range(1, 47)


def _write_figures(root: Path, numbers: range | list[int] = _DEFAULT_FIGURES) -> None:
    model_dir = root / "manuscript" / "figures" / "models"
    model_pdf_dir = root / "manuscript" / "figures" / "models_pdf"
    model_dir.mkdir(parents=True, exist_ok=True)
    model_pdf_dir.mkdir(parents=True, exist_ok=True)
    for number in numbers:
        (model_dir / f"M{number:02d}.png").write_bytes(b"synthetic png")
        (model_pdf_dir / f"M{number:02d}.pdf").write_bytes(b"%PDF-1.4 synthetic")
    figures = root / "manuscript" / "figures"
    pdf_dir = figures / "pdf"
    pdf_dir.mkdir(parents=True, exist_ok=True)
    for name in SUMMARY_FIGURES:
        (figures / name).write_bytes(b"synthetic png")
        (pdf_dir / name.replace(".png", ".pdf")).write_bytes(b"%PDF-1.4 synthetic")


def _write_complete_fixture(
    root: Path,
    ideas: list[dict] | None = None,
    *,
    evidence: bool = True,
    figures: bool = True,
) -> list[dict]:
    ideas = _write_corpus(root, ideas)
    for idea in ideas:
        number = int(idea["number"])
        section = _make_section(number)
        if idea.get("planned_model_name"):
            section["gnn_model"]["name"] = idea["planned_model_name"]
        if idea.get("slug"):
            section["slug"] = idea["slug"]
        _write_section(root, idea, section)
    if evidence:
        _write_evidence(root, ideas)
    if figures:
        _write_figures(root)
    return ideas


def _split_row(line: str) -> list[str]:
    assert line.startswith("|") and line.endswith("|")
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", line[1:-1])]


def _tree_contents(root: Path) -> dict[str, bytes]:
    return {
        path.relative_to(root).as_posix(): path.read_bytes()
        for path in sorted(root.rglob("README.md"))
    }


def _make_synthetic_idea_evidence(number: int) -> dict:
    """Build a complete direct-render evidence bundle for one synthetic model."""
    section = _make_section(number)
    active = _make_active_model(number, 3, True)
    baseline = _compact(_make_baseline_model(number))
    matrices = _make_matrices(number)
    worked = _make_worked_example(number, matrices)
    active_compact = _compact(active)
    metrics_by_seed = {}
    for seed in range(5):
        block = copy.deepcopy(active_compact)
        block["code"] = f"M{number:02d}"
        metrics_by_seed[str(seed)] = block
    robustness_model = {
        "pass_count": 5,
        "passes_all_seeds": True,
        "metrics_by_seed": metrics_by_seed,
        "mean": {
            "distinct_actions": 3.0,
            "action_entropy_normalized": active["metrics"]["action_entropy_normalized"],
            "max_action_share": active["metrics"]["max_action_share"],
            "preference_gain": active["metrics"]["preference_gain"],
        },
        "min": {
            "distinct_actions": 3.0,
            "action_entropy_normalized": 0.9,
            "max_action_share": 0.3333,
            "preference_gain": 0.2,
        },
        "max": {
            "distinct_actions": 3.0,
            "action_entropy_normalized": 1.0,
            "max_action_share": 0.5,
            "preference_gain": 0.4,
        },
        "gate_failures_by_seed": {
            str(seed): {
                "distinct_actions": False,
                "max_action_share": False,
                "preference_gain": False,
                "efe_recomputed": False,
            }
            for seed in range(5)
        },
        "failing_gates_any_seed": [],
    }
    state_model = {
        "grid_points": 231,
        "gamma": 16.0,
        "optimal_action_counts": [100, 70, 61],
        "optimal_action_fractions": [100 / 231, 70 / 231, 61 / 231],
        "n_optimal_actions": 3,
        "simplex_action_entropy_normalized": 0.98,
        "best_ig_action_counts": [80, 70, 81],
        "observed_action_counts": active["metrics"]["action_counts"],
        "observed_actions": [0, 1, 2],
        "unused_actions": [],
        "grid_optimal_actions": [0, 1, 2],
        "never_observed_but_optimal_on_grid": [],
        "never_optimal_on_grid_but_observed": [],
    }
    normalized_model = {
        "v1": {
            "c_range": 4.0,
            "preference_gain_normalized": 0.25,
            "chosen_eu_quantile": 0.75,
        },
        "v2": {
            "c_range": 3.5,
            "preference_gain_normalized": 0.15,
            "chosen_eu_quantile": 0.60,
        },
    }
    sensitivity_models = {
        "baseline": {**active_compact, "checks_lost": [], "thresholds_passed": True},
    }
    for condition in SENSITIVITY_CONDITIONS:
        sensitivity_models[condition] = {
            **active_compact,
            "checks_lost": [],
            "thresholds_passed": True,
        }
    return {
        "section": section,
        "active_inference": active,
        "baseline_model": baseline,
        "thresholds": {
            "min_distinct_actions": 2,
            "max_single_action_share": 0.8,
            "min_preference_gain_exclusive": 0.0,
            "max_efe_recomputation_error": 0.01,
        },
        "worked_example": worked,
        "matrices": matrices,
        "simulation": {
            "beliefs": [[0.5, 0.3, 0.2] for _ in range(12)],
            "model_parameters": {"gamma": 16.0},
        },
        "pipeline_summary": {
            "gnn_valid": True,
            "rendered": True,
            "executed": True,
            "simulation_success": True,
            "variables": 12,
            "connections": 11,
            "num_timesteps": 12,
        },
        "robustness_model": robustness_model,
        "state_contingency_model": state_model,
        "normalized_model": normalized_model,
        "sensitivity_models": sensitivity_models,
        "gnn_version": "2026.12.16",
        "pymdp_version": "1.0.5",
    }


def test_section_incompleteness_flags_todo_and_missing_shape() -> None:
    section = _make_section(1)
    assert section_incompleteness(section) is None

    todo = copy.deepcopy(section)
    todo["thesis"] = "TODO: write the thesis later"
    assert section_incompleteness(todo) == "contains TODO/placeholder values"

    missing = copy.deepcopy(section)
    del missing["bottleneck"]
    reason = section_incompleteness(missing)
    assert reason is not None and "bottleneck" in reason

    empty = copy.deepcopy(section)
    empty["mechanism"] = []
    assert section_incompleteness(empty) == "mechanism must be a non-empty list"


def test_section_incompleteness_requires_complete_active_inference_reading() -> None:
    section = _make_section(1)
    assert section_incompleteness(section) is None

    missing = copy.deepcopy(section)
    del missing["active_inference"]
    assert section_incompleteness(missing) == "active_inference block incomplete"

    not_mapping = copy.deepcopy(section)
    not_mapping["active_inference"] = "some prose"
    assert section_incompleteness(not_mapping) == "active_inference block incomplete"

    short = copy.deepcopy(section)
    short["active_inference"]["inference_problem"] = "Too short to pass the schema minimum."
    assert (
        section_incompleteness(short)
        == "active_inference.inference_problem must be at least 60 characters"
    )

    for key in ("epistemic_value", "pragmatic_value", "policy_reading"):
        empty = copy.deepcopy(section)
        empty["active_inference"][key] = "   "
        assert section_incompleteness(empty) == f"active_inference.{key} must be a non-empty string"

    placeholder = copy.deepcopy(section)
    placeholder["active_inference"]["policy_reading"] = "TODO: write the policy reading later"
    assert section_incompleteness(placeholder) == "active_inference contains TODO/placeholder values"

    extra = copy.deepcopy(section)
    extra["active_inference"]["unexpected"] = "not allowed by the schema"
    assert section_incompleteness(extra) == "active_inference has unexpected keys: unexpected"


def test_render_idea_readme_is_deterministic_and_complete_without_evidence() -> None:
    section = _make_section(1)
    first = render_idea_readme(section)
    second = render_idea_readme(copy.deepcopy(section))
    assert first == second
    assert first.startswith(GENERATED_MARKER)
    assert first.endswith("\n")

    expected_fragments = [
        "# M01 \u2014 Synthetic idea 01",
        "**Generated file (v6 catalog).**",
        "[Formalisms](../../docs/formalisms.md)",
        "[Robustness](../../docs/robustness_analysis.md)",
        "[State contingency](../../docs/state_contingency_analysis.md)",
        "| Code | `M01` |",
        "| Number | 1 |",
        "| GNN model name | Synthetic Model 01 |",
        "| Part | 1 \u2014 Big Ideas 2027: Part 1 |",
        "| Section | Intelligence Gets Physical |",
        "| Contributors | Author 01 |",
        "| Contributor team | Team 1 |",
        "| Source | [source anchor](https://example.test/big-ideas-2027-part-1#m01)",
        "| Idea kind | `thesis` |",
        "| Call to builders | no |",
        "## Figure",
        "![Model 1 (M01) \u2014 Synthetic Model 01: six-panel evidence figure]"
        "(../../manuscript/figures/models/M01.png)",
        "**Model 1 (M01) \u2014 Synthetic Model 01.**",
        "Panels: **A**",
        "**B**",
        "**C**",
        "**D**",
        "**E**",
        "**F**",
        "s0\u2013s3 = joint states over s_factor_a(2: low/high) \u00d7 s_factor_b(2: early/late)",
        "u2 = Action 2",
        "[PNG](../../manuscript/figures/models/M01.png)",
        "[vector PDF](../../manuscript/figures/models_pdf/M01.pdf)",
        "not an empirical forecast",
        "## Auto-numbered formal model",
        "Instantiated equations are unavailable in this checkout",
        "## Worked two-step example (t = 0 policy, t = 1 belief update)",
        "No committed worked-example file",
        "## Active inference reading",
        "design intent",
        "### Inference problem",
        "cannot observe its hidden state directly",
        "### Epistemic value",
        "resolve uncertainty about the hidden state",
        "### Pragmatic value",
        "rewards observations that signal progress",
        "### Policy reading",
        "switch actions as beliefs change",
        "## Active inference evidence (v3)",
        "No per-model active-inference analysis file",
        "### Multi-seed robustness (seeds 0\u20134)",
        "No per-model multi-seed robustness entry",
        "### State contingency (belief-simplex grid)",
        "No per-model state-contingency entry",
        "### Scale-free payoff",
        "No per-model normalized-metrics entry",
        "### Parameter sensitivity (seed 0)",
        "No per-model sensitivity entries",
        "## Idea and request",
        "### Thesis",
        "Thesis for synthetic idea 01 stated in enough words.",
        "### Request or prediction",
        "### Source excerpt",
        "> Verbatim synthetic source sentence for idea 01.",
        "### Mechanism",
        "1. First synthetic causal step for idea 01 with adequate detail.",
        "### Bottleneck",
        "## GNN model",
        "[`model.gnn.md`](model.gnn.md)",
        "### Hidden state factors (`s`)",
        "### Observation modalities (`o`)",
        "### Custom situation elements",
        "### Actions (`u`)",
        "## Interoperability",
        "### Consumes",
        "### Exposes",
        "## Evaluation signals",
        "## Assumptions and limits",
        "## Evidence",
        "- Evidence guide: [`evidence/README.md`](../../evidence/README.md)",
        "- Extracted GNN matrices: [`evidence/models/M01/extracted.json`]"
        "(../../evidence/models/M01/extracted.json)",
        "- Worked two-step example: [`evidence/worked_examples/M01.json`]"
        "(../../evidence/worked_examples/M01.json)",
        "- State-contingency summary: [`evidence/state_contingency_summary.json`]"
        "(../../evidence/state_contingency_summary.json)",
        "copied from the committed analysis files",
    ]
    for fragment in expected_fragments:
        assert fragment in first, fragment

    assert "Baseline contrast" not in first
    assert "4/4 independent quality gates" not in first

    incomplete = copy.deepcopy(section)
    incomplete["thesis"] = "TODO"
    with pytest.raises(CatalogError):
        render_idea_readme(incomplete)


def test_render_idea_readme_includes_full_v3_evidence() -> None:
    bundle = _make_synthetic_idea_evidence(31)
    section = bundle["section"]
    kwargs = {
        key: value
        for key, value in bundle.items()
        if key
        in {
            "active_inference",
            "baseline_model",
            "thresholds",
            "worked_example",
            "matrices",
            "simulation",
            "pipeline_summary",
            "robustness_model",
            "state_contingency_model",
            "normalized_model",
            "sensitivity_models",
            "gnn_version",
            "pymdp_version",
        }
    }
    text = render_idea_readme(section, figure_available=True, figure_pdf_available=True, **kwargs)
    assert render_idea_readme(
        section, figure_available=True, figure_pdf_available=True, **kwargs
    ) == text

    # Auto-numbered instantiated equations from formalisms.model_equations_for.
    for index in range(1, 6):
        assert f"\\text{{(M31.{index})}}" in text
    assert "### Instantiated one-step EFE equations for M31" in text
    assert "gnn_a16z_2027.formalisms.model_equations_for" in text
    assert "[`docs/formalisms.md`](../../docs/formalisms.md)" in text
    assert "q_0 = (0.5, 0.3, 0.2)" in text
    assert "\\gamma = 16" in text
    assert "C = (-1.1, 0.1, 1.3)" in text

    # Worked one-step table and reading from worked_examples JSON.
    assert "At `t = 0` the observation is `o1` \u2014 \u201cObservation 1\u201d (index 1, C = +0.250)" in text
    assert "`q0 = (0.5000, 0.3000, 0.2000)`" in text
    assert "| Action (u index \u2014 label) | q(s'\\|u) | q(o\\|u) | EU | IG | neg-EFE | E[u] | q(\u03c0=u) | PyMDP agreement |" in text
    worked_row = next(
        line for line in text.splitlines() if line.startswith("| **u1 \u2014 Action 1** (selected) |")
    )
    cells = _split_row(worked_row)
    assert len(cells) == 9
    assert cells[0] == "**u1 \u2014 Action 1** (selected)"
    assert cells[1] == "(0.300, 0.400, 0.300)"
    assert cells[2] == "(0.400, 0.350, 0.250)"
    assert cells[3] == "+0.234"
    assert cells[4] == "+0.346"
    assert cells[5] == "+0.580"
    assert cells[6] == "0.350"
    assert cells[7] == "0.8000"
    assert cells[8].startswith("yes (max \\|Δ\\| = 4.00e-07)")
    assert "Highest policy probability at t = 0: u1 \u2014 Action 1" in text
    assert "Max |Δneg-EFE| = 1.23e-07; max |Δq(π)| = 2.34e-07" in text
    assert "all checks passed: yes" in text

    # Seed-0 evidence, calibrated criteria wording, and baseline contrast.
    assert "| Standalone pipeline and horizon | GNN valid yes / rendered yes / executed yes / simulated yes; 12 variables, 11 connections; horizon 12 steps |" in text
    assert "| Action counts (seed 0) | u0 Action 0 = 4; u1 Action 1 = 4; u2 Action 2 = 4 |" in text
    assert "Recorded design criteria (seed 0): behavioral criterion met" in text
    assert "preference-gain check met" in text
    assert "EFE-consistency check met" in text
    assert "distinct-actions descriptive = 3/3" in text
    assert "not independent quality gates" in text
    assert "4/4 independent quality gates" not in text
    assert "PASS (4 of 4 checks)" not in text
    assert "Baseline contrast (`v1_baseline` -> v3 refined, seed 0" in text
    assert "| Distinct actions (of 3) |" in text
    assert "| Max single-action share (behavioral criterion) | 1.000 (not met) | 0.333 (met) |" in text

    # Multi-seed robustness table and calibrated wording.
    assert "Meets recorded criteria on 5/5 seeds (seeds 0\u20134; passes_all_seeds = yes)" in text
    assert "| Seed | Action counts | Distinct |" in text
    assert "| 4 | 4 / 4 / 4 | 3 | 1.000 | +0.281 | 0.333 | met |" in text

    # State contingency, scale-free, sensitivity.
    assert "Grid diagnostic over the uniform belief simplex (231 points; `gamma = 16`), not a gate:" in text
    assert "| Policy-argmax grid points (of 231) | 100 (43.3%) | 70 (30.3%) | 61 (26.4%) |" in text
    assert "| Best-IG grid points | 80 | 70 | 81 |" in text
    assert "`n_optimal_actions = 3/3`" in text
    assert "unused in seed 0: none" in text
    assert "grid-optimal actions never observed (unexercised key actions): none" in text
    assert "| Normalized preference gain `PG / range(C)` | 0.250 | 0.150 | -0.100 |" in text
    assert "| Chosen EU quantile `(EU - min C) / range(C)` | 0.750 | 0.600 | -0.150 |" in text
    assert "| Preference range `max C - min C` (raw nats) | 4.000 | 3.500 | -0.500 |" in text
    assert "Met recorded criteria under all seed-0 parameter perturbations" in text
    assert "7 one-factor conditions" in text

    # Figure links/caption and navigation.
    assert "[vector PDF](../../manuscript/figures/models_pdf/M31.pdf)" in text
    assert "GNN 2026.12.16; PyMDP 1.0.5" in text


def test_render_idea_readme_reports_multiseed_sensitivity_and_unused_action() -> None:
    bundle = _make_synthetic_idea_evidence(2)
    section = bundle["section"]
    robustness_model = copy.deepcopy(bundle["robustness_model"])
    robustness_model["pass_count"] = 4
    robustness_model["passes_all_seeds"] = False
    robustness_model["metrics_by_seed"]["4"]["checks"]["preference_gain"] = False
    robustness_model["metrics_by_seed"]["4"]["thresholds_passed"] = False
    robustness_model["gate_failures_by_seed"]["4"]["preference_gain"] = True
    robustness_model["failing_gates_any_seed"] = ["preference_gain"]
    sensitivity_models = copy.deepcopy(bundle["sensitivity_models"])
    sensitivity_models["c_scale_0.5"]["checks_lost"] = ["preference_gain"]
    sensitivity_models["c_scale_0.5"]["thresholds_passed"] = False
    sensitivity_models["c_scale_0.5"]["preference_gain"] = -0.123
    state_model = copy.deepcopy(bundle["state_contingency_model"])
    state_model["observed_actions"] = [0, 1]
    state_model["unused_actions"] = [2]
    state_model["grid_optimal_actions"] = [0, 1]
    state_model["n_optimal_actions"] = 2
    state_model["never_observed_but_optimal_on_grid"] = []

    text = render_idea_readme(
        section,
        active_inference=bundle["active_inference"],
        baseline_model=bundle["baseline_model"],
        thresholds=bundle["thresholds"],
        worked_example=bundle["worked_example"],
        matrices=bundle["matrices"],
        simulation=bundle["simulation"],
        pipeline_summary=bundle["pipeline_summary"],
        robustness_model=robustness_model,
        state_contingency_model=state_model,
        normalized_model=bundle["normalized_model"],
        sensitivity_models=sensitivity_models,
        figure_available=True,
        figure_pdf_available=False,
    )
    assert "Meets recorded criteria on 4/5 seeds" in text
    assert "passes_all_seeds = no" in text
    assert "Failing criteria across seeds: `preference_gain`." in text
    assert "Failing criterion/seed details: seed 4: preference_gain." in text
    assert "| 4 | 4 / 4 / 4 | 3 | 1.000 | +0.252 | 0.333 | not met (preference_gain) |" in text
    assert "Recorded criteria were not met under 1 of 7 seed-0 one-factor perturbations" in text
    assert "`c_scale_0.5`: lost `preference_gain`" in text
    assert "preference gain -0.123" in text
    assert "The other 6 perturbation(s) preserved the recorded criteria." in text
    assert "unused in seed 0: u2 (Action 2)" in text
    assert "This model uses 2 of 3 actions in its seed-0 rollout" in text
    assert "vector PDF not built in this checkout" in text


def test_markdown_tables_escape_pipes_and_collapse_newlines(tmp_path: Path) -> None:
    bundle = _make_synthetic_idea_evidence(1)
    section = bundle["section"]
    section = copy.deepcopy(section)
    section["title"] = "Pipe | title\nsecond line"
    section["contributors"] = ["A | B", "C\nD"]
    section["contributor_team"] = "Team | One"
    section["source"]["heading"] = "Heading | with pipe"
    section["gnn_model"]["hidden_states"][0]["name"] = "State | zero\nvariant"
    section["gnn_model"]["hidden_states"][0]["meaning"] = "Meaning | pipe\nwrapped"
    section["gnn_model"]["actions"][0]["name"] = "Action | zero"
    section["interoperability"]["consumes"][0]["description"] = "Upstream | signal\nsplit"
    section["interoperability"]["exposes"][0]["port"] = "down|stream"

    text = render_idea_readme(
        section,
        active_inference=bundle["active_inference"],
        baseline_model=bundle["baseline_model"],
        thresholds=bundle["thresholds"],
        worked_example=bundle["worked_example"],
        matrices=bundle["matrices"],
        simulation=bundle["simulation"],
        pipeline_summary=bundle["pipeline_summary"],
        robustness_model=bundle["robustness_model"],
        state_contingency_model=bundle["state_contingency_model"],
        normalized_model=bundle["normalized_model"],
        sensitivity_models=bundle["sensitivity_models"],
    )
    assert "Upstream | signal" not in text

    meta_rows = {
        cells[0]: cells
        for cells in (_split_row(line) for line in text.splitlines() if line.startswith("| "))
        if len(cells) == 2
    }
    assert meta_rows["Title"][1] == "Pipe \\| title second line"
    assert meta_rows["Contributors"][1] == "A \\| B, C D"
    assert meta_rows["Contributor team"][1] == "Team \\| One"
    assert meta_rows["Source heading"][1] == "Heading \\| with pipe"

    hidden_row = next(line for line in text.splitlines() if "State \\| zero variant" in line)
    hidden_cells = _split_row(hidden_row)
    assert len(hidden_cells) == 6
    assert hidden_cells == ["0", "`s_factor_a`", "State \\| zero variant", "2", "low / high", "Meaning \\| pipe wrapped"]

    port_row = next(line for line in text.splitlines() if "Upstream \\| signal split" in line)
    port_cells = _split_row(port_row)
    assert len(port_cells) == 3
    assert port_cells[0] == "`upstream_signal`"
    assert port_cells[2] == "Upstream \\| signal split"

    expose_row = next(line for line in text.splitlines() if "down\\|stream" in line)
    expose_cells = _split_row(expose_row)
    assert len(expose_cells) == 3
    assert expose_cells[0] == "`down\\|stream`"

    worked_row = next(line for line in text.splitlines() if line.startswith("| u0 \u2014 Action \\| zero |"))
    assert _split_row(worked_row)[0] == "u0 \u2014 Action \\| zero"

    # The index tables escape corpus metadata and v3 evidence cells too.
    ideas = [_make_corpus_idea(number) for number in range(1, 47)]
    ideas[0]["planned_model_name"] = "Model | Name"
    ideas[0]["title"] = "Pipe | title\nwrapped"
    ideas[0]["contributor_team"] = "Team | One"
    ideas[2]["contributors"] = ["One | Two", "Three"]
    _write_corpus(tmp_path, ideas)
    for idea in ideas:
        section_for_idea = _make_section(int(idea["number"]))
        section_for_idea["gnn_model"]["name"] = idea["planned_model_name"]
        _write_section(tmp_path, idea, section_for_idea)
    _write_evidence(tmp_path, ideas)
    _write_figures(tmp_path)
    result = build_repo(tmp_path)
    assert result.ok, result.errors
    index = (tmp_path / "ideas" / "README.md").read_text(encoding="utf-8")
    identity_row = _split_row(
        next(
            line
            for line in index.splitlines()
            if line.startswith("| 1 | [M01]") and "M01_synthetic-idea-01" in line
        )
    )
    assert len(identity_row) == 8
    assert identity_row[1] == "[M01](M01_synthetic-idea-01/README.md)"
    assert identity_row[2] == "Model \\| Name"
    assert identity_row[3] == "Pipe \\| title wrapped"
    assert identity_row[5] == "Team \\| One"
    row3_identity = _split_row(
        next(line for line in index.splitlines() if line.startswith("| 3 | [M03]"))
    )
    assert row3_identity[4] == "One \\| Two, Three"
    evidence_row = _split_row(
        next(
            line
            for line in index.splitlines()
            if line.startswith("| 1 | [M01]") and len(_split_row(line)) == 7
        )
    )
    assert len(evidence_row) == 7
    assert evidence_row[2] == "4 / 4 / 4"
    assert evidence_row[3] == "3 / 3"
    assert evidence_row[4] == "5/5"
    assert evidence_row[5] == "3 / 3"
    assert evidence_row[6] == "met"


def test_default_requires_all_46_and_only_existing_warns(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    ideas = _write_corpus(root)
    _write_section(root, _opt(1, ideas), _make_section(1))
    for number in range(2, 46):
        _write_section(root, _opt(number, ideas), _make_section(number, thesis="TODO: finish this section"))
    # M46 has no directory at all.

    result = build_repo(root)
    assert not result.ok
    assert result.written == []
    assert len(result.errors) == 1
    assert "45 of 46 idea sections are missing or incomplete" in result.errors[0]
    assert "M02: contains TODO/placeholder values" in result.errors[0]
    assert "M46: missing section.yaml" in result.errors[0]
    assert not (root / "ideas" / "README.md").exists()
    assert not (root / "ideas" / "M01_synthetic-idea-01" / "README.md").exists()

    check_default = check_repo(root)
    assert not check_default.ok
    assert check_default.errors
    assert not (root / "ideas" / "README.md").exists()

    partial = build_repo(root, only_existing=True)
    assert partial.ok, partial.errors
    skip_warnings = [warning for warning in partial.warnings if "--only-existing" in warning]
    assert any("skipping 45 idea(s)" in warning for warning in skip_warnings)
    assert any("M02" in warning and "M46" in warning for warning in skip_warnings)
    assert set(partial.written) == {
        "ideas/README.md",
        "ideas/M01_synthetic-idea-01/README.md",
    }
    assert (root / "ideas" / "M01_synthetic-idea-01" / "README.md").exists()
    assert not (root / "ideas" / "M02_synthetic-idea-02" / "README.md").exists()

    index = (root / "ideas" / "README.md").read_text(encoding="utf-8")
    assert "[M01](M01_synthetic-idea-01/README.md)" in index
    assert "M02 *(pending)*" in index
    assert "[M02]" not in index
    assert "pending" in index
    for number in range(1, 47):
        assert f"M{number:02d}" in index
        assert _model_name(number) in index
        assert f"[model.gnn.md](M{number:02d}_synthetic-idea-{number:02d}/model.gnn.md)" in index
        assert f"[section.yaml](M{number:02d}_synthetic-idea-{number:02d}/section.yaml)" in index

    check_partial = check_repo(root, only_existing=True)
    assert check_partial.ok, (check_partial.stale, check_partial.missing, check_partial.errors)
    assert check_partial.unchanged
    assert not check_repo(root).ok


def test_default_rejects_section_missing_active_inference(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    ideas = _write_corpus(root)
    for idea in ideas:
        number = int(idea["number"])
        section = _make_section(number)
        if number == 7:
            del section["active_inference"]
        _write_section(root, idea, section)

    result = build_repo(root)
    assert not result.ok
    assert "M07: active_inference block incomplete" in result.errors[0]
    assert not (root / "ideas" / "M07_synthetic-idea-07" / "README.md").exists()

    partial = build_repo(root, only_existing=True)
    assert partial.ok, partial.errors
    assert any("skipping 1 idea(s)" in warning for warning in partial.warnings)
    index = (root / "ideas" / "README.md").read_text(encoding="utf-8")
    assert "M07 *(pending)*" in index
    assert not (root / "ideas" / "M07_synthetic-idea-07" / "README.md").exists()
    assert check_repo(root, only_existing=True).ok


def test_default_fails_clearly_when_required_v3_evidence_is_missing(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    _write_complete_fixture(root)
    (root / "evidence" / "robustness_summary.json").unlink()

    result = build_repo(root)
    assert not result.ok
    assert result.written == []
    assert any(
        "missing required v3 evidence file evidence/robustness_summary.json" in error
        for error in result.errors
    )
    assert not (root / "ideas" / "README.md").exists()

    dev = build_repo(root, only_existing=True)
    assert dev.ok, dev.errors
    assert any("robustness_summary.json" in warning for warning in dev.warnings)
    index = (root / "ideas" / "README.md").read_text(encoding="utf-8")
    assert "The robustness summary is not present in this checkout" in index
    readme = (root / "ideas" / "M01_synthetic-idea-01" / "README.md").read_text(encoding="utf-8")
    assert "No per-model multi-seed robustness entry is present" in readme


def test_default_fails_clearly_when_model_figure_is_missing(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    _write_complete_fixture(root)
    (root / "manuscript" / "figures" / "models" / "M01.png").unlink()

    result = build_repo(root)
    assert not result.ok
    assert result.written == []
    assert any(
        "missing model figure: manuscript/figures/models/M01.png" in error
        for error in result.errors
    )
    assert not (root / "ideas" / "README.md").exists()

    dev = build_repo(root, only_existing=True)
    assert dev.ok, dev.errors
    assert any("M01.png" in warning for warning in dev.warnings)
    readme = (root / "ideas" / "M01_synthetic-idea-01" / "README.md").read_text(encoding="utf-8")
    assert "is not built in this" in readme
    assert "scripts/build_visualizations.py" in readme
    assert "[vector PDF](../../manuscript/figures/models_pdf/M01.pdf)" in readme


def test_real_corpus_index_includes_all_46_planned_codes_and_names(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    (root / "corpus").mkdir(parents=True)
    shutil.copy(REPO_ROOT / "corpus" / "ideas.yaml", root / "corpus" / "ideas.yaml")
    m01_dir = REPO_ROOT / "ideas" / "M01_cost-down-everything"
    (root / "ideas" / "M01_cost-down-everything").mkdir(parents=True)
    shutil.copy(m01_dir / "section.yaml", root / "ideas" / "M01_cost-down-everything" / "section.yaml")

    result = build_repo(root, only_existing=True)
    assert result.ok, result.errors
    skip_warnings = [warning for warning in result.warnings if "--only-existing" in warning]
    assert any("skipping 45 idea(s)" in warning for warning in skip_warnings)
    assert set(result.written) == {
        "ideas/README.md",
        "ideas/M01_cost-down-everything/README.md",
    }
    index = (root / "ideas" / "README.md").read_text(encoding="utf-8")
    corpus = yaml.safe_load((REPO_ROOT / "corpus" / "ideas.yaml").read_text(encoding="utf-8"))
    assert len(corpus["ideas"]) == 46
    for idea in corpus["ideas"]:
        assert idea["code"] in index
        assert idea["planned_model_name"] in index
        assert f"M{int(idea['number']):02d}_{idea['slug']}/model.gnn.md" in index
        assert f"M{int(idea['number']):02d}_{idea['slug']}/section.yaml" in index
    assert "[M01](M01_cost-down-everything/README.md)" in index
    # No evidence or figures in this fixture: explicit missing notes, no invented values.
    assert "Active Inference summaries are not present in this" in index
    assert "## V3 at a glance" in index
    assert "The robustness summary is not present in this checkout" in index
    assert "The state-contingency summary is not present in this checkout" in index
    assert "The interoperability results file is not present in this checkout" in index
    assert "The worked-examples summary is not present in this checkout" in index
    assert "not built in this checkout" in index
    assert "| Distinct / N |" in index
    assert "| Optimal actions (grid) |" in index
    readme = (root / "ideas" / "M01_cost-down-everything" / "README.md").read_text(encoding="utf-8")
    assert "is not built in this" in readme
    assert "Instantiated equations are unavailable in this checkout" in readme
    assert "No committed worked-example file" in readme
    assert "No per-model active-inference analysis file" in readme
    assert "## Active inference reading" in readme


def test_build_is_deterministic_and_only_existing_matches_full_when_complete(tmp_path: Path) -> None:
    root_a = tmp_path / "a"
    root_b = tmp_path / "b"
    root_c = tmp_path / "c"
    _write_complete_fixture(root_a)
    _write_complete_fixture(root_b)
    _write_complete_fixture(root_c)

    result_a = build_repo(root_a)
    result_b = build_repo(root_b)
    result_c = build_repo(root_c, only_existing=True)
    assert result_a.ok and result_b.ok and result_c.ok
    assert result_a.warnings == []
    assert result_b.warnings == []
    assert result_c.warnings == []
    assert len(result_a.written) == 47
    assert result_a.written == result_b.written == result_c.written
    assert _tree_contents(root_a) == _tree_contents(root_b) == _tree_contents(root_c)

    index = (root_a / "ideas" / "README.md").read_text(encoding="utf-8")
    assert "(pending)" not in index
    assert "| 1 | Intelligence Gets Physical | 5 | M01\u2013M05 |" in index
    assert "| 1 | The Company That Learns | 8 | M06\u2013M13 |" in index
    assert "| 1 | Life, Reengineered | 8 | M14\u2013M21 |" in index
    assert "| 2 | Trust Under Fire | 7 | M22\u2013M28 |" in index
    assert "| 2 | The New Founder Class | 8 | M29\u2013M36 |" in index
    assert "| 2 | What We Buy, Watch, and Play | 10 | M37\u2013M46 |" in index
    assert "| **Total** |  | **46** | **M01\u2013M46** |" in index
    positions = [index.index(f"[M{number:02d}]") for number in range(1, 47)]
    assert positions == sorted(positions)

    # Index rendering is a direct function of corpus metadata, complete sections,
    # and the committed evidence.
    ideas = catalog.load_corpus_ideas(root_a)
    state = catalog.load_state(root_a)
    active = load_active_inference_evidence(root_a)
    v3 = load_v3_evidence(root_a)
    assert active.warnings == ()
    assert v3.errors == () and v3.warnings == ()
    matrices_by_code = {
        code: model.matrices for code, model in v3.models.items() if model.matrices is not None
    }
    assert (
        render_ideas_index(
            ideas,
            state.sections,
            refined=active.refined,
            baseline=active.baseline,
            robustness=v3.robustness,
            state_contingency=v3.state_contingency,
            normalized=v3.normalized_metrics,
            worked_summary=v3.worked_summary,
            interop=v3.interop,
            interop_sensitivity=v3.interop_sensitivity,
            active_models=active.models,
            matrices_by_code=matrices_by_code,
            gnn_version=v3.gnn_version,
            pymdp_version=v3.pymdp_version,
        )
        == index
    )


def test_index_renders_v3_sections_figures_columns_and_calibrated_wording(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    _write_complete_fixture(root)
    result = build_repo(root)
    assert result.ok, result.errors
    index = (root / "ideas" / "README.md").read_text(encoding="utf-8")

    assert "## Active inference at a glance" in index
    assert "| Models evaluated | 46 | 46 |" in index
    assert "| Models meeting recorded criteria (seed 0) | 6 | 46 |" in index
    assert "| Distinct actions per model | 20 / 26 / 0 | 0 / 23 / 23 |" in index
    assert "not empirical validation" in index
    assert "retains the label" in index and "`v2_refined`" in index

    assert "## V3 at a glance" in index
    assert "### Baseline v1 \u2192 v3 seed-0 tradeoffs and scale-free metrics" in index
    assert "| Normalized preference gain `PG / range(C)` |" in index
    assert "| Chosen EU quantile `(EU - min C) / range(C)` |" in index
    assert "| Preference range `max C - min C` (raw nats) |" in index
    assert "not a common-unit measure" in index
    assert "Shapley `C`-scale share" in index
    assert "Paired seed-0 recorded-criteria transitions" in index

    assert "### Multi-seed robustness (seeds 0\u20134)" in index
    assert "Meets recorded criteria on 46/46 models across every seed" in index
    assert "230/230 model-seeds passed" in index
    assert "| 0 | 46/46 |" in index
    assert "552 simulations" in index

    assert "### One-factor sensitivity (seed 0)" in index
    assert "| `baseline` | 184/184 | 46/46 | \u2014 |" in index
    assert "All models preserve recorded criteria under every perturbation" in index
    assert "Fragility-screen top entries" not in index

    assert "### State contingency (belief-simplex grid)" in index
    assert "| Grid points per model | 231 |" in index
    assert "| Grid-optimal actions per model | 0 / 23 / 23 |" in index
    assert "| Best-IG actions per model | 0 / 0 / 46 |" in index
    assert "| Models with an unexercised grid-optimal action | 0 (none) |" in index
    assert "M20 now uses all three actions" not in index

    assert "### Interoperability refreshed results and sensitivity" in index
    assert "11 chains (6 section loops + 5 spanning loops)" in index
    assert "coverage 46/46 models" in index
    assert "| `default` | 24 | 0\u20137 | 0.1000 |" in index
    assert "committed_default_matches = yes" in index
    assert "chain-rank Spearman" in index
    assert "paired action-disagreement indicators" in index

    assert "### Worked-example verification (t = 0)" in index
    assert "cover 46 models: 46/46 passed all checks (all_checks_passed = yes)" in index
    assert "Maximum absolute neg-EFE error against PyMDP float32 output = 1.23e-07" in index
    assert "maximum absolute policy-posterior probability error = 2.34e-07" in index

    assert "### V3 remediation and audit summary" in index
    assert "[`docs/red_team_models.md`](../docs/red_team_models.md)" in index
    assert "[`docs/red_team_science.md`](../docs/red_team_science.md)" in index
    assert "[`docs/red_team_paper.md`](../docs/red_team_paper.md)" in index
    assert "[`docs/red_team_code.md`](../docs/red_team_code.md)" in index
    assert "Seed-0 action+observation traces number 46 distinct" in index
    assert "all 46 A/B matrix pairs" not in index.lower()
    assert "Honest residual limitations" in index

    assert "## Caveats" in index
    for phrase in (
        "Seed-0 design vs multi-seed evaluation",
        "Criteria independence and Goodhart risk",
        "Illustrative models, not empirical forecasts",
        "Paired bootstrap is exploratory",
        "Diagnostics are not gates",
    ):
        assert phrase in index

    for link in (
        "[`docs/formalisms.md`](../docs/formalisms.md)",
        "[`docs/robustness_analysis.md`](../docs/robustness_analysis.md)",
        "[`docs/state_contingency_analysis.md`](../docs/state_contingency_analysis.md)",
        "[`docs/interop_sensitivity.md`](../docs/interop_sensitivity.md)",
        "[`docs/active_inference_metrics.md`](../docs/active_inference_metrics.md)",
        "[`docs/visualization.md`](../docs/visualization.md)",
    ):
        assert link in index

    assert "[![Corpus map" in index
    assert "(../manuscript/figures/fig_corpus_map.png)" in index
    assert "(../manuscript/figures/pdf/fig_corpus_map.pdf)" in index
    assert "[![Active inference dashboard" in index
    assert "(../manuscript/figures/fig_active_inference_dashboard.png)" in index
    assert "(../manuscript/figures/pdf/fig_active_inference_dashboard.pdf)" in index
    assert "[![Interoperability chains" in index
    assert "(../manuscript/figures/fig_interop_chains.png)" in index
    assert "(../manuscript/figures/pdf/fig_interop_chains.pdf)" in index
    assert "Edge response rate is edge-level" in index
    assert "coverage by construction" in index or "coverage" in index

    assert "not four independent quality gates" in index
    assert "4/4 independent quality gates" not in index
    assert "**PASS**" not in index
    assert "| Gates |" not in index

    identity_header = next(line for line in index.splitlines() if line.startswith("| # | Code | GNN model name |"))
    assert _split_row(identity_header) == [
        "#",
        "Code",
        "GNN model name",
        "Big Idea title",
        "Contributors",
        "Team",
        "Section",
        "Files",
    ]
    evidence_header = next(
        line for line in index.splitlines() if line.startswith("| # | Code | Acts (seed 0)")
    )
    assert _split_row(evidence_header) == [
        "#",
        "Code",
        "Acts (seed 0)",
        "Distinct / N",
        "Seeds 0\u20134 met",
        "Optimal actions (grid)",
        "Criteria (seed 0)",
    ]
    row1 = _split_row(next(line for line in index.splitlines() if line.startswith("| 1 | [M01]") and "4 / 4 / 4" in line))
    assert row1[2] == "4 / 4 / 4"
    assert row1[3] == "3 / 3"
    assert row1[4] == "5/5"
    assert row1[5] == "3 / 3"
    assert row1[6] == "met"
    row2 = _split_row(next(line for line in index.splitlines() if line.startswith("| 2 | [M02]") and "6 / 6 / 0" in line))
    assert row2[3] == "2 / 3"
    assert row2[5] == "2 / 3"
    assert row2[6] == "met"

    m01 = (root / "ideas" / "M01_synthetic-idea-01" / "README.md").read_text(encoding="utf-8")
    assert "![Model 1 (M01) \u2014 Synthetic Model 01: six-panel evidence figure]" in m01
    assert "[vector PDF](../../manuscript/figures/models_pdf/M01.pdf)" in m01
    assert "\\text{(M01.1)}" in m01
    assert "Recorded design criteria (seed 0): behavioral criterion met" in m01
    assert "Meets recorded criteria on 5/5 seeds" in m01
    assert "## Active inference reading" in m01


def test_index_reports_sensitivity_failures_and_negative_belief_entropy_honestly(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    ideas = _write_corpus(root)
    _write_evidence(root, ideas)
    robustness = json.loads((root / "evidence" / "robustness_summary.json").read_text(encoding="utf-8"))
    condition = robustness["sensitivity"]["conditions"]["c_scale_0.5"]
    condition["summary"]["gates_passed"] -= 2
    condition["summary"]["models_preserving_all_gates"] -= 1
    condition["summary"]["failing_codes"] = ["M01"]
    condition["models"]["M01"]["checks_lost"] = ["distinct_actions", "max_action_share"]
    condition["models"]["M01"]["thresholds_passed"] = False
    condition["models"]["M01"]["action_counts"] = [0, 12, 0]
    condition["models"]["M01"]["distinct_actions"] = 1
    condition["models"]["M01"]["max_action_share"] = 1.0
    robustness["sensitivity"]["fragile_models"] = [
        {
            "code": "M01",
            "gates_lost_max": 2,
            "fragility_score": 20.0,
            "conditions_losing_gates": [],
        }
    ]
    active = load_active_inference_evidence(root)
    refined = copy.deepcopy(active.refined)
    assert refined is not None
    refined["counts"]["mean_belief_entropy_reduction"] = -0.023191457407084594
    v3 = load_v3_evidence(root)
    index = render_ideas_index(
        ideas,
        {},
        refined=refined,
        baseline=active.baseline,
        robustness=robustness,
        state_contingency=v3.state_contingency,
        normalized=v3.normalized_metrics,
        worked_summary=v3.worked_summary,
        interop=v3.interop,
        interop_sensitivity=v3.interop_sensitivity,
    )
    assert "| Mean belief entropy reduction (initial - final) |" in index
    assert "| -0.023 |" in index
    assert "| `c_scale_0.5` | 182/184 | 45/46 | M01 (distinct_actions, max_action_share) |" in index
    assert "1 of 46 models lose at least one recorded criterion" in index
    assert "`M01` under c_scale_0.5" in index
    assert "Fragility-screen top entries" in index
    assert "M01 (max criteria lost 2, screen score 20.000)" in index


def test_index_without_evidence_fails_default_and_renders_dev_notes(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    _write_complete_fixture(root, evidence=False, figures=False)

    default = build_repo(root)
    assert not default.ok
    assert default.written == []
    assert any("missing required v3 evidence file" in error for error in default.errors)
    assert any("missing model figure" in error for error in default.errors)
    assert not (root / "ideas" / "README.md").exists()

    dev = build_repo(root, only_existing=True)
    assert dev.ok, dev.errors
    assert any("missing required v3 evidence file" in warning for warning in dev.warnings)
    assert any("no active-inference evidence" in warning for warning in dev.warnings)
    assert any("missing model figure" in warning for warning in dev.warnings)
    index = (root / "ideas" / "README.md").read_text(encoding="utf-8")
    assert "## Active inference at a glance" in index
    assert "Active Inference summaries are not present in this" in index
    assert "| Distinct actions per model |" not in index
    assert "| Distinct / N |" in index
    assert "not built in this checkout" in index
    assert "[![Corpus map" not in index
    identity_row = _split_row(
        next(line for line in index.splitlines() if line.startswith("| 1 | [M01]") and "M01_synthetic" in line)
    )
    assert len(identity_row) == 8
    evidence_row = _split_row(
        next(
            line
            for line in index.splitlines()
            if line.startswith("| 1 | [M01]") and len(_split_row(line)) == 7
        )
    )
    assert evidence_row[2] == "\u2014"
    assert evidence_row[3] == "\u2014"
    assert evidence_row[4] == "\u2014"
    assert evidence_row[5] == "\u2014"
    assert evidence_row[6] == "\u2014"
    m01 = (root / "ideas" / "M01_synthetic-idea-01" / "README.md").read_text(encoding="utf-8")
    assert "is not built in this" in m01
    assert "Instantiated equations are unavailable" in m01
    assert "No committed worked-example file" in m01


def test_check_detects_stale_and_missing_without_writing(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    _write_complete_fixture(root)
    build = build_repo(root)
    assert build.ok and len(build.written) == 47

    clean = check_repo(root)
    assert clean.ok
    assert clean.mode == "check"
    assert clean.stale == [] and clean.missing == []
    assert len(clean.unchanged) == 47
    assert "OK  47 generated file(s) up to date" in format_build_result(clean)

    index_path = root / "ideas" / "README.md"
    m01_readme = root / "ideas" / "M01_synthetic-idea-01" / "README.md"
    m01_before = m01_readme.read_text(encoding="utf-8")
    index_path.write_text(index_path.read_text(encoding="utf-8") + "stale edit\n", encoding="utf-8")
    stale = check_repo(root)
    assert not stale.ok
    assert stale.stale == ["ideas/README.md"]
    assert stale.missing == []
    assert len(stale.unchanged) == 46
    assert "STALE ideas/README.md" in format_build_result(stale, verbose=True)
    assert index_path.read_text(encoding="utf-8").endswith("stale edit\n")
    assert m01_readme.read_text(encoding="utf-8") == m01_before

    repaired = build_repo(root)
    assert repaired.ok
    assert repaired.written == ["ideas/README.md"]
    assert check_repo(root).ok

    section_path = root / "ideas" / "M01_synthetic-idea-01" / "section.yaml"
    section = yaml.safe_load(section_path.read_text(encoding="utf-8"))
    section["thesis"] = "A revised thesis for synthetic idea 01 with enough words."
    section["active_inference"]["policy_reading"] = (
        "A revised synthetic policy reading for idea 01 that is comfortably long enough to pass."
    )
    section_path.write_text(yaml.safe_dump(section, sort_keys=False, allow_unicode=True), encoding="utf-8")
    stale_after_edit = check_repo(root)
    assert not stale_after_edit.ok
    assert stale_after_edit.stale == ["ideas/M01_synthetic-idea-01/README.md"]
    assert "A revised thesis" not in m01_readme.read_text(encoding="utf-8")
    rebuilt = build_repo(root)
    assert rebuilt.ok
    assert rebuilt.written == ["ideas/M01_synthetic-idea-01/README.md"]
    assert "A revised thesis for synthetic idea 01 with enough words." in m01_readme.read_text(encoding="utf-8")
    assert "A revised synthetic policy reading" in m01_readme.read_text(encoding="utf-8")
    assert check_repo(root).ok

    # A refreshed active-inference file changes the rendered diagnostics but not sections.
    active_path = root / "evidence" / "active_inference" / "M01.json"
    active = json.loads(active_path.read_text(encoding="utf-8"))
    active["metrics"]["distinct_actions"] = 2
    active["metrics"]["action_counts"] = [6, 6, 0]
    active["metrics"]["max_action_share"] = 0.5
    active["metrics"]["action_entropy_normalized"] = math.log(2) / math.log(3)
    active["metrics"]["checks"]["distinct_actions"] = True
    active["thresholds_passed"] = True
    active_path.write_text(json.dumps(active, indent=2) + "\n", encoding="utf-8")
    stale_evidence = check_repo(root)
    assert not stale_evidence.ok
    assert stale_evidence.stale == ["ideas/M01_synthetic-idea-01/README.md"]
    rebuilt_evidence = build_repo(root)
    assert rebuilt_evidence.ok
    assert "u0 Action 0 = 6; u1 Action 1 = 6; u2 Action 2 = 0" in m01_readme.read_text(encoding="utf-8")
    assert "distinct-actions descriptive = 2/3" in m01_readme.read_text(encoding="utf-8")
    assert check_repo(root).ok

    # A refreshed worked-example file changes the t=0 table.
    worked_path = root / "evidence" / "worked_examples" / "M01.json"
    worked = json.loads(worked_path.read_text(encoding="utf-8"))
    worked["t0"]["actions"][1]["expected_utility"] = 0.999
    worked["t0"]["actions"][1]["neg_efe"] = 0.999 + worked["t0"]["actions"][1]["info_gain"]
    worked_path.write_text(json.dumps(worked, indent=2) + "\n", encoding="utf-8")
    stale_worked = check_repo(root)
    assert not stale_worked.ok
    assert stale_worked.stale == ["ideas/M01_synthetic-idea-01/README.md"]
    rebuilt_worked = build_repo(root)
    assert rebuilt_worked.ok
    assert "+0.999" in m01_readme.read_text(encoding="utf-8")
    assert check_repo(root).ok

    # A refreshed state-contingency file changes both the idea README and the index.
    state_path = root / "evidence" / "state_contingency_summary.json"
    state_contingency = json.loads(state_path.read_text(encoding="utf-8"))
    state_contingency["models"]["M01"]["optimal_action_counts"] = [90, 80, 61]
    state_contingency["models"]["M01"]["optimal_action_fractions"] = [
        90 / 231,
        80 / 231,
        61 / 231,
    ]
    state_path.write_text(json.dumps(state_contingency, indent=2) + "\n", encoding="utf-8")
    stale_state = check_repo(root)
    assert not stale_state.ok
    assert stale_state.stale == ["ideas/M01_synthetic-idea-01/README.md"]
    rebuilt_state = build_repo(root)
    assert rebuilt_state.ok
    assert "| Policy-argmax grid points (of 231) | 90 (39.0%) | 80 (34.6%) | 61 (26.4%) |" in m01_readme.read_text(encoding="utf-8")
    assert check_repo(root).ok

    m46_readme = root / "ideas" / "M46_synthetic-idea-46" / "README.md"
    m46_readme.unlink()
    missing = check_repo(root)
    assert not missing.ok
    assert missing.missing == ["ideas/M46_synthetic-idea-46/README.md"]
    assert missing.stale == []
    assert "MISSING ideas/M46_synthetic-idea-46/README.md" in format_build_result(missing, verbose=True)
    assert not m46_readme.exists()
    rebuilt_missing = build_repo(root)
    assert rebuilt_missing.ok
    assert rebuilt_missing.written == ["ideas/M46_synthetic-idea-46/README.md"]
    assert m46_readme.exists()


def test_refuses_to_overwrite_non_generated_readme(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    _write_complete_fixture(root)
    target = root / "ideas" / "M01_synthetic-idea-01" / "README.md"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("# hand-written readme\n", encoding="utf-8")

    result = build_repo(root)
    assert not result.ok
    assert result.written == []
    assert any("refusing to overwrite non-generated file" in error for error in result.errors)
    assert "ideas/M01_synthetic-idea-01/README.md" in result.errors[0]
    assert target.read_text(encoding="utf-8") == "# hand-written readme\n"
    assert not (root / "ideas" / "README.md").exists()

    checked = check_repo(root)
    assert not checked.ok
    assert any("refusing to overwrite non-generated file" in error for error in checked.errors)
    assert not (root / "ideas" / "README.md").exists()

    target.write_text(GENERATED_MARKER + "\nold generated content\n", encoding="utf-8")
    rebuilt = build_repo(root)
    assert rebuilt.ok, rebuilt.errors
    assert len(rebuilt.written) == 47
    assert "ideas/README.md" in rebuilt.written
    assert "ideas/M01_synthetic-idea-01/README.md" in rebuilt.written
    assert "## Metadata" in target.read_text(encoding="utf-8")
    assert check_repo(root).ok

    target.write_text(GENERATED_MARKER + "\nstale generated content\n", encoding="utf-8")
    stale_generated = build_repo(root)
    assert stale_generated.ok, stale_generated.errors
    assert stale_generated.written == ["ideas/M01_synthetic-idea-01/README.md"]
    assert check_repo(root).ok


def test_cli_wrapper_check_build_and_errors(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    ideas = _write_corpus(root)
    _write_section(root, _opt(1, ideas), _make_section(1))
    for number in range(2, 47):
        _write_section(root, _opt(number, ideas), _make_section(number, thesis="TODO: pending"))
    script = REPO_ROOT / "scripts" / "build_repo.py"

    def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(script), "--root", str(root), *args],
            capture_output=True,
            text=True,
            check=False,
        )

    help_run = run_cli("--help")
    assert help_run.returncode == 0
    assert "--check" in help_run.stdout and "--only-existing" in help_run.stdout

    fresh_check = run_cli("--check", "--only-existing", "--verbose")
    assert fresh_check.returncode != 0
    assert "MISSING ideas/README.md" in fresh_check.stdout
    assert "FAIL" in fresh_check.stdout
    assert not (root / "ideas" / "README.md").exists()

    built = run_cli("--only-existing", "--verbose")
    assert built.returncode == 0
    assert "WARNING: --only-existing" in built.stdout
    assert "WROTE ideas/README.md" in built.stdout
    assert "WROTE ideas/M01_synthetic-idea-01/README.md" in built.stdout
    assert (root / "ideas" / "README.md").exists()

    ok_check = run_cli("--check", "--only-existing", "--verbose")
    assert ok_check.returncode == 0
    assert "OK  2 generated file(s) up to date" in ok_check.stdout
    assert "OK ideas/README.md" in ok_check.stdout

    default_check = run_cli("--check", "--verbose")
    assert default_check.returncode != 0
    assert "ERROR:" in default_check.stdout
    assert "45 of 46 idea sections are missing or incomplete" in default_check.stdout
    assert "FAIL" in default_check.stdout

    (root / "ideas" / "README.md").write_text(
        (root / "ideas" / "README.md").read_text(encoding="utf-8") + "drift\n", encoding="utf-8"
    )
    stale_check = run_cli("--check", "--only-existing", "--verbose")
    assert stale_check.returncode != 0
    assert "STALE ideas/README.md" in stale_check.stdout

    empty_root = tmp_path / "empty"
    empty_root.mkdir()
    missing_corpus = subprocess.run(
        [sys.executable, str(script), "--root", str(empty_root)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert missing_corpus.returncode != 0
    assert "ERROR: missing corpus file" in missing_corpus.stdout


def test_real_repository_check_passes_and_v3_content_is_present() -> None:
    """The committed 47 generated READMEs must match a fresh render."""
    result = check_repo(REPO_ROOT)
    assert result.ok, (result.stale[:3], result.missing[:3], result.errors)
    assert result.warnings == []
    assert len(result.unchanged) == 47

    active = load_active_inference_evidence(REPO_ROOT)
    assert active.warnings == ()
    assert active.refined is not None and active.refined["label"] == "v2_refined"
    assert active.baseline is not None and active.baseline["label"] == "v1_baseline"
    assert len(active.models) == 46

    v3 = load_v3_evidence(REPO_ROOT)
    assert v3.errors == ()
    assert v3.warnings == ()
    assert v3.robustness is not None
    assert v3.state_contingency is not None
    assert v3.normalized_metrics is not None
    assert v3.worked_summary is not None
    assert v3.interop is not None
    assert v3.interop_sensitivity is not None
    assert len(v3.models) == 46
    assert all(model.matrices is not None for model in v3.models.values())
    assert all(model.worked_example is not None for model in v3.models.values())

    m01 = (REPO_ROOT / "ideas" / "M01_cost-down-everything" / "README.md").read_text(encoding="utf-8")
    for fragment in (
        "**Generated file (v6 catalog).**",
        "\\text{(M01.1)}",
        "\\text{(M01.5)}",
        "Worked two-step example (t = 0 policy, t = 1 belief update)",
        "Recorded design criteria (seed 0): behavioral criterion met",
        "Meets recorded criteria on 5/5 seeds",
        "State contingency (belief-simplex grid)",
        "Scale-free payoff",
        "Scholarship and modeling rationale",
        "[vector PDF](../../manuscript/figures/models_pdf/M01.pdf)",
    ):
        assert fragment in m01, fragment
    assert "4/4 independent quality gates" not in m01
    assert "PASS (4 of 4 checks)" not in m01

    m20 = (REPO_ROOT / "ideas" / "M20_ai-mathematical-modeling" / "README.md").read_text(encoding="utf-8")
    assert "| Action counts (seed 0) | u0 Hand-formulate from experience = 4; u1 AI-generate alternatives = 3; u2 Stress-test against problem = 3 |" in m20
    assert "unused in seed 0: none" in m20

    index = (REPO_ROOT / "ideas" / "README.md").read_text(encoding="utf-8")
    for fragment in (
        "## V3 at a glance",
        "Meets recorded criteria on 46/46 models across every seed",
        "230/230 model-seeds passed",
        "Seed-0 action+observation traces number 46 distinct across 46 models",
        "minimum `max(|\u0394A|,|\u0394B|) = 0.17`",
        "| `baseline` | 184/184 | 46/46 |",
        "| `c_scale_0.5` | 181/184 | 43/46 |",
        "| `c_scale_1.5` | 184/184 | 46/46 |",
        "| `b_mix_uniform_0.2` | 183/184 | 45/46 |",
        "| `a_mix_uniform_0.2` | 179/184 | 41/46 |",
        "| Grid-optimal actions per model | 0 / 15 / 24 / 7 |",
        "| Models with an unexercised grid-optimal action | 10 (M01, M03\u2013M05, M08, M26, M29, M41, M43, M46) |",
        "M20 exercises all available actions at seed 0 in this evidence",
        "coverage 46/46 models",
        "| `default` | 24 | 0\u20137 | 0.1066 |",
        "committed_default_matches = yes",
        "Maximum absolute neg-EFE error against PyMDP float32 output = 4.07e-07",
        "maximum absolute policy-posterior probability error = 1.26e-06",
        "[`docs/red_team_models.md`](../docs/red_team_models.md)",
        "[`docs/red_team_science.md`](../docs/red_team_science.md)",
        "[`docs/red_team_paper.md`](../docs/red_team_paper.md)",
        "[`docs/red_team_code.md`](../docs/red_team_code.md)",
        "[`docs/formalisms.md`](../docs/formalisms.md)",
        "[`docs/robustness_analysis.md`](../docs/robustness_analysis.md)",
        "[`docs/state_contingency_analysis.md`](../docs/state_contingency_analysis.md)",
        "[`docs/interop_sensitivity.md`](../docs/interop_sensitivity.md)",
        "[`docs/active_inference_metrics.md`](../docs/active_inference_metrics.md)",
        "[`docs/visualization.md`](../docs/visualization.md)",
        "### Baseline v1 \u2192 v3 seed-0 tradeoffs and scale-free metrics",
        "| 1 | [M01](M01_cost-down-everything/README.md) | Cost-Down Learning Curve |",
        "| 1 | [M01](M01_cost-down-everything/README.md) | 0 / 9 / 2 / 1 | 3 / 4 | 5/5 | 4 / 4 | met |",
    ):
        assert fragment in index, fragment
    assert "4/4 independent quality gates" not in index
    assert "**PASS**" not in index
