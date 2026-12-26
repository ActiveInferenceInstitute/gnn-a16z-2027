# Documentation

Documentation index for `gnn-a16z-2027`. Start with the repository
[`README.md`](../README.md) for the project overview and quick start, and
[`AGENTS.md`](../AGENTS.md) for the ground rules.

| Document | What it covers |
| --- | --- |
| [model_authoring.md](model_authoring.md) | Authoring contract for one idea directory: schema-2.0 `section.yaml` fields, canonical factored GNN model layout, validation, and commit rules. |
| [v2_active_inference_refinement.md](v2_active_inference_refinement.md) | V2 refinement contract: how each GNN model was redesigned for state/belief-contingent Active Inference, the `active_inference` section fields, quality thresholds, and the real GNN/PyMDP scoring loop (retained historical contract; v6.0.0 factor contract is in `model_authoring.md`). |
| [active_inference_metrics.md](active_inference_metrics.md) | Exact Active Inference diagnostics: EU, expected state information gain, neg-EFE, policy posterior, preference gain, entropies, baseline-vs-refined evidence, and what the metrics do not establish. |
| [visualization.md](visualization.md) | Evidence-grounded main-figure protocol: six-panel per-model figures, summary dashboard/corpus-map/interoperability figures, regeneration commands, and epistemic caveats. |
| [graphical_abstracts.md](graphical_abstracts.md) | Cover graphical abstract and 46 full-page per-idea graphical abstracts (PDF pages 1 and 2–47): anatomy, data sources, layout, generation/check commands, manifest/audit checks, accessibility, and limits. |
| [architecture.md](architecture.md) | How the corpus, 46 idea modules, validation, evidence, interoperability, visualization, and manuscript fit together; file map; single-writer workflow; how to add or revise one idea. |
| [claims_and_limits.md](claims_and_limits.md) | What the illustrative models and their validation do and do not establish; source fidelity, attribution, and tradeoffs of the fixed 3-state family. |
| [verification.md](verification.md) | Verification ladder from schema checks to the catalog drift gate: exact commands, environment variables, what each step proves, failure modes, and why "green is not proof". |
| [interoperability.md](interoperability.md) | Typed cross-model chains, horizon-1 expected-free-energy runtime, response-rate definitions, results, and limits. |
| [interop_sensitivity.md](interop_sensitivity.md) | Interoperability seed-block and horizon sensitivity analysis, chain-rank stability, and structural-vs-dynamic reading. |
| [formalisms.md](formalisms.md) | Auto-numbered formalism registry (symbol table, Definitions 1–9, Gate 1, Protocols 1–2, 23 equations) and the two-step worked-example generator/API contract. |
| [robustness_analysis.md](robustness_analysis.md) | Multi-seed (0–4) robustness, one-factor parameter sensitivity, and paired baseline-vs-refined bootstrap analysis. |
| [state_contingency_analysis.md](state_contingency_analysis.md) | Gate-independent belief-simplex state-contingency diagnostics, scale-free payoff metrics, and paired normalized comparisons. |
| [scholarship_notes.md](scholarship_notes.md) | Verified citations added for the v3 scholarly framing, claim-to-source checks, and positioning notes. |
| [red_team_remediation.md](red_team_remediation.md) | Finding-by-finding mapping from the four independent red-team reports to v3 fixes, plus the v4.0.0 model-specific redesign, v5.0.0 scholarship-enrichment, and v6.0.0 factored-architecture addenda, verification, and residual limitations. |
| [red_team_science.md](red_team_science.md) · [red_team_code.md](red_team_code.md) · [red_team_paper.md](red_team_paper.md) · [red_team_models.md](red_team_models.md) | The four independent v2 red-team reports, retained verbatim as the audit trail. |
| [corpus_audit.md](corpus_audit.md) | Independent adversarial audit of the frozen source corpus, metadata, and clean archives (PASS). |

## Related repository references

- [`../corpus/README.md`](../corpus/README.md) — frozen source corpus, numbering,
  and section groups.
- [`../schema/section.schema.json`](../schema/section.schema.json) — JSON Schema 2.0
  for each structured factored section.
- [`../templates/model_factored.gnn.md`](../templates/model_factored.gnn.md) — canonical
  GNN factored categorical POMDP template (the legacy `model_3x3.gnn.md` is retained
  as a historical reference).
- [`../evidence/README.md`](../evidence/README.md) — evidence pipeline guide,
  output layout, and `summary.json` schema. `evidence/validation.json` is the
  authoritative validation report.
- [`../ideas/README.md`](../ideas/README.md) — generated catalog of all 46 ideas
  and links to each idea's generated `README.md`.
- [`../.github/workflows/ci.yml`](../.github/workflows/ci.yml) — continuous
  integration: unit tests on Python 3.12 and 3.14, plus validation against a
  pinned GNN checkout.
