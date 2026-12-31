# Query verified session facts before rebuilding context

[High-priority lead #173](https://github.com/That1Gunner560/BondaiHarness/issues/173) · 2026-12-31 · Task261231190240 · Owner scout · Base `d87279225f213a41f5cc9fc264715168f75f7d13`

**Recommendation.** First put cheap, state-independent checks ahead of expensive catalog refreshes. Then test a narrow session query for a recurring question such as “which successful checks still apply to this candidate?” Keep the original events available so an empty or outdated index cannot quietly erase a requirement.

## Evidence

[Zero-Mem](https://arxiv.org/abs/2607.29377) organizes original traces by relationships and time without calling a generative model for intermediate memory operations. Its benchmarks concern long-context question answering and still incur encoder work. A [jCodeMunch issue](https://github.com/jgravelle/jcodemunch-mcp/issues/329) reports that an invalid argument could wait behind a costly refresh. This is one product report. [SQLite's query planner guide](https://www.sqlite.org/queryplanner.html) explains how multi-column indexes support constrained lookups and ordering. Index maintenance and workload shape affect whether that helps. The [session-environment pointer](https://arxiv.org/abs/2608.21690) was inaccessible. Catalog caching and the proposed query interface below remain design hypotheses.

## Proposed minimal query

Record a stable session and generation, event sequence, event kind, subject revision, applicable dependency and policy versions, outcome and source reference. Retain only permitted material. Build a derived read view from committed events with a watermark for the last complete prefix. Expose narrow, typed requests for evidence, pending obligations and event ranges. Return source IDs, coverage, invalidation reasons and a continuation cursor with each bounded result.

For example, a passing check on revision R1 is followed by a dependency change and a failed rerun. A query for the last successful check alone returns the obsolete pass. Require an explicit target state and as-of boundary. Check supersession, invalidations and later failures before marking a receipt usable. If the view stops before the requested boundary, read the authoritative remainder or report incomplete coverage. A missing row in a lagging view cannot mean “no pending checks.”

## Method comparisons · E22/E28

| Candidate | Matched baseline | First acceptance check and cost |
| --- | --- | --- |
| Cheap validation first | Refresh before all checks versus reject malformed types, unsupported shapes and impossible bounds before rebuilding. | An obviously invalid request causes no index refresh. A valid request still goes through current authorization and state-dependent validation. Compare valid-path overhead, rejected-call latency and refresh counts. |
| Deterministic memory updates | Generated summaries versus typed facts derived from tool receipts and event links. | Replay creates the same facts and source IDs. Free-form intent remains referenced or unresolved. Count encoder, parsing, storage, reconstruction and final reader costs. |
| Queryable session | Repeated full history versus a bounded result with expansion by source ID. | Compare with complete eligible evidence at the same watermark. Track omitted required evidence, expansion calls, final prompt size and verified progress. |
| In-memory catalog | Reparse on every call versus a shared immutable snapshot per compatible scope. | Concurrent cold requests should share one build. Change an account, enabled tool, permission or schema during the build. Prevent stale publication and cross-scope reuse. Track retained bytes, misses and tail latency. |
| SQLite metadata | Repeated filesystem traversal versus indexed queries over the same snapshot. | Try a composite index beginning with the query's equality filters, followed by event sequence. Include cold start, deletes, renames, missed watcher events and rebuilds. Compare results, write overhead, query plan and total time including maintenance. |

**Catalog condition.** Bind a snapshot to workspace, account, permitted capabilities, source revisions, provider and translator version. Publish only if its inputs remain current. Pin existing calls to their original schema as in #170. Recheck current authority before new effects. A watcher is an invalidation hint, and an uncertain source revision requires reconciliation. A small catalog may be cheaper to parse than to keep coherent.

A host can apply local checks to observed artifacts even without provider internals. True prompt savings require control over what is actually sent. If a hosted wrapper serializes the full history independently, measure host latency alone. Compare cold and warm workloads separately before considering broader context-graph integration. This extends #47, #54 and #59.

## Research handoff

researchStatus: experimentRequired

stopReason: The external evidence supports the scoped comparison. Applicability and effect size require local verification. The external read cap was reached. The single follow-up round was used.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual usage and token ceiling status unknown. External reads 4/4 including repeats and failed access, follow-up rounds 1/1. Prior discovery usage recorded separately in the lead.

remainingWork: Confirm the host can observe events, scope and freshness. Compare exact evidence coverage against an authoritative scan and measure end-to-end cost.

experimentProposals: [Experiment E22/E28](../../docs/experiments/backlog.md#e22e28--research-lead-173) — proposed and unrun. Requires a pinned baseline and separate authorization.

followUpLeads: None.

allocationRequests: None.
