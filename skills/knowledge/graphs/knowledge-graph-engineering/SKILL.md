---
name: knowledge-graph-engineering
description: "Build or revise a knowledge graph with scoped identity, explicit semantics, provenance, and query-driven quality checks."
---

# Knowledge graph engineering

Define the questions, source systems, update cadence, authorization and intended users. Choose RDF, a property graph or another graph representation from query/inference/interoperability needs. A graph database is an implementation choice, not the definition of a knowledge graph.

Give entities stable scoped identities; keep labels, aliases, external identity links and uncertain matches separate. Two records with the same name are not necessarily the same entity. Strong identity assertions can propagate unintended consequences.

Define schema/validation, semantic inference and contextual qualification separately. Attach source spans, extraction/mapping version, time and access context to assertions where needed. A graph edge should not silently turn an inferred possibility into an observed fact.

Build ingestion as versioned mappings with rejects and reconciliation. Keep entity resolution reviewable and reversible. Distinguish deductive consequences from inductive predictions and record the model/evidence that produced each.

Evaluate correctness, coverage, consistency, freshness, provenance and query utility independently. Include collisions, duplicate sources, conflicting claims, revocations and historical queries. A larger edge count or visually connected graph is not evidence of better knowledge.

Read [identity and context decisions](references/identity-context.md) for modelling/integration. Deliver the identity policy, mapping/query examples, validation results, source lineage and known uncertainty. Do not mandate GraphRAG or an LLM when deterministic queries meet the need.
