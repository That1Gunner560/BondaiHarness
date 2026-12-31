# #289: Remove abandoned edits without losing the original passing patch

Task261231031000. Normal priority. Bounded methods review only.

**Decision.** Keep the original accepted patch immutable. Test minimization as a fork after initial verification, not as a standing instruction to produce fewer lines. Treat an edit's originating action as an alternative removal unit to a final diff hunk. Neither a smaller patch nor the original patch's passing receipt certifies the new candidate. Unlike #273 (when the first correct patch existed), this asks which edits can be removed *after* success without changing required behavior. #16's structured rename and #19's milestone ordering do not establish that.

**Three methods, different claims.**

- [TRIM, Mathai et al., July 2026 preprint](https://arxiv.org/abs/2607.18161): grouping by agent trajectory can expose speculative work that looks unrelated in a final diff. Authors report reductions in their residual-edit measure with roughly half the validation cost of algorithmic baselines such as delta debugging. Tested performance was not perfectly invariant. Bonsai would need recorded edit provenance and replayable artifacts; reorder-dependent edits may not reconstruct cleanly. Classify replay failure as unevaluable, not as evidence that an edit was unnecessary.
- [RECAP, Luo et al., August 2026 preprint](https://arxiv.org/abs/2608.13292): a separately trained post-generation refiner improved the size/resolution tradeoff across four repair systems. Simpler shortening methods lost previously resolved instances. Strong evidence for including a separate pass and unchanged control; no evidence that an ordinary prompt duplicates the trained refiner or that a benchmark test suite captures every requirement. Per-instance acceptance matters even if aggregate resolution rises.
- [srcDiff, Decker et al., ICSME 2026 tool demonstration](https://conf.researchr.org/details/icsme-2026/icsme-2026-tool-demonstration/19/srcDiff-A-Programmer-Centric-Syntactic-Differencing-Tool): syntax-aware matching deliberately permits a longer edit script for a more readable view. This supports separating the executable patch from its review rendering. It does **not** establish semantic equivalence or faster review for Bonsai. Derive the view from the actual base and candidate, bind both revisions, and fall back to the full diff on unsupported syntax or omitted material.

**Unrun E10 companion.** Freeze base, original passing patch, original trace and mandatory checks. Compare unchanged original, bounded final-hunk removal, and matched-budget trajectory-group removal; include tasks with linked edits that cross files and apparently redundant changes that protect a rare case. Evaluate each resulting patch afresh with identical protected tests plus independently chosen, held-out requirement checks. No edits to the oracle. Abstain and retain original on unresolved coverage, ambiguous intent, or nonreplayability. Measure paired retained original successes, lost requirements, validated reductions and verification cost, including failed removal attempts. Separately compare full diff versus syntax-aware view plus full diff for the *same* candidate and measure review errors/time. No evidence here establishes global minimality or an optimal budget.

researchStatus: experimentRequired
stopReason: All three source pointers support distinct method comparisons; transfer and behavioral retention require local evidence.
budgetUsed: Three external retrieval requests in one initial batch, zero failures, repeats or follow-ups. Three primary abstracts; full methods and implementation unreviewed. Internal issue and three prior report headers checked separately. Estimated token ceiling 4,000; actual usage unknown.
remainingWork: Establish trace replay coverage and independent requirement oracles before an authorized comparison. No benchmark reproduced.
experimentProposals: E10 companion contrasting unchanged, final-hunk and trajectory-group minimization under matched validation budgets; separate blinded review-rendering comparison. Proposed/unrun.
followUpLeads: None requested.
allocationRequests: None.
