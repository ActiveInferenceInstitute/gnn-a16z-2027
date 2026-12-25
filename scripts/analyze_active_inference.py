#!/usr/bin/env python3
"""Aggregate Active Inference diagnostics from committed GNN evidence JSON.

Examples:
    python scripts/analyze_active_inference.py --verbose
    python scripts/analyze_active_inference.py \\
        --summary-out evidence/baseline_v1_active_inference.json \\
        --skip-per-model --label v1_baseline --verbose
    python scripts/analyze_active_inference.py --codes M01,M02 --verbose
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from gnn_a16z_2027.active_analysis import (  # noqa: E402
    AnalysisError,
    MissingEvidenceError,
    aggregate_summary,
    load_model_record,
    load_source_info,
    missing_evidence,
    parse_codes,
    per_model_document,
    select_ideas,
    utc_now,
    write_json,
)


def _resolve(value: Path) -> Path:
    return value if value.is_absolute() else ROOT / value


def _print_model(code: str, record: dict) -> None:
    m = record["metrics"]
    flag = "PASS" if record["thresholds_passed"] else "FAIL"
    counts = ",".join(str(x) for x in m["action_counts"])
    efe = m["efe_recomputation_max_abs_error"]
    efe_text = f"{efe:.1e}" if efe is not None else "n/a"
    print(
        f"{code:<4} {flag} T={m['timesteps']:>2} actions=[{counts}] "
        f"distinct={m['distinct_actions']} max_share={m['max_action_share']:.2f} "
        f"pref_gain={m['preference_gain']:+.3f} EU={m['mean_chosen_expected_utility']:+.3f} "
        f"IG={m['mean_chosen_info_gain']:+.3f} "
        f"polH={m['policy_entropy_normalized_mean']:.2f} "
        f"beliefH: {m['belief_entropy_initial']:.2f}->{m['belief_entropy_final']:.2f} "
        f"efeErr={efe_text}"
    )


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument(
        "--evidence-dir",
        type=Path,
        default=None,
        help="Evidence directory (default: <repo>/evidence)",
    )
    ap.add_argument(
        "--summary-out",
        type=Path,
        default=None,
        help="Summary JSON output (default: <evidence-dir>/active_inference_summary.json)",
    )
    ap.add_argument(
        "--per-model-dir",
        type=Path,
        default=None,
        help="Per-model JSON output directory (default: <evidence-dir>/active_inference)",
    )
    ap.add_argument(
        "--skip-per-model",
        action="store_true",
        help="Do not write per-model files",
    )
    ap.add_argument("--label", default="unlabeled", help="Label recorded in the summary, e.g. v1_baseline")
    ap.add_argument("--codes", "-c", action="append", help="Comma-separated codes for development, e.g. M01,M02")
    ap.add_argument("--verbose", "-v", action="store_true")
    args = ap.parse_args(argv)

    evidence_dir = _resolve(args.evidence_dir) if args.evidence_dir else ROOT / "evidence"
    summary_out = (
        _resolve(args.summary_out)
        if args.summary_out
        else evidence_dir / "active_inference_summary.json"
    )
    per_model_dir = (
        _resolve(args.per_model_dir) if args.per_model_dir else evidence_dir / "active_inference"
    )

    codes = parse_codes(args.codes) or None
    try:
        ideas = select_ideas(codes)
    except AnalysisError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    selected_codes = [str(item["code"]) for item in ideas]
    missing = missing_evidence(selected_codes, evidence_dir)
    if missing:
        print("ERROR: Missing evidence:\n  " + "\n  ".join(missing), file=sys.stderr)
        return 2

    try:
        records = [load_model_record(code, evidence_dir) for code in selected_codes]
        summary = aggregate_summary(
            records,
            source=load_source_info(evidence_dir),
            label=args.label,
            generated_at=utc_now(),
        )
    except MissingEvidenceError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    except AnalysisError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.verbose:
        for record in records:
            _print_model(record["code"], record)

    write_json(summary, summary_out)
    print(f"Wrote {summary_out}")
    if not args.skip_per_model:
        for record in records:
            write_json(per_model_document(record), per_model_dir / f"{record['code']}.json")
        print(f"Wrote {len(records)} per-model file(s) to {per_model_dir}")

    counts = summary["counts"]
    if args.verbose:
        print(
            f"Models: {counts['models']} (complete {counts['complete']}), "
            f"thresholds passed: {counts['thresholds_passed']}; "
            f"distinct actions 1/2/3: {counts['distinct_actions_1']}/"
            f"{counts['distinct_actions_2']}/{counts['distinct_actions_3']}; "
            f"mean action entropy: {counts['mean_action_entropy_normalized']:.3f}; "
            f"mean preference gain: {counts['mean_preference_gain']:+.3f}; "
            f"mean chosen EU: {counts['mean_chosen_expected_utility']:+.3f}; "
            f"mean chosen IG: {counts['mean_chosen_info_gain']:+.3f}; "
            f"max EFE recomputation error: {counts['max_efe_recomputation_error']:.2e}"
        )
        print(f"Label: {summary['label']} | thresholds: {summary['thresholds']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
