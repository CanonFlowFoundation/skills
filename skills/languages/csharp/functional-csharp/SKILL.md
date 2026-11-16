---
name: functional-csharp
description: "Model C# domain behavior with explicit alternatives, validated values, and isolated effects while respecting the project compiler and framework."
---

# Functional C#

Inspect `global.json`, target frameworks, `LangVersion`, nullable settings, analyzers, and package locks before choosing syntax. Use native unions only when the actual compiler supports them; preview features need an explicit project decision. On other toolchains use the project's existing closed alternatives or a small reviewed representation. Do not silently install a union framework or upgrade every project.

Model product data with records/value types and meaningful constructors. Record immutability is shallow: a list in a record can still change. Prefer immutable collections or defensive ownership at a domain boundary. Separate absence (`T?`, an existing Option abstraction) from rejection (`Result`/domain outcome); nullable reference annotations do not validate JSON.

Make case handling explicit. A hierarchy of abstract records does not automatically provide compiler-proven closed exhaustiveness. A discard arm can hide a newly added case; include compile checks and behavior cases appropriate to the chosen representation.

Use functions for transformations and keep database, HTTP, time, cancellation, and logging in adapters. Preserve framework-required classes and dependency injection. Use `using`/`await using` across actual async lifetimes. Do not block tasks with `.Result` on application paths.

For CsAssay integration, inspect the current producer contract first. Its reviewed native lane requires .NET 11 and preview syntax; that is a tool prerequisite, not a requirement to migrate unrelated C# applications. Keep admitted rules, prototypes, advice, compiler diagnostics, and application tests distinct.

Read [the worked decisions](references/decisions.md) when implementing or reviewing these boundaries. Start with the project's pinned compiler/runtime, dependencies, tests, and framework conventions. Preserve the user's language and product choices. Upgrade a toolchain or add a library only when the task needs it.

Validate changed behavior with the project's formatter, compiler/type checker, and relevant tests. State what ran and what remains unobserved. Static style checks do not prove domain correctness or replace security/runtime testing.
