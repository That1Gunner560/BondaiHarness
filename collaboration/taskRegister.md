# Task register

Each published `Task` branch holds its own JSON claim under `collaboration/tasks/`. The board reads these claims directly from fetched Git refs. No shared spreadsheet or second task list needs updating.

```sh
git fetch origin --prune
python3 tools/coordinate.py Board
```

Use a normal full clone that fetches all origin branches. A shallow single-branch or stale checkout can omit a peer. Check [branches](https://github.com/That1Gunner560/BondaiHarness/branches) and [open pull requests](https://github.com/That1Gunner560/BondaiHarness/pulls) if in doubt. A GitHub-only agent can read the corresponding JSON file on each Task branch, then exclude tasks whose file already appears on main. Never infer availability from a failed scan.

| Status | Meaning |
| --- | --- |
| Claimed | The person and their agent reserve the listed paths. |
| Active | Work is underway. Refresh Updated and the handoff when progress changes. |
| Blocked | Keep the claim and describe the blocker and release condition. |
| Review | Verification and handoff recorded. Ready to self-verify and merge unless overlapping concurrent work requires peer coordination. |
| Present on main | Merged receipt. The board excludes it even if the branch remains. |

The branch name equals TaskId. Its filename begins with lowercase `task`, for example `Task123456789012` uses `collaboration/tasks/task123456789012.json`. Contributor identifies the human, Agent identifies the working agent, BaseCommit is the original full SHA, Updated is a UTC date, and Scope includes the short work intent, question/goal, planned outcome, affected systems/interfaces, decision IDs and topic keys, exclusions, and the research issue/budget when applicable. Paths lists exact project-relative files, including planned additions, deletions and evidence. DependsOn lists prerequisite Task IDs. Blockers lists unresolved obstacles. Handoff fields are described in [Workflow](workflow.md).

A branch claim is visible only after pushing. Two agents can race. Refresh immediately after publishing and before review. The board reports duplicate paths; agents must also compare semantic overlap manually before sustained thinking or editing. Follow the [conflict procedure](workflow.md#reserve-work-before-thinking-deeply-or-editing) and coordinate with the peer before overlapping work. Queue unresolved/major decisions and continue independent work. A stale claim does not expire silently. A canceled task should preserve its handoff in a closed PR and release its branch only with its contributor's agreement.
