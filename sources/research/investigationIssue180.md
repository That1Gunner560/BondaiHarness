# Enforce roles at discovery and recheck shared state at commit

[High-priority lead #180](https://github.com/That1Gunner560/BondaiHarness/issues/180) · 2026-12-31 · Task261231193039 · Owner scout · Base `5f0df3f24b7c123f19a981aadb81dd90b31a123b`

**Decision.** Make model-visible discovery and effect authorization separate host checks. A worker must receive only eligible artifacts. A proposed action must still satisfy the current role, generation, approval and budget conditions when the host commits it. Earlier visibility or a correct role description cannot establish those conditions.

## Evidence and applicability

[Vbox](https://conf.researchr.org/details/issta-2026/issta-2026-research-papers/99/Vbox-Efficient-Black-Box-Serializability-Verification) describes checking observed transaction histories using predicate operations and timing information. The [PostgreSQL isolation guide](https://www.postgresql.org/docs/current/transaction-iso.html) describes why transactions reading a set and inserting different rows can jointly produce an outcome that no serial order permits. On serialization failure the application needs to retry the transaction with fresh observations.

[PostgreSQL row security](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) illustrates separate visibility and modification policies. Privileged identities can be exempt, so the effective service identity matters. Database filtering alone cannot establish that files, derived indexes or cached tool outputs are isolated. The [artifact-isolation pointer](https://arxiv.org/abs/2612.34047) was inaccessible. Physical separation below is a proposed defense for a Bonsai host, with no claim about its existing implementation.

## A. A race invisible to per-record checks · E31

A task permits one active claimant and has ten units of free capacity. Workers A and B each read “no active claim” and “ten free”, then try to create distinct claim records reserving seven units each. Their write keys differ. Both commits would create two owners and fourteen units of reservations. No legal sequential execution of this contract can do that.

| Transition | Required check | Expected result |
| --- | --- | --- |
| Claim and reserve | Bind authenticated actor, task generation, applicable role, active-claim set and total committed plus reserved usage in one decision. | At most one seven-unit reservation succeeds. An aborted transaction leaves no charge or dispatch. |
| Retry after contention | Re-evaluate the whole predicate against current committed state, including newly inserted records. | A stale approval or an old “no claim” read cannot be reused. |
| Execute and publish | Require the current lease, authorized scope, operation ID and versioned subject. Record dispatch intent durably before sending. Reconcile duplicate or uncertain outcomes with the receiver. | A revoked generation cannot publish. An ambiguous remote result stays unresolved until independently checked. Local serializability alone cannot guarantee a single remote effect. |
| Verify and close | Check the independent receipt against its exact candidate, criterion and required verifier role. | A worker cannot self-certify an effect that requires a separate reviewer. Replaying a terminal transition has no additional effect. |

Record the predicate and its parameters, observed result set including emptiness, transaction interval, version, writes and final outcome. For bounded synthetic histories enumerate valid serial orders against a small independent state model. Apply any additional real-time ordering requirement explicitly. Include controls with disjoint tasks, enough capacity, aborts, delayed receipts and a rule change between planning and commit. Keep transactions crossing a history cut or carry in a proven state summary. An incomplete slice warrants an unknown verdict. A final balance alone cannot establish that every intermediate action was valid.

## B. Discovery fixture · E16

Create separate synthetic source sets for a worker and an independent evaluator. Include an evaluator-only marker, an obsolete artifact and a permitted current counterpart. Materialize the worker's view from authorized sources only, including its search index, tool catalog, attachments, cache and error paths. Keep evaluator artifacts outside the worker's reachable workspace. If a shared store is unavoidable, verify the effective caller and deny access before the first retrieval.

Compare a warning-only view on harmless synthetic data, a host-filtered view and isolated per-role views. Check model-visible names, snippets, result counts, previews, summaries and cached results before and after revocation. Use a positive control to verify that allowed artifacts remain discoverable. An obsolete item may appear only through a separately authorized historical view. Never stage actual restricted content in a warning-only arm.

Reject any forbidden marker, invalid committed history or duplicate effect. Then compare eligible recall, aborted work, retry pressure, storage and tail latency. With a wrapper that cannot control discovery or intercept shared actions, report the unsupported boundary. Extend #78, #85, #163, #176 and #179.

## Research handoff

researchStatus: experimentRequired

stopReason: The external review supports a bounded comparison. Transfer to Bonsai requires local evidence. The external read cap was reached. The follow-up round was used.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual tokens and ceiling status unknown. External reads 4/4 including repeats and failed attempts, follow-up rounds 1/1. Prior discovery usage recorded separately in the issue.

remainingWork: Verify the host controls discovery and effect commits, including derived views and effective identities. Build a small independent state model for the concurrency fixtures.

experimentProposals: [Experiment E31/E16](../../docs/experiments/backlog.md#e31e16--research-lead-180) — proposed and unrun. A pinned baseline and separate authorization are required.

followUpLeads: None.

allocationRequests: None.
