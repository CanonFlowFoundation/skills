---
name: etl-source-basis-sota
description: "Build a traceable source and decision basis for an ETL design or review rather than relying on generic best-practice claims."
---

# ETL source and decision basis

Identify which decision needs evidence: Oracle consistency, file encoding, Parquet types, join semantics, bulk retries or operational recovery. Use the installed product's primary documentation for exact APIs and version behavior; use books for conceptual tradeoffs rather than current product defaults.

For each material decision record the requirement, source title/version/section, observed project constraint, chosen behavior and rejected alternative. Distinguish a source statement from an inference and from a local measurement.

Use a small representative experiment for uncertain provider/runtime behavior. Record exact commands, versions, input and output, plus any inability to run the experiment. Do not cite a generic bibliography as proof of a specific retry or snapshot guarantee.

Review source currency when changing a version-sensitive integration. Keep a pinned source register so future changes can determine whether advice came from old documentation. Respect licensing: retain source pointers and original synthesis instead of publishing protected manuals.

Deliver a concise decision record that another engineer can challenge or reproduce. Read the pipeline-specific skill when it supplies a needed workflow, but do not require loading the whole collection for one decision.
