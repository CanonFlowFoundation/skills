# Validation record

Scope: this skill collection and its local tooling. These results do not requalify the source Assay products or certify the effectiveness of an agent following the skills.

## Collection and installation

From the repository root, run `python3 scripts/collection.py validate`.
Run `python3 -m unittest discover -s tests -v` for installation and behavior tests.

The validator checks 66 entries against skill folders and frontmatter.
It verifies regular files, local links and portable references without fetching external URLs.
The regression suite installs all 66 skills into a temporary flat destination and compares resource bytes.
It exercises category selection, dry runs, destination collisions and unknown inputs.
It tests broken references, unlisted skills, symlinks, unsafe paths and rollback after installation failures.
It also exercises command-line selection and card generation. No test installs into global agent folders.

The system skill-creator `quick_validate.py` is also run against every SKILL.md during the initial review. It checks SKILL.md format; it is not a vendored runtime dependency or a behavioral proof.

## Architecture cases

Run the [architecture checks](architecture.md) for the seven portable skills.
The tests exercise installed helpers, graph traversal, coverage, receipt identity changes, scope and paired measurements.
They use synthetic inputs. They cannot approve a release or establish productivity gains.

## Frozen review packets

Run `python3 -m unittest discover -s tests -p test_freehand.py` for the installed helper.
The cases cover both supported packet layouts and conflicting identities, prompts, files and links.
A matching packet can still contain failed tests. The helper makes no review decision.

## Executable examples

`python3 scripts/check_examples.py --output artifacts/examples.json` extracts the complete code blocks from the maintained references, then compiles/executes actual boundary cases in a temporary workspace. Ordinary invalid input, Python bool-as-int, numeric edge cases, enum state descriptions and CLI script syntax are covered where applicable.

The report lists Pass, Fail or Unavailable per lane. Missing toolchains do not count as passed. The default required lanes are Python, JavaScript and Bash; use `--require` to demand more. The C# demonstration uses ordinary records on .NET 10; it does not claim native preview-union qualification. F# uses an actual loaded .fs module. Other snippets follow their stated minimum standards rather than requiring an application toolchain upgrade.

The CI job runs validation, regression tests and example checks on Ubuntu with Python, Node and .NET installed. This repository's local review does not claim that a future hosted CI run has already passed.

Initial local results and tool versions are recorded in [validation-results.json](validation-results.json). The current database extension has its own [validation and source record](database-assays.md). Runtime logs and generated cards live under ignored `artifacts/` locally; no temporary compiler environment or package is shipped.

## Manual checks and gaps

See [routing walkthroughs](routing-review.md) for concrete request/decision checks. They were performed as a written maintainer review, not an independent agent trial. Source provenance and PDF coverage limits are in the source review/register.

No Dart/mobile, PowerShell runtime, browser/assistive-technology, full native-preview compiler, or complete Assay regression qualification is implied. A skill without a runnable code block is guidance reviewed through its workflow and counterexamples, not a test-passing implementation.
