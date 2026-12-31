# Filter memory by access, scope and time before ranking relevance

[High-priority lead #179](https://github.com/That1Gunner560/BondaiHarness/issues/179) · 2026-12-31 · Task261231193039 · Owner scout · Base `5f0df3f24b7c123f19a981aadb81dd90b31a123b`

**Recommendation for the context graph.** Give each evolving fact a stable address and each revision its own identity. Resolve which revisions the caller may see and which apply to the question before spending a limited retrieval budget. An old decision can be the right answer to a historical question while having no authority over today's action.

## What is supported

| Mechanism | Evidence | Boundary |
| --- | --- | --- |
| Separate validity and visibility | [MemFSM](https://aclanthology.org/2026.emnlp-main.260/) models supersession and expiry separately and distinguishes current and historical intent. | A historical query still requires current permission. Intent cannot grant access. |
| Retire individual obligations | [Capture Is Easy, Forgetting Is Hard](https://aclanthology.org/2026.realm-1.43/) reports cases where rewriting an entire list removed unrelated pins. Explicitly naming removals avoided that failure in the reported comparison. | The evaluation uses a mobility assistant. An authorized source for one item cannot retire another source's unrelated rule. |
| Scope before routing | [ShardMemo](https://aclanthology.org/2026.findings-emnlp.1806/) applies metadata predicates before routing to a bounded set of eligible shards. | Search quality depends on the correctness and freshness of metadata. Required evidence cannot be left solely to a relevance score. |
| Unequal costs of filter errors | [When Should LLM Agents Forget?](https://aclanthology.org/2026.realm-1.16/) reports that dropping critical evidence hurt more than keeping some stale evidence in controlled tests. | The study is synthetic. This supports local calibration for authorized optional evidence only. No learned score can override a permission boundary. |

The stable-address design below is a proposal. The symbolic-address pointer in the issue was not independently verified.

## Proposed lookup and update contract

1. Use a project-scoped address such as `release/api/compatibility` plus a stable internal fact ID. Attach a revision ID, source, effective interval, recorded time, authorized scope and predecessor. Reusing a display name for a different concept must not redirect prior receipts.
2. Check caller, purpose and scope before candidate selection. A revoked or unauthorized record must not appear in model-visible titles, snippets, counts or caches. Separate current instructions from authorized historical evidence. Conflicting current decisions with unresolved authority require an explicit gap.
3. Resolve required obligations and their evidence first. Rank optional items within the remaining authorized set. If mandatory material cannot fit, expose the shortfall to the controller and split or defer the affected decision. Never silently drop a protected requirement to meet a token target.
4. Retire one revision with a scoped operation naming its authorized issuer, target and expected revision. Reject a delayed removal against a newer revision. Retain history subject to the applicable retention rules. Revalidate a cached selection after permission, authority or revision changes.
5. Bind each consequential action to the exact revision it used. The stable address can locate the latest eligible content, while an earlier audit must resolve the original revision. An unavailable historical revision remains unavailable.

## Failure fixture · E19/E28

Create two independent pins, one project compatibility rule and one temporary workspace restriction. Revise the compatibility rule from A to B. Deliver a late retirement for A, then end the workspace restriction through its own issuer. Current lookup must return B. An authorized as-of query before B must recover A without reactivating it. A caller without project access must see neither. Reverse the order of the two retirement events and repeat with a stale catalog.

For a two-slot retrieval, put two highly similar but superseded records ahead of two current required ones. On an offline synthetic panel compare global top-two then filtering, eligibility first, and eligibility plus mandatory evidence reservation. Keep model, final evidence allowance and query set fixed. Test a mistaken stale label on a required record and an ambiguous historical query separately.

Measure required-evidence recall, stale facts used for current decisions, unrelated pins lost, unauthorized exposure, omitted obligations, expansion requests, latency and token cost. Require zero unauthorized exposure and zero unintended retirements in the fixtures. Estimate the relative cost of optional false drops and false keeps on labelled development data, then validate on held-out project histories. If the host cannot enforce source separation or verify freshness, disable that retrieval path for protected decisions. This extends #54, #66, #164 and #173.

## Research handoff

researchStatus: experimentRequired

stopReason: The external review supports a bounded comparison. Transfer to Bonsai requires local evidence. The external read cap was reached.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual tokens and ceiling status unknown. External reads 4/4 including repeats and failed attempts, follow-up rounds 0/1. Prior discovery usage recorded separately in the issue.

remainingWork: Verify source authority and revision tracking. Test stale metadata, missing required evidence and unintended retirements before tuning relevance.

experimentProposals: [Experiment E19/E28](../../docs/experiments/backlog.md#e19e28--research-lead-179) — proposed and unrun. A pinned baseline and separate authorization are required.

followUpLeads: None.

allocationRequests: None.
