---
name: retrieval-evaluation
description: "Evaluate search or memory retrieval against held-out information needs, relevance judgments, access scope, and operational budgets."
---

# Retrieval evaluation

Freeze the information needs, corpus version, relevance judgments and authorization/time scope before tuning. Split development and held-out evaluation by query or task family as appropriate; avoid near-duplicate leakage. Unjudged results are not automatically irrelevant unless that is the declared evaluation protocol.

Compare a simple appropriate baseline with the proposed system using the same input, queries, access filters, update sequence and resource budget. Evaluate lexical, vector, hybrid or graph mechanisms by results rather than architecture labels.

Choose metrics from the task: precision/recall at k for bounded retrieval, reciprocal rank for a first useful answer, nDCG for graded order, or task completion. State tie, duplicate, unjudged and no-relevant-item rules. Report per-query results and distribution, not only an average.

Separate retrieval relevance from answer support, factual accuracy, contradiction handling and citation correctness. A similarity score is not a probability of truth. Measure access leakage, obsolete/superseded evidence, abstention and known gaps explicitly.

Measure latency percentiles, index/update delay, cost, memory and human judgment effort under equivalent load. Include newly added, corrected and revoked sources, historical queries and cases outside scope.

Read [the protocol and metric fixture](references/protocol.md) when implementing an evaluation. Deliver reproducible runs, judgments, metric definitions, uncertainty and failure examples. Small curated fixtures check mechanics; they do not establish population-level performance.
