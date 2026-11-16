# Claim and receipt decisions

## An assessment envelope

An envelope can retain: producer identity, source/config identities, original raw receipt, application requirements and acceptance results, missing evidence, assessment status and explanation. Keep original verdicts visible. A passing application demonstration must not rewrite a failing verifier receipt.

## Counterexamples

- A zero-finding lexical scan does not prove absence of effects through aliases or dynamic calls.
- A configured test command marked NotRun cannot become a passing command result.
- A source change after tests invalidates claims tied to the earlier source snapshot.
- A deterministic receipt is reproducible under its declared inputs; timestamps in an execution log can still vary.
- A frozen rule catalogue with zero admitted rules cannot support a claim that functional purity was enforced.
- A malformed/unavailable required input is not the same as an observed empty or inapplicable scope.

## Qualification

Use known positive and negative specimens, incomplete-input cases, source/config drift and independent consumer execution where distribution is claimed. Retain actual command exits and output identities. A mutation survivor means this test set did not detect that change; it is not automatically an equivalent program. A checksum is not authentication against an actor able to rewrite both artifact and checksum.

Producer contracts are pinned in the repository source register. Inspect the current producer before using a documented historical lane.
