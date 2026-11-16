# Data-system tradeoffs and source map

## A useful decision record

Record requirement, expected load/skew, chosen storage/encoding, consistency boundary, source of truth, derived projections, failure cases, recovery objective and an experiment that could disprove the choice. Use measured tail latency and cost under the actual workload, not only average throughput.

For a reservation, define whether overselling is prohibited, where the atomic state change lives and how retries are deduplicated. A distributed lock alone may not protect an external system after a lease expires; fencing/version checks can be required at the resource that performs the write.

For streaming, define event time, processing time, late data, ordering scope and state retention. A broker's delivery guarantee does not automatically cover an HTTP charge or email. Retain an idempotency key/transactional relation and reconcile ambiguous outcomes.

For evolution, test old writer/new reader and new writer/old reader combinations required during rollout. A schema registry is not proof every consumer tolerates a semantic field change.

## Source map

Kleppmann and Riccomini, *Designing Data-Intensive Applications*, second edition: chapters 1–2 architecture/nonfunctional requirements, 3–5 models/storage/encoding, 6–7 replication/sharding, 8 transactions, 9 distributed-system failures, 10 consistency/consensus, 11 batch, 12 streams, 13 dataflow/correctness, 14 responsibility/privacy. In the supplied PDF, p.353 discusses the boundary of heterogeneous transactions/exactly-once messaging; p.426 begins linearizability discussion. These are PDF positions; printed pages differ.

The book supplies conceptual tradeoffs. Check a chosen vendor's current contract for exact isolation, durability, retry and failover behavior; do not infer those from a product category. Public companion: [DDIA](https://dataintensive.net/).
