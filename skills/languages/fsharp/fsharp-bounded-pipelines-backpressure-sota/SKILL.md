---
name: fsharp-bounded-pipelines-backpressure-sota
description: "Design F# producer-consumer stages with measurable capacity, backpressure, completion, and failure ownership."
---

# Bounded F# pipelines

Describe every edge: item schema, maximum items and bytes, writer/reader ownership, order, overflow policy and cancellation. A bounded item count is insufficient when individual records can grow without limit.

Use a bounded Channel or suitable Dataflow block when its completion/error contract matches the task. MailboxProcessor queues are not automatically bounded; admission control must occur before posting if memory bounds matter. Avoid an unbounded staging list in front of a bounded queue.

Define normal completion: producer completes its writer, consumers drain, and the coordinator awaits them all. On fault cancel related work and observe all tasks; retain the root failure and partial progress. Define whether a cancelled batch can be replayed safely.

Choose capacity from measured service rate, latency and record size; do not reuse an example worker count as a deployment default. Track queue depth, bytes, wait time and per-stage throughput to distinguish useful buffering from hidden overload.

Verify saturation, a slow sink, a consumer failure while the producer is blocked, cancellation and restart. The test should assert completion and capacity behavior without relying on arbitrary sleeps. Backpressure controls resource usage; it does not guarantee transactionality or exactly-once writes.
