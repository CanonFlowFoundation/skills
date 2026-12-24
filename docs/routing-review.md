# Manual request walkthroughs

These are a maintainer's scenario review of the written guidance. They are not independent agent execution, automated semantic tests or claims of measured routing accuracy.

| Realistic request | Relevant skill | Decision retained in the final guidance |
|---|---|---|
| Fix an EF-backed .NET 8 order rejection | functional-csharp | Inspect its compiler; retain framework shell and existing outcomes; do not apply CsAssay's .NET 11 prerequisite to this application. |
| Build an Argu CLI and keep an existing meaningful default | fsharp-argu-idiomatic-cli | Retain the default, separate parse/application/exit, test actual process help and errors. |
| Validate a Python quantity from JSON | idiomatic-python | Reject bool despite its int subclass relation; annotations/NewType alone are not validation. The runnable example exercises this. |
| Map every upload to a Promise and await all | idiomatic-javascript | Bound work and define cancellation/partial success; preserve JavaScript. |
| Catch failures in a cancelled Kotlin request | idiomatic-kotlin | Propagate CancellationException before translating expected adapter errors. |
| Review a Swift actor's payment-and-stock workflow | idiomatic-swift | Account for reentrancy across await; isolation alone does not establish the business protocol. |
| Add limits to a Linux host that uses an older controller layout | linux-process-cgroups-sota | Detect actual cgroup version/controllers rather than assuming v2 everywhere. |
| Replace a remote server's firewall rule | linux-networking-sota | Use its current manager; preserve a recovery path without flushing unrelated rules. |
| Bulk endpoint returned HTTP 200 with one failed item | elasticsearch-ndjson-bulk-load-sota | Inspect every item, retain failure identity and retry only the relevant retryable action. |
| An OWL record has no owner field | ontology-engineering | Missing assertion is not false under open-world semantics; input shape validation is separate. |
| Three architecture files repeat the same assertion | estate-memory-architecture | Retain provenance/rendering identities; do not count them as independent corroboration. |
| New feature passes after deleting an old failing test | application-change-lifecycle | Retain the baseline requirement/test and actual failure; do not redefine green. |
| Clean scanner result with missing required test evidence | evidence-bounded-verification | Preserve missing evidence and the producer's verdict semantics; no invented Pass. |
| Compare vector retrieval to lexical search | retrieval-evaluation | Freeze held-out needs and judgments, use equal scope/budget, and report relevance separately from answer support and leakage. |

## Choosing a review method

Use `cf-freehand` when a repair handoff would otherwise repeat long manifests.
A truncated log can omit a failure in the middle. Check complete records locally.
For a short status update, use the existing verified summary and retain its limits.
Use `context-budgeting` for matched trials and `evidence-reuse` for optional receipt decisions.

Installer selection is deterministic by supplied skill/category, not a semantic router. Future independent behavioral evaluation should record the model/environment and actual artifacts before claiming effectiveness.

## Workstream repair scenarios

These are manual checks of the guidance against Workstream at `50e07ff`.

| Request | Decision and observable check |
| --- | --- |
| A reviewer returns to the first commit after another update. | Use functional domain modeling. Preserve attachment history. If updates invalidate evidence, require a new attachment before acceptance. |
| A repaired installer passes a missing-input test. | Use the application change lifecycle. Interrupt the swap and cleanup separately. Read and verify the surviving installation. |
| Hashes match but the final test repeats an earlier symptom. | Use evidence-bounded verification. Keep the integrity result and check the independent transition rule through replay. |
| Summarize a completed receipt for the owner. | Read the receipt, identity and limitations. Summarizing it requires no new publication, fault injection or gate decision. |
