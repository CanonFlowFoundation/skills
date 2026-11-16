---
name: idiomatic-javascript
description: "Write or review JavaScript with runtime validation, deliberate object ownership, and bounded asynchronous effects."
---

# Idiomatic JavaScript

Keep JavaScript when that is the requested language. Inspect Node/browser support and ESM/CommonJS conventions. Use JSDoc and `checkJs` when they fit the repository; do not introduce a TypeScript migration as a prerequisite.

Decode untrusted values before using them. Distinguish missing fields, `null`, falsy values and rejected input; `||` is not a safe default for a legitimate zero. Prefer tagged outcomes for expected failures where the API benefits from them, and retain useful error causes for adapter exceptions.

`const` prevents reassignment of a binding; it does not freeze an object. Copy at ownership boundaries, and use explicit mutation where a local accumulator is clearer. Avoid getters or callbacks that hide I/O in supposedly pure transformations.

Await work owned by the current operation. Use bounded concurrency for large input, propagate AbortSignal, close streams, and define what happens after the first failure. Do not turn a callback collection into unbounded network calls with `Promise.all`.

Use platform APIs that the actual runtime supports. Parameterize queries, handle URL/path construction deliberately, and keep secrets out of logs. With JsAssay, a known AST pattern is evidence only for that pattern; aliases, proxies, indirect calls and runtime behavior require other checks.

Read [the worked decisions](references/decisions.md) when implementing or reviewing these boundaries. Start with the project's pinned compiler/runtime, dependencies, tests, and framework conventions. Preserve the user's language and product choices. Upgrade a toolchain or add a library only when the task needs it.

Validate changed behavior with the project's formatter, compiler/type checker, and relevant tests. State what ran and what remains unobserved. Static style checks do not prove domain correctness or replace security/runtime testing.
