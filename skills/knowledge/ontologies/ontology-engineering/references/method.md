# Ontology method and source map

## Workflow

1. Write a competency question and the intended answer on a minimal example.
2. Identify required concepts/relations and whether reuse preserves their meaning.
3. Choose the logic/profile from expressiveness and tool/scalability constraints.
4. Add axioms with an explanation and a counterexample that would make an overstrong axiom visible.
5. Run consistency, class satisfiability and competency tests; inspect explanations for unexpected inferences.
6. Version the ontology, imports, mappings and tests together.

## Distinctions that change implementation

TBox vocabulary/axioms and ABox assertions should not be conflated. An absent `hasOwner` assertion is not a proof that no owner exists. A shape validator can require a supplied owner in an input graph while the ontology uses open-world entailment; neither replaces the other.

`sameAs` can propagate all identity consequences. Prefer a weaker mapping or scoped identity link when two records merely look similar. A person's role and the person are different modelling commitments; review rigidity/dependence when a taxonomy confuses them.

For ontology-based data access retain mapping version and source query semantics. A database NULL, omitted triple and negative assertion are not interchangeable. For multilingual labels preserve language tags and separate labels from logical identity.

## Source coverage

C. Maria Keet, *An Introduction to Ontology Engineering*, v1.5: chapters 2–4 for logic/OWL, chapter 5 for methodologies/quality, chapters 6–7 for reuse and top-down/bottom-up modelling, chapter 8 for OBDA, chapters 9–11 for language/advanced topics/evaluation. Local PDF p.69 explains open-world semantics; pp.111–112 competency questions/lifecycle; p.117 begins quality methods. Page numbers are one-based PDF positions, not printed chapter pagination.

This is original task guidance. SHACL application is a complementary engineering distinction, not an attribution of that workflow to a particular book page. Primary standards: [OWL 2 overview](https://www.w3.org/TR/owl2-overview/), [SHACL](https://www.w3.org/TR/shacl/).
