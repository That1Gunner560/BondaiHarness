# Bonsai Harness

Bonsai investigates how to keep AI coding sessions productive while preserving previously verified behavior. This repository holds research, decisions and the tools two contributors and their agents use to coordinate.

**Joining the project?** Open the [contributor guide](contributorGuide.md) for a copyable AI instruction, approval rules and naming examples. Returning contributors can jump to [team updates](changeLog.md#team-updates). See [autonomous progress](docs/autonomousProgress.md) for self-merge, conflict and decision gates.

## Start here, especially for a new AI

**LCC means lowerCamelCase.** Write `docs/projectVision.md` and `tools/coordinate.py`. Keep the exact casing. Read [Naming](docs/naming.md) before creating a path. The repository slug is `That1Gunner560/BondaiHarness`. Use **Bonsai** in project text.

1. Read [AGENTS.md](AGENTS.md) for the operating rules, then [ProjectVision](docs/projectVision.md) and [State](state.md) to understand the project.
2. Check the [queue and holds](governance/queue.md) and [live task register](collaboration/taskRegister.md). Refresh remote branches before assuming a path is free.
3. Look up relevant active decisions in [approved.json](approved.json) or [the readable summary](approved.md). Verify the linked owner evidence before acting.
4. To edit, follow the [shared workflow](collaboration/workflow.md) and [worked example](docs/examples.md). Publish a claim first. Finish with a handoff and pull request.

For routine questions or brief read-only review alone, skip the claim. Publish it before sustained design or research even when code is not yet being edited. For research, apply the current [Tool Belt Smart Research protocol](https://github.com/That1Gunner560/Tool-Belt/blob/main/tools/research/SKILL.md). Only when specifically requested, use [opt-in scouting and lead coordination](docs/researchProtocol.md) and the [research inbox](https://github.com/That1Gunner560/BondaiHarness/issues?q=is%3Aissue+is%3Aopen+in%3Atitle+researchLead). A new agent needs no private chat history to follow this process.

| Where to look | Purpose |
| --- | --- |
| [Research lead priority](docs/researchPriority.md) · [inbox](https://github.com/That1Gunner560/BondaiHarness/issues?q=is%3Aissue+is%3Aopen+in%3Atitle+researchLead) | Only when lead work is requested, rank and verify eligible leads |
| [Experiment backlog](docs/experiments/backlog.md) · [trial template](docs/experiments/trialTemplate.md) | Questions that require Bonsai measurements, comparisons and results |
| [Protocol](docs/protocol.md) | Approval, evidence, preservation and release rules |
| [Decision ledger](governance/decisions.json) | Original approvals and their exact supporting excerpts |
| [ChangeLog](changeLog.md) · [file history](governance/changes.json) | What changed, what was tested and what remains unverified |
| [Sources](sources/README.md) · [bibliography](sources/research/sources.csv) | Historical materials, external references and original evidence |
| [Task register](collaboration/taskRegister.md) | Active claims, dependencies, ownership and handoffs |

## Account and notice tracking

Use your own GitHub account. See [TeamUpdates](docs/teamUpdates.md) for shared receipt visibility, registration, acknowledgment and contribution filters. Use `python3 tools/team.py Check --read-only` to preview without writing. The optional command-line connection uses authenticated GitHub CLI. GitHub-only agents can use the connector procedure instead.

## Check the checkout

Use Git and Python 3.11+ from the repository root. On Windows, substitute `py -3` for `python3`.

```sh
python3 tools/govern.py
python3 -m unittest discover -s tests -p "test*.py" -v
```

For a review include `--base origin/main --branch Task123456789012` with the actual task branch and freshly fetched base. [GitHub Actions](.github/workflows/governance.yml) checks pull requests and pushes to main. Branch protection is a separate setting.
