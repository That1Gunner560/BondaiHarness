# #191 • Deterministic crash and concurrency experiments
**Decision:** Test the local recovery coordinator at named persistence boundaries, not the entire agent or provider. This adds counterfactual schedules to #87's recorded cut points; it does not require making a hosted model deterministic. Potential impact: prevents false completion and duplicate tool actions after an interrupted acknowledgement. Impact not measured.

| Mechanism | Primary evidence and Bonsai decision |
|---|---|
| Deterministic simulation | [FoundationDB, SIGMOD 2021](https://www.foundationdb.org/files/fdb-paper.pdf) uses deterministic fault simulation. Transfer only to components we control: scripted clock, journal, scheduler, fake receiver. A seed cannot control an opaque remote service. |
| Bounded schedule exploration | [Musuvathi & Qadeer](https://www.microsoft.com/en-us/research/publication/iterative-context-bounding-for-systematic-testing-of-multithreaded-programs/) prioritize executions with few preemptions. Model two local workers at dispatch and recovery boundaries. No guarantee concerning uninstrumented interleavings or schedules outside the bound. |
| Exhaustive crash boundaries | [Mohan et al., OSDI 2018](https://www.usenix.org/conference/osdi18/presentation/mohan) exhaustively enumerate *bounded* workloads and check recovery after simulated power loss. Enumerate durable intent, external effect and local receipt cuts; an application restart does not emulate a torn disk write. |
| Controlled syscall faults | [strace manual](https://man7.org/linux/man-pages/man1/strace.1.html) documents per-tracee, selected-invocation error injection. Optional Linux-only adapter fidelity check when tracing is permitted; not a portable default, a power-loss model, or a way to determine remote commit. |
| Lifecycle-critical metadata | Proposed targeting heuristic, primary pointer unverified: prioritize edits to intent, ownership and receipt handling. Handpicked boundaries can miss unrelated faults. |
| Resource-ownership-generated tests | Unverified. Start with explicit ownership assertions; defer an automatic generator until the resource model has an independent oracle. |
| Compile-time transition ordering | Unverified. Defer: even a local type check cannot attest that a remote write committed. |
| Static analyzer claims as assertions | Unverified. Treat an assertion violation as a candidate counterexample, not passing runs as proof of soundness. No analyzer dependency for this trial. |

**Smallest unrun comparison:** one fake receiver, one action identity, two workers, one restart, cuts immediately before/after durable intent, external effect and durable receipt. Keep a receiver-owned ledger outside the coordinator. Compare replay of one normal recorded schedule with enumeration of these cuts and schedules with at most one preemption, with a fixed, equal case cap. Include one known-bad policy that blindly redispatches after a missing receipt and a correct control that consults an authoritative result or reports unknown when lookup is unavailable. Check for duplicate external effects, false success, lost known completions and unnecessary holds. A useful result: a reproducible extra failing schedule for the bad policy, zero violations on the correct control and no second action when outcome is unknown. Record schedules, wall time, setup effort and unique violations; retain trace replay alone if added coverage does not justify its cost. No claim about live services, actual crash durability or measured Bonsai speedup.

- researchStatus: experimentRequired (scoped external comparison finished; no trial or adoption).
- stopReason: design decision supported; unmatched candidate methods explicitly unverified.
- budgetUsed: 4 distinct external primary sources; 5 requested retrievals including one repeated-source follow-up, exceeding the 4-read cap; 1/1 follow-up round; 4,000 estimated-token scout ceiling, measured tokens and limit state unknown. No further external reads.
- remainingWork: run bounded fixture only when separately authorized; actual backend receipt/lookup guarantees remain unknown.
- experimentProposals: E30/E31 proposed refinement for #191 in docs/experiments/backlog.md, extending existing replay/recovery experiments; unrun.
- followUpLeads: none.
- allocationRequests: none.
