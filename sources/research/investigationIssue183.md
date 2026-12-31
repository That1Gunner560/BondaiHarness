# Make a routing portfolio earn back its development cost

[High-priority lead #183](https://github.com/That1Gunner560/BondaiHarness/issues/183) · 2026-12-31 · Task261231194316 · Owner scout · Base `42edb41bb54b3b60f26ef313c35b8f56884bf6d5`

**Recommendation.** Start with one capable baseline and one complementary branch. Choose the number of branches and the selector together. Expand only when a router using information available before execution preserves required behavior and recovers the extra investment on an independently held-out workload.

[Generalization in portfolio-based algorithm selection](https://arxiv.org/abs/2012.13315) analyzes overfitting from the portfolio and selector together. A simple router does not eliminate the risk of selecting from too many candidates. [Mixture of Self-Improving Branches](https://arxiv.org/abs/2609.37834) describes evolving different branches on subsets where each has relative strengths, then routing before execution. Its development-selected results motivate a comparator. They do not establish a portfolio size or payback horizon for Bonsai.

## Proposed comparison · E20/E23

| Stage | Procedure | Failure to detect |
| --- | --- | --- |
| Outer split | Group related repositories, task templates, variants and retries together. Reserve unseen families and a later time slice. | Near-duplicates on opposite sides can make a specialized branch appear transferable. |
| Inner search | Within each development fold regenerate the candidate branches, select complementary subsets and fit the router. Compare one, two and a small capped set at the same total optimization allowance. | Tuning heads on the whole panel before splitting leaks the evaluation cases into the portfolio. |
| Specialization | Compare repeated general refinement with assigning additional work to cases where branches differ. Include shared failures and periodically recheck shared successes. | Focusing only on current wins can abandon common hard cases or lose previously verified behavior. |
| Routing | Compare the best fixed branch chosen on development data, a simple pre-task rule, a learned selector and a cost-matched random choice. Report a hindsight best-per-task result only as a diagnostic ceiling. | A selector cannot use final cost, oracle outcome or future traces. Any probe it does use is charged. |
| Transfer | Freeze the selected system and evaluate on the untouched families. Group uncertainty by family. Report worst-family regressions and routing mistakes alongside averages. | A large hindsight gain with a weak real selector is evidence against deploying the router. |

**Cost test.** Use one consistent metered unit. Record incremental setup cost F for search, failed refinements, training, evaluation and maintenance before the next revision. At matched quality, subtract the portfolio's expected per-task cost from the baseline's, including routing, failures, fallback and verification. Call this saving s. If s is positive, the first volume that covers F is the ceiling of F divided by s. With F = 600 units and s = 0.30 per task, 2,000 tasks are needed. If a refresh is expected after 1,200 tasks, only 360 units are recovered. If s is zero or negative, cost savings alone cannot justify adoption.

Keep distinct quotas, human effort and latency separate unless a justified conversion exists. If verified success differs, report total cost per verified completion at equal service and safety requirements. An opaque subscription allowance cannot support a precise dollar estimate. For an unavailable route, compare only the branches the host can actually choose. This extends #44, #48 and #174.

## Research handoff

researchStatus: experimentRequired

stopReason: The scoped comparison is specified. Transfer to Bonsai requires local evidence.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual tokens and ceiling status unknown. External reads 2/4 including repeats and failed attempts, follow-up rounds 0/1. Earlier discovery usage recorded separately in the issue.

remainingWork: Define workload families, evaluation horizon, allowable routing features and a common measured cost basis. Check retained behavior and savings on untouched families.

experimentProposals: [Experiment E20/E23](../../docs/experiments/backlog.md#e20e23--research-lead-183) — proposed and unrun. A pinned baseline and separate authorization are required.

followUpLeads: None.

allocationRequests: None.
