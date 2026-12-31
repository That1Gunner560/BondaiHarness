# #388: Spend search evaluations on comparable feedback and final evaluations on unresolved choices

Task261231034904. Bounded external methods review; no trial or adoption.

**Decision.** Test a two-stage allocation before adding more random task draws to every scaffold. Keep search candidates comparable using shared tasks; then buy missing, paired observations where the shortlist remains ambiguous. Neither the search score nor winning the final comparison constitutes independent release evidence.

**Primary evidence.** Luo et al., [Where Should the Evaluation Budget Go in LLM-Driven Agent Scaffold Evolution?](https://arxiv.org/html/2610.37276v1), October 2026 preprint, directly studies scaffold evolution. Their EvalAlloc uses fully evaluated early scaffolds to choose shared informative tasks and calibrate item parameters; it freezes those parameters during evolution. Selection then refits, compares finalists on common tasks, and reuses eligible observations rather than recomputing cells. In four benchmarks and two evolution frameworks the authors report better mean performance than full evaluation in most settings with about half the candidate-by-task cells. This is not twice the efficiency in tokens, runtime, or verified Bonsai repairs. The reported results concern the complete allocation design, not a guaranteed gain from each component.

| Mechanism | Minimal comparator | Deciding evidence |
|---|---|---|
| Sparse evolutionary feedback | Same number and cost of cells sampled independently per candidate versus shared-core plus exploration; include a fixed random core and transparent paired raw score before crediting calibration. | On frozen candidate sets, does ordering improve near the shortlist boundary? Separately regenerate candidates under each schedule; replay of a fixed pool cannot show that better feedback generated better candidates. |
| Comparable scoring epochs | Compare fixed warm-up item calibration against each-round refitting on the same observations. | Check rank reversals for unchanged candidates and loss of specialists on non-core task families. If the task/checker version changes, do not silently compare scores across epochs. |
| Final confirmation | Winner by search score versus the same shortlist under matched-cost random confirmation versus overlap-aware paired elimination. | Compare chosen scaffold with an independently evaluated reference on held-out tasks. Distinguish a good scaffold missing from the shortlist from a good finalist selected against. Count warm-up, shared-core observations, retries and final calls once, including their actual token/time costs. |

**Bonsai applicability and limits.** An offline host can store a sparse matrix with task, scaffold, environment, verifier and sampling identities; a matching deterministic observation can be referenced in both stages, but is not independent evidence twice. Stochastic outcomes may require new replicates. Warm-up can miss difficult or newly introduced families. A thin margin may not justify picking a winner; allow ties/escalation to independently authorized evaluation. No scorer, repeated-run infrastructure, cost distribution or transfer performance is assumed available in G0/G1. Existing #295 audits false exclusions by a cheap screen; #371 corrects selection optimism; #383 studies near-cutoff lead comparisons. This question is specifically how scarce candidate-task observations condition *generation* and then *final selection*. It does not replace ordinary verifier or replay gates (#63/#87).

researchStatus: experimentRequired
stopReason: Direct primary method and separate generation-versus-selection controls identified; Bonsai efficacy needs local data.
budgetUsed: Estimated ceiling 4,000 tokens; actual unknown. Two external retrievals (primary abstract and its linked HTML in one follow-up), no failures or repeats.
remainingWork: Predeclare cost ceiling, independent evaluation population, eligibility for reuse, shortlist loss measures and task-family coverage before a separately authorized comparison.
experimentProposals: E29/#55 sparse independent versus shared-core search feedback crossed with no, random and paired shortlist confirmation; separate frozen-pool and regenerated-search effects under matched cost and held-out evaluation, proposed/unrun.
followUpLeads: None.
allocationRequests: None.
