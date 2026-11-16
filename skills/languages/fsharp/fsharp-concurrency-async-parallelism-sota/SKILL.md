---
name: fsharp-concurrency-async-parallelism-sota
description: "Choose and implement F# task, async, streaming, and parallel computation with explicit cancellation and lifetime ownership."
---

# F# concurrency and parallelism

First classify the workload: independent I/O, CPU work, sequential state, or a stream of variable-size records. Use `task` for Task-based APIs and `async` where existing composition/cancellation supports it. Neither abstraction makes blocking work non-blocking.

Use an explicit concurrency limit for independent calls. Specify cancellation propagation, first-failure behavior, partial results, ordering and who awaits every started operation. A timeout waiting for work does not prove the work stopped.

For streams, choose an abstraction with a clear enumerator/resource lifetime. `seq` is lazy and synchronous; `IAsyncEnumerable` is asynchronous but does not imply prefetch, bounded memory or parallelism. Dispose enumerators on success, rejection, fault and cancellation.

For CPU work, measure parallel speedup and avoid oversubscription of database/IO workers. Preserve deterministic output order when required. A shared mutable accumulator needs synchronization or partition-local ownership.

Use built-in Task/Async/Channels before adding a concurrency library unless its required semantics improve the design. Read the actual library's cancellation and completion contract. Test a cancelled producer, failed consumer and saturated queue, not just a successful batch.
