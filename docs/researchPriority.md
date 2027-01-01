# Research lead priority

Only during explicitly requested scouting or lead operations, this contributor guide supplement applies to both agents and every new or follow-up [research lead](researchProtocol.md#shared-lead-queue). The [GitHub inbox](https://github.com/That1Gunner560/BondaiHarness/issues?q=is%3Aissue+is%3Aopen+in%3Atitle+researchLead) is the shared queue.

## Assign importance when filing

Choose one value for the existing `priority` field. Explain the decision it affects and why it matters now. Mirror the value in the title so readers can scan the inbox.

| Priority | Use when |
| --- | --- |
| high | The answer could unblock a near-term decision, prevent a costly error, or affect several upcoming tasks. |
| normal | The answer could improve a specific decision, with no urgent dependency or major risk. |
| low | The question is worthwhile but its benefit is narrow or depends on later work. |

For example, use `[researchLead] [high] Which changes need a full rebuild?` and include this line alongside the other required fields.

```markdown
- **priority** — high — A missed dependency would invalidate the next comparison.
```

Check title, body and rationale before publishing, then verify the saved issue. Keep each external question on one issue. Existing issues with a reasoned body priority and no title tag keep their rank. If importance changes, update the existing issue, keep its history and explain why. Flag missing, duplicated, conflicting or invalid values for correction before selecting that lead. Never silently assume a level.

## Select the next lead

Only when specifically requested to select or work on leads; ordinary repository access and ordinary research never activate this queue.

1. Refresh open issues, comments, reports and active claims. Present leads in order of **high → normal → low**. Within each level take the lowest GitHub issue number first, regardless of recent edits.
2. Apply the [research protocol](researchProtocol.md) to each candidate in that order. Check assignment scope, profile, permission, personal limits, remaining allocation, holds, dependencies and duplicate work. Exclude experiments, closed leads and other agents' active claims. Surface pending decisions separately.
3. When authorized to choose, take the first eligible lead. If a higher-ranked item must wait, state its number and blocker in the intake summary. When permission is required, present the ranked options and wait for the applicable decision. Never assume an approval from a title, issue body, priority or position.
4. Recheck before claiming and again when selecting the next assignment. Keep ongoing work and its cumulative budget intact. New priorities do not interrupt an active claim or authorize a continuation. If nothing qualifies, report the blockers and stop.

For example, if #7 is high and already claimed, #18 is high and available, and #4 is normal and available, address #18 before #4. A later comment on #4 changes nothing.

## Check the order

With GitHub CLI access, run `python3 tools/researchQueue.py`. For a connector snapshot, pipe the complete JSON array of GitHub issues into `python3 tools/researchQueue.py --stdin`. To check the priority of a new draft, pipe a JSON object containing its `title` and `body` into `python3 tools/researchQueue.py --draft`.

The read-only helper checks priority metadata and ranks open leads. Correct any flagged entries. Verify eligibility separately, including comments, approvals and live claims. A connector-only agent can follow the same steps manually. No command starts research, assigns work, changes issues or grants budget.
