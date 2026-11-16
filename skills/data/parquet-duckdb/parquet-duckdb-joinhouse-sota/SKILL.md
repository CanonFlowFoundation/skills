---
name: parquet-duckdb-joinhouse-sota
description: "Build reproducible Parquet and DuckDB transformations with explicit schemas, join cardinalities, spill budgets, and lineage."
---

# Parquet and DuckDB transformations

Read the actual DuckDB version and source schemas. Define logical types, decimal scale, timestamp semantics, nullability and schema evolution before conversion. Automatic CSV inference is exploration, not a production schema contract.

Specify each join's key and expected cardinality. Count null keys, duplicates and unmatched parents/children before assembly; a many-to-many join can multiply rows silently. Aggregate children with deterministic ordering when the downstream document contract requires it.

Set memory, temporary-directory and concurrency budgets from the actual machine and co-located workloads. Leave space for native/provider buffers and output; a memory limit is not a total-process ceiling. Inspect query plans, skew and spill rather than copying an example memory setting.

Treat filenames and SQL identifiers as structured trusted inputs. Bind values where supported, and allowlist/quote identifiers with the actual engine's rules. Avoid string interpolation of arbitrary paths into SQL.

Publish versioned artifacts with source hashes, schema/query identity, counts and rejects. Verify output content before a completion manifest. Test decimal/time/null round trips, duplicate keys, high fan-out, spill, cancellation and restart. Compare representative queries and business totals, not just file existence or total row count.

For DuckDB 2.0, distinguish embedded access from Quack/server execution, review extension/parser/trigger trust, and test binding/storage compatibility during an upgrade. Async I/O benefits depend on supported formats and execution paths. Apply untrusted-input restrictions only to that scope; trusted external-data pipelines need their permitted file/network capabilities. The 2026-11-16 research baseline is 2.0.0 LTS; verify current primary release documentation when a later task requests latest.
