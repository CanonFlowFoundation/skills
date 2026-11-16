---
name: oracle19c-to-elasticsearch-etl-sota
description: "Design a restartable Oracle-to-Elasticsearch bulk rebuild with snapshot, schema, document, and quality contracts."
---

# Oracle to Elasticsearch rebuild

Establish workload size, available source snapshot/undo, keys, relationships, target mapping, freshness budget and cutover requirements. Historical billion-row hardware profiles are examples, not defaults. Distinguish a bounded snapshot rebuild from CDC and ongoing synchronization.

Freeze source snapshot identity, extraction schema and document contract. Select a permitted consistent-read strategy with the Oracle operator; do not assume sufficient undo or flashback privileges. Use deterministic chunk boundaries and stable target IDs.

Separate raw extraction, typed Parquet conversion, join/document assembly and NDJSON loading. Each artifact needs source/snapshot, schema, chunk key, row/byte count and digest. Retain rejects with reason and source identity. A completed manifest refers to committed output, not merely a started process.

Define relationship cardinalities before joining. Bound queues and batches in both items and bytes; measure disk spill and resource contention. Sort child arrays by a stable business key if document determinism matters.

Load into a new versioned index with explicit mapping. Inspect every bulk item, retry only classified transient failures, and reconcile counts, IDs and representative queries before an authorized alias cutover. Restore changed operational settings even after failure.

Test restart after each stage, duplicate keys, null/empty encoding, a failed bulk item inside HTTP success and a schema change. Deliver manifest lineage, reconciliation, failure/retry evidence and remaining gaps. Do not claim exactly-once behavior from deterministic IDs alone.
