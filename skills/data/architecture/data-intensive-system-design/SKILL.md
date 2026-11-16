---
name: data-intensive-system-design
description: "Design or review data systems using workload, consistency, evolution, recovery, and operational tradeoffs."
---

# Data-intensive system design

State the workload and nonfunctional requirements before choosing a database: read/write shape, skew, data size, latency percentiles, availability, loss/recovery objectives and maintenance constraints. Distinguish the system of record from derived indexes and caches.

Choose the simplest deployment and data model that meets the requirement. Single-node, distributed, relational, document, graph and analytical designs have different costs; none is the universal modern default. Record where schema and ownership are enforced.

Specify replication and partitioning semantics, not just topology. Define the consistency and transaction boundaries required by each operation. A replicated write, transaction isolation, linearizable read and durable commit are different guarantees.

Design schema/encoding changes for old and new readers/writers. Treat batch, streams, CDC, outbox and derived views as explicit dataflow with replay, deduplication and reconciliation. An exactly-once claim must name its boundary and assumptions, especially across external side effects.

Exercise failures: lost response after commit, duplicate delivery, reorder, stale replica, partition, disk-full, consumer restart and a schema change. Recovery and observability are design inputs, not additions after the happy path works.

Read [tradeoff and failure decisions](references/tradeoffs.md) for architecture work. Deliver the chosen guarantees, alternatives, operational budgets, failure/recovery behavior and evidence needed to validate them.
