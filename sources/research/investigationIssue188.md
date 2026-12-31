# Find the first failing stage before rewriting a skill

[High-priority lead #188](https://github.com/That1Gunner560/BondaiHarness/issues/188) · 2026-12-31 · Task261231194316 · Owner scout · Base `42edb41bb54b3b60f26ef313c35b8f56884bf6d5`

**First decision.** Check whether the agent saw an adequate description and selected the right route. Then test whether it opened the intended instructions, performed the required actions and independently checked the outcome. A low task score cannot identify which stage to improve.

The [Agent Skills specification](https://agentskills.io/specification) separates startup metadata, instructions loaded on activation and additional resources loaded as needed. [From Docs to Descriptions](https://arxiv.org/abs/2602.18914) gives related evidence that MCP tool descriptions can affect selection. Neither source proves that a particular skill library favors primitive tools. The supplied [diagnostic](https://arxiv.org/abs/2612.26833) and [listing-asymmetry](https://arxiv.org/abs/2608.20389) pointers could not be read. Treat the following as a proposed diagnostic.

## Matched manifest control · E09

Give each route the same initial fields and comparable space for purpose, trigger, required inputs, prerequisites, effects, limits and verification. Include equally informative non-use cases. A primitive edits one value. A workflow edits, validates and records the result. Each should describe those actual capabilities. Equal presentation must not imply equal authority or hide real differences. Counterbalance order and familiar names. Include cases where either path is valid and cases requiring neither.

| Stage | Evidence and denominator | Intervention if weak |
| --- | --- | --- |
| Availability | Among eligible cases, was the correct version discoverable within the visible catalog? | Fix filtering, permissions or catalog completeness. Never reveal an unauthorized route as a control. |
| Routing | Among exposed cases, which acceptable route was selected? Count misses and unnecessary activations separately. | Compare current listing with information-matched metadata. If selection improves, fix discovery before expanding the body. |
| Activation and invocation | Among selected cases, was the right body loaded and did the expected tool call occur? | Separate missing resources, blocked calls and abandoned selections. A selection log is insufficient evidence of execution. |
| Adherence | Among applicable steps, were required prerequisites, ordering and effects preserved? | Replay from the same state with a known suitable route. Allow equivalent valid procedures. |
| Verification | Of obligations requiring a check, how many have a valid receipt for the right subject? | Inject a no-op success and stale receipt. Require an independent effect check before claiming completion. |
| Final result | Across all assigned tasks, count independently verified success, regressions, timeouts and cost. | Retain earlier failures in the overall score even when later-stage rates look strong. |

Use an isolated comparison with four conditions — natural selection, equal initial descriptions, assigned correct route, and assigned route with an independent verifier. Keep executor, permissions, cases and total allowance fixed. An assigned-route advantage is a diagnostic upper bound, not an available production oracle. If the wrapper hides whether instructions were loaded, record unknown instead of deriving adherence from the final response.

Extend #89, #169 and #170. Start with paired primitive and workflow tasks. Do not add permanent context unless a held-out evaluation shows that the change improves end-to-end success after accounting for catalog tokens and verification time.

## Research handoff

researchStatus: experimentRequired

stopReason: The scoped comparison is specified. Transfer to Bonsai requires local evidence. The external read cap was reached. The follow-up round was used.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual tokens and ceiling status unknown. External reads 4/4 including repeats and failed attempts, follow-up rounds 1/1. Earlier discovery usage recorded separately in the issue.

remainingWork: Verify which stages the host can observe. Label acceptable routes and mandatory effects independently before modifying the skill library.

experimentProposals: [Experiment E09](../../docs/experiments/backlog.md#e09--research-lead-188) — proposed and unrun. A pinned baseline and separate authorization are required.

followUpLeads: None.

allocationRequests: None.
