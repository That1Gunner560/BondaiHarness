# #394: Require scoped deployment evidence for feature-flag retirement
Task261231035128 · Methods review only, not an implementation or adoption decision.

researchStatus: experimentRequired
stopReason: The primary source supports feasibility but does not isolate the value of a live configuration lookup. A controlled local comparison is the next discriminating step.
budgetUsed: Two external retrievals, including one full-text follow-up. Only the verified abstract is relied on. Four external retrievals were permitted. Token budget was 4,000 estimated; exact consumption is unavailable.

Evidence: Chandratre and Datar, [Automating Feature Flag Cleanup at Scale with Multi-Agent LLM Systems](https://arxiv.org/abs/2610.31351), report engineer-approved cleanup PRs for 45 of 50 selected stale flags in a staged workflow that queried runtime configuration. This is not stale-flag discovery precision, proof of correct retirement in every environment, or evidence that querying configuration alone caused the approvals. Adjacent lead #85 addresses duplicate effects on recovery, not which behavior should remain after a flag is removed.

Decision to test: Separate “which value currently serves this deployment?” from “may the fallback now be retired?” Even uniformly enabled cohorts may depend on an intentional emergency switch. Before proposing branch removal, request read-only evidence identifying the flag, environment, covered cohorts and variants, configuration revision and observation time. Partial scope, stale evidence, missing authorization or unknown retirement intent should produce a specific request for evidence rather than a guessed edit. Recheck if the deployment revision changes before review.

experimentProposals: For identical repository and test snapshots, supply synthetic deployment manifests representing settled true, settled false, staged rollout, an emergency switch, a stale revision and unavailable configuration access. Compare repository-only, stale or wrong-scope evidence, and fresh correctly scoped evidence with equal model and tool budgets. Use independently declared retirement policy plus branch behavior across all cohorts as the oracle. Count unsafe removals and unnecessarily deferred eligible cleanups separately, alongside preserved behavior and added latency. Include an immutable, unambiguously retired flag as a control. Run with fixtures first; a G1 read-only integration would require separate authorization and need not be built for this comparison.

remainingWork: Run the paired fixture comparison and inspect error types. No trial, adoption, production access or repository changes performed.
followUpLeads: None proposed pending the comparison.
allocationRequests: None.
