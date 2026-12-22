# Compare input and cost

Use the same task, candidate, acceptance tests, model and effort in each comparison.
Count the new skill, tool calls, selected evidence and any additional reads.
Measure the current focused approach as well as a broad read.
Include retries and unsuccessful runs. Record time, operator actions and missed findings.

For a planning estimate, multiply input by the share of repeated material.
Multiply that result by the fraction you can omit. Subtract new overhead.
An offline tokenizer measures the selected text. Provider usage establishes billed tokens.
For flat rates per million tokens, use separate rates for each category.

```text
plain = input - cache_reads - cache_writes
cost = (plain * plain_rate + cache_reads * read_rate
        + cache_writes * write_rate + output * output_rate) / 1000000
```

Use this formula only if total input includes both cache categories.
Check long context thresholds and extra charges. Include summary calls in the total.
Keep unknown costs unknown. A subscription quota needs separate measurement.
Compare total spend per accepted task and check for missed defects.

## Optional runtime pilot

The [upstream project](https://github.com/microsoft/FreeHand) runs commands with the current account permissions.
Use an isolated disposable environment for any approved runtime trial.
Use synthetic fixtures and a separate home. Keep credentials and host mounts out.
Use a fake provider for offline tests. A paid trial needs separate authorization.
Set limits on time, tokens and spend outside the process.
Read [the security model](https://github.com/microsoft/FreeHand/blob/main/docs/security.md) before a trial.

Compare one targeted repair and one wider review.
Include a missing receipt and a known defect. Stop on a missed blocker.
Preserve the raw usage counters and `cost_known` from `.state/meta.json`.
Treat editable context and generated summaries as working notes.
Prefer the existing harness when the current approach already keeps the input small.
