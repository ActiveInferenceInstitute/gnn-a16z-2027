#!/usr/bin/env python3
"""Score active-inference behavior of GNN models with the real GNN PyMDP simulator.

This is the fast authoring loop: it parses each ``model.gnn.md`` with the live GNN
parser and executes ``gnn.execute.pymdp.simulation.run_pymdp_simulation`` in
process. The official evidence pipeline later renders and executes each model
through the full GNN CLI; both routes use the same GNN parser and PyMDP engine.

Examples:
    python scripts/score_active_inference.py --codes M01,M02
    python scripts/score_active_inference.py --codes M01,M02 --thresholds
    python scripts/score_active_inference.py --all --json

Requires an interpreter with the GNN package and PyMDP installed, e.g. the GNN
checkout's ``.venv/bin/python``. Exit code is nonzero only for invalid input,
simulation errors, or (with ``--thresholds``) models below the quality thresholds.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from gnn_a16z_2027.active_inference import (  # noqa: E402
    MAX_EFE_RECOMPUTATION_ERROR,
    MAX_SINGLE_ACTION_SHARE,
    MIN_DISTINCT_ACTIONS,
    MIN_PREFERENCE_GAIN,
    dumps_scores,
    score_model,
)
from gnn_a16z_2027.paths import corpus_ideas, model_path  # noqa: E402


def parse_codes(values: list[str] | None) -> list[str]:
    if not values:
        return []
    out: list[str] = []
    for value in values:
        for part in value.split(","):
            part = part.strip().upper()
            if part:
                out.append(part)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--codes", "-c", action="append", help="Comma-separated codes, e.g. M01,M02")
    ap.add_argument("--all", action="store_true", help="Score all 46 models")
    ap.add_argument("--paths", nargs="*", help="Explicit model.gnn.md paths (alternative to --codes)")
    ap.add_argument("--timesteps", type=int, default=None, help="Override simulation horizon for scoring")
    ap.add_argument("--seed", type=int, default=0, help="Random seed (default 0, matching evidence)")
    ap.add_argument("--gamma", type=float, default=None, help="Override policy precision gamma")
    ap.add_argument("--thresholds", action="store_true", help="Exit nonzero if any model misses quality thresholds")
    ap.add_argument("--json", action="store_true", help="Emit JSON scores")
    ap.add_argument("--verbose", "-v", action="store_true")
    args = ap.parse_args(argv)

    codes = parse_codes(args.codes)
    if args.all:
        codes = [idea["code"] for idea in corpus_ideas()]
    if args.paths:
        targets = [Path(p).resolve() for p in args.paths]
    elif codes:
        targets = []
        known = {idea["code"] for idea in corpus_ideas()}
        unknown = [c for c in codes if c not in known]
        if unknown:
            print(f"ERROR: unknown code(s): {unknown}", file=sys.stderr)
            return 2
        targets = [model_path(code) for code in codes]
    else:
        print("ERROR: provide --codes M01,M02 or --all or --paths ...", file=sys.stderr)
        return 2

    scores: list[dict] = []
    for path in targets:
        score = score_model(path, timesteps=args.timesteps, seed=args.seed, gamma=args.gamma)
        score["code"] = path.parent.name.split("_", 1)[0]
        scores.append(score)
        if not args.json:
            if not score.get("ok"):
                print(f"{score['code']:<4} ERROR  {score.get('error')}")
                continue
            m = score["metrics"]
            flag = "PASS" if score["thresholds_passed"] else "FAIL"
            counts = ",".join(str(x) for x in m["action_counts"])
            print(
                f"{score['code']:<4} {flag} T={m['timesteps']:>2} actions=[{counts}] "
                f"distinct={m['distinct_actions']} max_share={m['max_action_share']:.2f} "
                f"pref_gain={m['preference_gain']:+.3f} EU={m['mean_chosen_expected_utility']:+.3f} "
                f"IG={m['mean_chosen_info_gain']:+.3f} polH={m['policy_entropy_normalized_mean']:.2f} "
                f"beliefH: {m['belief_entropy_initial']:.2f}->{m['belief_entropy_final']:.2f} "
                f"efeErr={m['efe_recomputation_max_abs_error']:.1e}"
            )

    if args.json:
        print(dumps_scores(scores), end="")

    if not args.json:
        print(
            f"\nThresholds: distinct actions >= {MIN_DISTINCT_ACTIONS}, "
            f"max single-action share <= {MAX_SINGLE_ACTION_SHARE:.2f}, "
            f"preference gain > {MIN_PREFERENCE_GAIN:+.3f}, "
            f"EFE recomputation error <= {MAX_EFE_RECOMPUTATION_ERROR:g}."
        )
        print(
            "Stretch targets (not required): all three actions used, action entropy high, "
            "positive information gain and belief entropy reduction."
        )

    ok = all(score.get("ok") for score in scores)
    if args.thresholds:
        ok = ok and all(score.get("thresholds_passed") for score in scores)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
