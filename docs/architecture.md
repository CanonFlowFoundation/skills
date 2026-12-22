# Architecture checks with less review work

Start with one question. Choose only the skills that answer it.
A routine wording edit can stay in the normal review workflow.

## Choose an entry point

- [Architecture blueprint](../skills/engineering/architecture/cf-architecture-blueprint/SKILL.md) turns one decision into a brief for both readers.
- [Change impact](../skills/engineering/architecture/change-impact-analysis/SKILL.md) traces affected consumers across two graphs.
- [Verification planning](../skills/engineering/architecture/verification-planning/SKILL.md) compares optional checks after reserving mandatory coverage.
- [Context budgeting](../skills/engineering/architecture/context-budgeting/SKILL.md) measures total input and reviewer effort.
- [Failure memory](../skills/engineering/architecture/failure-memory/SKILL.md) retrieves the relevant regression while preserving unresolved cases.
- [Decision inheritance](../skills/engineering/architecture/decision-inheritance/SKILL.md) checks scope and expiry for one approved decision.
- [Evidence reuse](../skills/engineering/architecture/evidence-reuse/SKILL.md) compares identities after independent receipt validation.

Each skill works after a flat installation. Preview an installation from the repository root.

```sh
python3 scripts/collection.py install --skill change-impact-analysis --dest "$HOME/architecture-preview" --dry-run
python3 scripts/collection.py install --category engineering/architecture --dest "$HOME/architecture-preview" --dry-run
```

Choose the destination for your agent. Remove `--dry-run` only when you want to install.
The installer refuses existing folders. Select individual skills if you already have the blueprint.
The six optional Python modules take normalized data. They require no third-party libraries.
Run the installed examples and counterexamples from the repository root with the test command below.

```sh
python3 -m unittest discover -s tests -p test_architecture.py -v
```

## Try one question

Which consumers depend on a shared import?
Run this example from the collection root. Each edge points from consumer to input.

```sh
cd skills/engineering/architecture/change-impact-analysis
python3 -B - <<'PYTHON'
from scripts.impact import impact
graph = {"shared": (), "core": ("shared",), "api": ("core",)}
print(impact(graph, graph, {"shared"}))
PYTHON
```

The result includes the path from `shared` through `core` to `api`.
A missing project needs investigation. The helper cannot discover unlisted consumers.
Inspect each module's examples for its input contract. Run its doctests from the chosen skill directory.

```sh
python3 -B -m doctest scripts/*.py
```

## Six-week pilot

These proposed weeks run from 4 January to 12 February 2027. They create no standing gates.
Only use the measurements needed to decide whether the workflow helps.

```text
Week                              1    2    3    4    5    6
Reproduce a known failure        [==]
Review scope and exceptions           [==]
Trace consumers and graph changes          [=======]
Compare full and brief task packets        [============]
Replay frozen data checks                  [=======]
Compare plans and receipt eligibility                [=======]
```

First reproduce the failure with existing tests unchanged.
Then review the decision and its allowed exceptions.
During the trial, execute the full checks and record the proposed shorter plan separately.
Review the combined evidence before deciding whether to change the workflow.

## Worked comparison

An unused reference entered the same domain through two different files.
The project-level test caught the direct declaration but missed the shared import.
The effective graph included both references. An assembly-only test can also miss an unused reference.
Use the [worked brief](../skills/engineering/architecture/cf-architecture-blueprint/references/example.md) to reproduce the distinction.

Preserve every mandatory check. Report unobserved consumers beside known violations.
Count follow-ups and repair time before deciding whether the shorter brief helped.
A cheaper plan with a missing critical finding fails the trial.
