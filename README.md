# Bonsai Harness

Bonsai investigates how to keep AI coding sessions productive while preserving previously verified behavior. This repository holds research, decisions and the tools two contributors and their agents use to coordinate.

**Joining the project?** Open the [contributor guide](ContributorGuide.md) for a copyable AI instruction, approval rules and naming examples. Returning contributors can jump to [team updates](ChangeLog.md#team-updates).

## Start here, especially for a new AI

**UCC means UpperCamelCase.** Write `Docs/ProjectVision.md` and `Tools/Coordinate.py`. Keep the exact casing. Read [Naming](Docs/Naming.md) before creating a path. The repository slug is `That1Gunner560/BondaiHarness`. Use **Bonsai** in project text.

1. Read [AGENTS.md](AGENTS.md) for the operating rules, then [ProjectVision](Docs/ProjectVision.md) and [State](State.md) to understand the project.
2. Check the [queue and holds](Governance/Queue.md) and [live task register](Collaboration/TaskRegister.md). Refresh remote branches before assuming a path is free.
3. Look up relevant active decisions in [Approved.json](Approved.json) or [the readable summary](Approved.md). Verify the linked owner evidence before acting.
4. To edit, follow the [shared workflow](Collaboration/Workflow.md) and [worked example](Docs/Examples.md). Publish a claim first. Finish with a handoff and pull request.

For questions or review alone, skip the claim. A new agent needs no private chat history to follow this process.

| Where to look | Purpose |
| --- | --- |
| [Protocol](Docs/Protocol.md) | Approval, evidence, preservation and release rules |
| [Decision ledger](Governance/Decisions.json) | Original approvals and their exact supporting excerpts |
| [ChangeLog](ChangeLog.md) · [file history](Governance/Changes.json) | What changed, what was tested and what remains unverified |
| [Sources](Sources/README.md) · [bibliography](Sources/Research/Sources.csv) | Historical materials, external references and original evidence |
| [Task register](Collaboration/TaskRegister.md) | Active claims, dependencies, ownership and handoffs |

## Account and notice tracking

Use your own GitHub account. See [TeamUpdates](Docs/TeamUpdates.md) for shared receipt visibility, registration, acknowledgment and contribution filters. Use `python3 Tools/Team.py Check --read-only` to preview without writing. The optional command-line connection uses authenticated GitHub CLI. GitHub-only agents can use the connector procedure instead.

## Check the checkout

Use Git and Python 3.11+ from the repository root. On Windows, substitute `py -3` for `python3`.

```sh
python3 Tools/Govern.py
python3 -m unittest discover -s Tests -p "Test*.py" -v
```

For a review include `--base origin/main --branch Task123456789012` with the actual task branch and freshly fetched base. [GitHub Actions](.github/workflows/Governance.yml) checks pull requests and pushes to main. Branch protection is a separate setting.
