---
name: dart-flutter-functional
description: "Build Dart and Flutter features with a validated functional domain core, explicit effects, and a framework-owned UI shell."
---

# Functional Dart and Flutter

Read the project's Dart/Flutter constraints, analyzer configuration, platform targets and state-management conventions. Use immutable domain values and sealed alternatives where supported; a final field holding a mutable list is not deep immutability.

Parse JSON, form and storage inputs into validated values before domain transitions. Use explicit accepted/rejected outcomes for ordinary business failures. Keep transport failures, programmer defects and cancellation separate rather than collapsing all exceptions into a message string.

Keep the domain free of widgets, BuildContext, HTTP, files and real clocks. Application functions coordinate adapters; the Flutter shell maps state to widgets and sends user actions to the application. Preserve the project's existing state-management package unless the request requires changing it.

Scope subscriptions, controllers and other resources to their owner and dispose them. After awaiting UI work, check the lifecycle contract before using a context or committing stale state. Suppress duplicate submissions with a business idempotency mechanism where effects could repeat.

Run domain tests, widget tests and relevant integration/device lanes separately. DartAssay contributed a reviewed profile and reference candidate; its skill placeholder is not an operational verifier. Do not claim this authoring skill proves device behavior or promotes the producer's pending qualification.

Read [the worked decisions](references/decisions.md) when implementing or reviewing these boundaries. Start with the project's pinned compiler/runtime, dependencies, tests, and framework conventions. Preserve the user's language and product choices. Upgrade a toolchain or add a library only when the task needs it.

Validate changed behavior with the project's formatter, compiler/type checker, and relevant tests. State what ran and what remains unobserved. Static style checks do not prove domain correctness or replace security/runtime testing.
