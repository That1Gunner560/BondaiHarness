# Keep project facts traceable across late corrections and source withdrawal

[High-priority lead #476](https://github.com/That1Gunner560/BondaiHarness/issues/476) · 2026-12-31 · Task261231194316 · Owner scout · Base `42edb41bb54b3b60f26ef313c35b8f56884bf6d5`

## Finding

Borrow the distinction between when a fact applied and when the system learned it. Keep explicit decisions and source revisions authoritative. Use an incremental graph as a rebuildable search view only if it can reproduce a deterministic history, limit access and handle withdrawals. A late description of an old decision must not replace a newer approved one.

## What the sources support

The [Zep paper, §2](https://arxiv.org/pdf/2501.13956) describes episodes linked to extracted entities and reverse links between facts and their sources. Entity resolution uses vector and text candidates with model adjudication. Fact deduplication searches within a pair of entities. An overlapping contradiction detected by a model can end an older fact at the incoming fact's start time, favoring newer ingestion. This can be wrong for delayed evidence, independent scopes or a proposal resembling a decision. The paper does not directly test the source backlinks.

The [Graphiti edge model](https://github.com/getzep/graphiti/blob/main/graphiti_core/edges.py) identifies an edge by UUID, stores group and endpoint IDs, and includes relation, fact text and an episode ID list on entity edges. Creation and expiration describe system time. Validity and invalidity describe effective time. Several timestamps may be absent. A generated edge ID alone cannot make a retry idempotent.

The [repository](https://github.com/getzep/graphiti) describes incremental indexing, combined text, vector and traversal search, and serial ingestion per group by default. Optional concurrent analysis commits in call order and rechecks collisions. The default coordination store is process-local. Call order can differ from effective time. These are documented mechanisms and a schema inspection. The [episode removal implementation](https://github.com/getzep/graphiti/blob/main/graphiti_core/graphiti.py) was inaccessible in this review. Cascades, historical query completeness, crash recovery and consistency across writers remain unverified. No running service or pinned release was tested.

## Proposed update contract

1. Identify a source event by project, source ID, revision and exact span. Retried delivery reuses that key. Track stable, scoped entity IDs independently of display names. Key an assertion by subject, predicate, value and scope, with a version and a support set. Never coalesce entities from a name match alone. Model extraction may nominate candidates. Only eligible source events can change authority.
2. Serialize publication against a checked ledger version. Recompute the affected timeline on late arrival, preserving previous recorded versions. End a prior value only for an explicit, applicable replacement of a single-valued predicate. Keep compatible facts. Flag unresolved ties and unknown dates. Withhold disputed assertions from automatic action. Retry stale writes against current state.
3. For effective instant E and knowledge cutoff K, select the version recorded at K and valid at E, using inclusive starts and exclusive ends. Distinguish an explicitly open end from missing evidence. Recheck current permission and support before ranking. Return both intervals, exact citation and graph revision. Fall back to the ledger on lag.
4. On withdrawal revoke access immediately, remove that support, rederive from independently allowed sources and invalidate dependent summaries, vectors, caches and indexes. Block unsupported results even for historical reads. Retain only permitted audit metadata. Do not revive a superseded decision by deleting its successor's evidence.

## Replay before adoption

Let A apply from day 1. B replaces it effective day 5 but arrives day 8. A day-6 query as known on day 7 returns A. As known on day 9 it returns B. Day 4 still returns A. Preserve an independent fact C. Replay duplicates, reversed arrival, two simultaneous incompatible approvals and deletion of one then all supports. Compare a version table, deterministic event replay and an incremental projection. Require the same authorized answers, conflict flags and citations with zero withdrawn content. Count model calls, reconciliation delay, write amplification, storage and rebuild time. Defer the graph if it adds no measured retrieval benefit over the simpler table. This extends #164 and #179 with a concrete update comparison.

## Research handoff

researchStatus: experimentRequired

stopReason: The scoped comparison is specified. Transfer to Bonsai requires local evidence. The external read cap was reached. The follow-up round was used.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual tokens and ceiling status unknown. External reads 4/4 including repeats and failed attempts, follow-up rounds 1/1. Earlier discovery usage recorded separately in the issue.

remainingWork: Verify a pinned implementation's deletion, timestamp and multi-writer behavior. Establish a deterministic replay oracle before testing a graph.

experimentProposals: [Experiment E19/E28](../../docs/experiments/backlog.md#e19e28--research-lead-476) — proposed and unrun. A pinned baseline and separate authorization are required.

followUpLeads: None.

allocationRequests: None.
