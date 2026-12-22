---
name: evidence-reuse
description: "Evaluate a prior passing receipt for optional reuse. Require permission, intact evidence and a full identity match."
---

# Evidence reuse

Run every mandatory candidate check. Consider reuse only for optional checks that policy explicitly permits.
Find the original receipt. Verify its provenance, freshness, integrity and scope with the producer's validator.
Use independent current expectations. Confirm the exact consumer, configuration, required commands and admitted rules.
Keep all native failures and missing observations visible. Never turn an incomplete result into a pass.

## Optional local comparison

Use [reuse.py](scripts/reuse.py) only after independent validation.
Supply the original bytes, their trusted expected digest and the validated outcome.
The validator must bind the prior identity and outcome to those exact bytes.
The helper cannot authenticate a receipt or evaluate project policy.

Use lowercase SHA-256 digests for the ten named identities in `FIELDS`.
Include candidate, source membership and content, dependencies, configuration, policy, producer, environment, inputs, scope and coverage.
Include tool versions, command results and test requirements in the relevant identities.
Do not fill unknown fields with a common placeholder.

Call `reuse` with explicit mandatory, permission and validation facts.
Treat eligibility as advice. Rerun if any condition differs, expires or lacks evidence.
Record the reason and reference the original receipt without changing it.
During a pilot, execute the optional check afresh and compare the outcomes before enabling reuse.
