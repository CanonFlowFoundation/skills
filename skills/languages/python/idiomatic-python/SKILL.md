---
name: idiomatic-python
description: "Implement or review Python with validated domain data, explicit expected failures, and resource-safe adapters."
---

# Idiomatic Python

Use the project's interpreter constraint and type-checker configuration. Frozen dataclasses are useful domain values, but freezing is shallow and annotations do not validate incoming data. `NewType` distinguishes static identities; it does not validate a string or integer at runtime.

Use unions and precise records for alternatives. Return a typed outcome for ordinary business rejection; retain exceptions for APIs and unexpected adapter failures where they are idiomatic. Do not use `assert` for untrusted input because optimized execution can remove it.

Choose comprehensions for clear transformations, generators for resource-aware streaming, and loops for stateful/local accumulation where clearer. Do not compress validation into a clever expression. A generator reading a file must not outlive its open context.

Keep files, network, clocks and logging at adapters. Use context managers and propagate cancellation. Task groups give structured task ownership on supported interpreters, but a task per input can still create unbounded work; apply a semaphore/worker queue and byte budget where needed.

Use existing formatter/linter/test tools instead of imposing a packaging migration. PythonAssay's lexical observations cannot establish purity, typing or runtime correctness; run actual type checks and behavior tests separately.

Read [the worked decisions](references/decisions.md) when implementing or reviewing these boundaries. Start with the project's pinned compiler/runtime, dependencies, tests, and framework conventions. Preserve the user's language and product choices. Upgrade a toolchain or add a library only when the task needs it.

Validate changed behavior with the project's formatter, compiler/type checker, and relevant tests. State what ran and what remains unobserved. Static style checks do not prove domain correctness or replace security/runtime testing.
