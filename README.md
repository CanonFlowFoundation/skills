# CanonFlow skills

66 portable skills for software development, architecture, verification, data engineering, knowledge systems and technical communication.

The collection builds on 40 skills from [functional-skills](https://github.com/ArunNotFound/functional-skills/tree/f9909563a3607c7f15bada12a8ac83020f1038aa) and lessons from CanonFlow Assay. Keep the project’s existing tools and permission boundaries.

Use the [architecture guide and Gantt plan](docs/architecture.md) to choose among seven independent skills. Start with one change and its affected consumers.

Use [cf-distill](skills/engineering/research/cf-distill/SKILL.md) to turn research into reuse decisions and testable proposals.
The [VERA example](skills/engineering/research/cf-distill/references/vera.md) traces a counting error to a proposed acceptance test.

Use [cf-freehand](skills/engineering/verification/cf-freehand/SKILL.md) for long handoffs and repair reviews.
It works with existing tools. It requires no model account or Freehand installation.

## Find a skill

Browse the [complete catalogue](docs/catalog.md), [migration map](docs/migration-map.md) or machine-readable [catalog.json](catalog.json).

```text
skills/
  languages/       fsharp csharp typescript javascript python rust swift kotlin java cpp dart
  data/            pipelines oracle postgres duckdb parquet-duckdb opensearch search retrieval governance architecture
  knowledge/       ontologies graphs memory
  engineering/     architecture domain-modeling research verification security
  systems/linux/
  automation/      bash powershell
  communication/   web technical-english ux
```

Each named skill folder contains `SKILL.md` and only the references/resources it uses. Skills are self-contained after installation; other skills are optional companions. Automatic selection remains available through normal skill discovery; this repository adds no explicit-only invocation policy.

```sh
python3 scripts/collection.py list
python3 scripts/collection.py list --category languages/fsharp
python3 scripts/collection.py list --category engineering/architecture
python3 scripts/collection.py list --category knowledge --json
```

## Install selected skills

Requires Python 3.10 or later, with no third-party Python packages. Clone this repository, then run commands from its root. The installer flattens category folders into individual skill directories; do not assume an agent scans arbitrary nested repository folders.

```sh
git clone https://github.com/CanonFlowFoundation/skills.git
cd skills
python3 scripts/collection.py install --category languages/fsharp --dest "$HOME/.codex/skills" --dry-run
python3 scripts/collection.py install --category languages/fsharp --dest "$HOME/.codex/skills"
python3 scripts/collection.py install --skill ontology-engineering --skill security-evidence --dest "$HOME/.codex/skills"
```

`--category` matches that category and descendants. Repeat it or `--skill` to combine selections. Use `--all` only when the whole collection is wanted. A SKILL.md-compatible host can use its own skill destination, for example `--dest "$HOME/.claude/skills"`; host-specific invocation behavior should be checked in that host. No editor settings, global instructions, services or packages are modified.

The installer refuses existing target skill folders, so it cannot silently overwrite personal skills. Back up/reconcile an existing skill explicitly before replacing it. All collisions are checked before copying. Copies are staged and installation failure attempts to remove folders published by that invocation. This assumes a trusted local filesystem with no concurrent replacement of destination paths; it is not a hostile-filesystem sandbox. `--dry-run` creates no destination. Installing skills does not execute their bundled scripts.

## What the guidance claims

Language advice follows the actual compiler/runtime and framework. For example, CsAssay's native lane requires its own .NET 11 preview toolchain; unrelated C# projects are not required to migrate. Python/Rust/Swift lexical observations are not semantic proofs. Dart's source placeholder remains non-operational; the new Dart/Flutter skill is authoring guidance, not a promotion of that producer's pending qualification.

Verifier readiness, static observations, executed verification and application acceptance remain distinct. Missing evidence is visible. The security skill does not certify security, the web skill does not certify WCAG conformance, and the writing skill does not include an ASD-STE100 dictionary or claim compliance.

## Sources and scope

See the [source register](docs/source-register.json) for source revisions, reviewed file digests and all ten local PDF identities. The [source review](docs/source-review.md) explains duplicate/rendering treatment, source coverage and attribution. Public content is original synthesis and adapted user-authorized skill material; no PDFs, extracted book chapters, credentials, private source, local toolchains or Assay artifacts are included.

The [database extension](docs/database-assays.md) connects the PostgreSQL, DuckDB 2.0 and OpenSearch skills to their Assay profiles, broader research and native validation evidence.

## Validate and contribute

```sh
python3 scripts/collection.py validate
python3 -m unittest discover -s tests -v
python3 scripts/check_examples.py --output artifacts/examples.json
```

See [contributing](CONTRIBUTING.md), [validation evidence](docs/validation.md) and the [retrospective](docs/retrospective.md). CI checks catalogue integrity, install behavior and examples using available toolchains; unavailable lanes are reported explicitly. It does not run the Assay product suites or prove model routing/skill effectiveness.

Apache-2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
