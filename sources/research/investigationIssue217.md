# #217 | Test the selector across revisions before trusting merge reuse
Task261231022905 • [issue](https://github.com/That1Gunner560/BondaiHarness/issues/217) • methods review only.

**Decision:** Add a selector-correctness check to the proposed E10 comparison, not a more elaborate ranking model. Two green parents can still produce a failing merge. Parent results may inform intermediate scheduling only, never certify the merged revision. Unlike #21 (which tests to select), this asks whether the implementation remembers the right dependencies as history branches and rejoins. #43 concerns applicability of context, #86 reusable build bytes, neither is a current test result.

| Method | Assumption / limitation | Bonsai boundary and check |
|---|---|---|
| Compare the selector to clean full runs across a revision sequence | [Zhu et al., RTSCHECK, introduction](https://mir.cs.illinois.edu/awshi2/publications/ICSE2019.pdf) used generated, historical and bug–fix sequences; seven rules exposed 27 bugs across three Java selectors. Its failure comparisons assume stable, order-independent tests. Matching pass/fail cannot detect all behavior changes. | Use full-suite outcomes as the reference for newly failing tests; separate flaky/inconclusive outcomes rather than treating them as selector misses or successes. |
| Track merge parents rather than treating history as linear | [Gligoric et al., Regression Test Selection for Distributed Software Histories, introduction](https://mir.cs.illinois.edu/marinov/publications/GligoricETAL14TestSelectionDVCS.pdf) found fewer selected tests against a linearized baseline, under its safe base-selection model. Selected-test count is not elapsed time. Parent success alone does not satisfy those assumptions. | Shadow any proposed omission against the merged tree; store the parent and dependencies used to justify it. Unknown inputs, conflict resolution or missing evidence trigger conservative rerun, not a cached pass. Retain mandatory full final verification. |

**Smallest unrun comparison:** Inside E10, use a deterministic branch diamond: base contract passes; each parent passes separately; combining a changed caller and callee introduces a reproducible failure only on the merge. Include a harmless edit and a missing-dependency-record variant. Compare #21’s first-parent conservative selector to a parent-aware shadow selector against a fresh isolated full run for every snapshot. Report newly failing tests omitted (with denominator), intermediate full fallbacks per eligible revision with reasons, and end-to-end time including selection. Reject the tested rule on a single reproducible missed failure or an untraceable skip; no misses in fixtures is not a soundness proof. Keep the simpler method if no benefit after overhead. More representative histories are necessary before any rollout.

**Other scout mechanisms:** Omission receipts and fallback counts above are proposed observable diagnostics, not validated safeguards. Failure-cause isolation, cross-package fact reuse, incremental rule evaluation and reopening pruned verifier obligations need their own completeness/invalidation assumptions; no evidence here establishes those. Simple-versus-composite ranking and co-change learning might order tests but do not justify skipping one. No recommendation to implement these or claim a measured local gain.

researchStatus: experimentRequired
stopReason: Two complementary primary sources establish the bounded, incremental decision; remaining soundness and payoff depend on actual Bonsai histories.
budgetUsed: 2 external retrieval requests (2 primary PDFs in one batch), 0 repeats/failures, 0 follow-up rounds; 4,000 estimated-token ceiling, actual tokens unavailable.
remainingWork: Local E10 comparison and replay on real merge histories if separately authorized.
experimentProposals: Extend E10 with branch-diamond selector differential and clean full-suite oracle; unrun.
followUpLeads: None proposed.
allocationRequests: None.
