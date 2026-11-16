# Identity, context and quality

An identifier should have an estate/tenant, namespace and relevant environment/version scope. Keep a record's source identity distinct from the real-world entity it may denote. A merge needs supporting evidence and an undo/evolution path; a name match is a candidate, not proof.

For time-qualified assertions, intersect validity intervals when combining evidence that must hold together. Record both valid time and recorded time where historical reconstruction needs both. A source's publication timestamp is not automatically the event's valid time.

For provenance, separate the original witness from copied/mirrored documents. Three copies of the same statement are not three independent confirmations. Keep access restrictions through traversals, derived assertions and cached results.

For a predicted link record model/version, score meaning and review status. A score is not a truth value. Contradictory evidence should remain inspectable rather than being silently overwritten by the latest ingestion job.

Source: Hogan et al., *Knowledge Graphs* (ACM Computing Surveys, 2021): sections 2 graph/query models; 3 schema, identity and context; 4–5 deductive/inductive knowledge; 6 construction; 7 quality; 8 refinement; 9 publication; 10 applications. Supplied PDF p.17 discusses persistent identity and collisions; p.23 discusses temporal context composition. Public paper: [Knowledge Graphs](https://arxiv.org/abs/2003.02320).
