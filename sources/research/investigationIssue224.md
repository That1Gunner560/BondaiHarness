# #224 · Partition by synchronization cost, not file ownership
Task261231023250 · normal priority · usefulness: 6/10 (a distinct, directly testable orchestration choice, no demonstrated Bonsai gain).

**Decision:** Before assigning independent workers, distinguish a shared *changing* contract from a merely well-connected file. Test giving one worker the changing contract and its tightly coupled consumers; keep ordinary file partitioning as the default until a comparison warrants otherwise. This is a scheduling/hand-off decision, not #17's architectural boundary measure, #93's structural drift monitoring, or #214's subsequent fresh-maintainer cost. G0 can annotate proposed work and review its trace; active partitioning requires an orchestrator.

| Candidate | What is supported; cost, invariant or deferral |
|---|---|
| Rework-loop gain | [Smith & Eppinger, pp. 5–6, 12](https://stuff.mit.edu/people/eppinger/pdf/Smith_MS_Mar1997.pdf#page=5) model the work regenerated between dependent engineering tasks with estimated weights and fixed transformation parameters. Primary-paper search excerpts, not full-text review. Record which hand-off forced a prior accepted edit to be redone; do not substitute import counts for rework weights or compute a quantitative trigger from one run. Agent tasks and contracts change during execution. |
| Intermediate migration integrity | [Barnes, thesis abstract](https://acme.able.cs.cmu.edu/pubs/uploads/pdf/CMU-ISR-13-118.pdf) models transitional architectural states and constraints on the path. On a rollout meant to support old consumers, test old-client compatibility at every deployable stage, not every draft edit. Endpoint-only evaluation can overlook a broken middle; an unconditional backwards-compatibility rule can falsely prohibit intentional atomic migrations. |
| Disjoint-file synchronization | A producer and consumer can update different files and still disagree about a version or unit. This is a constructed fixture, **not** verified evidence of a general detector. Retain ordinary tests; a conflict-free merge proves nothing about contract compatibility. Include a disjoint, independent change as negative control. |
| Isolate highly connected files | [Yang et al., primary abstract](https://arxiv.org/abs/2606.00953) compare a bundled graph-based partitioner/scheduler to file-based parallel and sequential approaches on 28 repository tasks. Their results do not isolate hub handling. Stable widely imported files need not serialize changes; a single hub worker can become the critical path. Compare the assignment rule in isolation. |
| Retain refactoring pre/postconditions | Unverified within cap. A stored predicate may go stale. Require a named option, its validity condition and a counterexample edit before considering enforcement; never treat a recorded predicate alone as proof. |
| Symbolic configuration preconditions | Unverified within cap. Depends on a faithful feature/constraints model; do not claim coverage over all configurations. An omitted valid feature combination is an explicit rejection case. Defer general proof machinery. |

**Smallest proposed, unrun comparator:** pair a producer/consumer compatibility migration with an equally sized independent two-file change. For each, compare file ownership to a contract-aware partition with the same model, worker ceiling, budget, start state and existing checks. Independently score whether every deployable checkpoint supports the required client; count forced redo rounds, hand-off tokens, total tokens including failures, and critical-path time. Only take the rule to a larger trial if it avoids a real incompatibility or lowers rework at equal correctness and does not serialize the independent control. A single pair is a falsification screen, not an effect estimate. No local trial, implementation or adoption.

researchStatus: experimentRequired
stopReason: The partition decision has primary support for a comparative trial, not unconditional rollout; deferred methods are not prerequisites.
budgetUsed: 4 external requests of 4, including 1 failed direct open and 1 follow-up search of the same paper; 3 distinct primary works inspected. One follow-up round of 1. 4,000 estimated-token allocation; actual use unmetered.
remainingWork: Local matched comparator only if separately authorized; disjoint-change detector and both refactoring methods not externally validated here.
experimentProposals: E06/E07 proposed paired contract-sensitive/independent partition screen; unrun.
followUpLeads: None opened.
allocationRequests: None.
