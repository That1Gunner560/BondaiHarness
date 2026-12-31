# Replay the decisions a scheduler actually observed

[High-priority lead #163](https://github.com/That1Gunner560/BondaiHarness/issues/163) · 2026-12-31 · Task261231042602 · Owner scout recovery

Original base `80892d4d5fef73e49ae9b3b7a815e8ecc41218d6` · Reconciled against `6e6b22dbb1c9fa8bbb1ea7afdcabc80e56fa651b`. Independent review after the interruption. No prior private draft was available for verification.

**Decision.** Persist stable identities, the set of completions visible at each scheduling decision and the resulting action. An ordered list of final results cannot recover what was pending at the moment of choice.

## Evidence

- [Camunda message correlation](https://docs.camunda.io/docs/components/concepts/messages/) describes ambiguity when several subscriptions share a key. It also documents that buffered message ID checks have a limited lifetime. Use unique interaction keys plus durable duplicate detection. Correlation alone cannot establish authority.
- A [Temporal Python SDK issue](https://github.com/temporalio/sdk-python/issues/1881) reports that regrouping completions during replay changed which action ran next and which handle received a payload. This is a reported failure with a reproducer, not an independently reproduced fault in Bonsai or a claim about current releases.
- [Hudi incremental query checkpoints](https://hudi.apache.org/docs/sql_queries/) illustrate changing the checkpoint basis from request time to completion time. [Scotty stream slicing](https://scotty.stream/about.html) describes sharing disjoint partial aggregates between overlapping windows. These are transferable design patterns, not recommendations to install those systems.

## Proposed journal contract · E30/E34

| Record | Minimal identity and guard | Failure fixture |
| --- | --- | --- |
| Task and generation | Give a logical task a durable ID independent of list position. Increment generation on replacement or restart that invalidates earlier work. Keep distinct attempt IDs within a generation. | Reorder A and B, then replace A. A late result must attach to the retired generation only. |
| Wakeup | Bind run, task, generation, wait ID, expected event kind and authenticated sender scope. Consume the wait and record event ID atomically. Validate the active lease and deadline. | A duplicate after buffer expiry must not wake twice. Reject stale, unauthorized and wrong-wait messages without consuming a valid wait. |
| Configuration | Bind the effective user-selected model and reasoning variant to a configuration revision. Log any authorized transition. | A synthetic completion must not reset the choice to a default. If the selection changed while asleep, compare against the current authorized revision and reconcile explicitly. |
| Obligation | Store obligation ID, subject revision, required decision and resolution evidence apart from notification delivery, read and dismissal state. | Dismissing a notice leaves its obligation open. Only an applicable decision, verified satisfaction or explicit supersession changes it. |
| Scheduler activation | Persist activation ID, newly visible completion set, observed order if relevant, outstanding work, selected branch, and outgoing command IDs. | Replay against recorded batches and stop at the first divergent command before dispatching any live effect. |
| Tool-only response | Compare ordered tool names, target, typed arguments, call identity mapping and result links alongside visible text. Keep protected arguments in permitted storage. | Two blank messages calling different tools must compare unequal. Normalize incidental IDs only with a consistent bijection. |
| Publication cursor | Assign a durable commit sequence when results become visible. Advance a consumer through a contiguous committed prefix after durable processing. Deduplicate on replay. | B starts after A and finishes first. Publish B, crash and resume, then publish A. Neither result may disappear or cause a repeated effect. |
| Budget windows | Key by resource, account, unit, time basis, policy version and half-open boundaries. Split intervals at every start and end, then combine shared slices for each window. | A point charge at the shared boundary belongs to the later slice. Do not sum overlapping report totals as if they were independent spend. |

**Smallest causal witness.** Start A and B. The policy schedules a progress check if one finishes while the other remains pending. Otherwise it schedules final verification. The histories `[{A}, {B}]` and `[{A, B}]` can both flatten to A followed by B. Only the first history should schedule the progress check. Require the reference replay to reproduce each branch and its emitted tool calls, then deliberately flatten the batches as a negative control. No live calls are needed to specify the expected journal.

**Window witness.** For windows [0,10) and [5,15), place charges of 2, 3 and 5 units at times 1, 5 and 10. Window totals are 5 and 8. Unique underlying cost is 10, not 13. A correction at time 5 must revise both affected views once while changing the unique ledger once. Non-additive measures such as percentiles need mergeable distributions or raw observations.

Extend #75, #87 and #157. Compare flat replay with the journal at each decision. Reject a wrong branch, lost result, duplicate effect, stale wake, accidental closure or incorrect balance. Measure bytes per event, replay latency, deduplication state and publication lag. Where the runtime hides scheduling batches, mark exact replay unsupported and limit claims to observed outcomes.

## Research handoff

researchStatus: experimentRequired

stopReason: The external evidence supports the scoped comparison. Applicability and effect size require local verification. The recovery read cap was reached.

budgetUsed: Owner scout recovery pass, 4,000 estimated research tokens allowed. Actual usage and token ceiling status unknown. External reads 4/4 including repeats and failed access, follow-up rounds 0/1. Earlier interrupted usage and all-session totals unknown.

remainingWork: Determine which scheduler boundaries and durable commit identities are exposed. Verify the two histories and budget fixture before claiming causal replay.

experimentProposals: [Experiment E30/E34](../../docs/experiments/backlog.md#e30e34--research-lead-163) — proposed and unrun. Requires a pinned baseline and separate authorization.

followUpLeads: None.

allocationRequests: None.
