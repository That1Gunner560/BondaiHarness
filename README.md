# Bonsai Harness

Development documentation and research for Bonsai, a coding harness project investigating how much verified work survives long sessions and follow-up changes.

**Start with [current state](STATE.md) and [approved changes](APPROVED.md).** This repository distinguishes owner decisions from experiments and implementation evidence.

| If you need to… | Open |
| --- | --- |
| Resume a task as an agent | [Agent instructions](AGENTS.md) and [machine-readable approvals](approved.json) |
| See what changed and why | [Changelog](CHANGELOG.md) and [file-level history](governance/changes.json) |
| Check the exact basis of a requirement | [Decision ledger](governance/decisions.json) and [source register](sources/README.md) |
| Find research, examples or original evidence | [Source archive](sources/README.md) and [research bibliography](sources/research/Sources.csv) |
| Review proposals or blockers | [Open work](governance/queue.md) |
| Record a change | [Protocol](docs/protocol.md) and [worked examples](docs/examples.md) |

## Check a checkout

From the repository root with Git and Python 3.11+ installed, run the following. On Windows, use `py -3` in place of `python3`.

```sh
python3 tools/govern.py
python3 -m unittest discover -s tests -p "test_govern.py" -v
```

For a review, add `--base <trusted-commit>` to the first command to detect edits to prior records. Use the actual pre-change commit. The first command alone checks internal consistency. Neither command runs the historical kits.

The [GitHub workflow](.github/workflows/governance.yml) runs the base comparison and regression suite on pull requests and pushes to main when Actions is enabled. Making that check mandatory before merging is a separate repository setting.
