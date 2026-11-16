---
name: etl-data-quality-observability-sota
description: "Define ETL reconciliation, rejects, lineage, and operational measurements tied to explicit data contracts."
---

# ETL quality and observability

Define quality in terms of the consuming business contract: completeness, valid values, uniqueness, referential integrity, timeliness and expected transformations. Each rule needs scope, denominator, threshold, owner and an action on failure. A successful process exit is not a quality assessment.

Reconcile input = accepted + rejected where that relationship applies. For joins/aggregations write the actual cardinality and conservation rules rather than requiring output count to equal input count. Track duplicates and intentionally filtered records explicitly.

Retain source snapshot, schema/code/config identities, stage artifact hashes and reason-coded rejects. Redact sensitive values while retaining enough identity for authorized investigation. Logs and timestamps record execution; deterministic content artifacts and canonical receipts have different reproducibility contracts.

Observe throughput, bytes, queue waits, memory/spill, retries, latency distributions and failed-item rates. Compare measurements under equivalent workloads. Do not confuse a lower error count caused by missing coverage with improved quality.

Exercise restart, partial output, source drift and stale manifests. A completion marker must reference committed verified bytes. Deliver the quality results, operational evidence, missing coverage and recovery decision separately; do not average an unavailable required check into a green score.
