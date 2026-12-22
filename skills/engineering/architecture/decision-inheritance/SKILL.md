---
name: decision-inheritance
description: "Determine which reviewed rule applies to a consumer, revision and date. Identify exceptions, conflicts and missing decisions."
---

# Decision inheritance

Find the human-approved decision and any later corrections.
Identify the owner, stable ID, approved revision, consumers, conditions and effective period.
Use the project's evaluation date. Check whether local exceptions apply to the same candidate and scope.
Preserve the original rationale and any explicit precedence rule.

Do not transfer a kernel rule to another domain because the names match.
Treat a candidate rule as a proposal. Never inherit a release decision.
Show the unresolved conflict and its consequence when owners or effective rules disagree.

## Optional local calculation

Use [scope.py](scripts/scope.py) for one rule or exception at a time.
Pass the recorded revision and an independently expected revision to `scope`.
Use scoped consumer IDs, explicit approval, condition and conflict facts, and calendar dates.
The example uses inclusive bounds. Adapt the decision to the project's actual expiry convention.
The helper cannot authenticate approval or discover a superseding rule.

If an exception expired, reassess the underlying rule. Keep the expired decision in history.
Report the applicable source, reason and remaining uncertainty. Escalate only an unresolved decision.
