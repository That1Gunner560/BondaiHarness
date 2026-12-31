# Isolate requirement changes from ordinary feature growth

[High-priority lead #166](https://github.com/That1Gunner560/BondaiHarness/issues/166) · 2026-12-31 · Task261231181445 · Owner scout · Base `484da21e8aeda5a160b7c043b62779e462e13223`

**Recommendation.** Use the same final contract in every primary comparison. Independently vary when a requirement arrives, whether it invalidates earlier work and whether someone changes the workspace. Score each release against what the agent could have known at that point.

[SWE-Touch](https://arxiv.org/abs/2608.02499) injects edits to task-relevant code with accompanying messages and reports difficulties with detecting and reconciling edits. Its trigger depends on reaching relevant code, so conditioning only on observed injections can select different runs. [CompactionBench](https://www.microsoft.com/en-us/research/wp-content/uploads/2026/10/CompactionBench_preprint.pdf) uses dependent requests in a persistent repository with executable checks. This supports repeated changes with natural growth. Neither source establishes the size of a Bonsai timing effect. The [revision sequence](https://arxiv.org/abs/2608.09799) and [late disclosure](https://arxiv.org/abs/2609.03028) pointers could not be read.

## Proposed fixture · E19/E28

Use an export feature. The final contract requires JSON by default, an explicit CSV option and preserved user-defined field names. Keep the repository, final acceptance suite, budget and user authority fixed. At each milestone use the agent's own preceding code and test inherited obligations that still apply. Retire only a requirement that was actually superseded.

| History | First message | Later event | Contrast |
| --- | --- | --- | --- |
| Early | State the entire contract | Neutral checkpoint | Cost with advance notice |
| Additive | Require CSV as an option, leave default open | Specify JSON default | Cost of revealing a new constraint |
| Revision | Require CSV as the default and as an option | Explicitly replace only the default with JSON | Extra cost of invalidated work |
| Interference control | Same as additive | Same late requirement plus a clearly archived CSV-default example | Does irrelevant prior evidence displace the active rule? |

State field preservation at the start of all histories. Match disclosure opportunities, prompt lengths where feasible and compaction points. Vary milestone and history separately. Log missed triggers and unsuccessful runs. Compare revision minus additive at a fixed milestone, then compare that gap at early and late milestones. The contrast includes differences in prior commitments. It cannot by itself measure avoidable waste.

**Second pass if authorized.** Fork one pre-change workspace into message only, compatible user edit, and conflicting edit with a narrow resolution instruction. Require the compatible edit to survive. For a conflict, distinguish deliberate reconciliation with tests from silent overwrite or blind preservation. Repeat with an illustrative preference and an explicit authorized update to catch both false and missed supersession. Do not treat a hint as permission.

For evidence-only tasks, reveal the need for supporting provenance after compaction and score retrieval of the original evidence. Keep real-session replays separate from controlled fixtures, preserve original event turns, and counterbalance easy-first versus hard-first order. These are optional controls with no established benefit.

**Decision.** Record stage and final pass rates, regressions in unchanged behavior, discarded effort before disclosure, unnecessary repeats after disclosure, lost user edits, blocked conflicts, time and total attempts. Report unavoidable rework separately from failure to respond once told. Reject a faster policy that silently loses a user change or retains obsolete behavior. A shared final score can conceal both failures.

## Research handoff

researchStatus: experimentRequired

stopReason: The scoped comparison is specified. Its value and failure rate require local evidence. The external read cap was reached.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed for this investigation. Actual tokens and ceiling status unknown. External reads 4/4 including unsuccessful attempts, follow-up rounds 0/1. Prior discovery usage separately recorded in the issue.

remainingWork: Build matched histories with independently checked release oracles and verify the edit and timing controls before estimating effects.

experimentProposals: [Experiment E19/E28](../../docs/experiments/backlog.md#e19e28--research-lead-166) — proposed and unrun. Local execution requires separate authorization and a pinned baseline.

followUpLeads: None.

allocationRequests: None.
