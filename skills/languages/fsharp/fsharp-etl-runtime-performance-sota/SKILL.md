---
name: fsharp-etl-runtime-performance-sota
description: "Measure and improve F# ETL throughput and memory while retaining data, cancellation, and restart contracts."
---

# F# ETL runtime performance

Establish an end-to-end baseline with representative record sizes, skew and cold/warm storage behavior. Measure rows/bytes per second, peak managed/native memory, allocation, GC pauses, queue waits, disk spill and sink response time. A fast microbenchmark is not an end-to-end result.

Stream large inputs with owned resource lifetimes and bounded queues. Batch by bytes as well as rows. Avoid repeated enumeration, accidental full materialization and retaining an entire batch through a small closure. Large-object allocation and native provider buffers both matter.

Keep the simple implementation until evidence identifies the bottleneck. Consider arrays, local mutation, pooling, spans or value types at measured hotspots. For a pool, specify ownership, return on every path and whether sensitive data must be cleared. Do not let a buffer escape after returning it.

Tune one variable at a time and compare equal outputs under the same workload. Preserve schema, deterministic ordering where required, rejects and cancellation. A temporary-file rename can be atomic within a filesystem; crash durability additionally depends on flushing and filesystem semantics.

Retain before/after measurements and correctness checks. BenchmarkDotNet helps isolated CPU/allocation questions; use stage and whole-pipeline measurements for the production decision. Stop tuning when the agreed budget is met or the remaining limit is outside the changed stage.
