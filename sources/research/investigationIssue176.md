# Reassign workers without spending the same reserve twice

[High-priority lead #176](https://github.com/That1Gunner560/BondaiHarness/issues/176) · 2026-12-31 · Task261231193039 · Owner scout · Base `5f0df3f24b7c123f19a981aadb81dd90b31a123b`

**Decision.** Separate the right to start new work from the cost of work already started. When a lease expires, stop accepting new actions from that worker generation. Keep its outstanding charges reserved until the host has reliable completion or cancellation evidence. Otherwise a replacement worker can spend capacity that is still in use.

## Mechanisms and boundaries

| Mechanism | Evidence and proposed host rule | Minimal comparison or failure |
| --- | --- | --- |
| Future dispatch slots | [Go's rate limiter](https://pkg.go.dev/golang.org/x/time/rate) supports future reservations. Cancellation may restore only part of the schedule because other reservations can intervene. | Compare waiting in a queue with reserving and cancelling a future slot. Recheck eligibility before sending. Never treat a local rate token as returned provider credit. |
| Settlement | [TigerBeetle's two-phase transfers](https://docs.tigerbeetle.com/coding/two-phase-transfers/) reserve an amount, allow partial posting with the rest released, and allow only one final resolution. | Host proposal — admit against a shared ledger atomically, bind settlement to the physical attempt, ignore duplicate receipts and distinguish an unused reservation from a running request. A provider is not a party to this local transaction. |
| Late-stage reserve | [ReserveGate](https://aclanthology.org/2026.findings-emnlp.50/) adjusts spending pressure with progress and gradually releases reserve. The authors report gains under tight budgets on three benchmark-derived environments. | Compare a uniform allowance, a clock-based release and release after independently verified milestones. The verified-milestone rule is a Bonsai hypothesis. An idle wait must not fund an optional action. |
| Outstanding obligations | Recompute the reserve from unfinished required checks, handoffs and reconciliation, excluding work already assigned a hold. | Add a newly required compatibility check after dispatch. Optional work must yield if the protected reserve increases. Shared checks count once only when one receipt covers both obligations. |
| Resource bounds | Track a lower bound and a defensible upper bound for incremental demand in each constrained dimension. | A necessary lower bound above available capacity rules out that plan. If valid joint upper bounds fit, resources suffice under the stated assumptions. Otherwise label capacity uncertain. A historical percentile alone cannot establish a hard cap. |
| Resize in flight | The [Kubernetes resize page](https://kubernetes.io/docs/tasks/configure-pod-container/resize-pod-resources/) was retrieved without enough relevant text to verify exact accounting. The following is a conservative proposal. | For one replaceable allocation, hold the maximum of requested, granted and observed use while changes converge. For workers that can coexist, add their live commitments. Do not release a shrinking allocation merely because a target was lowered. |

## Worked fixture · E34/E41

A synthetic budget has 100 units. Finalized costs are 30, an active attempt holds 40, and disjoint remaining verification requires 20. Only 10 are free. A 25-unit replacement cannot start just because the original lease expired. The old worker then returns a final charge of 18. Atomically move 18 to settled cost and release 22. Available capacity is now 32. Admitting the replacement leaves 7. A duplicate late receipt must leave 7.

Race two replacement requests against those 32 units. At most one 25-unit hold may succeed. Interrupt settlement, replay the receipt, and inject an overrun beyond a hold. Preserve the actual charge, pause conflicting new admissions and reconcile any deficit. An unknown final cost stays unresolved. A definitive pre-dispatch cancellation is a separate control where the full local hold can be released.

Compare with #61, #97 and #157 under identical arrivals and required checks. Measure verified work completed, stranded capacity, false refusals, deficits, settlement lag and extra dispatch delay. Reject double spending, duplicate settlement or degraded required verification. A host can enforce its own reservations only where all dispatches pass through it. Opaque account usage precludes a claim that the provider's exact remaining quota is known.

## Research handoff

researchStatus: experimentRequired

stopReason: The external review supports a bounded comparison. Transfer to Bonsai requires local evidence. The external read cap was reached. The follow-up round was used.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual tokens and ceiling status unknown. External reads 4/4 including repeats and failed attempts, follow-up rounds 1/1. Prior discovery usage recorded separately in the issue.

remainingWork: Confirm dispatch coverage, receipt finality, enforceable resource limits and the distinction between replacement and concurrent workers.

experimentProposals: [Experiment E34/E41](../../docs/experiments/backlog.md#e34e41--research-lead-176) — proposed and unrun. A pinned baseline and separate authorization are required.

followUpLeads: None.

allocationRequests: None.
