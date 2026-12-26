# Canonical formalisms, auto-numbering, and worked examples

This document is the contract for `src/gnn_a16z_2027/formalisms.py` and
`scripts/build_worked_examples.py`.  The registry is the single source of truth
for the family definitions, gates, protocols, symbol table, and display
equations used by the v3 paper, the catalog, and the worked-example evidence.
Numbers are generated; callers must not type `Definition 3` or `(7)` by hand.
Worked examples cover two steps: the t=0 policy arithmetic (with EU and IG term
decompositions) and the t=1 Bayesian belief update, both checked against the
committed PyMDP rollout.

> **Epistemic caveat.** Every model is an illustrative factored categorical POMDP
> with hand-authored prior matrices (two named state factors, 2–4 observation
> modalities, 2–4 actions; joint states and observations bounded at twelve).  The gates and protocols describe the
> repository's design and evidence pipeline.  They do not make the models
> empirical forecasts, calibration evidence, or tests of any a16z thesis.

## 1. Registry content and numbering scheme

`build_formalism_registry()` returns an immutable `FormalismRegistry` with one
numbering counter per display category and a single global equation counter:

| Category | Count | Numbering | Typical labels |
| --- | ---: | --- | --- |
| `table` | 1 | `Table 1` | `table:symbols` |
| `definition` | 9 | `Definition 1` … `Definition 9` | `def:generative-model`, `def:belief-updating`, …, `def:two-step-verification` |
| `gate` | 1 | `Gate 1` | `gate:quality` |
| `protocol` | 2 | `Protocol 1`, `Protocol 2` | `protocol:refinement-evidence`, `protocol:interop-evaluation` |
| `equation` | 23 | `(1)` … `(23)`, sequential across the whole registry | `eq:sample-path`, `eq:t1-posterior`, … |

The canonical entry order is: symbol table, Definitions 1–9, Gate 1, Protocols
1–2.  Equations are numbered globally in that order:

| Equations | Definition |
| --- | --- |
| (1)–(2) | 1. Generative model |
| (3)–(4) | 2. Variational belief updating |
| (5)–(7) | 3. Predicted distributions and expected utility |
| (8)–(10) | 4. Expected state information gain |
| (11)–(13) | 5. Negative expected free energy and policy posterior |
| (14)–(15) | 6. Preference gain |
| (16)–(18) | 7. Normalized entropy diagnostics |
| (19)–(21) | 8. Interoperability response rate and coverage |
| (22)–(23) | 9. Two-step belief update and arithmetic verification |

Filtering a render (`kinds=("gate",)`) never renumbers: Gate 1 remains Gate 1,
and equations retain their canonical global numbers.  LaTeX rendering therefore
emits explicit `\tag{...}` values rather than relying on the surrounding
document's own equation counter.  Equations are nested inside their host
definitions, so `kinds=("equation",)` selects the definitions that carry
equations rather than inventing standalone equation entries.

### Registry schema

Each `FormalismEntry` has:

| Field | Meaning |
| --- | --- |
| `id` | Stable slug, e.g. `generative-model` |
| `kind` | `definition`, `gate`, `protocol`, `equation`, or `table` |
| `number` | Generated number within the category |
| `label` | Stable cross-reference label, e.g. `def:generative-model` |
| `tag` | Display tag, e.g. `Definition 1` |
| `title` | Human title (may contain inline `$...$` math) |
| `statement_md` | Markdown statement with `[[kind:id]]` cross-reference placeholders |
| `latex_body` | Optional raw LaTeX body for non-equation objects (currently unused) |
| `equations` | Generated `Equation` objects with `id`, `latex_body`, `number`, `label` |
| `symbols` | Optional symbol slugs for a short "Symbols" line |
| `caveat` | Optional caveat rendered as a block quote / `quote` |
| `source_refs` | Repository files that define or justify the entry |
| `rows` | Optional `(symbol, meaning)` rows for the symbol table |

Each `Equation` has `id`, `latex_body`, `number`, and `label`.  `equation.display`
is `(N)`.

Labels are stable; numbers are not part of the stable API.  If new definitions
or equations are inserted, all later numbers shift by design, while labels and
prose built from `resolve_ref`/`resolve_placeholders` stay correct.

## 2. Rendering API

```python
from gnn_a16z_2027.formalisms import (
    build_formalism_registry,
    model_equations_for,
    render_formalisms_latex,
    render_formalisms_markdown,
    resolve_placeholders,
    resolve_ref,
)

registry = build_formalism_registry()
registry.counts()            # {'definition': 8, 'gate': 1, ...}
registry.numbering()         # machine-readable labels and numbers
registry.find("eq:predicted-state").number   # 5
registry.resolve_ref("def:generative-model") # 'Definition 1'
registry.resolve_ref("eq:predicted-state")   # 'Equation (5)'
registry.resolve_ref("eq:predicted-state", style="short")  # '(5)'
registry.resolve_ref("eq:predicted-state", fmt="latex")    # '\\eqref{eq:predicted-state}'
resolve_placeholders("See [[def:generative-model]] and [[eq:predicted-state]].")
# 'See Definition 1 and Equation (5).'
```

### Markdown / HTML route

```python
markdown = render_formalisms_markdown(registry)
markdown_gate = render_formalisms_markdown(registry, kinds=("gate",))
```

`render_formalisms_markdown` emits numbered headings such as
`### Definition 1: …` and display math of the form

```markdown
$$
q(o \mid u) = \sum_{s'=0}^{2} A[o,s']\,q(s' \mid u)
\qquad \text{(6)}
$$
```

The number lives *inside* the math as `\text{(6)}`, so it survives the
repository's Pandoc Markdown → MathML/HTML route as well as the PDF route.  For
a LaTeX-oriented Markdown build where right-aligned amsmath tags are preferred,
use `equation_style="tag"`; that emits `$$ … \tag{6} $$`.  The `tag` style
requires amsmath and may not number correctly under MathML, so `annotated` is
the default.

`render_entry_markdown(entry, registry)` renders one entry.  All statements
resolve `[[kind:id]]` placeholders before output.

### LaTeX/PDF route

```python
latex = render_formalisms_latex(registry)                 # all entries
latex_defs = render_formalisms_latex(registry, kinds=("definition",))
```

Each equation is emitted as a real environment with an explicit tag and label:

```latex
\begin{equation}
q(o \mid u) = \sum_{s'=0}^{2} A[o,s']\,q(s' \mid u)
\tag{6}\label{eq:predicted-observation}
\end{equation}
```

Cross-references resolve to `\eqref{eq:...}` for equations and
`\hyperref[def:...]{Definition 1}` (or the analogous gate/protocol/table form)
for entries.  Requirements: `amsmath` for `\tag`/`\eqref` and `hyperref` for
`\hyperref`.  Pandoc's default LaTeX template loads both when needed.  A
standalone build can show harmless hyperref "destination equation.N already
used" warnings because `\tag` numbers equations without stepping the global
equation counter.  Labels and `\eqref` still resolve through unique amsmath
anchors; add `\hypersetup{hypertexnames=false}` (or an equivalent document
setting) if the PDF log must stay warning-free.

The module does not attempt to convert arbitrary Markdown to LaTeX.  It handles
the constructs the registry actually uses: paragraphs, ordered lists, inline
math, code spans, bold, and italic.  Statements should therefore stay within
that subset.

### Contract for `paper.py` and `catalog.py`

- Build the registry once and pass it to renderers; do not hand-maintain a
  second list of definitions or gate thresholds.
- In narrative Markdown, write `[[def:...]]`, `[[gate:...]]`,
  `[[protocol:...]]`, or `[[eq:...]]` and call `resolve_placeholders`.
- In LaTeX output, call `resolve_placeholders(..., fmt="latex")` or use
  `render_formalisms_latex` directly.
- If a subset is rendered (e.g. only gates in a results section), numbers stay
  canonical; cross-references still point at the full registry.
- The catalog can use `registry.numbering()` to list definitions/gates and
  `render_entry_markdown` for per-section expansions.  It should not renumber.

## 3. Per-model instantiated equations

```python
equations = model_equations_for(
    section,          # loaded section.yaml
    matrices,         # {"A": ..., "B": ..., "C": ..., "D": ..., "E": ...}
    gamma=16.0,
    q0=None,          # defaults to D; pass simulation beliefs[0] to match the worked example
)
equations.as_markdown()   # #### Instantiated one-step EFE equations for M01
equations.as_latex()      # \tag{M01.1} ... \label{eq:M01.1}
equations.resolve_ref("eq:M01.3")  # 'Equation (M01.3)'
```

The set contains five auto-numbered equations, `M01.1`–`M01.5`:

1. prediction `q_u(s') = B[u] q_0` and `q_u(o) = A q_u(s')`;
2. the Bayesian belief update for `t=0` and `t>=1`;
3. expected utility with the model's `C` values;
4. expected state information gain;
5. `neg-EFE` and the policy posterior with the model's `gamma` and `E` values.

These are the shared family equations instantiated for the model, not fitted
model-specific laws.  The generated title says so explicitly.  State,
observation, and action names from `section.yaml` are included as an index
legend.

## 4. Worked two-step examples (t=0 policy and t=1 belief update)

`scripts/build_worked_examples.py` reads committed evidence only; it does not
re-run PyMDP or import numpy/pandas/matplotlib.  For each model it reads:

- `evidence/models/<code>/extracted.json` for `A`, `B`, `C`, `D`, `E`;
- `evidence/models/<code>/simulation.json` for the first two observations,
  `beliefs[0]` and `beliefs[1]` (posteriors after those observations), PyMDP's
  `expected_free_energy[0]`, `policy_posterior[0]`, the sampled actions, and
  `model_parameters.gamma` (default 16.0);
- `ideas/Mxx_<slug>/section.yaml` for labels and metadata.

At `t=0`, for every action `u`, it computes:

```
q(s'|u) = B[u] q_0
q(o|u)  = A q(s'|u)
EU(u)   = sum_o q(o|u) C[o]
eu_terms[o] = q(o|u) C[o]
IG(u)   = sum_{s',o} q(s'|u) A[o,s'] ln(A[o,s'] / q(o|u))
ig_terms[s'][o] = q(s'|u) A[o,s'] ln(A[o,s'] / q(o|u))     (0 if joint or marginal is 0)
ig_by_observation[o] = sum_{s'} ig_terms[s'][o]
neg-EFE(u) = EU(u) + IG(u)
q(pi=u) = softmax(gamma * neg-EFE + ln E)[u]
prior-predictive expected preference = sum_o (A D)_o C[o]
```

At `t=1`, using the recorded first action `u_0 = actions[0]` and second
observation `o_1 = observations[1]`, it computes:

```
p_1(s)   = sum_{s_0} B[u_0, s, s_0] q_0(s_0)
q(o_1|.) = A p_1
q_1(s)   proportional to A[o_1, s] p_1(s)   (normalized)
```

These are the two auto-numbered equations (22)–(23) of
`def:two-step-verification` in the formalism registry.  The builder also records
prediction vectors, selected-action labels, whether the sampled action is the
computed argmax (ties allowed), and short interpretations composed from the real
values and labels.  The interpretations explicitly say these are numerical
consequences of illustrative matrices, not forecasts.

### Verification

`expected_free_energy[0]`, `policy_posterior[0]`, and `beliefs[1]` are PyMDP
float32 outputs; the recomputation uses float64.  The builder checks the
t=0 policy maxima and the t=1 belief maximum against `TOLERANCE = 1e-5` and
raises `WorkedExampleError` on any excess; it also verifies that the EU terms
sum to `EU(u)` and the IG terms sum to `IG(u)` within `1e-9`, and rejects
non-finite values.  Nothing is clamped, skipped, or silently defaulted.

Observed on the committed evidence (2026-12-25):

| Quantity | Value |
| --- | ---: |
| models | 46 |
| `all_checks_passed` | true |
| max abs neg-EFE error | 4.82e-07 |
| max abs policy-posterior error | 7.21e-07 |
| max abs t=1 belief-update error | 9.41e-08 |

### Commands

```sh
# Default: all 46 models, committed output paths
python scripts/build_worked_examples.py --verbose

# Development subset
python scripts/build_worked_examples.py --codes M01,M02 --out-dir /tmp/wx \
  --summary-out /tmp/wx/summary.json

# Verify committed files against a fresh recomputation without writing
python scripts/build_worked_examples.py --check
```

CLI options: `--codes/-c`, `--all` (explicit default), `--out-dir`,
`--summary-out`, `--evidence-dir`, `--ideas-dir`, `--tolerance`, `--check`,
`--verbose`.  Relative paths resolve from the repository root.

### Per-model JSON

`evidence/worked_examples/Mxx.json` has `schema_version: "1.1"`, model metadata,
`gamma`, `labels`, `t0`, `t1`, `check`, and `sources`.  The `t0` object contains
`prior_D`, `posterior_q0`, `prior_predictive_expected_preference`,
`observed_preference_C_o0`, one row per action with predictions, scalar values
and the `expected_utility_terms`, `info_gain_terms` (3×3), and
`info_gain_by_observation` decompositions, the selected and
highest-probability actions, the two maximum errors, and the interpretation.
The `t1` object contains the recorded `action_index`/`action_label` and
`observation_index`/`observation_label`, `predicted_next_state`,
`predicted_observation`, `unnormalized_posterior`, `posterior_q1`, `pymdp_q1`,
`max_abs_belief_error`, and an interpretation.  Per-model files contain no
timestamps, so they are byte-reproducible.  The aggregate
`evidence/worked_examples_summary.json` (schema 1.1) adds `generated_at`,
`max_abs_t1_belief_error`, and per-model compact fields including `t1_action`,
`t1_observation`, and `max_abs_t1_belief_error`; it is the only file with a
timestamp.

## 5. Tests

`tests/test_formalisms.py` covers:

- category counts, sequential equation numbers, unique labels;
- long/short/LaTeX reference resolution and placeholder substitution;
- Markdown and LaTeX rendering, including that no `[[...]]` placeholders leak;
- filtered rendering preserving canonical numbers;
- per-model equation numbering, labels, and invalid-matrix rejection;
- a synthetic worked two-step example checked against an independent hand
  calculation (including EU/IG decompositions and the t=1 update);
- loud failure when PyMDP t=0 EFE evidence or the t=1 prior belief is perturbed
  beyond tolerance;
- anti-hardcoding (changing `A` changes the worked numbers);
- determinism of per-model documents;
- all 46 real models passing, and committed evidence matching a fresh
  recomputation.

Run with the project virtual environment (PyYAML/pytest/ruff; no GNN, PyMDP,
numpy, or matplotlib required):

```sh
PYTHONPATH=src .venv/bin/python -m pytest tests/test_formalisms.py -q
.venv/bin/python -m ruff check \
  src/gnn_a16z_2027/formalisms.py scripts/build_worked_examples.py tests/test_formalisms.py
```

In a GNN checkout environment, the same commands work with
`$GNN_HOME/.venv/bin/python`.

## 6. Design limits

- The registry is a small data registry plus renderers, not a general
  typesetting engine.  Statements must stay within the supported Markdown
  subset (paragraphs, ordered lists, inline math, code, bold, italic).
- Markdown/HTML numbering is in-math (`\text{(N)}`) for MathML reliability;
  LaTeX numbering is native `\tag`/`\label`.  Both derive from the same registry
  number.
- `model_equations_for` defaults `q0=D`.  To match a committed worked example,
  pass the simulation's `beliefs[0]` explicitly.
- Worked examples are t=0 policy and t=1 belief-update snapshots from the
  committed seed-0 rollouts.  They are consistency evidence for the formulas and
  matrices, not a new simulation, an empirical validation, or a forecast.
