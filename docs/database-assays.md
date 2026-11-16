# PostgreSQL, DuckDB and OpenSearch extension

Reviewed 2026-11-16. Three new engineering skills bring the collection from 53 to **56**. Each is mirrored in its corresponding Assay repository, with matching reference/source bytes. The Parquet/DuckDB skill also adds the 2.0 execution-mode, compatibility and trust distinctions.

| Product baseline | Assay | Skill | Profile rules | Local unit cases | Native cases |
|---|---|---|---|---|---|
| PostgreSQL 18.7 | [PostgresAssay](https://github.com/CanonFlow-Assay/PostgresAssay) | [postgres-engineering](../skills/data/postgres/postgres-engineering/SKILL.md) | 12 | 42 passed | 8 passed |
| DuckDB 2.0.0 LTS | [DuckDBAssay](https://github.com/CanonFlow-Assay/DuckDBAssay) | [duckdb-engineering](../skills/data/duckdb/duckdb-engineering/SKILL.md) | 10 distinct; 5 pipeline / 8 untrusted | 40 passed, 2 inapplicable skipped | 11 passed |
| OpenSearch 3.9.0 | [OpenSearchAssay](https://github.com/CanonFlow-Assay/OpenSearchAssay) | [opensearch-engineering](../skills/data/opensearch/opensearch-engineering/SKILL.md) | 11 | 42 passed | 7 passed |

These are latest-stable researched baselines at the review date, not automatic future-version support. PostgreSQL 19 RC2 is a separate preview lane. The Assay source revisions and consulted-file digests are recorded in source-register.json.

## What agents gain

The skill supplies context-sensitive design/operation guidance. The Assay checks the finite typed predicates in a supplied snapshot and executes explicitly configured behavior commands. Stable rule IDs, explanation, missing-evidence states, source/config/test/producer identities, bounded execution, source drift checks and canonical raw receipts make the feedback inspectable and repeatable. An additive assessment retains the original receipt.

No snapshot collector truth, live production state, arbitrary SQL semantics, query performance, privilege inheritance, PKI, HA, recovery or search quality is inferred from a clean configuration. Separate tests are required for those claims. PostgreSQL/OpenSearch native fixtures intentionally use private test-only insecure configurations: their semantic tests passed while the strict production snapshot correctly remained Fail. DuckDB's retained native snapshot and tests passed the selected profile. This distinction is preserved rather than normalizing every receipt to green.

## Research conclusions

The per-skill source ledgers combine versioned primary documentation with Reddit, Medium, Substack and specialist/engine-author material. Articles propose failure cases; they do not automatically admit universal rules. Paywalled previews and alpha/version-specific measurements are identified. OpenSearch Substack searches yielded no sufficiently relevant general operational source; maintainer and specialist sources were used instead of fabricating one.

Important corrections include lock acquisition for additive PostgreSQL migrations, supported logical-backup use, protocol/version-sensitive prepared statements in transaction pooling, whole-process DuckDB memory versus managed limits, distinct Quack execution ownership, OpenSearch per-item bulk failure and contextual shard/refresh/merge settings.

## Collection checks

All 56 skills pass catalogue/frontmatter/local-reference validation and the system skill-creator format validator. The 18 installer/helper regressions pass, including a flat install with byte-preserved resources for all 56 skills. The three Assay skill mirrors were compared byte-for-byte with the central copies.

Initial language-example results in validation-results.json remain scoped to their original unchanged examples; this extension does not claim new Dart/mobile, PowerShell, browser, Quack/S3, HA or production-load qualification. Each Assay retains its separate native/unit/source evidence and hosted CI result.
