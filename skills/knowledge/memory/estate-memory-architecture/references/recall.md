# Recall, evolution and evaluation

## Recall contract

Input includes actor, tenant/estate, purpose, intent/entity/type hints, time scope and retrieval budget. Retrieve graph/text/vector/time/evidence/gap candidates only as supported by the implementation. Reconcile conflicting status, modality and validity before producing a structured context with exact source pointers and missing evidence.

NotFoundInScope, NotAssessed and ObservedAbsent have different meanings. A failed lookup is not proof of absence. UNKNOWN origin, an unclassified atom and a known knowledge gap are also different states. Do not collapse them into a null or a confidence percentage.

A recall request can propose a gap/acquisition job; it does not grant access to another source. Transient recall is not a write. Generated text requires an explicit formation/review path before becoming retained knowledge.

## Evolution

Use reverse lineage to identify atoms/associations affected by a corrected source, then re-form and re-weave a delta. Retain earlier source versions and review events for historical queries. Apply retention, revocation and access restrictions to projections/caches as well as canonical records. Deleting a source does not imply its former assertion was false.

## Small vertical slice

Use one permitted artifact, one execution observation and one attributed expert statement. Ask an unseen question, correct a source, then compare current and historical recall. Include a conflicting assertion, duplicate source and denied source. Check that the final context has supported claims and explicit gaps.

Compare with a fair search/data-lake baseline and an appropriate graph-retrieval baseline using the same sources, questions and update sequence. Measure support, coverage, verification, freshness, consistency and traceability separately, plus latency, cost and human effort. An LLM is optional; the recall context must remain usable without one.

Source: Estate Memory Architecture Verified v5, the supplied 14-view base and its A4/BW/Dark renderings. API, storage and algorithms are proposed implementation surfaces; no endpoint or service availability is implied.
