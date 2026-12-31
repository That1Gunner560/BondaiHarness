# #124: Own the subprocess before it can run; release the workspace only after quiescence
Owner-side bounded methods review. Task261231040929. [Issue and intake pointers](https://github.com/That1Gunner560/BondaiHarness/issues/124).

**Design fork.** Do not derive “safe to reuse this workspace” from the tool's exit code or the receipt of a cancellation response. Evaluate a task-scoped supervisor that acquires enforceable cleanup ownership before execution, then reports command outcome, output completeness and workspace-release eligibility independently. A tool can exit successfully with incomplete diagnostics and descendants still holding a task directory. A quarantine is not a successful teardown. Preserve a recovery owner whenever release is denied.

**What actually transfers.** [Microsoft's Windows process-creation account](https://devblogs.microsoft.com/oldnewthing/20230209-00/?p=107812) identifies a precise crash window in create-suspended, assign-to-job, resume. Creation with a job list on supported Windows assigns the process before its first thread runs. The account assumes termination on last job-handle close; another open handle changes crash cleanup. This is evidence for ownership *at creation*, not proof of tree-wide cleanup for any Bonsai backend. Do not enable job escape or kill a shared worker job to cancel one multiplexed request. [Bazel](https://bazel.build/remote/creating) confirms persistent workers can process protocol requests and responses; persistence is a counterexample to “kill the entire worker whenever one request finishes.” The exact post-response workspace guarantee was not confirmed in retrieved text. The [Go command documentation](https://pkg.go.dev/os/exec#Cmd) was located but the extracted passage did not verify its output-drain semantics; no specific Go behavior is relied on.

**Disposition by mechanism (contract → applicable boundary; evidence).**
- Atomic assignment → creation-time ownership on Windows where job lists and hierarchy permit it; primary source matched. Verify handle lifetime and child membership separately.
- Entire descendant tree → observe containment scope empty, not parent PID gone; proposed adapter test. Not established for process groups, detached subprocesses, shared hosts or providers.
- Asynchronous handoff → originating supervisor owns disposal until recipient acknowledges claim; proposed for cancellable local adapters, not sourced here.
- Terminal response → do not unlock on acknowledgment alone. For shared workers, obtain request-specific proof of no remaining workspace access or isolate/quarantine; proposed, exact Bazel claim unverified.
- Post-exit capture → report incomplete output separately from command exit and containment; applies to pipe-based adapters, Go-specific detail unverified.
- Independent teardown time → bound draining separately and preserve a cleanup interval; proposed, no source-matched time limits.
- Failed producer startup → cancel pending connection back to its creating request; proposed only for an adapter exposing that cancellation.
- Parent-bound timeout → begin deadline before spawning; local supervisor proposal, no verified implementation pointer.
- Canceled before receipt of ID → assign a client-side operation identity before allocating; don't assume remote cancellation or cleanup without a receiver lookup/lease. Unknown outcome stays quarantined, not silently retried.
- Cumulative leaks → repeated success/cancel cycles must leave no unowned processes, handles or workspaces after a defined settling window. Proposed measure; quantitative study unverified.

**Overlap.** [#85/E31](https://github.com/That1Gunner560/BondaiHarness/issues/85) resolves identity/replay of an external effect. [#97/E41](https://github.com/That1Gunner560/BondaiHarness/issues/97) concerns capacity admission. Neither decision supplies a request's workspace-release predicate. Reuse an existing operation identity and capacity telemetry where available.

**Proposed comparator, unrun.** Current adapter as observed during a separately approved trial (do not presume deficient behavior) versus acquisition-at-create plus release gate. In a disposable directory have a benign child start a delayed marker writer that inherits stdout; independently force cancellation before allocation acknowledgment, manager loss during handoff, and normal command exit with output still open. Run with an innocent concurrent request to catch overbroad cancellation. Check independently at claimed release and after a fixed observation window: no late writes, surviving scoped descendants, leaked handles above idle baseline or sibling interruption; record complete versus truncated diagnostics, p95 release time, clean-run overhead and quarantine rate. Predeclare tolerances and observation time before any run. Lack of identity/enumeration or a finite observation window cannot prove future remote quiescence. Local Windows evidence does not establish Linux/macOS/container/hosted API equivalence. No runtime inspection, local comparison, adoption or deployment performed.

researchStatus: experimentRequired
stopReason: Bounded methods scan established a concrete launch-race design distinction; other mechanisms are explicitly hypotheses. Source budget exhausted; local adapter guarantees and tradeoffs cannot be inferred.
budgetUsed: 4,000 estimated-token ceiling, actual usage unknown; four external page requests including one unsuccessful follow-up, across three primary sources. Internal issue/related disposition lookups separate. No trial, spend or extra allocation.
remainingWork: Identify supported adapter capabilities and, if separately authorized, compare against current release behavior.
experimentProposals: Request-scoped ownership and workspace-release fixture above; proposed, not run.
followUpLeads: none.
allocationRequests: none.
