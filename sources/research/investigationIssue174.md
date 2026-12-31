# Stop a losing evaluation without overstating the winner

[High-priority lead #174](https://github.com/That1Gunner560/BondaiHarness/issues/174) · 2026-12-31 · Task261231190240 · Owner scout · Base `d87279225f213a41f5cc9fc264715168f75f7d13`

**Recommendation.** Separate three decisions. A mathematical bound can end a contest on a fixed panel. A spending cap can end an attempt with the result unknown. A claim about future workloads requires independent confirmation. Give these outcomes different records.

## Evidence

[HarnessFlow](https://arxiv.org/abs/2611.06254) explores executable harness revisions with a refinement tree and feedback archive. With 15 refinement attempts per benchmark, the authors report a mean score of 69.48%, 3.95 percentage points above Meta-Harness across their comparison. This is an external result. It does not isolate the tree policy from the archive, generator or other differences. [ParamILS](https://arxiv.org/abs/1401.3492) describes adaptive capping in algorithm configuration. [Javanmard and Montanari](https://arxiv.org/abs/1502.06197) distinguish false discovery rate (FDR) from modified FDR and present online procedures with assumptions about the test stream. The original [alpha-investing pointer](https://doi.org/10.1111/j.1467-9868.2007.00643.x) was inaccessible. The fixed-panel bounds and extra-information probe below are proposed controls.

## When is termination justified?

Assume a fixed test panel with an independent evaluator, a deterministic tie rule and mandatory behavioral checks. Preserve the eligibility of the incumbent under exactly the same scope, units, data cutoff and policy. If it becomes invalid, reopen every comparison depending on it.

| Decision | Sufficient condition | Counterexample or limit |
| --- | --- | --- |
| Minimize total cost at required quality | A fully eligible incumbent costs 100 units. The candidate has already incurred 101 irrecoverable units and all remaining increments are nonnegative. It cannot be cheaper. | A pending correction, refund, different denominator or possible higher-priority quality gain can invalidate domination. At equality apply the actual tie rule. |
| Maximize fixed-panel passes, then minimize cost | The incumbent has 9/10. The candidate has six passes and two failures, leaving two unknown. Its best possible score is 8/10. Stop and record the interval [6,8]. | Seven passes and two remaining tests can tie at nine. Continue if cost or another tie-breaker could favor the candidate. |
| Preserve the selected candidate's full record | Finish every required check on the selected winner. Stop a rival only when its optimistic bound cannot change selection under any legal completion. | An incomplete rival stays censored. If every candidate needs a full record, pruning is incompatible with that deliverable. Never label unrun tests as failures. |
| End for budget or low predicted value | Record actual spend, observed results, untested set and stop reason. | This establishes no dominance. A stochastic sample of easy cases cannot certify superiority on unseen tasks. |

The simple pass bound assumes independent scoring contributions in the arithmetic sense. With shared fixtures, grouped requirements, changing weights or a consensus reducer, derive the remaining bound from the actual reducer or finish evaluation. Do not prune a whole refinement subtree because its parent lost. A descendant can repair the defect.

## Sequential evidence ledger · E29/E36

1. Use a development panel for tree expansion. Deduplicate equivalent candidates and record parent, change, generation cost, panel identity and decision. Freeze the candidate and its claim before opening fresh confirmation data. Repeatedly selecting on the same holdout can invalidate ordinary p-values.
2. Record hypothesis family and index, target metric, minimum useful gain, task clusters, evidence cutoff, allowed looks, test method, allocated error level, observed statistic and disposition. Keep non-discoveries and aborted attempts. Do not reset the family after a restart.
3. A conservative illustrative rule allocates a family budget of 0.05 as 0.05 divided by i(i+1) for attempt i starting at one. The first two levels are 0.025 and about 0.00833. The sum never exceeds 0.05. With valid null tests at these levels, including validity under adaptive selection where required, the union bound controls the probability of any false rejection. This controls family-wise error. It is not an alpha-investing reward scheme.
4. For multiple looks within an attempt use a prespecified valid sequential test or spend that attempt's allowance across the looks. Alternatively make one fixed final decision. Consider an online FDR procedure only after its dependence and p-value assumptions are justified. A discovery never waives a protected check.

## Proposed measurement

Compare linear refinement, a flat portfolio and tree search with identical starting code, generator, feedback access, mechanism library, task splits, generation and evaluation caps. Measure independent held-out verified behavior, protected regressions, total cost including search, time to a viable candidate and censored fraction. In a small fully evaluated development panel replay the proposed cutoffs offline and require exactly the same winner and complete winner record. Report both saved work and the cost of producing the reference panel.

For a diagnostic pair, give one arm a redundant true fact that can already be derived from the evidence. Hold obligations and available actions fixed. Counterbalance order, use a length-matched control and compare redundant calls, elapsed time and verified outcomes. Extra explanation can consume attention or change sampling, so more work is a diagnostic signal rather than proof of a defect. No Bonsai search was run. This extends #44, #55, #71 and #152.

## Research handoff

researchStatus: experimentRequired

stopReason: The external evidence supports the scoped comparison. Applicability and effect size require local verification. The external read cap was reached. The single follow-up round was used.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual usage and token ceiling status unknown. External reads 4/4 including repeats and failed access, follow-up rounds 1/1. Prior discovery usage recorded separately in the lead.

remainingWork: Specify the reducer, eligibility, tie policy and confirmation design. Check bounds against exhaustive development records before any authorized optimization run.

experimentProposals: [Experiment E29/E36](../../docs/experiments/backlog.md#e29e36--research-lead-174) — proposed and unrun. Requires a pinned baseline and separate authorization.

followUpLeads: None.

allocationRequests: None.
