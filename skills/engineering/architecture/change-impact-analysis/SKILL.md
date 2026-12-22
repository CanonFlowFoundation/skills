---
name: change-impact-analysis
description: "Trace affected consumers across changes to shared inputs, build imports and contracts. Use when selecting the scope of a change or explaining a dependency path."
---

# Change impact analysis

Start with the base, candidate and supported configurations. Name the question the result must answer.
For each configuration, extract both evaluated graphs from the existing build or analysis tools.
Use stable identities including the repository. Include shared imports, generated contracts and their consumers.
Check which projects failed to load. A missing graph cannot establish an unaffected consumer.

Seed the search with changed inputs and changed edges, including removals and renames.
Trace consumers backwards through both graphs. Keep one path per consumer and list unknowns separately.
A path combining both graphs is a conservative lead. Confirm it against each revision before describing it.
Include runtime bindings and external consumers separately if the build cannot observe them.

## Optional local calculation

Use [impact.py](scripts/impact.py) on trusted, normalized Python data.
Call `impact(base, candidate, changed)` with consumer IDs mapped to input sequences.
Use an empty tuple for a known leaf and `None` for a failed load.
Supply changed IDs as a set. The function returns shortest paths and unresolved IDs.
It cannot discover omitted projects. Verify coverage against an independent inventory.

Challenge a conditional import with a direct consumer, an indirect consumer and an unrelated sibling.
Check Debug and Release independently. Include a deleted edge and a cycle.
If any consumer remains unknown, keep the broader verification scope.
