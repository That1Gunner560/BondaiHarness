# Make benchmark totals reproducible across retries and late corrections

[High-priority lead #161](https://github.com/That1Gunner560/BondaiHarness/issues/161) · 2026-12-31 · Task261231042602 · Owner scout recovery

Original base `80892d4d5fef73e49ae9b3b7a815e8ecc41218d6` · Reconciled against `6e6b22dbb1c9fa8bbb1ea7afdcabc80e56fa651b`. Independent review after the interruption. No prior private draft was available for verification.

**Decision.** Before trusting a performance difference, run the same frozen evidence through the evaluation path twice. Require identical sample membership, final outcomes, token counts and fixed-point cost totals. Also compare against a small independently calculated answer. Two identical reducers can agree on the same mistake.

## Evidence and limits

[Deequ](https://cdn.amazon.science/12/62/7a066bf44199afea06ec73f23ad0/unit-testing-data-with-deequ.pdf) describes declarative tests for data constraints. [Databricks' usage table](https://docs.databricks.com/aws/en/admin/system-tables/billing) documents additive corrections that negate an original record and, where applicable, enter a replacement. [Microsoft Research](https://www.microsoft.com/en-us/research/publication/trustworthy-experimentation-under-telemetry-loss/) analyzes loss and bias in experiments. These support validation, corrections and missingness checks. The remaining rules are proposed controls. The additional join reference was inaccessible and individual tracker incidents were not reproduced.

## Minimal counterexample

A sample has one attempt with two usage receipts of 40 and 60 tokens and three test results. Joining both detail tables on the attempt creates six rows and a naive sum of 300. The reference total is 100. Roll each table up to one row per attempt before joining. The total must stay 100 even if the number of tests changes. A later correction of 60 to 55 adds −60 and +55, giving 95. Replaying the same correction ID must leave 95.

## Proposed acceptance matrix · E29/E34

| Boundary | Candidate rule and paired test | Reject the result when |
| --- | --- | --- |
| Data quality | Before aggregation validate IDs, required fields, units, foreign keys and uniqueness at the declared level. Insert a duplicate and an orphan. | A malformed row silently vanishes or a missing charge becomes zero. |
| Evidence joins | Use separate sample, attempt, span, test and receipt IDs. Reconcile each subtotal with its source. Vary test count alone. | Cost changes with the unrelated child count. Distinct retries must still contribute cost. |
| Late usage | Keep immutable, uniquely identified corrections linked to their originals. Report the as-of cutoff and versioned revised result. | Retractions count twice, an incomplete correction is treated as final, or a prior published snapshot changes in place. |
| Artifact names | Namespace by run, sample, attempt and producer. Check contents against each producer's recorded digest before merging. | Same name with different verified bytes overwrites either result. Identical bytes can share storage while retaining both provenance records. |
| Terminal result | Persist the retry policy and its terminal decision, separately from the sequence of earlier outcomes. Test pass→fail and fail→pass with a policy that selects the final attempt. | An earlier pass masks a terminal failure or an incomplete attempt is mistaken for a pass. Report flakiness separately. |
| Resumed evaluation | Freeze scorer and reducer versions, parameters, weights, ordering, seeds, missing-value policy and rounding. Resume midway with a different local default. | The saved evaluation silently uses that default or diverges from the uninterrupted run. |
| Dynamic samples | Persist admission of each sample and epoch before dispatch. Reconcile admitted, terminal, pending and excluded counts. Distinguish new samples from retries. | A sample added after launch is lost on resume. Adaptive additions require a separately stated estimand and inclusion policy. |
| Telemetry loss | Use an independent admission record. Drop the same number of records in each arm, selecting failures in one arm and successes in the other. | Balanced observed counts alone pass the loss check. Without an independent source, report absolute loss as unknown. |
| Identical comparison | Replay a multi-span fixture with reordered events and a duplicate delivery. Use deterministic units and preserve the same reporting cutoff. | Any nonzero A/A token or cost difference, wrong expected answer or changed sample set survives. |

**Bias check.** If both arms admit ten samples and each truly passes five, dropping two failures from A and two successes from B produces 5/8 versus 3/8. Equal reported counts hide a 25 percentage point gap. With two unknown outcomes in each arm, pass-rate bounds on the original ten are 50–70% and 30–50%. Equality remains possible. This is arithmetic on a constructed fixture, not a measured result.

Extend #63, #157 and #165. Start with a frozen ledger versus a simple independent reducer. Report rejected runs, unresolved usage, late revision size, additional processing cost and time to finalization. A zero-difference requirement applies to identical evidence, not independent stochastic model runs.

## Research handoff

researchStatus: experimentRequired

stopReason: The external evidence supports the scoped comparison. Applicability and effect size require local verification. The recovery read cap was reached.

budgetUsed: Owner scout recovery pass, 4,000 estimated research tokens allowed. Actual usage and token ceiling status unknown. External reads 4/4 including repeats and failed access, follow-up rounds 0/1. Earlier interrupted usage and all-session totals unknown.

remainingWork: Pin the sample and retry policies, independent admission ledger and reducer settings before running the integrity fixtures.

experimentProposals: [Experiment E29/E34](../../docs/experiments/backlog.md#e29e34--research-lead-161) — proposed and unrun. Requires a pinned baseline and separate authorization.

followUpLeads: None.

allocationRequests: None.
