# Measure whether delegation improves the answer from the current state

[High-priority lead #178](https://github.com/That1Gunner560/BondaiHarness/issues/178) · 2026-12-31 · Task261231193039 · Owner scout · Base `5f0df3f24b7c123f19a981aadb81dd90b31a123b`

**First decision.** At a point where the manager could proceed alone, compare delegation with spending the same remaining budget on the strongest permitted solo approach. Start with a read-only repository search. The key observation is whether the downstream solver receives and uses a necessary fact it would otherwise have missed.

## Evidence and scope

[Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296) reports that coordination outcomes vary sharply across tasks, with gains in a decomposable task and losses in sequential planning. The study compares architectures under matched resources. It does not identify a worker limit for Bonsai. A [human–AI field study](https://arxiv.org/abs/2604.08678) found that imposing a structured collaboration protocol could hurt production and discussed order and grading confounds. Its human setting motivates an unstructured control only.

The [marginal delegation](https://arxiv.org/abs/2612.33775) and [delegated search](https://arxiv.org/abs/2608.01507) pointers were inaccessible. The controls below are proposals. No fixed delegation threshold, universal topology or preferred team size follows from this review.

## Smallest discriminating comparison · E06/E21

Freeze the manager's current answer, workspace, source versions, permissions and remaining budget. Save its proposed next action before branching. Compare the current answer as a reference, one uninterrupted solo continuation, repeated solo attempts with a selection step, and one delegated search followed by the same manager. Include a minimal single-session arm with the same capable model. Every arm uses the same allowed source universe and final evaluator. Charge the coordinator, selection, evidence transfer, repeated reads, failed calls and verification. Match total resource caps and report elapsed time separately so concurrency cannot masquerade as less work.

Place a relevant compatibility exception in a second file. Have an independent reviewer annotate where it was available. Score these transitions separately — accessible, opened, understood, reported, received, applied and verified. Include a task where no exception exists. A specialist who found the exception but omitted it from the handoff has a different failure from a searcher who never had access.

| Question | Matched intervention | Decision signal |
| --- | --- | --- |
| Did communication help? | At the receiving decision, fork and mask only the peer message. Keep the earlier history and sender work fixed. Add a matched random deletion and an equivalent-facts control. Recompute the downstream continuation in each arm. | Compare fact transfer with improved inference when both arms already possess the facts. A missing message changes future context, so an old trajectory suffix cannot serve as the new outcome. |
| Did structure help? | Compare the proposed protocol with genuinely free coordination under identical mandatory rules. Randomize order across equivalent task families and isolate memory between arms. | Count verified work, communication effort and required user corrections. Protocol cost can outweigh a small accuracy gain. |
| Is the manager overloaded? | Increase simultaneously ready specialists in steps. At each level compare a single coordinator with partitioned coordination under the same total allowance and final authority. | Track review queue delay, unresolved dependencies, redundant effort, dropped exceptions, wrong overrides and cost. Report the range where previously declared quality and delay requirements still hold, with uncertainty. |
| Does expertise matter? | Stratify routine work and unfamiliar cross-specialty tasks. Compare experienced and ordinary coordinators. Compare stable teams with reassignment for load balance. | Separate familiarity and handoff costs from raw utilization. Do not change the team's access or tools between arms. |
| Which decisions survive? | Independently label the initial answer. Report correct→wrong and wrong→correct transitions by topology. | A topology can rescue many mistakes yet overturn more previously correct decisions. Keep unchanged cases in the denominator. |
| Whose reliability changed? | Repeat a failure with restored evidence, functioning tools or a corrected assignment, changing one factor per comparison. | Record a task-specific skill deficit only when supported. Ambiguous causes should not create permanent worker penalties. |

**Adoption criterion.** Report paired changes in verified completions at the same total cap, cost per retained completion, tail latency and actual human correction turns. Do not infer human workload from simulated prompts. Require that necessary facts and protected behavior survive. Compare the simpler solo route whenever extra workers mostly repeat existing facts. If a verified checkpoint cannot be forked, use matched independent tasks and disclose the weaker causal claim. This refines #45, #75, #76, #78 and #172.

## Research handoff

researchStatus: experimentRequired

stopReason: The external review supports a bounded comparison. Transfer to Bonsai requires local evidence. The external read cap was reached. The follow-up round was used.

budgetUsed: Owner scout, 4,000 estimated research tokens allowed. Actual tokens and ceiling status unknown. External reads 4/4 including repeats and failed attempts, follow-up rounds 1/1. Prior discovery usage recorded separately in the issue.

remainingWork: Pin a verifiable starting state, a known-answer search panel and total cost limits. Identify the range of coordinator loads that preserves verification and timely decisions.

experimentProposals: [Experiment E06/E21](../../docs/experiments/backlog.md#e06e21--research-lead-178) — proposed and unrun. A pinned baseline and separate authorization are required.

followUpLeads: None.

allocationRequests: None.
