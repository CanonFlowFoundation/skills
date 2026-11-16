---
name: ontology-engineering
description: "Develop or revise an ontology from competency questions with explicit logical semantics, reuse, and adequacy tests."
---

# Ontology engineering

Start with purpose, users, competency questions, scope and examples/counterexamples. A glossary, taxonomy, conceptual data model and logical ontology solve different problems; select the least expressive representation that meets the actual task.

Inspect reusable vocabularies and their intended semantics before creating new terms or importing an entire ontology. Separate classes, individuals, object/data properties and annotations. Use stable identifiers distinct from labels and document version/import identities.

State the reasoning assumptions. Under an open-world interpretation, an unstated fact is not false. OWL cardinality and existential restrictions are not equivalent to database field validation. Entailment/consistency checks and closed-shape validation answer different questions.

Encode only justified axioms. Review disjointness, equivalence, domain/range, inverse/transitive relations and identity claims with concrete counterexamples. A satisfiable ontology can still be inadequate or misleading for its purpose.

Implement competency questions as executable queries/entailment expectations where possible, with positive, negative and unknown cases. Pin the reasoner/profile and document unsupported constructs. Track changes that alter entailments or downstream mappings.

Read [modelling decisions and source map](references/method.md) for logical modelling or evaluation. Deliver the model, assumptions, test results, provenance and unresolved modelling choices. Do not infer that a reasoner-accepted model is complete domain truth.
