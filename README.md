# Bonsai Harness

**Agents:** Start with [AGENTS.md](AGENTS.md). Choose the current task and read only its required sections. For example, use `python3 tools/context.py lead` to file an existing question. [Routing guide](docs/contextRouting.md) includes the GitHub-only path. Stop here for routine tasks.

Bonsai investigates how to keep AI coding sessions productive while preserving previously verified behavior. This repository holds research, decisions and the tools two contributors and their agents use to coordinate.

**Joining the project?** Open the [contributor guide](contributorGuide.md) for a copyable AI instruction, approval rules and naming examples. Returning contributors can jump to [team updates](changeLog.md#team-updates).

## Starting work

For substantial work the **claim** route covers vision, state, holds, active decisions, remote claims and workflow. For a new path use [lowerCamelCase](docs/naming.md). A new agent needs no private chat history. See the [research inbox](https://github.com/That1Gunner560/BondaiHarness/issues?q=is%3Aissue+is%3Aopen+in%3Atitle+researchLead) for shared leads.

| Where to look | Purpose |
| --- | --- |
| [Research lead priority](docs/researchPriority.md) · [inbox](https://github.com/That1Gunner560/BondaiHarness/issues?q=is%3Aissue+is%3Aopen+in%3Atitle+researchLead) | Assign importance when filing and take the highest eligible lead first |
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
