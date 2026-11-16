---
name: oracle19c-tsv-extract-sota
description: "Extract Oracle snapshot chunks to an unambiguous TSV representation with typed schema and restart evidence."
---

# Oracle snapshot TSV extraction

Agree the extraction scope, consistent-read strategy, privileges and undo-retention feasibility. Use one documented snapshot across related tables when required. Record SCN/source version separately from wall-clock timestamps. If the snapshot expires, stop and re-plan; do not silently mix snapshots.

Choose chunk boundaries stable for that snapshot, such as key ranges or reviewed ROWID ranges. Bind values; allowlist and correctly quote identifiers. Keep connection credentials out of manifests and logs.

Specify encoding, line endings, escaping of tabs/newlines/backslashes, and a null representation distinct from empty text. Oracle's empty-string/null behavior must be reflected in the source contract. Define precision/scale, binary encoding, time zones and LOB limits explicitly; session-dependent formatting is unsafe for interchange.

Write temporary output, finish/close it, compute row/byte count and digest, then publish the chunk completion record. Atomic rename alone does not establish crash durability. On restart verify artifact bytes, schema and snapshot before reuse.

Tune fetch size and worker count from source load and downstream throughput. Bound buffers and cancellation. Test a row containing every delimiter/escape, nulls, Unicode, numeric limits, timestamps and a truncated file. Reconcile extracted rows and rejected rows against the declared snapshot scope.
