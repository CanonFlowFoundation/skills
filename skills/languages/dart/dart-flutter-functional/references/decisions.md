# Dart and Flutter decisions

Use integer minor units or a reviewed decimal/money representation for amounts; binary floating-point is not an implicit financial contract. Define overflow, rounding and currency rules before totals.

For a submit action, model Idle, Submitting, Accepted and Rejected/Failed states with payloads. Disable or deduplicate repeated submits, but keep recovery possible after failure. Widget lifecycle protection does not undo a server write after a timeout.

In domain tests cover rejection, a valid transition and deterministic time. In widget tests cover loading, error, retry and semantics. In integration tests cover the actual storage/network boundary. Platform permissions, accessibility interaction and store signing need their own evidence.

DartAssay source profile is a source of design decisions, not a requirement to import its reference application or change a backend. Keep all pending mobile/platform checks explicit.

Primary references: [Dart language](https://dart.dev/language), [Flutter testing](https://docs.flutter.dev/testing/overview).
