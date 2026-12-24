# Documentation

Documentation index for `gnn-a16z-2027`. Start with the repository
[`README.md`](../README.md) for the project overview and quick start, and
[`AGENTS.md`](../AGENTS.md) for the ground rules.

| Document | What it covers |
| --- | --- |
| [model_authoring.md](model_authoring.md) | Authoring contract for one idea directory: `section.yaml` fields, canonical GNN 3x3x3 model layout, validation, and commit rules. |
| [architecture.md](architecture.md) | How the corpus, 46 idea modules, validation, evidence, interoperability, and manuscript fit together; file map; single-writer workflow; how to add or revise one idea. |
| [claims_and_limits.md](claims_and_limits.md) | What the illustrative models and their validation do and do not establish; source fidelity, attribution, and tradeoffs of the fixed 3-state family. |
| [verification.md](verification.md) | Verification ladder from schema checks to the catalog drift gate: exact commands, environment variables, what each step proves, failure modes, and why "green is not proof". |
| [corpus_audit.md](corpus_audit.md) | Independent adversarial audit of the frozen source corpus, metadata, and clean archives. |

## Related repository references

- [`../corpus/README.md`](../corpus/README.md) — frozen source corpus, numbering,
  and section groups.
- [`../schema/section.schema.json`](../schema/section.schema.json) — JSON Schema
  for each structured section.
- [`../templates/model_3x3.gnn.md`](../templates/model_3x3.gnn.md) — canonical GNN
  3x3x3 model template.
- [`../evidence/README.md`](../evidence/README.md) — evidence pipeline guide,
  output layout, and `summary.json` schema. `evidence/validation.json` is the
  authoritative validation report.
- [`../ideas/README.md`](../ideas/README.md) — generated catalog of all 46 ideas
  and links to each idea's generated `README.md`.
- [`../.github/workflows/ci.yml`](../.github/workflows/ci.yml) — continuous
  integration: unit tests on Python 3.12 and 3.14, plus validation against a
  pinned GNN checkout.
