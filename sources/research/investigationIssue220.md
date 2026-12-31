# #220: Check whether a worker actually needs to wait before admitting a replacement

**Decision.** Test a repeatable readiness check at the local executor's admission boundary. A tool invocation that *might* block is not a newly free model slot, host reservation, or spending allowance. Do not convert silence or predicted duration into permission to launch. This adds a specific predicate to existing #75 coordination and #97 host-resource gating; it changes neither #76 message routing nor E06's baseline worker budget.

**Evidence and applicability.** Oracle's [ManagedBlocker](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ForkJoinPool.ManagedBlocker.html) and [managedBlock contract](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ForkJoinPool.html#managedBlock(java.util.concurrent.ForkJoinPool.ManagedBlocker)) distinguish an immediate nonblocking acquisition from a wait; the pool *may*, not must, compensate with a spare. This is an API contract for Java threads, not evidence that agent throughput improves. Proposed Bonsai analogue: consult an idempotent readiness check per tool invocation; if immediately complete, consume the result once and admit no substitute on its account. If wait is confirmed, consider independent ready work only when still within each corresponding reservation/cap. Reconcile completion racing with admission; do not admit twice, release write ownership, or overlap a dependent verifier. A single-thread transient wait may not free RAM or remote quota. A backend exposing only submit and final response cannot distinguish true blocking and must retain the conservative baseline. Instrumentation adds event and recheck cost; an asynchronous executor that already separates waits from permits may have nothing to gain.

| Intake candidate | Evidence and transfer decision |
|---|---|
| Potential versus real blocking | Verified contract above; test only at an observable boundary. |
| Minimize unusable residual resources | [Weng et al., ATC 2023](https://www.usenix.org/conference/atc23/presentation/weng) measured fragmentation in partial-GPU placement; relevance requires separate allocatable pools and compatible job shapes. No GPU scale result transfers to a single worker pool. |
| Sample a new batch | [Jajoo et al., NSDI 2022](https://www.usenix.org/conference/nsdi22/presentation/jajoo) use similar tasks within a job to estimate properties. A unique heterogeneous coding DAG may not repay sampling overhead; no sampling proposal here. |
| Learn forbidden assignment combinations | Unverified; would need repeated labeled incompatible pairs beyond already-known hard constraints. |
| Overlap mature, insensitive work | Unverified; would need measurable input stability and bounded rework. |
| Schedule inference around tool progress | Distinct from a readiness predicate; richer progress signals and associated scheduling benefits unverified. |
| Profile application-specific bottlenecks | Attribution and host telemetry overhead unverified; no new scheduler implication assumed. |
| Cancel causal contention source | Unverified; requires reliable attribution and reversible cancellation. Do not cancel either holder or waiter from this report. |
| Tune throughput and latency jointly | No optimum established; use both as evaluation measures, not a tuning rule. |
| Predict peak memory before admission | Unverified. A blocked operation can still retain memory; do not relax existing resource caps. |

**Smallest unrun E06 control.** Replay one dependency-gated producer/verifier plus an independent task with identical slots, tooling, work mix and hard caps: (A) current fixed gate, (B) compensation on every potentially blocking call, (C) compensation only for confirmed waits with independently free resources. Include a cache hit, a real wait, and completion racing the probe; repeat with a held memory reservation. Record unnecessary launches, duplicate completions, verified tasks per minute, p95 completion latency, peak resource use and bookkeeping cost. Reject if any stale dependent starts, duplicated work or cap breach; prefer C only if it reduces B's gratuitous starts and improves A's throughput or tail latency without material regression in the other. No local measurement, implementation, or adoption.

researchStatus: experimentRequired
stopReason: External contract distinguishes a testable admission decision; Bonsai effect and executor signals remain unmeasured.
budgetUsed: Four external source requests (3 initial, 1 follow-up; no retries), one follow-up round; internal issue scopes #220/#75/#97/#76 checked separately. Estimated-token ceiling 4,000; actual tokens unknown.
remainingWork: Confirm a local executor has an observable wait boundary; run the E06 control only with authorization.
experimentProposals: E06 readiness-gated replacement control, unrun.
followUpLeads: None; unmatched candidates not verified or adopted.
allocationRequests: None.
