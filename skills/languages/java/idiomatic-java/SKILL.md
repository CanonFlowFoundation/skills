---
name: idiomatic-java
description: "Implement or review Java with records, sealed alternatives, explicit resource lifetimes, and bounded concurrency."
---

# Idiomatic Java

Read the JDK release target, preview settings and build conventions. Use records for product values and sealed interfaces for closed alternatives where the target supports them. Record components can reference mutable objects; validate and defensively copy at the required ownership boundary.

Use constructor validation for trusted values. Keep checked/unchecked exceptions where required by APIs, while modelling ordinary workflow outcomes as explicit alternatives when useful. `Optional` is useful for an absent result; it need not replace every field, parameter or nullable interop boundary.

Use an exhaustive switch for a sealed hierarchy only where supported by the actual compiler. A default arm can mask a newly introduced case. Keep each public top-level type in its own source file when constructing runnable examples.

Own resources with try-with-resources and define transaction lifetime. Keep framework entities/controllers separate from domain state where it improves correctness. Do not force a framework migration for a functional style review.

Virtual threads reduce the cost of blocking concurrency; they do not limit database connections, memory, request rate or queue depth. Bound those resources explicitly. Use structured concurrency only according to the project's supported API/preview policy.

Read [the worked decisions](references/decisions.md) when implementing or reviewing these boundaries. Start with the project's pinned compiler/runtime, dependencies, tests, and framework conventions. Preserve the user's language and product choices. Upgrade a toolchain or add a library only when the task needs it.

Validate changed behavior with the project's formatter, compiler/type checker, and relevant tests. State what ran and what remains unobserved. Static style checks do not prove domain correctness or replace security/runtime testing.
