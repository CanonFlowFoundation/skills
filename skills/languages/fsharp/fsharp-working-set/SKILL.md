---
name: fsharp-working-set
description: "Select F# libraries and patterns for a concrete Python-to-F# migration or F# capability gap."
---

# F# working set

Translate the capability and its semantics before translating a package name. Identify data size, streaming, validation, cancellation, deployment, licensing and interoperability constraints. Check built-in .NET/FSharp.Core options first.

The [catalogue](references/catalogue.json) is a starting inventory of packages, tools and patterns, not a current recommendation or compatibility guarantee. Its signatures are identifying sketches, not compilable APIs. Verify the chosen package's current primary documentation, target frameworks and release status before adding it.

For each shortlisted option write the capability fit, changed semantics, maintenance evidence and a small tested adapter. A Python dataframe, task queue or dynamic validator can have no direct semantic equivalent; state that gap rather than promising a drop-in replacement.

Use [the selection guide](references/selection-guide.md) for the comparison record. Generate the optional offline card with `python3 scripts/build_card.py OUTPUT.html`. The card presents the inventory; it does not upgrade its authority or publish anything.
