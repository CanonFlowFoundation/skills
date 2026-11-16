---
name: idiomatic-code
description: "Review cross-language domain modelling and effect boundaries when the task explicitly spans languages or asks for functional design."
---

# Cross-language functional design

Identify the domain invariant, expected rejection and effects before selecting syntax. Use products for simultaneous facts and alternatives for distinct cases. A typed wrapper improves correctness only when construction and boundary validation enforce its meaning.

Prefer deterministic domain transformations, explicit inputs and observable outcomes. Keep time, network, filesystem, UI and persistence in named adapters. Framework classes, local loops and local mutation can be legitimate implementation choices; inspect ownership and behavior rather than applying a universal ban.

Use the target language's error and resource idioms. Nullability, Option, Result, exceptions and cancellation have different meanings; do not mechanically translate every construct. Structural readonly and shallow record copies are not deep immutability.

For a language-specific implementation, use the relevant installed language skill if available. This collection covers F#, C#, JavaScript, TypeScript, Python, Rust, Swift, Kotlin, Java, C++, Dart, Bash and PowerShell. Do not require another skill to complete a simple self-contained change.

Deliver the smallest change that preserves product intent. Verify actual invariants and adapter behavior with the project's tools; type checks and static policy observations alone cannot prove the application correct. For a review, prioritize concrete defects and their impact over stylistic rewrites.
