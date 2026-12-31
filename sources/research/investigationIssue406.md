# #406 | Measure endpoint-preserving calls without calling them wasted
Task261231035658. Normal-priority external-method review; no trial or adoption.

**Decision:** If later evaluating harness efficiency, measure the generated-token cost of calls that leave the requested edit unchanged, separately from both net patch size and verified task success. Do not turn that share into a stall threshold: reading a dependency and running the acceptance test both leave source unchanged and may prevent a wrong answer. Complementary to [#82/E38](https://github.com/That1Gunner560/BondaiHarness/issues/82), which measures the speedup of the patched software, not the cost of producing it.

**Evidence:** Aspuru-Guzik and Bernales, [Where the Tokens Go](https://arxiv.org/abs/2611.23375), [full text](https://arxiv.org/html/2611.23375v1). Each direction begins from its own stored reference tree. The authors attribute generated tokens to model calls and find roughly four-fifths of tokens in successful runs came from calls leaving the requested change unchanged. This is not an estimate of billing, avoidable work, or Bonsai’s savings. The paper itself notes that tests can accept broken changes and produce different verdicts across environments. A mutating call can also move away from the requested result.

**Unrun comparator:** Select reversible changes with a frozen initial tree A and an independently verified target B. For each harness (current Bonsai vs unmodified baseline), run A→B and B→A independently from fresh checkouts and fresh conversations; do not expose the reference diff, prior trajectory, Git history containing the answer or an undo command that trivially reveals A. Fix environment, access, model and budgets; counterbalance direction and harness order, repeat per task. Use behavior checks for completion, not exact textual identity unless expressly required. Record every attempt including failures and budget stops.

**Ledger:** For each model call, associate its tool batch with before/after fingerprints of the requested paths plus an out-of-scope diff flag. Record emitted tokens once per call; distinguish a changed requested state, unchanged state with observed read/verification, unchanged state with other/no observed tool action, and ambiguous attribution. Mark within-batch edits reversed before the boundary separately where visible; do not infer invisible reasoning or divide a mixed batch arbitrarily. Track input/cache usage, wall time and test outcomes separately. Compare paired per-task total tokens per verified success (including unsuccessful attempts), success frequency, and nonmutating spend by category and direction. Savings count only if they survive independent checks, not because the share of nonmutating calls fell. Report task variation; fixture symmetry, a small sample, equivalent alternative edits and background tool writes all constrain transfer.

researchStatus: experimentRequired
stopReason: The primary method answers the design question; only a local comparison can establish Bonsai’s costs. No thermodynamic estimator or default threshold is needed.
budgetUsed: 4,000 estimated-token ceiling; actual unknown. Two external retrievals of the same paper (abstract and HTML), one follow-up round; issue and adjacent archival disposition read separately.
remainingWork: Only the separately authorized, unrun comparator and validation of call-to-tool attribution.
experimentProposals: Paired two-direction reference-tree attribution trial described above; proposed only, not adopted or run.
followUpLeads: None.
allocationRequests: None.
