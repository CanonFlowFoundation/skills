---
name: idiomatic-swift
description: "Implement or review Swift value models, exhaustive outcomes, and actor-aware concurrency at explicit boundaries."
---

# Idiomatic Swift

Inspect the compiler, language mode, platform deployment target and concurrency settings. Use structs with `let` properties for values and enums with associated values for alternatives. Reference-typed members can still mutate; a struct does not guarantee deep immutability.

Use failable constructors for simple absence and typed rejection/throws when callers need diagnostics. Avoid `try!`, forced unwraps and traps on ordinary external-input paths. An internal invariant or platform contract may justify a narrow force operation; explain and test it.

Keep UI and framework effects at explicit adapters, using the actor isolation required by the framework. `Sendable` checking depends on the configured mode and annotations; `@unchecked Sendable` transfers the proof obligation to the programmer.

Actors serialize isolated access, but state can change across an `await`. Re-check assumptions or perform a state transition before suspending when needed. Bound task-group fan-out and propagate cancellation; cancellation is cooperative and does not roll back an external write.

Use the existing package/tooling conventions. SwiftAssay's lexical forced-failure observations do not establish actor correctness, deep immutability, platform behavior or full effect analysis.

Read [the worked decisions](references/decisions.md) when implementing or reviewing these boundaries. Start with the project's pinned compiler/runtime, dependencies, tests, and framework conventions. Preserve the user's language and product choices. Upgrade a toolchain or add a library only when the task needs it.

Validate changed behavior with the project's formatter, compiler/type checker, and relevant tests. State what ran and what remains unobserved. Static style checks do not prove domain correctness or replace security/runtime testing.
