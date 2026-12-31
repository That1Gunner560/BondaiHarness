# #405: Keep the joint query intact; check clauses during reranking
Task261231035658 · normal-priority external methods review. No trial run or change adopted.

**Decision to test.** When a user wants evidence about one thing meeting several requirements, give the first retriever the whole original query. For only the shortlisted candidates, evaluate each required clause against a source span while retaining the original query for a final check: do these clauses refer to the same symbol, version and condition? A document mentioning lock safety for one implementation and retry support for another is not evidence of a lock-safe retry implementation. Mark an unverified clause unknown rather than satisfied; preserve negation and the distinction between requirements and preferences. This is a relevance check, never an authorization decision. Keep access restrictions, approval and protected behavior unchanged.

**Primary evidence.** [Yin et al., Findings of EMNLP 2026, pp. 34990–34991](https://aclanthology.org/2026.findings-emnlp.1644.pdf) tested MultiConIR and SSRB. For complex queries, the authors report decreases of 1.6–4.3 NDCG@10 points when decomposing for initial retrieval, but gains of 3.9–7.6 points when decomposing for reranking versus standard reranking. These are document-ranking results, not repository evidence recall or Bonsai gains. #59 supplies the independent retrieval evaluation; #296 guards exact literals before search. Neither decides *when* a compound query should be split.

**Local comparator (proposed only).** On frozen repository tasks with labeled evidence and hard near-misses, cross whole-query vs clause-union candidate generation with whole-query vs clause-aware reranking. Hold search index, eligible corpus, final candidate cap and output context budget fixed; reuse exactly the same candidate pools for each pair of rerankers and record search calls, time and tokens. Measure whether complete evidence entered the pool, then whether the final packet satisfies *all* required clauses for the right target, plus false acceptance of near-misses. Label tasks needing several files separately from single-target queries; never require a single file to establish a cross-file property. Include negative conditions, wrong-version decoys and no-answer cases. Reject the proposed default if it loses required cross-file evidence, promotes false conjunctions, or adds cost without a reproducible gain in jointly adequate packets. Reranking cannot recover omitted candidates. No local benefit or aggregation threshold established.

researchStatus: experimentRequired
stopReason: The primary comparison identifies a distinct stage decision; its local transfer requires a controlled trial, not more literature.
budgetUsed: Two external retrievals (paper landing page and paper PDF), one follow-up round; bounded by the assigned 4,000 estimated-token allowance, actual usage unavailable.
remainingWork: Local fixture labeling and comparison only if separately authorized.
experimentProposals: Add the paired stage-placement comparison above to E08/#59; unrun.
followUpLeads: None.
allocationRequests: None.
