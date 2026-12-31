# #415 | Report what the evidence can settle
Task261231035938. External methods review; no trial or adoption.

**Decision to test:** Keep the original evaluator output intact. Add a reporting layer for a frozen task claim, not another planner or a new reward. For each mandatory obligation record what observation establishes success, what contradicts it, and whether the obligation concerns final state or a required historical action. On each run label the whole conjunctive claim verified pass only if all mandatory obligations pass; verified fail if any is demonstrably false; otherwise unknown. Missing verification is not proof of failure. Among N comparable runs with P verified passes and U unknowns, report the possible success fraction [P/N, (P+U)/N]. These are bounds on this observed set given sound evidence, not statistical confidence intervals. Overlapping bounds alone do not justify a directional winner or a tie.

**Methods and boundaries:**
- [Gao & Zhou, findings, Table 3 and limitations](https://arxiv.org/html/2605.10448v1): A locked evidence checklist and post-run records can preserve some benchmark orderings while leaving others unidentified. A fully observed but incorrect checklist can still support the wrong claim. Integration: evidence receipt after a run, independent of the agent's assertion; distinguish an ambiguous requirement from an unrecorded fact.
- [PartHackBench, abstract](https://arxiv.org/abs/2609.29578): Compare pairs matched on final predicate satisfaction and attribution but with different prior histories. For a final-state obligation, a rolled-back milestone must not improve credit. Countercontrol: if performing the action was itself explicitly required, trustworthy history should matter. No grade invariance claim across different ownership or objectives.
- [Senior SWE-bench, abstract](https://arxiv.org/abs/2612.35119): Solution-adapted executable tests handle unspecified interfaces; quality judgments and behavior can disagree. Adapt the test adapter, not the required outcome. If the task’s intended outcome is itself ambiguous, a passing adapter does not resolve author intent. Keep quality separate unless explicitly mandatory.
- The changing-rubric and scenario/contradiction pointers were not independently verified in this allocation. No design recommendation relies on them.

**Delta:** [#20/E15](https://github.com/That1Gunner560/BondaiHarness/issues/20#issuecomment-8112971185) addresses lost or distorted requirements before scoring. [#63/E26–27](https://github.com/That1Gunner560/BondaiHarness/issues/63#issuecomment-8114104812) audits evaluator obligations and shortcut acceptance. Here the obligations stay fixed: vary availability of decisive evidence and the relevance of historical evidence; measure which *reporting claims* remain justified.

**Proposed local comparison (unrun):** Independently adjudicate complete runs before hiding designated final receipts in a paired copy; retain the full evidence for the reference only. Include equivalent interfaces, rolled-back state-only milestones and explicitly required historical actions. Compare original binary output vs. frozen evidence labels/bounds. Require bounds to contain the complete-evidence reference fraction in every evaluated cohort, no false passes/fails introduced by masking, and no advantage from irrelevant history. Report unknown fraction with complete receipts, interval width under masking, justified vs. unjustified directional claims, and review cost. An all-unknown policy passes coverage trivially: reject it if it abstains on independently decidable controls. If receipts, attribution or a defensible reference cannot be obtained, mark the test inconclusive.

researchStatus: experimentRequired
stopReason: A distinct reporting decision is supported; transfer and review cost require local measurement.
budgetUsed: Four external retrieval requests including one follow-up, within the 4,000 estimated-token ceiling; actual tokens unknown. Issue and related issue/closure metadata inspected separately.
remainingWork: Independently authorized comparison with retained reference evidence; no execution or product change.
experimentProposals: Paired receipt-masking and history-relevance reporting control, proposed/unrun.
followUpLeads: none.
allocationRequests: none.
