---
name: verification-planning
description: "Map obligations to mandatory and optional checks. Compare verification plans by cost while preserving required coverage and exposing gaps."
---

# Verification planning

Start from the reviewed policy and the actual candidate. List mandatory checks first.
Keep mandatory candidate checks even when an earlier receipt looks identical.
List each remaining obligation by consumer, configuration and behavior. Include the failing case.
Map each check to the obligations it demonstrably covers. Preserve required test counts and tools.

Rank optional alternatives by observed cost in one unit.
Keep checks with different evidence requirements distinct. A compiler cannot replace a behavior test.
Do not drop checks for shared code when consumer coverage remains unknown.

## Optional local calculation

Use [plan.py](scripts/plan.py) with trusted inputs. Call `plan(checks, mandatory, obligations, complete=True)` only after confirming coverage.
Map check IDs to pairs of nonnegative integer cost and coverage labels.
Pass mandatory IDs and obligation labels as sets. Bundle prerequisites before comparing costs.
The helper minimizes total declared cost for at most twelve uncovered obligations.
It returns proposed check IDs and gaps. Any gap retains the full known set.
Resolve missing checks separately. An empty inventory cannot authorize a skip.

Show the reviewer which checks the plan includes. Explain every proposed omission.
Compare the proposal with the full suite during a trial. Record defects missed by either approach.
Apply any reduction only within the existing policy. This helper never runs commands or grants approval.
