---
name: elasticsearch-ndjson-bulk-load-sota
description: "Load Elasticsearch NDJSON with deterministic IDs, per-item result handling, bounded retries, and reviewed index cutover."
---

# Elasticsearch bulk loading

Read the cluster version, mapping, routing, authentication and current write/alias contract. Separate full rebuild from updates/deletes/CDC. Define deterministic IDs and routing together; the same ID under a different routing key can behave as a different document.

Emit valid bulk action/source lines with the required trailing newline and UTF-8 encoding. Bound each request by bytes and action count; one large document can exceed an item-only limit. Apply backpressure to document assembly.

HTTP success is not bulk success. Inspect every item and retain its source/action identity. Retry only failed items whose status and operation are retryable, using bounded attempts/backoff/jitter. Mapping/validation errors need a reject/remediation path. A timeout after sending can have an ambiguous outcome; use the operation's idempotency semantics.

Change refresh interval/replicas only when authorized and safe for the deployment. Record original values and restore them on success or failure. Do not automatically force-merge or disable redundancy as a generic optimization.

Before alias cutover reconcile accepted/rejected counts, IDs, routing, mappings and representative queries against the expected source snapshot. Preserve old-index rollback under the agreed retention policy. Test mixed item outcomes, 429s, timeouts, cancellation and restart without reloading already-confirmed failures as successes.
