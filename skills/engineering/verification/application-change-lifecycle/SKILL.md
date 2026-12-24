---
name: application-change-lifecycle
description: "Implement a requested application change while retaining prior requirements, real regression evidence, and bounded assessment."
---

# Application change lifecycle

State the new request and preserve the existing requirements that still apply. Freeze the baseline requirements, acceptance cases and source identity before editing. Do not remove an inconvenient prior test or redefine its expected behavior to obtain green results.

Run the baseline with actual commands. If it already fails, retain that result and explain how it limits attribution. Add a meaningful acceptance case for the new behavior and demonstrate a real failure when practical; do not fabricate a red log or use a source-text search as proof of behavior.

Implement the smallest coherent change, then execute retained and new acceptance cases against the changed application. Include boundary conditions, rejection and cancellation where relevant. Keep compiler/static verifier results separate from application acceptance evidence.

Use targeted mutations when they answer a real confidence question: remove the new validation, break an old boundary, alter a calculation or bypass authorization. Execute each isolated mutation against unchanged tests, retain killed/survived/invalid outcomes and restore source. Mutation coverage is not proof of correctness.

Exercise one user-visible path from input to outcome before expanding the change. Derive expected results from the requirement. A test that calls the production decision function to compute its own expectation can miss the defect. For staged updates, interrupt before publication and again during cleanup. Check which complete version remains usable after each failure.

For package consumers, test an independently produced local archive rather than silently resolving source from the producer checkout. Record archive/source identity and installation conditions. A local archive exercise does not authorize a registry release.

Finish with changed behavior, retained behavior, actual evidence, unresolved gaps and a short retrospective. Stop when agreed acceptance is met; do not expand into unrelated modernization or infinite mutation work.
