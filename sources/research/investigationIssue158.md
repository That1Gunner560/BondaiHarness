# Prewarm a known request while the last tool finishes

[High-priority lead #158](https://github.com/That1Gunner560/BondaiHarness/issues/158) · 2026-12-31 · Task261231042602 · Owner scout recovery

Original base `80892d4d5fef73e49ae9b3b7a815e8ecc41218d6` · Reconciled against `6e6b22dbb1c9fa8bbb1ea7afdcabc80e56fa651b`. Independent review after the interruption. No prior private draft was available for verification.

**Decision.** Keep request warmup as an optional provider capability. Its best candidate is a slow tool call during which the next turn's permitted, stable inputs are already known. Start by measuring the effect of reusing a connection. Test preparation of request state as a separate step.

## What the provider establishes

The [OpenAI WebSocket guide](https://developers.openai.com/api/docs/guides/websocket-mode) describes sending a Responses `response.create` event with `generate: false`. The service prepares request state without returning model output and supplies an ID for the next request. Chain with `previous_response_id` and send new input items once. This is a provider operation that can transmit data. No guarantee of free quota, zero provider work or a cache hit follows from the absence of output.

| Route | Eligible action | Boundary |
| --- | --- | --- |
| Direct Responses WebSocket with confirmed support | Reuse an authorized connection and optionally prepare the fixed portion of a valid next request. | Retain the returned reference with the exact connection, lane and pending task. The guide describes an in-memory fast path for the most recent state in a lane. |
| HTTP or a wrapper exposing only ordinary generation | Reuse a connection if the client supports it. | No evidence here that the WebSocket event works on that interface. A small generation changes the transcript and cost. Exclude it from this treatment. |
| Subscription-authorized or native Codex route | Leave request warmup off until the actual adapter exposes the operation, continuation ID and usage evidence. | API documentation alone cannot establish availability on this route. A separate reference lookup did not resolve per-request instruction inheritance. Supply required instructions and tools according to the verified adapter contract. |

## Host procedure and failure fixture

1. Bind a warmup to the task generation, provider account, lane, model configuration, approved instruction and tool revisions, input prefix and storage settings. Require ordinary dispatch checks before transmitting anything. Do not speculate about tool output or send a partial tool exchange the endpoint cannot accept.
2. On readiness, compare the current request against that binding. If a user update revoked a tool, a different task acquired the lane or the warmup missed the deadline, discard the prepared reference. Dispatch a normal request with the current approved context. Do not wait for a speculative optimization on the critical path.
3. Simulate a disconnected socket under `store=false`. The [recovery guidance](https://developers.openai.com/api/docs/guides/websocket-mode#reconnect-and-recover) says an unavailable previous response can require a new chain with the full input. Reconstruct from the authorized ledger, including existing tool results exactly once. Never rerun a tool solely to restore the context. If a real generation may already have started, reconcile its status before retrying.

## Proposed comparison · E06

Extend #100 and #165 with three arms on a capable adapter. Compare a fresh connection, an already open connection and an open connection plus acknowledged warmup. Keep task order balanced, prime cache state consistently, and hold model, tools, prefix and final input constant. Include a slow-tool case, a short-tool case and a changed-instruction case. Count abandoned warmups and reconnects.

Measure time from tool readiness to first useful response event, whole-task p50 and p95, verified completions, duplicate effects, provider usage and unobserved charges. Compare the third arm with the second to isolate request preparation. If preparation takes W milliseconds and useful overlap is D, at most min(W,D) of that same work can be hidden before overhead. This is a scheduling bound, not a measured API speedup. Reject reuse on any stale input or duplicate effect. Defer adoption if the benefit disappears against connection reuse, tails worsen, or incremental cost remains unknown.

## Research handoff

researchStatus: experimentRequired

stopReason: The external evidence supports the scoped comparison. Applicability and effect size require local verification. The single follow-up round was used.

budgetUsed: Owner scout recovery pass, 4,000 estimated research tokens allowed. Actual usage and token ceiling status unknown. External reads 3/4 including repeats and failed access, follow-up rounds 1/1. Earlier interrupted usage and all-session totals unknown.

remainingWork: Verify the target adapter, instruction and tool semantics, and accounting before comparing the three arms.

experimentProposals: [Experiment E06](../../docs/experiments/backlog.md#e06--research-lead-158) — proposed and unrun. Requires a pinned baseline and separate authorization.

followUpLeads: None.

allocationRequests: None.
