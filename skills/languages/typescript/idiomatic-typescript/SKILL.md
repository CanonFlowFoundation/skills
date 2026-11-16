---
name: idiomatic-typescript
description: "Implement or review TypeScript with precise unions, checked external inputs, and explicit asynchronous ownership."
---

# Idiomatic TypeScript

Use the project's actual TypeScript version and effective `tsconfig`, including `extends`, module resolution and emitted runtime. Prefer `strict` for a new project; make stricter migration flags a scoped change with visible remaining debt.

Model alternatives with a literal discriminant and payload-specific fields. Narrow `unknown` at external boundaries with a decoder or precise guard. An assertion (`as`, `!`) changes the compiler's view without checking bytes; document justified assertions near the invariant rather than banning every assertion mechanically.

Use `readonly` to constrain writes through an API, not to claim deep runtime immutability. Copy or freeze owned structures only where the runtime contract requires it. Classes and enums can fit existing framework or interop contracts; choose them intentionally rather than rewriting them by default.

Use explicit domain outcomes for expected rejection and catch adapter failures as `unknown`. Keep cancellation and timeouts visible. `Promise.all` does not bound fan-out or cancel siblings; use a bounded queue for large input and define cleanup/failure ownership.

If TsAssay is requested, distinguish compiler-aware static observations from executed required commands. Preserve raw findings and incomplete coverage. Do not impose Effect, fp-ts, or a schema library on an existing project simply to satisfy a style preference.

Read [the worked decisions](references/decisions.md) when implementing or reviewing these boundaries. Start with the project's pinned compiler/runtime, dependencies, tests, and framework conventions. Preserve the user's language and product choices. Upgrade a toolchain or add a library only when the task needs it.

Validate changed behavior with the project's formatter, compiler/type checker, and relevant tests. State what ran and what remains unobserved. Static style checks do not prove domain correctness or replace security/runtime testing.
