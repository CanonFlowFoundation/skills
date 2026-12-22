---
name: cf-architecture-blueprint
description: "Turn an architecture decision into a compact change brief and evidence plan. Use for boundary changes or pilot design. Skip routine edits with no architectural impact."
---

# CanonFlow architecture blueprint

Start with the outcome the user needs. A question about design ends with advice.
Use only the steps that change a decision. Keep the existing project workflow.

1. Find one governing decision, its owner, reviewed revision, affected consumers and counterexample.
2. Compare intent with declarations, evaluated dependencies and actual use. State which facts remain unknown.
3. Choose the smallest relevant fixture. Preserve mandatory checks and independent review.
4. Give the reviewer the consequence, evidence and unresolved decision first.
5. Give the agent the allowed change, required checks, stopping conditions and links to details.

For a short request, one paragraph can serve both readers.
Open [the worked example](references/example.md) for structural drift or cross-system consistency.

## Optional companions

Use individual companions only when their question arises. Each works alone.

- Which consumers can change? Use `change-impact-analysis`.
- Which decision applies here? Use `decision-inheritance`.
- Have we seen this failure? Use `failure-memory`.
- Which checks cover the risk? Use `verification-planning`.
- Is an earlier receipt eligible? Use `evidence-reuse`.
- Did a shorter brief save effort? Use `context-budgeting`.

Preserve the producer's verdict and any separate observation. A new component can require a human decision.
A proven violation of an approved rule follows the project's existing policy.
A proposed rule, a measurement or a prior approval grants no new authority.
