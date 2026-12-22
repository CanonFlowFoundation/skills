---
name: context-budgeting
description: "Compare a short agent brief with a full packet. Measure input tokens, retries, review effort and missed obligations across matched tasks."
---

# Context budgeting

Compare equivalent tasks, one with the full packet and one with a shorter brief.
Keep the same tools, model, obligations, candidate and stopping rules within each pair.
Alternate the order. Account for prior exposure to the answer.
Use [the paired worksheet](assets/brief-trial.csv) and [stage rows](assets/stage-budget.csv) when measurements are useful.
Adapt the sample pairs to the work. A routine change needs no measurement exercise.

Count each call once under discovery, implementation, verification or repair.
Include retries and follow-ups. Keep input tokens, output tokens, elapsed time and reviewer minutes separate.
Use bytes only as a separate measurement. Leave unknowns blank. Enter zero only for confirmed zero use.

## Optional local calculation

Use [budget.py](scripts/budget.py) with numeric values and `None` for missing measurements.
For one task and view, pass four tuples to `totals`.
Each tuple contains the stage name, input tokens and active reviewer minutes.
Pass matched totals to `paired` in full-then-brief order.
It returns the median percentage of input saved and the median change in reviewer minutes.
A zero denominator or missing measurement leaves the affected comparison unknown.

Check every critical finding, missed obligation and extra repair before adopting the shorter brief.
A trial might target 30 percent less input with no increase in median review time.
Report regressions alongside medians. Never infer savings from word count alone.
