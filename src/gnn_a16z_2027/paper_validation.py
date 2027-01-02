"""Input validation helpers for the gnn-a16z-2027 paper builder.

Shared with :mod:`gnn_a16z_2027.paper`, which re-exports every
function under its original name. Import the builder at call time so either
module can be loaded first.
"""

from __future__ import annotations

import math
from typing import Any

from .active_inference import validate_matrices


def _section_errors(
    section: Any,
    idea: dict[str, Any],
    validator: Any | None,
    rel_path: str,
) -> list[str]:
    from . import paper

    errs: list[str] = []
    if not isinstance(section, dict):
        return [f"{rel_path}: section.yaml is not a mapping"]
    if validator is not None:
        schema_errors = sorted(validator.iter_errors(section), key=lambda e: list(e.path))
        for err in schema_errors[:12]:
            loc = ".".join(str(x) for x in err.path) or "$"
            errs.append(f"{rel_path}: schema {loc}: {err.message}")
        if len(schema_errors) > 12:
            errs.append(f"{rel_path}: ... and {len(schema_errors) - 12} more schema errors")
    todo_hits = paper._find_placeholders(section)
    if todo_hits:
        errs.append(f"{rel_path}: {len(todo_hits)} placeholder(s) remain (e.g. {todo_hits[0]})")

    pairs = [
        ("code", "code"),
        ("number", "number"),
        ("slug", "slug"),
        ("part", "part"),
        ("part_title", "part_title"),
        ("section", "section"),
        ("title", "title"),
        ("contributors", "contributors"),
        ("contributor_team", "contributor_team"),
    ]
    for sk, ck in pairs:
        if section.get(sk) != idea.get(ck):
            errs.append(f"{rel_path}: section.{sk} does not match corpus {ck}")
    if "call_to_builders" in section and section.get("call_to_builders") != idea.get("call_to_builders"):
        errs.append(f"{rel_path}: section.call_to_builders does not match corpus")

    src = section.get("source") if isinstance(section.get("source"), dict) else {}
    if src.get("url") != idea.get("source_url"):
        errs.append(f"{rel_path}: source.url does not match corpus")
    if src.get("anchor") != idea.get("source_anchor"):
        errs.append(f"{rel_path}: source.anchor does not match corpus")
    if src.get("heading") != idea.get("source_heading"):
        errs.append(f"{rel_path}: source.heading does not match corpus")
    excerpt = paper._norm_ws(src.get("excerpt", "")) if isinstance(src, dict) else ""
    if excerpt and not paper.TODO_RE.search(excerpt):
        paras = [paper._norm_ws(p) for p in idea.get("paragraphs", [])]
        if not any(excerpt in p for p in paras):
            errs.append(f"{rel_path}: source.excerpt is not a verbatim substring of a source paragraph")

    active = section.get("active_inference")
    if not isinstance(active, dict):
        errs.append(f"{rel_path}: required 'active_inference' reading is missing")
    else:
        for key in ("inference_problem", "epistemic_value", "pragmatic_value", "policy_reading"):
            value = active.get(key)
            if not isinstance(value, str) or not value.strip():
                errs.append(f"{rel_path}: active_inference.{key} must be a non-empty string")

    model = section.get("gnn_model") if isinstance(section.get("gnn_model"), dict) else {}
    if model.get("name") != idea.get("planned_model_name"):
        errs.append(f"{rel_path}: gnn_model.name does not match frozen planned_model_name")
    if model.get("model_class") not in (None, "factored_categorical_pomdp"):
        errs.append(f"{rel_path}: gnn_model.model_class must be factored_categorical_pomdp")
    for key in ("hidden_states", "observations", "actions"):
        items = model.get(key)
        if isinstance(items, list):
            indices = [x.get("index") for x in items if isinstance(x, dict)]
            if indices != list(range(len(items))):
                errs.append(f"{rel_path}: gnn_model.{key} indices must be 0..{len(items) - 1} in order")
    custom_elements = model.get("custom_elements")
    if not isinstance(custom_elements, list) or not (4 <= len(custom_elements) <= 8):
        errs.append(f"{rel_path}: gnn_model.custom_elements must contain 4-8 entries")
    horizon = model.get("horizon")
    if not isinstance(horizon, int) or isinstance(horizon, bool) or not 5 <= horizon <= 40:
        errs.append(f"{rel_path}: gnn_model.horizon must be an integer in 5..40")
    return errs


def _check_number_or_int(value: Any, errs: list[str], label: str) -> None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        errs.append(f"{label} must be numeric")
    elif not math.isfinite(float(value)):
        errs.append(f"{label} must be finite")


def _check_int_list(value: Any, length: int, errs: list[str], label: str, *, nonnegative: bool = False) -> None:
    if not (
        isinstance(value, list)
        and len(value) == length
        and all(isinstance(x, int) and not isinstance(x, bool) for x in value)
    ):
        errs.append(f"{label} must be a list of {length} integers")
    elif nonnegative and any(x < 0 for x in value):
        errs.append(f"{label} must contain nonnegative integers")


def _check_int_list_range(
    value: Any,
    errs: list[str],
    label: str,
    *,
    min_len: int = 2,
    max_len: int = 4,
    nonnegative: bool = True,
) -> None:
    if not (
        isinstance(value, list)
        and min_len <= len(value) <= max_len
        and all(isinstance(x, int) and not isinstance(x, bool) for x in value)
    ):
        errs.append(f"{label} must be a list of {min_len}-{max_len} integers")
    elif nonnegative and any(x < 0 for x in value):
        errs.append(f"{label} must contain nonnegative integers")


def _check_prob_vector(value: Any, length: int, errs: list[str], label: str, *, tol: float = 1e-3) -> None:
    from . import paper

    if not (isinstance(value, list) and len(value) == length):
        errs.append(f"{label} must be a list of {length} numbers")
        return
    nums = [paper._as_float(x) for x in value]
    if any(x is None for x in nums):
        errs.append(f"{label} must contain finite numbers")
        return
    assert all(x is not None for x in nums)
    if any(x < -tol for x in nums):
        errs.append(f"{label} must be nonnegative")
    if abs(sum(nums) - 1.0) > 1e-2:
        errs.append(f"{label} must sum to 1 (got {sum(nums):.6g})")


def _validate_evidence_summary(data: Any, ideas: list[dict[str, Any]]) -> list[str]:
    from . import paper

    prefix = "evidence/summary.json"
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{prefix}: top-level JSON value is not an object"]
    if data.get("schema_version") != "1.0":
        errs.append(f"{prefix}: schema_version must be '1.0' (got {data.get('schema_version')!r})")
    models = data.get("models")
    if not isinstance(models, dict):
        errs.append(f"{prefix}: missing 'models' object")
        return errs
    codes = [idea["code"] for idea in ideas]
    planned = {idea["code"]: idea.get("planned_model_name") for idea in ideas}
    missing = [c for c in codes if c not in models]
    if missing:
        errs.append(f"{prefix}: incomplete models; missing {len(missing)} of {len(codes)} ({paper._compress_codes(missing)})")
    computed = {"models": len([c for c in codes if c in models]), "gnn_valid": 0, "rendered": 0, "executed": 0, "simulated": 0}
    for code in codes:
        entry = models.get(code)
        if not isinstance(entry, dict):
            if code not in missing:
                errs.append(f"{prefix}: models.{code} is not an object")
            continue
        for key in paper.REQUIRED_EVIDENCE_MODEL_KEYS:
            if key not in entry:
                errs.append(f"{prefix}: models.{code} missing required field '{key}'")
        for key in ("gnn_valid", "rendered", "executed", "simulation_success"):
            if key in entry and not isinstance(entry[key], bool):
                errs.append(f"{prefix}: models.{code}.{key} must be a boolean")
        if "num_timesteps" in entry:
            nt = entry["num_timesteps"]
            if not isinstance(nt, int) or isinstance(nt, bool) or nt <= 0:
                errs.append(f"{prefix}: models.{code}.num_timesteps must be a positive integer")
        if "action_counts" in entry:
            _check_int_list_range(entry["action_counts"], errs, f"{prefix}: models.{code}.action_counts", min_len=2, max_len=4)
        if "observation_counts" in entry:
            _check_int_list_range(entry["observation_counts"], errs, f"{prefix}: models.{code}.observation_counts", min_len=2, max_len=16)
        for key in ("mean_variational_free_energy", "mean_neg_efe", "runtime_seconds", "variables", "connections", "parsed_num_states", "parsed_num_observations", "parsed_num_actions"):
            if key in entry:
                _check_number_or_int(entry[key], errs, f"{prefix}: models.{code}.{key}")
        if "model_name" in entry and entry["model_name"] != planned.get(code):
            errs.append(f"{prefix}: models.{code}.model_name does not match frozen planned_model_name")
        computed["gnn_valid"] += int(entry.get("gnn_valid") is True)
        computed["rendered"] += int(entry.get("rendered") is True)
        computed["executed"] += int(entry.get("executed") is True)
        computed["simulated"] += int(entry.get("simulation_success") is True)
    counts = data.get("counts")
    if not isinstance(counts, dict):
        errs.append(f"{prefix}: missing 'counts' object")
    else:
        for key in ("models", "gnn_valid", "rendered", "executed", "simulated"):
            value = counts.get(key)
            if not isinstance(value, int) or isinstance(value, bool):
                errs.append(f"{prefix}: counts.{key} must be an integer")
            elif not missing and value != computed[key]:
                errs.append(f"{prefix}: counts.{key}={value} does not match per-model evidence ({computed[key]})")
    return errs


def _validate_validation_report(data: Any, ideas: list[dict[str, Any]]) -> list[str]:
    from . import paper

    prefix = "evidence/validation.json"
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{prefix}: top-level JSON value is not an object"]
    counts = data.get("counts")
    if not isinstance(counts, dict):
        errs.append(f"{prefix}: missing 'counts' object")
    else:
        for key in ("selected", "passed", "failed"):
            value = counts.get(key)
            if not isinstance(value, int) or isinstance(value, bool) or value < 0:
                errs.append(f"{prefix}: counts.{key} must be a nonnegative integer")
    if counts and isinstance(counts.get("selected"), int) and counts["selected"] != len(ideas):
        errs.append(f"{prefix}: counts.selected={counts['selected']} does not match {len(ideas)} ideas")
    if "gnn_validation_ran" in data and not isinstance(data["gnn_validation_ran"], bool):
        errs.append(f"{prefix}: gnn_validation_ran must be a boolean")
    if "global_errors" in data and not isinstance(data["global_errors"], list):
        errs.append(f"{prefix}: global_errors must be a list")
    ideas_obj = data.get("ideas")
    if ideas_obj is not None:
        if not isinstance(ideas_obj, dict):
            errs.append(f"{prefix}: 'ideas' must be an object")
        else:
            missing = [idea["code"] for idea in ideas if idea["code"] not in ideas_obj]
            if missing:
                errs.append(f"{prefix}: ideas missing {paper._compress_codes(missing)}")
    return errs


def _validate_interop_results(data: Any, ideas: list[dict[str, Any]]) -> list[str]:
    from . import paper

    prefix = "evidence/interop_results.json"
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{prefix}: top-level JSON value is not an object"]
    if data.get("schema_version") != "1.0":
        errs.append(f"{prefix}: schema_version must be '1.0' (got {data.get('schema_version')!r})")
    codes = [idea["code"] for idea in ideas]
    chains = data.get("chains")
    if not isinstance(chains, list) or not chains:
        errs.append(f"{prefix}: 'chains' must be a non-empty list")
        chains = []
    for i, chain in enumerate(chains):
        if not isinstance(chain, dict):
            errs.append(f"{prefix}: chains[{i}] is not an object")
            continue
        cid = chain.get("id", f"index {i}")
        for key in ("id", "title", "kind", "sequence", "mean_response_rate"):
            if key not in chain:
                errs.append(f"{prefix}: chain {cid} missing required field '{key}'")
        if "sequence" in chain and not isinstance(chain["sequence"], list):
            errs.append(f"{prefix}: chain {cid}.sequence must be a list")
        if "mean_response_rate" in chain:
            _check_number_or_int(chain["mean_response_rate"], errs, f"{prefix}: chain {cid}.mean_response_rate")
        if "edges" in chain and not isinstance(chain["edges"], list):
            errs.append(f"{prefix}: chain {cid}.edges must be a list")
    coverage = data.get("coverage")
    if not isinstance(coverage, dict):
        errs.append(f"{prefix}: missing 'coverage' object")
    else:
        expected = coverage.get("models_expected")
        if expected != len(codes):
            errs.append(f"{prefix}: coverage.models_expected={expected!r}, expected {len(codes)}")
        covered = coverage.get("models_covered")
        if isinstance(covered, list):
            missing_cov = [c for c in codes if c not in set(covered)]
            if missing_cov:
                errs.append(f"{prefix}: coverage missing {len(missing_cov)} models ({paper._compress_codes(missing_cov)})")
        else:
            errs.append(f"{prefix}: coverage.models_covered must be a list")
            covered = []
        uncovered = coverage.get("uncovered")
        if not isinstance(uncovered, list) or uncovered:
            errs.append(f"{prefix}: coverage.uncovered must be an empty list (got {uncovered!r})")
        if coverage.get("chains_covering_all") is not True:
            errs.append(f"{prefix}: coverage.chains_covering_all must be true")
    summary = data.get("summary")
    if not isinstance(summary, dict):
        errs.append(f"{prefix}: missing 'summary' object")
    else:
        for key in paper.REQUIRED_INTEROP_SUMMARY_KEYS:
            if key not in summary:
                errs.append(f"{prefix}: summary missing required field '{key}'")
            elif key == "n_chains":
                if not isinstance(summary[key], int) or isinstance(summary[key], bool):
                    errs.append(f"{prefix}: summary.n_chains must be an integer")
                elif chains and summary[key] != len(chains):
                    errs.append(f"{prefix}: summary.n_chains={summary[key]} does not match {len(chains)} chains")
            elif key in ("section_loops", "spanning_loops"):
                if not isinstance(summary[key], int) or isinstance(summary[key], bool):
                    errs.append(f"{prefix}: summary.{key} must be an integer")
            elif key in summary:
                _check_number_or_int(summary[key], errs, f"{prefix}: summary.{key}")
    return errs


def _validate_interop_sensitivity(data: Any) -> list[str]:
    from . import paper

    prefix = "evidence/interop_sensitivity.json"
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{prefix}: top-level JSON value is not an object"]
    if data.get("schema_version") != "1.0":
        errs.append(f"{prefix}: schema_version must be '1.0'")
    conditions = data.get("conditions")
    if not isinstance(conditions, dict):
        errs.append(f"{prefix}: missing 'conditions' object")
        conditions = {}
    for name in paper.REQUIRED_SENSITIVITY_CONDITIONS:
        if name not in conditions:
            errs.append(f"{prefix}: missing condition '{name}'")
            continue
        cond = conditions[name]
        if not isinstance(cond, dict):
            errs.append(f"{prefix}: conditions.{name} must be an object")
            continue
        for key in ("steps", "seeds", "summary", "chains"):
            if key not in cond:
                errs.append(f"{prefix}: conditions.{name} missing '{key}'")
        if "steps" in cond and (not isinstance(cond["steps"], int) or isinstance(cond["steps"], bool)):
            errs.append(f"{prefix}: conditions.{name}.steps must be an integer")
        if "seeds" in cond and not isinstance(cond["seeds"], list):
            errs.append(f"{prefix}: conditions.{name}.seeds must be a list")
        summ = cond.get("summary")
        if not isinstance(summ, dict):
            errs.append(f"{prefix}: conditions.{name}.summary must be an object")
        else:
            for key in ("n_chains", "edges", "coverage_models", "models_expected", "mean_response_rate", "min_edge_response_rate", "max_edge_response_rate", "degenerate_edges"):
                if key not in summ:
                    errs.append(f"{prefix}: conditions.{name}.summary missing '{key}'")
                else:
                    _check_number_or_int(summ[key], errs, f"{prefix}: conditions.{name}.summary.{key}")
    comparison = data.get("comparison")
    if not isinstance(comparison, dict):
        errs.append(f"{prefix}: missing 'comparison' object")
    else:
        for key in ("condition_deltas", "seed_blocks", "horizon_effect"):
            if not isinstance(comparison.get(key), dict):
                errs.append(f"{prefix}: comparison.{key} must be an object")
    validation = data.get("validation")
    if not isinstance(validation, dict):
        errs.append(f"{prefix}: missing 'validation' object")
    elif validation.get("committed_default_matches") is not True:
        errs.append(f"{prefix}: validation.committed_default_matches must be true")
    return errs


def _validate_ai_metrics(entry: Any, *, label: str, errs: list[str]) -> None:
    from . import paper

    if not isinstance(entry, dict):
        errs.append(f"{label}: entry is not an object")
        return
    for key in paper.REQUIRED_AI_MODEL_KEYS:
        if key not in entry:
            errs.append(f"{label}: missing required field '{key}'")
    counts = entry.get("action_counts")
    if "action_counts" in entry:
        _check_int_list_range(counts, errs, f"{label}.action_counts", min_len=2, max_len=4)
    for key in (
        "action_entropy_normalized",
        "max_action_share",
        "mean_chosen_expected_utility",
        "mean_chosen_info_gain",
        "policy_entropy_normalized_mean",
        "belief_entropy_initial",
        "belief_entropy_final",
        "belief_entropy_reduction",
        "preference_gain",
    ):
        if key in entry:
            _check_number_or_int(entry[key], errs, f"{label}.{key}")
    if "efe_recomputation_max_abs_error" in entry and entry["efe_recomputation_max_abs_error"] is not None:
        _check_number_or_int(
            entry["efe_recomputation_max_abs_error"],
            errs,
            f"{label}.efe_recomputation_max_abs_error",
        )
    if "distinct_actions" in entry:
        da = entry["distinct_actions"]
        if not isinstance(da, int) or isinstance(da, bool) or not 0 <= da <= 4:
            errs.append(f"{label}.distinct_actions must be an integer in 0..4")
    if "thresholds_passed" in entry and not isinstance(entry["thresholds_passed"], bool):
        errs.append(f"{label}.thresholds_passed must be a boolean")
    checks = entry.get("checks")
    if "checks" in entry:
        if not isinstance(checks, dict):
            errs.append(f"{label}.checks must be an object")
        else:
            for key in paper.AI_CHECK_KEYS:
                if key not in checks:
                    errs.append(f"{label}.checks missing '{key}'")
                elif not isinstance(checks[key], bool):
                    errs.append(f"{label}.checks.{key} must be a boolean")


def _validate_ai_summary(data: Any, ideas: list[dict[str, Any]], rel_path: str) -> list[str]:
    from . import paper

    prefix = rel_path
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{prefix}: top-level JSON value is not an object"]
    if data.get("schema_version") != "1.0":
        errs.append(f"{prefix}: schema_version must be '1.0' (got {data.get('schema_version')!r})")
    thresholds = data.get("thresholds")
    if not isinstance(thresholds, dict):
        errs.append(f"{prefix}: missing 'thresholds' object")
    else:
        for key in paper.AI_THRESHOLD_KEYS:
            if key not in thresholds:
                errs.append(f"{prefix}: thresholds missing '{key}'")
            else:
                _check_number_or_int(thresholds[key], errs, f"{prefix}: thresholds.{key}")
    counts = data.get("counts")
    if not isinstance(counts, dict):
        errs.append(f"{prefix}: missing 'counts' object")
    else:
        for key in paper.REQUIRED_AI_COUNT_KEYS:
            if key not in counts:
                errs.append(f"{prefix}: counts missing '{key}'")
            else:
                _check_number_or_int(counts[key], errs, f"{prefix}: counts.{key}")
        if "checks_failed" in counts:
            failed = counts["checks_failed"]
            if not isinstance(failed, dict):
                errs.append(f"{prefix}: counts.checks_failed must be an object")
            else:
                for key in paper.AI_CHECK_KEYS:
                    if key in failed:
                        _check_number_or_int(failed[key], errs, f"{prefix}: counts.checks_failed.{key}")
    model_entries = data.get("models")
    if not isinstance(model_entries, dict):
        errs.append(f"{prefix}: missing 'models' object")
    else:
        missing = [idea["code"] for idea in ideas if idea["code"] not in model_entries]
        if missing:
            errs.append(
                f"{prefix}: incomplete models; missing {len(missing)} of {len(ideas)} ({paper._compress_codes(missing)})"
            )
        for idea in ideas:
            code = idea["code"]
            if code not in model_entries:
                continue
            entry = model_entries[code]
            _validate_ai_metrics(entry, label=f"{prefix}: models.{code}", errs=errs)
            if isinstance(entry, dict):
                if entry.get("code") != code:
                    errs.append(f"{prefix}: models.{code}.code does not match key")
                if "action_counts" in entry and isinstance(entry["action_counts"], list):
                    da = entry.get("distinct_actions")
                    if isinstance(da, int) and not isinstance(da, bool):
                        actual = sum(1 for x in entry["action_counts"] if isinstance(x, int) and x > 0)
                        if da != actual:
                            errs.append(
                                f"{prefix}: models.{code}.distinct_actions={da} does not match action_counts ({actual})"
                            )
        if isinstance(counts, dict) and isinstance(counts.get("models"), int) and counts["models"] != len(ideas):
            errs.append(f"{prefix}: counts.models={counts['models']} does not match {len(ideas)} expected models")
    groups = data.get("groups")
    if not isinstance(groups, dict) or not groups:
        errs.append(f"{prefix}: missing non-empty 'groups' object")
    return errs


def _validate_active_model_file(data: Any, code: str, rel_path: str) -> list[str]:
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{rel_path}: top-level JSON value is not an object"]
    if data.get("schema_version") != "1.0":
        errs.append(f"{rel_path}: schema_version must be '1.0'")
    if data.get("code") != code:
        errs.append(f"{rel_path}: code does not match {code}")
    metrics = data.get("metrics")
    if not isinstance(metrics, dict):
        errs.append(f"{rel_path}: missing 'metrics' object")
        return errs
    if "thresholds_passed" not in data:
        errs.append(f"{rel_path}: missing top-level 'thresholds_passed'")
    elif not isinstance(data["thresholds_passed"], bool):
        errs.append(f"{rel_path}: thresholds_passed must be a boolean")
    entry = dict(metrics)
    entry.setdefault("code", data.get("code"))
    entry.setdefault("number", 0)
    entry.setdefault("model_name", "")
    _validate_ai_metrics(entry, label=f"{rel_path}: metrics", errs=errs)
    if "timesteps" in metrics:
        ts = metrics["timesteps"]
        if not isinstance(ts, int) or isinstance(ts, bool) or ts <= 0:
            errs.append(f"{rel_path}: metrics.timesteps must be a positive integer")
    return errs


def _validate_robustness(data: Any, ideas: list[dict[str, Any]]) -> list[str]:
    from . import paper

    prefix = "evidence/robustness_summary.json"
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{prefix}: top-level JSON value is not an object"]
    if data.get("schema_version") != "1.0":
        errs.append(f"{prefix}: schema_version must be '1.0'")
    codes = [idea["code"] for idea in ideas]
    for key in ("source", "multiseed", "sensitivity", "paired_analysis", "validation"):
        if not isinstance(data.get(key), dict):
            errs.append(f"{prefix}: missing '{key}' object")
    ms = data.get("multiseed") if isinstance(data.get("multiseed"), dict) else {}
    if ms:
        for key in ("seeds", "per_seed", "overall", "models", "groups"):
            if key not in ms:
                errs.append(f"{prefix}: multiseed missing '{key}'")
        seeds = ms.get("seeds")
        if not isinstance(seeds, list) or len(seeds) < 2:
            errs.append(f"{prefix}: multiseed.seeds must list at least two seeds")
        per_seed = ms.get("per_seed")
        if not isinstance(per_seed, dict):
            errs.append(f"{prefix}: multiseed.per_seed must be an object")
        else:
            for seed_key, block in per_seed.items():
                if not isinstance(block, dict):
                    errs.append(f"{prefix}: multiseed.per_seed.{seed_key} must be an object")
                    continue
                for key in ("models", "thresholds_passed", "pass_rate", "distinct_actions_histogram", "mean", "std", "min", "max"):
                    if key not in block:
                        errs.append(f"{prefix}: multiseed.per_seed.{seed_key} missing '{key}'")
        overall = ms.get("overall")
        if isinstance(overall, dict):
            for key in ("models", "model_seeds", "thresholds_passed", "pass_rate", "models_passing_all_seeds", "models_passing_any_seed", "distinct_actions_histogram", "mean", "min", "max"):
                if key not in overall:
                    errs.append(f"{prefix}: multiseed.overall missing '{key}'")
        ms_models = ms.get("models")
        if not isinstance(ms_models, dict):
            errs.append(f"{prefix}: multiseed.models must be an object")
        else:
            missing = [c for c in codes if c not in ms_models]
            if missing:
                errs.append(f"{prefix}: multiseed.models missing {paper._compress_codes(missing)}")
            for code in codes:
                entry = ms_models.get(code)
                if not isinstance(entry, dict):
                    if code not in missing:
                        errs.append(f"{prefix}: multiseed.models.{code} must be an object")
                    continue
                for key in ("pass_count", "metrics_by_seed", "mean", "min", "max", "distinct_actions_by_seed"):
                    if key not in entry:
                        errs.append(f"{prefix}: multiseed.models.{code} missing '{key}'")
                pc = entry.get("pass_count")
                if not isinstance(pc, int) or isinstance(pc, bool) or not 0 <= pc <= len(seeds or []):
                    errs.append(f"{prefix}: multiseed.models.{code}.pass_count invalid")
    sens = data.get("sensitivity") if isinstance(data.get("sensitivity"), dict) else {}
    if sens:
        for key in ("design", "baseline_condition", "conditions", "summary_comparison", "fragile_models"):
            if key not in sens:
                errs.append(f"{prefix}: sensitivity missing '{key}'")
        conditions = sens.get("conditions")
        if not isinstance(conditions, dict) or "baseline" not in conditions:
            errs.append(f"{prefix}: sensitivity.conditions must include baseline")
        else:
            for name, cond in conditions.items():
                if not isinstance(cond, dict):
                    errs.append(f"{prefix}: sensitivity.conditions.{name} must be an object")
                    continue
                summ = cond.get("summary")
                if not isinstance(summ, dict):
                    errs.append(f"{prefix}: sensitivity.conditions.{name}.summary must be an object")
                    continue
                for key in ("models", "thresholds_passed", "gates_passed", "gates_available", "models_preserving_all_gates", "checks_failed", "mean"):
                    if key not in summ:
                        errs.append(f"{prefix}: sensitivity.conditions.{name}.summary missing '{key}'")
    paired = data.get("paired_analysis") if isinstance(data.get("paired_analysis"), dict) else {}
    if paired:
        if not isinstance(paired.get("metrics"), dict) or not paired.get("metrics"):
            errs.append(f"{prefix}: paired_analysis.metrics must be a non-empty object")
        for key in ("n", "gate_transitions", "caveats"):
            if key not in paired:
                errs.append(f"{prefix}: paired_analysis missing '{key}'")
        if isinstance(paired.get("n"), int) and paired["n"] != len(codes):
            errs.append(f"{prefix}: paired_analysis.n={paired['n']} does not match {len(codes)} ideas")
    validation = data.get("validation") if isinstance(data.get("validation"), dict) else {}
    if validation and validation.get("seed0_matches_official") is not True:
        errs.append(f"{prefix}: validation.seed0_matches_official must be true")
    return errs


def _validate_state_contingency(data: Any, ideas: list[dict[str, Any]]) -> list[str]:
    from . import paper

    prefix = "evidence/state_contingency_summary.json"
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{prefix}: top-level JSON value is not an object"]
    if data.get("schema_version") != "1.0":
        errs.append(f"{prefix}: schema_version must be '1.0'")
    for key in ("source", "thresholds_or_definitions", "models", "aggregates", "groups"):
        if not isinstance(data.get(key), dict):
            errs.append(f"{prefix}: missing '{key}' object")
    models = data.get("models") if isinstance(data.get("models"), dict) else {}
    codes = [idea["code"] for idea in ideas]
    missing = [c for c in codes if c not in models]
    if missing:
        errs.append(f"{prefix}: models missing {paper._compress_codes(missing)}")
    for code in codes:
        entry = models.get(code)
        if not isinstance(entry, dict):
            continue
        for key in ("grid_points", "optimal_action_counts", "optimal_action_fractions", "n_optimal_actions", "simplex_action_entropy_normalized", "best_ig_action_counts", "best_ig_action_fractions", "n_best_ig_actions", "observed_action_counts", "observed_distinct_actions", "observed_actions", "unused_actions", "grid_optimal_actions", "never_observed_but_optimal_on_grid", "grid_optimal_observed_fraction"):
            if key not in entry:
                errs.append(f"{prefix}: models.{code} missing '{key}'")
        _check_int_list_range(entry.get("optimal_action_counts"), errs, f"{prefix}: models.{code}.optimal_action_counts", min_len=2, max_len=4)
        _check_int_list_range(entry.get("best_ig_action_counts"), errs, f"{prefix}: models.{code}.best_ig_action_counts", min_len=2, max_len=4)
        _check_int_list_range(entry.get("observed_action_counts"), errs, f"{prefix}: models.{code}.observed_action_counts", min_len=2, max_len=4)
        counts_lists = [
            entry.get("optimal_action_counts"),
            entry.get("best_ig_action_counts"),
            entry.get("observed_action_counts"),
            entry.get("optimal_action_fractions"),
            entry.get("best_ig_action_fractions"),
        ]
        lengths = {len(lst) for lst in counts_lists if isinstance(lst, list)}
        if len(lengths) > 1:
            errs.append(f"{prefix}: models.{code} action count/fraction lists disagree in length ({sorted(lengths)})")
        gp = entry.get("grid_points")
        if isinstance(gp, int) and isinstance(entry.get("optimal_action_counts"), list):
            if sum(entry["optimal_action_counts"]) != gp:
                errs.append(f"{prefix}: models.{code}.optimal_action_counts does not sum to grid_points")
        nopt = entry.get("n_optimal_actions")
        if isinstance(nopt, int) and not isinstance(nopt, bool) and isinstance(entry.get("optimal_action_counts"), list):
            actual = sum(1 for x in entry["optimal_action_counts"] if x > 0)
            if nopt != actual:
                errs.append(f"{prefix}: models.{code}.n_optimal_actions={nopt} does not match optimal_action_counts ({actual})")
    agg = data.get("aggregates") if isinstance(data.get("aggregates"), dict) else {}
    if agg:
        for key in ("models", "grid_points", "optimal_action_count_histogram", "mean_n_optimal_actions", "observed_distinct_actions_histogram", "models_unexercised_grid_optimal_actions"):
            if key not in agg:
                errs.append(f"{prefix}: aggregates missing '{key}'")
    return errs


def _validate_normalized_metrics(data: Any, ideas: list[dict[str, Any]]) -> list[str]:
    from . import paper

    prefix = "evidence/normalized_metrics_summary.json"
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{prefix}: top-level JSON value is not an object"]
    if data.get("schema_version") != "1.0":
        errs.append(f"{prefix}: schema_version must be '1.0'")
    for key in ("source", "models", "paired", "decomposition", "v1_c_ranges_fallback"):
        if not isinstance(data.get(key), dict):
            errs.append(f"{prefix}: missing '{key}' object")
    models = data.get("models") if isinstance(data.get("models"), dict) else {}
    codes = [idea["code"] for idea in ideas]
    missing = [c for c in codes if c not in models]
    if missing:
        errs.append(f"{prefix}: models missing {paper._compress_codes(missing)}")
    metric_keys = ("c_min", "c_max", "c_range", "c_mean", "preference_gain_raw", "preference_gain_normalized", "chosen_eu_raw", "chosen_eu_quantile")
    for code in codes:
        entry = models.get(code)
        if not isinstance(entry, dict):
            continue
        for version in ("v1", "v2"):
            block = entry.get(version)
            if not isinstance(block, dict):
                errs.append(f"{prefix}: models.{code}.{version} must be an object")
                continue
            for key in metric_keys:
                if key not in block:
                    errs.append(f"{prefix}: models.{code}.{version} missing '{key}'")
                else:
                    _check_number_or_int(block[key], errs, f"{prefix}: models.{code}.{version}.{key}")
    paired = data.get("paired") if isinstance(data.get("paired"), dict) else {}
    for key in paper.NORMALIZED_PAIRED_KEYS:
        block = paired.get(key)
        if not isinstance(block, dict):
            errs.append(f"{prefix}: paired missing '{key}'")
            continue
        for sub in ("n", "baseline_mean", "refined_mean", "mean_diff", "sd_diff", "bootstrap_ci_95", "n_up", "n_down", "n_tie", "hedges_g"):
            if sub not in block:
                errs.append(f"{prefix}: paired.{key} missing '{sub}'")
        ci = block.get("bootstrap_ci_95")
        if not (isinstance(ci, list) and len(ci) == 2 and all(paper._as_float(x) is not None for x in ci)):
            errs.append(f"{prefix}: paired.{key}.bootstrap_ci_95 must be two finite numbers")
    decomp = data.get("decomposition") if isinstance(data.get("decomposition"), dict) else {}
    if decomp:
        for key in ("raw_preference_gain_mean_v1", "raw_preference_gain_mean_v2", "raw_preference_gain_drop", "within_model_normalized_contribution_at_v1_scale", "c_scale_contribution_at_v2_normalized_pg", "within_model_normalized_share", "c_scale_share", "shapley_c_scale_share"):
            if key not in decomp:
                errs.append(f"{prefix}: decomposition missing '{key}'")
            else:
                _check_number_or_int(decomp[key], errs, f"{prefix}: decomposition.{key}")
    fallback = data.get("v1_c_ranges_fallback") if isinstance(data.get("v1_c_ranges_fallback"), dict) else {}
    missing_fb = [c for c in codes if c not in fallback]
    if missing_fb:
        errs.append(f"{prefix}: v1_c_ranges_fallback missing {paper._compress_codes(missing_fb)}")
    return errs


def _validate_worked_model(data: Any, code: str, number: int, rel_path: str) -> list[str]:
    from . import paper

    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{rel_path}: top-level JSON value is not an object"]
    if data.get("schema_version") != "1.1":
        errs.append(f"{rel_path}: schema_version must be '1.1'")
    if data.get("code") != code:
        errs.append(f"{rel_path}: code does not match {code}")
    if data.get("number") != number:
        errs.append(f"{rel_path}: number does not match {number}")
    t0 = data.get("t0")
    if not isinstance(t0, dict):
        errs.append(f"{rel_path}: missing 't0' object")
        return errs
    for key in ("observation_index", "observation_label", "prior_D", "posterior_q0", "prior_predictive_expected_preference", "observed_preference_C_o0", "actions", "selected_action_index", "selected_action_label", "selected_action_is_highest_probability", "highest_policy_probability_action_index", "max_abs_efe_error", "max_abs_policy_probability_error", "interpretation"):
        if key not in t0:
            errs.append(f"{rel_path}: t0 missing '{key}'")
    prior_d = t0.get("prior_D")
    n_states = len(prior_d) if isinstance(prior_d, list) and len(prior_d) >= 2 else 3
    actions = t0.get("actions")
    if not (isinstance(actions, list) and 2 <= len(actions) <= 4):
        errs.append(f"{rel_path}: t0.actions must be a list of 2-4 action rows")
        return errs
    n_actions = len(actions)
    n_obs = 3
    first_obs = actions[0].get("predicted_observation") if isinstance(actions[0], dict) else None
    if isinstance(first_obs, list) and len(first_obs) >= 2:
        n_obs = len(first_obs)
    t1 = data.get("t1")
    if isinstance(t1, dict):
        t1_obs = t1.get("predicted_observation")
        if isinstance(t1_obs, list) and len(t1_obs) >= 2:
            n_obs = len(t1_obs)
    oi = t0.get("observation_index")
    if not isinstance(oi, int) or isinstance(oi, bool) or not 0 <= oi < n_obs:
        errs.append(f"{rel_path}: t0.observation_index must be in 0..{n_obs - 1}")
    _check_prob_vector(t0.get("prior_D"), n_states, errs, f"{rel_path}: t0.prior_D")
    _check_prob_vector(t0.get("posterior_q0"), n_states, errs, f"{rel_path}: t0.posterior_q0")
    for key in ("prior_predictive_expected_preference", "observed_preference_C_o0", "max_abs_efe_error", "max_abs_policy_probability_error"):
        _check_number_or_int(t0.get(key), errs, f"{rel_path}: t0.{key}")
    for i, row in enumerate(actions):
        if not isinstance(row, dict):
            errs.append(f"{rel_path}: t0.actions[{i}] is not an object")
            continue
        if row.get("index") != i:
            errs.append(f"{rel_path}: t0.actions[{i}].index must be {i}")
        for key in ("action_label", "predicted_next_state", "predicted_observation", "expected_utility", "info_gain", "neg_efe", "policy_probability", "pymdp_neg_efe", "pymdp_policy_probability"):
            if key not in row:
                errs.append(f"{rel_path}: t0.actions[{i}] missing '{key}'")
        vec = row.get("predicted_next_state")
        if not (isinstance(vec, list) and len(vec) == n_states and all(paper._as_float(x) is not None for x in vec)):
            errs.append(f"{rel_path}: t0.actions[{i}].predicted_next_state must be {n_states} finite numbers")
        vec = row.get("predicted_observation")
        if not (isinstance(vec, list) and len(vec) == n_obs and all(paper._as_float(x) is not None for x in vec)):
            errs.append(f"{rel_path}: t0.actions[{i}].predicted_observation must be {n_obs} finite numbers")
        for key in ("expected_utility", "info_gain", "neg_efe", "policy_probability", "pymdp_neg_efe", "pymdp_policy_probability"):
            _check_number_or_int(row.get(key), errs, f"{rel_path}: t0.actions[{i}].{key}")
        vec = row.get("expected_utility_terms")
        if not (isinstance(vec, list) and len(vec) == n_obs and all(paper._as_float(x) is not None for x in vec)):
            errs.append(f"{rel_path}: t0.actions[{i}].expected_utility_terms must be {n_obs} finite numbers")
        vec = row.get("info_gain_by_observation")
        if not (isinstance(vec, list) and len(vec) == n_obs and all(paper._as_float(x) is not None for x in vec)):
            errs.append(f"{rel_path}: t0.actions[{i}].info_gain_by_observation must be {n_obs} finite numbers")
        terms = row.get("info_gain_terms")
        if not (
            isinstance(terms, list)
            and len(terms) == n_states
            and all(
                isinstance(inner, list) and len(inner) == n_obs and all(paper._as_float(x) is not None for x in inner)
                for inner in terms
            )
        ):
            errs.append(f"{rel_path}: t0.actions[{i}].info_gain_terms must be a {n_states}x{n_obs} finite matrix")
    selected = t0.get("selected_action_index")
    if not isinstance(selected, int) or isinstance(selected, bool) or not 0 <= selected < n_actions:
        errs.append(f"{rel_path}: t0.selected_action_index must be in 0..{n_actions - 1}")
    if not isinstance(t1, dict):
        errs.append(f"{rel_path}: missing 't1' object")
    else:
        for key in ("action_index", "action_label", "observation_index", "observation_label", "predicted_next_state", "predicted_observation", "unnormalized_posterior", "posterior_q1", "pymdp_q1", "max_abs_belief_error", "interpretation"):
            if key not in t1:
                errs.append(f"{rel_path}: t1 missing '{key}'")
        t1_action = t1.get("action_index")
        if not isinstance(t1_action, int) or isinstance(t1_action, bool) or not 0 <= t1_action < n_actions:
            errs.append(f"{rel_path}: t1.action_index must be in 0..{n_actions - 1}")
        t1_obs = t1.get("observation_index")
        if not isinstance(t1_obs, int) or isinstance(t1_obs, bool) or not 0 <= t1_obs < n_obs:
            errs.append(f"{rel_path}: t1.observation_index must be in 0..{n_obs - 1}")
        for key in ("predicted_next_state", "unnormalized_posterior", "posterior_q1", "pymdp_q1"):
            vec = t1.get(key)
            if not (isinstance(vec, list) and len(vec) == n_states and all(paper._as_float(x) is not None for x in vec)):
                errs.append(f"{rel_path}: t1.{key} must be {n_states} finite numbers")
        vec = t1.get("predicted_observation")
        if not (isinstance(vec, list) and len(vec) == n_obs and all(paper._as_float(x) is not None for x in vec)):
            errs.append(f"{rel_path}: t1.predicted_observation must be {n_obs} finite numbers")
        for key in ("predicted_observation", "posterior_q1", "pymdp_q1"):
            _check_prob_vector(t1.get(key), n_obs if key == "predicted_observation" else n_states, errs, f"{rel_path}: t1.{key}")
        _check_number_or_int(t1.get("max_abs_belief_error"), errs, f"{rel_path}: t1.max_abs_belief_error")
    check = data.get("check")
    if not isinstance(check, dict):
        errs.append(f"{rel_path}: missing 'check' object")
    else:
        for key in ("pymdp_efe_within_tolerance", "pymdp_policy_within_tolerance", "pymdp_t1_belief_within_tolerance", "all_finite"):
            if key not in check or not isinstance(check[key], bool):
                errs.append(f"{rel_path}: check.{key} must be a boolean")
        if check.get("all_finite") is not True:
            errs.append(f"{rel_path}: check.all_finite must be true")
        if (
            check.get("pymdp_efe_within_tolerance") is not True
            or check.get("pymdp_policy_within_tolerance") is not True
            or check.get("pymdp_t1_belief_within_tolerance") is not True
        ):
            errs.append(f"{rel_path}: worked example PyMDP agreement check failed")
        _check_number_or_int(check.get("tolerance"), errs, f"{rel_path}: check.tolerance")
    return errs


def _validate_worked_summary(data: Any, ideas: list[dict[str, Any]]) -> list[str]:
    from . import paper

    prefix = "evidence/worked_examples_summary.json"
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{prefix}: top-level JSON value is not an object"]
    if data.get("schema_version") != "1.1":
        errs.append(f"{prefix}: schema_version must be '1.1'")
    if data.get("models") != len(ideas):
        errs.append(f"{prefix}: models={data.get('models')!r} does not match {len(ideas)} ideas")
    if data.get("all_checks_passed") is not True:
        errs.append(f"{prefix}: all_checks_passed must be true")
    for key in ("max_abs_efe_error", "max_abs_policy_probability_error", "max_abs_t1_belief_error", "tolerance"):
        _check_number_or_int(data.get(key), errs, f"{prefix}: {key}")
    per_model = data.get("per_model")
    if not isinstance(per_model, dict):
        errs.append(f"{prefix}: missing 'per_model' object")
    else:
        codes = [idea["code"] for idea in ideas]
        missing = [c for c in codes if c not in per_model]
        if missing:
            errs.append(f"{prefix}: per_model missing {paper._compress_codes(missing)}")
        for code in codes:
            entry = per_model.get(code)
            if not isinstance(entry, dict):
                continue
            for key in ("number", "model_name", "selected_action", "selected_action_label", "selected_action_is_highest_probability", "highest_policy_probability_action", "max_abs_efe_error", "max_abs_policy_probability_error", "t1_action", "t1_observation", "max_abs_t1_belief_error", "all_checks"):
                if key not in entry:
                    errs.append(f"{prefix}: per_model.{code} missing '{key}'")
            for key in ("max_abs_efe_error", "max_abs_policy_probability_error", "max_abs_t1_belief_error"):
                if key in entry:
                    _check_number_or_int(entry[key], errs, f"{prefix}: per_model.{code}.{key}")
    return errs


def _validate_extracted(data: Any, code: str, rel_path: str) -> tuple[list[str], dict[str, Any] | None]:
    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{rel_path}: top-level JSON value is not an object"], None
    if data.get("status") != "success":
        errs.append(f"{rel_path}: status must be 'success'")
    d = data.get("data")
    if not isinstance(d, dict):
        return errs + [f"{rel_path}: missing 'data' object"], None
    try:
        A = [[float(x) for x in row] for row in d["A_matrix"]]
        B = [[[float(x) for x in row] for row in block] for block in d["B_matrix"]]
        C = [float(x) for x in d["C_vector"]]
        D = [float(x) for x in d["D_vector"]]
        E = [float(x) for x in d["E_vector"]]
        validate_matrices(A, B, C, D, E)
    except Exception as exc:  # noqa: BLE001
        errs.append(f"{rel_path}: invalid A/B/C/D/E matrices ({exc})")
        return errs, None
    for key in ("model_name", "num_states", "num_observations", "num_actions"):
        if key not in d:
            errs.append(f"{rel_path}: data missing '{key}'")
    if d.get("num_states") != len(D) or d.get("num_observations") != len(C) or d.get("num_actions") != len(E):
        errs.append(
            f"{rel_path}: cardinalities {d.get('num_states')}/{d.get('num_observations')}/{d.get('num_actions')} "
            f"disagree with matrix shapes {len(D)}/{len(C)}/{len(E)}"
        )
    if not (2 <= len(D) <= 12 and 2 <= len(C) <= 12 and 2 <= len(E) <= 4):
        errs.append(
            f"{rel_path}: factored joint state/obs/action sizes {len(D)}/{len(C)}/{len(E)} outside contract"
        )
    matrices = {"A": A, "B": B, "C": C, "D": D, "E": E}
    return errs, matrices


def _validate_simulation(data: Any, code: str, rel_path: str) -> list[str]:
    from . import paper

    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{rel_path}: top-level JSON value is not an object"]
    if data.get("success") is not True:
        errs.append(f"{rel_path}: success must be true")
    for key in ("observations", "actions", "beliefs", "policy_posterior", "expected_free_energy", "model_parameters", "num_timesteps"):
        if key not in data:
            errs.append(f"{rel_path}: missing '{key}'")
    t = data.get("num_timesteps")
    if not isinstance(t, int) or isinstance(t, bool) or t <= 0:
        errs.append(f"{rel_path}: num_timesteps must be a positive integer")
        return errs
    for key in ("observations", "actions", "beliefs", "policy_posterior", "expected_free_energy"):
        arr = data.get(key)
        if not isinstance(arr, list) or len(arr) != t:
            errs.append(f"{rel_path}: {key} must have length {t}")
    actions = data.get("actions")
    beliefs = data.get("beliefs")
    policy = data.get("policy_posterior")
    n_states = len(beliefs[0]) if isinstance(beliefs, list) and beliefs and isinstance(beliefs[0], list) else 0
    n_actions = len(policy[0]) if isinstance(policy, list) and policy and isinstance(policy[0], list) else 0
    if n_states < 2:
        errs.append(f"{rel_path}: beliefs[0] must be a joint belief vector of length >= 2")
    if not (2 <= n_actions <= 4):
        errs.append(f"{rel_path}: policy_posterior rows must have length 2-4 (got {n_actions})")
    if isinstance(actions, list):
        if any(not isinstance(a, int) or isinstance(a, bool) or not 0 <= a < max(n_actions, 2) for a in actions):
            errs.append(f"{rel_path}: actions must be integers in 0..{max(n_actions, 2) - 1}")
    for key, expected_len in (("beliefs", n_states), ("policy_posterior", n_actions), ("expected_free_energy", n_actions)):
        arr = data.get(key)
        if isinstance(arr, list):
            for idx, row in enumerate(arr):
                if not (isinstance(row, list) and len(row) == expected_len and all(paper._as_float(x) is not None for x in row)):
                    errs.append(f"{rel_path}: {key}[{idx}] must contain {expected_len} finite numbers")
                    break
    params = data.get("model_parameters")
    if isinstance(params, dict):
        if "gamma" in params:
            _check_number_or_int(params["gamma"], errs, f"{rel_path}: model_parameters.gamma")
        else:
            errs.append(f"{rel_path}: model_parameters.gamma missing")
    elif "model_parameters" in data:
        errs.append(f"{rel_path}: model_parameters must be an object")
    return errs


def _validate_model_summary(data: Any, code: str, rel_path: str) -> list[str]:
    from . import paper

    errs: list[str] = []
    if not isinstance(data, dict):
        return [f"{rel_path}: top-level JSON value is not an object"]
    if data.get("code") != code:
        errs.append(f"{rel_path}: code does not match {code}")
    for key in paper.REQUIRED_EVIDENCE_MODEL_KEYS + ("model_name",):
        if key not in data:
            errs.append(f"{rel_path}: missing '{key}'")
    if "action_counts" in data:
        _check_int_list_range(data["action_counts"], errs, f"{rel_path}: action_counts", min_len=2, max_len=4)
    for key in ("mean_variational_free_energy", "mean_neg_efe", "runtime_seconds"):
        if key in data:
            _check_number_or_int(data[key], errs, f"{rel_path}: {key}")
    return errs
