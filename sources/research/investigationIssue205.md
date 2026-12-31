# #205: Retry the right unit, not every failed call
Task261231022010 · normal priority · Moderate potential usefulness: an actionable adapter contract, not a measured performance gain.

**Decision:** Compare a per-operation recovery scope with generic bounded retries. The manager, not the next worker, owns the remaining budget across a call, its enclosing transaction and its verification. Adapters express what can safely be repeated. A generic timeout is not proof that a write failed. Preserve the existing side-effect reconciliation boundary rather than introducing another replay mechanism.

| Scout mechanism | Evidence / Bonsai applicability |
|---|---|
| Typed retry scope | [gRPC status-code specification](https://grpc.io/docs/guides/status-codes/) distinguishes retrying the individual call (UNAVAILABLE), restarting a higher-level sequence (ABORTED), and first correcting state (FAILED_PRECONDITION). Map explicitly at a trusted adapter boundary; never grant new permission to repair a prerequisite. A missing transaction boundary makes automated restart unavailable. |
| Retry and re-verification loops | [Huang et al., primary incident study](https://www.usenix.org/publications/loginonline/metastable-failures-wild) identifies amplification that persists *after* removal of a transient trigger. Proposed transfer: tag attempts/verifications by logical operation and measure excess work after the trigger clears. More retries alone do not diagnose this condition. No Bonsai incidence estimate. |
| Quota latch | Proposed only for authoritative hard exhaustion, released by verified reset or capacity change. gRPC RESOURCE_EXHAUSTED may mean quota **or** storage; it does not establish a reset time. The cited Codex incident was not verified. |
| Indistinguishable histories / construct paired histories | The gRPC deadline contract explicitly permits completed writes despite timeout. Pair two executions with the same timeout observation but different commit outcomes. If the backend offers neither a receipt nor replay protection, park the unknown effect. This concrete example supports the fixture, not the scout's broader theoretical claim or paper. |
| Blinded retry to prevent sunk-cost bias | Unverified transfer; a decider still needs remaining budget, error class and observable progress. Not a launch requirement. |
| Restricted recovery worker + independent stop/correctness checks | Unverified as an improvement over a deterministic manager. No new worker or capabilities proposed. |
| Fresh attempt vs self-repair | Unverified comparative result. If evaluated separately, compare at equal total budget after the same initial failure. |
| Retry economics on unresolved tasks | Unverified external estimate. Stratify local results by failure class/attempt rather than extrapolating first-attempt success to survivors. |

**Unrun comparison (E04 extension):** Replay identical fake-adapter traces against (A) generic bounded retry, (B) same global call/time budget with typed scope and effect reconciliation. Include a transient read, stale-version conflict requiring reread before write, unmet prerequisite, hard quota plus duplicate completion events, transient fault removed while retries remain queued, and lost acknowledgement both before and after commit. Keep the existing side-effect guard active in both arms. Opaque shell, text-only and streaming adapters without trustworthy effect/transaction metadata emit “unknown”; do not guess from prose. Cost: adapter annotations, one operation key per attempt and reconciliation latency; early parking can sacrifice legitimate completions. Require zero duplicate effects and zero unsafe restarts; compare correct completions, needless calls after trigger removal, false parks, p95 latency and calls per correct completion at matched budgets. No absolute effect threshold inferred. This is a scope-selection test, not evidence for spending more retries.

- researchStatus: experimentRequired
- stopReason: Primary specification supports a bounded design comparison; local effect is unknown. Stop rather than treating the rest of the scout pointers as verified.
- budgetUsed: 4 retrievals counting 2 internal issue lookups plus 2 external source opens (including prior search); one source round; token budget estimated 4,000, actual unknown.
- remainingWork: Verify adapter metadata availability and run paired traces only if separately authorized; no implementation, trial, spend or adoption.
- experimentProposals: Extend E04 with typed retry scope and post-trigger amplification fixtures; no new experiment ID.
- followUpLeads: None queued; unverified candidates are not prerequisites.
- allocationRequests: None.
