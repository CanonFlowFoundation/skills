# Index and ranking decisions

For a code/document corpus separate exact symbol/path fields from prose. Normalize aliases intentionally and preserve original spans for citations. Stop-word removal can change phrase/negation queries; do not apply it blindly to identifiers or policy text.

Distinguish document frequency from term frequency, and rank evidence from filtering/authorization. A lexically rare typo should not outrank an exact supported answer merely because it is rare. Spell correction, synonym expansion and feedback need evaluation of changed intent.

Index construction must specify resource limits, segment/merge behavior, crash recovery and delete visibility. Compression and partitioning trade memory, CPU, update cost and tail latency. Store a corpus/index identity so a result can be reproduced against the same content.

For a hybrid system evaluate each candidate generator, fusion method and reranker. Keep rank-based fusion and score calibration distinct. The 2008 source does not establish current embedding-model behavior or a particular vector database's API.

Manning, Raghavan and Schütze, *Introduction to Information Retrieval* (2008): chapters 1–5 index construction/dictionaries/compression, 6–7 scoring and efficient ranking, 8 evaluation, 9 feedback, 10 structured/XML retrieval, 11–12 probabilistic/language models, 13–18 classification/clustering/LSI, 19–21 web crawling/link analysis. Local PDF pp.164–165 explain test collections and held-out tuning; pp.171–172 discuss ranked evaluation. Modern hybrid/ACL guidance here is an engineering extension.

Public author text: [Introduction to Information Retrieval](https://nlp.stanford.edu/IR-book/).
