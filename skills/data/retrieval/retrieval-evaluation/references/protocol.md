# Retrieval evaluation protocol

For each case record query ID, information need, actor/purpose, as-of time, corpus identity, relevant item IDs with grades and expected abstention/access restrictions. Keep tuning decisions out of the held-out cases.

Example: relevant IDs are A and C, ranking is [A, B, C], k=2. Precision@2 is 1/2 and recall@2 is 1/2. The first relevant rank is 1, so reciprocal rank is 1. These denominators depend on a complete declared relevant set; incomplete judgments limit recall claims.

For nDCG specify gain (for example 2^grade-1), discount, cutoff and ideal ranking. A query with no judged relevant items needs an explicit inclusion/NA policy; do not divide by zero or silently turn it into a perfect score.

Access correctness is a separate gate. If B is unauthorized, relevance metrics must not hide that leak. Temporal correctness similarly requires matching the valid version, not simply retrieving a document with the same title.

Source basis: Manning, Raghavan and Schütze, *Introduction to Information Retrieval*, chapter 8 (local PDF pp. 164–179); Estate Memory v5, recall and evaluation views. The fixture is an original mechanical example, not a measured system result.
