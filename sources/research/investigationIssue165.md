# Separate cache savings from warm-run carryover

[High-priority lead #165](https://github.com/That1Gunner560/BondaiHarness/issues/165) · 2026-12-31 · Task261231181445 · Owner scout · Base `484da21e8aeda5a160b7c043b62779e462e13223`

**Recommendation.** Report two effects separately. How much does a variant cost from an isolated start, and how much does it cost in a specified reuse regime? If B always follows A on a shared prefix, B can inherit a subsidy from A. A single ordered comparison cannot identify the cause.

## Evidence and boundaries

[Anthropic's caching guide](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) documents distinct read and write pricing, write lifetimes and model-specific exceptions. A token count alone cannot identify spend. The [Amazon Science switchback study](https://www.amazon.science/publications/carryover-detection-in-switchback-experimentation) compares estimates under different assumed lag lengths to detect an insufficient carryover window. A stable contrast alone cannot prove clean isolation. The statistical test has design assumptions and is not automatically valid for an arbitrary sequence of calls.

The supplied [first paper](https://arxiv.org/abs/2612.15434) and [second paper](https://arxiv.org/abs/2611.22238) were inaccessible. No result is attributed to them. The issue's product bug pointer was not verified. Treat aggregate disagreement as a constructed fault, not a claim about a specific release.

## Comparison design · E06/E34

| Decision | Proposed check | When it cannot support a claim |
| --- | --- | --- |
| Count each attempt | Join model, route, attempt ID, billing basis, raw input, reads, writes by lifetime, output and finality. Deduplicate receipts, preserve retries and failed work as in #157. | Missing final charges remain unknown. Keep failed attempts in the denominator. A subscription allowance does not establish a dollar price. |
| Reconcile totals | Declare each adapter's inclusive or exclusive field definitions. Where a complete write breakdown exists, compare the sum with its parent. Price components once. | An inclusive total must not be added to its components. Without a documented partition, withhold the decomposition. |
| Control initial state | Block by task and backend, randomize balanced AB and BA orders. For an isolated arm use independently verified empty namespaces. For a reuse arm start each variant after identical priming, charge the priming once and state the amortization horizon. | A fresh conversation or client does not prove provider cache isolation. On opaque routes report observed mixed-state cost. Do not alter prompt content to force a miss. |
| Check carryover | Compare paired results by prior variant, period and lag. Prespecify a longer exclusion window and compare the estimate with the primary window. Retain queue delay and cache state separately. | If the winner changes, report the order dependence and withhold a general ranking. An imprecise null result leaves residual carryover possible. |

**Fault fixture.** In a synthetic exclusive schema, report 400 ordinary inputs, 600 cache reads and 100 writes, of which 60 are short-lived and 40 long-lived. The input count is 1,100. Change 40 to 30 while retaining the 100 total. The adapter should flag an unexplained ten-token discrepancy, keep the attempt and avoid imputing a discount. Add a second fixture where the total already includes all components. Repeat an identical receipt, then issue a distinct retry.

Extend #100 and #157. Compare naive ordered totals with reconciled and order-balanced estimates at equal verification requirements. Report cost per independently verified task including failures, latency distribution, unknown-cost fraction, order effect and reconciliation errors. Reject a savings claim if missing cost could reverse it, protected behavior regresses or cache isolation is unobservable for the claimed regime.

## Research handoff

researchStatus: experimentRequired

stopReason: The scoped comparison is specified. Its value and failure rate require local evidence. The external read cap was reached.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed for this investigation. Actual tokens and ceiling status unknown. External reads 4/4 including unsuccessful attempts, follow-up rounds 0/1. Prior discovery usage separately recorded in the issue.

remainingWork: Map the chosen adapter's documented usage fields and test whether order or missing receipts change the ranking.

experimentProposals: [Experiment E06/E34](../../docs/experiments/backlog.md#e06e34--research-lead-165) — proposed and unrun. Local execution requires separate authorization and a pinned baseline.

followUpLeads: None.

allocationRequests: None.
