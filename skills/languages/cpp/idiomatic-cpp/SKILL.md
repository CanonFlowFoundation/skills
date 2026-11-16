---
name: idiomatic-cpp
description: "Implement or review C++ with explicit ownership, RAII, validated values, and standard-compatible error outcomes."
---

# Idiomatic C++

Inspect the compiler, selected standard, standard library and platform before using ranges, `expected`, modules or coroutines. Prefer RAII and rule-of-zero types. Use `unique_ptr` for exclusive dynamic ownership and `shared_ptr` only for genuinely shared lifetime; an observer pointer is not automatically an ownership bug.

Represent alternatives with `variant` and absence with `optional` when they fit the API. Choose exceptions, `expected` or the established error convention according to the boundary. Do not mandate C++23 syntax in an older project.

Treat `string_view`, `span`, references and iterators as non-owning views with explicit lifetime constraints. Constness limits operations through an access path; it does not prove immutability, race freedom or memory safety. Review dangling views, invalidation, overflow and undefined behavior separately.

Use algorithms/ranges when they clarify a transformation. A local loop can express ownership and early failure more clearly. Pass small values by value and expensive read-only values by reference where lifetime and performance support it; do not apply one rule to every type.

Scope locks and resources, avoid callbacks while holding locks unless deliberate, and define shutdown/cancellation. Run the existing warning, sanitizer and behavior-test lanes; no functional style convention provides Rust-like ownership guarantees.

Read [the worked decisions](references/decisions.md) when implementing or reviewing these boundaries. Start with the project's pinned compiler/runtime, dependencies, tests, and framework conventions. Preserve the user's language and product choices. Upgrade a toolchain or add a library only when the task needs it.

Validate changed behavior with the project's formatter, compiler/type checker, and relevant tests. State what ran and what remains unobserved. Static style checks do not prove domain correctness or replace security/runtime testing.
