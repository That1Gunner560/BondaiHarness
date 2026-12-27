# Bonsai experiment backlog

Use this list for decisions that depend on what happens when Bonsai runs. Start with the smallest comparison that could change a decision. Keep a row here when the test is waiting for data. When the baseline is missing, identify the data needed to establish it.

[Trial template](trialTemplate.md) · [Research routing](../researchProtocol.md) · [Baseline and holds](../../governance/queue.md) · [Active claims](../../collaboration/taskRegister.md)

## Where to start

All entries are proposed and unrun. The order below is a suggested sequence. No trial, inference spend, tool deployment or default change is authorized by this list.

1. Resolve Q001 for G1 comparisons. Pin the code, model, available controls and independent checks. P001 remains a separate G0 proposal.
2. Use P002 to check what existing traces can tell us about requests, cost and repeated work. Missing usage stays unknown. Inspect authorized redacted data before buying more runs.
3. Start with E01 if the route supports effort selection. E02 is a useful alternative when the worker can receive evidence but effort is fixed.

## First comparisons

### E01 · Reasoning effort by decision type

**Decision.** Which kinds of decisions justify more reasoning time? Start with routine edits, failure diagnosis and planning. Classify each checkpoint from the information available before the decision. A failed outcome cannot retroactively make a case “hard.”

**Comparison.** At matched checkpoints, keep the same starting code, evidence, model, instructions, tools, tests and total budget. Compare the default effort with one supported alternative for the next decision only. Restore the same downstream policy in both arms. If effort can only be changed per session, start both arms fresh and report the session-level effect separately. If the route offers no control, record that dependency.

**Decision rule.** Measure total usage and elapsed time through independent verification and a later change, including retries. A cheaper first answer that adds repair work may lose. Keep the default if savings disappear, a protected behavior breaks or evidence is inconclusive. Only test a routing rule on unseen tasks after a category shows repeatable benefit. Charge for deciding the category too.

### E02 · Direct caller · [#5](https://github.com/That1Gunner560/BondaiHarness/issues/5)

For cross-module failures compare required evidence alone, the same evidence plus one direct caller, and an equally sized relevant neighboring excerpt. Keep optional instructions fixed. Record whole requests avoided, additional input, cache usage when observable, and follow-up regressions. Drop the extra context if fewer searches fail to translate into net savings at equal quality.

### E03 · Repeated diagnostics · [#7](https://github.com/That1Gunner560/BondaiHarness/issues/7)

Count repeated read-only sequences in authorized traces first. For example, how often does a failing test lead to the same error extraction and caller lookup? Estimate the repetitions needed to recover setup and maintenance costs. If frequency justifies a trial, compare separate reads, batching and a local helper returning equivalent evidence. Prefer batching if it ties. Stop if the helper loses a causal detail.

### E04 · Recovery after a stall · [method question #6](https://github.com/That1Gunner560/BondaiHarness/issues/6)

At the same repeated failure, compare continuing, one diagnostic that separates two causes, and a fresh worker on the same code. Match remaining budget and repeat within the same issue. Include an equally frequent random intervention to check whether the trigger adds value. Count both rescues and productive attempts disrupted. Keep automatic intervention off if gains disappear within issues or the checks are unstable.

## Further comparisons

| ID | Decision | Smallest useful comparison | What would change the decision? |
| --- | --- | --- | --- |
| E05 | Vary context by phase? | Compare a fixed optional evidence budget with a smaller or larger one during diagnosis, then implementation. Keep mandatory facts intact. | Change only phases where saved work exceeds extra lookups and repairs. |
| E06 | When should workers run in parallel? | On independent questions compare sequential reads with two concurrent readers and one writer. | Require a wall-time gain worth the total usage, duplicate work and integration cost. |
| E07 | Which dependencies slow later changes? | Apply the same unseen maintenance tasks to two functionally equivalent revisions with different coupling. | Count files touched, model calls and regressions. Include the cost of creating the simpler revision. |
| E08 | When should exploration stop? | At the same evidence checkpoint compare attempting a patch now with one more targeted read. Keep access to later reads. | Compare time to a verified patch, rework and missed constraints. Retain the read if dropping it costs more. |
| E09 | Do procedures transfer between projects? | On a held-out repository compare no hint, a generic hint and a reusable procedure stripped of project data. | Reject if the procedure carries stale assumptions, requires private material or only helps the original repository. |
| E10 | How much verification is useful between edits? | Replay recorded revisions with targeted checks and the full suite in parallel for comparison. Keep all required checks before acceptance. | Measure time to first failure and missed regressions. A missed critical failure rules out that selection rule. |
| E11 | Which optional instructions earn their cost? | Vary one optional suggestion on matched tasks. Hold required policies and evidence fixed. | Count induced reads, testing, elapsed time and retained quality. Keep added work when it prevents meaningful failures. |

## Maintaining the list

Search for an existing decision before adding a stable E number. Keep the question, comparator, deciding observation and any blocker together. Link relevant issues and the task claim. The backlog owns experiment status. Issues can carry discussion or a separate research question.

Move individual entries from proposed to ready when inputs and a [trial plan](trialTemplate.md) exist. For an authorized run, link its claim and mark it running. On completion record supported, rejected or inconclusive with the tested conditions, evidence link and next decision. For a blocked entry, name what would unblock it. Retain negative results and IDs. Replace the initial “all proposed” summary when the first status changes.

Use the [shared workflow](../../collaboration/workflow.md) for claims and review. Register durable evidence under [Sources](../../sources/README.md). Put any resulting adoption proposal in the [decision queue](../../governance/queue.md).


## Research-derived proposals

Jaden's deep agent (and either contributor under the [shared workflow](../../collaboration/workflow.md)) may propose a new comparison or refine an existing proposed comparison when research identifies a decision requiring local evidence. See [report routing](../researchProtocol.md#route-discoveries-from-completion-reports). No proposal constitutes authorization to run a test, spend budget, choose a new default or implement a feature.

- Dedupe by decision and comparison before assigning the next available stable E ID: refresh main, inspect active backlog claims and open PRs, never reuse or renumber a published ID. If the backlog is already claimed, include the proposed entry and blocker in the research report instead of creating another list.
- Include the **proposed/unrun status**, short decision, linked origin report/issue and evidence or source IDs, hypothesis, smallest useful matched control/variant, primary deciding measure and protected behavior, disconfirming result/stop condition, dependencies or data gaps, and the task/PR link. Link any external follow-up separately. For an existing entry, preserve its outcome and record the refinement and evidence separately.
- Publish through the usual scoped claim and self-verified PR; either verified agent may self-merge the nonconflicting proposal under [autonomous progress](../autonomousProgress.md). Report the ID or pending PR in the completion footer's `experimentProposals` and verify the main link when merged. Do not start a trial unless separately authorized with the [trial template](trialTemplate.md).
