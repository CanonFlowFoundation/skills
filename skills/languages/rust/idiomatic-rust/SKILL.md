---
name: idiomatic-rust
description: "Implement or review Rust with ownership-aware domain types, explicit Result outcomes, and bounded effects."
---

# Idiomatic Rust

Read the edition, MSRV, feature flags and `Cargo.lock`. Use structs and enums to encode products and alternatives, and `Result` for expected fallibility. Validate untrusted bytes into domain values before a state transition.

Borrow where ownership remains elsewhere; move where it is transferred. A clone can be an appropriate, cheap ownership decision, especially for reference-counted handles. Do not replace a clear owned representation with complex lifetimes without a concrete need.

Use exhaustive matches for a closed enum. Avoid `unwrap`, `expect`, panic and unchecked indexing on ordinary invalid-input paths; assertions may document internal invariants, and tests can use clearer failure mechanisms. Explain an invariant before relying on a panic in production code.

Keep filesystem/network/time in explicit adapters and scope guards until work completes. A mutex guard across `.await` can cause contention or deadlock; structure state access to release it first. Use bounded channels and define task cancellation and shutdown ownership.

Unsafe code needs a specific safety argument covering all callers, aliasing, initialization and lifetimes. RustAssay is a lexical checker, not a substitute for rustc, Clippy, unsafe review, runtime tests or protocol validation.

Read [the worked decisions](references/decisions.md) when implementing or reviewing these boundaries. Start with the project's pinned compiler/runtime, dependencies, tests, and framework conventions. Preserve the user's language and product choices. Upgrade a toolchain or add a library only when the task needs it.

Validate changed behavior with the project's formatter, compiler/type checker, and relevant tests. State what ran and what remains unobserved. Static style checks do not prove domain correctness or replace security/runtime testing.
