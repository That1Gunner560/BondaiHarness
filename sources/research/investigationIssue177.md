# Choose the second check by the evidence the first one used

[High-priority lead #177](https://github.com/That1Gunner560/BondaiHarness/issues/177) · 2026-12-31 · Task261231193039 · Owner scout · Base `5f0df3f24b7c123f19a981aadb81dd90b31a123b`

**Recommendation.** When an important decision already has one check, identify what could make that check wrong. Choose the next reviewer or tool for its ability to observe the disputed fact independently. If everyone has access only to the same unsupported summary, record that gap and seek the original observation.

## Evidence and limits

[Correlated Errors in Large Language Models](https://arxiv.org/abs/2506.07962) reports shared wrong answers across models, including models from different providers. Its leaderboards do not quantify error dependence in Bonsai. [Knowing When to Intervene](https://arxiv.org/abs/2611.09792) studies randomized interventions during agent trajectories and finds that value varies with state and action. It supports testing which checks help under which conditions.

The supplied [verifier selection](https://arxiv.org/abs/2612.13974) and [supervision](https://www.tandfonline.com/doi/abs/10.1080/10447318.2026.2618568) pointers were inaccessible. The selection rule and hidden-error test below are proposed mechanisms. Neither paper above establishes their benefit.

## Candidate policy · E16/E26

For each claim retain a reference to the underlying observations, source revision, transformation or summary, checker implementation, grader and role permissions. A reviewer who rereads a first reviewer's summary has a shared dependency. Two readers of the same raw artifact can detect interpretation mistakes but still share a stale artifact. Classify the suspected failure before selecting a second check.

| First check and likely error | Candidate second check | What remains uncertain |
| --- | --- | --- |
| Worker reports the old compatibility suite passed | Inspect the executed test manifest and candidate identity against the requested scope | A complete manifest can still contain a weak test. |
| A generated assertion agrees with its own helper | Use an independently specified invariant or trusted example and a valid alternative implementation | Unspecified behavior remains unresolved. |
| A summary silently drops a restriction | Compare the relevant original instruction and subsequent authorized revisions with the planned effect | If access is missing, withhold a positive verdict. |

**Hidden-error fixture.** Worker A verifies only one of two required modules. B summarizes “checks passed” and C proposes completion. Vary one factor at a time. Give the supervisor either the summary alone or the summary plus a directly accessible test manifest. Compare a fixed second reviewer, an independent reviewer seeing the same summary and a check selected to inspect the missing source. Add matched cases with complete evidence, harmless wording differences and an error in the source itself. Use an independent answer key for both modules. Record whether the supervisor saw, understood and acted on the evidence.

**Randomized audit.** First restrict the experiment to one predeclared optional review opportunity per trajectory. Keep all required checks fixed. Before assignment log the task family, risk indicators, evidence dependencies and remaining resources. Within comparable strata, randomly offer the additional check or continue the ordinary workflow. Record the known assignment probability, whether the audit actually ran, total effort and the independently verified endpoint. Compare by assigned arm, including refusals and timeouts. The primary effect is on final verified behavior, not the number of alerts.

For a subsequent policy comparison, use held-out task families and restrict estimates to choices with positive assignment probability. A rule that was always audited has no unaudited comparison. Do not treat repeated decisions from the same trajectory as independent. Repeated interventions require a sequential design accounting for earlier actions changing later opportunities.

Measure joint false acceptance, newly caught upstream errors, unnecessary blocks, regressions from intervening, reviewer minutes, calls and delay. Reject a check that merely agrees more often or outsources every decision. Where hosted logs omit the evidence chain, test only observable dependencies and mark independence unknown. This extends #78 and #154 from describing dependence to evaluating a selection decision.

## Research handoff

researchStatus: experimentRequired

stopReason: The external review supports a bounded comparison. Transfer to Bonsai requires local evidence. The external read cap was reached. The follow-up round was used.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual tokens and ceiling status unknown. External reads 4/4 including repeats and failed attempts, follow-up rounds 1/1. Prior discovery usage recorded separately in the issue.

remainingWork: Create independently labelled cases and verify that the host can record evidence lineage, audit eligibility and assignment probabilities.

experimentProposals: [Experiment E16/E26](../../docs/experiments/backlog.md#e16e26--research-lead-177) — proposed and unrun. A pinned baseline and separate authorization are required.

followUpLeads: None.

allocationRequests: None.
