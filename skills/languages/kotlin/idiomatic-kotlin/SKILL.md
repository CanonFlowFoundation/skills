---
name: idiomatic-kotlin
description: "Implement or review Kotlin with sealed outcomes, validated values, and cancellation-safe coroutine boundaries."
---

# Idiomatic Kotlin

Inspect Kotlin/JVM or multiplatform targets, JDK, dependency versions and compiler options. Model values with data/value classes and alternatives with sealed types. A `val` binding or read-only `List` interface does not make the underlying object immutable; copy or use persistent collections where ownership requires it.

Validate nullable/platform types at Java, JSON and database boundaries. Use `require` for programmer contracts only when exceptions match the API; represent expected business rejection with a sealed outcome or the existing Result abstraction.

Use exhaustive `when` expressions for closed domain alternatives. Keep classes/interfaces required by Android, persistence and other frameworks in the shell. Do not rewrite those integrations merely because domain functions are pure.

Keep coroutine lifetimes under a parent scope. Propagate `CancellationException` after cleanup; a broad `runCatching` can accidentally turn cancellation into an ordinary failure. Bound parallel calls and choose the dispatcher for blocking work deliberately.

KotlinAssay's strict-syntax profile is an explicitly scoped domain policy with PSI checks and configured compilation/tests. It is not a universal Kotlin style requirement, portable installer, or proof of all effects and Android behavior.

Read [the worked decisions](references/decisions.md) when implementing or reviewing these boundaries. Start with the project's pinned compiler/runtime, dependencies, tests, and framework conventions. Preserve the user's language and product choices. Upgrade a toolchain or add a library only when the task needs it.

Validate changed behavior with the project's formatter, compiler/type checker, and relevant tests. State what ran and what remains unobserved. Static style checks do not prove domain correctness or replace security/runtime testing.
