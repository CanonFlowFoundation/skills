---
name: fsharp-etl-implementation-sota
description: "Implement restartable F# ETL stages with typed contracts, explicit adapters, and retained quality evidence."
---

# F# ETL implementation

Define error types before statuses/workflows that reference them, or use a valid mutually recursive type group. Keep domain records/DUs independent of Oracle, DuckDB, filesystem and Elasticsearch APIs.

Represent extraction identity, schema version, chunk key, content hash and row count explicitly. A coordinator owns effects and feeds deterministic transformations. Return structured rejection records rather than dropping malformed rows or converting every error into an empty collection.

Use a manifest state machine for planned, started, completed and failed chunks. Commit output before publishing its completion marker. On restart validate the source snapshot and completed artifact identities before reusing work; a file's existence is not proof of completion.

Use bounded stage edges and propagate cancellation. Connections/readers, output streams and temporary paths belong to named owners. Build stable document identifiers and child ordering before parallelizing; scheduling must not change the business output.

Test a small representative pipeline with duplicate keys, null/empty values, out-of-order children, a failed sink, cancellation and restart. Reconcile input, accepted, rejected and output counts with explicit join-cardinality expectations. Keep static verifier observations separate from integration and data-quality evidence.
