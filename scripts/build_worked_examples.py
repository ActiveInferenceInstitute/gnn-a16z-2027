#!/usr/bin/env python3
"""Build real two-step Active Inference worked examples for every GNN model.

The builder reads the committed evidence only: each model's
``evidence/models/<code>/extracted.json`` supplies the canonical 3x3x3 matrices,
``simulation.json`` supplies the first two observed transitions, posterior
beliefs, reported neg-EFE, policy posterior, and sampled actions, and
``ideas/Mxx_<slug>/section.yaml`` supplies the human labels.

At timestep 0 it recomputes, for every action ``u``:

* predicted next state ``q(s'|u) = B[u] q_0`` and predicted observation
  ``q(o|u) = A q(s'|u)``;
* expected utility ``EU(u) = sum_o q(o|u) C[o]`` together with its three
  per-observation terms, state information gain ``IG(u)`` together with its
  3x3 per-(s', o) contributions and per-observation sums, and
  ``neg-EFE(u) = EU(u) + IG(u)``;
* policy posterior ``softmax(gamma * neg-EFE + ln E)[u]``;
* the prior-predictive expected preference ``sum_o (A D)_o C[o]``.

At timestep 1 it recomputes the next Bayesian belief update from the recorded
first action ``u_0`` and second observation ``o_1``:
``p_1 = B[u_0] q_0``, ``q_1(s) ∝ A[o_1,s] p_1(s)``.

It compares its t=0 recomputation with PyMDP's committed
``expected_free_energy[0]`` and ``policy_posterior[0]``, and its t=1 posterior
with PyMDP's committed ``beliefs[1]``, failing loudly if a model exceeds the
tolerance; nothing is clamped or silently skipped.  The output is real
generated evidence, not hand-written values.

Examples:
    python scripts/build_worked_examples.py --verbose
    python scripts/build_worked_examples.py --codes M01,M02
    python scripts/build_worked_examples.py --check
    python scripts/build_worked_examples.py --out-dir /tmp/wx --summary-out /tmp/wx/summary.json
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import sys
from collections.abc import Iterable, Mapping, Sequence
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from gnn_a16z_2027.active_inference import decompose_efe, validate_matrices  # noqa: E402
from gnn_a16z_2027.formalisms import DEFAULT_GAMMA  # noqa: E402
from gnn_a16z_2027.paths import corpus_ideas, load_yaml  # noqa: E402

SCHEMA_VERSION = "1.1"
TOLERANCE = 1e-5


class WorkedExampleError(RuntimeError):
    """A worked example cannot be built or does not match PyMDP."""


class MissingWorkedExampleInput(WorkedExampleError):
    """A required evidence, section, or simulation input is missing."""


# ---------------------------------------------------------------------------
# Input loading and small numeric helpers
# ---------------------------------------------------------------------------


def _read_json(path: Path) -> Any:
    if not path.exists():
        raise MissingWorkedExampleInput(f"missing input: {path}")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise MissingWorkedExampleInput(f"invalid JSON in {path}: {exc}") from exc


def _idea_section_path(ideas_dir: Path, code: str) -> Path:
    matches = sorted(
        path
        for path in ideas_dir.glob(f"{code}_*")
        if path.is_dir() and (path / "section.yaml").exists()
    )
    if not matches:
        raise MissingWorkedExampleInput(f"no section.yaml for {code} under {ideas_dir}")
    if len(matches) > 1:
        raise MissingWorkedExampleInput(
            f"multiple section directories for {code} under {ideas_dir}: "
            + ", ".join(path.name for path in matches)
        )
    return matches[0] / "section.yaml"


def _float_vector(value: Any, name: str, *, length: int | None = None) -> list[float]:
    if not isinstance(value, (list, tuple)) or not value:
        raise WorkedExampleError(f"{name} must be a non-empty numeric vector")
    if length is not None and len(value) != length:
        raise WorkedExampleError(f"{name} must be a length-{length} list")
    try:
        vector = [float(item) for item in value]
    except (TypeError, ValueError) as exc:
        raise WorkedExampleError(f"{name} contains a non-numeric value") from exc
    return vector


def _float_matrix(value: Any, name: str, *, rows: int | None = None, cols: int | None = None) -> list[list[float]]:
    if not isinstance(value, (list, tuple)) or not value:
        raise WorkedExampleError(f"{name} must be a non-empty matrix")
    if rows is not None and len(value) != rows:
        raise WorkedExampleError(f"{name} must have {rows} rows")
    out: list[list[float]] = []
    n_cols = cols if cols is not None else (len(value[0]) if isinstance(value[0], (list, tuple)) else None)
    for index, row in enumerate(value):
        out.append(_float_vector(row, f"{name}[{index}]", length=n_cols))
    if not out or not out[0]:
        raise WorkedExampleError(f"{name} must be non-empty")
    return out


def _float_tensor(value: Any, name: str, *, n_actions: int, n_states: int) -> list[list[list[float]]]:
    if not isinstance(value, (list, tuple)) or len(value) != n_actions:
        raise WorkedExampleError(f"{name} must have {n_actions} action slices")
    return [
        _float_matrix(block, f"{name}[{u}]", rows=n_states, cols=n_states)
        for u, block in enumerate(value)
    ]


def _predict(
    A: Sequence[Sequence[float]],
    B: Sequence[Sequence[Sequence[float]]],
    u: int,
    q: Sequence[float],
) -> tuple[list[float], list[float]]:
    n_states = len(q)
    n_obs = len(A)
    q_next = [
        sum(float(B[u][nxt][prev]) * float(q[prev]) for prev in range(n_states))
        for nxt in range(n_states)
    ]
    q_obs = [
        sum(float(A[o][state]) * q_next[state] for state in range(n_states)) for o in range(n_obs)
    ]
    return q_next, q_obs


def _all_finite(value: Any) -> bool:
    if isinstance(value, bool):
        return True
    if isinstance(value, (int, float)):
        return math.isfinite(float(value))
    if isinstance(value, Mapping):
        return all(_all_finite(item) for item in value.values())
    if isinstance(value, (list, tuple)):
        return all(_all_finite(item) for item in value)
    return True


def _json_ready(value: Any) -> Any:
    """Convert tuples and numpy-like scalars to plain JSON values."""
    if isinstance(value, Mapping):
        return {str(key): _json_ready(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_ready(item) for item in value]
    if isinstance(value, bool) or value is None:
        return value
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        return float(value)
    return value


def _write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + ".tmp")
    temp.write_text(json.dumps(_json_ready(data), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temp.replace(path)


def utc_now() -> str:
    """UTC timestamp in the repository's evidence convention."""
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


# ---------------------------------------------------------------------------
# Input structures
# ---------------------------------------------------------------------------


def _labels(section: Mapping[str, Any], key: str, expected: int) -> list[str]:
    model = section.get("gnn_model") or {}
    items = model.get(key) or ()
    if key == "actions":
        labels = [str(item.get("name", f"u{index}")) if isinstance(item, Mapping) else str(item)
                  for index, item in enumerate(items)]
        if len(labels) != expected:
            raise WorkedExampleError(
                f"section gnn_model.actions must provide {expected} labels, got {len(labels)}"
            )
        return labels
    if not isinstance(items, (list, tuple)) or not items:
        raise WorkedExampleError(f"section gnn_model.{key} must be a non-empty list")
    has_levels = any(isinstance(item, Mapping) and isinstance(item.get("levels"), list) for item in items)
    if has_levels:
        level_lists: list[list[str]] = []
        for index, item in enumerate(items):
            if not isinstance(item, Mapping):
                raise WorkedExampleError(f"section gnn_model.{key}[{index}] must be a mapping")
            levels = [str(x) for x in (item.get("levels") or [])]
            size = int(item.get("size") or len(levels))
            if len(levels) != size or not levels:
                # fall back to generated level labels if a legacy fixture omitted levels
                levels = [f"{item.get('name', 'level')} {i}" for i in range(size)]
            level_lists.append(levels)
        combos = list(itertools.product(*level_lists))
        if len(combos) != expected:
            raise WorkedExampleError(
                f"section gnn_model.{key} factor level combinations {len(combos)} != joint size {expected}"
            )
        return [" × ".join(str(part) for part in combo) for combo in combos]
    labels = [str(item.get("name", f"{key[:1]}{index}")) if isinstance(item, Mapping) else str(item)
              for index, item in enumerate(items)]
    if len(labels) != expected:
        raise WorkedExampleError(
            f"section gnn_model.{key} must provide {expected} joint labels, got {len(labels)}"
        )
    return labels


def load_model_inputs(
    code: str,
    *,
    evidence_dir: Path,
    ideas_dir: Path,
) -> dict[str, Any]:
    """Load and validate one model's committed evidence and section labels."""
    model_dir = evidence_dir / "models" / code
    extracted = _read_json(model_dir / "extracted.json")
    if not isinstance(extracted, Mapping) or not isinstance(extracted.get("data"), Mapping):
        raise MissingWorkedExampleInput(f"{model_dir / 'extracted.json'} has no data block")
    if extracted.get("status") not in (None, "success"):
        raise WorkedExampleError(f"{code}: extracted.json status is {extracted.get('status')!r}")
    data = extracted["data"]
    missing = [key for key in ("A_matrix", "B_matrix", "C_vector", "D_vector", "E_vector") if key not in data]
    if missing:
        raise MissingWorkedExampleInput(f"{code}: extracted.json is missing {', '.join(missing)}")

    simulation = _read_json(model_dir / "simulation.json")
    if not isinstance(simulation, Mapping):
        raise MissingWorkedExampleInput(f"{model_dir / 'simulation.json'} is not an object")
    if simulation.get("success") is not True:
        raise WorkedExampleError(f"{code}: simulation.json does not report success")

    section_path = _idea_section_path(ideas_dir, code)
    section = load_yaml(section_path)
    if not isinstance(section, Mapping):
        raise MissingWorkedExampleInput(f"{section_path} is not a mapping")

    C = _float_vector(data["C_vector"], "C_vector")
    D = _float_vector(data["D_vector"], "D_vector")
    n_states = len(D)
    n_obs = len(C)
    _raw_b = data["B_matrix"]
    if not isinstance(_raw_b, (list, tuple)) or not _raw_b:
        raise WorkedExampleError(f"{code}: B_matrix must be a non-empty tensor")
    n_actions = len(_raw_b)
    A = _float_matrix(data["A_matrix"], "A_matrix", rows=n_obs, cols=n_states)
    B = _float_tensor(data["B_matrix"], "B_matrix", n_actions=n_actions, n_states=n_states)
    E = _float_vector(data["E_vector"], "E_vector", length=n_actions)
    validate_matrices(A, B, C, D, E)

    gamma_value = (simulation.get("model_parameters") or {}).get("gamma", DEFAULT_GAMMA)
    gamma = float(gamma_value) if gamma_value is not None else float(DEFAULT_GAMMA)
    if not math.isfinite(gamma) or gamma <= 0:
        raise WorkedExampleError(f"{code}: gamma must be a positive finite number")

    actions = simulation.get("actions")
    observations = simulation.get("observations")
    beliefs = simulation.get("beliefs")
    efe = simulation.get("expected_free_energy")
    policy = simulation.get("policy_posterior")
    for name, value in (
        ("actions", actions),
        ("observations", observations),
        ("beliefs", beliefs),
        ("expected_free_energy", efe),
        ("policy_posterior", policy),
    ):
        if not isinstance(value, (list, tuple)) or not value:
            raise MissingWorkedExampleInput(f"{code}: simulation.json has no non-empty {name}")
    if not isinstance(beliefs[0], (list, tuple)) or len(beliefs[0]) != n_states:
        raise WorkedExampleError(f"{code}: simulation beliefs[0] must have length {n_states}")
    if len(beliefs) < 2 or not isinstance(beliefs[1], (list, tuple)) or len(beliefs[1]) != n_states:
        raise WorkedExampleError(f"{code}: simulation beliefs[1] must have length {n_states}")
    if len(observations) < 2:
        raise WorkedExampleError(f"{code}: simulation observations must have at least two steps")
    if not isinstance(efe[0], (list, tuple)) or len(efe[0]) != n_actions:
        raise WorkedExampleError(f"{code}: simulation expected_free_energy[0] must have length {n_actions}")
    if not isinstance(policy[0], (list, tuple)) or len(policy[0]) != n_actions:
        raise WorkedExampleError(f"{code}: simulation policy_posterior[0] must have length {n_actions}")

    return {
        "code": code,
        "section": section,
        "section_path": section_path,
        "A": A,
        "B": B,
        "C": C,
        "D": D,
        "E": E,
        "gamma": gamma,
        "simulation": simulation,
        "actions": [int(value) for value in actions],
        "observations": [int(value) for value in observations],
        "beliefs": [[float(value) for value in belief[:n_states]] for belief in beliefs[:2]],
        "expected_free_energy": [[float(value) for value in row] for row in efe],
        "policy_posterior": [[float(value) for value in row] for row in policy],
    }


# ---------------------------------------------------------------------------
# Worked-example construction
# ---------------------------------------------------------------------------


def _fmt_vector(values: Sequence[float], digits: int = 4) -> str:
    return "(" + ", ".join(f"{float(value):.{digits}f}" for value in values) + ")"


def _interpretation(
    *,
    obs0: int,
    obs_label: str,
    C: Sequence[float],
    D: Sequence[float],
    q0: Sequence[float],
    labels: Mapping[str, list[str]],
    action_rows: Sequence[Mapping[str, Any]],
    selected: int,
    top: int,
) -> str:
    top_row = action_rows[top]
    sampled_row = action_rows[selected]
    text = (
        f"At t=0 the observation o_{obs0}='{obs_label}' (C={C[obs0]:+.4f}) updates the prior "
        f"D={_fmt_vector(D)} to q_0={_fmt_vector(q0)}. "
        f"Action u_{top}='{labels['actions'][top]}' has the highest computed policy probability "
        f"({top_row['policy_probability']:.6f}), combining EU={top_row['expected_utility']:+.6f} "
        f"and IG={top_row['info_gain']:+.6f} (neg-EFE={top_row['neg_efe']:+.6f}). "
    )
    if selected == top:
        text += (
            f"The sampled action was the same, u_{selected}='{labels['actions'][selected]}' "
            f"(policy probability {sampled_row['policy_probability']:.6f})."
        )
    else:
        text += (
            f"The sampled action was u_{selected}='{labels['actions'][selected]}' with policy "
            f"probability {sampled_row['policy_probability']:.6f} (not the argmax); the rollout "
            f"samples from the policy rather than taking the argmax."
        )
    text += (
        " This is a numerical consequence of the illustrative matrices at timestep 0, not an "
        "empirical forecast."
    )
    return text


def build_model_worked_example(
    code: str,
    *,
    evidence_dir: Path = ROOT / "evidence",
    ideas_dir: Path = ROOT / "ideas",
    tolerance: float = TOLERANCE,
) -> dict[str, Any]:
    """Build one model's worked one-step calculation from committed evidence."""
    inputs = load_model_inputs(code, evidence_dir=evidence_dir, ideas_dir=ideas_dir)
    section = inputs["section"]
    A, B, C, D, E = inputs["A"], inputs["B"], inputs["C"], inputs["D"], inputs["E"]
    gamma = inputs["gamma"]
    simulation = inputs["simulation"]
    obs0 = inputs["observations"][0]
    obs1 = inputs["observations"][1]
    q0 = inputs["beliefs"][0]
    q1_pymdp = inputs["beliefs"][1]
    selected = inputs["actions"][0]
    n_states = len(D)
    n_obs = len(C)
    n_actions = len(B)
    if obs0 < 0 or obs0 >= n_obs:
        raise WorkedExampleError(f"{code}: first observation {obs0} is not in 0..{n_obs - 1}")
    if obs1 < 0 or obs1 >= n_obs:
        raise WorkedExampleError(f"{code}: second observation {obs1} is not in 0..{n_obs - 1}")
    if selected < 0 or selected >= n_actions:
        raise WorkedExampleError(f"{code}: first action {selected} is not in 0..{n_actions - 1}")
    if any(value < 0 for value in q0) or abs(sum(q0) - 1.0) > 1e-5:
        raise WorkedExampleError(f"{code}: beliefs[0] is not a probability vector")
    if any(value < 0 for value in q1_pymdp) or abs(sum(q1_pymdp) - 1.0) > 1e-5:
        raise WorkedExampleError(f"{code}: beliefs[1] is not a probability vector")

    labels = {
        "states": _labels(section, "hidden_states", n_states),
        "observations": _labels(section, "observations", n_obs),
        "actions": _labels(section, "actions", n_actions),
    }
    pymdp_efe = inputs["expected_free_energy"][0]
    pymdp_policy = inputs["policy_posterior"][0]
    rows = decompose_efe(A, B, C, q0, gamma=gamma, E=E)

    prior_obs = [sum(A[o][state] * D[state] for state in range(n_states)) for o in range(n_obs)]
    prior_predictive_expected_preference = sum(prior_obs[o] * C[o] for o in range(n_obs))

    action_rows: list[dict[str, Any]] = []
    for u in range(n_actions):
        q_next, q_obs = _predict(A, B, u, q0)
        row = rows[u]
        eu_terms = [q_obs[o] * C[o] for o in range(n_obs)]
        ig_terms = [
            [
                q_next[state] * A[o][state] * math.log(A[o][state] / q_obs[o])
                if q_next[state] * A[o][state] > 0.0 and q_obs[o] > 0.0
                else 0.0
                for o in range(n_obs)
            ]
            for state in range(n_states)
        ]
        ig_by_obs = [sum(ig_terms[state][o] for state in range(n_states)) for o in range(n_obs)]
        eu_sum = sum(eu_terms)
        ig_sum = sum(ig_by_obs)
        if abs(eu_sum - float(row["expected_utility"])) > 1e-9:
            raise WorkedExampleError(f"{code}: EU terms do not sum to expected_utility for u{u}")
        if abs(ig_sum - float(row["info_gain"])) > 1e-9:
            raise WorkedExampleError(f"{code}: IG terms do not sum to info_gain for u{u}")
        action_rows.append(
            {
                "index": u,
                "action_label": labels["actions"][u],
                "predicted_next_state": q_next,
                "predicted_observation": q_obs,
                "expected_utility": float(row["expected_utility"]),
                "expected_utility_terms": eu_terms,
                "info_gain": float(row["info_gain"]),
                "info_gain_terms": ig_terms,
                "info_gain_by_observation": ig_by_obs,
                "neg_efe": float(row["neg_efe"]),
                "policy_probability": float(row["policy_prob"]),
                "pymdp_neg_efe": float(pymdp_efe[u]),
                "pymdp_policy_probability": float(pymdp_policy[u]),
            }
        )

    # Timestep 1: predict through the recorded first action, then condition on
    # the recorded second observation and compare with PyMDP's beliefs[1].
    p1 = [sum(B[selected][nxt][prev] * q0[prev] for prev in range(n_states)) for nxt in range(n_states)]
    q_obs1 = [sum(A[o][s] * p1[s] for s in range(n_states)) for o in range(n_obs)]
    unnormalized_q1 = [A[obs1][s] * p1[s] for s in range(n_states)]
    normalizer = sum(unnormalized_q1)
    if normalizer <= 0.0 or not math.isfinite(normalizer):
        raise WorkedExampleError(f"{code}: t=1 observation normalizer is not positive")
    posterior_q1 = [value / normalizer for value in unnormalized_q1]
    max_abs_t1_belief_error = max(abs(posterior_q1[i] - q1_pymdp[i]) for i in range(n_states))
    t1_interpretation = (
        f"At t=1, action u_{selected}='{labels['actions'][selected]}' predicts p_1={_fmt_vector(p1)}; "
        f"observation o_{obs1}='{labels['observations'][obs1]}' gives unnormalized "
        f"q_1={_fmt_vector(unnormalized_q1)}/ {normalizer:.6f} = {_fmt_vector(posterior_q1)}, "
        f"matching PyMDP beliefs[1] to max |Δ| = {max_abs_t1_belief_error:.3e}. "
        "This is exact categorical filtering on the illustrative matrices, not an empirical forecast."
    )

    max_abs_efe_error = max(
        abs(row["pymdp_neg_efe"] - row["neg_efe"]) for row in action_rows
    )
    max_abs_policy_probability_error = max(
        abs(row["pymdp_policy_probability"] - row["policy_probability"]) for row in action_rows
    )
    probabilities = [row["policy_probability"] for row in action_rows]
    top = max(range(n_actions), key=lambda index: probabilities[index])
    top_probability = probabilities[top]
    selected_is_top = abs(probabilities[selected] - top_probability) <= 1e-9
    all_finite = _all_finite(
        {
            "prior_D": D,
            "posterior_q0": q0,
            "C": C,
            "prior_predictive_expected_preference": prior_predictive_expected_preference,
            "actions": action_rows,
            "expected_free_energy": pymdp_efe,
            "policy_posterior": pymdp_policy,
            "t1": {
                "predicted_next_state": p1,
                "predicted_observation": q_obs1,
                "unnormalized_posterior": unnormalized_q1,
                "posterior_q1": posterior_q1,
                "pymdp_q1": q1_pymdp,
            },
        }
    )
    check = {
        "pymdp_efe_within_tolerance": max_abs_efe_error <= tolerance,
        "pymdp_policy_within_tolerance": max_abs_policy_probability_error <= tolerance,
        "pymdp_t1_belief_within_tolerance": max_abs_t1_belief_error <= tolerance,
        "tolerance": float(tolerance),
        "all_finite": bool(all_finite),
    }
    if not all_finite:
        raise WorkedExampleError(f"{code}: worked example contains a non-finite value")
    if not check["pymdp_efe_within_tolerance"]:
        raise WorkedExampleError(
            f"{code}: recomputed neg-EFE differs from PyMDP by {max_abs_efe_error:.3e} "
            f"> tolerance {tolerance:.1e}"
        )
    if not check["pymdp_policy_within_tolerance"]:
        raise WorkedExampleError(
            f"{code}: recomputed policy posterior differs from PyMDP by "
            f"{max_abs_policy_probability_error:.3e} > tolerance {tolerance:.1e}"
        )
    if not check["pymdp_t1_belief_within_tolerance"]:
        raise WorkedExampleError(
            f"{code}: recomputed t=1 posterior differs from PyMDP beliefs[1] by "
            f"{max_abs_t1_belief_error:.3e} > tolerance {tolerance:.1e}"
        )

    interpretation = _interpretation(
        obs0=obs0,
        obs_label=labels["observations"][obs0],
        C=C,
        D=D,
        q0=q0,
        labels=labels,
        action_rows=action_rows,
        selected=selected,
        top=top,
    )
    t0 = {
        "observation_index": obs0,
        "observation_label": labels["observations"][obs0],
        "prior_D": D,
        "posterior_q0": q0,
        "prior_predictive_expected_preference": float(prior_predictive_expected_preference),
        "observed_preference_C_o0": float(C[obs0]),
        "actions": action_rows,
        "selected_action_index": selected,
        "selected_action_label": labels["actions"][selected],
        "selected_action_is_highest_probability": bool(selected_is_top),
        "highest_policy_probability_action_index": int(top),
        "highest_policy_probability_action_label": labels["actions"][top],
        "max_abs_efe_error": float(max_abs_efe_error),
        "max_abs_policy_probability_error": float(max_abs_policy_probability_error),
        "interpretation": interpretation,
    }
    t1 = {
        "action_index": selected,
        "action_label": labels["actions"][selected],
        "observation_index": obs1,
        "observation_label": labels["observations"][obs1],
        "predicted_next_state": p1,
        "predicted_observation": q_obs1,
        "unnormalized_posterior": unnormalized_q1,
        "posterior_q1": posterior_q1,
        "pymdp_q1": q1_pymdp,
        "max_abs_belief_error": float(max_abs_t1_belief_error),
        "interpretation": t1_interpretation,
    }
    model_name = str((section.get("gnn_model") or {}).get("name") or simulation.get("model_name") or code)
    return {
        "schema_version": SCHEMA_VERSION,
        "code": code,
        "number": int(section.get("number", 0)),
        "model_name": model_name,
        "section": str(section.get("section", "")),
        "title": str(section.get("title", "")),
        "gamma": float(gamma),
        "labels": labels,
        "t0": t0,
        "t1": t1,
        "check": check,
        "sources": {
            "extracted": f"models/{code}/extracted.json",
            "simulation": f"models/{code}/simulation.json",
        },
    }


def build_all_worked_examples(
    codes: Iterable[str],
    *,
    evidence_dir: Path = ROOT / "evidence",
    ideas_dir: Path = ROOT / "ideas",
    tolerance: float = TOLERANCE,
) -> dict[str, dict[str, Any]]:
    """Build every requested model; raises before any writing on failure."""
    documents: dict[str, dict[str, Any]] = {}
    for code in codes:
        documents[code] = build_model_worked_example(
            code,
            evidence_dir=evidence_dir,
            ideas_dir=ideas_dir,
            tolerance=tolerance,
        )
    return documents


def build_summary(
    documents: Mapping[str, Mapping[str, Any]],
    *,
    tolerance: float = TOLERANCE,
    generated_at: str | None = None,
) -> dict[str, Any]:
    """Aggregate per-model checks into the committed summary schema."""
    per_model: dict[str, dict[str, Any]] = {}
    max_efe = 0.0
    max_policy = 0.0
    max_t1 = 0.0
    all_checks = True
    for code in sorted(documents):
        document = documents[code]
        t0 = document["t0"]
        t1 = document["t1"]
        check = document["check"]
        model_all = all(
            bool(check[key])
            for key in (
                "pymdp_efe_within_tolerance",
                "pymdp_policy_within_tolerance",
                "pymdp_t1_belief_within_tolerance",
                "all_finite",
            )
        )
        all_checks = all_checks and model_all
        max_efe = max(max_efe, float(t0["max_abs_efe_error"]))
        max_policy = max(max_policy, float(t0["max_abs_policy_probability_error"]))
        max_t1 = max(max_t1, float(t1["max_abs_belief_error"]))
        per_model[code] = {
            "number": int(document.get("number", 0)),
            "model_name": document.get("model_name", ""),
            "selected_action": int(t0["selected_action_index"]),
            "selected_action_label": t0["selected_action_label"],
            "selected_action_is_highest_probability": bool(
                t0["selected_action_is_highest_probability"]
            ),
            "highest_policy_probability_action": int(
                t0["highest_policy_probability_action_index"]
            ),
            "highest_policy_probability_action_label": t0[
                "highest_policy_probability_action_label"
            ],
            "max_abs_efe_error": float(t0["max_abs_efe_error"]),
            "max_abs_policy_probability_error": float(
                t0["max_abs_policy_probability_error"]
            ),
            "t1_action": int(t1["action_index"]),
            "t1_observation": int(t1["observation_index"]),
            "max_abs_t1_belief_error": float(t1["max_abs_belief_error"]),
            "all_checks": bool(model_all),
        }
    return {
        "schema_version": SCHEMA_VERSION,
        "generated_at": generated_at or utc_now(),
        "models": len(per_model),
        "all_checks_passed": bool(all_checks),
        "max_abs_efe_error": float(max_efe),
        "max_abs_policy_probability_error": float(max_policy),
        "max_abs_t1_belief_error": float(max_t1),
        "tolerance": float(tolerance),
        "per_model": per_model,
    }


def write_worked_examples(
    codes: Iterable[str],
    *,
    evidence_dir: Path,
    ideas_dir: Path,
    out_dir: Path,
    summary_out: Path,
    tolerance: float = TOLERANCE,
) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
    """Build all documents first, then write per-model JSON and the summary."""
    code_list = list(codes)
    documents = build_all_worked_examples(
        code_list, evidence_dir=evidence_dir, ideas_dir=ideas_dir, tolerance=tolerance
    )
    summary = build_summary(documents, tolerance=tolerance)
    for code in code_list:
        _write_json(out_dir / f"{code}.json", documents[code])
    _write_json(summary_out, summary)
    return documents, summary


def _matches_recomputation(saved: Any, fresh: Any) -> bool:
    """Allow only floating-point roundoff across platform math libraries."""
    if type(saved) is not type(fresh):
        return False
    if isinstance(saved, float):
        # log/exp and subsequent sums can differ in their last bits. Keep
        # this far below the 1e-9 decomposition and 1e-5 PyMDP checks.
        return math.isfinite(saved) and math.isclose(saved, fresh, rel_tol=1e-13, abs_tol=1e-14)
    if isinstance(saved, dict):
        return saved.keys() == fresh.keys() and all(
            _matches_recomputation(value, fresh[key]) for key, value in saved.items()
        )
    if isinstance(saved, list):
        return len(saved) == len(fresh) and all(
            _matches_recomputation(a, b) for a, b in zip(saved, fresh, strict=True)
        )
    return saved == fresh


def check_worked_examples(
    codes: Iterable[str],
    *,
    evidence_dir: Path,
    ideas_dir: Path,
    out_dir: Path,
    summary_out: Path,
    tolerance: float = TOLERANCE,
) -> list[str]:
    """Compare committed outputs with a fresh recomputation without writing."""
    code_list = list(codes)
    errors: list[str] = []
    documents = build_all_worked_examples(
        code_list, evidence_dir=evidence_dir, ideas_dir=ideas_dir, tolerance=tolerance
    )
    for code in code_list:
        path = out_dir / f"{code}.json"
        if not path.exists():
            errors.append(f"{code}: missing {path}")
            continue
        try:
            committed = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{code}: invalid JSON in {path}: {exc}")
            continue
        if not _matches_recomputation(committed, documents[code]):
            errors.append(f"{code}: {path} differs from fresh recomputation")
    if not summary_out.exists():
        errors.append(f"missing summary {summary_out}")
        return errors
    try:
        committed_summary = json.loads(summary_out.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"invalid JSON in {summary_out}: {exc}")
        return errors
    fresh_summary = build_summary(documents, tolerance=tolerance)
    committed_comparable = {
        key: value for key, value in committed_summary.items() if key != "generated_at"
    }
    fresh_comparable = {
        key: value for key, value in fresh_summary.items() if key != "generated_at"
    }
    if not _matches_recomputation(committed_comparable, fresh_comparable):
        errors.append(f"{summary_out} differs from fresh recomputation (excluding generated_at)")
    return errors


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def _resolve(value: Path | None, default: Path) -> Path:
    path = value if value is not None else default
    return path if path.is_absolute() else ROOT / path


def _parse_codes(values: Sequence[str] | None) -> list[str] | None:
    if not values:
        return None
    codes: list[str] = []
    for value in values:
        for part in value.replace(" ", "").split(","):
            if not part:
                continue
            code = part.upper()
            if not (len(code) == 3 and code[0] == "M" and code[1:].isdigit()):
                raise SystemExit(f"invalid model code {part!r}; expected M01..M46")
            if code not in codes:
                codes.append(code)
    return codes


def _print_model(code: str, document: Mapping[str, Any]) -> None:
    t0 = document["t0"]
    t1 = document["t1"]
    check = document["check"]
    status = "PASS" if all(
        bool(check[key])
        for key in (
            "pymdp_efe_within_tolerance",
            "pymdp_policy_within_tolerance",
            "pymdp_t1_belief_within_tolerance",
            "all_finite",
        )
    ) else "FAIL"
    print(
        f"{code:<4} {status} obs={t0['observation_index']} "
        f"selected=u{t0['selected_action_index']} ({t0['selected_action_label']}) "
        f"top=u{t0['highest_policy_probability_action_index']} "
        f"efeErr={t0['max_abs_efe_error']:.2e} "
        f"polErr={t0['max_abs_policy_probability_error']:.2e} "
        f"t1Err={t1['max_abs_belief_error']:.2e}"
    )


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument(
        "--codes",
        "-c",
        action="append",
        help="Comma-separated model codes for a development run, e.g. M01,M02",
    )
    ap.add_argument(
        "--all",
        action="store_true",
        help="Generate every model in corpus/ideas.yaml (the default when --codes is absent)",
    )
    ap.add_argument(
        "--out-dir",
        type=Path,
        default=None,
        help="Per-model output directory (default: <repo>/evidence/worked_examples)",
    )
    ap.add_argument(
        "--summary-out",
        type=Path,
        default=None,
        help="Summary JSON path (default: <repo>/evidence/worked_examples_summary.json)",
    )
    ap.add_argument(
        "--evidence-dir",
        type=Path,
        default=None,
        help="Evidence root containing models/<code>/{extracted,simulation}.json "
        "(default: <repo>/evidence)",
    )
    ap.add_argument(
        "--ideas-dir",
        type=Path,
        default=None,
        help="Ideas root containing Mxx_<slug>/section.yaml (default: <repo>/ideas)",
    )
    ap.add_argument(
        "--tolerance",
        type=float,
        default=TOLERANCE,
        help=f"Maximum absolute PyMDP discrepancy (default: {TOLERANCE:g})",
    )
    ap.add_argument(
        "--check",
        action="store_true",
        help="Verify existing outputs match a fresh recomputation without writing",
    )
    ap.add_argument("--verbose", action="store_true", help="Print one line per model")
    args = ap.parse_args(argv)

    out_dir = _resolve(args.out_dir, ROOT / "evidence" / "worked_examples")
    summary_out = _resolve(args.summary_out, ROOT / "evidence" / "worked_examples_summary.json")
    evidence_dir = _resolve(args.evidence_dir, ROOT / "evidence")
    ideas_dir = _resolve(args.ideas_dir, ROOT / "ideas")
    codes = _parse_codes(args.codes)
    if codes is None:
        codes = [str(idea["code"]) for idea in corpus_ideas()]
    if not codes:
        print("no model codes selected", file=sys.stderr)
        return 1

    try:
        if args.check:
            errors = check_worked_examples(
                codes,
                evidence_dir=evidence_dir,
                ideas_dir=ideas_dir,
                out_dir=out_dir,
                summary_out=summary_out,
                tolerance=args.tolerance,
            )
            if errors:
                print(f"FAIL worked-example check ({len(errors)} problem(s))", file=sys.stderr)
                for error in errors:
                    print(f"  - {error}", file=sys.stderr)
                return 1
            print(
                f"OK  worked-example check passed for {len(codes)} model(s); "
                f"{summary_out}"
            )
            return 0

        documents, summary = write_worked_examples(
            codes,
            evidence_dir=evidence_dir,
            ideas_dir=ideas_dir,
            out_dir=out_dir,
            summary_out=summary_out,
            tolerance=args.tolerance,
        )
    except (WorkedExampleError, ValueError) as exc:
        print(f"FAIL {exc}", file=sys.stderr)
        return 1

    if args.verbose:
        for code in codes:
            _print_model(code, documents[code])
    print(
        f"OK  wrote {summary['models']} worked example(s) to {out_dir}; "
        f"all_checks={summary['all_checks_passed']} "
        f"max_efe_error={summary['max_abs_efe_error']:.2e} "
        f"max_policy_error={summary['max_abs_policy_probability_error']:.2e} "
        f"summary={summary_out}"
    )
    return 0 if summary["all_checks_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
