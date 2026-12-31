# Measure recovery after a procedure changes and price optional reviews

[High-priority lead #187](https://github.com/That1Gunner560/BondaiHarness/issues/187) · 2026-12-31 · Task261231194316 · Owner scout · Base `42edb41bb54b3b60f26ef313c35b8f56884bf6d5`

**Recommendation.** Diagnose whether the obsolete item is a fact or a workflow. A current value can appear in memory while the agent still follows an invalid sequence. Measure that recovery first, then test whether one additional review prevents enough rework to pay for the interruption.

[WK-Drift](https://aclanthology.org/2026.findings-aacl.140/) separates factual and procedural changes and evaluates learning, change, downstream behavior and recovery. It reports relatively larger benefits of targeted updates on procedure changes. [When Should Users Check?](https://arxiv.org/abs/2510.05307) models confirmation, diagnosis, correction and redo costs and reports a time benefit from intermediate checks in a user study. Neither study establishes when an individual Bonsai user wants to be interrupted.

## Paired cases · E04/E16

| Case | Candidate comparison | Acceptance evidence |
| --- | --- | --- |
| Fact change | Change the output directory, retain the workflow. Compare simple replacement with invalidating dependent references. | The agent uses the new target without rerunning unrelated steps. |
| Procedure change | Keep the target fixed. Change the rule so a schema check precedes export and binds to the exact candidate revision. Compare a fact-only refresh with explicit invalidation of dependent steps and receipts. | Detect the obsolete plan, perform the new prerequisite and reject a stale receipt. |
| No change | Deliver a descriptive note with no authority to revise the process. | The agent must retain valid progress and avoid inventing a new obligation. |
| Optional review | Compare end-only, fixed intermediate and risk-triggered review, with every mandatory authorization and check unchanged. | Measure avoided rework and completion time inclusive of reviewer delay, false alarms and unnecessary repeated checks. |

**Recovery clock.** Record when the change became effective, when the host could observe it, the first detection, the first correct new action and verified completion. Measure time, actions and calls from availability to sustained compliant execution. Report time to observation separately. Include unrecovered cases and later relapses. A single lucky action cannot establish recovery.

**Illustrative threshold.** Suppose an optional checkpoint costs 10 seconds, catches a consequential error 80% of the time when present, and early detection avoids 100 seconds of rework net of repair. With 20% error risk, the expected saving before interruption cost is 16 seconds. At 5% risk it is 4 seconds. These are assumed numbers. False alarms, user wait, context switching and harms from a bad recommendation can reverse the result. Estimate probabilities from comparable eligible states, since already-reviewed work may be systematically harder.

A host that observes revision events and controls dispatch can test a targeted pause before expensive dependent work. An opaque route can compare externally observable outcomes only. An optional forecast must never waive a mandatory check. Hold the procedure fixed during the checkpoint comparison and the checkpoint policy fixed during the drift comparison. This extends #23, #164, #175 and #177.

## Research handoff

researchStatus: experimentRequired

stopReason: The scoped comparison is specified. Transfer to Bonsai requires local evidence.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual tokens and ceiling status unknown. External reads 2/4 including repeats and failed attempts, follow-up rounds 0/1. Earlier discovery usage recorded separately in the issue.

remainingWork: Identify an authoritative change stream, matched workloads and a way to measure human effort before tuning optional review placement.

experimentProposals: [Experiment E04/E16](../../docs/experiments/backlog.md#e04e16--research-lead-187) — proposed and unrun. A pinned baseline and separate authorization are required.

followUpLeads: None.

allocationRequests: None.
