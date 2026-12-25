"""Hermetic tests for the deterministic catalog/README generator."""

from __future__ import annotations

import copy
import json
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
        "schema_version": "1.0",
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
        "gnn_model": {
            "name": _model_name(number),
            "model_class": "categorical_pomdp_3x3x3",
            "decision_maker": f"Synthetic decision maker for idea {number:02d}.",
            "hidden_states": [
                {
                    "index": index,
                    "name": f"Hidden state {index}",
                    "meaning": f"Meaning of hidden state {index} for idea {number:02d}.",
                }
                for index in range(3)
            ],
            "observations": [
                {
                    "index": index,
                    "name": f"Observation {index}",
                    "meaning": f"Meaning of observation {index} for idea {number:02d}.",
                }
                for index in range(3)
            ],
            "actions": [
                {
                    "index": index,
                    "name": f"Action {index}",
                    "meaning": f"Meaning of action {index} for idea {number:02d}.",
                }
                for index in range(3)
            ],
            "preference": f"Preference ordering over observations for idea {number:02d}.",
            "dynamics": f"Dynamics description for idea {number:02d} with enough detail.",
            "prior": f"Prior description for idea {number:02d}.",
            "key_tradeoff": f"Key tradeoff description for idea {number:02d}.",
            "horizon": 12,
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


def _make_metrics(number: int, distinct: int, passed: bool) -> dict:
    counts = {1: [12, 0, 0], 2: [6, 6, 0], 3: [4, 4, 4]}[distinct]
    checks = {
        "distinct_actions": passed,
        "max_action_share": True,
        "preference_gain": True,
        "efe_recomputed": True,
    }
    return {
        "timesteps": 12,
        "action_counts": counts,
        "distinct_actions": distinct,
        "max_action_share": max(counts) / 12,
        "action_entropy_normalized": {1: 0.0, 2: 0.6931471805599453, 3: 1.0}[distinct],
        "preference_gain": 0.25 + number / 1000,
        "mean_chosen_expected_utility": number / 100,
        "mean_chosen_info_gain": 0.2 + number / 1000,
        "policy_entropy_normalized_mean": 0.3,
        "belief_entropy_initial": 0.2,
        "belief_entropy_final": 0.1,
        "belief_entropy_reduction": 0.1,
        "efe_recomputation_max_abs_error": 1.25e-07,
        "checks": checks,
        "thresholds_passed": all(checks.values()),
        "gamma": 16.0,
    }


def _make_active_model(number: int, distinct: int, passed: bool) -> dict:
    meta = _make_meta(number)
    metrics = _make_metrics(number, distinct, passed)
    return {
        "schema_version": "1.0",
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
        baseline_active = _make_active_model(number, 1 if number % 2 else 2, number % 7 == 0)
        baseline[code] = _compact(baseline_active)
    refined_summary = _build_summary("v2_refined", refined)
    baseline_summary = _build_summary("v1_baseline", baseline)
    (evidence_dir / "active_inference_summary.json").write_text(
        json.dumps(refined_summary, indent=2) + "\n", encoding="utf-8"
    )
    (evidence_dir / "baseline_v1_active_inference.json").write_text(
        json.dumps(baseline_summary, indent=2) + "\n", encoding="utf-8"
    )
    return refined_summary, baseline_summary


def _write_figures(root: Path, numbers: range | list[int] = range(1, 47)) -> None:
    model_dir = root / "manuscript" / "figures" / "models"
    model_dir.mkdir(parents=True, exist_ok=True)
    for number in numbers:
        (model_dir / f"M{number:02d}.png").write_bytes(b"synthetic png")
    figures = root / "manuscript" / "figures"
    for name in SUMMARY_FIGURES:
        (figures / name).write_bytes(b"synthetic png")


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


def test_render_idea_readme_is_deterministic_and_complete() -> None:
    section = _make_section(1)
    first = render_idea_readme(section)
    second = render_idea_readme(copy.deepcopy(section))
    assert first == second
    assert first.startswith(GENERATED_MARKER)
    assert first.endswith("\n")

    expected_fragments = [
        "# M01 \u2014 Synthetic idea 01",
        "**Generated file (v2 catalog).**",
        "[Active inference metrics](../../docs/active_inference_metrics.md)",
        "[Visualization](../../docs/visualization.md)",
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
        "![Model 1 (M01) \u2014 Synthetic Model 01](../../manuscript/figures/models/M01.png)",
        "[Figure file](../../manuscript/figures/models/M01.png)",
        "## Active inference reading",
        "### Inference problem",
        "cannot observe its hidden state directly",
        "### Epistemic value",
        "resolve uncertainty about the hidden state",
        "### Pragmatic value",
        "rewards observations that signal progress",
        "### Policy reading",
        "switch actions as beliefs change",
        "## Idea and request",
        "### Thesis",
        "Thesis for synthetic idea 01 stated in enough words.",
        "### Request or prediction",
        "Request or prediction for synthetic idea 01 with enough detail.",
        "### Source excerpt",
        "> Verbatim synthetic source sentence for idea 01.",
        "### Mechanism",
        "1. First synthetic causal step for idea 01 with adequate detail.",
        "### Bottleneck",
        "Synthetic bottleneck for idea 01 described in enough words.",
        "## GNN model",
        "[`model.gnn.md`](model.gnn.md)",
        "`A`, `B`, `C`, `D`, `E`",
        "- **Decision maker:** Synthetic decision maker for idea 01.",
        "- **Preference (`C`):** Preference ordering over observations for idea 01.",
        "- **Dynamics (`B`):** Dynamics description for idea 01 with enough detail.",
        "- **Prior (`D`):** Prior description for idea 01.",
        "- **Key tradeoff:** Key tradeoff description for idea 01.",
        "- **Horizon:** 12 steps",
        "### Hidden states (`s`)",
        "| 0 | Hidden state 0 | Meaning of hidden state 0 for idea 01. |",
        "### Observations (`o`)",
        "### Actions (`u`)",
        "## Interoperability",
        "### Consumes",
        "| `upstream_signal` | `state` | Upstream signal consumed by idea 01. |",
        "### Exposes",
        "| `downstream_signal` | `option` | Downstream signal exposed by idea 01. |",
        "## Evaluation signals",
        "- **Success signal:** Success signal for synthetic idea 01 if tested.",
        "- **Failure signal:** Failure signal for synthetic idea 01 if tested.",
        "  - Metric A for idea 01",
        "## Assumptions and limits",
        "- Coarse 3x3x3 synthetic illustration for idea 01, not an empirical forecast.",
        "## Active inference evidence (v2)",
        "No per-model active-inference analysis file",
        "## Evidence",
        "- Evidence guide: `evidence/README.md`",
        "- Extracted GNN matrices: `evidence/models/M01/extracted.json`",
        "- Active-inference analysis: `evidence/active_inference/M01.json`",
        "copied from the committed analysis files",
    ]
    for fragment in expected_fragments:
        assert fragment in first, fragment

    incomplete = copy.deepcopy(section)
    incomplete["thesis"] = "TODO"
    with pytest.raises(CatalogError):
        render_idea_readme(incomplete)


def test_render_idea_readme_includes_evidence_baseline_and_figure_note() -> None:
    section = _make_section(31)
    active = _make_active_model(31, 2, True)
    baseline = _compact(_make_active_model(31, 1, False))
    thresholds = {
        "min_distinct_actions": 2,
        "max_single_action_share": 0.8,
        "min_preference_gain_exclusive": 0.0,
        "max_efe_recomputation_error": 0.01,
    }

    text = render_idea_readme(
        section,
        active_inference=active,
        baseline_model=baseline,
        thresholds=thresholds,
        figure_available=False,
    )
    assert render_idea_readme(
        section,
        active_inference=active,
        baseline_model=baseline,
        thresholds=thresholds,
        figure_available=False,
    ) == text

    assert "![Model 31" not in text
    assert "is not built in this" in text
    assert "scripts/build_visualizations.py" in text
    assert "## Active inference evidence (v2)" in text
    assert "| Distinct actions (of 3) | 2 of 3 |" in text
    assert "| Action counts (u0 / u1 / u2) | 6 / 6 / 0 |" in text
    assert "| Normalized action entropy | 0.693 |" in text
    assert "| Max single-action share | 0.500 |" in text
    assert "| Mean chosen expected utility (EU) | 0.310 |" in text
    assert "| Mean chosen information gain (IG) | 0.231 |" in text
    assert "| Policy entropy (normalized mean) | 0.300 |" in text
    assert "| Belief entropy, initial \u2192 final | 0.200 \u2192 0.100 (reduction +0.100) |" in text
    assert "| EFE recomputation max abs error | 1.25e-07 |" in text
    assert "**PASS** (4 of 4 checks)" in text
    assert "distinct actions >= 2: pass" in text
    assert "max action share <= 0.8: pass" in text
    assert "preference gain > 0: pass" in text
    assert "EFE recomputation <= 0.01: pass" in text
    assert (
        "Baseline contrast: v1 baseline: 1 distinct action, gates FAIL \u2192 "
        "v2: 2 distinct actions, gates PASS."
    ) in text
    assert "`evidence/models/M31/extracted.json`" in text
    assert "`evidence/models/M31/simulation.json`" in text
    assert "](../../evidence/active_inference/M31.json)" in text
    assert "fig_active_inference_dashboard.png" in text


def test_render_idea_readme_omits_evidence_and_baseline_when_missing() -> None:
    text = render_idea_readme(_make_section(2))
    assert "| Distinct actions (of 3) |" not in text
    assert "Baseline contrast" not in text
    assert "No per-model active-inference analysis file" in text
    assert "`evidence/active_inference/M02.json`" in text


def test_markdown_tables_escape_pipes_and_collapse_newlines(tmp_path: Path) -> None:
    section = _make_section(
        1,
        title="Pipe | title\nsecond line",
        contributors=["A | B", "C\nD"],
        contributor_team="Team | One",
    )
    section["source"]["heading"] = "Heading | with pipe"
    section["gnn_model"]["hidden_states"][0]["name"] = "State | zero\nvariant"
    section["gnn_model"]["hidden_states"][0]["meaning"] = "Meaning | pipe\nwrapped"
    section["interoperability"]["consumes"][0]["description"] = "Upstream | signal\nsplit"
    section["interoperability"]["exposes"][0]["port"] = "down|stream"

    text = render_idea_readme(section)
    assert "State | zero" not in text
    assert "Team | One" not in text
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
    assert len(hidden_cells) == 3
    assert hidden_cells == ["0", "State \\| zero variant", "Meaning \\| pipe wrapped"]

    port_row = next(line for line in text.splitlines() if "Upstream \\| signal split" in line)
    port_cells = _split_row(port_row)
    assert len(port_cells) == 3
    assert port_cells[0] == "`upstream_signal`"
    assert port_cells[2] == "Upstream \\| signal split"

    expose_row = next(line for line in text.splitlines() if "down\\|stream" in line)
    expose_cells = _split_row(expose_row)
    assert len(expose_cells) == 3
    assert expose_cells[0] == "`down\\|stream`"

    # The index table escapes corpus metadata and active-inference cells too.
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
    row1 = _split_row(
        next(line for line in index.splitlines() if line.startswith("| 1 | ") and "M01_synthetic-idea-01" in line)
    )
    assert len(row1) == 10
    assert row1[1] == "[M01](M01_synthetic-idea-01/README.md)"
    assert row1[2] == "Model \\| Name"
    assert row1[3] == "Pipe \\| title wrapped"
    assert row1[5] == "Team \\| One"
    assert row1[7] == "3 / 3"
    assert row1[8] == "PASS"
    row3 = _split_row(
        next(line for line in index.splitlines() if line.startswith("| 3 | ") and "M03_synthetic-idea-03" in line)
    )
    assert len(row3) == 10
    assert row3[4] == "One \\| Two, Three"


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
    assert len(skip_warnings) == 1
    assert "skipping 45 idea(s)" in skip_warnings[0]
    assert "M02" in skip_warnings[0] and "M46" in skip_warnings[0]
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
    assert len(skip_warnings) == 1
    assert "skipping 45 idea(s)" in skip_warnings[0]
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
    # No evidence or figures in this fixture: the index says so instead of inventing values.
    assert "Active Inference summaries are not present in this" in index
    assert "| Distinct / 3 |" in index
    readme = (root / "ideas" / "M01_cost-down-everything" / "README.md").read_text(encoding="utf-8")
    assert "is not built in this" in readme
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
    # and the committed summaries.
    ideas = catalog.load_corpus_ideas(root_a)
    state = catalog.load_state(root_a)
    evidence = load_active_inference_evidence(root_a)
    assert render_ideas_index(
        ideas, state.sections, refined=evidence.refined, baseline=evidence.baseline
    ) == index


def test_index_renders_glance_figures_and_v2_columns(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    _write_complete_fixture(root)
    result = build_repo(root)
    assert result.ok, result.errors
    index = (root / "ideas" / "README.md").read_text(encoding="utf-8")

    assert "## Active inference at a glance" in index
    assert "| Models evaluated | 46 | 46 |" in index
    assert "| Gates passed | 6 | 46 |" in index
    assert "| Distinct actions 1 / 2 / 3 | 23 / 23 / 0 | 0 / 23 / 23 |" in index
    assert "| Mean normalized action entropy |" in index
    assert "| Mean max single-action share |" in index
    assert "| Mean preference gain |" in index
    assert "| Mean chosen expected utility (EU) |" in index
    assert "| Mean chosen information gain (IG) |" in index
    assert "| Mean belief entropy reduction (initial - final) |" in index
    assert "| Max EFE recomputation error | 1.25e-07 | 1.25e-07 |" in index
    assert "not empirical validation" in index

    assert "[![Corpus map" in index
    assert "(../manuscript/figures/fig_corpus_map.png)" in index
    assert "[![Active inference dashboard" in index
    assert "(../manuscript/figures/fig_active_inference_dashboard.png)" in index
    assert "[![Interoperability chains" in index
    assert "(../manuscript/figures/fig_interop_chains.png)" in index
    assert "[`docs/active_inference_metrics.md`](../docs/active_inference_metrics.md)" in index
    assert "[`docs/visualization.md`](../docs/visualization.md)" in index

    header = next(line for line in index.splitlines() if line.startswith("| # | Code |"))
    assert _split_row(header) == [
        "#",
        "Code",
        "GNN model name",
        "Big Idea title",
        "Contributors",
        "Team",
        "Section",
        "Distinct / 3",
        "Gates",
        "Files",
    ]
    row1 = _split_row(next(line for line in index.splitlines() if line.startswith("| 1 | [M01]")))
    assert row1[7] == "3 / 3"
    assert row1[8] == "PASS"
    row2 = _split_row(next(line for line in index.splitlines() if line.startswith("| 2 | [M02]")))
    assert row2[7] == "2 / 3"
    assert row2[8] == "PASS"

    m01 = (root / "ideas" / "M01_synthetic-idea-01" / "README.md").read_text(encoding="utf-8")
    assert "![Model 1 (M01) \u2014 Synthetic Model 01](../../manuscript/figures/models/M01.png)" in m01
    assert "| Distinct actions (of 3) | 3 of 3 |" in m01
    assert "## Active inference reading" in m01


def test_index_reports_negative_belief_entropy_reduction_honestly(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    ideas = _write_corpus(root)
    _write_evidence(root, ideas)
    evidence = load_active_inference_evidence(root)
    refined = copy.deepcopy(evidence.refined)
    assert refined is not None
    refined["counts"]["mean_belief_entropy_reduction"] = -0.023191457407084594
    index = render_ideas_index(
        ideas,
        {},
        refined=refined,
        baseline=evidence.baseline,
    )
    assert "| Mean belief entropy reduction (initial - final) |" in index
    assert "| -0.023 |" in index


def test_index_without_evidence_omits_glance_but_keeps_columns(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    _write_complete_fixture(root, evidence=False, figures=False)
    result = build_repo(root)
    assert result.ok, result.errors
    assert any("no active-inference evidence" in warning for warning in result.warnings)
    index = (root / "ideas" / "README.md").read_text(encoding="utf-8")
    assert "## Active inference at a glance" in index
    assert "Active Inference summaries are not present in this" in index
    assert "| Distinct actions 1 / 2 / 3 |" not in index
    assert "| Distinct / 3 |" in index
    row1 = _split_row(next(line for line in index.splitlines() if line.startswith("| 1 | [M01]")))
    assert row1[7] == "\u2014"
    assert row1[8] == "\u2014"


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

    # A refreshed evidence file changes the rendered diagnostics but not the sections.
    active_path = root / "evidence" / "active_inference" / "M01.json"
    active = json.loads(active_path.read_text(encoding="utf-8"))
    active["metrics"]["distinct_actions"] = 1
    active["metrics"]["action_counts"] = [12, 0, 0]
    active["metrics"]["checks"]["distinct_actions"] = False
    active["thresholds_passed"] = False
    active_path.write_text(json.dumps(active, indent=2) + "\n", encoding="utf-8")
    stale_evidence = check_repo(root)
    assert not stale_evidence.ok
    assert stale_evidence.stale == ["ideas/M01_synthetic-idea-01/README.md"]
    rebuilt_evidence = build_repo(root)
    assert rebuilt_evidence.ok
    assert "| Distinct actions (of 3) | 1 of 3 |" in m01_readme.read_text(encoding="utf-8")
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


def test_real_repository_check_passes() -> None:
    """The committed 47 generated READMEs must match a fresh render."""
    result = check_repo(REPO_ROOT)
    assert result.ok, (result.stale[:3], result.missing[:3], result.errors)
    assert result.warnings == []
    assert len(result.unchanged) == 47

    evidence = load_active_inference_evidence(REPO_ROOT)
    assert evidence.warnings == ()
    assert evidence.refined is not None and evidence.refined["label"] == "v2_refined"
    assert evidence.baseline is not None and evidence.baseline["label"] == "v1_baseline"
    assert len(evidence.models) == 46
