# Backend surveys

Run these commands from the repository root with Python 3.14 and a GNN checkout
whose CLI lists the survey command. The existing pinned release workflow is
independent of this optional analysis.

```sh
PY="$GNN_HOME/.venv/bin/python"
GNN="$GNN_HOME/.venv/bin/gnn"
"$PY" scripts/stage_survey.py evidence/survey-input
"$GNN" survey evidence/survey-input/models --output-dir evidence/source-survey --workers 2
"$PY" scripts/stage_survey.py evidence/joint-input --joint
"$GNN" survey evidence/joint-input/models --frameworks rxinfer,bnlearn --output-dir evidence/joint-survey --workers 2
```

Each destination must be new. Use `--codes M01,M02` for a small batch.
Point GNN at the staged models directory to keep section YAML out of discovery.
The default copies only the original model bytes. Each file has a unique stem.
The adjacent sources.json maps each code and original digest to the actual
input digest and representation. Keep these exploratory runs separate from
the committed evidence. Use trusted inputs and review the local GNN execution
and sandbox settings before running generated programs.

The joint option uses the corpus parser to compose categorical likelihoods,
action-first transitions, additive log preferences, initial priors and habits.
It parses the result again and requires exact equality of all five tables
before writing. It preserves the declared horizon and gamma. The derived
model loses the named factor and modality axes. A backend may ignore policy
parameters or use fixed controls. Record those boundaries and report original
refusals separately from derived execution. A successful joint run does not
certify native factored inference, policy agreement or empirical predictions.
