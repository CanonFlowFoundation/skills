---
name: fsharp-concurrency-library-compass-sota
description: "Evaluate F# concurrency libraries against required scheduling, streaming, cancellation, and operational constraints."
---

# F# concurrency library selection

Write the missing capability before selecting a package: bounded streaming, parallel CPU transforms, low-allocation await, message coordination, or a specific scheduler. Check what the pinned .NET/FSharp.Core already provides.

Compare candidates on actual supported frameworks, release/maintenance evidence, cancellation propagation, completion semantics, allocation, debugging, licensing and deployment constraints. Verify current claims from the package's primary sources; do not treat this catalogue as a latest-version endorsement.

Channels and Dataflow solve different coordination problems; AsyncSeq and task-sequence abstractions provide iteration; PSeq targets parallel CPU transformations. Hopac, Ply and IcedTasks need a concrete semantic or measured performance reason to introduce their model. A newer abstraction is not automatically a better default.

Build a small vertical slice with the real source and sink. Exercise slow consumption, failure, cancellation and cleanup before comparing throughput. Record hardware, input size, warm-up, allocation and output equivalence.

Keep the chosen dependency at an adapter seam when feasible. Report the decision, alternatives, expected benefit and the evidence that would justify reversing it. This selection workflow does not require a new permission checkpoint for an already authorized dependency change.
