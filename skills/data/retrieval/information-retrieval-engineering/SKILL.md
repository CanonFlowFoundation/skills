---
name: information-retrieval-engineering
description: "Design search indexing, query processing, ranking, and update behavior from explicit information needs and corpus constraints."
---

# Information retrieval engineering

Define the information need, corpus, languages, access boundaries, update rate, latency and relevance target. Separate exact identifier/filter requirements from approximate text relevance. Start with a strong lexical baseline before adding embeddings or graph expansion.

Specify tokenization, Unicode normalization, case, punctuation, stemming and language handling for both documents and queries. Preserve exact fields where normalization would destroy meaning. Phrase/proximity search needs positional evidence, not just term membership.

Choose index structures and ranking from workload. An inverted index, field statistics and length normalization provide a testable baseline. Explain candidate generation, filtering and reranking separately. Scores from different systems are not automatically comparable probabilities.

Define stable document identity, duplicate handling, deletes, schema evolution and rebuild/cutover behavior. Prevent stale authorization metadata from leaking documents through candidates, snippets or caches. Filters applied only after a small top-k can also damage recall; measure the actual pipeline.

Evaluate on held-out information needs and judgments, with per-query failures and operational budgets. For generated answers keep retrieval quality separate from grounding and citation support. A relevant document does not imply every generated claim is supported.

Read [index and ranking decisions](references/design.md) when designing the pipeline. Deliver the query/document contract, index/update design, evaluation evidence and known language/coverage limits.
